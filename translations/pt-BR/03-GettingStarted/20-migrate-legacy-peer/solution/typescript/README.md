# Exercício com peer antigo em TypeScript

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta é a versão em TypeScript do exercício da lição com peer antigo//peer moderno.
Você conecta o cliente oficial de TypeScript aos mesmos peers congelados que a solução em
[Python](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) usa e, em seguida, comprova pelo tráfego qual revisão do protocolo
foi executada. Os testes mostram quando o SDK 2.4.0 recua para 2025-11-25, quando
ele recusa e como fazer um downgrade silencioso falhar.

Leia a [lição](../../README.md) e o
[guia de migração para TypeScript](../../cards/typescript.md) primeiro. Eles explicam as
regras verificadas por esta suíte.

## O que você precisa

- Node.js 26.14.0.
- Python 3.10 ou posterior no seu `PATH` como `python`. Os peers usam apenas a
  biblioteca padrão do Python, então você não precisa instalar nada para eles. Se o seu
  interpretador se chama `python3`, defina `PYTHON=python3` antes de executar os
  testes.

O cliente está `@modelcontextprotocol/client` fixado na versão 2.4.0. O TypeScript está
fixado na versão 6.0.3 e o `@types/node` na versão 26.0.0. A `cross-spawn` substituição fixa
o commit de lançamento upstream 7.1.1, seguindo `f408280b07671b1c24d22c7282259016da80403a`,
a mesma convenção do repositório usada pela solução [do núcleo sem estado](../../../17-stateless-core/solution/typescript/README.md)
. O npm verifica a integridade do arquivo compactado no lockfile.

## Execute os testes

Nesta pasta:

```powershell
npm ci
npm run build
npm test
```

Espere `tests 30`, `pass 30` e `fail 0` em menos de 15 segundos. Cada teste
inicia seu próprio processo peer e o encerra ao terminar.

## Como a suíte funciona

Os testes não incluem um servidor MCP. Eles iniciam os peers Python de
`../python` com `python <peer>.py`:

| Peer | O que é |
| --- | --- |
| `auth_error_peer.py` | Um servidor stdio estrito de 2026-07-28. `get_forecast` exige `WEATHER_TOKEN=let-me-in`, ou retorna `-32010`. Ele responde `initialize` com `-32022`. |
| `legacy_peer.py` | Um servidor stdio congelado de 2025-11-25. `--discover-error` escolhe como responder `server/discover`. |
| `broken_peer.py` | Um peer inativo que não responde ou escreve dados inválidos. |
| `http_peer.py` | Um servidor Streamable HTTP congelado de 2025-11-25 que responde `server/discover` com 400, 401 ou 403. |

Os auxiliares em `src` fazem o trabalho do laboratório:

- `trace.ts` registra todas as mensagens JSON-RPC, em stdio (`recordTransport`) ou
  HTTP (`recordingFetch`). `proveRevision()` determina apenas pelo rastreamento
  qual revisão foi executada. `requireModern()` lança uma exceção `SilentDowngradeError` a menos que
  o rastreamento mostre um `server/discover` bem-sucedido e que toda solicitação posterior
  tenha enviado `2026-07-28` em `_meta`. Use como proteção de CI.
- `peers.ts` inicia os peers. `InPlaceStdioClientTransport` é uma subclasse
  vazia de `StdioClientTransport`. O SDK 2.4.0 executa a sondagem stdio em um processo irmão de
  curta duração somente para a classe base; assim, a subclasse mantém
  a sondagem no processo da sessão, onde o rastreamento pode vê-la.
- `outcomes.ts` informa `unsupported` quando o peer não anuncia uma
  capacidade ou não lista uma ferramenta, sem enviar a solicitação. Informa
  `failed` quando uma solicitação foi enviada e falhou.
