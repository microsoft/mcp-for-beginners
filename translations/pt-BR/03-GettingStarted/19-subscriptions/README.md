# Assinaturas e eventos de alteração

Esta lição tem como alvo a [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprenda a receber notificações de alterações em vez de consultá-las continuamente. Um cliente abre um
`subscriptions/listen` fluxo, informa quais alterações lhe interessam e busca novamente
os dados somente quando o servidor relata uma alteração. Você também aprende o que fazer quando o
fluxo termina, pois os eventos perdidos nunca são reproduzidos.

Pense em uma assinatura como uma notificação de entrega. Você não fica verificando
a porta de casa. Espera a mensagem e então vai buscar o pacote. Se o seu
celular estava desligado, você verifica a porta uma vez quando ele volta a funcionar.

## Objetivos de aprendizagem

- Abrir um `subscriptions/listen` fluxo com um filtro de notificações.
- Verificar o filtro confirmado e o ID da assinatura.
- Buscar novamente um recurso quando um `ResourceUpdated` evento chegar e entender por que
  o SDK remove primeiro a cópia em cache.
- Diferenciar um encerramento normal de um fluxo interrompido.
- Escutar novamente e buscar os dados outra vez após o fim de qualquer fluxo.
- Diferenciar o fluxo de escuta de uma chamada separada que relata o progresso,
  usando um registro de tráfego capturado.
- Tentar novamente uma gravação cuja resposta foi perdida sem aplicá-la duas vezes, usando uma
  chave de operação no nível da aplicação.

## Pré-requisitos

Conclua [a lição sobre o cliente](../02-client/README.md) e
[solicitações sem estado](../17-stateless-core/README.md). O
[laboratório de cache](../../04-PracticalImplementation/caching/README.md) explica
`ttlMs` e `cache_mode`, que esta lição utiliza.

| Linguagem | Ambiente de execução | SDK fixado | Instruções |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solução em Python](solution/python/README.md) |

Não são necessários recursos de nuvem nem credenciais de modelo. O laboratório usa apenas o transporte
stdio. As versões em TypeScript e C# não foram implementadas aqui; a
ausência delas não é evidência de uma limitação do SDK.

## Como funciona uma assinatura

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

O cliente escolhe os eventos que deseja usando estes campos de filtro. Todos são
opcionais; se algum for omitido, o cliente não recebe aquele evento.

| Campo do filtro | Evento recebido pelo cliente |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` para os URIs listados |

A [especificação de assinaturas](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
define estas regras:

- O servidor **não deve** enviar um tipo de notificação que o cliente não solicitou.
- O servidor **deve** enviar `notifications/subscriptions/acknowledged` primeiro.
  O filtro é o subconjunto que o servidor concordou em respeitar. O cliente **deve**
  compará-lo com o que solicitou.
- Cada mensagem no fluxo contém
  `io.modelcontextprotocol/subscriptionId` em `_meta`. Seu valor é o
  ID JSON-RPC da `subscriptions/listen` solicitação. Em stdio, os clientes
  **devem** usá-lo para associar as notificações à assinatura.
- Um cliente **pode** manter várias assinaturas ao mesmo tempo.
- Um servidor que encerre uma assinatura por conta própria **deve** responder à
  `subscriptions/listen` solicitação original com um `complete` resultado. Esse é um encerramento
  normal.
- Em stdio, após uma reconexão, o cliente **deve** enviar
  `subscriptions/listen` novamente. O servidor não mantém o estado da assinatura.

## Execute o laboratório

Siga o [README da solução em Python](solution/python/README.md). O cliente
inicia o servidor como um subprocesso e então:

1. Lê o tabuleiro vazio.
2. Escuta atualizações de `board://tasks`.
3. Adiciona uma tarefa, espera o evento e lê o tabuleiro novamente.
4. Faz uma chamada a `import_tasks` com um callback de progresso enquanto o fluxo de escuta permanece
   aberto. O progresso chega junto com a chamada; um evento de alteração chega pelo
   fluxo de escuta.
5. Chama `drain_subscriptions`, que faz o servidor encerrar normalmente todos os
   fluxos abertos, como poderia acontecer durante uma implantação.
