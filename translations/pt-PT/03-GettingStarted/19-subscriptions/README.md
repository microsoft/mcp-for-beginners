# Subscrições e eventos de alteração

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprenda a saber quando há alterações, em vez de estar sempre a consultá-las. Um cliente abre um
`subscriptions/listen` fluxo, indica quais as alterações que lhe interessam e volta a obter os
dados apenas quando o servidor comunica uma alteração. Também vai aprender o que fazer quando o
fluxo termina, porque os eventos que não recebe nunca são reproduzidos.

Pense numa subscrição como uma notificação de entrega. Não está sempre a verificar
a sua porta. Aguarda a mensagem e, depois, vai buscar a encomenda. Se o seu
telemóvel estava desligado, verifica a porta quando o volta a ligar.

## Objetivos de aprendizagem

- Abrir um `subscriptions/listen` fluxo com um filtro de notificações.
- Verificar o filtro confirmado e o ID da subscrição.
- Voltar a obter um recurso quando chega um `ResourceUpdated` evento e compreender por que motivo
  o SDK invalida primeiro a cópia em cache.
- Distinguir um encerramento normal de um fluxo interrompido.
- Voltar a escutar e a obter os dados após o fim de qualquer fluxo.
- Distinguir o fluxo de escuta de uma chamada separada que comunica o progresso,
  usando um registo de tráfego gravado.
- Repetir uma operação de escrita cuja resposta se perdeu sem a aplicar duas vezes, usando uma
  chave de operação ao nível da aplicação.

## Pré-requisitos

Conclua [a lição sobre o cliente](../02-client/README.md) e
[os pedidos sem estado](../17-stateless-core/README.md). O
[laboratório de cache](../../04-PracticalImplementation/caching/README.md) explica
`ttlMs` e `cache_mode`, que esta lição utiliza.

| Linguagem | Ambiente de execução | SDK fixado | Instruções |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solução em Python](solution/python/README.md) |

Não são necessários recursos na cloud nem credenciais de modelos. O laboratório utiliza apenas o transporte
stdio. As versões de TypeScript e C# não estão implementadas aqui; a
sua ausência não é prova de uma limitação do SDK.

