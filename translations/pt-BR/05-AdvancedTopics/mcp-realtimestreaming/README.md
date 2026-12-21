# Processar dados em tempo real por meio do MCP

> Esta lição tem como alvo a [especificação do MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Os exemplos executáveis usam Python **3.13.17** e `mcp` **2.3.0** de
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avançado · Tempo estimado: 60–120 minutos**, sem contar configuração, downloads
e provisionamento na nuvem. Conclua o [Módulo 09](../../09-CaseStudy/README.md)
e prepare o [ambiente de teste local](../README.md#run-and-validate).
Um broker é um serviço que recebe e distribui eventos entre aplicações.
Uma assinatura do Pulsar define como os consumidores compartilham e confirmam mensagens.
Eventos enviados pelo servidor (SSE) são uma forma de um servidor enviar eventos por HTTP.

## Objetivos de aprendizagem

- Diferenciar o streaming de dados do broker do streaming de respostas do MCP.
- Processar um lote limitado de eventos com progresso vinculado à solicitação.
- Aplicar políticas de contrapressão, cancelamento, ordenação e reprodução.
- Escolher entre um identificador de tarefa, uma assinatura e o progresso da solicitação, e
  recuperar-se da falha de cada um.
- Projetar uma integração com Kafka/ou Pulsar por trás de um endpoint MCP interoperável.

## Executar o exemplo

Comece com `stream_observations` em
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Ele processa de 1 a 10
observações sintéticas, informa o progresso após cada uma e retorna um
resultado estruturado final. Os valores sintéticos são dados de teste explícitos, não uma
alternativa de produção quando um broker falha.

De `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

O teste faz chamadas pelo SDK oficial, verifica a ordem das observações e as
três atualizações de progresso, além de conferir o `resultType: "complete"`.
Na saída do cliente, procure um resultado com três observações cujos
valores de sequência sejam `0`, `1`, e `2`. Se a importação do Python falhar, ative o
ambiente a partir das instruções de [configuração do módulo](../README.md#run-and-validate).
O [adaptador de fila](../../../../05-AdvancedTopics/samples/queue_transport.py) demonstra filas limitadas de
uma mensagem e limpeza determinística do transporte.

## Três fluxos diferentes

| Fluxo | Finalidade | Duração |
| --- | --- | --- |
| Tópico do broker | Eventos duráveis e pontos de verificação | Independente do MCP |
| Resposta da ferramenta/progresso | Informar o andamento de uma operação | Essa solicitação |
| `subscriptions/listen` | Notificações de alterações ativadas explicitamente | Um fluxo POST |

Não envie telemetria arbitrária como notificações de alteração de recursos do MCP nem mantenha
uma solicitação de ferramenta aberta para sempre como uma assinatura genérica de broker. Exponha consultas
limitadas, instantâneos ou identificadores de cursor emitidos pelo servidor, conforme apropriado para a
aplicação. Os identificadores devem expirar, poder ser revogados e ser autorizados a cada uso.

O MCP não tem inicialização nem sessão de protocolo que abranja toda a conexão. Um
fluxo de resposta interrompido perde a solicitação em andamento; o HTTP Streamable atual não
retoma o fluxo por meio de IDs de eventos SSE ou `Last-Event-ID`. Um cursor da aplicação pode
oferecer reprodução deliberada, mas isso não equivale à retomada do transporte.

## Pergunte de novo mais tarde, avise-me quando houver mudanças ou diga-me como está indo

Quando um cliente não pode simplesmente esperar por uma resposta, ele está fazendo uma de três
perguntas. O MCP 2026-07-28 responde a cada uma com um mecanismo diferente, e cada um
falha de maneira diferente. Escolha com base na pergunta que está fazendo, não na palavra
“streaming”:

| Padrão | Mecanismo do MCP | Fluxo usado | Quem inicia | O que acontece em caso de falha | O que o cliente faz em seguida | Laboratório |
| --- | --- | --- | --- | --- | --- | --- |
| **Pergunte de novo mais tarde** | A extensão Tasks, `io.modelcontextprotocol/tasks`. É uma extensão Beta que você ativa explicitamente, não parte do protocolo principal. Uma chamada retorna um identificador de tarefa; em seguida, você usa `tasks/get`, `tasks/update`, e `tasks/cancel`. | Nenhum fluxo fica aberto. Cada consulta é uma solicitação curta com sua própria resposta. | O cliente declara a extensão. O servidor decide, por solicitação, se retorna um identificador. | A solicitação de outro chamador `tasks/get` recebe `-32602`. Um `tasks/cancel` é confirmado enquanto a tarefa ainda está `working`. | Mantenha o ID da tarefa em armazenamento durável e consulte em `pollIntervalMs` até que a tarefa alcance um status terminal. | [Laboratório de Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Avise-me quando o catálogo mudar** | Parte principal `subscriptions/listen`, com filtros como `toolsListChanged` ou `resourceSubscriptions`, uma confirmação e notificações identificadas com o ID da assinatura. | O próprio fluxo de resposta de longa duração da solicitação de escuta. | O cliente, ao indicar os tipos de notificação desejados. | O fluxo termina sem um `subscriptions/listen` resultado. Uma alteração feita enquanto ele estava desconectado não é reproduzida. | Escute novamente com um novo ID de solicitação, aguarde a nova confirmação e, então, leia de novo aquilo de que depende. | [Laboratório de assinaturas](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Diga-me como está indo esta solicitação** | Parte principal `notifications/progress`, associada ao `progressToken` que a solicitação enviou em `_meta`. | O fluxo de resposta daquela única solicitação. | O cliente, ao enviar um `progressToken`. O servidor decide se informa o progresso. | A resposta se perde depois que o progresso chega a 2 de 2. Nada retoma o fluxo nem reenvia a resposta. | Leia novamente para descobrir o resultado ou envie uma nova solicitação com um novo ID de solicitação. Em operações de gravação, envie uma chave de operação. | [Laboratório de assinaturas, fluxo de chamadas](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Você pode usá-los em conjunto. O laboratório de assinaturas mantém um fluxo de escuta aberto
enquanto chama uma ferramenta que informa o progresso, e o cliente distingue os dois
por meio de `subscriptionId` e `progressToken`.

### Capturar e verificar os rastros

Cada rastro de falha abaixo vem de uma execução real do próprio código do servidor dos laboratórios,
não de um exemplo escrito à mão. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) executa
cada cenário em um processo Python separado, registra todas as mensagens e injeta
uma falha. Em `05-AdvancedTopics/mcp-realtimestreaming/traces`, execute:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` executa novamente os dois laboratórios e compara uma nova captura com os
dados de teste. Ele exibe `Checked 3 fixtures: a fresh capture of each lab matches.`
Execute o script sem `--check` para regravar os dados de teste depois que um laboratório mudar.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) lê apenas os dados de teste salvos, portanto
não precisa de rede. Ele termina com `Ran 19 tests` e `OK`, e cada teste recebe um nome
que descreve a afirmação verificada, como
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Cada trecho é condensado em uma linha por mensagem:

- `->` é do cliente para o servidor, `<-` é do servidor para o cliente e `XX` é uma mensagem do servidor
  que o relay de teste descartou.
- `#` As linhas mostram o que o aplicativo cliente viu ou uma etapa executada pelo laboratório.
- Os trechos omitem `jsonrpc`, a `_meta` (versão do protocolo por solicitação,
  as informações do cliente e os recursos), as dicas de cache, os TTLs, os registros de data e hora das tarefas,
  `isError: false`, o conteúdo `type`e o `uri` de um recurso `mimeType` nos resultados de leitura. Também omitem as trocas de
  e `server/discover` . Eles mantêm `tools/list`
  e o ID da assinatura. Os dados de teste `progressToken` contêm todas as mensagens, e
  verifica cada linha do trecho comparando-a com eles. `test_readme_excerpts_come_from_the_fixtures`
  Rastro de falha: pergunte de novo mais tarde

### Origem:

tasks-ask-again-later.json [capturado do](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
laboratório Python de Tasks [por HTTP Streamable em memória. Cada par de](../mcp-tasks/solution/python/README.md)
e `->` corresponde a um POST e à sua `<-` resposta HTTP. Alice e Bob são clientes separados, cada um com seus próprios tokens
bearer; portanto, cada um começa no ID de solicitação 1, e
substitui o ID de tarefa aleatório. O dado de teste nunca registra o `server/discover`. `<taskId>`
cabeçalho. `Authorization`
O que isso mostra

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**um identificador de tarefa não é uma credencial, e uma confirmação de cancelamento:** não significa que o trabalho terminou. Bob tem a solicitação recusada, e a tarefa de Alice
permanece
até que uma consulta posterior mostre `working` Em uma resposta `cancelled`.

, `tasks/get` descreve a própria resposta, `resultType: "complete"` e
descreve a tarefa. Essas regras vêm da `status` especificação de Tasks
[Cancelamento de tarefas](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [“Em caso de sucesso, o servidor](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  DEVE **confirmar a solicitação com um resultado** vazio.” O status observável da tarefa
  PODE "**permanecer** ou assumir algum `working` (outro status não terminal
  após a confirmação.” “O cancelamento é) cooperativo
  **A solicitação indica a intenção, e o servidor decide se**: e quando atendê-la.”
  Considerações de segurança
- [“Os servidores](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  DEVEM **realizar verificações de autenticação e autorização em cada** solicitação relacionada à tarefa para garantir que o cliente tenha permissão para acessá-la.”
  Consulta de tarefas
  “Os clientes
- [DEVEM](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  persistir os IDs das tarefas em armazenamento durável para que a consulta possa **ser retomada após uma falha ou reinicialização.”** Para uma “inexistente ou inválida
  ”, os

erros de protocolo `taskId`da especificação dizem: “Os servidores
[DEVEM](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
retornar este erro para **”, ou seja,** . A `tasks/get`especificação não define um erro para a tarefa de outro chamador. Retornar o mesmo `-32602`é a
prática adotada pelo laboratório
`-32602` , para que um chamador não possa
[descobrir se a tarefa de outra pessoa existe. A especificação também permite que um cliente pare de](../mcp-tasks/README.md#practice-in-this-lab)consultar assim que invocar
. Se o resultado for importante para você, continue
consultando: o trabalho ainda pode terminar como `tasks/cancel`Rastro de falha: avise-me quando o catálogo mudar
Origem: `completed`.

### subscriptions-catalog-changes.json

capturado do
[laboratório de assinaturas](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
pelos fluxos em memória do SDK oficial, que transportam as mesmas mensagens que [o stdio.](../../03-GettingStarted/19-subscriptions/README.md)
, e
são três conexões de cliente com um único servidor e `A`, `writer`um único quadro. Os IDs de solicitação são os próprios IDs do SDK, e nada é mascarado. `B` O que isso mostra
o novo fluxo de escuta recebe um novo ID e uma nova

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**confirmação, mas não a alteração que perdeu. O cliente fica sabendo da:** somente ao ler o quadro novamente, que passou da
revisão 0 para a revisão 1.
`Missed during disconnect` Estas regras vêm da página de
Assinaturas

:
[Confirmação](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
“O servidor

- [DEVE](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  enviar **como a** primeira mensagem que contém o ID da assinatura em `notifications/subscriptions/acknowledged` sob
  Encerramento normal `_meta` um transporte que se fecha sem o resultado de conclusão “indica uma
  `io.modelcontextprotocol/subscriptionId`".
- [desconexão inesperada, que o cliente](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  PODE
  tratar como um gatilho para **reconectar.” No stdio, “o cliente** DEVE
  reenviar **para** restabelecer suas assinaturas — o servidor não mantém estado de assinatura `subscriptions/listen` entre reconexões.”
  Nada no novo fluxo reenvia a alteração perdida, então reler após
  a nova confirmação é a forma de o cliente se atualizar. O laboratório assina as atualizações de um

recurso. Os filtros de
,
e `toolsListChanged`, `promptsListChanged`usam o mesmo fluxo de escuta, confirmação e recuperação, mas este rastro não os testa.
`resourcesListChanged` Rastro de falha: diga-me como está indo esta solicitação
Origem:

### progress-request-status.json

capturado dos fluxos em memória do laboratório de assinaturas, usados por [e](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
suas ferramentas, pela `import_tasks` mesma conexão em memória. A conexão `add_task` já tem o fluxo de escuta
aberto. O relay descarta duas respostas: o `C` resultado após
`listen-1` as duas notificações de progresso e a resposta a uma solicitação com chave `import_tasks` . O tempo limite de um segundo do SDK então informa
O que isso mostra `add_task`o progresso chegou a 2 de 2, mas a resposta nunca chegou, então
a tarefa continua em execução `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**e a resposta não foi recebida.:** Rastro de falha: o progresso chegou a 2 de 2, mas a resposta nunca chegou, então
o progresso informava ao cliente que o trabalho estava acontecendo, não como terminou. O cliente
descobre o resultado da importação lendo e tenta novamente a gravação como uma nova solicitação
(ID 4, não 3) com a mesma chave de operação, que o servidor não aplica
duas vezes.

Estas regras vêm da especificação:

- [Registro de alterações, mudança importante 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "Notificações vinculadas à solicitação, como `notifications/progress` e
  `notifications/message` continuam fluindo no fluxo de resposta da
  solicitação a que se referem, não no `subscriptions/listen` fluxo".
- [Registro de alterações, mudança importante 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "Um fluxo de resposta interrompido perde a solicitação em andamento; os clientes **DEVEM**
  reenviá-la como uma nova solicitação com um novo ID de solicitação".
- [Progresso](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "As notificações de progresso **DEVEM** parar após a conclusão".
- [Cancelamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  no stdio, "O cliente **DEVE** enviar uma `notifications/cancelled`
  notificação que faça referência ao ID da solicitação." No Streamable HTTP, "Fechar o
  fluxo de resposta SSE é o sinal de cancelamento."

Nesses fluxos em memória, assim como no stdio, a atualização de listen e o progresso
compartilham um canal; `subscriptionId` e `progressToken` mantêm-nos separados. No
Streamable HTTP, o progresso viajaria pelo `tools/call` próprio fluxo SSE
é o código de timeout do SDK do Python, não um erro da especificação: `-32001` o registro de alterações deixa
o registro de alterações deixa `-32000` a `-32019` definido pela implementação. O
`operation_key` argumento é uma prática de engenharia do laboratório, não um recurso do protocolo
; consulte [componentes auxiliares de confiabilidade](../../08-BestPractices/reliability-sidecars/README.md).

## Conectar Kafka ou Pulsar por trás de uma ferramenta

Mantenha o servidor MCP padrão como interface pública e use um consumidor de broker
internamente. Para Kafka, defina a autorização de partição do tópico/e
a propriedade do grupo de consumidores, confirmações de offset e tratamento de duplicatas. Para Pulsar,
defina o tipo de assinatura, confirmações, confirmações negativas e
a política de reentrega. Não use um tópico ou uma assinatura fornecidos pelo modelo para escapar
de uma lista de permissões.

Limite as filas internas e use contrapressão em vez de memória ilimitada.
Propague os prazos e o cancelamento, e encerre os consumidores na limpeza
do ciclo de vida. Separe a confirmação de recebimento do processamento bem-sucedido.
Registre um ponto de verificação seguro somente depois que a invariante da aplicação for satisfeita.
Nem o MCP nem um broker garantem automaticamente efeitos colaterais exatamente uma vez.

Para IoT, use o horário do evento e tolere leituras atrasadas. Para decisões financeiras ou operacionais,
não confunda baixa latência com correção; defina políticas para dados desatualizados e
fora de ordem. Para análises, separe as cargas de trabalho de repetição/e preenchimento retroativo das
solicitações interativas e proteja as cotas compartilhadas.

## Exercício e limites das evidências

Substitua o produtor sintético de observações por um broker que você controla, mantendo
a interface limitada da ferramenta. Teste eventos duplicados e fora de ordem, falhas do consumidor,
um cursor expirado, cancelamento e uma fila interna cheia. Meça
a idade do evento de ponta a ponta, além da latência da solicitação.

O exemplo local exercita a fronteira do MCP; ele não comprova conectividade ativa com
Kafka/ou Pulsar, repetição durável, implantação na nuvem, taxa de transferência ou uma
plataforma completa de processamento de eventos. Teste esses aspectos com brokers provisionados.

Os rastros de falha usam transportes em memória e um relógio falso. Eles não mostram
uma queda real de rede, uma interrupção parcial do fluxo de resposta do Streamable HTTP durante o progresso ou o laboratório
ou o laboratório# C Tasks.

## Verificação e resumo

O fluxo de progresso de uma chamada de ferramenta é uma assinatura durável de broker?
Não. Ele pertence àquela solicitação; a repetição durável e os pontos de verificação são questões distintas
da aplicação e do broker. O exemplo local processa um lote sintético limitado,
não eventos em tempo real.

Um servidor confirmou o recebimento do seu `tasks/cancel`. O trabalho parou? Não
necessariamente. O cancelamento é cooperativo, então continue consultando se o resultado
for importante. E, se o fluxo de listen cair, conecte-se novamente e releia: o novo
fluxo não reproduzirá o que você perdeu.

## Próximos passos

**Anterior:** [pesquisa na web](../web-search-mcp/README.md) ·
**Próxima:** [pesquisa na web em tempo real](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->