6. Adiciona outra tarefa enquanto ninguém está escutando.
7. Escuta novamente e lê o tabuleiro duas vezes: uma vez do cache e outra
   com `cache_mode="refresh"`.

Saída esperada, com espaços em branco condensados. O valor de `revision` de um tabuleiro é a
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

| Saída | O que isso mostra |
| --- | --- |
| `honored` | O servidor concordou com o filtro inteiro. Compare-o com sua solicitação. |
| `board_after_event` | O valor de `ttlMs` do tabuleiro é 60 segundos, mas a leitura retornou dados atualizados. O SDK removeu o tabuleiro em cache antes de entregar o evento a você. |
| `import_progress` | `[done, total]` pares de `notifications/progress`. Eles pertencem à `import_tasks` chamada, não à assinatura. |
| `import_event` | O lote produziu um evento de alteração no fluxo de escuta. |
| `first_stream_end` | O loop terminou sem erro, então o servidor fechou o fluxo intencionalmente. |
| `cached_board_revision` | A quarta tarefa foi adicionada enquanto ninguém escutava. Nenhum evento chegou, então o cache ainda contém a revisão 3. |
| `refetched_board` | Buscar os dados novamente depois de voltar a escutar retorna a alteração que você perdeu. |

## Diferencie o fluxo de escuta do fluxo da chamada

Uma assinatura e uma chamada que relata progresso são solicitações separadas, e cada uma
tem suas próprias mensagens. Não as confunda:

| O que você quer saber | Solicite com | As mensagens contêm |
| --- | --- | --- |
| “Avise-me quando o tabuleiro mudar” | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, igual ao ID da solicitação de escuta |
| “Avise-me sobre o andamento desta solicitação” | Qualquer solicitação com `_meta.progressToken` | `params.progressToken`, igual ao token enviado por essa solicitação |

Registre o tráfego real para ver isso. `--record` executa o servidor por trás de
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), um proxy stdio que
grava um objeto JSON por mensagem:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Este trecho de uma execução gravada mostra os dois fluxos intercalados em uma única
conexão stdio, condensados em uma linha por mensagem:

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

O verificador reprova o registro se uma solicitação diferente de `server/discover` não tiver
a versão do protocolo `2026-07-28`, se a confirmação não tiver um ID de assinatura, se
uma atualização não estiver correlacionada com a solicitação de escuta, se a chamada que relata o progresso
reutilizar o ID de escuta, se o progresso contiver um ID de assinatura ou se a
chamada nunca retornar um resultado. A última linha de um registro completo costuma ser um erro
da solicitação `listen-2` aberta: `-32000 Connection closed`o cliente fechou
a conexão sem antes encerrar essa escuta.

O gravador funciona com qualquer linguagem. Coloque-o antes do comando do servidor
que o cliente inicia:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Tente novamente uma gravação perdida sem duplicá-la

Os transportes de 2026-07-28 não retomam uma resposta perdida. Quando uma resposta não
chega, o cliente só pode enviar a solicitação novamente, e uma nova tentativa é uma **nova
solicitação com um novo ID JSON-RPC**. O protocolo não consegue informar ao cliente se
a primeira tentativa já foi executada. Para uma leitura, isso não causa problemas. Para uma gravação, ela pode
aplicar a alteração duas vezes.

`add_task` aceita um `operation_key` opcional de 8 a 128 caracteres. O
cliente cria uma chave para cada alteração que pretende fazer e envia a mesma chave em
todas as tentativas dessa alteração. O servidor registra o resultado de cada chave. Uma
repetição retorna `Already applied: <original message>` e não grava nem
publica novamente.

Os testes simulam uma resposta perdida: o relay de gravação descarta a primeira
`add_task` resposta, então o cliente atinge o tempo limite após um segundo com
`MCPError(-32001, "Request 'tools/call' timed out")`, e o SDK envia
`notifications/cancelled`. A gravação já aconteceu. Em seguida, o cliente tenta novamente:

| Nova tentativa | Tabuleiro depois | Atualizações no tráfego | Resposta da nova tentativa |
| --- | --- | --- | --- |
| Com `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Sem chave | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> O SDK Python combina eventos idênticos que você ainda não leu, então o
> fluxo de escuta forneceu um evento nas **duas** execuções, embora o servidor tenha enviado dois
> sem uma chave. Trate um evento como uma indicação para buscar os dados novamente, não como um registro de alterações.
> Conte as alterações a partir dos dados ou do tráfego, nunca dos eventos recebidos.

Estas são práticas de engenharia, não regras do protocolo:

- Tente novamente após tempos limite e conexões interrompidas usando a mesma chave. Não tente novamente silenciosamente
  falhas de autenticação ou autorização. Um resultado de ferramenta com
  `isError: true` significa que a chamada foi executada; não tente novamente às cegas.
- O cancelamento é uma solicitação, não uma garantia. O servidor pode concluir a gravação
  antes de receber `notifications/cancelled`.
- Este tabuleiro tem um usuário, então suas chaves são válidas para o tabuleiro inteiro. Um serviço real limita o escopo
  das chaves ao chamador e à ferramenta, expira-as após um período de retenção e
  armazena cada chave na mesma transação da gravação.

## Lide com todas as formas de encerramento de um fluxo

Os eventos nunca são reproduzidos, então todo encerramento leva à mesma recuperação: escute
novamente e busque outra vez tudo de que você depende, ignorando uma cópia em cache. A
diferença está apenas em como você fica sabendo que o fluxo terminou.

| Como termina | O que o SDK Python faz | O que você faz |
| --- | --- | --- |
| Encerramento normal: o servidor envia um `complete` resultado | O `async for` loop termina normalmente | Escute novamente quando quiser e então busque os dados outra vez |
| Fluxo interrompido: a conexão falha sem resultado | O loop gera uma exceção `SubscriptionLost` | Reconecte, se necessário, escute novamente e então busque os dados outra vez |
| Seu código sai do bloco `async with` de contexto | O SDK cancela a `subscriptions/listen` solicitação | Nada, a menos que você ainda precise receber eventos |
| Mais de 1.024 eventos não lidos | O SDK encerra o fluxo como perdido e gera uma exceção `SubscriptionLost` | Leia os eventos prontamente; escute novamente e busque os dados outra vez |

Não chame repetidamente `listen()` em um cliente desconectado. O
[teste de conexão interrompida](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) demonstra
a sequência de recuperação:

1. Observe `SubscriptionLost` quando a saída de transporte do servidor fecha sem
   um resultado `subscriptions/listen` final.
2. Saia dos contextos antigos da assinatura e do cliente para que as tarefas sejam limpas.
3. Abra um **novo transporte e cliente**. Um cache de respostas compartilhado ainda pode conter um tabuleiro com aparência atual, mas desatualizado; reconectar não o atualiza.
   e atualizado; reconectar não o torna atual.
4. Envie `subscriptions/listen` novamente e verifique a nova confirmação e o filtro.
5. Leia o tabuleiro com `cache_mode="refresh"` para reconciliar as alterações perdidas.
6. Lide normalmente com os eventos seguintes. O SDK remove a entrada correspondente antes de
   entregar cada evento, então essas leituras não precisam de `refresh`.

O teste mantém o tabuleiro na memória enquanto substitui a conexão. Ele fecha
um transporte de fluxo de memória do SDK para produzir EOF, em vez de injetar
`SubscriptionLost` ou chamar a ferramenta de encerramento normal no primeiro fluxo.
Em seguida, ele faz uma alteração enquanto está desconectado, comprova que nenhum evento perdido é
reproduzido e recebe uma nova atualização após a recuperação. Este é um teste determinístico de
perda de transporte, não um teste de falha TCP ou reinicialização de subprocesso.

Um loop de recuperação em produção deve informar a desconexão, aplicar uma espera
progressiva limitada com jitter e respeitar o cancelamento. Não tente novamente silenciosamente falhas de autenticação
ou autorização. Revalide o contexto de autorização antes de reutilizar
um cache compartilhado; o [particionamento do cache](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
continua valendo após uma reconexão.

> [!TIP]
> Busque os dados novamente *depois que* o novo fluxo for confirmado, não antes. Caso contrário, uma alteração feita
> entre a nova busca e a confirmação poderia ser perdida.

## Entenda o servidor

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) usa o nível baixo de `Server` para poder
manter uma referência ao manipulador de escuta:

- `InMemorySubscriptionBus` transporta eventos dentro de um único processo. `add_task`
  publica `ResourceUpdated(uri="board://tasks")` nele após alterar o
  tabuleiro.
- `ListenHandler(bus)` disponibiliza `subscriptions/listen`. Ele envia a
  confirmação, filtra eventos por fluxo e marca cada quadro com o
  ID da assinatura. `drain_subscriptions` chama seu método `close()` , que
  inicia um encerramento normal de todos os fluxos sem esperar que terminem.
- O resultado do quadro tem `ttlMs: 60000`. Os eventos de atualização entregues removem a
  cópia do cliente antes do vencimento, mas os eventos perdidos não conseguem fazer isso. Atualize após ouvir novamente.

`MCPServer` cria um barramento e um manipulador para você. Publique a partir de uma ferramenta com
`await ctx.notify_resource_updated(uri)` ou
`await ctx.notify_tools_changed()`. Passe `subscriptions=False` para desativar
`subscriptions/listen` .

O quadro e o barramento ficam na memória: reiniciar o subprocesso de exemplo apaga suas
tarefas. Use armazenamento persistente na aplicação se precisar recuperar o estado após uma
reinicialização do servidor; reconectar não torna os dados persistentes.

Um barramento em memória só alcança clientes conectados ao mesmo processo. Se você
executar várias réplicas atrás de um balanceador de carga, passe `MCPServer` ou
`ListenHandler` um `SubscriptionBus` respaldado por um serviço compartilhado de publicação e assinatura
para que todas as réplicas recebam todos os eventos.

## Verifique o comportamento

Em [`solution/python`](solution/python/README.md), execute os 14 testes em
`test_subscriptions.py`. Eles usam clientes reais do SDK e verificam que:

- O reconhecimento contém um ID de assinatura e o filtro solicitado.
- Um evento de atualização remove o quadro em cache, então a próxima leitura chega ao servidor.
- Sem uma assinatura, o quadro em cache permanece desatualizado até que o TTL expire
  ou você atualize.
- Um evento só chega aos fluxos cujo filtro corresponde a ele.
- Um encerramento normal termina o loop sem erro; uma segunda escuta recebe um novo
  ID, e buscar novamente retorna a alteração perdida.
- Um EOF de transporte gera `SubscriptionLost`. Um novo cliente e transporte
  ouvem novamente com um ID novo, atualizam o quadro ainda em cache, não recebem a reprodução
  dos eventos perdidos e recebem normalmente as atualizações seguintes.
- O progresso de `import_tasks` leva o token de progresso da chamada e nenhum
  ID de assinatura, enquanto seu evento de alteração chega pelo fluxo de escuta.
- Uma nova tentativa após a perda de uma resposta usa um novo ID JSON-RPC. Com uma chave de operação, o
  quadro contém uma tarefa e a comunicação transmite uma atualização. Sem uma chave, o
  quadro contém duas tarefas e a comunicação transmite duas atualizações.
- O verificador de rastreamento rejeita uma atualização sem correlação, um progresso que contém um
  ID de assinatura e uma solicitação que declara `2025-11-25`.
- `add_task` rejeita um título em branco e uma chave de operação com menos de oito
  caracteres; `import_tasks` rejeita um lote vazio.
- O cliente documentado imprime a saída mostrada anteriormente, e seu rastreamento
  stdio registrado é aprovado pelo verificador.

## O que isto substitui

`subscriptions/listen` substitui `resources/subscribe`,
`resources/unsubscribe`, e o fluxo independente de eventos HTTP GET. Em HTTP,
cada solicitação de escuta recebe seu próprio fluxo de resposta, e o cliente o cancela
fechando-o. Em uma conexão que negociou uma versão anterior do protocolo, o
SDK Python gera `ListenNotSupportedError` e indica a API
`subscribe_resource()` mais antiga. Consulte o
[changelog de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
e [o que mudou em 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Proveniência da fonte

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`e
  `src/mcp/server/mcpserver/context.py`.
- A fixture de perda de transporte usa
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Especificação de assinaturas](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Voltar ao [caminho de aprendizado do módulo](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->