## Como funciona uma subscrição

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: subscriptions/listen (id: listen-1, resourceSubscriptions: [board://tasks])
    S-->>C: notifications/subscriptions/acknowledged (subscriptionId: listen-1)
    C->>S: tools/call add_task
    S-->>C: notifications/resources/updated (subscriptionId: listen-1)
    S-->>C: tools/call result
    C->>S: resources/read board://tasks
    S-->>C: fresh board
    Note over S: Server shuts down or drains
    S-->>C: subscriptions/listen result (resultType: complete)
```

O cliente escolhe os eventos que pretende através destes campos de filtro. Todos são
opcionais; se omitir um campo, não recebe esse evento.

| Campo de filtro | Evento recebido pelo cliente |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` para os URIs indicados |

A [especificação de subscrições](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
estabelece estas regras:

- O servidor **não pode** enviar um tipo de notificação que o cliente não tenha pedido.
- O servidor **tem de** enviar `notifications/subscriptions/acknowledged` primeiro.
  O filtro corresponde ao subconjunto que o servidor aceitou respeitar. O cliente **deve**
  compará-lo com aquilo que pediu.
- Todas as mensagens no fluxo incluem
  `io.modelcontextprotocol/subscriptionId` em `_meta`. O seu valor é o
  ID JSON-RPC do `subscriptions/listen` pedido. Em stdio, os clientes
  **têm de** utilizá-lo para associar as notificações à respetiva subscrição.
- Um cliente **pode** manter várias subscrições em simultâneo.
- Um servidor que termina uma subscrição por iniciativa própria **deve** responder ao
  `subscriptions/listen` pedido original com um `complete` resultado. Trata-se de um
  encerramento normal.
- Em stdio, após uma reconexão, o cliente **tem de** enviar
  `subscriptions/listen` novamente. O servidor não mantém o estado das subscrições.

## Executar o laboratório

Siga o [README da solução em Python](solution/python/README.md). O cliente
inicia o servidor como um subprocesso e, em seguida:

1. Lê o tabuleiro vazio.
2. Começa a escutar atualizações de `board://tasks`.
3. Adiciona uma tarefa, aguarda o evento e volta a ler o tabuleiro.
4. Chama `import_tasks` com uma função de retorno de progresso, enquanto o fluxo de escuta permanece
   aberto. O progresso chega juntamente com a chamada; chega um evento de alteração no
   fluxo de escuta.
5. Chama `drain_subscriptions`, o que faz com que o servidor feche normalmente todos os
   fluxos abertos, como poderia acontecer durante uma implementação.
6. Adiciona outra tarefa enquanto não há ninguém a escutar.
7. Volta a escutar e, em seguida, lê o tabuleiro duas vezes: uma a partir da cache e outra
   com `cache_mode="refresh"`.

Resultado esperado, com os espaços em branco condensados. O valor `revision` de um tabuleiro corresponde à contagem das suas tarefas:
contagem de tarefas:

```json
{
  "initial_board": {"revision": 0, "tasks": []},
  "first_listen": {
    "subscription_id": "listen-1",
    "honored": {"resourceSubscriptions": ["board://tasks"]}
  },
  "event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_event": {"revision": 1, "tasks": ["Draft the lesson"]},
  "import_progress": [[1.0, 2.0], [2.0, 2.0]],
  "import_event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_import": 3,
  "events_after_close": [],
  "first_stream_end": "graceful",
  "second_listen": {"subscription_id": "listen-2"},
  "cached_board_revision": 3,
  "refetched_board": {
    "revision": 4,
    "tasks": ["Draft the lesson", "Edit", "Publish", "Review the lesson"]
  }
}
```

| Resultado | O que mostra |
| --- | --- |
| `honored` | O servidor aceitou o filtro completo. Compare-o com o pedido que fez. |
| `board_after_event` | O valor `ttlMs` do tabuleiro é de 60 segundos, mas a leitura devolveu dados atualizados. O SDK invalidou o tabuleiro em cache antes de lhe entregar o evento. |
| `import_progress` | `[done, total]` correspondem ao par de `notifications/progress`. Pertencem à `import_tasks` chamada, não à subscrição. |
| `import_event` | O lote produziu um evento de alteração no fluxo de escuta. |
| `first_stream_end` | O ciclo terminou sem erro, portanto o servidor fechou o fluxo intencionalmente. |
| `cached_board_revision` | A quarta tarefa foi adicionada enquanto ninguém estava a escutar. Não chegou nenhum evento, por isso a cache ainda contém a revisão 3. |
| `refetched_board` | Voltar a obter os dados depois de começar a escutar novamente devolve a alteração que não recebeu. |

## Distinguir o fluxo de escuta do fluxo da chamada

Uma subscrição e uma chamada que comunica o progresso são pedidos separados, e cada um
tem as suas próprias mensagens. Não os confunda:

| O que quer saber | Pedido com | As mensagens incluem |
| --- | --- | --- |
| «Avise-me quando o tabuleiro mudar» | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, igual ao ID do pedido de escuta |
| «Diga-me como está a correr este pedido» | Qualquer pedido com `_meta.progressToken` | `params.progressToken`, igual ao token enviado por esse pedido |

Registe o tráfego real para o ver. `--record` executa o servidor por detrás de
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), um proxy stdio que
escreve um objeto JSON por mensagem:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Este excerto de uma execução gravada mostra os dois fluxos intercalados numa única
ligação stdio, com uma linha por mensagem:

```text
client  id=listen-1  subscriptions/listen                      resourceSubscriptions=[board://tasks]
server               notifications/subscriptions/acknowledged  subscriptionId=listen-1
client  id=3         tools/call add_task
server               notifications/resources/updated           subscriptionId=listen-1
server  id=3         result
client  id=6         tools/call import_tasks                   progressToken=6
server               notifications/progress (1 of 2)           progressToken=6
server               notifications/progress (2 of 2)           progressToken=6
server               notifications/resources/updated           subscriptionId=listen-1
server  id=6         result
```

O verificador assinala a falha do registo se um pedido que não seja `server/discover` não tiver
a versão do protocolo `2026-07-28`, se a confirmação não incluir um ID de subscrição, se
uma atualização não estiver associada ao pedido de escuta, se a chamada que comunica o progresso
reutilizar o ID de escuta, se o progresso incluir um ID de subscrição ou se a
chamada nunca devolver um resultado. A última linha de um registo completo costuma ser um erro
do pedido `listen-2` aberto: `-32000 Connection closed`: o cliente fechou
a ligação sem terminar primeiro essa escuta.

O gravador funciona com qualquer linguagem. Coloque-o antes do comando do servidor
que o cliente inicia:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Repetir uma escrita perdida sem a duplicar

Os transportes de 2026-07-28 não retomam uma resposta perdida. Quando uma resposta não
chega, o cliente só pode enviar o pedido novamente, e uma repetição é um **novo
pedido com um novo ID JSON-RPC**. O protocolo não consegue dizer ao cliente se
a primeira tentativa já foi executada. Para uma leitura, isso é inofensivo. Para uma escrita, pode
aplicar a alteração duas vezes.

`add_task` aceita um `operation_key` opcional com 8 a 128 caracteres. O
cliente cria uma chave para cada alteração que pretende efetuar e envia a mesma chave em
todas as repetições dessa alteração. O servidor regista o resultado de cada chave. Uma
repetição devolve `Already applied: <original message>` e não volta a escrever nem a
publicar.

Os testes simulam uma resposta perdida: o relay de gravação descarta a primeira
`add_task` resposta, pelo que o cliente excede o tempo limite após um segundo com
`MCPError(-32001, "Request 'tools/call' timed out")`, e o SDK envia
`notifications/cancelled`. A escrita já foi efetuada. O cliente tenta novamente:

| Repetição | Estado posterior do tabuleiro | Atualizações transmitidas | Resposta à repetição |
| --- | --- | --- | --- |
| Com `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Sem chave | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> O SDK de Python combina os eventos idênticos que ainda não leu, pelo que o
> fluxo de escuta produziu um único evento em **ambas as** execuções, embora o servidor tenha enviado dois
> sem uma chave. Considere um evento como um sinal para voltar a obter os dados, não como um registo de alterações.
> Conte as alterações a partir dos dados ou do tráfego, nunca dos eventos produzidos.

Estas são práticas de engenharia, não regras do protocolo:

- Repita as tentativas após tempos limite e ligações interrompidas usando a mesma chave. Não repita silenciosamente
  falhas de autenticação ou autorização. Um resultado de ferramenta com
  `isError: true` significa que a chamada foi executada; não a repita sem verificar.
- O cancelamento é um pedido, não uma garantia. O servidor pode concluir a escrita
  antes de receber `notifications/cancelled`.
- Este tabuleiro tem um único utilizador, pelo que as chaves são válidas para todo o tabuleiro. Num serviço real, as chaves são associadas
  ao utilizador e à ferramenta, expiram após um período de retenção e são
  armazenadas na mesma transação que a escrita.

## Lidar com todas as formas de terminar um fluxo

Os eventos nunca são reproduzidos, pelo que qualquer forma de terminar leva à mesma recuperação: volte a escutar
e, em seguida, obtenha novamente tudo aquilo de que depende, ignorando uma cópia em cache. A
diferença reside apenas na forma como fica a saber que o fluxo terminou.

| Como termina | O que faz o SDK de Python | O que deve fazer |
| --- | --- | --- |
| Encerramento normal: o servidor envia um `complete` resultado | O `async for` ciclo termina normalmente | Volte a escutar quando estiver pronto e, em seguida, obtenha novamente os dados |
| Fluxo interrompido: a ligação falha sem resultado | O ciclo gera uma exceção `SubscriptionLost` | Reconecte-se, se necessário, volte a escutar e, em seguida, obtenha novamente os dados |
| O seu código sai do bloco `async with` bloco | O SDK cancela o `subscriptions/listen` pedido | Nada, a menos que ainda precise de receber eventos |
| Mais de 1 024 eventos por ler | O SDK termina o fluxo como perdido e gera uma exceção `SubscriptionLost` | Leia os eventos prontamente; volte a escutar e obtenha novamente os dados |

Não chame repetidamente `listen()` num cliente desligado. O
[teste de ligação interrompida](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) demonstra
a sequência de recuperação:

1. Detete `SubscriptionLost` quando a saída de transporte do servidor se fecha sem um
   resultado `subscriptions/listen` final.
2. Saia dos contextos antigos da subscrição e do cliente para que as respetivas tarefas sejam limpas.
3. Abra um **novo transporte e cliente**. Uma cache de respostas partilhada ainda pode conter um tabuleiro aparentemente atualizado, mas desatualizado; a reconexão não o atualiza.
   ainda pode conter um tabuleiro com aspeto atualizado, mas desatualizado; a reconexão não o atualiza.
4. Envie `subscriptions/listen` novamente e verifique a nova confirmação e o filtro.
5. Leia o tabuleiro com `cache_mode="refresh"` para reconciliar as alterações não recebidas.
6. Trate os eventos seguintes normalmente. O SDK invalida a entrada correspondente antes de
   lhe entregar cada evento, pelo que essas leituras não precisam de `refresh`.

O teste mantém o tabuleiro em memória enquanto substitui a ligação. Fecha
um transporte de fluxo de memória do SDK para gerar EOF, em vez de injetar
`SubscriptionLost` ou de chamar a ferramenta de encerramento normal no primeiro fluxo.
Em seguida, faz uma alteração enquanto está desligado, prova que nenhum evento perdido é
reproduzido e recebe uma nova atualização após a recuperação. Trata-se de um teste determinístico de
perda de transporte, não de uma falha de TCP nem de um reinício do subprocesso.

Um ciclo de recuperação em produção deve assinalar a desconexão, aplicar um
intervalo de espera limitado com variação aleatória e respeitar o cancelamento. Não repita silenciosamente falhas de autenticação
ou autorização. Volte a validar o contexto de autorização antes de reutilizar
uma cache partilhada; a [partição da cache](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
continua a aplicar-se após uma reconexão.

> [!TIP]
> Volte a obter os dados *depois de* o novo fluxo ser confirmado, não antes. Caso contrário, uma alteração feita
> entre a nova leitura e a confirmação não seria detetada.

## Compreender o servidor

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) utiliza o `Server` de baixo nível para poder
manter uma referência ao respetivo processador de escuta:

- `InMemorySubscriptionBus` transporta eventos dentro de um único processo. `add_task`
  publica `ResourceUpdated(uri="board://tasks")` nele após alterar o
  tabuleiro.
- `ListenHandler(bus)` serve `subscriptions/listen`. Envia a
  confirmação, filtra os eventos por fluxo e identifica cada mensagem com o
  ID da subscrição. `drain_subscriptions` chama o seu `close()` método, que
  inicia o encerramento normal de todos os fluxos sem esperar que terminem.
- O resultado do quadro tem `ttlMs: 60000`. Os eventos de atualização entregues removem a cópia em cache do cliente antes de expirar, mas os eventos perdidos não o podem fazer. Atualize depois de voltar a subscrever.
  cópia antes de expirar, mas os eventos perdidos não o podem fazer. Atualize depois de voltar a subscrever.

`MCPServer` cria um barramento e um manipulador por si. Publique a partir de uma ferramenta com
`await ctx.notify_resource_updated(uri)` ou
`await ctx.notify_tools_changed()`. Passe `subscriptions=False` para desativar
`subscriptions/listen` .

O quadro e o barramento estão na memória: reiniciar o subprocesso de exemplo faz perder as
tarefas. Utilize armazenamento persistente da aplicação se precisar de recuperar o estado após um
reinício do servidor; voltar a ligar-se, por si só, não torna os dados persistentes.

Um barramento em memória só chega aos clientes ligados ao mesmo processo. Se
executar várias réplicas por trás de um balanceador de carga, passe `MCPServer` ou
`ListenHandler` um `SubscriptionBus` apoiado por um serviço partilhado de publicação-subscrição
para que todas as réplicas recebam todos os eventos.

## Verificar o comportamento

Em [`solution/python`](solution/python/README.md), execute os 14 testes em
`test_subscriptions.py`. Utilizam clientes SDK reais e verificam que:

- A confirmação inclui um ID de subscrição e o filtro solicitado.
- Um evento de atualização remove o quadro da cache, pelo que a leitura seguinte chega ao servidor.
- Sem uma subscrição, o quadro em cache permanece desatualizado até o TTL expirar
  ou até atualizar.
- Um evento só chega aos fluxos cujo filtro corresponde ao evento.
- Um encerramento normal termina o ciclo sem erro; uma segunda escuta obtém um novo
  ID, e a nova obtenção devolve a alteração perdida.
- Um EOF de transporte gera `SubscriptionLost`. Um novo cliente e transporte
  voltam a subscrever com um ID novo, atualizam o quadro ainda em cache, não recebem a reprodução
  dos eventos perdidos e recebem normalmente as atualizações seguintes.
- O progresso de `import_tasks` transporta o token de progresso da chamada e nenhum
  ID de subscrição, enquanto o respetivo evento de alteração chega pelo fluxo de escuta.
- Uma nova tentativa após uma resposta perdida utiliza um novo ID JSON-RPC. Com uma chave de operação, o
  quadro contém uma tarefa e a comunicação transmite uma atualização. Sem uma chave, o
  quadro contém duas tarefas e a comunicação transmite duas atualizações.
- O verificador do registo rejeita uma atualização não correlacionada, um progresso que transporte um
  ID de subscrição e um pedido que declare `2025-11-25`.
- `add_task` rejeita um título em branco e uma chave de operação com menos de oito
  caracteres; `import_tasks` rejeita um lote vazio.
- O cliente documentado apresenta o resultado mostrado anteriormente, e o respetivo registo da
  comunicação stdio passa no verificador.

## O que isto substitui

`subscriptions/listen` substitui `resources/subscribe`,
`resources/unsubscribe`, e o fluxo autónomo de eventos HTTP GET. Em HTTP,
cada pedido de escuta obtém o seu próprio fluxo de resposta, e o cliente cancela-o
ao fechá-lo. Numa ligação que tenha negociado uma versão anterior do protocolo, o
SDK Python gera `ListenNotSupportedError` e encaminha-o para a API mais antiga. Consulte o
`subscribe_resource()` registo de alterações de
[2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
e [o que mudou em 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Proveniência do código-fonte

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`, e
  `src/mcp/server/mcpserver/context.py`.
- O caso de teste de perda de transporte utiliza
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Especificação de subscrições](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Regressar ao [percurso de aprendizagem do módulo](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->