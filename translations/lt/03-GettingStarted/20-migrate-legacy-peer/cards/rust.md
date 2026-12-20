# Rust migracijos atmintinė

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite šią atmintinę, kad perkeltumėte Rust MCP mazgą iš 2025-11-25 versijos į
2026-07-28 versiją naudodami oficialų SDK, `rmcp` 3.12.1. Joje aptariama, kaip klientas
pasirenka versiją, MRTR atpažįstančius atsakymų tipus ir kur saugoma serverio būsena.
Joje nėra plėtinių pratimų.

Šaltinių nuorodos veda į
[`rmcp-v3.12.1` žymą](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Keliai nurodyti santykinai su `crates/rmcp/src`.

## Pasirinkite pradinį tašką

- **Klientas.** `ServiceExt::serve` vis dar vykdo senąjį `initialize`
  pasisveikinimo procesą (`service/client.rs`746 eilutėje). Norėdami naudoti 2026-07-28 versiją, iškvieskite
  `ClientServiceExt::serve_with_lifecycle` (768 eilutėje) su
  `ClientLifecycleMode` (749–762 eilutėse).
  [rmcp-v3.0.0 leidimo pastabose](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  teigiama, kad klientai „į šį gyvavimo ciklą įsitraukia naudodami `serve_with_lifecycle` ir
  `ClientLifecycleMode::Discover` arba `Auto`".
- **Serveris.** Grąžinkite palaikomas versijas iš
  `ServerHandler::supported_protocol_versions`Jei sąraše nėra versijos
  atlikdamas pasisveikinimą, rmcp atmeta `initialize` su `-32022`
  (`service/server.rs`, `negotiate_protocol_version`478–505 eilutėse). Naudodami
  HTTP, naudokite `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (pervadintą iš `with_stateful_mode` esančio
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Kaip Discover ir Auto pasirenka versiją

Abu režimai pirmiausia siunčia `server/discover` per `discover_startup`
(`service/client.rs`1070–1190 eilutėse):

- Užklausos `_meta` nurodo kiekvieną `preferred_versions` elementą paeiliui.
  Versija iš `ClientConfig::with_protocol_version` čia nenaudojama.
- Jei naudojamas `DiscoverResult`rmcp parenka pirmąją pageidaujamą versiją, kurią
  nurodo serveris (`select_protocol_version`326 eilutėje). Jei nėra atitikmenų, jis
  grąžina `NoCompatibleProtocolVersion` (1126 eilutėje). Tuščias
  `preferred_versions` grąžina `NoPreferredProtocolVersion` (1083 eilutėje).
- Naudojant `-32022`rmcp bando kitą pageidaujamą versiją, kurią
  `data.supported` nurodo klaida, arba grąžina `NoCompatibleProtocolVersion`
  (1169 eilutėje).
- Sėkmingas atsakymas, kuris nėra `DiscoverResult`pavyzdžiui, `{}`grąžina
  `ExpectedInitResult` (1143 eilutėje). Nė vienas režimas nepereina prie atsarginio varianto.
- Bet kuri kita susieta JSON-RPC klaida reiškia, kad mazgas yra senasis (1187 eilutėje),
  išskyrus `-32021` ir `-32020`, kurios yra šiuolaikiniai atmetimo atsakymai
  (`is_modern_rejection_code`973 eilutėje). Transporto klaidos grąžinamos, o ne
  laikomos senojo mazgo požymiu.
- Naudojant Streamable HTTP, 4xx atsakymas į `server/discover` tampa susieta
  JSON-RPC klaida. rmcp palieka paties serverio klaidą arba sukuria `-32600`
  tuščiam arba paprastam tekstiniam turiniui. 401 ir 403 lieka transporto klaidomis
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  412–454 eilutėse).

Režimai skiriasi tik tuo, kas vyksta toliau (`service/client.rs`,
886–964 eilutėse):

- **`Initialize`** niekada nesiunčia `server/discover`. Jis vykdo `initialize`
  pasisveikinimą su `ClientConfig` versija.
- **`Discover { preferred_versions }`** grąžina senojo mazgo klaidą:
  „Discover režimas nepereina prie atsarginio varianto“ (902 eilutėje). Jame nėra integruoto skirtojo laiko limito,
  todėl jis toliau laukia, jei mazgas tyli.
- **`Auto { preferred_versions, legacy_version }`** vykdomas `initialize` po senojo mazgo atsakymo. Jei tai nepavyksta, grąžinama
  su abiem `LegacyFallbackFailed` klaidomis
  924–937 eilutėse (. Jis taip pat pereina prie atsarginio varianto, jei mazgas neatsako per)10 sekundžių
  , (`DEFAULT_AUTO_DISCOVER_TIMEOUT`764 eilutėje), o vėliau ignoruoja
  pavėluotą Discover atsakymą (939–951 eilutėse). Atsarginiam variantui `initialize` naudojama
  `legacy_version` , jei ji yra `Some`, kitu atveju – `ClientConfig` versija
  (926–928 ir 941–943 eilutėse).

Numatytoji `ClientConfig` versija yra `ProtocolVersion::LATEST`, tai yra
2026-07-28 (`model.rs`156–159 ir 176 eilutėse). Toje versijoje nėra
pasisveikinimo proceso, todėl atsarginė užklausa be prisegtos versijos siunčia `Auto` su `initialize` versija.
`"protocolVersion": "2026-07-28"`Prisekite ją naudodami
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`201 eilutėje). 10 sekundžių skirtasis laiko limitas nekonfigūruojamas per
`serve_with_lifecycle` (862 eilutėje).

### Atrankos matavimai

Išbandėme kiekvieną režimą su užšaldytais pamokos mazgais, naudodami `lifecycle`
pavyzdį iš
[Rust būsenos neturinčio branduolio sprendimo](../../17-stateless-core/solution/rust/README.md).
Pirmose penkiose eilutėse naudojamas `legacy_peer.py --discover-error <reply>`. HTTP
eilutėse naudojamas `http_peer.py --discover-status <status>`. Data nurodo versiją, apie kurią
pranešta; visa kita – paleisties `peer_info().protocol_version` klaida.
pateikė tą patį rezultatą ir su prisegta versija, ir be jos `Auto` Vertinamo mazgo atsakymas
`legacy_version`.

| Nėra rezultato po 20 s | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 2025-11-25 po 10 s | HTTP 400, tuščias turinys |
| HTTP 401 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 403 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| Rust 17 serveris | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Versijos prisegimas turi įtakos perdavimui, bet ne šiai lentelei. Pereinant prie atsarginio varianto, neprisegta versija | `-32022` | 2026-07-28 | 2026-07-28 |

siunčia `Auto`
su `initialize` versija, o prisegta versija `"protocolVersion": "2026-07-28"`siunčia 2025-11-25 versiją. `Auto`
Ką tai reiškia jūsų klientui:

pereina prie senesnės versijos dėl bet kokios klaidos, panašios į senojo mazgo klaidą, įskaitant

- `Auto` ir `-32602` , taip pat jei mazgas lėtas. Paleidę patikrinkite
  `-32000`ir užregistruokite arba atmeskite perėjimą prie senesnės versijos.
  `peer_info().protocol_version` nepereina prie senesnės versijos gavęs HTTP 401 arba 403, todėl autentifikavimo tarpinis serveris negali priversti jo
- `Auto` naudoti senojo pasisveikinimo proceso.
  niekada nepereina prie senesnės versijos, bet nebaigia laukti, jei mazgas tyli.
- `Discover` Apgaubkite
  naudodami `serve_with_lifecycle` . `tokio::time::timeout`.
- Klientas `Initialize` negali pasiekti serverio, palaikančio tik 2026-07-28 versiją.

## Esamas Rust HTTP klientas naudoja Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
pamokoje 06 iškviečia `serve_with_lifecycle` su
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
per `StreamableHttpClientTransport` (20–27 eilutėse). Jis išveda pasirinktą
versiją iš `peer_info()` (32 ir 40 eilutėse). Jo
`with_protocol_version(V_2026_07_28)` iškvietimas (14–18 eilutėse) neturi įtakos
Discover atrankai.

Kadangi jame nėra atsarginio varianto, jis neveikia su jokiu senuoju mazgu. Su
`http_peer.py`jis baigiamas kodu `-32600` tuščio 400 atsakymo atveju, `AuthRequired` kodu gavus
401, ir `InsufficientScope` kodu gavus 403. Jo paprastumo testas patikrina, ar
užklausos yra `server/discover`, `tools/list`, tada `tools/call`, su
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, kiekvienos užklausos atskiru `_meta`ir be
`Mcp-Session-Id`.

## MRTR atpažįstantys atsakymų tipai

- **Serveris.** `ServerHandler::call_tool` grąžina `CallToolResponse`, o ne
  `CallToolResult` (`handler/server.rs`639 eilutėje). `get_prompt` ir
  `read_resource` grąžina `GetPromptResponse` ir `ReadResourceResponse`
  (511 ir 553 eilutėse). `CallToolResponse` yra `Complete`, `InputRequired`, arba
  `Task` (`model/mrtr.rs`105–113 eilutėse), o `CallToolResult` konvertuoja naudodamas
  `.into()` (115 eilutėje). rmcp siunčia `input_required` tik 2026-07-28 versiją naudojantiems mazgams
  (`handler/server.rs`86–113 eilutėse).
- **Klientas.** `RunningService::call_tool` atsako per `input_required` etapus
  naudodamas jūsų `ClientHandler`, daugiausia `DEFAULT_MRTR_MAX_ROUNDS` (10), ir
  grąžina galutinį `CallToolResult` (`service/client.rs`2417 eilutėje;
  `model/mrtr.rs`53 eilutėje). `Peer::call_tool` atlieka vieną etapą ir laiko
  MRTR arba užduoties atsakymą netikėtu (1832 eilutėje). Neapdorotam atsakymui peržiūrėti naudokite
  `call_tool_once` (1583 eilutėje).

Pamokos 17 serveris grąžina tik `Complete` rezultatus. Jis netikrina
`InputRequired` arba `Task`.

## Laikykite būseną už kiekvienos užklausos apdorojimo funkcijos ribų

rmcp-v3.0.0 leidimo pastabose teigiama: „RMCP kiekvienai
užklausai sukuria naują apdorojimo objektą, todėl nuolatinė būsena turi būti laikoma už jo ribų.“
`StreamableHttpServerConfig` dokumentacijoje taip pat nurodoma, kad 2026-07-28 versijos užklausos „visada
apdorojamos be būsenos“, nepriklausomai nuo senojo seanso nustatymo
(`transport/streamable_http_server/tower.rs`227–230 eilutėse).

Pamokos 17 serveris krepšelius laiko `Store` (o
`Arc<Mutex<HashMap>>`) ir nukopijuoja jį į kiekvieną apdorojimo objektą paslaugos gamyklos funkcijoje
(`replica_app` naudodamas
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Kiekviena rankena susieta su ją sukūrusiu skambintoju, todėl klientas, pereinantis
tarp replikų, išsaugo savo krepšelį, o kiti skambintojai negali juo naudotis.

## Lygiai ir plėtiniai

Rust SDK sąraše priskirtas 1 lygiui [SDK sąrašas](https://modelcontextprotocol.io/docs/sdk).
SDK lygių puslapyje [teigiama, kad 1 lygio SDK „įgyvendina visas neeksperimentines funkcijas“ ir kad](https://modelcontextprotocol.io/community/sdk-tiers)
„protokolo plėtiniai
tokie kaip Tasks ir MCP Apps, (nėra privalomi jokiam) lygiui“. rmcp 3.12.1 turi
plėtinio tipus, tačiau ši pamoka jų netikrina. Remdamiesi šia atmintine neteikite teiginių apie Rust plėtinių `io.modelcontextprotocol/tasks`
palaikymą.
Atlikite senojo mazgo pratimą

## Šiame

Rust senojo mazgo pratime [vykdomi pamokos](../solution/rust/README.md) senojo mazgo
ir šiuolaikinio mazgo testai su užšaldytais Python mazgais. Paleiskite/ir vykdykite
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`; tikėkitės 13 sėkmingų testų keturiuose dvejetainiuose failuose.
`cargo test --locked` Testai patvirtina išmatuotus atrankos lentelės rezultatus ir papildo juos šiuo teiginiu:

grąžina senojo mazgo klaidą, išsiuntęs tik

- **`Discover`** , todėl tyliai niekada nepereina prie senesnės versijos.
  `server/discover`grąžina senojo mazgo klaidą, išsiuntęs tik
- **`Auto`** siunčia `initialize` ir pasirenka 2025-11-25 kaip `-32601`,
  `-32602`, `-32000`, tuščią HTTP 400 atsakymą ir 10 sekundžių tylos. Taip pat
  grįžta prie `-32010` iš zondo. Griežto šiuolaikinio lygiaverčio mazgo atveju tai
  baigiasi `LegacyFallbackFailed` abiem klaidomis.
- Po `Auto` atsarginio pasirinkimo, `initialize` neturi skirtojo laiko pabaigos, todėl paleidimą apgaubkite
  `tokio::time::timeout` abiem režimais.
- rmcp netikrina `structuredContent` pagal `outputSchema` kliento pusėje
  , todėl šio pratimo `try_tool` patikrina.

## Paleiskite lygiavertiškumo patikrą

Naudokite Rust 1.100.1 ir Python 3.13.17 su `mcp==2.3.0`. Iš
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Tikėtina:

- **Cargo:** `4 passed` (vienetų testai) ir `2 passed` (`tests/wire.rs`).
- **Protokolo testas:** `Ran 5 tests` ir `OK`.
- **Transkripto testas:** `Ran 1 test` ir `OK`. Testas pakartoja visus devynis žingsnius
  bendrojo laidinio ryšio transkripto.

Norėdami atkurti pasirinkimo lentelės eilutę, paleiskite `lifecycle` pavyzdį su
režimu (`initialize`, `discover`, `auto`, arba `auto-pinned`) ir lygiaverčiu mazgu:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Tikėtina `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Naudojant
`discover`, tikėkitės `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` ir išėjimo kodo 1. Trukmė gali skirtis.

HTTP lygiaverčiam mazgui paleiskite `http_peer.py` viename terminale. Jis išveda
`Serving http://127.0.0.1:<port>/mcp`. Antrame terminale nurodykite šį URL:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Norėdami paleisti 06 pamokos kliento greitąjį testą, iš
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Tikėtina `1 passed` iš `tests/smoke.rs`.

Šie patikrinimai apima aptikimą, kiekvienos užklausos apvalkalą ir versijų klaidas,
talpyklos užuominas su fiksuota įrankių tvarka, iškvietėją susiejančią nuorodą per dvi
kopijas ir gyvavimo ciklo parinkimą su fiksuotais lygiaverčiais mazgais. Jie neapima
MRTR `input_required` raundų, `subscriptions/listen`, išteklių ar bet kokio
plėtinio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->