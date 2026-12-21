# Exercício de pares antigos em Java

> Esta lição tem como alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta é a versão Java do exercício de pares antigos/modernos da lição/moderno. Tu
ligas o oficial
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
aos mesmos pares congelados que a [solução Python](../python/README.md) usa,
e depois comprovas pela comunicação que revisão do protocolo foi executada. Abrange apenas funcionalidades essenciais
Não há exercícios de extensão para Java.

O Java SDK 2.2.0 não tem fallback automático. O cliente moderno
(`io.modelcontextprotocol.modern.client`) só fala 2026-07-28 e nunca
envia `initialize`. O cliente legado (`io.modelcontextprotocol.client`)
fala as revisões de 2025 e começa sempre com `initialize`. Nenhum deles
muda para o outro. Por isso, esta solução torna explícita a opção de downgrade,
opt-in, e os testes mostram que um cliente que exige 2026-07-28
falha claramente com um par antigo em vez de executar silenciosamente 2025-11-25.

Lê a [lição](../../README.md) e o
[cartão de migração Java](../../cards/java.md) primeiro. Explicam as regras que este
conjunto de testes verifica.

## Pré-requisitos

- Temurin JDK 25 (verificado com 25.0.5.1+2) e Maven 3.9.x (verificado com
  3.9.11).
- Python 3.10 ou posterior no teu `PATH` como `python`. Os pares usam apenas a
  biblioteca padrão Python, por isso não precisas de instalar nada para eles. Se o teu
  interpretador tiver outro nome, define a `PYTHON` variável de ambiente, por
  exemplo `$env:PYTHON = "python3"`.

