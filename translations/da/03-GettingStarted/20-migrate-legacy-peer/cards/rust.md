# Rust-migrationskort

> Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug dette kort til at flytte en Rust MCP-peer fra revisionen 2025-11-25 til
2026-07-28 med det officielle SDK, `rmcp` Det beskriver, hvordan en klient
vælger en revision, de MRTR-bevidste svartyp­er, og hvor servertilstanden
befinder sig. Det indeholder ingen øvelser i udvidelser.

Kildelinks peger på
[`rmcp-v3.12.1` tagget](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Stier er relative til `crates/rmcp/src`.

## Vælg indgangspunkt

- **Klient.** `ServiceExt::serve` bruger stadig den ældre `initialize`
  håndtryksprocedure (`service/client.rs`, linje 746). Hvis du vil bruge 2026-07-28, skal du kalde
  `ClientServiceExt::serve_with_lifecycle` (linje 768) med en
  `ClientLifecycleMode` (linje 749–762).
  [Udgivelsesnoterne til rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  siger, at klienter "tilvælger denne livscyklus med `serve_with_lifecycle` og
  `ClientLifecycleMode::Discover` eller `Auto`".
- **Server.** Returnér de versioner, du understøtter, fra
  `ServerHandler::supported_protocol_versions`. Hvis listen ikke indeholder en version
  med et håndtryk, afviser rmcp `initialize` med `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, linje 478–505). Over
  HTTP skal du bruge `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (omdøbt fra `with_stateful_mode` i
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Sådan vælger Discover og Auto en revision

Begge tilstande sender `server/discover` først via `discover_startup`
(`service/client.rs`, linje 1070–1190):

- Anmodningens `_meta` angiver hvert element i `preferred_versions` på skift.
  Versionen i `ClientConfig::with_protocol_version` bruges ikke her.
- Ved en `DiscoverResult`vælger rmcp den første foretrukne version, som
  serveren angiver (`select_protocol_version`, linje 326). Hvis ingen matcher,
  returnerer den `NoCompatibleProtocolVersion` (linje 1126). En tom
  `preferred_versions` returnerer `NoPreferredProtocolVersion` (linje 1083).
- Ved `-32022`prøver rmcp igen med den næste foretrukne version, som fejlens
  `data.supported` angiver, eller returnerer `NoCompatibleProtocolVersion`
  (linje 1169).
- Et vellykket svar, der ikke er en `DiscoverResult`, f.eks. `{}`, returnerer
  `ExpectedInitResult` (linje 1143). Ingen af tilstandene falder tilbage.
- Enhver anden korreleret JSON-RPC-fejl markerer peer'en som ældre (linje 1187),
  undtagen `-32021` og `-32020`, som er moderne afvisninger
  (`is_modern_rejection_code`, linje 973). Transportfejl returneres og
  behandles ikke som ældre.
- Over Streamable HTTP bliver et 4xx-svar på `server/discover` til en korreleret
  JSON-RPC-fejl. rmcp bevarer serverens egen fejl eller syntetiserer `-32600`
  for en tom brødtekst eller brødtekst i almindelig tekst. 401 og 403 forbliver transportfejl
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  linje 412–454).

Tilstandene adskiller sig kun i, hvad der sker bagefter (`service/client.rs`,
linje 886–964):

- **`Initialize`** sender aldrig `server/discover`. Den udfører `initialize`
  håndtrykket med `ClientConfig` versionen.
- **`Discover { preferred_versions }`** returnerer en ældre peers fejl:
  "Discover-tilstand falder ikke tilbage" (linje 902). Den har ingen indbygget timeout,
  så den bliver ved med at vente på en tavs peer.
- **`Auto { preferred_versions, legacy_version }`** kører `initialize` efter et
  ældre svar. Hvis det mislykkes, returnerer den `LegacyFallbackFailed` med begge
  fejl (linje 924–937). Den falder også tilbage, hvis peer'en ikke svarer inden for
  10 sekunder (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, linje 764), og ignorerer derefter et
  forsinket Discover-svar (linje 939–951). Tilbagefaldet `initialize` bruger
  `legacy_version` hvis den er `Some`, ellers `ClientConfig` versionen
  (linje 926–928 og 941–943).

Standardværdien for `ClientConfig` version er `ProtocolVersion::LATEST`, som er
2026-07-28 (`model.rs`, linje 156–159 og 176). Den revision har ikke noget
håndtryk, så et ikke-fastlåst `Auto` tilbagefald sender `initialize` med
`"protocolVersion": "2026-07-28"`. Fastlås den med
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, linje 201). Timeouten på 10 sekunder kan ikke konfigureres via
`serve_with_lifecycle` (linje 862).

### Målt valg

Vi afprøvede hver tilstand mod lektionens fastfrosne peers med `lifecycle`
eksemplet i
[Rust-løsningen til den tilstandsløse kerne](../../17-stateless-core/solution/rust/README.md).
De første fem rækker bruger `legacy_peer.py --discover-error <reply>`. HTTP-
rækkerne bruger `http_peer.py --discover-status <status>`. En dato er den revision, som
blev `peer_info().protocol_version` rapporteret; alt andet er opstarts-
fejlen. `Auto` gav samme resultat med og uden en fastlåst
`legacy_version`.

| Peersvar | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | Intet resultat efter 20 s | 2025-11-25 efter 10 s |
| HTTP 400, tom brødtekst | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust 17-server | `-32022` | 2026-07-28 | 2026-07-28 |

Fastlåsning har betydning på ledningen, ikke i denne tabel. Ved tilbagefald sender en ikke-fastlåst `Auto`
med `initialize` , og en fastlåst `"protocolVersion": "2026-07-28"`sender 2025-11-25. `Auto`
Hvad det betyder for din klient:

nedgraderer ved enhver fejl, der ligner en ældre fejl, herunder

- `Auto` og `-32602` , samt ved en langsom peer. Efter opstart skal du kontrollere
  `-32000`og logge eller afvise en nedgradering.
  `peer_info().protocol_version` nedgraderer ikke ved HTTP 401 eller 403, så en autentificeringsproxy kan ikke tvinge den
- `Auto` til at bruge det ældre håndtryk.
  nedgraderer aldrig, men den timeout'er ikke ved en tavs peer.
- `Discover` Indpak
  i `serve_with_lifecycle` En `tokio::time::timeout`.
- klient kan ikke nå en server, der kun understøtter 2026-07-28. `Initialize` Den eksisterende Rust HTTP-klient bruger Discover

## i lektion 06 kalder

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
med `serve_with_lifecycle` via
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
linje 20–27 `StreamableHttpClientTransport` (. Den udskriver den valgte)revision fra
linje 32 og 40 `peer_info()` (. Dens)kald
`with_protocol_version(V_2026_07_28)` linje 14–18 (påvirker ikke) Discover-valget.
Fordi den ikke har noget tilbagefald, fejler den over for alle ældre peers. Over for

afslutter den med
`http_peer.py`ved en tom 400, `-32600` ved `AuthRequired` 401 og
ved 403. Dens smoke-test kontrollerer, at `InsufficientScope` anmodningerne er
, derefter `server/discover`, `tools/list`, med `tools/call`, pr. anmodning
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, og uden `_meta`MRTR-bevidste svartyp­er
`Mcp-Session-Id`.

## Server

- **returnerer.** `ServerHandler::call_tool` , ikke `CallToolResponse`, linje 639
  `CallToolResult` (`handler/server.rs`og). `get_prompt` returnerer
  `read_resource` og `GetPromptResponse` linje 511 og 553 `ReadResourceResponse`
  (er). `CallToolResponse` , eller `Complete`, `InputRequired`, linje 105–113
  `Task` (`model/mrtr.rs`, og konverterer med)linje 115 `CallToolResult` . rmcp sender
  `.into()` (kun til peers med 2026-07-28), linje 86–113 `input_required` Klient
  (`handler/server.rs`besvarer).
- **runder.** `RunningService::call_tool` gennem din `input_required` , op til
  , og `ClientHandler`returnerer et endeligt `DEFAULT_MRTR_MAX_ROUNDS` (10), linje 2417;
  , linje 53 `CallToolResult` (`service/client.rs`sender én runde og behandler et
  `model/mrtr.rs`MRTR- eller opgavesvar som uventet). `Peer::call_tool` linje 1832
  . Brug (linje 1583)for at undersøge det rå svar
  `call_tool_once` (Serveren i lektion 17 returnerer).

kun resultater. Den afprøver ikke `Complete` eller
`InputRequired` Hold tilstanden uden for handleren pr. anmodning `Task`.

## Udgivelsesnoterne til rmcp-v3.0.0 siger: "RMCP opretter en ny handler for hver

anmodning, så vedvarende tilstand skal befinde sig uden for handleren."
Dokumentationen
`StreamableHttpServerConfig` tilføjer, at anmodninger fra 2026-07-28 "altid
behandles tilstandsløst", uanset indstillingen for ældre sessioner
(`transport/streamable_http_server/tower.rs`, linje 227–230).

Serveren i lektion 17 gemmer sine kurve i en `Store` (og
`Arc<Mutex<HashMap>>`) kloner den ind i hver handler i servicefabrikken
(`replica_app` i
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Hver handle er bundet til den caller, der oprettede den, så en klient, der flytter
mellem replikaer, beholder sin kurv, og andre callers kan ikke bruge den.

## Niveau og udvidelser

Rust er Tier 1 på [SDK-listen](https://modelcontextprotocol.io/docs/sdk).
Siden om [SDK-niveauer](https://modelcontextprotocol.io/community/sdk-tiers)
siger, at Tier 1-SDK'er "implementerer alle ikke-eksperimentelle funktioner", og at
"protokoludvidelser (såsom Tasks og MCP Apps) ikke er påkrævet for noget
niveau". rmcp 3.12.1 har typer til `io.modelcontextprotocol/tasks`
udvidelsen, men denne lektion afprøver dem ikke. Påstå ikke, at Rust understøtter udvidelser,
ud fra dette kort.

## Kør øvelsen med den gamle peer

Øvelsen med [Rust og den gamle peer](../solution/rust/README.md) kører lektionens
test af gammel peer/og moderne peer mod de fastfrosne Python-peers. Kør
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`, og kør
`cargo test --locked` og forvent 13 beståede tests fordelt på fire binære filer.

Testene bekræfter den målte valgsoversigt og tilføjer:

- **`Discover`** returnerer den gamle peers fejl efter kun at have sendt
  `server/discover`, så den aldrig nedgraderer ubemærket.
- **`Auto`** sender `initialize` og vælger 2025-11-25 for `-32601`,
  `-32602`, `-32000`, et tomt HTTP 400-svar og 10 sekunders stilhed. Den
  falder tilbage på `-32010` fra proben. Over for en streng moderne peer
  ender `LegacyFallbackFailed` med begge fejl.
- Efter `Auto` falder tilbage, `initialize` har ingen timeout, så pak opstart ind i
  `tokio::time::timeout` i begge tilstande.
- rmcp validerer ikke `structuredContent` mod `outputSchema` på
  klienten, så øvelsens `try_tool` gør det.

## Kør paritetskontrollen

Brug Rust 1.100.1 og Python 3.13.17 med `mcp==2.3.0`. Fra
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Forvent:

- **Cargo:** `4 passed` (enhedstests) og `2 passed` (`tests/wire.rs`).
- **Protokoltest:** `Ran 5 tests` og `OK`.
- **Transkripttest:** `Ran 1 test` og `OK`. Testen afspiller alle ni trin
  i den fælles wire-transskription.

Hvis du vil genskabe en række i valg-tabellen, skal du køre `lifecycle` eksemplet med en
tilstand (`initialize`, `discover`, `auto`, eller `auto-pinned`) og en peer:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Forvent `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Med
`discover`, forvent `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` og afslutningskode 1. Tiderne varierer.

For en HTTP-peer skal du starte `http_peer.py` i én terminal. Den udskriver
`Serving http://127.0.0.1:<port>/mcp`. I en anden terminal skal du angive den URL:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Hvis du vil køre smoke-testen for lesson 06-klienten, skal du gøre det fra
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Forvent `1 passed` fra `tests/smoke.rs`.

Disse kontroller dækker opdagelse, konvolutten pr. anmodning og versionsfejl,
cachehint med en fast værktøjsrækkefølge, et handle, der er knyttet til kalderen på tværs af to
replikaer samt valg af livscyklus over for fastlåste peers. De dækker ikke
MRTR `input_required` runder, `subscriptions/listen`, ressourcer eller nogen
udvidelse.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->