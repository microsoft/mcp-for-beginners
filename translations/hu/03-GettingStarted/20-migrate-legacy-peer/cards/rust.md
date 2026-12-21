# Rust-migrációs útmutató

> Ez a lecke a következőre vonatkozik: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ezzel az útmutatóval egy Rust MCP-partnert a 2025-11-25-ös verzióról a
2026-07-28-as verzióra állíthatsz át a hivatalos SDK-val, `rmcp` 3.12.1. Bemutatja, hogyan
választ verziót egy kliens, milyen MRTR-t támogató válasz típusok vannak, és hol
tárolódik a szerver állapota. Nincsenek benne kiegészítő feladatok.

A forráshivatkozások a
[`rmcp-v3.12.1` címkére](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
mutatnak. Az elérési utak relatívak a következőhöz képest: `crates/rmcp/src`.

## A belépési pont kiválasztása

- **Kliens.** `ServiceExt::serve` továbbra is a régi `initialize`
  kézfogást (`service/client.rs`használja, a 746. sorban). A 2026-07-28-as verzió használatához hívd meg a következőt:
  `ClientServiceExt::serve_with_lifecycle` (a 768. sorban) a
  `ClientLifecycleMode` (749–762. sorokban). A
  [rmcp-v3.0.0 kiadási megjegyzései](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  szerint a kliensek „ezt az életciklust választják a következőkkel: `serve_with_lifecycle` és
  `ClientLifecycleMode::Discover` vagy `Auto`".
- **Szerver.** A támogatott verziókat a következőből add vissza:
  `ServerHandler::supported_protocol_versions`. Ha a lista nem tartalmaz verziót,
  a kézfogás során az rmcp elutasítja a `initialize` hívást a következővel: `-32022`
  (`service/server.rs`, `negotiate_protocol_version`a 478–505. sorokban).
  HTTP-n `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (átnevezve erről: `with_stateful_mode` a következőben:
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Hogyan választ verziót a Discover és az Auto?

Mindkét mód először a következőt küldi: `server/discover` a 1070–1190. sorokon keresztül `discover_startup`
(`service/client.rs`:):

- A kérés `_meta` minden bejegyzést sorra megnevez a `preferred_versions` értékben.
  A `ClientConfig::with_protocol_version` beli verziót itt nem használja.
- Egy `DiscoverResult`esetén az rmcp kiválasztja az első előnyben részesített verziót, amelyet a
  szerver felsorol (`select_protocol_version`a 326. sorban). Ha nincs egyezés,
  visszaadja a `NoCompatibleProtocolVersion` (értéket a 1126. sorban). Egy üres
  `preferred_versions` a következőt adja vissza: `NoPreferredProtocolVersion` (a 1083. sorban).
- esetén `-32022`az rmcp újrapróbálkozik a következő előnyben részesített verzióval, amelyet a hiba
  `data.supported` felsorol, vagy visszaadja a következőt: `NoCompatibleProtocolVersion`
  (a 1169. sorban).
- A nem `DiscoverResult`sikeres válasz, például a `{}`a következőt adja vissza:
  `ExpectedInitResult` (a 1143. sorban). Egyik mód sem vált vissza.
- Bármely más, egyeztetett JSON-RPC-hiba azt jelzi, hogy a partner régi verziójú, (a 1187. sorban),
  kivéve a `-32021` és a `-32020`értékeket, amelyek modern elutasítások
  (`is_modern_rejection_code`a 973. sorban). A transzporthibákat a rendszer visszaadja, nem
  régi verziójú partnerként kezeli.
- Streamable HTTP használatakor a `server/discover` 4xx válaszból egyeztetett
  JSON-RPC-hiba lesz. Az rmcp megtartja a szerver saját hibáját, vagy üres, illetve egyszerű szöveges törzs esetén létrehoz egyet: `-32600`
  . A 401-es és 403-as válasz továbbra is transzporthiba
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  a 412–454. sorokban).

A módok csak a következő lépésben térnek el (`service/client.rs`,
a 886–964. sorokban):

- **`Initialize`** soha nem küldi el a következőt: `server/discover`. A `initialize`
  kézfogást a `ClientConfig` verzióval hajtja végre.
- **`Discover { preferred_versions }`** a régi verziójú partner hibáját adja vissza:
  „A Discover mód nem vált vissza” (a 902. sorban). Nincs beépített időkorlátja,
  ezért tovább vár, ha a partner nem válaszol.
- **`Auto { preferred_versions, legacy_version }`** a következőt hajtja végre: `initialize` egy
  régi verziójú válasz után. Ha ez nem sikerül, visszaadja a következőt: `LegacyFallbackFailed` mindkét
  hibával (a 924–937. sorokban). Akkor is visszavált, ha a partner nem válaszol
  10 másodpercen belül (`DEFAULT_AUTO_DISCOVER_TIMEOUT`a 764. sorban), majd figyelmen kívül hagyja a
  későn érkező Discover-választ (a 939–951. sorokban). A visszaváltás `initialize` a következőt használja:
  `legacy_version` ha az `Some`, egyébként pedig a `ClientConfig` verziót
  (a 926–928. és a 941–943. sorokban).

A `ClientConfig` verzió alapértelmezett értéke `ProtocolVersion::LATEST`, amely
2026-07-28 (`model.rs`a 156–159. és a 176. sorokban). Ebben a verzióban nincs
kézfogás, ezért egy verzióhoz nem kötött `Auto` visszaváltás a következőt küldi: `initialize` a következővel:
`"protocolVersion": "2026-07-28"`. Rögzítsd a verziót ezzel:
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`a 201. sorban). A 10 másodperces időkorlát nem állítható be a következővel:
`serve_with_lifecycle` (a 862. sorban).

### A verzióválasztás mérése

A lecke befagyasztott partnereivel minden módot kipróbáltunk, a lecke `lifecycle`
példáját használva a
[Rust állapotmentes magmegoldásból](../../17-stateless-core/solution/rust/README.md).
. Az első öt sorban a `legacy_peer.py --discover-error <reply>`HTTP-s
sorokban pedig a következőt használjuk: `http_peer.py --discover-status <status>`. A dátum azt a verziót jelöli, amelyet a
visszaadott; minden más indítási `peer_info().protocol_version` hiba.
Az eredmény rögzített `Auto` verzióval és anélkül is ugyanaz volt.
`legacy_version`.

| Partner válasza | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 20 másodperc után sincs eredmény | 2025-11-25, 10 másodperc után |
| HTTP 400, üres törzs | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust 17-es szerver | `-32022` | 2026-07-28 | 2026-07-28 |

A rögzítés a hálózaton számít, nem ebben a táblázatban. Visszaváltáskor a verzióhoz nem kötött `Auto`
a következőt küldi: `initialize` a következővel: `"protocolVersion": "2026-07-28"`, a rögzített pedig a következőt küldi: `Auto`
2025-11-25-öt küld.

Mit jelent ez a kliensedre nézve:

- `Auto` visszavált minden olyan hibánál, amely réginek tűnik, beleértve a következőket is: `-32602` és
  `-32000`, illetve lassú partner esetén is. Indítás után ellenőrizd a következőt:
  `peer_info().protocol_version` , és naplózd a visszaváltást, vagy utasítsd el.
- `Auto` nem vált vissza HTTP 401-es vagy 403-as válasznál, így egy hitelesítési köztes réteg nem kényszerítheti
  a régi kézfogás használatára.
- `Discover` soha nem vált vissza, de időkorlát nélkül vár, ha a partner nem válaszol.
  Csomagold be a következőt: `serve_with_lifecycle` a következőbe: `tokio::time::timeout`.
- Egy `Initialize` kliens nem tud csatlakozni egy kizárólag 2026-07-28-as verziót támogató szerverhez.

## A meglévő Rust HTTP-kliens Discover módot használ

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
a 06. leckében meghívja a következőt: `serve_with_lifecycle` a következővel:
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
a következőn keresztül: `StreamableHttpClientTransport` (a 20–27. sorokban). Kiírja a kiválasztott
verziót a következőből: `peer_info()` (a 32. és 40. sorban). A
`with_protocol_version(V_2026_07_28)` hívása (a 14–18. sorokban) nincs hatással a Discover általi verzióválasztásra.
Mivel nincs visszaváltás, minden régi verziójú partnerrel szemben meghiúsul. A következővel szemben:

, a következővel lép ki:
`http_peer.py`egy üres 400-as válasznál, `-32600` a következővel: `AuthRequired` 401-es, és
a következővel: `InsufficientScope` 403-as válasznál. A füstteszt ellenőrzi, hogy a
kérések `server/discover`, `tools/list`értéke, majd `tools/call`értéke,
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`kérésenkénti `_meta`értéke és hiánya a következőnek:
`Mcp-Session-Id`.

## MRTR-t támogató válasz típusok

- **Szerver.** `ServerHandler::call_tool` értéket ad vissza, `CallToolResponse`nem a következőt:
  `CallToolResult` (`handler/server.rs`a 639. sorban). `get_prompt` és
  `read_resource` értéket adnak vissza `GetPromptResponse` és `ReadResourceResponse`
  (az 511. és 553. sorban). `CallToolResponse` értéke `Complete`, `InputRequired`, vagy
  `Task` (`model/mrtr.rs`a 105–113. sorokban), és `CallToolResult` a következővel konvertál:
  `.into()` (a 115. sorban). Az rmcp a következőt csak `input_required` 2026-07-28-as partnereknek küldi el
  (`handler/server.rs`a 86–113. sorokban).
- **Kliens.** `RunningService::call_tool` fordulót válaszol meg `input_required` a saját
  segítségével, legfeljebb `ClientHandler`darabot, és `DEFAULT_MRTR_MAX_ROUNDS` (10)egy végső
  értéket ad vissza `CallToolResult` (`service/client.rs`a 2417. sorban;
  `model/mrtr.rs`az 53. sorban). `Peer::call_tool` egy fordulót küld, és az
  MRTR- vagy task-választ váratlanként kezeli (az 1832. sorban). A nyers válasz megtekintéséhez használd a következőt:
  `call_tool_once` (az 1583. sorban).

A 17. lecke szervere csak `Complete` eredményeket ad vissza. Nem teszteli a következőket:
`InputRequired` vagy `Task`.

## Az állapotot a kéréskezelőn kívül tárold

Az rmcp-v3.0.0 kiadási megjegyzései szerint: „Az RMCP minden
kéréshez új kezelőt hoz létre, ezért a tartós állapotot a kezelőn kívül kell tárolni.” A
`StreamableHttpServerConfig` dokumentáció hozzáteszi, hogy a 2026-07-28-as kéréseket „mindig
állapotmentesen szolgálja ki”, a régi munkamenet-beállítástól függetlenül
(`transport/streamable_http_server/tower.rs`a 227–230. sorokban).

A 17. lecke szervere egy `Store` (tárolja a kosarait, egy
`Arc<Mutex<HashMap>>`) majd minden kezelőbe annak egy példányát másolja a szolgáltatásgyárban
(`replica_app` a következőben:
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Minden kezelő ahhoz a hívóhoz kötődik, aki létrehozta, így ha egy kliens másik
replikára kerül, a kosara vele marad, és más hívók nem férhetnek hozzá.

## Szintek és bővítmények

A Rust Tier 1 besorolású az [SDK-listán](https://modelcontextprotocol.io/docs/sdk).
A [SDK-szintek oldala](https://modelcontextprotocol.io/community/sdk-tiers)
szerint a Tier 1 SDK-k „minden nem kísérleti funkciót megvalósítanak”, továbbá
„a protokollbővítmények, (például a Tasks és az MCP Apps,) nem követelmények egyik
szint esetében sem”. Az rmcp 3.12.1 tartalmaz típusokat a `io.modelcontextprotocol/tasks`
bővítményhez, de ez a lecke nem teszteli őket. Ebből az útmutatóból ne következtess a Rust bővítménytámogatására.
a bővítmény támogatására.

## Futtasd a régi partnerrel végzett gyakorlatot

A [Rust régi partnerrel végzett gyakorlata](../solution/rust/README.md) a lecke
régi partnerrel és/modern partnerrel végzett tesztjeit futtatja a befagyasztott Python-partnerekkel. A következőből:
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`, futtasd a
`cargo test --locked` parancsot, és négy binárisban összesen 13 sikeres tesztet várj.

A tesztek megerősítik a mért verzióválasztási táblázat eredményeit, továbbá ezt is ellenőrzik:

- **`Discover`** a régi verziójú partner hibáját adja vissza, miután csak a következőt küldte el:
  `server/discover`, így soha nem vált vissza észrevétlenül.
- **`Auto`** küldi `initialize` és a 2025-11-25-ös verziót választja a `-32601`,
  `-32602`, `-32000`, egy üres HTTP 400-as válasz és 10 másodpercnyi csend esetén. Emellett
  visszaáll erre: `-32010` a próbából. Egy szigorú, modern partnerrel szemben ez
  azzal végződik `LegacyFallbackFailed` hogy mindkét hiba jelentkezik.
- Miután `Auto` visszaáll, `initialize` nincs időkorlátja, ezért az indítást csomagold be
  `tokio::time::timeout` mindkét módban.
- az rmcp nem ellenőrzi `structuredContent` ellen `outputSchema` az
  kliensen, ezért a gyakorlat `try_tool` ellenőrzi.

## Futtasd a paritásellenőrzést

Használd a Rust 1.100.1-et és a Python 3.13.17-et a következővel: `mcp==2.3.0`.
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Elvárt eredmény:

- **Cargo:** `4 passed` (egységtesztek) és `2 passed` (`tests/wire.rs`).
- **protokollteszt:** `Ran 5 tests` és `OK`.
- **átiratteszt:** `Ran 1 test` és `OK`. A teszt mind a kilenc lépést újrajátssza
  a közös protokoll-átiratból.

A kiválasztási táblázat egy sorának reprodukálásához futtasd a `lifecycle` példát egy
módban (`initialize`, `discover`, `auto`, vagy `auto-pinned`) és egy partnerrel:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Elvárt eredmény `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`.
`discover`esetén az elvárt eredmény `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` és az 1-es kilépési kód. Az időzítések változhatnak.

HTTP-partner esetén indítsd el a `http_peer.py` egyik terminálban. Kiírja a
`Serving http://127.0.0.1:<port>/mcp`. A második terminálban add meg ezt az URL-t:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

A 06. lecke kliensének gyorsellenőrzéséhez innen:
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Elvárt eredmény `1 passed` a `tests/smoke.rs`.

Ezek az ellenőrzések lefedik a felderítést, a kérésenkénti burkolatot és a verzióhibákat,
a rögzített eszközsorrendű gyorsítótár-útmutatásokat, a hívóhoz kötött fogantyút két
replikán keresztül, valamint az életciklus kiválasztását befagyasztott partnerekkel szemben. Nem fedik le
MRTR `input_required` fordulót, `subscriptions/listen`, erőforrásokat vagy bármilyen
bővítményt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->