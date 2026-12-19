# Novas tentativas seguras para ferramentas MCP: um padrão de sidecar de confiabilidade

A ausência de uma resposta não significa que a ação não ocorreu. Uma ferramenta de chamados de suporte
pode criar um chamado `T-0001` e depois perder a conexão antes que o cliente veja
o resultado. Se o cliente tentar novamente sem verificar, poderá criar `T-0002`.

Esta lição mostra como reconhecer esse resultado incerto, manter uma identidade estável
para a ação pretendida e consultar o sistema de chamados antes de tentar
novamente. O exercício de Python que acompanha a lição é executado localmente com a biblioteca padrão
e o SQLite.

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermediário. **Duração:** 60–120 minutos, sem incluir configuração e downloads.
Esta trilha opcional segue as [práticas recomendadas de desenvolvimento do MCP](../README.md);
e conclui primeiro a consulta à documentação. Você deve saber ler Python,
executar comandos e reconhecer ferramentas MCP e objetos JSON. Não é necessária uma conta na nuvem
nem uma chave de API de modelo.

## Objetivos de aprendizagem

Ao final desta lição, você será capaz de:

- Explicar por que perder uma resposta não comprova que uma gravação falhou.
- Distinguir uma chave de operação de um ID de solicitação, tarefa ou chamado.
- Usar os testes fornecidos para comparar uma nova tentativa sem verificação com uma tentativa protegida.
- Decidir quando reconciliar um resultado e quando parar, em vez de tentar novamente.
- Diferenciar a recuperação de protocolo para tarefas, assinaturas e progresso
  da recuperação do seu próprio sidecar.

## Por que um tempo limite significa “resultado desconhecido”

Suponha que o cliente chame `create_support_ticket` com a chave de operação
`op-login-ticket-0001`. Uma chave de operação é um identificador estável de uma
ação pretendida, reutilizado se for necessário tentar essa ação novamente:

```mermaid
sequenceDiagram
    participant Client
    participant Tool as MCP tool
    participant Store as Operation store
    participant Tickets as Ticket system

    Client->>Tool: Create (op-login-ticket-0001)
    Tool->>Store: Claim key
    Store-->>Tool: Claimed
    Tool->>Tickets: Create ticket
    Tickets-->>Tool: Committed T-0001
    Tool--xClient: Reply lost
    Client->>Tool: Retry same key
    Tool->>Store: Read claim
    Tool->>Tickets: Find by key
    Tickets-->>Tool: Found T-0001
    Tool->>Store: Save verified result
    Tool-->>Client: Return T-0001
```

A conexão falha depois que o chamado é confirmado, mas antes que o resultado chegue.
O cliente sabe apenas que a resposta não chegou. Ele não sabe se o
chamado não existe. Reutilizar a chave de operação permite que a ferramenta encontre e retorne
`T-0001` em vez de criar `T-0002`.

## O que um sidecar de confiabilidade faz

Um sidecar de confiabilidade é um código de aplicação que mantém o estado de recuperação junto de uma
ferramenta. Pode ser uma biblioteca, um middleware, um serviço com banco de dados ou simplesmente
parte da implementação da ferramenta. Não precisa ser um processo separado
e não é um recurso do protocolo MCP.

O sidecar tem quatro funções:

1. salvar a ação pretendida antes de chamar o sistema externo;
2. permitir que apenas um worker reivindique essa ação;
3. guardar estado suficiente para se recuperar após uma falha; e
4. consultar o sistema externo quando o resultado for incerto.

No MCP `2026-07-28`, o MCP não tem
uma sessão no nível do protocolo; portanto, a chave de operação é um argumento comum da ferramenta
respaldado pelo estado durável da aplicação. O mesmo padrão também funciona com versões
anteriores do MCP.

## Quatro IDs que resolvem problemas diferentes

Esses identificadores estão relacionados, mas não são intercambiáveis:

| Identificador | O que identifica | Sobrevive a uma nova tentativa? |
| --- | --- | --- |
| ID JSON-RPC | Uma solicitação e resposta | Não; use um novo ID de solicitação |
| ID de tarefa MCP | Uma tarefa de longa duração | Sim; mantenha-o para consultar o status |
| Chave de operação | Uma ação pretendida | Sim; reutilize-a para essa ação |
| ID do chamado | O resultado armazenado | Sim; retorne-o após a verificação |

