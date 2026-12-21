# Exercício de peer antigo em Java

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta é a versão em Java do exercício da lição sobre peers antigos e/modernos. Você
se conecta ao
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
oficial com os mesmos peers congelados que a solução em [Python](../python/README.md) usa,
e então comprova pelo tráfego qual revisão do protocolo foi executada. O exercício aborda apenas os recursos principais
Não há exercícios de extensão para Java.

O Java SDK 2.2.0 não tem fallback automático. Seu cliente moderno
(`io.modelcontextprotocol.modern.client`) fala apenas 2026-07-28 e nunca
envia `initialize`. Seu cliente legado (`io.modelcontextprotocol.client`)
fala as revisões de 2025 e sempre começa com `initialize`. Nenhum dos dois
muda para o outro. Portanto, esta solução torna o downgrade uma escolha explícita e
opcional, e os testes mostram que um cliente que exige 2026-07-28
falha claramente com um peer antigo, em vez de executar silenciosamente 2025-11-25.

Leia primeiro a [lição](../../README.md) e o
[guia de migração para Java](../../cards/java.md) . Eles explicam as regras que esta
suíte verifica.

## Pré-requisitos

- Temurin JDK 25 (verificado com 25.0.5.1+2) e Maven 3.9.x (verificado com
  3.9.11).
- Python 3.10 ou posterior no seu `PATH` sistema operacional, como `python`. Os peers usam apenas a
  biblioteca padrão do Python, então você não precisa instalar nada para eles. Se o seu
  interpretador tiver outro nome, defina a `PYTHON` variável de ambiente, por
  exemplo `$env:PYTHON = "python3"`.

O projeto fixa a versão `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 para os logs e JUnit 6.1.3.

## Execute os testes

Nesta pasta:

```powershell
mvn -B -ntp verify
```

Espere `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` e
`BUILD SUCCESS` em cerca de 20 segundos. Cada teste inicia seu próprio processo de peer
e o encerra quando o teste termina. Para executar uma classe, adicione
`-Dtest=SilentDowngradeTest`.

A execução também exibe intencionalmente algumas linhas de log do SDK. Elas são esperadas:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: um peer legado respondeu à sondagem com `{}`.
- `Ignoring a malformed message from the server` e
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  o peer corrompido, primeiro pelo transporte moderno e depois pelo legado.
- `Tool call result validation failed`: o cliente legado rejeita
  `--bad-output`.
- `MCP server process failed with code 1`: o Windows informa este código de saída
  quando o cliente legado encerra um peer.

## Como a suíte funciona

A suíte não inclui um servidor MCP. Os testes iniciam os peers Python
a partir de `../python` com `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | O que é |
| --- | --- |
| `auth_error_peer.py` | Um servidor stdio estrito 2026-07-28. `get_forecast` exige `WEATHER_TOKEN=let-me-in`ou retorna `-32010`. Ele responde `initialize` com `-32022`. Com o token, é o peer moderno. |
| `legacy_peer.py` | Um servidor stdio congelado 2025-11-25. `--discover-error` escolhe como responder `server/discover`: `-32601`, `-32602`, `-32000`, `{}`ou permanecer em silêncio. |
| `broken_peer.py` | Um peer inativo, silencioso ou que grava dados corrompidos. |
| `http_peer.py` | Um servidor HTTP Streamable congelado 2025-11-25 que responde `server/discover` com 400, 401 ou 403. |
<!-- markdownlint-enable MD013 -->

As classes em `src/main/java/com/microsoft/mcp/sample/migration` realizam o trabalho do
laboratório:

- `Negotiator` define a política de conexão. Ele faz uma sondagem com `server/discover`
  por meio do cliente moderno e determina a época pela resposta. Ele usa o
  cliente legado como fallback somente quando `Options.allowLegacy()` é true.
  `Options.strict()` nunca usa fallback.
- `RecordingTransport` e `RecordingLegacyTransport` envolvem os próprios
  transportes do SDK e registram cada mensagem JSON-RPC em um único `WireTrace`.
- `RevisionProof.prove()` determina, apenas pelo rastreamento, qual revisão foi executada.
  `requireModern()` lança uma exceção `SilentDowngrade` a menos que o rastreamento mostre um
  bem-sucedido `server/discover` e que todas as solicitações posteriores tenham incluído `2026-07-28`
  em `_meta`. Use-o como proteção de CI.
