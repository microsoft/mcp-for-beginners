# Rust-migreringskort

> Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd det här kortet för att flytta en Rust MCP-peer från revisionen 2025-11-25 till
2026-07-28 med den officiella SDK:n, `rmcp` 3.12.1. Den beskriver hur en klient
väljer en revision, de MRTR-medvetna svarstyperna och var serverns tillstånd
finns. Den innehåller inga övningar om tillägg.

Källänkarna pekar på
[`rmcp-v3.12.1` taggen](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Sökvägarna är relativa till `crates/rmcp/src`.

## Välj startpunkt

- **Klient.** `ServiceExt::serve` använder fortfarande den äldre `initialize`
  handskakningen (`service/client.rs`, rad 746). För att tala 2026-07-28 anropar du
  `ClientServiceExt::serve_with_lifecycle` (rad 768) med en
  `ClientLifecycleMode` (raderna 749–762).
  [versionsinformationen för rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  säger att klienter "väljer den här livscykeln med `serve_with_lifecycle` och
  `ClientLifecycleMode::Discover` eller `Auto`".
- **Server.** Returnera de versioner du stöder från
  `ServerHandler::supported_protocol_versions`. Om listan inte innehåller någon version
  med en handskakning avvisar rmcp `initialize` med `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, raderna 478–505). Över
  HTTP använder du `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (som bytt namn från `with_stateful_mode` i
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Hur Discover och Auto väljer en revision

Båda lägena skickar `server/discover` först via `discover_startup`
(`service/client.rs`, raderna 1070–1190):

- Begärans `_meta` anger varje post i `preferred_versions` i tur och ordning.
  Versionen i `ClientConfig::with_protocol_version` används inte här.
- Vid en `DiscoverResult`väljer rmcp den första föredragna versionen som
  servern listar (`select_protocol_version`, rad 326). Om ingen matchar
  returnerar den `NoCompatibleProtocolVersion` (rad 1126). En tom
  `preferred_versions` returnerar `NoPreferredProtocolVersion` (rad 1083).
- Vid `-32022`försöker rmcp igen med nästa föredragna version som felets
  `data.supported` listar, eller returnerar `NoCompatibleProtocolVersion`
  (rad 1169).
- Ett lyckat svar som inte är ett `DiscoverResult`såsom `{}`returnerar
  `ExpectedInitResult` (rad 1143). Inget av lägena gör någon reservåtergång.
- Alla andra korrelerade JSON-RPC-fel innebär att peern är äldre (rad 1187),
  förutom `-32021` och `-32020`, som är moderna avvisningar
  (`is_modern_rejection_code`, rad 973). Transportfel returneras, de
  behandlas inte som äldre peer.
- Över Streamable HTTP blir ett 4xx-svar på `server/discover` ett korrelerat
  JSON-RPC-fel. rmcp behåller serverns eget fel eller skapar `-32600`
  för en tom eller oformaterad textkropp. 401 och 403 förblir transportfel
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  raderna 412–454).

Lägena skiljer sig endast åt i vad som händer härnäst (`service/client.rs`,
raderna 886–964):

- **`Initialize`** skickar aldrig `server/discover`. Den utför `initialize`
  handskakningen med `ClientConfig` versionen.
- **`Discover { preferred_versions }`** returnerar ett fel från en äldre peer:
  "Discover-läget gör ingen reservåtergång" (rad 902). Det har ingen inbyggd timeout,
  så det fortsätter att vänta på en peer som inte svarar.
- **`Auto { preferred_versions, legacy_version }`** körs `initialize` efter ett
  svar från en äldre peer. Om det misslyckas returnerar det `LegacyFallbackFailed` med båda
  felen (raderna 924–937). Det gör också en reservåtergång om peern inte svarar inom
  10 sekunder (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, rad 764), och ignorerar sedan ett
  sent Discover-svar (raderna 939–951). Reservåtergången `initialize` använder
  `legacy_version` om den är `Some`, annars `ClientConfig` versionen
  (raderna 926–928 och 941–943).

Versionen `ClientConfig` är som standard `ProtocolVersion::LATEST`, vilket är
2026-07-28 (`model.rs`, raderna 156–159 och 176). Den revisionen har ingen
handshake, så en ofixerad `Auto` reservåtergång skickar `initialize` med
`"protocolVersion": "2026-07-28"`. Lås den med
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, rad 201). Timeouten på 10 sekunder går inte att konfigurera via
`serve_with_lifecycle` (rad 862).

### Uppmätt val

Vi körde varje läge mot lektionens frysta peers med `lifecycle`
exemplet i
[Rust-lösningen för den tillståndslösa kärnan](../../17-stateless-core/solution/rust/README.md).
De fem första raderna använder `legacy_peer.py --discover-error <reply>`. HTTP-
raderna använder `http_peer.py --discover-status <status>`. Ett datum är den revision som
rapporterade det; allt annat är start- `peer_info().protocol_version` felet.
gav samma resultat med och utan en låst `Auto` Peer-svar
`legacy_version`.

| Inget resultat efter 20 s | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 2025-11-25 efter 10 s | HTTP 400, tom kropp |
| HTTP 401 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 403 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| Rust-server 17 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Att låsa versionen spelar roll på nätet, inte i den här tabellen. Vid reservåtergång skickar en ofixerad | `-32022` | 2026-07-28 | 2026-07-28 |

skickar `Auto`
med `initialize` , och en låst `"protocolVersion": "2026-07-28"`skickar 2025-11-25. `Auto`
Det här innebär för din klient:

gör en nedgradering vid alla fel som ser ut att komma från en äldre peer, inklusive

- `Auto` och `-32602` , och när en peer är långsam. Efter start kontrollerar du
  `-32000`och loggar en nedgradering eller vägrar den.
  `peer_info().protocol_version` gör ingen nedgradering vid HTTP 401 eller 403, så en autentiseringsproxy kan inte tvinga den
- `Auto` att använda den äldre handskakningen.
  gör aldrig någon nedgradering, men den får ingen timeout om en peer inte svarar.
- `Discover` Omslut
  i `serve_with_lifecycle` En `tokio::time::timeout`.
- klient kan inte nå en server som endast stöder 2026-07-28. `Initialize` Den befintliga Rust HTTP-klienten använder Discover

## i lektion 06 anropar

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
med `serve_with_lifecycle` över
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
raderna 20–27 `StreamableHttpClientTransport` (. Den skriver ut den valda)revisionen från
raderna 32 och 40 `peer_info()` (. Dess)anrop
`with_protocol_version(V_2026_07_28)` raderna 14–18 (påverkar inte) Discover-valet.
Eftersom den saknar reservåtergång misslyckas den mot alla äldre peers. Mot

avslutas den med
`http_peer.py`för en tom 400, `-32600` för `AuthRequired` 401 och
för 403. Dess röktest kontrollerar att `InsufficientScope` begärandena är
, sedan `server/discover`, `tools/list`, med `tools/call`, per begäran
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, och utan `_meta`MRTR-medvetna svarstyper
`Mcp-Session-Id`.

## Servern

- **returnerar.** `ServerHandler::call_tool` , inte `CallToolResponse`, rad 639
  `CallToolResult` (`handler/server.rs`och). `get_prompt` returnerar
  `read_resource` och `GetPromptResponse` raderna 511 och 553 `ReadResourceResponse`
  (är). `CallToolResponse` , eller `Complete`, `InputRequired`, raderna 105–113
  `Task` (`model/mrtr.rs`, och)konverterar med `CallToolResult` rad 115
  `.into()` (. rmcp skickar)endast till peers med 2026-07-28 `input_required` , raderna 86–113
  (`handler/server.rs`Klienten).
- **besvarar.** `RunningService::call_tool` omgångar `input_required` via din
  , upp till `ClientHandler`, och `DEFAULT_MRTR_MAX_ROUNDS` (10)returnerar ett slutligt
  , rad 2417; `CallToolResult` (`service/client.rs`, rad 53
  `model/mrtr.rs`skickar en omgång och behandlar ett). `Peer::call_tool` MRTR- eller uppgiftssvar som oväntat
  rad 1832 (. Om du vill granska råsvaret använder du)rad 1583
  `call_tool_once` (Servern i lektion 17 returnerar).

endast resultat. Den övar inte på `Complete` eller
`InputRequired` Håll tillstånd utanför hanteraren per begäran `Task`.

## Versionsinformationen för rmcp-v3.0.0 säger: "RMCP skapar en ny hanterare för varje

begäran, så beständigt tillstånd måste finnas utanför hanteraren."
Dokumentationen
`StreamableHttpServerConfig` tillägger att begäranden för 2026-07-28 "alltid
hanteras tillståndslöst", oavsett den äldre inställningen för sessioner
(`transport/streamable_http_server/tower.rs`, raderna 227–230).

Servern i lektion 17 lagrar sina korgar i en `Store` (en
`Arc<Mutex<HashMap>>`) och klonar den till varje hanterare i tjänstfabriken
(`replica_app` i
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Varje handtag är bundet till den som skapade det, så en klient som flyttar
mellan repliker behåller sin korg och andra anropare kan inte använda den.

## Nivå och tillägg

Rust är Tier 1 på [SDK-listan](https://modelcontextprotocol.io/docs/sdk).
Sidan om [SDK-nivåer](https://modelcontextprotocol.io/community/sdk-tiers)
säger att SDK:er på Tier 1 "implementerar alla icke-experimentella funktioner" och att
"protokolltillägg (som Tasks och MCP Apps) inte krävs för någon
nivå". rmcp 3.12.1 har typer för `io.modelcontextprotocol/tasks`
tillägget, men den här lektionen testar dem inte. Påstå inte att Rust har stöd för tillägg
utifrån det här kortet.

## Kör övningen med den äldre peern

Övningen för [Rust med äldre peer](../solution/rust/README.md) kör lektionens tester för
äldre peer/och modern peer mot de frysta Python-peers. Kör
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`, kör
`cargo test --locked` och förvänta dig 13 godkända tester i fyra binärer.

Testerna bekräftar den uppmätta valtabellen och lägger till att:

- **`Discover`** returnerar felet från den äldre peern efter att bara ha skickat
  `server/discover`, så den gör aldrig en tyst nedgradering.
- **`Auto`** skickar `initialize` och väljer 2025-11-25 för `-32601`,
  `-32602`, `-32000`, en tom HTTP 400 och 10 sekunders tystnad. Den
  faller tillbaka på `-32010` från proben. Mot en strikt modern motpart gör det att
  slutar med `LegacyFallbackFailed` med båda felen.
- Efter `Auto` faller tillbaka, `initialize` har ingen tidsgräns, så omslut starten med
  `tokio::time::timeout` i båda lägena.
- rmcp validerar inte `structuredContent` mot `outputSchema` på
  klienten, så övningens `try_tool` gör det.

## Kör paritetskontrollen

Använd Rust 1.100.1 och Python 3.13.17 med `mcp==2.3.0`. Från
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Förväntat:

- **Cargo:** `4 passed` (enhetstester) och `2 passed` (`tests/wire.rs`).
- **Protokolltest:** `Ran 5 tests` och `OK`.
- **Transkripttest:** `Ran 1 test` och `OK`. Testet spelar upp alla nio stegen
  i den gemensamma wire-transkriptionen.

För att återskapa en rad i urvalstabellen kör du `lifecycle` exemplet med
läge (`initialize`, `discover`, `auto`, eller `auto-pinned`) och en motpart:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Förväntat `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Med
`discover`, förvänta dig `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` och slutkod 1. Tiderna varierar.

För en HTTP-motpart startar du `http_peer.py` i en terminal. Den skriver ut
`Serving http://127.0.0.1:<port>/mcp`. I en andra terminal skickar du den URL:en:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

För att köra röktestet för klienten i lektion 06, från
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Förväntat `1 passed` från `tests/smoke.rs`.

Dessa kontroller omfattar identifiering, kuvertet per begäran och versionsfel,
cacheanvisningar med en fast verktygsordning, ett handtag kopplat till anroparen över två
repliker och livscykelval mot frysta motparter. De omfattar inte
MRTR `input_required` omgångar, `subscriptions/listen`, resurser eller några
tillägg.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->