Notificações de progresso e contexto de rastreamento ajudam você a observar uma solicitação.
O cancelamento solicita que o trabalho pare. Nenhum desses recursos impede um chamado duplicado.

## Crie a proteção

Crie a chave de operação antes da primeira chamada da ferramenta e salve-a junto com o
fluxo de trabalho. Todas as tentativas de criar o mesmo chamado pretendido usam a mesma chave:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Um chamado pretendido diferente recebe uma nova chave. Em produção, gere um valor opaco e
difícil de adivinhar, em vez de incluir dados do cliente na chave.

Veja uma proposta de definição de ferramenta MCP para um adaptador em torno do auxiliar.
O exercício abaixo chama métodos comuns de Python: ele não registra essa
definição, não valida esses esquemas nem expõe um endpoint MCP pelo protocolo.

```json
{
  "name": "create_support_ticket",
  "title": "Create support ticket",
  "description": "Creates or recovers one support ticket for an operation key.",
  "inputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "operation_key": {
        "type": "string",
        "minLength": 16,
        "maxLength": 128,
        "description": "Stable key reused for the same intended action."
      },
      "title": {
        "type": "string",
        "minLength": 1,
        "maxLength": 200
      }
    },
    "required": ["operation_key", "title"],
    "additionalProperties": false
  },
  "outputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "ticket_id": {
        "type": "string"
      },
      "operation_key": {
        "type": "string"
      },
      "status": {
        "type": "string",
        "const": "verified"
      }
    },
    "required": ["ticket_id", "operation_key", "status"],
    "additionalProperties": false
  }
}
```

A identidade do chamador autenticado vem do contexto do servidor, não de
uma entrada de ferramenta fornecida pelo modelo. Delimite cada operação armazenada por:

- esse chamador, locatário ou conta de serviço;
- o nome e a versão da ferramenta; e
- um hash das entradas normalizadas que definem a ação externa.

O hash de entrada responde a uma pergunta simples: “Esta nova tentativa está pedindo o mesmo
chamado?” Se a chave já pertencer a um título diferente, rejeite a chamada.
Retornar um resultado anterior para uma entrada alterada ocultaria um erro de contrato.

Salve a reivindicação com uma única operação atômica no banco de dados. “Atômica” significa que dois workers
não podem observar um registro vazio e ambos se tornarem responsáveis por ele. Um bloqueio local ao processo
não basta quando outra instância do servidor pode receber a nova tentativa.

O fluxo de trabalho cria a chave enquanto a ação está `planned`. Em seguida, o exemplo
persiste estes estados:

- `claimed`: um worker reservou a operação;
- `completed`: o sistema de chamados retornou um resultado; e
- `verified`: uma leitura do sistema de chamados confirma o resultado.

Uma falha pode deixar o estado armazenado em `claimed` mesmo depois que o chamado foi
criado. Trate toda reivindicação não terminal como incerta até que evidências externas
resolvam a situação. Não suponha que `claimed` significa “nada aconteceu”.

## Recupere antes de tentar novamente

Quando uma chamada de ferramenta falhar, determine o que se sabe antes de enviar outra gravação
externa:

```mermaid
flowchart TD
    A[Tool call failed] --> B{Before the external call?}
    B -- Yes --> C[Fix the cause; retry only when appropriate]
    B -- No or unsure --> D[Check the ticket system]
    D --> E{What was found?}
    E -- One match --> F[Verify and return it]
    E -- Proven absent --> G{Is another attempt safe?}
    G -- Yes --> H[Retry with the same key]
    G -- No --> I[Stop for review]
    E -- Unknown/conflict --> I
```

Uma validação que falha antes de a API de chamados ser chamada é uma falha conhecida.
Não tente novamente com a mesma entrada inválida: corrija-a primeiro. Se a correção alterar
o chamado pretendido, crie uma nova chave para essa nova ação.

Se a solicitação talvez tenha chegado ao sistema de chamados, reconcilie-a primeiro.
Reconciliação significa comparar a reivindicação salva com o registro de chamados
autoritativo. Retorne o chamado existente quando for encontrado exatamente um registro correspondente.
Tente novamente somente quando for possível confirmar que o chamado está ausente e o contrato do sistema
posterior tornar segura outra tentativa.

“Não encontrado” nem sempre é conclusivo. Um provedor com pesquisa eventualmente consistente
pode exigir uma espera limitada e outra verificação. Se não for possível pesquisar o sistema, se ele apresentar
resultados conflitantes ou se não for possível deduplicar outra tentativa com segurança,
pare e informe `outcome unknown`. Às vezes, parar nesse ponto é chamado de
“falhar de forma fechada”: o fluxo de trabalho se recusa a adivinhar.

