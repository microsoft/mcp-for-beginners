# Extensão Tasks: retorne uma tarefa, não uma promessa

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Algumas chamadas de ferramentas demoram mais do que um cliente deveria esperar. Com a extensão Tasks,
um servidor pode responder a uma `tools/call` com um identificador de tarefa em vez de
um resultado. Seu cliente salva esse identificador, desconecta-se e consulta novamente mais tarde.
Ele também pode consultar depois de reiniciar.

Pense em uma tarefa como uma ficha de guarda-volumes. Você entrega seu casaco e recebe uma
ficha em vez de esperar no balcão. Você pode sair, voltar levando apenas
a ficha e perguntar se seu casaco está pronto. A ficha não comprova que
o casaco é seu, porém, então o atendente ainda verifica quem você é.

> [!IMPORTANT]
> Tasks é uma **extensão**, oficial do MCP, não faz parte do protocolo principal. A
> [visão geral das extensões](https://modelcontextprotocol.io/extensions/overview)
> a lista como **Beta**, a caminho de se tornar Core (verificado em 2026-12-04; a página
> não informa uma data para essa etapa). Clientes e servidores só a utilizam depois de
> negociá-la. O SDK Python 2.3.0 não tem uma implementação integrada de Tasks.
> Seus únicos tipos de tarefa são os tipos experimentais mais antigos de 2025-11-25. Este laboratório
> implementa por conta própria o contrato de comunicação da extensão, usando os hooks de extensão do SDK:
> na `Extension` e `MethodBinding` no servidor, e `ClientExtension`
> e `ResultClaim` no cliente.

## Objetivos de aprendizagem

- Ativar `io.modelcontextprotocol/tasks` por solicitação e demonstrar que um
  servidor nunca usa Tasks para um cliente que não a ativou.
- Lidar com os dois formatos de resultado de uma ferramenta: um `CallToolResult` imediato
  e uma `CreateTaskResult` com `resultType: "task"`.
- Salvar um identificador de tarefa, reiniciar o cliente e o servidor e consultar o mesmo
  identificador até a conclusão com `tasks/get`.
- Respeitar o intervalo sugerido pelo servidor `pollIntervalMs`e recorrer ao backoff
  com jitter quando o servidor não sugerir um intervalo.
- Responder à solicitação de entrada de uma tarefa durante a execução com `tasks/update`.
- Ler resultados e erros terminais e tratar `tasks/cancel` como uma solicitação
  em vez de uma garantia.
- Negar um identificador de tarefa a outro chamador.
- Aplicar as regras gerais de negociação de extensões do SEP-2133 a qualquer
  extensão, não apenas a Tasks.

## Pré-requisitos

Conclua [solicitações sem estado](../../03-GettingStarted/17-stateless-core/README.md),
[solicitações com várias interações](../../03-GettingStarted/18-multi-round-trip/README.md),
e [recursos avançados do protocolo](../mcp-protocol-features/README.md). A
lição sobre interações múltiplas explica `inputRequests` e `inputResponses`, que
Tasks reutiliza.

| Linguagem | Ambiente de execução | SDK fixado | Instruções |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [solução em Python](solution/python/README.md) |

Não são necessários recursos de nuvem nem credenciais de modelo. A demonstração usa o transporte
stdio. Os testes também executam o servidor por Streamable HTTP, em
memória, com dois chamadores de demonstração. Reserve cerca de 60 a 75 minutos.

## Saiba quando usar uma tarefa

Vários recursos do MCP lidam com a situação "isto vai demorar". Eles respondem a perguntas
diferentes.

| Mecanismo | A pergunta a que responde | Por quanto tempo dura |
| --- | --- | --- |
| Notificações de progresso | "Como está indo esta solicitação?" | Somente enquanto o fluxo de resposta da solicitação estiver aberto. Consulte [recursos avançados do protocolo](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Assinaturas | "Avise-me quando o catálogo mudar." | Somente enquanto um `subscriptions/listen` fluxo estiver aberto. Consulte [assinaturas](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | "Vou consultar novamente mais tarde." | O servidor mantém o estado da tarefa, que sobrevive a uma desconexão até o TTL expirar. |
| Chave de idempotência ou chave de operação | "Você já fez isso?" | Enquanto sua aplicação a armazenar. É uma decisão de projeto da aplicação, não um recurso do MCP. |

Uma chave de idempotência impede que uma chamada repetida repita um efeito colateral. Um ID de tarefa
que uma ferramenta retorna como texto é apenas conteúdo em um resultado comum. Em ambos
os casos, um cliente MCP genérico não pode consultar o resultado, e o servidor nunca
retorna `resultType: "task"`. Com Tasks, o próprio protocolo define o
identificador, o método de consulta, a troca de entrada e os estados terminais, para que
qualquer cliente compatível com a extensão possa acompanhar a tarefa.

## Negociar uma extensão

As extensões seguem as mesmas regras, independentemente de qual você usa. A
[página sobre versionamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
diz:

- Os identificadores de extensão **DEVEM** seguir as `_meta` regras de nomenclatura de chaves, com um prefixo
  obrigatório. Um identificador como `tasks` não é válido por si só.
- Se uma parte oferecer suporte a uma extensão e a outra não, a parte que oferece suporte
  DEVE **ou** voltar ao comportamento do protocolo principal ou rejeitar a solicitação com um erro apropriado.
  com um erro apropriado.
- As extensões **DEVEM** documentar o comportamento alternativo esperado.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) acrescenta que
o prefixo do fornecedor **DEVE** ser um nome de domínio invertido, como
`io.modelcontextprotocol` ou `com.example`. Extensões oficiais usam o prefixo
`io.modelcontextprotocol` .

Em 2026-07-28, não há handshake, então a negociação acontece em cada solicitação.
O cliente declara a extensão no `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

O servidor anuncia o mesmo identificador em `capabilities.extensions` no
seu `server/discover` resultado. O valor `{}` significa "compatível, sem configurações".

Este laboratório documenta o comportamento alternativo da seguinte forma:

| O cliente não declara Tasks e chama... | O servidor... | Por quê |
| --- | --- | --- |
| `generate_report` | Executa o relatório de forma síncrona e retorna um resultado comum completo. | Voltar ao comportamento principal funciona, então o servidor se degrada graciosamente. |
| `generate_report` com `require_approval: true` | Retorna o erro `-32021` com `data.requiredCapabilities.extensions`. | A aprovação durante a execução exige uma tarefa, então o servidor deve rejeitar a solicitação. |
| `tasks/get`, `tasks/update`, ou `tasks/cancel` | Retorna o erro `-32021`. | A especificação Tasks exige isso para clientes que não declararam a extensão. |

O SDK também impõe a regra do prefixo. Definir uma subclasse de `Extension` com um identificador
sem prefixo gera um `TypeError` assim que o Python lê a
classe.

## Como uma tarefa funciona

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

Uma tarefa sempre está em um de cinco estados.

| Status | Terminal | O que `tasks/get` inclui |
| --- | --- | --- |
| `working` | Não | `pollIntervalMs` quando o servidor sugere um |
| `input_required` | Não | `inputRequests`, mantendo todas as solicitações pendentes |
| `completed` | Sim | `result`, o resultado da solicitação original, mesmo quando ela tem `isError: true` |
| `failed` | Sim | `error`, o erro JSON-RPC que encerrou a tarefa |
| `cancelled` | Sim | Nada extra |

## Execute o laboratório

Configure a [solução em Python](solution/python/README.md)e execute isto a partir de
`solution/python`:

```powershell
python -W error client.py
```

O cliente inicia três processos de servidor separados por stdio. Os três usam
o mesmo arquivo SQLite. A saída será semelhante a esta:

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

| Saída | O que isso demonstra |
| --- | --- |
| `protocolVersion` | O cliente e o servidor usaram 2026-07-28. |
| `withoutExtension` | Sem ativar a extensão, a mesma ferramenta retornou um resultado comum. Nenhuma tarefa foi criada. |
| `approvalWithoutExtension` | Uma chamada que não pode ser concluída sem uma tarefa foi rejeitada com `-32021`. |
| `handle` | Depois de ativar a extensão, o servidor retornou um identificador de tarefa. O cliente o salvou e desconectou. |
| `input requested` | Um novo cliente, comunicando-se com um novo processo do servidor, consultou o identificador salvo e descobriu que a tarefa precisava de aprovação. |
| `resumed` | Após a aprovação, a tarefa foi concluída com o mesmo texto do relatório. |

### Leia o rastreamento de comunicação

Uma execução por Streamable HTTP está salva em
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Ela mostra oito interações: `server/discover`, a `tools/call` que retorna uma
tarefa, quatro `tasks/get` consultas, uma `tasks/update`e a `tasks/get`.
Cada solicitação contém `io.modelcontextprotocol/protocolVersion: 2026-07-28`
em `_meta`. Os IDs de tarefa são substituídos por `<taskId>`. Veja a consulta que encontra
a tarefa aguardando entrada:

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

Este trecho omite alguns campos, como `createdAt`, `ttlMs`, o
da elicitação `requestedSchema`e o `_meta`do servidor. Observe que o
`tasks/get` resultado usa `resultType: "complete"`. Somente o `CreateTaskResult`
de `tools/call` usa `"task"`.

Para verificar o rastreamento registrado, execute `python -W error wire_trace.py --check`
a partir de `solution/python`.

## Conheça as regras

Estas regras vêm da
[especificação Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
salvo quando a tabela indicar o contrário. As palavras-chave correspondem exatamente às da especificação.

| Regra | Palavra-chave | Onde aparece no laboratório | Fonte |
| --- | --- | --- | --- |
| Um servidor retorna `CreateTaskResult` a um cliente que não incluiu a extensão nessa solicitação | **NÃO DEVE** | `intercept_tool_call` verifica primeiro as extensões declaradas na solicitação. | [Negociação de capacidades][spec-negotiation] |
| Um servidor retorna `CreateTaskResult` a seu critério, por solicitação | **PODE** | `word_count` sempre responde imediatamente. `generate_report` retorna uma tarefa. | [Negociação de capacidades][spec-negotiation] |
| Um cliente que declara a extensão está preparado para lidar com `CallToolResult` ou `CreateTaskResult` | **DEVE** | `TasksClientExtension` declara `resultType: "task"`. | [Negociação de capacidades][spec-negotiation] |
| Um servidor que não consegue atender um cliente que não declarou a extensão sem uma tarefa retorna `-32021` e nomeia a extensão | **DEVE** | `require_approval` sem ativação explícita | [Negociação de capacidades][spec-negotiation] |
| `resultType` é `"task"` em `CreateTaskResult` e nunca em qualquer outro resultado | **DEVE**, **NÃO DEVE** | Os identificadores usam `"task"`. `tasks/*` os resultados usam `"complete"`. | [Resultados polimórficos][spec-polymorphic] |
| Um servidor retorna `CreateTaskResult` somente depois que a tarefa é criada de forma durável | **NÃO DEVE** | A transação de inserção no SQLite é confirmada antes de o identificador ser retornado. | [Criação de tarefas][spec-creation] |
| Os clientes respeitam `pollIntervalMs`, que pode mudar durante uma tarefa | **DEVERIA**, **PODE** | `TaskClient.wait` usa o intervalo mais recente: 250 ms durante o processamento, 1000 ms enquanto aguarda entrada. | [Consulta de tarefas][spec-polling] |
| Os clientes persistem os IDs de tarefa para que a consulta possa ser retomada após uma reinicialização | **DEVERIA** | `save_handle` e `load_handle` | [Consulta de tarefas][spec-polling] |
| Para `input_required`, `inputRequests` contém todas as solicitações pendentes | **DEVE** | `tasks/get` retorna `approval-1` até que seja respondida. | [Consulta de tarefas][spec-polling] |
| Os clientes tratam cada entrada de `inputRequests` como a solicitação autônoma equivalente | **DEVE** | A política de resposta padrão, `decline_all`, recusa qualquer coisa que uma pessoa não tenha revisado. | [Solicitações de atualização de tarefas][spec-update] |
| Cada chave de `inputRequests` é única durante todo o ciclo de vida da tarefa | **DEVE** | `approval-1` é emitida uma vez. O cliente responde a cada chave uma vez. | [Solicitações de atualização de tarefas][spec-update] |
| Um servidor confirma `tasks/update` com um resultado vazio e ignora as chaves que não estão pendentes | **DEVE**, **DEVERIA** | Chaves desconhecidas e repetidas são confirmadas, mas não têm efeito. | [Solicitações de atualização de tarefa][spec-update] |
| O cancelamento usa `tasks/cancel`e nunca `notifications/cancelled` | **NÃO DEVE** | `TaskClient.cancel` | [Cancelamento de tarefa][spec-cancel] |
| Após a confirmação do cancelamento, o status pode continuar como `working` e pode terminar em um estado diferente de `cancelled` | **PODE** | Uma tarefa em andamento para na próxima etapa. Uma tarefa concluída permanece `completed`. | [Cancelamento de tarefa][spec-cancel] |
| `failed` nunca é usado para um resultado de ferramenta com `isError: true`. Uma tarefa com falha inclui `error`, e deveria incluir `statusMessage` | **NÃO DEVE**, **DEVE**, **DEVERIA** | Uma aprovação recusada é `completed` com `isError`. Uma falha do renderizador é `failed` com `-32603`. | [Erros de execução de tarefas][spec-exec-errors] |
| Em HTTP Streamable, o cliente define `Mcp-Name` como `params.taskId` para `tasks/get`, `tasks/update`, e `tasks/cancel` | **DEVE** | Os modelos de solicitação definem `name_param = "taskId"`, então o SDK preenche o cabeçalho. | [Cabeçalhos de roteamento][spec-routing] |
| Um `taskId` inválido ou desconhecido retorna `-32602` | **DEVE** para `tasks/get`, **DEVERIA** para atualização e cancelamento | Os três métodos retornam `-32602` "Falha ao recuperar a tarefa: tarefa não encontrada". | [Erros de protocolo][spec-protocol-errors] |
| Um cliente que não declarou a extensão e envia `tasks/get`, `tasks/update`, ou `tasks/cancel` recebe `-32021` | **DEVE** | `_load` chama o `require_client_extension`. | [Erros de protocolo][spec-protocol-errors] |
| Os IDs de tarefa têm entropia suficiente para que terceiros não consigam adivinhá-los | **DEVE** | `secrets.token_urlsafe(32)` | [Considerações de segurança][spec-security] |
| Um servidor autentica e autoriza cada solicitação de tarefa | **DEVE** | Cada tarefa é armazenada com seu proprietário e carregada somente para esse proprietário. | [Considerações de segurança][spec-security] |
| Após o TTL, um servidor pode marcar uma tarefa como `failed` e excluí-la | **PODE** | O laboratório exclui uma tarefa expirada e retorna `-32602` "A tarefa expirou". | [Consulta de tarefas][spec-polling] |
| Em HTTP, um servidor rejeita um cabeçalho `Mcp-Name` que não corresponde ao corpo com HTTP 400 e `-32020` | **DEVE** (principal) | `check_routing_header` | [Validação do servidor HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Prática neste laboratório

Essas escolhas não são requisitos da especificação. São práticas de engenharia que
tornam o laboratório mais seguro ou mais fácil de acompanhar.

- **Mesmo erro para a tarefa de outro chamador.** A especificação exige uma
  verificação de autorização em cada solicitação de tarefa, mas não define um erro para um
  chamador incorreto. O laboratório retorna o mesmo erro de `-32602` "Tarefa não encontrada" que retornaria
  para uma tarefa inexistente, para que um chamador não descubra se a tarefa de outra pessoa
  existe.
- **Retirada exponencial com jitter.** Quando o servidor sugere um intervalo, o cliente
  espera esse tempo mais até 10% de jitter aleatório, o que distribui a carga entre muitos
  clientes. Sem uma sugestão, o intervalo aumenta de 1 segundo até no máximo 30
  segundos.
- **`Mcp-Name` validação para `tasks/*`.** A tabela de cabeçalhos principal lista
  `Mcp-Name` somente para `tools/call`, `resources/read`, e `prompts/get`, e
  o SDK verifica somente esses métodos. Como a especificação de Tasks faz os clientes
  enviarem `Mcp-Name` para roteamento, o laboratório aplica a regra de validação do servidor principal
  também a `tasks/*` , para que o roteador e o servidor nunca discordem sobre
  a qual tarefa uma solicitação se destina.
- **Um worker sob demanda.** O relatório simulado avança uma etapa cada vez que a
  tarefa é carregada, com base no relógio. Isso mantém os testes determinísticos.
  Um servidor real executa o trabalho em segundo plano ou em uma fila.
- **Armazenamento SQLite.** SQLite é suficiente para comprovar que uma tarefa sobrevive a uma
  reinicialização. Uma implantação com várias instâncias de servidor precisa de armazenamento compartilhado,
  ou de roteamento por `Mcp-Name` para a instância que contém a tarefa.
- **Um principal local em stdio.** Stdio não tem autenticação, então cada tarefa
  stdio pertence ao usuário local. Em HTTP, as tarefas pertencem ao chamador
  autenticado.
- **Tokens de demonstração fixos.** Os testes HTTP aceitam `alice-token` e
  `bob-token`. Um servidor real valida os tokens emitidos por um servidor de
  autorização.

> [!WARNING]
> Um ID de tarefa não comprova que o chamador tem permissão para ver a tarefa. A especificação
> permite que um servidor trate IDs de tarefa como tokens bearer para o estado armazenado por ele, mas
> ainda exige uma verificação de autenticação e autorização em cada solicitação de
> tarefa. Associe cada tarefa ao chamador que a criou.

## Entenda o servidor

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) define uma classe de extensão.
`intercept_tool_call` é executado antes do tratamento normal de ferramentas do SDK, então pode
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

`methods()` registra `tasks/get`, `tasks/update`, e `tasks/cancel` como
`MethodBinding` objetos que o SDK disponibiliza somente na versão de protocolo
2026-07-28. Cada método de tarefa carrega a tarefa da mesma forma, nesta ordem:

1. Verifique se `Mcp-Name` corresponde a `params.taskId` em HTTP.
2. Verifique se esta solicitação declarou a extensão.
3. Carregue a tarefa somente para o chamador que é seu proprietário.
4. Exclua a tarefa e retorne um erro se o TTL tiver expirado.
5. Avance o trabalho simulado até o horário atual.

`tasks/cancel` apenas registra a intenção. Uma tarefa em andamento para no próximo
limite entre etapas. Uma tarefa aguardando entrada não tem trabalho em andamento, então é
cancelada imediatamente. Uma tarefa que já terminou mantém seu estado terminal.

O laboratório não implementa `tasks/result` nem `tasks/list`. Eles pertencem à
API experimental de tarefas mais antiga e não existem nesta extensão.

## Entenda o cliente

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) oferece duas maneiras de usar uma tarefa.

- **Transparente.** `TasksClientExtension` declara a extensão e reivindica
  resultados com `resultType: "task"`. `Client.call_tool` e então consulta a tarefa
  para você e retorna o `CallToolResult`final, para que seu código tenha a mesma aparência
  de uma chamada que nunca usou uma tarefa.
- **Explícito.** `session.call_tool(..., allow_claimed=True)` retorna o identificador
  bruto. Salve-o e, mais tarde, passe-o para `TaskClient.wait`, que consulta a tarefa, responde
  a cada solicitação de entrada uma vez e retorna o estado terminal.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` converte uma tarefa terminal no que `tools/call` teria sido
retornado. Ele gera `MCPError` para `failed` e `TaskCancelledError` para
`cancelled`.

> [!NOTE]
> A demonstração aprova automaticamente a solicitação de entrada para que possa ser executada sem
> você. Em um host real, mostre a elicitação a uma pessoa, assim como faria com uma
> solicitação `elicitation/create` direta. Uma tarefa não é um canal de maior confiança.

## Verifique o comportamento

Em [`solution/python`](solution/python/README.md), execute os 21 testes em
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

A maioria dos testes também verifica um caso negativo, então eles falham pelo motivo correto se
o comportamento apresentar problemas.

| Teste | O que comprova |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Sem adesão explícita, a chamada retorna um resultado completo e o armazenamento de tarefas permanece vazio. A mesma chamada com adesão explícita cria uma tarefa. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, e `tasks/cancel` de um cliente que não declarou a extensão retornam `-32021` e identificam a extensão. O cancelamento rejeitado não tem efeito. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Uma chamada que não pode ser executada sem uma tarefa é rejeitada, e nenhuma tarefa é criada. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` anuncia a extensão em 2026-07-28. Um identificador sem prefixo é recusado. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Um cliente que aderiu recebe um resultado imediato de `word_count` e uma tarefa de `generate_report`. Argumentos inválidos retornam um erro de ferramenta, não uma tarefa. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` retorna o resultado final de uma tarefa. |
| `test_task_survives_client_and_server_restart` | Um novo servidor e um novo cliente no mesmo arquivo SQLite retomam o identificador salvo até a conclusão. O identificador salvo não contém proprietário. Um armazenamento vazio retorna "Tarefa não encontrada". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Com o jitter desativado e um relógio falso, o cliente espera exatamente os intervalos sugeridos (250 ms e, em seguida, 1000 ms enquanto aguarda entrada). Cada solicitação `tasks/*` carrega o ID da tarefa em `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Prática: o jitter só acrescenta tempo e permanece abaixo de 10%. Sem uma sugestão, o atraso dobra até 30 segundos. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Um cabeçalho `Mcp-Name` incorreto ou ausente retorna HTTP 400 e `-32020`. O cabeçalho correto retorna a tarefa. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` responde `approval-1`, e a tarefa retoma a execução e é concluída. Chaves desconhecidas e repetidas são ignoradas. |
| `test_declined_input_completes_with_tool_error_not_failed` | Uma aprovação recusada termina como `completed` com `isError: true`, não como `failed`. |
| `test_completed_task_carries_the_tool_result` | Uma tarefa concluída contém o resultado da ferramenta. Uma tarefa em andamento ainda não tem resultado. |
| `test_failed_task_carries_the_json_rpc_error` | Uma tarefa com falha contém `-32603` e uma mensagem de status. `final_result` gera esse erro. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Após a confirmação do cancelamento, a tarefa continua `working`. Ela só é `cancelled` após a próxima etapa. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Cancelar uma tarefa concluída a mantém `completed`. Uma tarefa aguardando entrada é cancelada imediatamente. |
| `test_different_principal_is_denied_the_handle` | Um chamador diferente com o ID de tarefa correto recebe "Tarefa não encontrada" dos três métodos de tarefa. A tarefa do proprietário ainda é concluída. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | IDs de tarefa desconhecidos e expirados retornam `-32602`, e uma tarefa expirada é excluída. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | O registro de referência enviou 2026-07-28 em cada solicitação. Uma versão rebaixada ou um `Mcp-Name` ausente é detectado. |
| `test_fresh_capture_matches_the_committed_trace` | Uma nova captura corresponde ao registro de referência. |
| `test_documented_client_resumes_in_new_processes` | `client.py` é executado em subprocessos reais, imprime o relatório mostrado anteriormente e remove seu diretório de estado. |

## Solução de problemas

| Sintoma | Causa e solução |
| --- | --- |
| `-32021` "O cliente não declarou a extensão obrigatória" | A solicitação não declarou `io.modelcontextprotocol/tasks`. Passe `extensions=[TasksClientExtension()]` para `Client`. A declaração é por solicitação, então cada solicitação de tarefa deve incluí-la. |
| `-32602` "Falha ao recuperar a tarefa: tarefa não encontrada" | O ID está incorreto, a tarefa pertence a outro chamador ou o servidor foi iniciado com um arquivo `--db` diferente. |
| `-32602` "Falha ao recuperar a tarefa: a tarefa expirou" | O TTL de 15 minutos da tarefa expirou. Inicie uma nova tarefa. |
| HTTP 400 com `-32020` | `Mcp-Name` não corresponde a `params.taskId`. Envie os modelos de solicitação de tarefa de `client.py`, que definem o cabeçalho para você. |
| `UnexpectedClaimedResult` | Você chamou `session.call_tool` em um resultado de tarefa sem `allow_claimed=True`. Use `Client.call_tool`, ou passe `allow_claimed=True` e gerencie o identificador por conta própria. |
| `test_fresh_capture_matches_the_committed_trace` falha após uma atualização do SDK | O rastreamento registra o nome e a versão do cliente do SDK. Regenere-o com `python -W error wire_trace.py` e revise o diff. |

## O que isso substitui

A especificação 2025-11-25 tinha um recurso experimental
[utilitário de tarefas](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
no protocolo principal. Ele usava um `task` parâmetro na solicitação, um método bloqueante
`tasks/result` método, e `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) moveu
as tarefas para esta extensão e mudou o design:

- O servidor decide, por solicitação, se retorna uma tarefa. O cliente apenas
  declara que pode lidar com uma.
- `tasks/get` retorna o resultado final em linha, então não há `tasks/result`.
- Não há `tasks/list`, então um chamador não pode descobrir as
  tarefas de outro chamador.
- A entrada durante a execução usa `inputRequests` e `tasks/update`, as mesmas estruturas
  que as solicitações com várias rodadas.

A extensão não é compatível no nível do protocolo com a versão experimental. Não
copie exemplos antigos `tasks/result` nem `tasks/list` em uma
implementação atual. O servidor deste laboratório responde aos dois métodos com `-32601` Método
não encontrado.

Este laboratório é a continuação prática do parágrafo Tasks em
[recursos avançados do protocolo](../mcp-protocol-features/README.md#logging-and-extensions),
que deliberadamente não anuncia Tasks. Para outras extensões Beta, consulte
[extensões Beta](../mcp-beta-extensions/README.md).

## Limitações

Estas partes não foram exercitadas. Considere-as **NÃO VERIFICADAS**.

- Outras linguagens. Somente a solução em Python está documentada aqui.
- OAuth real, TLS e listeners de rede. Os testes HTTP usam um transporte
  ASGI em memória e tokens de demonstração fixos.
- `notifications/tasks` por `subscriptions/listen`. Um servidor **PODE** enviar
  o status da tarefa dessa forma, mas este laboratório só faz polling.
- Limitação de taxa no servidor para clientes que fazem polling mais rápido do que
  `pollIntervalMs`.
- Roteamento por `Mcp-Name` entre várias instâncias do servidor.
- As `-32601` respostas para `tasks/result` e `tasks/list` foram verificadas
  com uma solicitação manual, não por um teste.

## Procedência das fontes

- [Visão geral da extensão Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  e [visão geral das extensões](https://modelcontextprotocol.io/extensions/overview),
  que indica o estágio Beta. Os estágios são definidos por
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Especificação Tasks e esquema, fixados no `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  e
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: extensão Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  e [SEP-2133: Extensões](https://modelcontextprotocol.io/seps/2133-extensions).
- Páginas do Core 2026-07-28:
  [negociação de extensões](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [códigos de erro](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  e [validação de servidor Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (wheel instalado): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` tratamento),
  `mcp/server/request_state.py` (`authenticated_principal`), e
  `mcp_types/_types.py` (os tipos de tarefa exclusivos de 2025-11-25).

Voltar para o [percurso de aprendizado do módulo](../README.md#lessons-and-sample-projects).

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
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->