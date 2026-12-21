# Exercício com peer antigo em TypeScript

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta é a versão TypeScript do exercício com peer antigo da lição/com peer moderno.
Liga o cliente TypeScript oficial aos mesmos peers congelados que a
[solução Python](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) utiliza e, em seguida, comprova através dos dados transmitidos qual a revisão do protocolo que
foi executada. Os testes mostram em que situações o SDK 2.4.0 recua para 2025-11-25, em quais se recusa a continuar e como fazer com que uma descida silenciosa de versão falhe.
e como fazer com que uma descida silenciosa de versão falhe.

Leia primeiro a [lição](../../README.md) e o
[cartão de migração para TypeScript](../../cards/typescript.md) . Explicam as
regras verificadas por esta suite.

## O que é necessário

- Node.js 26.14.0.
- Python 3.10 ou posterior no seu `PATH` como `python`. Os peers utilizam apenas a
  biblioteca padrão do Python, por isso não precisa de instalar nada para os executar. Se o seu
  interpretador se chamar `python3`, defina `PYTHON=python3` antes de executar os
  testes.

O cliente está `@modelcontextprotocol/client` fixado na versão 2.4.0. O TypeScript está
fixado na versão 6.0.3 e o `@types/node` na versão 26.0.0. A `cross-spawn` substituição fixa
o commit da versão upstream 7.1.1, seguindo `f408280b07671b1c24d22c7282259016da80403a`,
a mesma convenção do repositório utilizada pela [solução principal sem estado](../../../17-stateless-core/solution/typescript/README.md)
. O npm verifica a integridade do arquivo do lockfile.

## Executar os testes

A partir desta pasta:

```powershell
npm ci
npm run build
npm test
```

Conte com `tests 30`, `pass 30` e `fail 0` em menos de 15 segundos. Cada teste
inicia o seu próprio processo peer e termina-o quando o teste acaba.

## Como funciona a suite

Os testes não incluem um servidor MCP. Iniciam os peers Python a partir de
`../python` com `python <peer>.py`:

| Peer | O que é |
| --- | --- |
| `auth_error_peer.py` | Um servidor stdio estrito para 2026-07-28. `get_forecast` precisa de `WEATHER_TOKEN=let-me-in`, ou devolve `-32010`. Responde `initialize` com `-32022`. |
| `legacy_peer.py` | Um servidor stdio congelado para 2025-11-25. `--discover-error` determina a forma como responde `server/discover`. |
| `broken_peer.py` | Um peer inativo, silencioso ou que escreve dados inválidos. |
| `http_peer.py` | Um servidor Streamable HTTP congelado para 2025-11-25 que responde `server/discover` com 400, 401 ou 403. |

Os auxiliares em `src` tratam do trabalho do laboratório:

- `trace.ts` regista todas as mensagens JSON-RPC, em stdio (`recordTransport`) ou
  HTTP (`recordingFetch`). `proveRevision()` determina apenas a partir do trace
  qual revisão foi executada. `requireModern()` lança uma exceção `SilentDowngradeError` a menos que
  o trace mostre um `server/discover` bem-sucedido e que todos os pedidos seguintes
  incluam `2026-07-28` em `_meta`. Utilize-o como verificação de CI.
- `peers.ts` inicia os peers. `InPlaceStdioClientTransport` é uma subclasse
  vazia de `StdioClientTransport`. O SDK 2.4.0 executa a sondagem stdio num processo irmão de curta duração apenas para a classe base, pelo que a subclasse mantém
  a sondagem no processo da sessão, onde o trace a consegue detetar.
  a sondagem no processo da sessão, onde o trace a consegue detetar.
- `outcomes.ts` assinala `unsupported` quando o peer não anuncia uma
  capacidade nem apresenta uma ferramenta, sem enviar o pedido. Assinala
  `failed` quando um pedido foi enviado e falhou.
