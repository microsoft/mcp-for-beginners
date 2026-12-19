# Repetições seguras de ferramentas MCP: um padrão de sidecar de fiabilidade

A ausência de uma resposta não significa que a ação não tenha sido executada. Uma ferramenta de tickets de suporte
pode criar um ticket `T-0001` e depois perder a ligação antes de o cliente ver
o resultado. Se o cliente repetir a chamada sem verificar, poderá criar `T-0002`.

Esta lição mostra como reconhecer esse resultado incerto, manter uma única
identidade estável para a ação pretendida e consultar o sistema de tickets antes de tentar
novamente. O exercício de Python que acompanha a lição é executado localmente com a biblioteca padrão
e o SQLite.

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermédio. **Duração:** 60–120 minutos, sem contar a configuração e as transferências.
Este percurso opcional segue as [boas práticas de desenvolvimento MCP](../README.md);
e começa por concluir a consulta da documentação. Deverá sentir-se à vontade para ler Python,
executar comandos e reconhecer ferramentas MCP e objetos JSON. Não é necessária uma conta na nuvem
nem uma chave de API de modelo.

## Objetivos de aprendizagem

No final desta lição, será capaz de:

- Explicar por que motivo uma resposta perdida não prova que uma operação de escrita falhou.
- Distinguir uma chave de operação de um ID de pedido, tarefa ou ticket.
- Utilizar os testes fornecidos para comparar uma repetição sem verificação com uma repetição protegida.
- Decidir quando reconciliar um resultado e quando parar em vez de repetir.
- Distinguir a recuperação do protocolo para tarefas, subscrições e progresso
  da recuperação do seu próprio sidecar.

## Por que motivo um timeout significa «resultado desconhecido»

Suponha que o cliente chama `create_support_ticket` com a chave de operação
`op-login-ticket-0001`. Uma chave de operação é um identificador estável para uma única
ação pretendida, reutilizado caso seja necessário repetir essa ação:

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

A ligação falha depois de o ticket ser confirmado, mas antes de o resultado chegar.
O cliente sabe apenas que não recebeu a resposta. Não sabe se o
ticket não existe. A reutilização da chave de operação permite à ferramenta encontrar e devolver
`T-0001` em vez de criar `T-0002`.

## O que faz um sidecar de fiabilidade

Um sidecar de fiabilidade é código da aplicação que mantém o estado de recuperação junto de uma
ferramenta. Pode ser uma biblioteca, middleware, um serviço com uma base de dados ou simplesmente
parte da implementação da ferramenta. Não tem de ser um processo separado
e não é uma funcionalidade do protocolo MCP.

O sidecar tem quatro funções:

1. guardar a ação pretendida antes de chamar o sistema externo;
2. permitir que apenas um trabalhador assuma essa ação;
3. guardar estado suficiente para recuperar após uma falha; e
4. consultar o sistema externo quando o resultado é incerto.

No MCP `2026-07-28`, o MCP não tem uma sessão ao nível do
protocolo, pelo que a chave de operação é um argumento normal da ferramenta
associado a um estado duradouro da aplicação. O mesmo padrão também funciona com versões anteriores
do MCP.

## Quatro IDs que resolvem problemas diferentes

Estes identificadores estão relacionados, mas não são intercambiáveis:

| Identificador | O que identifica | Sobrevive a uma repetição? |
| --- | --- | --- |
| ID JSON-RPC | Um pedido e uma resposta | Não; utilize um novo ID de pedido |
| ID de tarefa MCP | Uma tarefa de longa duração | Sim; mantenha-o para consultar o estado |
| Chave de operação | Uma ação pretendida | Sim; reutilize-a para essa ação |
| ID do ticket | O resultado armazenado | Sim; devolva-o após a verificação |

As notificações de progresso e o contexto de rastreio ajudam a observar um pedido.
O cancelamento pede que o trabalho pare. Nenhum destes elementos impede a criação de tickets duplicados.

## Criar a proteção

