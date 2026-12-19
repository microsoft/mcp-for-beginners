# Rust-migratiekaart

> Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik deze kaart om een Rust-MCP-peer te migreren van de revisie van 2025-11-25 naar
2026-07-28 met de officiële SDK, `rmcp` 3.12.1. De kaart behandelt hoe een client
een revisie selecteert, de MRTR-bewuste responstypen en waar de serverstatus
zich bevindt. Er zijn geen extensieoefeningen.

Bronlinks verwijzen naar de
[`rmcp-v3.12.1` tag](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Paden zijn relatief ten opzichte van `crates/rmcp/src`.

## Kies het instappunt

- **Client.** `ServiceExt::serve` voert nog steeds de verouderde `initialize`
  handshake (`service/client.rs`regel 746)uit. Om met 2026-07-28 te communiceren, roept u
  `ClientServiceExt::serve_with_lifecycle` (regel 768) aan met
  `ClientLifecycleMode` (regels 749–762). De
  [releaseopmerkingen van rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  zeggen dat clients "zich voor deze levenscyclus aanmelden met `serve_with_lifecycle` en
  `ClientLifecycleMode::Discover` of `Auto`".
- **Server.** Geef de versies die u ondersteunt terug vanuit
  `ServerHandler::supported_protocol_versions`. Als de lijst geen versie
  bevat die overeenkomt met een handshake, weigert rmcp `initialize` met `-32022`
  (`service/server.rs`, `negotiate_protocol_version`regels 478–505). Via
  HTTP gebruikt u `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (hernoemd van `with_stateful_mode` in
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Hoe Discover en Auto een revisie selecteren

Beide modi sturen eerst `server/discover` via `discover_startup`
(`service/client.rs`regels 1070–1190):

- De `_meta` van het verzoek benoemt elke entry van `preferred_versions` op zijn beurt.
  De versie in `ClientConfig::with_protocol_version` wordt hier niet gebruikt.
- Bij een `DiscoverResult`kiest rmcp de eerste voorkeursversie die de
  server vermeldt (`select_protocol_version`regel 326). Als geen enkele overeenkomt, wordt
  teruggegeven `NoCompatibleProtocolVersion` (regel 1126)Een lege
  `preferred_versions` geeft terug `NoPreferredProtocolVersion` (regel 1083).
- Bij `-32022`probeert rmcp het opnieuw met de volgende voorkeursversie die de fout
  `data.supported` vermeldt, of geeft terug `NoCompatibleProtocolVersion`
  (regel 1169).
- Een succes dat geen `DiscoverResult`is, zoals `{}`geeft terug
  `ExpectedInitResult` (regel 1143). Geen van beide modi valt terug.
- Elke andere gecorreleerde JSON-RPC-fout markeert de peer als verouderd (regel 1187),
  behalve `-32021` en `-32020`, die moderne afwijzingen zijn
  (`is_modern_rejection_code`regel 973). Transportfouten worden teruggegeven, niet
  behandeld als een verouderde peer.
- Bij Streamable HTTP wordt een 4xx-antwoord op `server/discover` een gecorreleerde
  JSON-RPC-fout. rmcp behoudt de eigen fout van de server of maakt `-32600`
  aan voor een lege of plattetekstbody. 401 en 403 blijven transportfouten
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  regels 412–454).

De modi verschillen alleen in wat er daarna gebeurt (`service/client.rs`,
regels 886–964):

- **`Initialize`** verstuurt nooit `server/discover`. Het voert de `initialize`
  handshake uit met de `ClientConfig` versie.
- **`Discover { preferred_versions }`** geeft de fout van een verouderde peer terug:
  "Discover-modus valt niet terug" (regel 902). Er is geen ingebouwde time-out,
  dus blijft de modus wachten op een peer die niet reageert.
- **`Auto { preferred_versions, legacy_version }`** voert `initialize` uit na een
  verouderd antwoord. Als dat mislukt, geeft de modus terug `LegacyFallbackFailed` met beide
  fouten (regels 924–937). Er wordt ook teruggevallen als de peer niet binnen
  10 seconden (`DEFAULT_AUTO_DISCOVER_TIMEOUT`regel 764)reageert, waarna een
  laat Discover-antwoord (regels 939–951)wordt genegeerd. De terugval `initialize` gebruikt
  `legacy_version` als deze `Some`is, anders de `ClientConfig` versie
  (regels 926–928 en 941–943).

De `ClientConfig` versie is standaard ingesteld op `ProtocolVersion::LATEST`, oftewel
2026-07-28 (`model.rs`regels 156–159 en 176). Die revisie heeft geen
handshake, dus een niet-vastgepinde `Auto` terugval verstuurt `initialize` met
`"protocolVersion": "2026-07-28"`. Leg de versie vast met
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`regel 201). De time-out van 10 seconden is niet configureerbaar via
`serve_with_lifecycle` (regel 862).

### Gemeten selectie

We hebben elke modus getest met de bevroren peers van de les en het `lifecycle`
voorbeeld in de
[Rust-oplossing voor de stateless core](../../17-stateless-core/solution/rust/README.md).
De eerste vijf rijen gebruiken `legacy_peer.py --discover-error <reply>`. De HTTP-
rijen gebruiken `http_peer.py --discover-status <status>`. Een datum is de revisie die
werd `peer_info().protocol_version` gerapporteerd; al het andere is de opstart
fout. `Auto` leverde hetzelfde resultaat op met en zonder een vastgepinde
`legacy_version`.

| Peerantwoord | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | Geen resultaat na 20 s | 2025-11-25 na 10 s |
| HTTP 400, lege body | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust-server 17 | `-32022` | 2026-07-28 | 2026-07-28 |

Vastpinnen is van belang op de wire, niet in deze tabel. Bij terugval verstuurt een niet-vastgepinde client `Auto`
verstuurde `initialize` met `"protocolVersion": "2026-07-28"`, en een vastgepinde client `Auto`
verstuurt 2025-11-25.

Wat dit betekent voor uw client:

- `Auto` valt terug bij elke fout die op een verouderde peer lijkt, waaronder `-32602` en
  `-32000`, en bij een trage peer. Controleer na het opstarten
  `peer_info().protocol_version` en registreer een terugval of weiger deze.
- `Auto` valt niet terug bij HTTP 401 of 403, dus een authenticatieproxy kan de client niet
  naar de verouderde handshake sturen.
- `Discover` valt nooit terug, maar heeft geen time-out voor een peer die niet reageert.
  Verpak `serve_with_lifecycle` in `tokio::time::timeout`.
- Een `Initialize` client kan geen server bereiken die alleen 2026-07-28 ondersteunt.

## De bestaande Rust HTTP-client gebruikt Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
in les 06 roept `serve_with_lifecycle` aan met
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
via `StreamableHttpClientTransport` (regels 20–27). De client drukt de geselecteerde
revisie af vanuit `peer_info()` (regels 32 en 40). De
`with_protocol_version(V_2026_07_28)` aanroep (regels 14–18) heeft geen invloed op
de Discover-selectie.

Omdat er geen terugval is, mislukt de client bij elke verouderde peer. Bij
`http_peer.py`eindigt deze met `-32600` bij een lege 400, `AuthRequired` bij
401 en `InsufficientScope` bij 403. De rooktest controleert dat de
verzoeken `server/discover`, `tools/list`zijn, vervolgens `tools/call`, met
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, één per verzoek `_meta`en zonder
`Mcp-Session-Id`.

## MRTR-bewuste responstypen

- **Server.** `ServerHandler::call_tool` geeft terug `CallToolResponse`, niet
  `CallToolResult` (`handler/server.rs`regel 639). `get_prompt` en
  `read_resource` geven terug `GetPromptResponse` en `ReadResourceResponse`
  (regels 511 en 553). `CallToolResponse` is `Complete`, `InputRequired`, of
  `Task` (`model/mrtr.rs`regels 105–113), en `CallToolResult` converteert met
  `.into()` (regel 115). rmcp verstuurt `input_required` alleen naar peers met 2026-07-28
  (`handler/server.rs`regels 86–113).
- **Client.** `RunningService::call_tool` beantwoordt `input_required` rondes
  via uw `ClientHandler`, maximaal `DEFAULT_MRTR_MAX_ROUNDS` (10), en
  geeft een definitieve `CallToolResult` (`service/client.rs`terug, regel 2417;
  `model/mrtr.rs`regel 53). `Peer::call_tool` verstuurt één ronde en behandelt een
  MRTR- of taakantwoord als onverwacht (regel 1832). Gebruik om het ruwe antwoord te inspecteren
  `call_tool_once` (regel 1583).

De server uit les 17 geeft alleen `Complete` resultaten terug. Deze oefent
`InputRequired` of `Task`.

## Houd de status buiten de handler per verzoek

De releaseopmerkingen van rmcp-v3.0.0 zeggen: "RMCP maakt voor elk
verzoek een nieuwe handler aan, dus blijvende status moet buiten de handler worden opgeslagen." De
`StreamableHttpServerConfig` documentatie voegt eraan toe dat verzoeken van 2026-07-28 "altijd
zonder status worden afgehandeld", ongeacht de instelling voor verouderde sessies
(`transport/streamable_http_server/tower.rs`regels 227–230).

De server uit les 17 bewaart de mandjes in een `Store` (een
`Arc<Mutex<HashMap>>`) en kloont deze naar elke handler in de servicefactory
(`replica_app` in
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Elke handle is gebonden aan de aanroeper die deze heeft gemaakt, zodat een client die zich verplaatst
tussen replica's zijn mandje behoudt en andere aanroepers er geen gebruik van kunnen maken.

## Tier en extensies

Rust is Tier 1 op de [SDK-lijst](https://modelcontextprotocol.io/docs/sdk).
De [pagina met SDK-tiers](https://modelcontextprotocol.io/community/sdk-tiers)
zegt dat Tier 1-SDK's "elke niet-experimentele functie implementeren" en dat
"protocoluitbreidingen (zoals Tasks en MCP Apps) voor geen enkele
tier vereist zijn". rmcp 3.12.1 heeft typen voor de `io.modelcontextprotocol/tasks`
extensie, maar deze les test die niet. Claim op basis van deze kaart geen ondersteuning voor Rust-extensies
.

## Voer de oefening met de oude peer uit

De [Rust-oefening met de oude peer](../solution/rust/README.md) voert de
tests met oude peers/en moderne peers uit tegen de bevroren Python-peers. Voer vanuit
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`uit
`cargo test --locked` en verwacht 13 geslaagde tests in vier binaries.

De tests bevestigen de gemeten selectietabel en voegen het volgende toe:

- **`Discover`** geeft de fout van de verouderde peer terug nadat alleen
  `server/discover`is verzonden, dus er wordt nooit stilzwijgend teruggevallen.
- **`Auto`** verstuurt `initialize` en selecteert 2025-11-25 voor `-32601`,
  `-32602`, `-32000`, een lege HTTP 400-respons en 10 seconden stilte. Het
  valt terug op `-32010` van de probe. Tegen een strikte moderne peer eindigt dat
  in `LegacyFallbackFailed` met beide fouten.
- Nadat `Auto` terugvalt, `initialize` geen time-out heeft, dus omhul het opstarten met
  `tokio::time::timeout` in beide modi.
- rmcp valideert niet `structuredContent` tegen `outputSchema` op de
  client, dus de `try_tool` oefening doet dat wel.

## Voer de pariteitscontrole uit

Gebruik Rust 1.100.1 en Python 3.13.17 met `mcp==2.3.0`. Voer vanuit
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Verwacht:

- **Cargo:** `4 passed` (unit-tests) en `2 passed` (`tests/wire.rs`).
- **Protocoltest:** `Ran 5 tests` en `OK`.
- **Transcripttest:** `Ran 1 test` en `OK`. De test speelt alle negen stappen opnieuw af
  van het gedeelde wire-transcript.

Om een rij van de selectietabel te reproduceren, voer je het `lifecycle` voorbeeld uit met een
modus (`initialize`, `discover`, `auto`, of `auto-pinned`) en een peer:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Verwacht `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Met
`discover`, verwacht je `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` en afsluitcode 1. De timing varieert.

Start voor een HTTP-peer `http_peer.py` in één terminal. Dit geeft
`Serving http://127.0.0.1:<port>/mcp`. Geef in een tweede terminal die URL door:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Om de smoke-test van de client van les 06 uit te voeren vanuit
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Verwacht `1 passed` van `tests/smoke.rs`.

Deze controles omvatten ontdekking, de envelop per aanvraag en versiegerelateerde fouten,
cachehints met een vaste volgorde van tools, een handle die over twee
replica's aan de aanroeper gebonden blijft, en levenscycluselectie tegen bevroren peers. Ze omvatten geen
MRTR `input_required` rondes, `subscriptions/listen`, resources of welke
extensie dan ook.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->