# Extensão Tasks: devolver uma tarefa, não uma promessa

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Algumas chamadas de ferramentas demoram mais do que um cliente deve esperar. Com a extensão Tasks,
um servidor pode responder com uma `tools/call` com um identificador de tarefa em vez de
um resultado. O cliente guarda esse identificador, desliga-se e volta a perguntar mais tarde.
Pode fazê-lo mesmo depois de reiniciar.

Pense numa tarefa como o talão de um bengaleiro. Entrega o casaco e recebe um
talão em vez de esperar ao balcão. Pode sair, voltar apenas com
o talão e perguntar se o casaco está pronto. No entanto, o talão não prova que
o casaco é seu, pelo que o funcionário continua a verificar a sua identidade.

> [!IMPORTANT]
> Tasks é uma **extensão**, oficial do MCP, não faz parte do protocolo principal. A
> [visão geral das extensões](https://modelcontextprotocol.io/extensions/overview)
> apresenta-a como **Beta**, a caminho de Core (consultado em 2026-12-04; a página
> não indica uma data para a fase). Os clientes e os servidores só a utilizam depois de
> a negociarem. O SDK Python 2.3.0 não tem uma implementação Tasks incorporada.
> Os únicos tipos de tarefas que disponibiliza são os tipos experimentais mais antigos de 2025-11-25. Este laboratório
> implementa por si o contrato de comunicação da extensão, recorrendo aos hooks
> de extensão do SDK: `Extension` e `MethodBinding` no servidor, e `ClientExtension`
> e `ResultClaim` no cliente.

## Objetivos de aprendizagem

- Ativar `io.modelcontextprotocol/tasks` por pedido e demonstrar que um
  servidor nunca utiliza Tasks para um cliente que não a tenha ativado.
- Tratar os dois formatos de resultado de uma ferramenta: um `CallToolResult` e um
  imediatos `CreateTaskResult` com `resultType: "task"`.
- Guardar um identificador de tarefa, reiniciar o cliente e o servidor e consultar o mesmo
  identificador até à conclusão com `tasks/get`.
- Respeitar o valor `pollIntervalMs`sugerido pelo servidor e recorrer a uma estratégia de espera progressiva
  com variação aleatória quando o servidor não sugere nenhum.
- Responder a um pedido de dados de uma tarefa em curso com `tasks/update`.
- Ler resultados e erros terminais e tratar `tasks/cancel` como um pedido,
  não como uma garantia.
- Recusar um identificador de tarefa a outro chamador.
- Aplicar as regras gerais de negociação de extensões da SEP-2133 a qualquer
  extensão, não apenas a Tasks.

## Pré-requisitos

Conclua [pedidos sem estado](../../03-GettingStarted/17-stateless-core/README.md),
[pedidos com várias interações](../../03-GettingStarted/18-multi-round-trip/README.md),
e [funcionalidades avançadas do protocolo](../mcp-protocol-features/README.md). A
lição sobre pedidos com várias interações explica `inputRequests` e `inputResponses`, que
Tasks reutiliza.

| Linguagem | Ambiente de execução | SDK fixado | Instruções |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [solução em Python](solution/python/README.md) |

Não são necessários recursos na cloud nem credenciais de modelos. A demonstração utiliza o
transporte stdio. Os testes também executam o servidor através de Streamable HTTP, em
memória, com dois chamadores de demonstração. Reserve cerca de 60 a 75 minutos.

## Saiba quando utilizar uma tarefa

Várias funcionalidades do MCP lidam com a questão «isto demora algum tempo». Respondem a
perguntas diferentes.

| Mecanismo | Pergunta a que responde | Duração |
| --- | --- | --- |
| Notificações de progresso | «Como está a correr este pedido?» | Apenas enquanto o fluxo de resposta do pedido estiver aberto. Consulte [funcionalidades avançadas do protocolo](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Subscrições | «Avise-me quando o catálogo mudar.» | Apenas enquanto um `subscriptions/listen` fluxo estiver aberto. Consulte [subscrições](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | «Volto a perguntar mais tarde.» | O servidor mantém o estado da tarefa, que sobrevive a uma desconexão até terminar o TTL. |
| Chave de idempotência ou chave de operação | «Já fez isto?» | Enquanto a aplicação a guardar. É uma decisão de conceção da aplicação, não uma funcionalidade do MCP. |

Uma chave de idempotência impede que uma chamada repetida volte a executar um efeito secundário. Um ID de tarefa
que uma ferramenta devolva como texto é apenas conteúdo num resultado normal. Em ambos os
casos, um cliente MCP genérico não consegue consultar o resultado e o servidor nunca
devolve `resultType: "task"`. Com Tasks, o próprio protocolo define o
identificador, o método de consulta, a troca de dados de entrada e os estados terminais, pelo que
qualquer cliente que suporte a extensão pode acompanhar a tarefa.

## Negociar uma extensão

As extensões seguem as mesmas regras, independentemente da que utilizar. A
[página sobre controlo de versões](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
indica:

- Os identificadores de extensão **DEVEM** seguir as regras de nomenclatura de `_meta` chaves, com um prefixo
  obrigatório. Um identificador como `tasks` não é válido por si só.
- Se uma das partes suportar uma extensão e a outra não, a parte que a suporta
  DEVE **reverter** para o comportamento do protocolo principal ou rejeitar o
  pedido com um erro adequado.
- As extensões **DEVEM** documentar o comportamento de recurso esperado.

[A SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) acrescenta que
o prefixo do fornecedor **DEVE** ser um nome de domínio invertido, como
`io.modelcontextprotocol` ou `com.example`. As extensões oficiais utilizam o prefixo
`io.modelcontextprotocol` .

Em 2026-07-28 não existe um handshake, pelo que a negociação ocorre em cada pedido.
Um cliente declara a extensão no pedido, em `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

O servidor anuncia o mesmo identificador em `capabilities.extensions` no
seu `server/discover` resultado. O valor `{}` significa «suportado, sem definições».

Este laboratório documenta o comportamento de recurso da seguinte forma:

| O cliente não declara Tasks e chama... | O servidor... | Motivo |
| --- | --- | --- |
| `generate_report` | Executa o relatório de forma síncrona e devolve um resultado normal completo. | Reverter para o comportamento principal funciona, pelo que o servidor degrada de forma graciosa. |
| `generate_report` com `require_approval: true` | Devolve o erro `-32021` com `data.requiredCapabilities.extensions`. | A aprovação durante a execução exige uma tarefa, pelo que o servidor tem de rejeitar o pedido. |
| `tasks/get`, `tasks/update`, ou `tasks/cancel` | Devolve o erro `-32021`. | A especificação Tasks exige isto para clientes que não declararam a extensão. |

O SDK também impõe a regra do prefixo. Definir uma `Extension` subclasse
com um identificador sem prefixo provoca um `TypeError` assim que Python lê a
classe.

## Como funciona uma tarefa

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

Uma tarefa encontra-se sempre num de cinco estados.

| Estado | Terminal | O que `tasks/get` inclui |
| --- | --- | --- |
| `working` | Não | `pollIntervalMs` quando o servidor sugere um |
| `input_required` | Não | `inputRequests`, mantendo todos os pedidos pendentes |
| `completed` | Sim | `result`, o resultado do pedido original, mesmo quando contém `isError: true` |
| `failed` | Sim | `error`, o erro JSON-RPC que terminou a tarefa |
| `cancelled` | Sim | Nada adicional |

## Executar o laboratório

Configure a [solução em Python](solution/python/README.md)e, em seguida, execute isto a partir de
`solution/python`:

```powershell
python -W error client.py
```

O cliente inicia três processos de servidor separados através de stdio. Os três utilizam
o mesmo ficheiro SQLite. O resultado será semelhante a este:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| Resultado | O que demonstra |
| --- | --- |
| `protocolVersion` | O cliente e o servidor utilizaram 2026-07-28. |
| `withoutExtension` | Sem ativar a extensão, a mesma ferramenta devolveu um resultado normal. Não foi criada nenhuma tarefa. |
| `approvalWithoutExtension` | Uma chamada que não pode terminar sem uma tarefa foi rejeitada com `-32021`. |
| `handle` | Depois de ativar a extensão, o servidor devolveu um identificador de tarefa. O cliente guardou-o e desligou-se. |
| `input requested` | Um novo cliente, a comunicar com um novo processo de servidor, consultou o identificador guardado e descobriu que a tarefa precisava de aprovação. |
| `resumed` | Após a aprovação, a tarefa foi concluída com o mesmo texto do relatório. |

### Ler o registo de comunicação

Uma execução através de Streamable HTTP está guardada em
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Mostra oito interações: `server/discover`, o `tools/call` que devolve uma
tarefa, quatro `tasks/get` consultas, um `tasks/update`, e o `tasks/get`.
Cada pedido inclui `io.modelcontextprotocol/protocolVersion: 2026-07-28`
em `_meta`. Os IDs das tarefas são substituídos por `<taskId>`. Eis a consulta que encontra
a tarefa à espera de dados de entrada:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

Este excerto omite alguns campos, como `createdAt`, `ttlMs`, o
campo `requestedSchema`da solicitação e o `_meta`do servidor. Repare que o
`tasks/get` resultado utiliza `resultType: "complete"`. Apenas o `CreateTaskResult`
de `tools/call` utiliza `"task"`.

Para verificar o registo confirmado, execute `python -W error wire_trace.py --check`
a partir de `solution/python`.

## Conhecer as regras

Estas regras provêm da
[especificação Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
salvo indicação em contrário na tabela. As palavras-chave correspondem exatamente às da especificação.

| Regra | Palavra-chave | Onde aparece no laboratório | Origem |
| --- | --- | --- | --- |
| Um servidor devolve `CreateTaskResult` a um cliente que não incluiu a extensão nesse pedido | **NÃO DEVE** | `intercept_tool_call` verifica primeiro as extensões declaradas no pedido. | [Negociação de capacidades][spec-negotiation] |
| Um servidor devolve `CreateTaskResult` a seu critério, por pedido | **PODE** | `word_count` responde sempre de imediato. `generate_report` devolve uma tarefa. | [Negociação de capacidades][spec-negotiation] |
| Um cliente que declare a extensão está preparado para tratar tanto de `CallToolResult` como de `CreateTaskResult` | **DEVE** | `TasksClientExtension` declara `resultType: "task"`. | [Negociação de capacidades][spec-negotiation] |
| Um servidor que não consiga servir um cliente que não declare a extensão sem uma tarefa devolve `-32021` e indica a extensão | **DEVE** | `require_approval` sem ativação | [Negociação de capacidades][spec-negotiation] |
| `resultType` está `"task"` em `CreateTaskResult` e nunca em qualquer outro resultado | **DEVE**, **NÃO DEVE** | Os identificadores utilizam `"task"`. `tasks/*` os resultados utilizam `"complete"`. | [Resultados polimórficos][spec-polymorphic] |
| Um servidor devolve `CreateTaskResult` apenas depois de a tarefa ser criada de forma duradoura | **NÃO DEVE** | A transação de inserção no SQLite é confirmada antes de o identificador ser devolvido. | [Criação de tarefas][spec-creation] |
| Os clientes respeitam `pollIntervalMs`, que pode mudar durante uma tarefa | **DEVEM**, **PODEM** | `TaskClient.wait` utiliza o intervalo mais recente: 250 ms enquanto está em execução, 1000 ms enquanto aguarda dados de entrada. | [Consulta de tarefas][spec-polling] |
| Os clientes guardam os IDs das tarefas para poderem retomar as consultas após um reinício | **DEVEM** | `save_handle` e `load_handle` | [Consulta de tarefas][spec-polling] |
| Para `input_required`, `inputRequests` contém todos os pedidos pendentes | **DEVE** | `tasks/get` devolve `approval-1` até obter resposta. | [Consulta de tarefas][spec-polling] |
| Os clientes tratam cada entrada `inputRequests` como o pedido autónomo equivalente | **DEVE** | A política de resposta predefinida, `decline_all`, recusa tudo o que não tenha sido revisto por uma pessoa. | [Pedidos de atualização de tarefas][spec-update] |
| Cada chave `inputRequests` é única durante todo o ciclo de vida da tarefa | **DEVE** | `approval-1` é emitida uma única vez. O cliente responde a cada chave uma única vez. | [Pedidos de atualização de tarefas][spec-update] |
| Um servidor reconhece `tasks/update` com um resultado vazio e ignora as chaves que não estejam pendentes | **TEM DE**, **DEVE** | As chaves desconhecidas e repetidas são reconhecidas, mas não têm efeito. | [Pedidos de atualização de tarefas][spec-update] |
| O cancelamento usa `tasks/cancel`, nunca `notifications/cancelled` | **NÃO PODE** | `TaskClient.cancel` | [Cancelamento de tarefas][spec-cancel] |
| Após uma confirmação de cancelamento, o estado pode continuar `working` e pode terminar num estado diferente de `cancelled` | **PODE** | Uma tarefa em curso para no passo seguinte. Uma tarefa concluída permanece `completed`. | [Cancelamento de tarefas][spec-cancel] |
| `failed` nunca é usado para um resultado de ferramenta com `isError: true`. Uma tarefa que falhou inclui `error`, e deve incluir `statusMessage` | **NÃO PODE**, **TEM DE**, **DEVE** | Uma aprovação recusada tem o estado `completed` com `isError`. Uma falha do renderizador tem o estado `failed` com `-32603`. | [Erros de execução de tarefas][spec-exec-errors] |
| Em Streamable HTTP, o cliente define `Mcp-Name` como `params.taskId` para `tasks/get`, `tasks/update`, e `tasks/cancel` | **TEM DE** | Os modelos de pedido definem `name_param = "taskId"`, pelo que o SDK preenche o cabeçalho. | [Cabeçalhos de encaminhamento][spec-routing] |
| Um `taskId` de inválido ou desconhecido devolve `-32602` | **TEM DE** para `tasks/get`, **DEVE** para atualização e cancelamento | Os três métodos devolvem `-32602` "Failed to retrieve task: Task not found". | [Erros de protocolo][spec-protocol-errors] |
| Um cliente que não declare a extensão e envie `tasks/get`, `tasks/update`, ou `tasks/cancel` recebe `-32021` | **TEM DE** | `_load` invoca o método `require_client_extension`. | [Erros de protocolo][spec-protocol-errors] |
| Os IDs das tarefas têm entropia suficiente para que terceiros não os consigam adivinhar | **TEM DE** | `secrets.token_urlsafe(32)` | [Considerações de segurança][spec-security] |
| Um servidor autentica e autoriza todos os pedidos de tarefa | **TEM DE** | Cada tarefa é armazenada com o respetivo proprietário e só é carregada para esse proprietário. | [Considerações de segurança][spec-security] |
| Após o TTL, um servidor pode marcar uma tarefa como `failed` e eliminá-la | **PODE** | O laboratório elimina uma tarefa expirada e devolve `-32602` "Task has expired". | [Consulta de tarefas][spec-polling] |
| Em HTTP, um servidor rejeita um cabeçalho `Mcp-Name` que não corresponda ao corpo, com HTTP 400 e `-32020` | **TEM DE** (principal) | `check_routing_header` | [Validação do servidor Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Exercícios neste laboratório

Estas escolhas não são requisitos da especificação. São práticas de engenharia que
tornam o laboratório mais seguro ou mais fácil de acompanhar.

- **Mesmo erro para a tarefa de outro utilizador.** A especificação exige uma verificação de
  autorização em cada pedido de tarefa, mas não define um erro para um
  utilizador errado. O laboratório devolve o mesmo erro `-32602` "Task not found" que
  para uma tarefa inexistente, para que um utilizador não consiga descobrir se a tarefa de outra pessoa
  existe.
- **Atraso exponencial com variação aleatória.** Quando o servidor sugere um intervalo, o cliente
  aguarda esse período mais até 10% de variação aleatória, o que distribui a carga por muitos
  clientes. Sem uma sugestão, aumenta o atraso de 1 segundo até, no máximo, 30
  segundos.
- **`Mcp-Name` validação para `tasks/*`.** A tabela de cabeçalhos principais lista
  `Mcp-Name` apenas para `tools/call`, `resources/read`, e `prompts/get`, e
  o SDK verifica apenas esses métodos. Como a especificação Tasks exige que os clientes
  enviem `Mcp-Name` para encaminhamento, o laboratório aplica também a regra de validação do servidor principal
  a `tasks/*` , para que o encaminhador e o servidor nunca discordem sobre
  a tarefa a que um pedido se destina.
- **Um trabalhador preguiçoso.** O relatório simulado avança um passo sempre que a
  tarefa é carregada, com base no relógio. Isto mantém os testes determinísticos.
  Um servidor real executa o trabalho em segundo plano ou através de uma fila.
- **Armazenamento SQLite.** O SQLite é suficiente para demonstrar que uma tarefa persiste após um
  reinício. Uma implementação com várias instâncias de servidor precisa de armazenamento partilhado,
  ou de encaminhamento por `Mcp-Name` para a instância que contém a tarefa.
- **Uma identidade local em stdio.** O stdio não tem autenticação, pelo que todas as tarefas
  stdio pertencem ao utilizador local. Em HTTP, as tarefas pertencem ao
  utilizador autenticado.
- **Tokens de demonstração fixos.** Os testes HTTP aceitam `alice-token` e
  `bob-token`. Um servidor real valida os tokens emitidos por um servidor de
  autorização.

> [!WARNING]
> Um ID de tarefa não prova que o utilizador tem autorização para ver a tarefa. A especificação
> permite que um servidor trate os IDs das tarefas como tokens bearer para o estado que armazena, mas
> continua a exigir uma verificação de autenticação e autorização em cada
> pedido de tarefa. Associe cada tarefa ao utilizador que a criou.

## Compreender o servidor

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) define uma classe de extensão.
`intercept_tool_call` é executado antes do tratamento normal das ferramentas pelo SDK, pelo que pode
escolher o formato do resultado:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` regista `tasks/get`, `tasks/update`, e `tasks/cancel` como
`MethodBinding` objetos que o SDK disponibiliza apenas na versão do protocolo
2026-07-28. Todos os métodos de tarefa carregam a tarefa da mesma forma, pela seguinte ordem:

1. Verificar se `Mcp-Name` corresponde a `params.taskId` em HTTP.
2. Verificar se este pedido declarou a extensão.
3. Carregar a tarefa apenas para o utilizador que é seu proprietário.
4. Eliminar a tarefa e devolver um erro se o respetivo TTL tiver expirado.
5. Avançar o trabalho simulado até à hora atual.

`tasks/cancel` apenas regista a intenção. Uma tarefa em curso para no limite do passo seguinte.
Uma tarefa à espera de dados não tem trabalho em execução, por isso é
cancelada imediatamente. Uma tarefa que já terminou mantém o seu estado terminal.

O laboratório não implementa `tasks/result` nem `tasks/list`. Fazem parte da
API experimental de tarefas anterior e não existem nesta extensão.

## Compreender o cliente

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) oferece duas formas de utilizar uma tarefa.

- **Transparente.** `TasksClientExtension` declara a extensão e solicita
  resultados com `resultType: "task"`. `Client.call_tool` e, em seguida, consulta a tarefa
  por si e devolve o `CallToolResult`final, pelo que o seu código tem o mesmo aspeto
  que uma chamada sem tarefas.
- **Explícita.** `session.call_tool(..., allow_claimed=True)` devolve o
  identificador. Guarde-o e, mais tarde, passe-o a `TaskClient.wait`, que consulta a tarefa, responde
  a cada pedido de dados uma vez e devolve o estado terminal.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` converte uma tarefa terminal no que `tools/call` teria sido
devolvido. Lança `MCPError` para `failed` e `TaskCancelledError` para
`cancelled`.

> [!NOTE]
> A demonstração aprova automaticamente o pedido de dados para poder ser executada sem
> a sua intervenção. Num anfitrião real, apresente o pedido de recolha de dados a uma pessoa, tal como faria com um pedido
> direto `elicitation/create` . Uma tarefa não é um canal com um nível de confiança superior.

## Verificar o comportamento

A partir de [`solution/python`](solution/python/README.md), execute os 21 testes em
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

A maioria dos testes também verifica um caso negativo, para que falhem pelo motivo certo se
o comportamento se alterar.

| Teste | O que comprova |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Sem consentimento explícito, a chamada devolve um resultado completo e o armazenamento de tarefas permanece vazio. A mesma chamada com consentimento explícito cria uma tarefa. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, e `tasks/cancel` de um cliente que não declare a extensão devolvem `-32021` e identificam a extensão. O cancelamento rejeitado não tem efeito. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Uma chamada que não pode ser executada sem uma tarefa é rejeitada e não é criada nenhuma tarefa. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` anuncia a extensão em 2026-07-28. Um identificador sem prefixo é recusado. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Um cliente que tenha dado consentimento explícito recebe um resultado imediato de `word_count` e uma tarefa de `generate_report`. Argumentos inválidos devolvem um erro de ferramenta, não uma tarefa. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` devolve o resultado final de uma tarefa. |
| `test_task_survives_client_and_server_restart` | Um novo servidor e um novo cliente no mesmo ficheiro SQLite retomam o identificador guardado até à conclusão. O identificador guardado não contém nenhum proprietário. Um armazenamento vazio devolve "Task not found". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Com a variação aleatória desativada e um relógio falso, o cliente aguarda exatamente os intervalos sugeridos (250 ms e, em seguida, 1000 ms enquanto aguarda dados). Cada pedido `tasks/*` inclui o ID da tarefa em `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Prática: a variação aleatória só acrescenta tempo e fica abaixo de 10%. Sem uma sugestão, o atraso duplica até aos 30 segundos. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Um cabeçalho `Mcp-Name` incorreto ou em falta devolve HTTP 400 e `-32020`. O cabeçalho correto devolve a tarefa. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` responde a `approval-1`, e a tarefa retoma e termina. As chaves desconhecidas e repetidas são ignoradas. |
| `test_declined_input_completes_with_tool_error_not_failed` | Uma aprovação recusada termina com o estado `completed` com `isError: true`, não com `failed`. |
| `test_completed_task_carries_the_tool_result` | Uma tarefa concluída contém o resultado da ferramenta. Uma tarefa em curso ainda não tem resultado. |
| `test_failed_task_carries_the_json_rpc_error` | Uma tarefa que falhou contém `-32603` e uma mensagem de estado. `final_result` lança esse erro. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Após a confirmação de cancelamento, a tarefa continua `working`. Só fica `cancelled` depois do passo seguinte. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Cancelar uma tarefa terminada mantém-na `completed`. Uma tarefa à espera de dados é cancelada imediatamente. |
| `test_different_principal_is_denied_the_handle` | Um utilizador diferente, mesmo com o ID correto da tarefa, recebe "Task not found" dos três métodos de tarefa. A tarefa do proprietário continua até à conclusão. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Os IDs de tarefa desconhecidos e expirados devolvem `-32602`, e uma tarefa expirada é eliminada. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | O registo confirmado enviou 2026-07-28 em todos os pedidos. Uma versão desatualizada ou a ausência de `Mcp-Name` é detetada. |
| `test_fresh_capture_matches_the_committed_trace` | Uma nova captura corresponde ao registo confirmado. |
| `test_documented_client_resumes_in_new_processes` | `client.py` é executado em subprocessos reais, apresenta o relatório mostrado anteriormente e remove o diretório de estado. |

## Resolução de problemas

| Sintoma | Causa e solução |
| --- | --- |
| `-32021` "Client did not declare required extension" | O pedido não declarou `io.modelcontextprotocol/tasks`. Passe `extensions=[TasksClientExtension()]` a `Client`. A declaração é feita por pedido, pelo que cada pedido de tarefa tem de a incluir. |
| `-32602` "Failed to retrieve task: Task not found" | O ID está incorreto, a tarefa pertence a outro utilizador ou o servidor foi iniciado com um ficheiro `--db` diferente. |
| `-32602` "Failed to retrieve task: Task has expired" | O TTL de 15 minutos da tarefa expirou. Inicie uma nova tarefa. |
| HTTP 400 com `-32020` | `Mcp-Name` não corresponde a `params.taskId`. Envie os modelos de pedido de tarefa de `client.py`, que definem o cabeçalho por si. |
| `UnexpectedClaimedResult` | Chamou `session.call_tool` num resultado de tarefa sem `allow_claimed=True`. Utilize `Client.call_tool`, ou passe `allow_claimed=True` e trate o identificador manualmente. |
| `test_fresh_capture_matches_the_committed_trace` falha após uma atualização do SDK | O trace regista o nome e a versão do cliente do SDK. Gere-o com `python -W error wire_trace.py` e reveja as diferenças. |

## O que isto substitui

A especificação de 2025-11-25 incluía um utilitário experimental de
[tarefas](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
no protocolo principal. Utilizava um `task` parâmetro no pedido, um método bloqueante
`tasks/result` método, e `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) transferiu
as tarefas para esta extensão e alterou o desenho:

- O servidor decide, para cada pedido, se devolve uma tarefa. O cliente apenas
  declara que consegue processar uma.
- `tasks/get` devolve o resultado final na própria resposta, pelo que não existe `tasks/result`.
- Não existe `tasks/list`, pelo que um chamador não consegue descobrir as tarefas de outro
  tarefas.
- A entrada durante a execução utiliza `inputRequests` e `tasks/update`, as mesmas estruturas
  que os pedidos com várias rondas.

A extensão não é compatível ao nível do protocolo com a versão experimental. Não
copie versões anteriores de `tasks/result` nem `tasks/list` exemplos para uma implementação atual. O servidor deste laboratório responde a ambos os métodos com
A implementação. O servidor deste laboratório responde a ambos os métodos com `-32601` Method
not found.

Este laboratório é a continuação prática do parágrafo sobre Tarefas em
[funcionalidades avançadas do protocolo](../mcp-protocol-features/README.md#logging-and-extensions),
que deliberadamente não anuncia o suporte a Tarefas. Para consultar outras extensões Beta, veja
[Extensões Beta](../mcp-beta-extensions/README.md).

## Limitações

Estas partes não foram testadas. Considere-as **NÃO VERIFICADAS**.

- Outras linguagens. Só a solução em Python está documentada aqui.
- OAuth real, TLS e ouvintes de rede. Os testes HTTP utilizam um transporte
  ASGI em memória e tokens de demonstração fixos.
- `notifications/tasks` em `subscriptions/listen`. Um servidor **PODE** enviar
  o estado da tarefa desta forma, mas este laboratório só faz sondagens.
- Limitação da frequência, no servidor, dos clientes que fazem sondagens com maior frequência do que
  `pollIntervalMs`.
- Encaminhamento por `Mcp-Name` em várias instâncias do servidor.
- As `-32601` respostas para `tasks/result` e `tasks/list` foram verificadas
  com um pedido manual, não através de um teste.

## Proveniência das fontes

- [Descrição geral da extensão Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  e [descrição geral das extensões](https://modelcontextprotocol.io/extensions/overview),
  que indica a fase Beta. As fases são definidas por
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Especificação e esquema de Tasks, fixados no `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  e
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: extensão Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  e [SEP-2133: extensões](https://modelcontextprotocol.io/seps/2133-extensions).
- Páginas do Core de 2026-07-28:
  [negociação de extensões](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [códigos de erro](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  e [validação do servidor Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (wheel instalado): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` tratamento),
  `mcp/server/request_state.py` (`authenticated_principal`), e
  `mcp_types/_types.py` (os tipos de tarefa exclusivos de 2025-11-25).

Regresse ao [percurso de aprendizagem do módulo](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->