## Evidências, tarefas e cancelamento

Uma resposta da ferramenta informa o que a ferramenta relatou. Um ponto de verificação armazenado informa o que o
fluxo de trabalho registrou. A evidência mais forte vem do sistema que detém o
resultado: neste exemplo, uma leitura do sistema de chamados que encontra exatamente um
chamado correspondente.

Adapte a evidência ao risco. O ID de mensagem de um provedor pode bastar para uma notificação
de baixo risco. Pagamentos, implantações e ações destrutivas podem
exigir evidências do status do provedor, do livro-razão ou de uma revisão manual.

A extensão MCP Tasks complementa esse padrão para trabalhos de longa duração. Um ID de tarefa
permite que o cliente retome a consulta do status após uma desconexão, mas não identifica
nem deduplica o chamado em si. Quando Tasks é usado, as identidades se conectam
assim:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

O cancelamento é cooperativo, não um rollback. O chamado ainda pode ser criado
depois que o cancelamento é confirmado; portanto, um resultado incerto ainda precisa ser
reconciliado.

## Recupere-se de cada forma de espera

Um sidecar responde a uma pergunta: minha gravação foi realizada? O MCP 2026-07-28 oferece ao
cliente outras três maneiras de esperar pelo trabalho, e cada uma falha de forma diferente. Nenhuma
delas responde a essa pergunta por você:

| Padrão | Mecanismo MCP | Fluxo usado | Quem inicia | O que acontece em caso de falha | O que o cliente faz em seguida | Laboratório |
| --- | --- | --- | --- | --- | --- | --- |
| **Perguntar novamente mais tarde** | A extensão Tasks, `io.modelcontextprotocol/tasks`: uma extensão Beta da qual você opta por participar, não parte do protocolo principal. Uma chamada retorna um ID de tarefa para consultar com `tasks/get`. | Nenhum fluxo permanece aberto. Cada consulta é uma solicitação própria. | O cliente declara a extensão. O servidor decide, para cada solicitação, se retorna uma tarefa. | Um `tasks/cancel` é confirmado enquanto a tarefa ainda está `working`. | Mantenha o ID da tarefa junto da chave de operação. Após um cancelamento, reconcilie antes de gravar novamente. | [Laboratório de Tasks](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Avise-me quando o catálogo mudar** | Principal `subscriptions/listen`. | O fluxo de resposta de longa duração da solicitação de escuta. | O cliente, especificando os tipos de notificação desejados. | O fluxo termina sem resultado. Uma alteração feita enquanto ele estava inativo não é reproduzida. | Inicie a escuta novamente com um novo ID de solicitação e, em seguida, leia outra vez o registro do qual você depende. | [Laboratório de assinaturas](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Informe-me sobre o andamento desta solicitação** | Principal `notifications/progress` da solicitação `progressToken`. | O fluxo de resposta dessa solicitação. | O cliente, enviando um `progressToken`. O servidor decide se informa. | A resposta se perde depois que a gravação é executada. | Envie uma nova solicitação com um novo ID de solicitação e a **mesma** chave de operação. | [Laboratório de assinaturas](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Mantenha as duas camadas separadas:

- **Os mecanismos do protocolo** determinam qual solicitação, fluxo ou identificador você usa em seguida.
  Uma resposta perdida não pode ser retomada: “Um fluxo de resposta interrompido perde a
  solicitação em andamento; os clientes **DEVEM** reenviá-la como uma nova solicitação com um novo ID de
  solicitação” ([registro de alterações](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Para continuar recebendo alterações depois que um fluxo de escuta cair, você abre um novo,
  e um ID de tarefa permite consultar novamente.
- **A recuperação local do sidecar** é uma prática de engenharia: a chave de operação, a
  reivindicação atômica, a reconciliação com o sistema de registro e a interrupção quando
  o resultado é desconhecido. Só essa camada impede que uma nova tentativa crie
  `T-0002`. Ela é executada no seu código, independentemente do que o protocolo faça.

Os rastros abaixo vêm de execuções reais dos laboratórios usando transportes em memória, então
não mostram uma queda real de rede. A
[lição sobre streaming em tempo real](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
mostra cada um na íntegra, com os comandos que os capturam e verificam.
Cada trecho mostra uma linha por mensagem, com `->` para cliente para servidor, `<-`
para servidor para cliente, `XX` para uma resposta descartada pelo retransmissor de teste e `#` para o que
o aplicativo cliente viu. Os trechos omitem `jsonrpc`, metadados da solicitação e
alguns campos de resultado; essa lição lista todas as omissões.

### Uma confirmação de cancelamento não é um rollback

De [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
em que `<taskId>` oculta um ID aleatório:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**O que mostra:** o servidor confirmou o cancelamento e a consulta seguinte ainda
mostrou `working`. A
[especificação Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
diz que o status "**PODE** permanecer `working` (ou assumir outro status não terminal)
após a confirmação e **PODE** por fim chegar a um status terminal diferente de
`cancelled` se o trabalho tiver sido concluído antes que o cancelamento pudesse surtir efeito.” Se
esse trabalho fosse uma gravação de chamado, ainda seria necessário reconciliar.

### Uma alteração perdida não é reproduzida

De [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
depois que o fluxo de escuta de `A`da conexão `listen-1` caiu:

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**O que mostra:** o novo fluxo tem um novo ID e uma nova confirmação, mas
a gravação feita enquanto não havia nenhum fluxo aberto só chega por meio da leitura.
Trate uma notificação como um aviso para ler o sistema de registro, não como um
registro de alterações.

### Uma resposta perdida exige a mesma chave de operação

De [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
em que o retransmissor de teste descarta a resposta de uma solicitação com chave `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**O que mostra:** esta é a `T-0001` história em mensagens MCP reais. A gravação
foi executada antes de a resposta se perder. A nova tentativa é uma nova solicitação, (ID 4) com a mesma
chave de operação; por isso, o servidor retorna o resultado original em vez de adicionar uma
segunda tarefa. `-32001` é o código de tempo limite do próprio SDK de Python, não um erro da especificação.

## Execute o exercício de injeção de falhas

O exemplo usa dois arquivos SQLite: um representa o armazenamento de operações e o
outro representa o sistema externo de chamados. Não há uma transação que abranja
os dois arquivos. A falha é injetada depois que o chamado é confirmado, mas antes de o
sidecar registrar a conclusão.

O método Python direto aceita `caller_id` como substituto para o contexto do
servidor autenticado. Não adicione `caller_id` ao esquema de entrada MCP controlado pelo modelo
.

Preveja o resultado antes de executar os testes:

| Caminho | Resultado após nova tentativa | Quantidade de chamados |
| --- | --- | --- |
| Nova tentativa sem verificação | Cria `T-0002` depois de perder a resposta para `T-0001` | 2 |
| Repetição protegida | Localiza e retorna `T-0001` | 1 |

Instale o Python 3.13 com seu módulo padrão `sqlite3` . No diretório raiz do repositório, execute:
No Windows, os mesmos comandos funcionam no PowerShell; se necessário, substitua

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

por
`python` . O comando termina com `py -3.13`. `Ran 6 tests` Ele cria arquivos SQLite temporários e os remove após os testes. `OK`.
Se o Python não for encontrado, instale o Python 3.13 e reabra o terminal. Se o comando informar

, use uma instalação do Python que
inclua o SQLite. Se nenhum teste for encontrado, verifique se o diretório atual é `No module named 'sqlite3'`e execute o comando novamente.
Os seis testes mostram que:
`08-BestPractices/reliability-sidecars/python` uma repetição cega cria uma duplicata;

a perda da resposta seguida de uma reinicialização recupera um ticket a partir de uma reivindicação durável;

1. uma repetição verificada reutiliza o resultado salvo;
2. uma entrada alterada ou evidência externa conflitante é rejeitada;
3. uma reivindicação existente sem evidência externa é interrompida com segurança; e
4. reivindicações concorrentes permitem um único proprietário sem regredir um resultado verificado.
5. Abra o exemplo:
6. Implementação em Python

Testes determinísticos

- [Rastreie](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [no arquivo de teste:](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

identifique onde a primeira chamada perde sua resposta, onde o sidecar reiniciado `test_guarded_retry_reconciles_after_response_loss` reutiliza a chave e as asserções da contagem de tickets e do estado final. Compare
isso com
. Em seguida, explique por que uma nova
chave para a mesma ação anularia a proteção. `test_naive_retry_repeats_a_committed_effect`Confira sua explicação: a primeira chamada deixa um registro durável de
reivindicação

depois que o ticket é criado. O sidecar reiniciado localiza o ticket pela `claimed` mesma chave, retorna
e registra
; a contagem de tickets permanece em `T-0001`um. Uma nova chave identifica uma operação diferente e não pode recuperar essa reivindicação. `verified`Agora rastreie
e

. Para cada um, anote o `test_existing_claim_without_evidence_does_not_repeat_effect` estado armazenado ou a entrada alterada, a exceção gerada e se um segundo
`test_same_key_with_different_input_is_rejected`ticket é criado. Compare suas anotações com as asserções: uma reivindicação incerta
gera
, uma entrada alterada gera
e nenhum dos casos justifica a criação de outro ticket. O teste de conflito também `OperationInProgress`verifica se uma evidência externa incompatível gera `OperationKeyConflict`,
Por fim, esboce como sua própria operação de gravação poderia consultar o
registro do destino por uma chave de operação. Se o destino não puder determinar se `ReconciliationConflict`.

confirmou a ação, descreva como você apresentará o resultado incerto a um
operador, em vez de fazer suposições.
O exemplo omite intencionalmente concessões de lease para reivindicações obsoletas. Uma política de transferência para produção
precisa de uma lease com duração limitada, transferência atômica de propriedade e outra

verificação externa antes da execução.
Implementação comunitária opcional
Agent Enhancer Utilities é uma implementação comunitária desse

## padrão no nível da aplicação. Seu planejador seleciona uma abordagem de recuperação, enquanto seu

checkpoint registra estados de reivindicação e de resultado incerto. A ferramenta de domínio ou o servidor MCP
ainda executa e verifica a ação real. Esse serviço não faz parte
da especificação do MCP e não é obrigatório para esta lição.
Conceito da lição
Componente do Agent Enhancer

| Limitação importante | Plano de recuperação | Não chama a ferramenta de domínio |
| --- | --- | --- |
| Reivindicação e recuperação | `workflow-guard-planner` | permanece |
| Reprodução exata do sidecar | `workflow-checkpoint` | `external_proof` Usa uma chave de idempotência separada `false` |
| Verificar a ação real | `lab.invoke_tool` | Consulta ao destino |
| leitura de retorno | O MCP de domínio é responsável por isso/Para uma repetição exata de uma chamada do sidecar, | aceita uma chave externa |

. Essa chave identifica a invocação do sidecar; ela não é a chave de `lab.invoke_tool` negócio
`idempotency_key`usada para o ticket.
O contrato público marcado e um exemplo opcional em rede estão disponíveis `operation_key` aqui:

Contrato do Reliability Sidecar v1
Exemplo de planejador e domínio simulado

- [Estes links ilustram o padrão da aplicação. Eles não afirmam que o serviço](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [hospedado está em conformidade com o MCP](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

, e o estado do checkpoint nunca conta
como prova externa do ticket. `2026-07-28`Lista de verificação para produção
Crie e salve a chave de operação antes da primeira tentativa externa.

## Vincule a chave ao chamador, à versão da ferramenta e ao hash da entrada normalizada.

- [ ] Rejeite entradas alteradas para uma chave existente.
- [ ] Permita um único proprietário com uma operação atômica em um armazenamento compartilhado.
- [ ] Encaminhe a chave ao provedor downstream quando ele oferecer suporte à idempotência.
- [ ] Reconcilie resultados incertos antes de outra gravação.
- [ ] Mantenha resultados verificados e evidências durante todo o período de repetição.
- [ ] Interrompa para revisão quando não for possível determinar com segurança o resultado externo.
- [ ] Resumo e próximas etapas
- [ ] Um timeout deixa desconhecido o resultado de uma gravação. Mantenha estável a chave de operação,

## verifique o registro do destino e interrompa se as evidências estiverem ausentes ou

forem conflitantes. O exemplo local demonstra a recuperação da aplicação, não um endpoint
MCP nem uma implementação completa para produção.
Anterior:
Práticas recomendadas de desenvolvimento com MCP

Próximo: [Estudos de caso](../README.md).
Referências [Especificação do MCP](../../09-CaseStudy/README.md).

## orientações para ferramentas do MCP

- [Extensão MCP Tasks `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [assinaturas `2026-07-28` cancelamento](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [registro de alterações](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Especificação JSON-RPC 2.0 `2026-07-28` Reivindicação e recuperação](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [Reivindicação e recuperação `2026-07-28` Reivindicação e recuperação](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [Reivindicação e recuperação `2026-07-28` Reivindicação e recuperação](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Especificação JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->