Crie a chave de operação antes da primeira chamada à ferramenta e guarde-a com o
fluxo de trabalho. Todas as tentativas de criar o mesmo ticket pretendido utilizam a mesma chave:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Um ticket pretendido diferente recebe uma chave nova. Em produção, gere um valor opaco,
impossível de adivinhar, em vez de incluir dados do cliente na chave.

Segue-se uma proposta de definição de ferramenta MCP para um adaptador em torno do auxiliar.
O exercício abaixo chama métodos Python normais: não regista esta
definição, não valida estes esquemas nem expõe um endpoint MCP na rede.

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

A identidade do autor da chamada autenticado provém do contexto do servidor, não de
dados de entrada da ferramenta fornecidos pelo modelo. Associe cada operação armazenada a:

- esse autor da chamada, inquilino ou conta de serviço;
- o nome e a versão da ferramenta; e
- um hash dos dados de entrada normalizados que definem a ação externa.

O hash dos dados de entrada responde a uma pergunta simples: «Esta repetição está a pedir o mesmo
ticket?» Se a chave já estiver associada a um título diferente, rejeite a chamada.
Devolver um resultado anterior para dados de entrada alterados ocultaria um erro de contrato.

Guarde a reserva com uma única operação atómica da base de dados. «Atómica» significa que dois trabalhadores
não podem observar ambos um registo vazio e tornar-se ambos os respetivos proprietários. Um bloqueio local ao processo
não é suficiente quando outra instância do servidor pode receber a repetição.

O fluxo de trabalho cria a chave enquanto a ação está `planned`. Em seguida, o exemplo
guarda estes estados:

- `claimed`: um trabalhador reservou a operação;
- `completed`: o sistema de tickets devolveu um resultado; e
- `verified`: uma leitura do sistema de tickets confirma o resultado.

Uma falha pode deixar o estado armazenado em `claimed` mesmo depois de o ticket ter sido
criado. Trate todas as reservas não terminais como incertas até que provas externas
esclareçam a situação. Não presuma que `claimed` significa «não aconteceu nada».

## Recuperar antes de repetir

Quando uma chamada à ferramenta falha, determine o que é conhecido antes de enviar outra operação de escrita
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

Uma validação que falha antes de a API de tickets ser chamada é uma falha conhecida.
Não repita a mesma entrada inválida: corrija-a primeiro. Se a correção alterar
o ticket pretendido, crie uma chave nova para essa nova ação.

Se o pedido puder ter chegado ao sistema de tickets, reconcilie primeiro.
A reconciliação consiste em comparar a reserva guardada com o registo autoritativo do ticket
. Devolva o ticket existente quando for encontrado exatamente um registo correspondente.
Repita apenas quando a ausência do ticket estiver comprovada e o contrato do sistema a jusante
tornar segura outra tentativa.

«Não encontrado» nem sempre é conclusivo. Um fornecedor com pesquisa de consistência eventual
poderá exigir uma espera limitada e outra verificação. Se não for possível pesquisar no sistema,
se os resultados forem contraditórios ou se não for possível eliminar duplicados com segurança noutra
tentativa, pare e comunique `outcome unknown`. Por vezes, parar neste ponto é designado
«falhar em modo fechado»: o fluxo de trabalho recusa-se a adivinhar.

## Provas, Tasks e cancelamento

Uma resposta da ferramenta indica o que a ferramenta comunicou. Um ponto de controlo armazenado indica o que o
fluxo de trabalho registou. As provas mais fortes provêm do sistema que é proprietário do
resultado: neste exemplo, uma leitura do sistema de tickets que encontre exatamente um
ticket correspondente.

Adequar as provas ao risco. O ID de mensagem de um fornecedor poderá ser suficiente para uma
notificação de baixo risco. Pagamentos, implementações e ações destrutivas poderão
exigir provas do estado do fornecedor, do livro-razão ou uma revisão manual.

A extensão MCP Tasks complementa este padrão para trabalho de longa duração. Um ID de
tarefa permite ao cliente retomar a consulta do estado após uma desconexão, mas não identifica
nem elimina duplicados do próprio ticket. Quando se utiliza Tasks, as identidades ligam-se
da seguinte forma:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