O projeto fixa `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 para registos e JUnit 6.1.3.

## Executar os testes

Nesta pasta:

```powershell
mvn -B -ntp verify
```

Espera `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` e
`BUILD SUCCESS` em cerca de 20 segundos. Cada teste inicia o seu próprio processo peer
e termina-o quando o teste acaba. Para executar uma classe, acrescenta
`-Dtest=SilentDowngradeTest`.

A execução também imprime intencionalmente algumas linhas de registo do SDK. São esperadas:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: um peer legado respondeu à sondagem com `{}`.
- `Ignoring a malformed message from the server` e
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  o peer inválido, observado primeiro pelo transporte moderno e depois pelo legado.
- `Tool call result validation failed`: o cliente legado rejeita
  `--bad-output`.
- `MCP server process failed with code 1`: o Windows comunica este código de saída
  quando o cliente legado termina um peer.

## Como funciona o conjunto de testes

O conjunto de testes não inclui um servidor MCP. Os testes iniciam os peers Python
a partir de `../python` com `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | O que é |
| --- | --- |
| `auth_error_peer.py` | Um servidor stdio estrito 2026-07-28. `get_forecast` requer `WEATHER_TOKEN=let-me-in`, ou devolve `-32010`. Responde `initialize` com `-32022`. Com o token, é o peer moderno. |
| `legacy_peer.py` | Um servidor stdio congelado 2025-11-25. `--discover-error` escolhe como responde `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, ou não responde. |
| `broken_peer.py` | Um peer inativo que não responde ou escreve dados inválidos. |
| `http_peer.py` | Um servidor Streamable HTTP congelado 2025-11-25 que responde `server/discover` com 400, 401 ou 403. |
<!-- markdownlint-enable MD013 -->

As classes em `src/main/java/com/microsoft/mcp/sample/migration` fazem o trabalho
do laboratório:

- `Negotiator` é a política de ligação. Sonda com `server/discover`
  através do cliente moderno e determina a era a partir da resposta. Recorre
  ao cliente legado apenas quando `Options.allowLegacy()` é true.
  `Options.strict()` nunca recorre ao fallback.
- `RecordingTransport` e `RecordingLegacyTransport` envolvem os próprios transportes do SDK e registam cada mensagem JSON-RPC num único
  rastreio. `WireTrace`.
- `RevisionProof.prove()` decide apenas a partir do rastreio que revisão foi executada.
  `requireModern()` lança uma exceção `SilentDowngrade` a menos que o rastreio mostre um
  bem-sucedido `server/discover` e que todos os pedidos posteriores incluam `2026-07-28`
  em `_meta`. Usa-o como controlo de CI.
- `Exercise.tryTool()` e `tryResources()` devolvem um `Outcome`:
  `unsupported` quando o peer não anuncia uma capacidade ou não apresenta uma ferramenta
  (nada é enviado), `failed` quando um pedido foi enviado e falhou, ou `ok`.
- `NegotiationException` tem uma subclasse por cada resultado da política:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, e `SilentDowngrade`. Os testes verificam o tipo, não apenas
  que algo falhou.

### Como é registada a comunicação

Ambos os clientes do SDK aceitam um transporte que se constrói e lhes passa. O cliente moderno
`McpClientTransport` tem um método, `exchange()`por isso `RecordingTransport`
regista cada pedido antes de o entregar ao transporte real, e
regista cada mensagem recebida. `RecordingLegacyTransport` faz o
mesmo para os métodos do cliente legado `sendMessage()` e `connect()` .

Todas as mensagens enviadas por um cliente passam pelo wrapper, por isso a lista dos métodos enviados
está completa. Quando um teste confirma que o cliente enviou exatamente
`server/discover`, `tools/list`, e `tools/call`, isso comprova que nenhum
`initialize` foi enviado. O peer não tem de cooperar.

## O que cada teste comprova

Os nomes dos testes são apresentados como `Class.method`. Cada classe corresponde à classe Python
em [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) cujo nome termina em
`Tests` em vez de `Test`. Por exemplo, `StdioCompatibilityTest` corresponde a
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Teste | O que comprova | Regra |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Com o peer moderno, um cliente estrito negoceia `2026-07-28`. O cliente envia exatamente `server/discover`, `tools/list`, `tools/call`, portanto nenhum `initialize`. `structuredContent` corresponde ao `outputSchema`, e `requireModern()` é aprovado. | Um cliente das duas eras "**DEVE** sondar com `server/discover` antes de enviar qualquer outro pedido" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Um `-32022` que lista `2026-07-28` faz o SDK repetir `server/discover` uma vez. O resultado é moderno, sem fallback, mesmo quando o legado é permitido. Usa um transporte simulado. | "O cliente **DEVE** selecionar uma versão mutuamente suportada da `supported` lista e repetir o pedido" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Um `-32022` que lista apenas `2099-01-01` lança uma exceção `NoMutualVersion`, mesmo quando o legado é permitido. Usa um stub. | Versioning: "ou apresentar um erro ao utilizador se não existir uma versão compatível"; stdio: "Não **deve** recorrer a `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` e `-32021` lançar uma exceção `ModernPeer`. Usa um stub. | "um erro JSON-RPC moderno reconhecido ... identifica um servidor moderno" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, e `{}` todos recorrem a `initialize` em `2025-11-25` quando o legado é permitido. O rastreio é `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, e `requireModern()` rejeita-o como `legacy`. | "O fallback **NÃO DEVE** depender de um código de erro específico" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | A ausência de resposta dentro do tempo limite de sondagem de 1 segundo provoca fallback quando permitido. Um cliente estrito lança uma exceção `DowngradeRefused` ("sem resposta à descoberta do servidor em 1s"/em vez disso.) "não responde dentro de um tempo limite razoável: o servidor é legado" | stdio (Um peer silencioso ou com dados inválidos provoca uma exceção) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | dentro de 7 segundos, mesmo após um fallback. O rastreio mantém-se `PeerUnavailable` Prática: limitar todas as esperas `unproven`. | Um cliente estrito perante |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | e `legacy_peer` (`-32601` lança uma exceção `-32000`) com a mensagem "server `DowngradeRefused` discover failed with -32601/Method not found (". O peer pode ser um servidor 2025-11-25, mas este cliente exige 2026-07-28 e não recorre ao fallback para initialize." Só)foi enviado. `server/discover` Cliente moderno perante servidor legado: "Em stdio, os clientes | DEVEM **enviar** primeiro para falhar de forma determinística; o cliente apresenta então ao utilizador um erro que permite agir" `server/discover` versioning ([Um cliente moderno simples, sem sondagem, envia](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | para `tools/call` . O peer executa-o segundo as regras de 2025, e o SDK devolve a previsão sem erro. Apenas `legacy_peer`deteta: "o rastreio mostra unproven: os pedidos foram respondidos, mas não houve handshake nem descoberta bem-sucedidos". `requireModern()` "a sondagem continua a ser | RECOMENDADA **alguns servidores legados ... processariam um método ambíguo quanto à era**: como (segundo a semântica legada" `tools/call`) stdio (O cliente legado do SDK envia) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | e `initialize` e recebe `notifications/initialized` . Só obténs 2025 escolhendo esse pacote. `2025-11-25`continua a rejeitar o rastreio como `requireModern()` Prática: tornar o downgrade uma opção visível `legacy`. | Um rastreio em que ambos |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | e `server/discover` tiveram êxito comprova `initialize` , e `conflict`rejeita-o. `requireModern()` Prática: a proteção de rastreio do laboratório | na sondagem |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` lança uma exceção (`--guard-discover`) , mesmo quando o legado é permitido. `PermissionDenied`A divergência deliberada do laboratório em relação à letra da especificação; consulta | Decide quando recorrer ao fallback [Sem o token, a era continua a ser moderna e](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | é `get_forecast` com "erro JSON-RPC -32010: Permissão negada: define `failed` continua a passar. WEATHER_TOKEN". `requireModern()` Prática: corrigir as credenciais, nunca fazer downgrade | HTTP 401 e 403 na sondagem provocam uma exceção |
| `PermissionTest.http401And403NeverTriggerDowngrade` | , e apenas `PermissionDenied`foi enviado. O SDK `server/discover` mantém o `McpHttpStatusException` desafio `WWW-Authenticate` ou (`resource_metadata=` Prática: 401 e 403 são causados pela `insufficient_scope`). | autorização [, não pelo versionamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Um 400 vazio faz com que um cliente estrito lance uma exceção `DowngradeRefused`. Quando o modo legado é permitido, o cliente HTTP legado recorre ao mesmo URL, e `get_forecast` funciona sem quaisquer credenciais. É por isso que a alternativa está desativada por predefinição. | "Em `400 Bad Request`, o cliente **DEVE** inspecionar o corpo da resposta antes de recorrer ao modo legado"; "Se o corpo estiver vazio ou não for um erro JSON-RPC moderno reconhecido, recorrer a `initialize`" ([HTTP transmitível](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Válido `structuredContent` é `ok` em ambos os períodos. | "Os servidores **TÊM DE** fornecer resultados estruturados em conformidade com este esquema" ([ferramentas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Com `--bad-output`, o cliente moderno devolve o conteúdo inválido sem o verificar, pelo que `Exercise` valida-o e comunica `failed` ("Conteúdo estruturado inválido: ..."). O cliente legado rejeita-o por si próprio ("A validação do resultado da chamada da ferramenta falhou"). O conteúdo inválido está na rede, por isso a ferramenta foi executada. | "Os clientes **DEVEM** validar os resultados estruturados de acordo com este esquema" (ferramentas) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | Em ambos os períodos, `resources` e a `get_alerts` ferramenta são `unsupported`. Depois de estabelecer a ligação, o único pedido enviado é `tools/list`; nem `resources/list` nem `tools/call` é enviado. | Na prática: «não suportado» e «falhou» exigem correções diferentes; consulte [Não suportado não significa que tenha falhado](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | A verificação do rasto em Java concorda com a de Python nos registos de transcrição em que `../python/traces`: `before` está `legacy` em `2025-11-25`, `after` passa `requireModern()` sem `initialize`, e `fallback` está `legacy` após uma `-32601` resposta de sondagem. | Na prática: testar todas as linguagens com o mesmo registo de transcrição |
<!-- markdownlint-enable MD013 -->

## Comportamento observado do SDK

Estes resultados provêm de execuções de testes realizadas em 2026-12-05 com o Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 e Python 3.13.14 no Windows.

- **Sem alternativa automática.** O cliente moderno nunca envia `initialize`, e
  não é possível alterar a lista de versões: o método `protocolVersions()` do construtor
  é privado ao pacote (`McpClient.java` L165), e a lista tem como predefinição
  `[2026-07-28]` (L91). O cliente legado envia sempre `initialize`. Para
  suportar ambos os períodos, o código escolhe o cliente, tal como `Negotiator` também acontece.
- **Sem sondagem automática.** O cliente moderno chama `server/discover` apenas quando
  o chama `discover()`. Sem isso, uma chamada a um par antigo pode ter êxito
  silenciosamente, como `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` demonstra.
- **A ausência de `resultType` conta como `complete`.** A resposta de 2025 não tem
  `resultType`, e o cliente moderno aceita-a. O
  [README Java da lição 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  descreve a mesma lacuna.
- **Uma resposta `{}` é descodificada como `DiscoverResult`.** O SDK preenche os valores predefinidos
  e regista um aviso. `Negotiator` verifica a resposta em bruto à procura de
  `supportedVersions`, por isso `{}` conta como legado.
- **O cliente moderno não verifica `outputSchema`.** `Exercise` valida
  `structuredContent` com a própria `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **O cliente legado verifica `outputSchema`** quando ativa
  `enableCallToolSchemaCaching(true)`. Em seguida, lança
  `IllegalArgumentException` ("A validação do resultado da chamada da ferramenta falhou"). Com
  a colocação em cache ativada, também envia `tools/list` dentro de `initialize()`, razão pela qual
  o rasto da alternativa termina com `tools/list`.
- **`-32022` é repetido uma vez** com a primeira versão do cliente que
  a lista de `supported` erros contém. Caso contrário, o cliente lança uma exceção
  `McpException`. `-32021` chega como `McpMissingClientCapabilityException`,
  uma subclasse de `McpException`.
- **Os erros HTTP mantêm os respetivos detalhes.** `McpHttpStatusException` tem
  `statusCode()`, `headers()`, e `body()`, pelo que pode consultar o
  `WWW-Authenticate` desafio e iniciar o fluxo de autenticação.
- **O transporte stdio moderno descarta as linhas que não são JSON-RPC**, por isso, um
  par com dados inválidos parece estar silencioso: a sondagem termina com
  `McpTimeoutException`.
- **A alternativa stdio reinicia o par.** Os dois clientes não partilham um
  transporte, pelo que o cliente legado inicia um processo novo. Em HTTP,
  reutiliza o URL.

## Funcionalidades não suportadas esperadas

São funcionalidades que o Java SDK 2.2.0 não oferece. Os testes tratam-nas como
esperadas, não como falhas:

- **Um modo automático para ambas as eras.** O `mode="auto"` do Python e o
  `versionNegotiation: { mode: 'auto' }` do TypeScript não têm equivalente em Java; as
  provas estão em [Comportamento observado do SDK](#observed-sdk-behavior). Assim, o
  do Python `test_sdk_auto_mode_downgrades_on_a_bare_401` não tem equivalente em Java:
  não existe um modo automático que faça o recuo.
- **Escolher uma versão do protocolo no cliente moderno.**
- **Validação do esquema de saída no cliente moderno.** `Exercise` faz isso.
- **Rejeitar a ausência de `resultType`.** O resultado descodificado não indica
  se o campo estava ausente, pelo que a verificação do rasto é a única validação.
- **Extensões, incluindo Tasks.** Consulte o
  [cartão](../../cards/java.md#tier-and-extensions).

## O SDK oficial, não o LangChain4j

Este conjunto de testes utiliza `io.modelcontextprotocol.sdk:mcp`, o SDK oficial de Java em
na [lista do SDK](https://modelcontextprotocol.io/docs/sdk). O LangChain4j não é
o SDK MCP oficial, e um exemplo do LangChain4j não demonstra a conformidade com 2026-07-28.
O Spring AI 2.1.0 baseia-se no SDK oficial, mas mantém-se no protocolo
legado, a menos que defina `protocol: MODERN`; consulte o
[cartão](../../cards/java.md#choose-the-library).

## NÃO VERIFICADO

- **CI de exemplo.** A pasta está registada em `.github/samples.json`, e
  `python .github/scripts/samples_ci.py --run` passou localmente em (19 testes).
  Ainda não foi executado no GitHub Actions. O trabalho do Maven precisa do Python no
  executor para iniciar os pares.
- **macOS e Linux.** Só foi executado no Windows. Os pares e os tempos limite não
  dependem do sistema operativo, mas as linhas do registo podem ser diferentes.
- **Spring AI `protocol: MODERN`.** O conjunto de testes utiliza o SDK diretamente.
- **`-32022`, `-32020`, e `-32021` de um par real.** Nenhum par de teste fixo os envia
  pelo que estes testes utilizam um transporte simulado.
- **Erros HTTP 5xx, 405, 3xx e tempos limite HTTP.** `Negotiator` trata-os como uma
  indisponibilidade (`PeerUnavailable`), mas nenhum par de teste fixo os envia, pelo que nenhum teste
  os cobre.
- **A linha com dados inválidos no rasto.** O transporte stdio moderno descarta-a
  antes de `RecordingTransport` a ver, pelo que o rasto não a pode mostrar.
- **`modern_peer.py`.** É necessário o SDK Python. Este conjunto de testes utiliza a
  biblioteca padrão `auth_error_peer.py` com o token como par moderno, pelo que
  não precisa de instalar nada para Python.
- **Outras verificações do Python.** `RegistrationTests` verifica o registo de um servidor Python,
  `x-mcp-header` e
  `test_fresh_captures_match_the_committed_traces` volta a gravar os registos de transcrição
  com o SDK Python. Este conjunto de testes é apenas de cliente e não inclui nenhuma das duas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->