# Rusti migratsioonikaart

> See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasuta seda kaarti, et viia Rusti MCP-partner versioonilt 2025-11-25 üle versioonile
2026-07-28 ametliku SDK-ga, `rmcp` 3.12.1. See käsitleb, kuidas klient
versiooni valib, MRTR-teadlikke vastusetüüpe ja seda, kus serveri olek
asub. Laienduste harjutusi pole.

Lähteviited osutavad
[`rmcp-v3.12.1` sildile](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Teed on suhtelised asukoha `crates/rmcp/src`.

## Vali sisenemispunkt

- **Klient.** `ServiceExt::serve` kasutab endiselt vana `initialize`
  käepigistust (`service/client.rs`, rida 746). 2026-07-28 kasutamiseks kutsu
  `ClientServiceExt::serve_with_lifecycle` (rida 768) koos
  `ClientLifecycleMode` (read 749–762).
  [rmcp-v3.0.0 väljalaskemärkmed](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  ütlevad, et kliendid „lubavad selle elutsükli kasutamise selgesõnaliselt sisse järgmistega `serve_with_lifecycle` ja
  `ClientLifecycleMode::Discover` või `Auto`".
- **Server.** tagasta toetatud versioonid funktsioonist
  `ServerHandler::supported_protocol_versions`. Kui loendis pole versiooni
  käepigistusega, lükkab rmcp selle tagasi `initialize` koos `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, read 478–505).
  HTTP korral kasuta `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (ümber nimetatud nimest `with_stateful_mode` asukohas
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Kuidas Discover ja Auto versiooni valivad

Mõlemad režiimid saadavad kõigepealt `server/discover` funktsiooni kaudu `discover_startup`
(`service/client.rs`, read 1070–1190):

- Päringu `_meta` nimetab kordamööda iga kirje järgmisest loendist: `preferred_versions` .
  Versiooni väärtust `ClientConfig::with_protocol_version` siin ei kasutata.
- Režiimis `DiscoverResult`valib rmcp esimese eelistatud versiooni, mis
  serveri loendis on (`select_protocol_version`, rida 326). Kui ükski ei sobi, tagastab see
  vea `NoCompatibleProtocolVersion` (rida 1126). Tühi
  `preferred_versions` tagastab `NoPreferredProtocolVersion` (rea 1083).
- Režiimis `-32022`proovib rmcp uuesti järgmise eelistatud versiooniga, mis on vea
  `data.supported` loendis, või tagastab `NoCompatibleProtocolVersion`
  (rea 1169).
- Edukas vastus, mis pole `DiscoverResult`(näiteks `{}`), tagastab
  `ExpectedInitResult` (rea 1143). Kumbki režiim ei kasuta tagavarakäitumist.
- Kõik muud seotud JSON-RPC vead märgivad partneri vanaks (rida 1187),
  välja arvatud `-32021` ja `-32020`, mis on uue protokolli tagasilükkamised
  (`is_modern_rejection_code`, rida 973). Transpordivead tagastatakse, neid ei
  käsitleta vana protokollina.
- Streamable HTTP korral muutub 4xx-vastus päringule `server/discover` seotud JSON-RPC veaks. rmcp jätab alles serveri enda vea või loob tühja või lihttekstilise sisu korral
  vea. 401 ja 403 jäävad transpordivigadeks `-32600`
  read 412–454
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  Režiimid erinevad ainult selle poolest, mis edasi juhtub).

read 886–964 (`service/client.rs`,
ei saada kunagi):

- **`Initialize`** . See kasutab `server/discover`käepigistust koos `initialize`
  versiooniga. `ClientConfig` tagastab vana protokolliga partneri vea:
- **`Discover { preferred_versions }`** „Discover-režiim ei kasuta tagavarakäitumist“
  rida 902 (. Sellel pole sisseehitatud ajalõppu,)seega jääb see vaikiva partneri korral vastust ootama.
  käivitab
- **`Auto { preferred_versions, legacy_version }`** pärast vana protokolli vastust. Kui see nurjub, tagastab see mõlemad `initialize` vead
  read 924–937 `LegacyFallbackFailed` . Samuti kasutab see tagavarakäitumist, kui partner ei vasta
  10 sekundi jooksul (, rida 764), ja eirab seejärel
  hilinenud Discover-vastust (`DEFAULT_AUTO_DISCOVER_TIMEOUT`read 939–951). Tagavarakäitumine
  kasutab (kui see on), muul juhul `initialize` versiooni
  `legacy_version` read 926–928 ja 941–943 `Some`Versiooni `ClientConfig` vaikeväärtus on
  (, mis on).

, read 156–159 ja 176 `ClientConfig` . Sellel versioonil pole `ProtocolVersion::LATEST`käepigistust, seega saadab versiooni kinnitamata
2026-07-28 (`model.rs`tagavarakäitumine)koos
ga. Kinnita versioon funktsiooniga `Auto` , rida 201 `initialize` . 10-sekundilist ajalõppu ei saa seadistada funktsiooni kaudu
`"protocolVersion": "2026-07-28"`rida 862
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`Mõõdetud valik)Käivitasime iga režiimi õppetunni fikseeritud partnerite vastu, kasutades
`serve_with_lifecycle` (näidet).

### Rusti olekuta tuuma lahendusest

Esimeses viies reas kasutatakse `lifecycle`
. HTTP
[ridades kasutatakse](../../17-stateless-core/solution/rust/README.md).
. Kuupäev tähistab versiooni, millest partner `legacy_peer.py --discover-error <reply>`teatas; muu väärtus on käivitamisel saadud
viga. `http_peer.py --discover-status <status>`andis sama tulemuse nii versiooniga kui ka ilma kinnitatud
Partneri vastus `peer_info().protocol_version` 20 sekundi jooksul vastust ei tulnud
2025-11-25 pärast 10 sekundit `Auto` HTTP 400, tühi sisu
`legacy_version`.

| HTTP 401 | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | HTTP 403 | Rusti server 17 |
| Versiooni kinnitamine mõjutab juhtme kaudu saadetavat päringut, mitte seda tabelit. Tagavarakäitumisel saadab kinnitamata versioon | 2025-11-25 | `-32600` | 2025-11-25 |
| koos | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| ga, kinnitatud versioon aga | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| saadab 2025-11-25. | `-32022` | 2026-07-28 | 2026-07-28 |

Mida see sinu kliendi jaoks tähendab: `Auto`
kasutab madalamat versiooni mis tahes vana protokolli moodi vea korral, sealhulgas `initialize` ja `"protocolVersion": "2026-07-28"`korral, ning aeglase partneri puhul. Pärast käivitamist kontrolli `Auto`
ja logi või keela versioonile üleminek vanemale versioonile.

ei kasuta HTTP 401 või 403 korral madalamat versiooni, seega ei saa autentimise ees olev teenus seda

- `Auto` vanale käepigistusele suunata. `-32602` ei kasuta kunagi madalamat versiooni, kuid ei lõpeta vaikiva partneri korral ootamist ajalõpu tõttu.
  `-32000`Mähi
  `peer_info().protocol_version` sisse
- `Auto` Klient ei saa ühendust ainult 2026-07-28 toetava serveriga.
  Olemasolev Rusti HTTP-klient kasutab Discoverit
- `Discover` õppetunni 06 sees kutsub
  funktsiooni koos `serve_with_lifecycle` ga `tokio::time::timeout`.
- ridadel 20–27 `Initialize` . See väljastab valitud

## versiooni

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
funktsioonist `serve_with_lifecycle` ridadel 32 ja 40
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
. Selle `StreamableHttpClientTransport` (kutse)ridadel 14–18
ei mõjuta Discoveri valikut. `peer_info()` (Kuna sellel pole tagavarakäitumist, nurjub see iga vana protokolliga partneri puhul. Partneri)korral lõpetab see töö tühja 400-vastuse korral veaga
`with_protocol_version(V_2026_07_28)` , 401 korral veaga (ning 403 korral veaga) . Selle suitsutest kontrollib, et
päringud on

, seejärel
`http_peer.py`, koos `-32600` ga, iga päringu kohta `AuthRequired` ning et
puudub `InsufficientScope` MRTR-teadlikud vastusetüübid
Server `server/discover`, `tools/list`tagastab `tools/call`vastuse, mitte
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`rea 639 `_meta`ja
`Mcp-Session-Id`.

## tagastavad

- **read 511 ja 553.** `ServerHandler::call_tool` on `CallToolResponse`, või
  `CallToolResult` (`handler/server.rs`read 105–113). `get_prompt` ja
  `read_resource` teisendab funktsiooniga `GetPromptResponse` rida 115 `ReadResourceResponse`
  (. rmcp saadab). `CallToolResponse` neid ainult 2026-07-28 partneritele `Complete`, `InputRequired`, read 86–113
  `Task` (`model/mrtr.rs`Klient)vastab `CallToolResult` vooru jooksul
  `.into()` (sinu)kaudu, kuni `input_required` ni, ja
  (`handler/server.rs`tagastab lõpliku).
- **rida 2417;.** `RunningService::call_tool` , rida 53 `input_required` saadab ühe vooru ja käsitleb
  MRTR-i või ülesande vastust ootamatuna `ClientHandler`rida 1832 `DEFAULT_MRTR_MAX_ROUNDS` (10). Toorvastuse uurimiseks kasuta
  rida 1583 `CallToolResult` (`service/client.rs`Õppetunni 17 server tagastab
  `model/mrtr.rs`ainult tulemusi. See ei hõlma). `Peer::call_tool` ega
  Hoia olekut väljaspool päringupõhist käsitlejat (rmcp-v3.0.0 väljalaskemärkmed ütlevad: „RMCP loob iga)päringu jaoks uue käsitleja, seega peab püsiv olek asuma väljaspool käsitlejat.“
  `call_tool_once` (Lisaks märgib).

dokumentatsioon, et 2026-07-28 päringuid „teenindatakse alati olekuta“ `Complete` olenemata vana protokolli seansi seadistusest
`InputRequired` , read 227–230 `Task`.

## Õppetunni 17 server hoiab oma korve

sises
ja kloonib selle teenuse tehases iga käsitleja jaoks
`StreamableHttpServerConfig` asukohas
Iga käepide on seotud selle loonud helistajaga, nii et replikaid vahetav klient säilitab oma korvi ja teised helistajad ei saa seda kasutada.
(`transport/streamable_http_server/tower.rs`Tasemed ja laiendused).

Rust on SDK loendis 1. tasemel `Store` (SDK loend
`Arc<Mutex<HashMap>>`) SDK tasemete leht
(`replica_app` ütleb, et 1. taseme SDK-d „rakendavad kõiki eksperimentaalseid funktsioone“ ning et
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

„protokollilaiendused
nagu Tasks ja MCP Apps

## pole ühegi

taseme jaoks nõutavad“. rmcp 3.12.1 sisaldab selle [laienduse tüüpe, kuid see õppetund neid ei testi. Ära väida selle kaardi põhjal, et Rusti laiendused](https://modelcontextprotocol.io/docs/sdk).
on toetatud. [Käivita vana partneri harjutus](https://modelcontextprotocol.io/community/sdk-tiers)
Rusti vana partneri harjutus
käivitab õppetunni (vana partneri) ja kaasaegse partneri testid fikseeritud Pythoni partnerite vastu. Käivita
kaustast `io.modelcontextprotocol/tasks`
ja oota neljas binaarfailis kokku 13 edukalt läbitud testi.
Testid kinnitavad mõõdetud valikutabelit ja lisavad, et:

## tagastab vana protokolliga partneri vea pärast ainult

saatmist, seega ei lülitu see märkamatult vanemale versioonile. [Vigane placeholder](../solution/rust/README.md) Vigane placeholder
Vigane placeholder/Vigane placeholder
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`Vigane placeholder
`cargo test --locked` Vigane placeholder

Vigane placeholder

- **`Discover`** Vigane placeholder
  `server/discover`Vigane placeholder
- **`Auto`** saadab `initialize` ja valib kuupäeva 2025-11-25 `-32601`,
  `-32602`, `-32000`, tühja HTTP 400 vastuse ja 10 sekundit vaikust. Samuti
  kasutab varuvariandina `-32010` sondist. Range tänapäevase partneri korral
  lõpeb `LegacyFallbackFailed` mõlema veaga.
- Pärast seda, kui `Auto` kasutab varuvarianti, `initialize` puudub ajalõpp, seega käivitage see
  `tokio::time::timeout` mõlemas režiimis.
- rmcp ei valideeri `structuredContent` vastavust `outputSchema` kliendil, seega harjutuse
  kliendi puhul seda `try_tool` teeb.

## Käivitage pariteedikontroll

Kasutage Rusti versiooni 1.100.1 ja Pythoni versiooni 3.13.17 koos `mcp==2.3.0`. Käivitage
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Oodatav tulemus:

- **Cargo:** `4 passed` (ühikutestid) ja `2 passed` (`tests/wire.rs`).
- **protokollitest:** `Ran 5 tests` ja `OK`.
- **transkripti test:** `Ran 1 test` ja `OK`. Test taasesitab kõik üheksa sammu
  ühisest juhtmeta edastuse transkriptist.

Valikutabeli rea taasesitamiseks käivitage `lifecycle` näide režiimiga
režiim (`initialize`, `discover`, `auto`või `auto-pinned`) ja partneriga:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Oodatav tulemus `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Kui
`discover`, eeldage `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` ja väljumiskoodi 1. Ajad võivad erineda.

HTTP-partneri puhul käivitage `http_peer.py` ühes terminalis. See kuvab
`Serving http://127.0.0.1:<port>/mcp`. Teises terminalis edastage see URL:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Õppetüki 06 kliendi suitsutesti käivitamiseks minge kataloogist
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Oodatav tulemus `1 passed` päringust `tests/smoke.rs`.

Need kontrollid hõlmavad avastamist, päringuümbrist ja versioonivigu,
vahemäluvihjeid kindla tööriistajärjestusega, helistajaga seotud käepidet kahe
koopia puhul ning elutsükli valikut külmutatud partnerite korral. Need ei hõlma
MRTR `input_required` voorusid, `subscriptions/listen`ressursse ega ühtegi
laiendust.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->