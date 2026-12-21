# Rust-migreringskort

> Denne leksjonen gjelder [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk dette kortet til å flytte en Rust MCP-peer fra revisjonen 2025-11-25 til
2026-07-28 med den offisielle SDK-en, `rmcp` 3.12.1. Det dekker hvordan en klient
velger en revisjon, de MRTR-bevisste responstypene og hvor servertilstanden
befinner seg. Det har ingen øvelser om utvidelser.

Kildelenkene peker til
[`rmcp-v3.12.1` taggen](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Stier er relative til `crates/rmcp/src`.

## Velg inngangspunkt

- **Klient.** `ServiceExt::serve` kjører fortsatt det eldre `initialize`
  håndtrykket (`service/client.rs`, linje 746). For å bruke 2026-07-28, kall
  `ClientServiceExt::serve_with_lifecycle` (linje 768) med en
  `ClientLifecycleMode` (linjene 749–762).
  [merknadene til rmcp-v3.0.0-utgivelsen](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  sier at klienter «velger denne livssyklusen med `serve_with_lifecycle` og
  `ClientLifecycleMode::Discover` eller `Auto`".
- **Server.** Returner versjonene du støtter fra
  `ServerHandler::supported_protocol_versions`. Hvis listen ikke har noen versjon
  med et håndtrykk, avviser rmcp `initialize` med `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, linjene 478–505). Over
  HTTP bruker du `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (omdøpt fra `with_stateful_mode` i
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Hvordan Discover og Auto velger en revisjon

Begge modusene sender `server/discover` først, via `discover_startup`
(`service/client.rs`, linjene 1070–1190):

- Forespørselens `_meta` navngir hver oppføring av `preferred_versions` etter tur.
  Versjonen i `ClientConfig::with_protocol_version` brukes ikke her.
- Ved en `DiscoverResult`velger rmcp den første foretrukne versjonen som
  serveren lister opp (`select_protocol_version`, linje 326). Hvis ingen samsvarer, returnerer den
  feilen `NoCompatibleProtocolVersion` (linje 1126). En tom
  `preferred_versions` returnerer `NoPreferredProtocolVersion` (linje 1083).
- Ved `-32022`prøver rmcp på nytt med den neste foretrukne versjonen som feilens
  `data.supported` lister opp, eller returnerer `NoCompatibleProtocolVersion`
  (linje 1169).
- Et vellykket svar som ikke er en `DiscoverResult`, for eksempel `{}`, returnerer
  `ExpectedInitResult` (linje 1143). Ingen av modusene bruker reservealternativ.
- Enhver annen korrelert JSON-RPC-feil markerer peeren som eldre (linje 1187),
  unntatt `-32021` og `-32020`, som er moderne avvisninger
  (`is_modern_rejection_code`, linje 973). Transportfeil returneres, ikke
  behandles som eldre.
- Over Streamable HTTP blir et 4xx-svar på `server/discover` en korrelert
  JSON-RPC-feil. rmcp beholder serverens egen feil, eller oppretter `-32600`
  en feil for en tom eller ren tekstkropp. 401 og 403 forblir transportfeil
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  linjene 412–454).

Modusene skiller seg bare i hva som skjer etterpå (`service/client.rs`,
linjene 886–964):

- **`Initialize`** sender aldri `server/discover`. Den utfører `initialize`
  håndtrykket med `ClientConfig` versjonen.
- **`Discover { preferred_versions }`** returnerer feilen fra en eldre peer:
  «Discover-modus bruker ikke reservealternativ» (linje 902). Den har ingen innebygd tidsavbrudd,
  så den fortsetter å vente på en peer som ikke svarer.
- **`Auto { preferred_versions, legacy_version }`** kjører `initialize` etter et
  eldre svar. Hvis det mislykkes, returnerer den `LegacyFallbackFailed` med begge
  feilene (linjene 924–937). Den bruker også reservealternativet hvis peer-en ikke svarer innen
  10 sekunder (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, linje 764), og ignorerer deretter et
  sent Discover-svar (linjene 939–951). Reservealternativet `initialize` bruker
  `legacy_version` hvis den er `Some`, ellers `ClientConfig` versjonen
  (linjene 926–928 og 941–943).

Den `ClientConfig` versjonen er som standard `ProtocolVersion::LATEST`, som er
2026-07-28 (`model.rs`, linjene 156–159 og 176). Denne revisjonen har ikke noe
håndtrykk, så et ikke-fastlåst `Auto` reservealternativ sender `initialize` med
`"protocolVersion": "2026-07-28"`. Lås den med
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, linje 201). Tidsavbruddet på 10 sekunder kan ikke konfigureres via
`serve_with_lifecycle` (linje 862).

### Målt valg

Vi kjørte hver modus mot leksjonens fryste peers med `lifecycle`
eksemplet i
[Rust-løsningen for stateless core](../../17-stateless-core/solution/rust/README.md).
De fem første radene bruker `legacy_peer.py --discover-error <reply>`. HTTP
radene bruker `http_peer.py --discover-status <status>`. En dato er revisjonen
som `peer_info().protocol_version` ble rapportert; alt annet er oppstarts-
feilen. `Auto` ga samme resultat med og uten en fastlåst
`legacy_version`.

| Peer-svar | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | Intet resultat etter 20 s | 2025-11-25 etter 10 s |
| HTTP 400, tom kropp | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust-server 17 | `-32022` | 2026-07-28 | 2026-07-28 |

Det å låse påvirker ledningen, ikke denne tabellen. Ved reservealternativ sender et ikke-fastlåst `Auto`
klient `initialize` med `"protocolVersion": "2026-07-28"`, mens en fastlåst `Auto`
klient sender 2025-11-25.

Hva dette betyr for klienten din:

- `Auto` nedgraderer ved enhver feil som ser ut til å komme fra en eldre peer, inkludert `-32602` og
  `-32000`, og ved en treg peer. Etter oppstart bør du kontrollere
  `peer_info().protocol_version` og logge eller avvise en nedgradering.
- `Auto` nedgraderer ikke ved HTTP 401 eller 403, så en autentiseringsproxy kan ikke tvinge den
  over på det eldre håndtrykket.
- `Discover` nedgraderer aldri, men får ikke tidsavbrudd når en peer ikke svarer.
  Pakk inn `serve_with_lifecycle` i `tokio::time::timeout`.
- En `Initialize` klient kan ikke nå en server som bare støtter 2026-07-28.

## Den eksisterende Rust HTTP-klienten bruker Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
i leksjon 06 kaller `serve_with_lifecycle` med
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
over `StreamableHttpClientTransport` (linjene 20–27). Den skriver ut den valgte
revisjonen fra `peer_info()` (linjene 32 og 40). Dens
`with_protocol_version(V_2026_07_28)` kall (linjene 14–18) påvirker ikke
Discover-valget.

Siden den ikke har noe reservealternativ, mislykkes den mot alle eldre peers. Mot
`http_peer.py`avsluttes den med `-32600` ved en tom 400, `AuthRequired` ved
401 og `InsufficientScope` ved 403. Røyktesten kontrollerer at
forespørslene er `server/discover`, `tools/list`, deretter `tools/call`, med
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`per forespørsel `_meta`og ingen
`Mcp-Session-Id`.

## MRTR-bevisste responstyper

- **Serveren.** `ServerHandler::call_tool` returnerer `CallToolResponse`, ikke
  `CallToolResult` (`handler/server.rs`, linje 639). `get_prompt` og
  `read_resource` returnerer `GetPromptResponse` og `ReadResourceResponse`
  (linjene 511 og 553). `CallToolResponse` er `Complete`, `InputRequired`, eller
  `Task` (`model/mrtr.rs`, linjene 105–113), og `CallToolResult` konverterer med
  `.into()` (linje 115). rmcp sender `input_required` bare til peers med 2026-07-28
  (`handler/server.rs`, linjene 86–113).
- **Klient.** `RunningService::call_tool` svarer `input_required` runder
  gjennom din `ClientHandler`, opptil `DEFAULT_MRTR_MAX_ROUNDS` (10), og
  returnerer et endelig `CallToolResult` (`service/client.rs`, linje 2417;
  `model/mrtr.rs`, linje 53). `Peer::call_tool` sender én runde og behandler et
  MRTR- eller oppgavesvar som uventet (linje 1832). Bruk følgende for å inspisere råsvaret:
  `call_tool_once` (linje 1583).

Serveren i leksjon 17 returnerer `Complete` bare resultater. Den utøver ikke
`InputRequired` eller `Task`.

## Hold tilstand utenfor behandleren per forespørsel

Merknadene til rmcp-v3.0.0-utgivelsen sier: «RMCP oppretter en ny behandler for hver
forespørsel, så vedvarende tilstand må ligge utenfor behandleren.»
`StreamableHttpServerConfig` Dokumentasjonen legger til at forespørsler fra 2026-07-28 «alltid
betjenes uten tilstand» uansett innstillingen for eldre økter
(`transport/streamable_http_server/tower.rs`, linjene 227–230).

Serveren i leksjon 17 lagrer kurvene sine i en `Store` (en
`Arc<Mutex<HashMap>>`) og kloner den inn i hver behandler i tjenestefabrikken
(`replica_app` i
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Hvert håndtak er bundet til klienten som opprettet det, så en klient som flytter seg
mellom replikaer beholder kurven sin, og andre klienter kan ikke bruke den.

## Nivå og utvidelser

Rust er Tier 1 på [SDK-listen](https://modelcontextprotocol.io/docs/sdk).
Siden [om SDK-nivåer](https://modelcontextprotocol.io/community/sdk-tiers)
sier at Tier 1-SDK-er «implementerer alle ikke-eksperimentelle funksjoner», og at
«protokollutvidelser (som Tasks og MCP Apps) ikke er påkrevd for noe
nivå». rmcp 3.12.1 har typer for `io.modelcontextprotocol/tasks`
utvidelsen, men denne leksjonen tester dem ikke. Ikke påstå at Rust støtter utvidelsen
basert på dette kortet.

## Kjør øvelsen med eldre peers

Den [Rust-øvelsen med eldre peers](../solution/rust/README.md) kjører leksjonens
tester av eldre og moderne peers mot de fryste Python-peerene. Fra/de fryste Python-peerene. Fra
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`kjør
`cargo test --locked` og forvent 13 beståtte tester i fire binærfiler.

Testene bekrefter den målte valg-tabellen og legger til:

- **`Discover`** returnerer feilen fra den eldre peeren etter bare å ha sendt
  `server/discover`, så den nedgraderer aldri i det stille.
- **`Auto`** sender `initialize` og velger 2025-11-25 for `-32601`,
  `-32602`, `-32000`, en tom HTTP 400 og 10 sekunders stillhet. Den
  faller tilbake på `-32010` fra proben. Mot en streng, moderne motpart ender dette
  i `LegacyFallbackFailed` med begge feilene.
- Etter `Auto` faller tilbake, `initialize` har ingen tidsavbrudd, så pakk oppstarten inn i
  `tokio::time::timeout` i begge modusene.
- rmcp validerer ikke `structuredContent` mot `outputSchema` på
  klienten, så øvelsens `try_tool` gjør det.

## Kjør paritetssjekken

Bruk Rust 1.100.1 og Python 3.13.17 med `mcp==2.3.0`. Fra
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Forvent:

- **Cargo:** `4 passed` (enhetstester) og `2 passed` (`tests/wire.rs`).
- **protokolltest:** `Ran 5 tests` og `OK`.
- **transkripsjonstest:** `Ran 1 test` og `OK`. Testen spiller av alle ni trinnene
  i den delte wire-transkripsjonen.

For å gjenskape en rad i utvalgstabellen, kjør `lifecycle` eksempelet med en
modus (`initialize`, `discover`, `auto`, eller `auto-pinned`) og en motpart:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Forvent `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Med
`discover`, forvent `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` og avslutningskode 1. Tidene varierer.

For en HTTP-motpart, start `http_peer.py` i én terminal. Den skriver ut
`Serving http://127.0.0.1:<port>/mcp`. I en andre terminal sender du den URL-en:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

For å kjøre røyketesten for lesson 06-klienten, fra
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Forvent `1 passed` fra `tests/smoke.rs`.

Disse kontrollene dekker oppdagelse, konvolutten per forespørsel og versjonsfeil,
hurtigtips med en fast verktøyrekkefølge, et håndtak bundet til den som kaller på tvers av to
replikaer og valg av livssyklus mot fastfryste motparter. De dekker ikke
MRTR `input_required` runder, `subscriptions/listen`, ressurser eller noen
utvidelse.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->