# Processar dados em tempo real através do MCP

> Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Os exemplos executáveis usam Python **3.13.17** e `mcp` **2.3.0** de
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Nível 5 · Avançado · Estimativa de 60–120 minutos**, sem contar a configuração, as transferências
e o aprovisionamento na cloud. Conclua [o Módulo 09](../../09-CaseStudy/README.md)
e prepare o [ambiente de teste local](../README.md#run-and-validate).
Um broker é um serviço que recebe e distribui eventos entre aplicações.
Uma subscrição do Pulsar define a forma como os consumidores partilham e confirmam mensagens.
Os eventos enviados pelo servidor (SSE) são uma forma de um servidor enviar eventos através de HTTP.

## Objetivos de aprendizagem

- Distinguir o fluxo de dados do broker do fluxo de respostas do MCP.
- Processar um lote limitado de eventos com progresso associado ao pedido.
- Aplicar políticas de controlo de fluxo, cancelamento, ordenação e repetição.
- Escolher entre um identificador de tarefa, uma subscrição e o progresso do pedido, e
  recuperar da falha de cada um.
- Conceber uma integração com Kafka/ou Pulsar por trás de um endpoint MCP interoperável.

## Executar o exemplo

Comece por `stream_observations` em
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Processa 1–10
observações sintéticas, comunica o progresso após cada uma e devolve um
resultado estruturado final. Os valores sintéticos são dados de teste explícitos, não uma
alternativa de produção para quando um broker falha.

A partir de `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

O teste efetua chamadas através do SDK oficial, verifica a ordem das observações e as
três atualizações de progresso, e verifica o `resultType: "complete"`.
Na saída do cliente, procure um resultado que contenha três observações com
valores de sequência `0`, `1`e `2`. Se a importação de Python falhar, ative o
ambiente a partir da [configuração do módulo](../README.md#run-and-validate).
O [adaptador de fila](../../../../05-AdvancedTopics/samples/queue_transport.py) demonstra filas limitadas de
uma mensagem e uma limpeza determinística do transporte.

## Três fluxos diferentes

| Fluxo | Finalidade | Duração |
| --- | --- | --- |
| Tópico do broker | Eventos duradouros e pontos de verificação | Independente do MCP |
| Resposta da ferramenta/progresso | Comunica o trabalho de uma operação | Esse pedido |
| `subscriptions/listen` | Notificações de alteração ativadas explicitamente | Um fluxo POST |

Não envie telemetria arbitrária como notificações de alteração de recursos do MCP nem mantenha
um pedido de ferramenta aberto indefinidamente como uma subscrição genérica do broker. Exponha
consultas limitadas, instantâneos ou identificadores de cursor emitidos pelo servidor, adequados à
aplicação. Os identificadores têm de expirar, poder ser revogados e ser autorizados em cada utilização.

O MCP não tem inicialização ao nível da ligação nem uma sessão de protocolo. Um
fluxo de resposta interrompido perde o pedido em curso; o HTTP Streamable atual não
retoma através dos IDs de evento SSE nem do `Last-Event-ID`. Um cursor da aplicação pode
permitir uma repetição intencional, mas isso não equivale à retoma do transporte.

## Pergunta outra vez mais tarde, avisa-me quando houver alterações ou diz-me como está a correr

Quando um cliente não pode simplesmente esperar por uma resposta, está a fazer uma de três
perguntas. O MCP 2026-07-28 responde a cada uma com um mecanismo diferente, e cada
um falha de forma diferente. Escolha com base na pergunta que está a fazer, não na palavra
«fluxo»:

| Padrão | Mecanismo MCP | Fluxo utilizado | Quem o inicia | O que acontece em caso de falha | O que faz o cliente a seguir | Laboratório |
| --- | --- | --- | --- | --- | --- | --- |
| **Pergunta outra vez mais tarde** | A extensão Tasks, `io.modelcontextprotocol/tasks`. É uma extensão Beta que tem de ativar; não faz parte do protocolo principal. Uma chamada devolve um identificador de tarefa; depois, utiliza `tasks/get`, `tasks/update`, e `tasks/cancel`. | Nenhum fluxo permanece aberto. Cada consulta é um pedido curto com a sua própria resposta. | O cliente declara a extensão. O servidor decide, para cada pedido, se devolve um identificador. | A tarefa de outro chamador `tasks/get` recebe `-32602`. Um `tasks/cancel` é confirmado enquanto a tarefa ainda está `working`. | Guarde o ID da tarefa num armazenamento duradouro e consulte em `pollIntervalMs` até a tarefa atingir um estado terminal. | [Laboratório de Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Avisa-me quando o catálogo for alterado** | Núcleo `subscriptions/listen`, com filtros como `toolsListChanged` ou `resourceSubscriptions`, uma confirmação e notificações identificadas com o ID da subscrição. | O fluxo de resposta de longa duração do próprio pedido de escuta. | O cliente, indicando os tipos de notificação que pretende receber. | O fluxo termina sem um `subscriptions/listen` resultado. Uma alteração ocorrida enquanto estava interrompido não é repetida. | Volte a escutar com um novo ID de pedido, aguarde a nova confirmação e, em seguida, volte a ler aquilo de que depende. | [Laboratório de subscrições](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Diz-me como está a correr este pedido** | Núcleo `notifications/progress`, associado ao `progressToken` que o pedido enviou em `_meta`. | O fluxo de resposta desse único pedido. | O cliente, enviando um `progressToken`. O servidor decide se comunica o progresso. | A resposta perde-se depois de o progresso chegar a 2 de 2. Nada retoma o fluxo nem volta a entregar a resposta. | Volte a ler para saber o resultado ou envie um novo pedido com um novo ID de pedido. Inclua uma chave de operação nas escritas. | [Laboratório de subscrições, fluxo de chamadas](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Pode utilizá-los em conjunto. O laboratório de subscrições mantém um fluxo de escuta aberto
enquanto chama uma ferramenta que comunica o progresso, e o cliente distingue os dois
através de `subscriptionId` e `progressToken`.

### Capturar e verificar os rastos

Cada rasto de falha abaixo provém de uma execução real do código do servidor dos próprios laboratórios,
não de um exemplo escrito à mão. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) executa
cada cenário num processo Python separado, regista todas as mensagens e injeta
uma falha. A partir de `05-AdvancedTopics/mcp-realtimestreaming/traces`, execute:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` volta a executar ambos os laboratórios e compara uma captura nova com os
dados de teste guardados. Apresenta `Checked 3 fixtures: a fresh capture of each lab matches.`
Execute o script sem `--check` para reescrever os dados de teste depois de uma alteração no laboratório.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) lê apenas os dados de teste guardados, pelo que
não precisa de rede. Termina com `Ran 19 tests` e `OK`, e cada teste tem o
nome da afirmação que verifica, como
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Cada excerto é condensado numa linha por mensagem:

