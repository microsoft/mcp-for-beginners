# Kartica za migracijo Rust

> Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

To kartico uporabite za prehod Rustovega odjemalca MCP z revizije 2025-11-25 na
2026-07-28 z uradnim SDK-jem, `rmcp` 3.12.1. Opisuje, kako odjemalec
izbere revizijo, tipe odgovorov, ki upoštevajo MRTR, in kje je shranjeno stanje
strežnika. Ne vsebuje vaj za razširitve.

Izvorne povezave vodijo do
[`rmcp-v3.12.1` oznake](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Poti so relativne glede na `crates/rmcp/src`.

## Izberite vstopno točko

- **Odjemalec.** `ServiceExt::serve` še vedno uporablja zastarelo `initialize`
  rokovanje (`service/client.rs`, vrstica 746). Za uporabo različice 2026-07-28 pokličite
  `ClientServiceExt::serve_with_lifecycle` (vrstica 768) z
  `ClientLifecycleMode` (vrstice 749–762).
  [opombe ob izdaji rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  pravijo, da odjemalci »izberejo ta življenjski cikel z `serve_with_lifecycle` in
  `ClientLifecycleMode::Discover` ali `Auto`".
- **Strežnik.** Vrnjeni seznam podprtih različic določite z
  `ServerHandler::supported_protocol_versions`. Če seznam ne vsebuje različice
  ob rokovanju, rmcp zavrne `initialize` z `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, vrstice 478–505). Pri
  HTTP uporabite `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (preimenovano iz `with_stateful_mode` v
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Kako Discover in Auto izbereta revizijo

Oba načina najprej pošljeta `server/discover` prek `discover_startup`
(`service/client.rs`, vrstice 1070–1190):

- Zahteva `_meta` poimenuje vsak element `preferred_versions` po vrsti.
  Različica v `ClientConfig::with_protocol_version` se tukaj ne uporablja.
- Pri `DiscoverResult`rmcp izbere prvo prednostno različico, ki jo
  navede strežnik (`select_protocol_version`, vrstica 326). Če se nobena ne ujema,
  vrne `NoCompatibleProtocolVersion` (vrstica 1126). Prazen
  `preferred_versions` vrne `NoPreferredProtocolVersion` (vrstica 1083).
- Pri `-32022`rmcp poskusi znova z naslednjo prednostno različico, ki jo
  `data.supported` navaja napaka, ali vrne `NoCompatibleProtocolVersion`
  (vrstica 1169).
- Uspeh, ki ni `DiscoverResult`, na primer `{}`, vrne
  `ExpectedInitResult` (vrstica 1143). Noben način ne uporabi nadomestne možnosti.
- Vsaka druga povezana napaka JSON-RPC pomeni, da je vrstnik zastarel (vrstica 1187),
  razen `-32021` in `-32020`, ki sta sodobni zavrnitvi
  (`is_modern_rejection_code`, vrstica 973). Napake pri prenosu se vrnejo, ne pa
  obravnavajo kot znak zastarelega vrstnika.
- Pri Streamable HTTP se odgovor 4xx na `server/discover` pretvori v povezano napako
  JSON-RPC. rmcp ohrani napako strežnika ali ustvari `-32600`
  za prazno telo ali telo z navadnim besedilom. 401 in 403 ostaneta napaki pri prenosu
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  vrstice 412–454).

Načina se razlikujeta samo v tem, kaj se zgodi zatem (`service/client.rs`,
vrstice 886–964):

- **`Initialize`** nikoli ne pošlje `server/discover`. Izvede `initialize`
  rokovanje z različico `ClientConfig` .
- **`Discover { preferred_versions }`** vrne napako zastarelega vrstnika:
  »Način Discover ne uporabi nadomestne možnosti« (vrstica 902). Nima vgrajene časovne omejitve,
  zato še naprej čaka na neodzivnega vrstnika.
- **`Auto { preferred_versions, legacy_version }`** izvede `initialize` po
  zastarelem odgovoru. Če to ne uspe, vrne `LegacyFallbackFailed` z obema
  napakama (vrstice 924–937). Nadomestno možnost uporabi tudi, če se vrstnik ne odzove v
  10 sekundah (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, vrstica 764), nato pa prezre
  zapozneli odgovor Discover (vrstice 939–951). Nadomestna možnost `initialize` uporabi
  `legacy_version` če je `Some`, sicer pa `ClientConfig` različico
  (vrstice 926–928 in 941–943).

Privzeta različica `ClientConfig` je `ProtocolVersion::LATEST`, kar je
2026-07-28 (`model.rs`, vrstice 156–159 in 176). Ta revizija nima
rokovanja, zato neomejena nadomestna možnost `Auto` pošlje `initialize` z
`"protocolVersion": "2026-07-28"`. Določite jo z
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, vrstica 201). Časovne omejitve 10 sekund ni mogoče nastaviti prek
`serve_with_lifecycle` (vrstice 862).

### Izmerjeni rezultati izbire

Vse načine smo preizkusili z zamrznjenimi vrstniki iz lekcije in `lifecycle`
primerom v
[osnovni rešitvi Rust brez stanja](../../17-stateless-core/solution/rust/README.md).
Prvih pet vrstic uporablja `legacy_peer.py --discover-error <reply>`. Vrstice HTTP
uporabljajo `http_peer.py --discover-status <status>`. Datum označuje revizijo, ki jo je
sporočil; vse drugo je `peer_info().protocol_version` napaka ob zagonu.
je dal enak rezultat tako z določeno kot brez določene `Auto` različice
`legacy_version`.

| Odgovor vrstnika | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | Po 20 s ni rezultata | 2025-11-25 po 10 s |
| HTTP 400, prazno telo | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Strežnik Rust 17 | `-32022` | 2026-07-28 | 2026-07-28 |

Določitev različice vpliva na omrežno komunikacijo, ne pa na to tabelo. Pri uporabi nadomestne možnosti neomejeni odjemalec `Auto`
pošlje `initialize` z `"protocolVersion": "2026-07-28"`, določena različica pa `Auto`
pošlje 2025-11-25.

Kaj to pomeni za vašega odjemalca:

- `Auto` preide na nižjo različico ob vsaki napaki, ki je videti kot napaka zastarelega vrstnika, vključno z `-32602` in
  `-32000`, pa tudi ob počasnem vrstniku. Po zagonu preverite
  `peer_info().protocol_version` ter zabeležite ali zavrnite prehod na nižjo različico.
- `Auto` ne preide na nižjo različico ob HTTP 401 ali 403, zato ga avtentikacijski posrednik ne more preusmeriti
  na zastarelo rokovanje.
- `Discover` nikoli ne preide na nižjo različico, vendar pri neodzivnem vrstniku nima časovne omejitve.
  Ovijte `serve_with_lifecycle` v `tokio::time::timeout`.
- Odjemalec `Initialize` ne more doseči strežnika, ki podpira samo različico 2026-07-28.

## Obstoječi odjemalec Rust HTTP uporablja Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
v lekciji 06 pokliče `serve_with_lifecycle` z
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
prek `StreamableHttpClientTransport` (vrstice 20–27). Izpiše izbrano
revizijo iz `peer_info()` (vrstici 32 in 40). Njegov klic
`with_protocol_version(V_2026_07_28)` klica (vrstice 14–18) ne vpliva na izbiro Discover.
Ker nima nadomestne možnosti, odpove pri vseh zastarelih vrstnikih. Pri

izstopi z napako
`http_peer.py`za prazno 400, `-32600` za `AuthRequired` 401 in
za 403. Njegov preizkus delovanja preveri, da so zahteve `InsufficientScope` zahteve
, nato `server/discover`, `tools/list`, z `tools/call`, z
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, na zahtevo `_meta`, in brez
`Mcp-Session-Id`.

## T tipi odgovorov, ki upoštevajo MRTR

- **Strežnik.** `ServerHandler::call_tool` vrne `CallToolResponse`, ne pa
  `CallToolResult` (`handler/server.rs`, vrstica 639). `get_prompt` in
  `read_resource` vrneta `GetPromptResponse` in `ReadResourceResponse`
  (vrstici 511 in 553). `CallToolResponse` je `Complete`, `InputRequired`, ali
  `Task` (`model/mrtr.rs`, vrstice 105–113), in `CallToolResult` pretvori z
  `.into()` (vrstica 115). rmcp pošlje `input_required` samo vrstnikom z različico 2026-07-28
  (`handler/server.rs`, vrstice 86–113).
- **Odjemalec.** `RunningService::call_tool` odgovori `input_required` krogov
  prek vašega `ClientHandler`, do največ `DEFAULT_MRTR_MAX_ROUNDS` (10), in
  vrne končni `CallToolResult` (`service/client.rs`, vrstica 2417;
  `model/mrtr.rs`, vrstica 53). `Peer::call_tool` pošlje en krog in obravnava odgovor
  MRTR ali odgovor opravila kot nepričakovan (vrstica 1832). Neobdelani odgovor si oglejte z
  `call_tool_once` (vrstico 1583).

Strežnik iz lekcije 17 vrača samo rezultate `Complete` . Ne preizkuša
`InputRequired` ali `Task`.

## Stanje hranite zunaj obravnavalnika posamezne zahteve

Opombe ob izdaji rmcp-v3.0.0 pravijo: »RMCP ustvari nov obravnavalnik za vsako
zahtevo, zato mora biti trajno stanje shranjeno zunaj obravnavalnika.« Dokumentacija
`StreamableHttpServerConfig` dodaja, da so zahteve z različico 2026-07-28 »vedno
obravnavane brez stanja«, ne glede na nastavitev zastarelih sej
(`transport/streamable_http_server/tower.rs`, vrstice 227–230).

Strežnik iz lekcije 17 hrani košarice v `Store` (enem
`Arc<Mutex<HashMap>>`) in ga v tovarni storitve kopira v vsak obravnavalnik
(`replica_app` v
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Vsaka seja je vezana na odjemalca, ki jo je ustvaril, zato odjemalec, ki se premika
med replikami, ohrani svojo košarico, drugi odjemalci pa je ne morejo uporabljati.

## Stopnja in razširitve

Rust je na stopnji 1 na seznamu [SDK-jev](https://modelcontextprotocol.io/docs/sdk).
Stran [stopenj SDK-jev](https://modelcontextprotocol.io/community/sdk-tiers)
pravi, da SDK-ji 1. stopnje »izvajajo vse neeksperimentalne funkcije« in da
»razširitve protokola (kot sta Tasks in MCP Apps) niso obvezne za nobeno
stopnjo«. rmcp 3.12.1 vsebuje tipe za razširitev `io.modelcontextprotocol/tasks`
, vendar jih ta lekcija ne preizkuša. Na podlagi te kartice ne trdite, da Rust podpira razširitve.
iz te kartice.

## Izvedite vajo z zastarelim vrstnikom

Vaja [Rust z zastarelim vrstnikom](../solution/rust/README.md) izvede preizkuse lekcije za
zastareli vrstnik/in sodobni vrstnik z zamrznjenimi vrstniki Python. V mapi
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`zaženite
`cargo test --locked` in pričakujte 13 uspešnih preizkusov v štirih binarnih datotekah.

Preizkusi potrjujejo izmerjeno tabelo izbire in dodajajo:

- **`Discover`** vrne napako zastarelega vrstnika, potem ko pošlje samo
  `server/discover`, zato nikoli tiho ne preide na nižjo različico.
- **`Auto`** pošlje `initialize` in izbere 2025-11-25 za `-32601`,
  `-32602`, `-32000`, prazen odgovor HTTP 400 in 10 sekund tišine. Prav tako
  se zateče k `-32010` iz preizkusa. Pri strogem sodobnem vrstniku se to
  konča z `LegacyFallbackFailed` obema napakama.
- Ko `Auto` uporabi nadomestno možnost, `initialize` nima časovne omejitve, zato zagon v obeh načinih ovijte v
  `tokio::time::timeout` v obeh načinih.
- rmcp ne preverja `structuredContent` glede na `outputSchema` na
  odjemalcu, zato `try_tool` to počne.

## Zaženite preverjanje enakovrednosti

Uporabite Rust 1.100.1 in Python 3.13.17 z `mcp==2.3.0`. V razdelku
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Pričakovano:

- **Cargo:** `4 passed` (preizkusi enot) in `2 passed` (`tests/wire.rs`).
- **preizkus protokola:** `Ran 5 tests` in `OK`.
- **preizkus prepisa:** `Ran 1 test` in `OK`. Preizkus ponovi vseh devet korakov
  skupnega žičnega prepisa.

Če želite ponoviti vrstico iz tabele izbire, zaženite `lifecycle` primer z
načinom (`initialize`, `discover`, `auto`ali `auto-pinned`) in vrstnikom:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Pričakovano `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Pri
`discover`pričakujte `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` in izhodno kodo 1. Časi se razlikujejo.

Za vrstnika HTTP zaženite `http_peer.py` v enem terminalu. Izpiše
`Serving http://127.0.0.1:<port>/mcp`. V drugem terminalu podajte ta URL:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Če želite zagnati preizkus delovanja odjemalca lekcije 06, v
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Pričakovano `1 passed` iz `tests/smoke.rs`.

Ta preverjanja zajemajo odkrivanje, ovojnico posamezne zahteve in napake različic,
namige za predpomnilnik s fiksnim vrstnim redom orodij, ročico, vezano na klicatelja, prek dveh
replik ter izbiro življenjskega cikla glede na zamrznjene vrstnike. Ne zajemajo
MRTR `input_required` krogov, `subscriptions/listen`, virov ali nobene
razširitve.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->