O cancelamento é cooperativo, não é uma reversão. O ticket poderá continuar a ser criado
depois de o cancelamento ser confirmado, pelo que um resultado incerto continua a exigir
reconciliação.

## Recuperar de cada forma de espera

Um sidecar responde a uma pergunta: a minha operação de escrita foi executada? O MCP 2026-07-28 oferece ao
cliente três outras formas de aguardar pelo trabalho, e cada uma falha de maneira diferente. Nenhuma
delas responde a essa pergunta por si:

| Padrão | Mecanismo MCP | Fluxo utilizado | Quem o inicia | O que acontece em caso de falha | O que o cliente faz a seguir | Exercício |
| --- | --- | --- | --- | --- | --- | --- |
| **Perguntar novamente mais tarde** | A extensão Tasks, `io.modelcontextprotocol/tasks`: uma extensão Beta que tem de ativar, não faz parte do protocolo principal. Uma chamada devolve um ID de tarefa para consultar com `tasks/get`. | Nenhum fluxo fica aberto. Cada consulta é um pedido independente. | O cliente declara a extensão. O servidor decide, para cada pedido, se devolve uma tarefa. | Um `tasks/cancel` é confirmado enquanto a tarefa ainda está `working`. | Mantenha o ID da tarefa junto da chave de operação. Após um cancelamento, reconcilie antes de voltar a escrever. | [Exercício de Tasks](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Avise-me quando o catálogo mudar** | Principal `subscriptions/listen`. | O fluxo de resposta de longa duração do pedido de escuta. | O cliente, indicando os tipos de notificação pretendidos. | O fluxo termina sem resultado. Uma alteração feita enquanto estava interrompido não é reproduzida. | Volte a escutar com um novo ID de pedido e, em seguida, leia novamente o registo de que depende. | [Exercício de subscrições](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Diga-me o progresso deste pedido** | Principal `notifications/progress` para o pedido `progressToken`. | O fluxo de resposta desse pedido. | O cliente, enviando um `progressToken`. O servidor decide se comunica o progresso. | A resposta perde-se depois de a operação de escrita ser executada. | Envie um novo pedido com um novo ID de pedido e a **mesma** chave de operação. | [Exercício de subscrições](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Mantenha as duas camadas separadas:

- **Os mecanismos do protocolo** determinam qual o pedido, fluxo ou identificador a utilizar a seguir.
  Uma resposta perdida não pode ser retomada: «Um fluxo de resposta interrompido perde o
  pedido em curso; os clientes **DEVEM** emiti-lo novamente como um novo pedido com um novo
  ID» ([registo de alterações](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Para continuar a receber alterações depois de um fluxo de escuta ser interrompido, abra um novo,
  e um ID de tarefa permite voltar a consultar o estado.
- **A recuperação local do sidecar** é uma prática de engenharia: a chave de operação, a
  reserva atómica, a reconciliação com o sistema de registo e a interrupção quando
  o resultado é desconhecido. Só esta camada impede que uma repetição crie
  `T-0002`. É executada no seu código, independentemente do comportamento do protocolo.

Os rastos abaixo provêm de execuções reais dos exercícios em transportes na memória, pelo que
não mostram uma interrupção real da rede. A
[lição sobre transmissão em fluxo em tempo real](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
apresenta cada um na íntegra, com os comandos para os capturar e verificar.
Cada excerto mostra uma linha por mensagem, com `->` para cliente-servidor, `<-`
para servidor-cliente, `XX` para uma resposta descartada pelo retransmissor de teste e `#` para o que
a aplicação cliente observou. Os excertos omitem `jsonrpc`, metadados do pedido e
alguns campos do resultado; essa lição enumera todas as omissões.

### Uma confirmação de cancelamento não é uma reversão

De [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
em que `<taskId>` oculta um ID aleatório:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**O que mostra:** o servidor confirmou o cancelamento e a consulta seguinte ainda
indicou `working`. A
[especificação Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
indica que o estado "**PODE** manter-se `working` (ou passar para outro estado não terminal)
após a confirmação e que **PODE** eventualmente atingir um estado terminal diferente de
`cancelled` se o trabalho tiver terminado antes de o cancelamento produzir efeito.» Se
esse trabalho fosse a criação de um ticket, continuaria a ser necessário reconciliar.

### Uma alteração não recebida não é reproduzida

De [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
depois de a ligação `A`ao fluxo de escuta ser interrompida `listen-1` :

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**O que mostra:** o novo fluxo tem um novo ID e uma nova confirmação, mas
a operação de escrita realizada quando não havia nenhum fluxo aberto só é recebida através da leitura.
Trate uma notificação como um aviso para ler o sistema de registo, não como um registo
de alterações.

### Uma resposta perdida exige a mesma chave de operação

De [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
em que o retransmissor de teste descarta a resposta a um `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**O que mostra:** esta é a `T-0001` sequência através de mensagens MCP reais. A operação de escrita
foi executada antes de a resposta se perder. A repetição é um novo pedido, com o ID (4) e a mesma
chave de operação, pelo que o servidor devolve o resultado original em vez de adicionar uma
segunda tarefa. `-32001` é o próprio código de timeout do SDK de Python, não um erro da especificação.

## Executar o exercício de injeção de falhas

O exemplo utiliza dois ficheiros SQLite: um representa o armazenamento de operações e o
outro representa o sistema externo de tickets. Não existe uma transação que abranja
ambos os ficheiros. A falha é injetada depois de o ticket ser confirmado, mas antes de o
sidecar registar a conclusão.

O método Python direto aceita `caller_id` como substituto do contexto autenticado do
servidor. Não adicione `caller_id` ao esquema de entrada MCP controlado pelo modelo
.

Preveja o resultado antes de executar os testes:

| Cenário | Resultado após a repetição | Número de tickets |
| --- | --- | --- |
| Repetição sem verificação | Cria `T-0002` após perder a resposta para `T-0001` | 2 |
| Repetição protegida | Encontra e devolve `T-0001` | 1 |

Instale o Python 3.13 com o respetivo módulo `sqlite3` padrão. A partir da raiz do
repositório, execute:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

No Windows, os mesmos comandos funcionam no PowerShell; se necessário, substitua
`python` por `py -3.13`. O comando termina com `Ran 6 tests` e `OK`.
Cria ficheiros SQLite temporários e remove-os após os testes.

Se o Python não for encontrado, instale o Python 3.13 e abra novamente o terminal. Se o
comando apresentar `No module named 'sqlite3'`, utilize uma instalação do Python que
inclua SQLite. Se não forem encontrados testes, confirme que o diretório atual é
`08-BestPractices/reliability-sidecars/python` e volte a executar o comando.

Os seis testes mostram que:

1. uma repetição cega cria uma duplicação;
2. a perda da resposta seguida de um reinício recupera um ticket a partir de uma reivindicação persistente;
3. uma repetição verificada reutiliza o resultado guardado;
4. a alteração da entrada ou evidências externas contraditórias são rejeitadas;
5. uma reivindicação existente sem evidências externas é interrompida em segurança; e
6. as reivindicações concorrentes admitem um único proprietário sem fazer regredir um resultado verificado.

Abra o exemplo:

- [Implementação em Python](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Testes determinísticos](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Trace `test_guarded_retry_reconciles_after_response_loss` no ficheiro de testes:
identifique onde a primeira chamada perde a resposta, onde o sidecar reiniciado
reutiliza a chave e as asserções relativas à contagem de tickets e ao estado final. Compare
com `test_naive_retry_repeats_a_committed_effect`. Depois, explique porque é que uma nova
chave para a mesma ação anularia a proteção.

Confirme a sua explicação: a primeira chamada deixa um registo `claimed` persistente
depois de o ticket ser criado. O sidecar reiniciado encontra o ticket através da
mesma chave, devolve `T-0001`e regista `verified`; a contagem de tickets mantém-se em
um. Uma nova chave identifica uma operação diferente e não consegue recuperar essa reivindicação.

Agora trace `test_existing_claim_without_evidence_does_not_repeat_effect` e
`test_same_key_with_different_input_is_rejected`. Para cada caso, anote o
estado guardado ou a entrada alterada, a exceção lançada e se é criado um segundo
ticket. Compare as suas notas com as asserções: uma reivindicação incerta
lança `OperationInProgress`, uma entrada alterada lança `OperationKeyConflict`,
e nenhum dos casos justifica a criação de outro ticket. O teste de conflito também
confirma que evidências externas incompatíveis lançam `ReconciliationConflict`.

Por fim, esboce como a sua própria operação de escrita poderia procurar o registo de destino através de uma
chave de operação. Se o destino não conseguir determinar se
confirmou a ação, descreva como irá comunicar o resultado incerto a um
operador, em vez de adivinhar.

O exemplo omite intencionalmente as concessões de arrendamento para reivindicações obsoletas. Uma política de
assunção de controlo em produção precisa de um arrendamento limitado, de uma transferência atómica de propriedade e de outra
verificação externa antes da execução.

## Implementação comunitária opcional

Agent Enhancer Utilities é uma implementação comunitária deste
padrão ao nível da aplicação. O seu planeador seleciona uma abordagem de recuperação, enquanto o seu
ponto de verificação regista os estados de reivindicação e de resultado incerto. A ferramenta de domínio ou o servidor MCP
continua a executar e a verificar a ação real. Este serviço não faz
parte da especificação MCP e não é necessário para esta lição.

| Conceito da lição | Componente do Agent Enhancer | Limitação importante |
| --- | --- | --- |
| Plano de recuperação | `workflow-guard-planner` | Não chama a ferramenta de domínio |
| Reivindicação e recuperação | `workflow-checkpoint` | `external_proof` mantém-se `false` |
| Reprodução exata do sidecar | `lab.invoke_tool` | Utiliza uma chave de idempotência separada |
| Verificar a ação real | Pesquisa no destino/leitura de confirmação | É gerido pelo MCP do domínio |

Para repetir exatamente uma chamada do sidecar, `lab.invoke_tool` aceita uma chave externa
`idempotency_key`. Essa chave identifica a invocação do sidecar; não é a chave
de negócio `operation_key` utilizada para o ticket.

O contrato público etiquetado e um exemplo de rede opcional estão disponíveis
aqui:

- [Contrato do Reliability Sidecar v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Exemplo de planeador e domínio simulado](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Estas ligações ilustram o padrão da aplicação. Não afirmam que o serviço
alojado está em conformidade com o MCP `2026-07-28`, e o estado do ponto de verificação nunca conta
como prova externa do ticket.

## Lista de verificação para produção

- [ ] Crie e guarde a chave de operação antes da primeira tentativa externa.
- [ ] Associe a chave ao chamador, à versão da ferramenta e ao hash da entrada normalizada.
- [ ] Rejeite alterações à entrada quando já existir uma chave.
- [ ] Admite um único proprietário através de uma operação atómica no armazenamento partilhado.
- [ ] Transmita a chave ao fornecedor a jusante quando este suportar idempotência.
- [ ] Resolva os resultados incertos antes de efetuar outra escrita.
- [ ] Mantenha os resultados verificados e as evidências durante todo o período de repetição.
- [ ] Interrompa o processo para revisão quando não for possível determinar em segurança o resultado externo.

## Resumo e passos seguintes

Um tempo limite deixa desconhecido o resultado de uma escrita. Mantenha estável a chave de operação,
verifique o registo do destino e pare se faltarem evidências ou se estas forem
contraditórias. O exemplo local demonstra a recuperação ao nível da aplicação, não um ponto final MCP
nem uma implementação completa para produção.

Anterior: [Práticas recomendadas para o desenvolvimento MCP](../README.md).
Seguinte: [Estudos de caso](../../09-CaseStudy/README.md).

## Referências

- [Especificação MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` orientações para ferramentas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [Extensão MCP Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` subscrições](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` cancelamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` registo de alterações](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Especificação JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->