- `->` é do cliente para o servidor, `<-` é do servidor para o cliente e `XX` é uma mensagem do servidor
  que o relay de teste descartou.
- `#` As linhas mostram o que a aplicação cliente observou ou uma etapa executada pelo laboratório.
- Os excertos omitem `jsonrpc`, a versão do protocolo por pedido, `_meta` (as informações do cliente
  e as capacidades), as indicações de cache, os TTL, os carimbos temporais das tarefas,
  `isError: false`, o conteúdo `type`, e o `uri` e `mimeType` nos resultados de leitura. Também omitem as
  e `server/discover` das trocas. Mantêm `tools/list`
  e o ID da subscrição. Os dados de teste `progressToken` contêm todas as mensagens, e
  verifica cada linha de excerto em relação aos mesmos. `test_readme_excerpts_come_from_the_fixtures`
  Rasto de falha: perguntar outra vez mais tarde

### Origem:

tasks-ask-again-later.json [capturado a partir do](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
laboratório Python de Tasks [através de HTTP Streamable em memória. Cada par](../mcp-tasks/solution/python/README.md)
e `->` é um POST e a respetiva `<-` resposta HTTP. Alice e Bob são clientes distintos, cada um com os seus próprios tokens bearer,
pelo que cada um começa no ID de pedido 1, com
substitui o ID de tarefa aleatório, e o dispositivo de teste nunca regista o `server/discover`. `<taskId>`
cabeçalho. `Authorization`
O que demonstra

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

**um identificador de tarefa não é uma credencial e uma confirmação de cancelamento:** não significa que o trabalho terminou. O pedido de Bob é recusado e a tarefa de Alice
mantém-se
até uma consulta posterior mostrar `working` Numa resposta de `cancelled`.

, `tasks/get` descreve a própria resposta, `resultType: "complete"` e
descreve a tarefa. Estas regras constam da `status` especificação Tasks
[Cancelamento de tarefas](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Cancelamento de tarefas](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  «Em caso de sucesso, o servidor **TEM DE** confirmar o pedido com um resultado
  vazio.» O estado observável da tarefa "**PODE** continuar a ser `working` (ou algum
  outro estado não terminal) após a confirmação.» «O cancelamento é
  **cooperativo**: O pedido assinala a intenção e o servidor decide se
  e quando a respeita.»
- [Considerações de segurança](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  «Os servidores **TÊM DE** efetuar verificações de autenticação e autorização em cada pedido relacionado com tarefas
  para garantir que o cliente tem permissão para aceder a uma
  tarefa.»
- [Consulta de tarefas](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  «Os clientes **DEVEM** guardar os IDs das tarefas num armazenamento duradouro para que a consulta possa
  ser retomada após uma falha ou reinício.»

Para um «Inválido ou inexistente `taskId`», os
[erros de protocolo](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
da especificação indicam: «Os servidores **TÊM DE** devolver este erro para `tasks/get`», ou seja, `-32602`. A
especificação não define um erro para a tarefa de outro chamador. Devolver o mesmo
`-32602` é a
[prática](../mcp-tasks/README.md#practice-in-this-lab)do laboratório, para que um chamador não possa
saber se a tarefa de outra pessoa existe. A especificação também permite que um cliente deixe de
consultar depois de invocar `tasks/cancel`. Se o resultado for importante para si, continue a
consultar: o trabalho ainda pode terminar como `completed`.

### Rasto de falha: avisar-me quando o catálogo for alterado

Origem:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
capturado a partir do [laboratório de subscrições](../../03-GettingStarted/19-subscriptions/README.md)
através dos fluxos em memória do SDK oficial, que transportam as mesmas mensagens que
o stdio. `A`, `writer`, e `B` são três ligações de cliente a um servidor e
a um quadro. Os IDs de pedido são os próprios IDs do SDK e nada é ocultado.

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

**O que demonstra:** o novo fluxo de escuta recebe um novo ID e uma nova
confirmação, mas não a alteração que perdeu. O cliente só fica a saber da alteração
`Missed during disconnect` ao voltar a ler o quadro, que passou da
revisão 0 para a revisão 1.

Estas regras constam da página de
[Subscrições](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Confirmação](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  «O servidor **TEM DE** enviar `notifications/subscriptions/acknowledged` como primeira mensagem que contém o ID da subscrição em
  no âmbito de `_meta` Encerramento gracioso
  `io.modelcontextprotocol/subscriptionId`".
- [um transporte que se fecha sem o resultado de conclusão «indica uma](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  desconexão inesperada, que o cliente
  PODE **tratar como motivo para** voltar a ligar-se». No stdio, «o cliente
  TEM DE **reenviar** para `subscriptions/listen` restabelecer as subscrições — o servidor não mantém qualquer estado de subscrição
  entre reconexões.»
  Nada no novo fluxo volta a entregar a alteração perdida; por isso, voltar a ler após

a nova confirmação é a forma de o cliente recuperar as alterações. O laboratório subscreve as atualizações de um único
recurso. Os
, e `toolsListChanged`, `promptsListChanged`filtros utilizam o mesmo fluxo de escuta, a mesma confirmação e o mesmo mecanismo de
`resourcesListChanged` recuperação, mas este rasto não os testa.
Rasto de falha: dizer-me como está a correr este pedido

### Origem:

progress-request-status.json [capturado a partir das ferramentas](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
e `import_tasks` do laboratório de subscrições através `add_task` dos mesmos fluxos em memória. A ligação
já tem o fluxo de escuta `C` aberto. O relay descarta duas respostas: o
`listen-1` resultado após `import_tasks` ambas as notificações de progresso e a resposta a uma
chamada com chave. O tempo limite de um segundo do SDK `add_task`indica então
O que demonstra `-32001`.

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

**o progresso chegou a 2 de 2, mas a resposta nunca chegou, por isso:** .
A notificação de progresso informou o cliente de que o trabalho estava a decorrer, não como terminou. O cliente
fica a saber o resultado da importação através da leitura e repete a escrita como um novo pedido
(ID 4, não 3) com a mesma chave de operação, que o servidor não aplica
duas vezes.

Estas regras vêm da especificação:

- [Registo de alterações, alteração principal 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «Notificações com âmbito de pedido, como `notifications/progress` e
  `notifications/message` continuam a ser transmitidas no fluxo de resposta do
  pedido a que dizem respeito, e não no `subscriptions/listen` fluxo».
- [Registo de alterações, alteração principal 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «Uma falha no fluxo de resposta faz perder o pedido em curso; os clientes **TÊM DE**
  voltar a emiti-lo como um novo pedido com um novo ID de pedido».
- [Progresso](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  «As notificações de progresso **TÊM DE** cessar após a conclusão».
- [Cancelamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  em stdio, «O cliente **TEM DE** enviar uma `notifications/cancelled`
  notificação que faça referência ao ID do pedido». Em Streamable HTTP, «Fechar o
  fluxo de resposta SSE é o sinal de cancelamento».

Nestes fluxos em memória, tal como em stdio, a atualização de escuta e o progresso
partilham um único canal; `subscriptionId` e `progressToken` mantenha-os separados. Em
Streamable HTTP, o progresso seria transmitido no `tools/call` próprio fluxo SSE do
pedido. `-32001` é o código de tempo limite do SDK de Python, não um erro da especificação:
o registo de alterações deixa `-32000` para `-32019` ser definido pela implementação. O
`operation_key` argumento
da funcionalidade; consulte os [componentes auxiliares de fiabilidade](../../08-BestPractices/reliability-sidecars/README.md).

## Ligar Kafka ou Pulsar por detrás de uma ferramenta

Mantenha o servidor MCP padrão como interface pública e utilize um broker
consumidor internamente. Para Kafka, defina a autorização da partição do/tópico,
a propriedade do grupo de consumidores, a confirmação de offsets e o tratamento de duplicados. Para Pulsar,
defina o tipo de subscrição, as confirmações, as confirmações negativas e a
política de reentrega. Não utilize um tópico ou uma subscrição fornecidos pelo modelo para contornar
uma lista de permissões.

Limite as filas internas e utilize controlo de fluxo em vez de memória ilimitada.
Propague os prazos e o cancelamento e feche os consumidores durante a
limpeza do ciclo de vida. Separe a confirmação de receção do processamento bem-sucedido.
Registe um ponto de controlo seguro apenas depois de o invariante da aplicação ser satisfeito.
Nem o MCP nem um broker garantem automaticamente que um efeito secundário ocorra exatamente uma vez.

Para IoT, utilize a hora do evento e tolere leituras atrasadas. Para decisões financeiras ou operacionais,
não confunda baixa latência com correção; defina políticas para dados desatualizados e
fora de ordem. Para análise de dados, separe as cargas de trabalho de reprodução/e de preenchimento retroativo das
pedidos interativos e proteja as quotas partilhadas.

## Testes e limites da evidência

Substitua o produtor sintético de observações por um broker que controla, mantendo
a interface limitada da ferramenta. Teste eventos duplicados e fora de ordem, falhas do consumidor,
um cursor expirado, o cancelamento e uma fila interna cheia. Meça
também a idade dos eventos de ponta a ponta, além da latência dos pedidos.

O exemplo local testa a fronteira do MCP; não demonstra uma ligação em direto ao
Kafka/ou ao Pulsar, reprodução persistente, implementação na nuvem, débito ou uma
plataforma completa de processamento de eventos. Teste esses aspetos com brokers aprovisionados.

Os rastos de falha utilizam transportes em memória e um relógio simulado. Não mostram
uma falha de rede real, um fluxo de resposta Streamable HTTP que se interrompa a meio
do progresso, ou do laboratório C# de tarefas

## Verificação e recapitulação

O fluxo de progresso de uma chamada de ferramenta é uma subscrição persistente de um broker?
Não. Pertence ao pedido; a reprodução persistente e os pontos de controlo são questões distintas
da aplicação e do broker. O exemplo local processa um lote sintético limitado,
não eventos em direto.

Um servidor confirmou a receção do seu `tasks/cancel`. O trabalho terminou? Não
necessariamente. O cancelamento é cooperativo, por isso continue a consultar o estado se o resultado
for importante. E, se o seu fluxo de escuta cair, volte a escutar e leia novamente: o novo
fluxo não reproduzirá o que perdeu.

## O que se segue

**Anterior:** [pesquisa na Web](../web-search-mcp/README.md) ·
**Seguinte:** [pesquisa na Web em tempo real](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->