- `Exercise.tryTool()` e `tryResources()` retornam um `Outcome`:
  `unsupported` quando o peer não anuncia um recurso nem lista uma ferramenta
  (nenhuma solicitação é enviada), `failed` quando uma solicitação foi enviada e falhou, ou `ok`.
- `NegotiationException` tem uma subclasse para cada resultado da política:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, e `SilentDowngrade`. Os testes verificam o tipo, não apenas
  se algo falhou.

### Como o tráfego é registrado

Os dois clientes do SDK recebem um transporte que você cria e fornece. O cliente moderno
`McpClientTransport` tem um método, `exchange()`então `RecordingTransport`
registra cada solicitação antes de encaminhá-la ao transporte real e
registra cada mensagem recebida. `RecordingLegacyTransport` faz o
mesmo para os métodos `sendMessage()` legados `connect()` .

Cada mensagem enviada por um cliente passa pelo wrapper, então a lista dos métodos enviados
está completa. Quando um teste verifica que o cliente enviou exatamente
`server/discover`, `tools/list`e `tools/call`, isso comprova que nenhum
`initialize` foi enviado. O peer não precisa cooperar.

## O que cada teste comprova

Os nomes dos testes são exibidos como `Class.method`. Cada classe corresponde à classe Python
em [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) cujo nome termina em
`Tests` em vez de `Test`. Por exemplo, `StdioCompatibilityTest` corresponde a
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Teste | O que comprova | Regra |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Contra o peer moderno, um cliente estrito negocia `2026-07-28`. O cliente envia exatamente `server/discover`, `tools/list`, `tools/call`, portanto nenhum `initialize`. `structuredContent` corresponde ao `outputSchema`, e `requireModern()` é aprovado. | Um cliente compatível com duas épocas "**DEVE** fazer a sondagem com `server/discover` antes de enviar qualquer outra solicitação" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Um `-32022` que lista `2026-07-28` faz o SDK tentar novamente `server/discover` uma vez. O resultado é moderno, sem fallback, mesmo quando o legado é permitido. Usa um transporte simulado. | "O cliente **DEVE** selecionar uma versão compatível com ambas a partir da `supported` lista e tentar novamente a solicitação" ([versionamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Um `-32022` que lista somente `2099-01-01` lança uma exceção `NoMutualVersion`, mesmo quando o legado é permitido. Usa um stub. | Versionamento: "ou apresentar um erro ao usuário se não houver uma versão compatível"; stdio: "Não **deve** recorrer a `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` e `-32021` lançar uma exceção `ModernPeer`. Usa um stub. | "um erro JSON-RPC moderno reconhecido ... identifica um servidor moderno" ([versionamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, e `{}` todos usam fallback para `initialize` em `2025-11-25` quando o legado é permitido. O rastreamento é `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, e `requireModern()` o rejeita como `legacy`. | "O fallback **NÃO DEVE** ser condicionado a um código de erro específico" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | A ausência de resposta dentro do tempo limite de sondagem de 1 segundo aciona o fallback quando permitido. Um cliente estrito lança uma exceção `DowngradeRefused` ("nenhuma resposta à descoberta do servidor/em 1 s") em vez disso. | "não responde dentro de um tempo limite razoável: o servidor é legado" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Um peer silencioso ou corrompido lança uma exceção `PeerUnavailable` em até 7 segundos, mesmo após um fallback. O rastreamento continua `unproven`. | Prática: limite o tempo de espera |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Um cliente estrito contra `legacy_peer` (`-32601` e `-32000`) lança uma exceção `DowngradeRefused` com a mensagem "a descoberta do servidor/falhou com -32601 (Método não encontrado). O peer pode ser um servidor 2025-11-25, mas este cliente exige 2026-07-28 e não fará fallback para inicializar." Apenas `server/discover` foi enviado. | Cliente moderno contra servidor legado: "Em stdio, os clientes **DEVEM** enviar `server/discover` primeiro para falhar de forma determinística; então o cliente apresenta ao usuário um erro que permite tomar providências" ([versionamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Um cliente moderno básico, sem sondagem, envia `tools/call` para `legacy_peer`. O peer executa isso segundo as regras de 2025, e o SDK retorna a previsão sem erro. Apenas `requireModern()` percebe: "o rastreamento mostra que não houve comprovação: as solicitações foram respondidas, mas nenhuma negociação ou descoberta foi bem-sucedida". | "a sondagem continua sendo **RECOMENDADA**: alguns servidores legados ... processariam um método cuja época é ambígua (como `tools/call`) segundo a semântica legada" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | O cliente legado do SDK envia `initialize` e `notifications/initialized` e recebe `2025-11-25`. Você só obtém 2025 escolhendo esse pacote. `requireModern()` ainda rejeita o rastreamento como `legacy`. | Prática: torne o downgrade uma escolha explícita |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Um rastreamento em que ambos `server/discover` e `initialize` foram bem-sucedidos comprova `conflict`, e `requireModern()` o rejeita. | Prática: a proteção de rastreamento do laboratório |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` na sondagem (`--guard-discover`) lança uma exceção `PermissionDenied`, mesmo quando o legado é permitido. | O afastamento deliberado do laboratório em relação ao texto literal da especificação; consulte [Decida quando usar o fallback](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Sem o token, a época permanece moderna e `get_forecast` é `failed` com "Erro JSON-RPC -32010: Permissão negada: defina WEATHER_TOKEN". `requireModern()` continua sendo aprovado. | Prática: corrija as credenciais, nunca faça downgrade |
| `PermissionTest.http401And403NeverTriggerDowngrade` | Sondagens com HTTP 401 e 403 lançam uma exceção `PermissionDenied`e somente `server/discover` foi enviado. O SDK `McpHttpStatusException` mantém o `WWW-Authenticate` desafio (`resource_metadata=` ou `insufficient_scope`). | Prática: 401 e 403 vêm de [autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), não do versionamento |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Um 400 vazio faz um cliente estrito lançar uma exceção `DowngradeRefused`. Quando o modo legado é permitido, o cliente HTTP legado recorre à mesma URL, e `get_forecast` funciona sem credenciais. Por isso, o fallback é opt-in. | “Em `400 Bad Request`, o cliente **DEVERIA** inspecionar o corpo da resposta antes de recorrer ao fallback”; “Se o corpo estiver vazio ou não for um erro JSON-RPC moderno reconhecido, recorra ao fallback para `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Válido `structuredContent` está `ok` em ambas as eras. | “Os servidores **DEVEM** fornecer resultados estruturados que estejam em conformidade com este esquema” ([ferramentas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Com `--bad-output`, o cliente moderno retorna o conteúdo inválido sem verificá-lo, então `Exercise` o valida e informa `failed` (“Conteúdo estruturado inválido: ...”). O cliente legado o rejeita por conta própria (“Falha na validação do resultado da chamada da ferramenta”). O conteúdo inválido está no fio, então a ferramenta foi executada. | “Os clientes **DEVERIAM** validar os resultados estruturados de acordo com este esquema” (ferramentas) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | Em ambas as eras, `resources` e a `get_alerts` ferramenta são `unsupported`. Após conectar, a única solicitação enviada é `tools/list`; nem `resources/list` nem `tools/call` é enviado. | Prática: casos não compatíveis e falhas exigem correções diferentes; veja [Não compatível não é falha](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | O guard de rastreamento Java concorda com o Python nas transcrições em `../python/traces`: `before` é `legacy` em `2025-11-25`, `after` passa `requireModern()` sem `initialize`, e `fallback` é `legacy` após uma `-32601` resposta de probe. | Prática: verifique cada linguagem com a mesma transcrição |
<!-- markdownlint-enable MD013 -->

## Comportamento observado do SDK

Estes resultados vêm de execuções de testes em 2026-12-05 com Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 e Python 3.13.14 no Windows.

- **Sem fallback automático.** O cliente moderno nunca envia `initialize`, e
  não é possível alterar sua lista de versões: o método `protocolVersions()` do builder
  é privado ao pacote (`McpClient.java` L165), e a lista usa por padrão
  `[2026-07-28]` (L91). O cliente legado sempre envia `initialize`. Para
  dar suporte às duas eras, seu código escolhe o cliente, como `Negotiator` também faz.
- **Sem probe automático.** O cliente moderno chama `server/discover` somente quando
  você chama `discover()`. Sem isso, uma chamada a um peer antigo pode ser bem-sucedida
  silenciosamente, como `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` demonstra.
- **Um `resultType` ausente conta como `complete`.** A resposta de 2025 não tem
  `resultType`, e o cliente moderno a aceita. O
  [README Java da lição 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  descreve a mesma lacuna.
- **Uma `{}` resposta é decodificada como um `DiscoverResult`.** O SDK preenche os valores padrão
  e registra um aviso. `Negotiator` verifica a resposta bruta quanto a
  `supportedVersions`, então `{}` conta como legado.
- **O cliente moderno não verifica `outputSchema`.** `Exercise` valida
  `structuredContent` com o próprio SDK `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **O cliente legado verifica `outputSchema`** quando você ativa
  `enableCallToolSchemaCaching(true)`. Então lança
  `IllegalArgumentException` (“Falha na validação do resultado da chamada da ferramenta”). Com
  o cache ativado, também envia `tools/list` dentro de `initialize()`, e é por isso que
  o rastreamento do fallback termina com `tools/list`.
- **`-32022` é repetido uma vez** com a primeira das versões do cliente que
  a lista do erro `supported` contém. Caso contrário, o cliente lança
  `McpException`. `-32021` chega como `McpMissingClientCapabilityException`,
  uma subclasse de `McpException`.
- **Erros HTTP mantêm seus detalhes.** `McpHttpStatusException` tem
  `statusCode()`, `headers()`, e `body()`, para que você possa ler o
  `WWW-Authenticate` desafio e iniciar o fluxo de autenticação.
- **O transporte stdio moderno descarta linhas que não são JSON-RPC**, então um
  peer inválido parece silencioso: o probe termina com
  `McpTimeoutException`.
- **Um fallback stdio reinicia o peer.** Os dois clientes não compartilham um
  transporte, então o cliente legado inicia um processo novo. Por HTTP, ele
  reutiliza a URL.

## Incompatibilidades esperadas

São recursos que o Java SDK 2.2.0 não oferece. Os testes os consideram
esperados, não falhas:

- **Um modo automático para as duas eras.** O `mode="auto"` e o
  `versionNegotiation: { mode: 'auto' }` não têm equivalente em Java; as
  evidências estão em [Comportamento observado do SDK](#observed-sdk-behavior). Portanto,
  o `test_sdk_auto_mode_downgrades_on_a_bare_401` não tem equivalente em Java
  : não há modo automático para fazer downgrade.
- **Escolher uma versão de protocolo no cliente moderno.**
- **Validação do esquema de saída no cliente moderno.** `Exercise` faz isso.
- **Rejeitar a ausência de `resultType`.** O resultado decodificado não indica
  se o campo estava ausente, então o guard de rastreamento é a única verificação.
- **Extensões, incluindo Tasks.** Consulte o
  [cartão](../../cards/java.md#tier-and-extensions).

## O SDK oficial, não o LangChain4j

Este conjunto de testes usa `io.modelcontextprotocol.sdk:mcp`, o SDK Java oficial em
a [lista do SDK](https://modelcontextprotocol.io/docs/sdk). LangChain4j não é
o SDK MCP oficial, e um exemplo do LangChain4j não demonstra conformidade com 2026-07-28
O Spring AI 2.1.0 se baseia no SDK oficial, mas permanece no protocolo
legado, a menos que você defina `protocol: MODERN`; consulte o
[cartão](../../cards/java.md#choose-the-library).

## NÃO VERIFICADO

- **CI de exemplo.** A pasta está registrada em `.github/samples.json`, e
  `python .github/scripts/samples_ci.py --run` passou localmente (19 testes).
  Ainda não foi executado no GitHub Actions. O job do Maven precisa do Python no
  runner para iniciar os peers.
- **macOS e Linux.** Apenas o Windows foi testado. Os peers e os tempos limite não
  dependem do sistema operacional, mas as linhas de log podem ser diferentes.
- **Spring AI `protocol: MODERN`.** O conjunto de testes usa o SDK diretamente.
- **`-32022`, `-32020`, e `-32021` de um peer real.** Nenhum peer congelado os envia
  , então estes testes usam um transporte simulado.
- **HTTP 5xx, 405, 3xx e tempos limite de HTTP.** `Negotiator` os trata como uma
  indisponibilidade (`PeerUnavailable`), mas nenhum peer congelado os envia, então nenhum teste
  os cobre.
- **A linha inválida no rastreamento.** O transporte stdio moderno a descarta
  antes que `RecordingTransport` a veja, então o rastreamento não pode mostrá-la.
- **`modern_peer.py`.** É necessário o SDK Python. Este conjunto de testes usa a
  biblioteca padrão `auth_error_peer.py` com o token como peer moderno, então
  você não precisa instalar nada para Python.
- **Outras verificações do Python.** `RegistrationTests` verifica o registro de um servidor Python,
  `x-mcp-header` e
  `test_fresh_captures_match_the_committed_traces` grava novamente as transcrições
  com o SDK Python. Este conjunto é somente cliente e não tem nenhum dos dois.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->