- `policy.ts` contém a regra de permissões do laboratório, descrita em
  [Comportamento observado do SDK](#observed-sdk-behavior).

## O que cada teste comprova

Os nomes dos testes são apresentados como `suite > test`.

| Teste | O que comprova | Regra |
| --- | --- | --- |
| um peer 2026-07-28 em modo automático > deteta 2026-07-28, nunca envia initialize e obtém conteúdo estruturado válido segundo o esquema | `mode: 'auto'` devolve `getProtocolEra() === 'modern'` e `2026-07-28`. O trace está `server/discover`, `tools/list`, `tools/call`, todos os pedidos incluem `2026-07-28` em `_meta`e `requireModern()` é aprovado. | stdio: um cliente compatível com duas eras "**DEVE** sondar com `server/discover` antes de enviar qualquer outro pedido" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| um peer 2026-07-28 em modo automático > sonda num processo irmão com o StdioClientTransport da classe base, pelo que o trace da sessão não consegue comprovar a era | Com o `StdioClientTransport`base, o trace da sessão começa em `tools/list`, por isso `proveRevision()` indica `unproven` e `requireModern()` lança uma exceção, embora `getProtocolEra()` indique `modern`. | Boas práticas: comprove a era a partir dos dados transmitidos que registou |
| um peer 2025-11-25 em modo automático > recua para initialize quando o servidor/discover devolve method-not-found, invalid-params, um resultado definido pela implementação ou um resultado vazio (4 testes) | `-32601`, `-32602`, `-32000` e um resultado vazio recuam todos para `initialize` em `2025-11-25`. A chamada continua a funcionar e `requireModern()` lança uma exceção. | stdio: «A alternativa **NÃO DEVE** depender de um código de erro específico» |
| um peer 2025-11-25 em modo automático > mostra initialize, mas não a sondagem, quando o StdioClientTransport da classe base sonda num processo irmão | Com a sondagem no processo irmão, o trace da sessão mostra `initialize` e `notifications/initialized` e nenhum `server/discover`. | Boas práticas, como acima |
| uma descida silenciosa de versão falha > o modo pin recusa um peer 2025-11-25 antes de initialize | `{ pin: '2026-07-28' }` rejeita com o código `SdkError` de erro `EraNegotiationFailed`. Só `server/discover` foi enviado. | [Versionamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix), cliente moderno contra servidor antigo: «Em stdio, os clientes **DEVEM** enviar `server/discover` primeiro para falhar de forma determinística» |
| uma descida silenciosa de versão falha > o modo pin com uma sondagem num processo irmão nunca inicia o processo próprio da sessão | Com a sondagem no processo irmão, o modo pin falha antes de o processo da sessão enviar qualquer coisa. | Versionamento, como acima |
| uma descida silenciosa de versão falha > o modo predefinido comunica através de 2025-11-25 sem sondagem, e a verificação do trace deteta-o | O modo predefinido (`'legacy'`) envia `initialize` primeiro, liga-se através de `2025-11-25`e a chamada funciona. Só `requireModern()` deteta. | Boas práticas: a verificação do trace do laboratório |
| uma descida silenciosa de versão falha > o modo predefinido falha de forma explícita perante um peer que só suporta 2026-07-28 | O peer estrito recusa `initialize` com `UnsupportedProtocolVersionError` (`-32022`) e `supported: ['2026-07-28']`, pelo que `connect()` rejeita. | [Versionamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): um cliente antigo contra um servidor moderno falha, e o código de erro é definido pela implementação. Um servidor que só suporta versões modernas "**DEVE** indicar as versões do protocolo que suporta em qualquer erro que devolva a um pedido `initialize` » |
| um peer que nunca responde à sondagem > é considerado antigo em stdio após o tempo limite de sondagem de 500 ms no modo automático | Sem resposta no prazo de `probe.timeoutMs` recua para `initialize`. | stdio: «não responde dentro de um tempo limite razoável: o servidor é antigo» |
| um peer que nunca responde à sondagem > falha no modo pin em vez de recuar | O mesmo silêncio é rejeitado com `EraNegotiationFailed` no modo pin. | Versionamento, como acima: falhar de forma determinística |
| um peer que nunca responde à sondagem > falha dentro do limite quando o peer está (inativo ou silencioso, ou envia dados inválidos) | Um peer inativo é rejeitado com o código `SdkError` de erro `RequestTimeout` dentro dos tempos limite da sondagem e do pedido. O trace permanece `unproven`. | Boas práticas: limite todos os tempos de espera |
| a autenticação nunca determina uma era através de Streamable HTTP > um 401 na sondagem rejeita a ligação() e nunca envia initialize | Um 401 é rejeitado com o código `SdkHttpError` de erro `ClientHttpAuthentication`, estado 401. A única troca HTTP é a sondagem. | Boas práticas: os erros 401 e 403 são de [autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), não de versionamento |
| a autenticação nunca determina uma era através de Streamable HTTP > um 403 com insufficient_scope escapa como InsufficientScopeError e nunca envia initialize | Um 403 com `WWW-Authenticate: Bearer error="insufficient_scope"` é rejeitado com `InsufficientScopeError`, que não é um `SdkError`. Nenhum `initialize`. | Igual ao caso acima |
| a autenticação nunca determina uma era através de Streamable HTTP > um 403 simples na sondagem é rejeitado com ClientHttpForbidden | Um 403 sem esse cabeçalho é rejeitado com o código `SdkHttpError` de erro `ClientHttpForbidden`. O teste responde à sondagem com um `fetch` stub local. | Igual ao caso acima |
| uma falha do serviço não é prova da era através de Streamable HTTP > um 500 na sondagem é rejeitado com EraNegotiationFailed | Um 500 é rejeitado com o código `SdkHttpError` de erro `EraNegotiationFailed`, estado 500. Utiliza um stub. | Boas práticas: uma falha do serviço não é prova da era |
| uma falha do serviço não é prova da era através de Streamable HTTP > a ausência de resposta dentro do tempo limite da sondagem é rejeitada com RequestTimeout | Uma sondagem sem resposta é rejeitada com o código `SdkError` de erro `RequestTimeout` através de HTTP. Não recua. Utiliza um stub. | Igual ao caso acima |
| um 400 vazio na sondagem > recua para 2025-11-25 no modo automático | Um 400 vazio recua para `initialize`, depois `tools/list` e `tools/call` funcionam. | Streamable HTTP: perante um 400, o cliente "**DEVE** inspecionar o corpo da resposta»; um corpo vazio significa «recuar para `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| um 400 vazio na sondagem > falha no modo pin em vez de recuar | O mesmo 400 é rejeitado com `EraNegotiationFailed` no modo pin. | Igual ao caso acima |
| não suportado não significa que tenha falhado > assinala uma capacidade em falta e uma ferramenta em falta como não suportadas, sem as enviar | `resources` e `get_alerts` são `unsupported`. Nenhuma `resources/list` nem `tools/call` é enviada. | Boas práticas: a resolução de problemas não suportados e de falhas é diferente |
| um erro de permissões é uma falha, nunca motivo para recuar > uma chamada/tools negada é considerada uma falha, e a sessão mantém-se em 2026-07-28 | `-32010` em `tools/call` é `failed`, a era mantém-se em `modern`, e nenhum `initialize` é enviado. Com o token, a chamada é `ok`. | Boas práticas: corrija as credenciais, nunca recue |
| um erro de permissões é uma falha, nunca motivo para recuar > o modo automático do SDK 2.4.0 interpreta uma sondagem stdio negada como um servidor antigo e envia initialize | Com `--guard-discover`, a sondagem recebe `-32010`, e `'auto'` envia `initialize` na mesma. Regista o comportamento do SDK. | stdio, literalmente: «qualquer outro erro ... o servidor é antigo» |
| um erro de permissões é uma falha, nunca motivo para recuar > a salvaguarda do laboratório interrompe uma sondagem stdio negada antes de initialize | `refusePermissionFallback()` rejeita `connect()` com `PermissionDeniedError` antes de `initialize` ser enviado. | Boas práticas: o afastamento deliberado do laboratório em relação ao texto literal |
| um erro de permissões é uma falha, nunca motivo para recuar > o modo pin também interrompe uma sondagem stdio negada antes de initialize | O modo pin rejeita com `EraNegotiationFailed`, e só `server/discover` foi enviado. | Versionamento, como acima: falhar de forma determinística |
| conteúdo estruturado que não respeita o esquema de saída > é rejeitado pelo cliente e reportado como falhado (moderna, legada) | Com `--bad-output`, `callTool()` lança `ProtocolError` `-32602` "O conteúdo estruturado não corresponde ao esquema de saída da ferramenta", em ambas as eras. O conteúdo inválido está na comunicação, portanto a ferramenta foi executada. | [Ferramentas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): "Os servidores **DEVEM** fornecer resultados estruturados que estejam em conformidade com este esquema" e "os clientes **DEVERIAM** validar os resultados estruturados em relação a este esquema" |
| conteúdo estruturado que não respeita o esquema de saída > não é verificado pelo SDK 2.4.0 quando callTool() é executado antes de listTools() | Sem um `listTools()`, `callTool()` devolve o conteúdo inválido sem erro. Regista o comportamento do SDK. | Igual ao anterior |

## Comportamento observado do SDK

Estes resultados provêm das execuções dos testes de 2026-12-05 com o SDK 2.4.0, Node.js 26.14.0
e Python 3.13.14 no Windows.

- **A sonda stdio é executada num processo irmão.** A
  `StdioClientTransport` sonda num segundo processo de curta duração, pelo que o
  rasto da sua sessão nunca mostra `server/discover`. Utilize uma subclasse, como
  `InPlaceStdioClientTransport`, se precisar da sonda no mesmo rasto.
- **A autenticação em HTTP nunca seleciona uma era.** Um 401 produz
  `SdkHttpError(ClientHttpAuthentication)` e um 403 simples produz
  `SdkHttpError(ClientHttpForbidden)`. Um 403 com
  `error="insufficient_scope"` produz `InsufficientScopeError` em vez disso: o
  percurso de escalada de âmbito do transporte lança-o quando não configurou um fornecedor
  OAuth, e o erro chega a `connect()` inalterado. Trate ambos se
  tratar 403. O SDK Python 2.3.0 recorre à alternativa para um 401 simples; o SDK TypeScript
  2.4.0 não.
- **Um erro de permissão na sonda stdio seleciona uma era.** `'auto'`
  trata `-32010` como qualquer outro erro não reconhecido e envia `initialize`.
  Isso segue à letra a regra stdio, mas oculta o problema real.
  Utilize o modo pin, ou uma proteção como `refusePermissionFallback()`.
- **A validação da saída precisa de uma cache aquecida.** `callTool()` verifica
  `structuredContent` em relação ao `outputSchema` armazenado em cache por uma chamada anterior a
  `listTools()`, em ambas as eras. Sem essa chamada, não valida. É por isso que
  o `tryTool()` enumera primeiro as ferramentas.
- **Um processo par stdio encerrado chega a `initialize`.** O silêncio na sonda stdio
  significa legado, pelo que `'auto'` envia `initialize` e depois excede o tempo limite com
  `RequestTimeout`. Passe `{ timeout }` a `connect()` para limitar essa espera.

## Não abrangido

**NÃO VERIFICADO:**

- **Linux e macOS.** A suite foi executada apenas no Windows. O CI de exemplo executa-a no
  Linux, e nenhuma execução de CI a executou ainda.
- **A `-32022` nova tentativa corretiva.** A suite Python verifica se um cliente
  tenta novamente uma vez com uma versão mutuamente suportada após `-32022`. Esta portabilidade não o faz, porque
  seria necessário um cliente que oferecesse primeiro uma versão desconhecida. A opção
  `supportedProtocolVersions` do SDK talvez o permitisse, mas isso não foi testado.
- **`-32020` e `-32021` na sonda.** Nenhum interlocutor imobilizado os envia, pelo que o
  comportamento do SDK ao lidar com eles não foi executado.
- **Público `npm ci`.** O ficheiro de bloqueio regista o proxy npm interno que os
  outros ficheiros lock confirmados no repositório utilizam. `npm ci` do registo público não foi
  executado.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->