- `policy.ts` contém a regra de permissão do laboratório, descrita em
  [Comportamento observado do SDK](#observed-sdk-behavior).

## O que cada teste comprova

Os nomes dos testes são exibidos como `suite > test`.

| Teste | O que comprova | Regra |
| --- | --- | --- |
| um peer 2026-07-28 em modo automático > descobre 2026-07-28, nunca envia initialize e recebe conteúdo estruturado válido segundo o esquema | `mode: 'auto'` fornece `getProtocolEra() === 'modern'` e `2026-07-28`. O rastreamento é `server/discover`, `tools/list`, `tools/call`, toda solicitação inclui `2026-07-28` em `_meta`, e `requireModern()` é aprovado. | stdio: um cliente compatível com as duas épocas "**DEVE** sondar com `server/discover` antes de enviar qualquer outra solicitação" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| um peer 2026-07-28 em modo automático > sonda em um processo irmão com o StdioClientTransport da classe base, então o rastreamento da sessão não consegue comprovar a época | Com o `StdioClientTransport`base, o rastreamento da sessão começa em `tools/list`, então `proveRevision()` diz `unproven` e `requireModern()` lança uma exceção, embora `getProtocolEra()` diga `modern`. | Prática: comprove a época usando um tráfego que você registrou |
| um peer 2025-11-25 em modo automático > recua para initialize quando server/discover retorna method-not-found, invalid-params, erro definido pela implementação ou resultado vazio (4 testes) | `-32601`, `-32602`, `-32000` e um resultado vazio também recuam para `initialize` em `2025-11-25`. A chamada ainda funciona, e `requireModern()` lança uma exceção. | stdio: "O fallback **NÃO DEVE** ser vinculado a um código de erro específico" |
| um peer 2025-11-25 em modo automático > mostra initialize, mas não a sondagem, quando o StdioClientTransport da classe base sonda em um processo irmão | Com a sondagem em processo irmão, o rastreamento da sessão mostra `initialize` e `notifications/initialized` e nenhum `server/discover`. | Prática, como acima |
| um downgrade silencioso falha > o modo de fixação recusa um peer 2025-11-25 antes de initialize | `{ pin: '2026-07-28' }` recusa com `SdkError` código `EraNegotiationFailed`. Apenas `server/discover` foi enviado. | [Versionamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix), cliente moderno contra servidor legado: "Em stdio, os clientes **DEVEM** enviar `server/discover` primeiro para falhar de forma determinística" |
| um downgrade silencioso falha > o modo de fixação com sondagem em processo irmão nunca inicia o processo próprio da sessão | Com a sondagem em processo irmão, o modo de fixação falha antes que o processo da sessão envie qualquer coisa. | Versionamento, como acima |
| um downgrade silencioso falha > o modo padrão fala 2025-11-25 sem sondagem, e a proteção de rastreamento detecta isso | O modo padrão (`'legacy'`) envia `initialize` primeiro, conecta em `2025-11-25`, e a chamada funciona. Apenas `requireModern()` percebe. | Prática: a proteção de rastreamento do laboratório |
| um downgrade silencioso falha > o modo padrão falha claramente diante de um peer compatível apenas com 2026-07-28 | O peer estrito recusa `initialize` com `UnsupportedProtocolVersionError` (`-32022`) e `supported: ['2026-07-28']`, então `connect()` recusa. | [Versionamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): um cliente legado contra um servidor moderno falha, e o código de erro é definido pela implementação. Um servidor compatível apenas com versões modernas "**DEVE** informar as versões do protocolo que aceita em qualquer erro retornado a uma solicitação `initialize` " |
| um peer que nunca responde à sondagem > é considerado legado em stdio após o tempo limite de 500 ms da sondagem no modo automático | Sem resposta em `probe.timeoutMs` recua para `initialize`. | stdio: "não responde dentro de um tempo limite razoável: o servidor é legado" |
| um peer que nunca responde à sondagem > falha no modo de fixação em vez de recuar | O mesmo silêncio é recusado com `EraNegotiationFailed` no modo de fixação. | Versionamento, como acima: falhar de forma determinística |
| um peer que nunca responde à sondagem > falha dentro do limite quando o peer está (inativo ou envia dados inválidos) | Um peer inativo é recusado com `SdkError` código `RequestTimeout` dentro dos tempos limite da sondagem e da solicitação. O rastreamento permanece `unproven`. | Prática: limite todos os tempos de espera |
| a autenticação nunca escolhe uma época via Streamable HTTP > um 401 na sondagem recusa a conexão() e nunca envia initialize | Um 401 é recusado com `SdkHttpError` código `ClientHttpAuthentication`, status 401. A única troca HTTP é a sondagem. | Prática: 401 e 403 vêm da [autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), não do versionamento |
| a autenticação nunca escolhe uma época via Streamable HTTP > um 403 com insufficient_scope é propagado como InsufficientScopeError e nunca envia initialize | Um 403 com `WWW-Authenticate: Bearer error="insufficient_scope"` é recusado com `InsufficientScopeError`, que não é um `SdkError`. Nenhum `initialize`. | Igual ao anterior |
| a autenticação nunca escolhe uma época via Streamable HTTP > um 403 sem conteúdo na sondagem é recusado com ClientHttpForbidden | Um 403 sem esse cabeçalho é recusado com `SdkHttpError` código `ClientHttpForbidden`. O teste responde à sondagem com um `fetch` stub local. | Igual ao anterior |
| uma interrupção não é evidência de época via Streamable HTTP > um 500 na sondagem é recusado com EraNegotiationFailed | Um 500 é recusado com `SdkHttpError` código `EraNegotiationFailed`, status 500. Usa um stub. | Prática: uma interrupção não é evidência de época |
| uma interrupção não é evidência de época via Streamable HTTP > sem resposta dentro do tempo limite da sondagem, a solicitação é recusada com RequestTimeout | Uma sondagem sem resposta é recusada com `SdkError` código `RequestTimeout` via HTTP. Não há fallback. Usa um stub. | Igual ao anterior |
| uma resposta 400 vazia na sondagem > recua para 2025-11-25 no modo automático | Uma resposta 400 vazia recua para `initialize`, então `tools/list` e `tools/call` funcionam. | Streamable HTTP: em 400, o cliente "**DEVE** inspecionar o corpo da resposta"; um corpo vazio significa "recuar para `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| uma resposta 400 vazia na sondagem > falha no modo de fixação em vez de recuar | O mesmo 400 é recusado com `EraNegotiationFailed` no modo de fixação. | Igual ao anterior |
| não compatível não é o mesmo que falha > informa que uma capacidade ausente e uma ferramenta inexistente não são compatíveis, sem enviá-las | `resources` e `get_alerts` são `unsupported`. Nenhuma das duas `resources/list` nem `tools/call` é enviada. | Prática: incompatibilidade e falha exigem correções diferentes |
| um erro de permissão é uma falha, nunca um motivo para downgrade > uma chamada tools/é considerada falha, e a sessão permanece em 2026-07-28 | `-32010` em `tools/call` é `failed`, a época permanece `modern`, e nenhum `initialize` é enviado. Com o token, a chamada é `ok`. | Prática: corrija as credenciais, nunca faça downgrade |
| um erro de permissão é uma falha, nunca um motivo para downgrade > o modo automático do SDK 2.4.0 interpreta uma sondagem stdio negada como legado e envia initialize | Com `--guard-discover`, a sondagem recebe `-32010`, e `'auto'` envia `initialize` mesmo assim. Registra o comportamento do SDK. | stdio, ao pé da letra: "qualquer outro erro ... o servidor é legado" |
| um erro de permissão é uma falha, nunca um motivo para downgrade > a proteção do laboratório interrompe uma sondagem stdio negada antes de initialize | `refusePermissionFallback()` recusa `connect()` com `PermissionDeniedError` antes que `initialize` seja enviado. | Prática: o afastamento deliberado do laboratório em relação ao texto literal |
| um erro de permissão é uma falha, nunca um motivo para downgrade > o modo de fixação também interrompe uma sondagem stdio negada antes de initialize | O modo de fixação recusa com `EraNegotiationFailed`, e apenas `server/discover` foi enviado. | Versionamento, como acima: falhar de forma determinística |
| conteúdo estruturado que não corresponde ao esquema de saída > é rejeitado pelo cliente e reportado como falha (moderno, legado) | Com `--bad-output`, `callTool()` lança uma exceção `ProtocolError` `-32602` "O conteúdo estruturado não corresponde ao esquema de saída", em ambas as eras. O conteúdo inválido está na rede, então a ferramenta foi executada. | [Ferramentas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): "Os servidores **DEVEM** fornecer resultados estruturados que estejam em conformidade com este esquema" e "os clientes **DEVERIAM** validar os resultados estruturados em relação a este esquema" |
| conteúdo estruturado que não corresponde ao esquema de saída > não é verificado pelo SDK 2.4.0 quando callTool() é executado antes de listTools() | Sem uma chamada anterior a `listTools()`, `callTool()` retorna o conteúdo inválido sem erro. Registra o comportamento do SDK. | Igual ao acima |

## Comportamento observado do SDK

Estes resultados vêm das execuções de teste em 2026-12-05 com SDK 2.4.0, Node.js 26.14.0
e Python 3.13.14 no Windows.

- **A sonda stdio é executada em um processo irmão.** A sonda base
  `StdioClientTransport` sonda em um segundo processo de curta duração, então o
  rastro da sua sessão nunca mostra `server/discover`. Use uma subclasse, como
  `InPlaceStdioClientTransport`, se precisar da sonda no mesmo rastro.
- **A autenticação em HTTP nunca seleciona uma era.** Um 401 gera
  `SdkHttpError(ClientHttpAuthentication)` e um 403 sem corpo gera
  `SdkHttpError(ClientHttpForbidden)`. Um 403 com
  `error="insufficient_scope"` gera `InsufficientScopeError` em vez disso: a
  etapa de elevação do escopo do transporte lança esse erro quando você não configurou um
  provedor OAuth, e o erro chega a `connect()` inalterado. Capture ambos se
  você tratar 403. O SDK Python 2.3.0 recorre a uma alternativa em um 401 sem corpo; o SDK TypeScript
  2.4.0 não.
- **Um erro de permissão na sonda stdio seleciona uma era.** `'auto'`
  trata `-32010` como qualquer outro erro não reconhecido e envia `initialize`.
  Isso segue literalmente a regra do stdio, mas oculta o problema real.
  Use o modo fixo ou uma proteção como `refusePermissionFallback()`.
- **A validação da saída requer um cache aquecido.** `callTool()` verifica
  `structuredContent` em relação ao `outputSchema` armazenado em cache por uma chamada anterior a
  `listTools()`, em ambas as eras. Sem essa chamada, não valida. É por isso que
  a sonda `tryTool()` lista as ferramentas primeiro.
- **Um par stdio desconectado chega a `initialize`.** O silêncio na sonda stdio
  significa legado, então `'auto'` envia `initialize` e então expira com
  `RequestTimeout`. Passe `{ timeout }` para `connect()` para limitar essa espera.

## Não coberto

**NÃO VERIFICADO:**

- **Linux e macOS.** A suíte foi executada apenas no Windows. O CI de exemplo a executa no
  Linux, e nenhuma execução de CI a executou ainda.
- **A `-32022` nova tentativa corretiva.** A suíte Python verifica se um cliente
  tenta novamente uma vez com uma versão mutuamente compatível após `-32022`. Esta implementação não faz isso, porque
  precisaria primeiro de um cliente que oferecesse uma versão desconhecida. A opção do SDK
  `supportedProtocolVersions` talvez permita isso, mas não foi testada.
- **`-32020` e `-32021` na sonda.** Nenhum par congelado os envia, então o
  tratamento do SDK para eles não foi executado.
- **Público `npm ci`.** O arquivo de lock registra o proxy npm interno que os
  outros arquivos de lock confirmados usam. `npm ci` do registro público não foi
  executado.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->