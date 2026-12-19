# Kadi ya uhamishaji wa Rust

> Somo hili linalenga [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia kadi hii kuhamisha mshiriki wa Rust MCP kutoka toleo la 2025-11-25 hadi
2026-07-28 kwa kutumia SDK rasmi, `rmcp` 3.12.1. Inashughulikia jinsi mteja
anavyochagua toleo, aina za majibu zinazotambua MRTR, na mahali hali ya seva
inapohifadhiwa. Haina mazoezi ya viendelezi.

Viungo vya chanzo vinaelekeza kwenye
[`rmcp-v3.12.1` lebo](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Njia zinahusiana na `crates/rmcp/src`.

## Chagua sehemu ya kuanzia

- **Mteja.** `ServiceExt::serve` bado hutumia `initialize`
  mchakato wa kuanzisha muunganisho (`service/client.rs`, mstari wa 746). Ili kutumia 2026-07-28, ita
  `ClientServiceExt::serve_with_lifecycle` (mstari wa 768) pamoja na
  `ClientLifecycleMode` (mistari ya 749–762).
  [maelezo ya toleo la rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  yanasema kuwa wateja "huchagua kutumia mzunguko huu wa maisha kwa `serve_with_lifecycle` na
  `ClientLifecycleMode::Discover` au `Auto`".
- **Seva.** Rudisha matoleo unayotumia kutoka
  `ServerHandler::supported_protocol_versions`. Ikiwa orodha haina toleo
  wakati wa kuanzisha muunganisho, rmcp hukataa `initialize` kwa `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, mistari ya 478–505). Kwa
  HTTP, tumia `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (iliyobadilishwa jina kutoka `with_stateful_mode` katika
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Jinsi Discover na Auto huchagua toleo

Njia zote mbili hutuma `server/discover` kwanza, kupitia `discover_startup`
(`service/client.rs`, mistari ya 1070–1190):

- ya ombi `_meta` hutaja kila ingizo la `preferred_versions` moja baada ya jingine.
  Toleo lililo katika `ClientConfig::with_protocol_version` halitumiki hapa.
- Katika `DiscoverResult`, rmcp huchagua toleo la kwanza linalopendelewa ambalo
  seva imeorodhesha (`select_protocol_version`, mstari wa 326). Ikiwa hakuna linalolingana,
  hurudisha `NoCompatibleProtocolVersion` (mstari wa 1126)Tupu
  `preferred_versions` hurudisha `NoPreferredProtocolVersion` (mstari wa 1083).
- Katika `-32022`, rmcp hujaribu tena kwa toleo linalofuata linalopendelewa ambalo
  `data.supported` limeorodheshwa kwenye hitilafu, au hurudisha `NoCompatibleProtocolVersion`
  (mstari wa 1169).
- Jibu la mafanikio ambalo si `DiscoverResult`, kama vile `{}`, hurudisha
  `ExpectedInitResult` (mstari wa 1143). Hakuna mojawapo ya njia hizi inayorejea toleo la awali.
- Hitilafu nyingine yoyote ya JSON-RPC inayohusishwa huashiria kuwa mshiriki hutumia toleo la zamani (mstari wa 1187),
  isipokuwa `-32021` na `-32020`, ambazo ni makataa ya kisasa
  (`is_modern_rejection_code`, mstari wa 973). Hitilafu za usafirishaji hurudishwa, hazichukuliwi kuwa
  toleo la zamani.
- Kupitia Streamable HTTP, jibu la 4xx kwa `server/discover` huwa hitilafu ya JSON-RPC inayohusishwa. rmcp huhifadhi hitilafu yenyewe ya seva, au hutengeneza
  kwa jibu tupu au lenye maandishi ya kawaida. 401 na 403 hubaki kuwa hitilafu za usafirishaji `-32600`
  mistari ya 412–454
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  Njia hizi hutofautiana tu katika hatua inayofuata).

mistari ya 886–964 (`service/client.rs`,
haijawahi kutuma):

- **`Initialize`** . Huendesha `server/discover`mchakato wa kuanzisha muunganisho kwa kutumia `initialize`
  toleo. `ClientConfig` hurudisha hitilafu ya mshiriki wa toleo la zamani:
- **`Discover { preferred_versions }`** "Hali ya Discover hairudi kwenye toleo la zamani"
  mstari wa 902 (. Haina muda wa kusubiri uliowekwa ndani,)kwa hiyo huendelea kusubiri mshiriki asiyejibu.
  huendesha
- **`Auto { preferred_versions, legacy_version }`** baada ya jibu la `initialize` toleo la zamani. Hilo likishindwa, hurudisha
  pamoja na `LegacyFallbackFailed` hitilafu zote mbili
  mistari ya 924–937 (. Pia hurudi kwenye toleo la zamani ikiwa mshiriki hajibu ndani ya)sekunde 10
  , mstari wa 764 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, kisha hupuuza)jibu la Discover linalochelewa
  mistari ya 939–951 (. Hali ya kurudi kwenye toleo la zamani)hutumia `initialize` ikiwa ni
  `legacy_version` , vinginevyo `Some`toleo `ClientConfig` mistari ya 926–928 na 941–943
  (Toleo la).

huwa `ClientConfig` kwa chaguomsingi `ProtocolVersion::LATEST`, ambalo ni
2026-07-28 (`model.rs`, mistari ya 156–159 na 176). Toleo hilo halina
mchakato wa kuanzisha muunganisho, kwa hiyo hali ya kurudi kwenye toleo la zamani isiyobainishwa `Auto` hutuma `initialize` pamoja na
`"protocolVersion": "2026-07-28"`. Libainishe kwa kutumia
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, mstari wa 201). Muda wa kusubiri wa sekunde 10 hauwezi kusanidiwa kupitia
`serve_with_lifecycle` (mstari wa 862).

### Uteuzi uliopimwa

Tuliendesha kila hali dhidi ya washiriki tuliowagandisha kwa somo hili, tukitumia `lifecycle`
mfano katika
[suluhisho la msingi la Rust lisilo na hali](../../17-stateless-core/solution/rust/README.md).
Safu tano za kwanza zinatumia `legacy_peer.py --discover-error <reply>`. Safu za HTTP
zinatumia `http_peer.py --discover-status <status>`. Tarehe ni toleo ambalo
liliripoti; vinginevyo ni `peer_info().protocol_version` hitilafu ya uanzishaji.
ilitoa matokeo yaleyale ikiwa toleo lilikuwa limebainishwa au la `Auto` Jibu la mshiriki
`legacy_version`.

| Hakuna matokeo baada ya sekunde 20 | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 2025-11-25 baada ya sekunde 10 | HTTP 400, jibu tupu |
| HTTP 401 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 403 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| Seva ya Rust 17 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Kubainisha toleo ni muhimu kwenye mawasiliano, si katika jedwali hili. Inaporudi kwenye toleo la zamani, isiyobainishwa | `-32022` | 2026-07-28 | 2026-07-28 |

hutuma `Auto`
pamoja na `initialize` , na iliyobainishwa `"protocolVersion": "2026-07-28"`hutuma 2025-11-25. `Auto`
Maana yake kwa mteja wako:

hurudi kwenye toleo la zamani kwa hitilafu yoyote inayoonekana kuwa ya toleo la zamani, ikijumuisha

- `Auto` na `-32602` , na pia mshiriki anapochelewa. Baada ya kuanzisha, kagua
  `-32000`na uweke kumbukumbu au ukatae kurudi kwenye toleo la zamani.
  `peer_info().protocol_version` hairudi kwenye toleo la zamani kwa HTTP 401 au 403, kwa hiyo mfumo wa mbele wa uthibitishaji hauwezi kuilazimisha
- `Auto` kutumia mchakato wa kuanzisha muunganisho wa toleo la zamani.
  hairudi kamwe kwenye toleo la zamani, lakini haiishi muda wa kusubiri mshiriki asiyejibu.
- `Discover` Funga
  ndani ya `serve_with_lifecycle` Mteja wa `tokio::time::timeout`.
- hawezi kufikia seva inayotumia 2026-07-28 pekee. `Initialize` Mteja wa HTTP wa Rust uliopo hutumia Discover

## katika somo la 06 huita

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
pamoja na `serve_with_lifecycle` kupitia
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
mistari ya 20–27 `StreamableHttpClientTransport` (. Huchapisha toleo)lililochaguliwa kutoka
mistari ya 32 na 40 `peer_info()` (. Wito wake wa)mistari ya 14–18
`with_protocol_version(V_2026_07_28)` hauathiri uteuzi wa (Discover.) Kwa kuwa hauna hali ya kurudi kwenye toleo la zamani, hushindwa kwa kila mshiriki wa toleo la zamani. Kwa
, hutoka kwa

kwa jibu tupu la 400,
`http_peer.py`kwa `-32600` 401, na `AuthRequired` kwa 403. Jaribio lake fupi hukagua kuwa maombi ya
ni `InsufficientScope` , kisha
, pamoja na `server/discover`, `tools/list`, kwa kila ombi `tools/call`, na bila
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`Aina za majibu zinazotambua MRTR `_meta`Seva
`Mcp-Session-Id`.

## hurudisha

- **, si.** `ServerHandler::call_tool` , mstari wa 639 `CallToolResponse`na
  `CallToolResult` (`handler/server.rs`hurudisha). `get_prompt` na
  `read_resource` katika `GetPromptResponse` mistari ya 511 na 553 `ReadResourceResponse`
  (ni). `CallToolResponse` , au `Complete`, `InputRequired`, mistari ya 105–113
  `Task` (`model/mrtr.rs`, na)hubadilisha kwa kutumia `CallToolResult` mstari wa 115
  `.into()` (. rmcp hutuma)kwa washiriki wa 2026-07-28 pekee `input_required` , mistari ya 86–113
  (`handler/server.rs`Mteja).
- **hujibu.** `RunningService::call_tool` mizunguko `input_required` kupitia
  yako, hadi `ClientHandler`, kisha `DEFAULT_MRTR_MAX_ROUNDS` (10)hurudisha
  ya mwisho `CallToolResult` (`service/client.rs`, mstari wa 2417;
  `model/mrtr.rs`, mstari wa 53). `Peer::call_tool` hutuma mzunguko mmoja na huchukulia jibu la MRTR au task kuwa lisilotarajiwa
  mstari wa 1832 (. Ili kukagua jibu ghafi, tumia)mstari wa 1583
  `call_tool_once` (Seva ya somo la 17 hurudisha matokeo).

pekee. Haijaribu `Complete` au
`InputRequired` Hifadhi hali nje ya kidhibiti cha ombi `Task`.

## Maelezo ya toleo la rmcp-v3.0.0 yanasema: "RMCP hutengeneza kidhibiti kipya kwa kila

ombi, kwa hiyo hali inayodumu lazima iwe nje ya kidhibiti."
Nyaraka zinaongeza kuwa maombi ya 2026-07-28 "huhudumiwa
`StreamableHttpServerConfig` bila hali kila mara" bila kujali mpangilio wa kipindi cha toleo la zamani
, mistari ya 227–230
(`transport/streamable_http_server/tower.rs`Seva ya somo la 17 huhifadhi vikapu vyake katika).

ya `Store` (na huinakili kwenye kila kidhibiti katika kiwanda cha huduma
`Arc<Mutex<HashMap>>`) katika
(`replica_app` Kila kishikio huhusishwa na mpigaji aliyekiumba, kwa hiyo mteja anayehama
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

kati ya nakala za seva huendelea kuwa na kikapu chake na wapigaji wengine hawawezi kukitumia.
Daraja na viendelezi

## Rust iko katika Daraja la 1 kwenye

orodha ya SDK [Ukurasa wa](https://modelcontextprotocol.io/docs/sdk).
madaraja ya SDK [unasema kuwa SDK za Daraja la 1 "hutumia kila kipengele kisicho cha majaribio" na kwamba](https://modelcontextprotocol.io/community/sdk-tiers)
"viendelezi vya itifaki
kama vile Tasks na MCP Apps (havihitajiki kwa) daraja lolote". rmcp 3.12.1 ina aina za
kiendelezi hicho, lakini somo hili halikijaribu. Usidai kuwa Rust ina usaidizi wa viendelezi `io.modelcontextprotocol/tasks`
kutokana na kadi hii.
Endesha zoezi la mshiriki wa zamani

## Zoezi la

mshiriki wa zamani wa Rust [huendesha majaribio ya mshiriki wa zamani na wa kisasa ya somo hili dhidi ya washiriki wa Python waliogandishwa. Kutoka](../solution/rust/README.md) , endesha
na tarajia majaribio 13 yapite katika programu nne zinazotekelezeka./Majaribio yanathibitisha jedwali la uteuzi lililopimwa na kuongeza kuwa:
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`hurudisha hitilafu ya mshiriki wa toleo la zamani baada ya kutuma
`cargo test --locked` pekee, kwa hiyo haurudi kimyakimya kwenye toleo la zamani.

hurejesha matokeo yaleyale ikiwa toleo limebainishwa au la

- **`Discover`** na
  `server/discover`!
- **`Auto`** hutuma `initialize` na huchagua 2025-11-25 kwa `-32601`,
  `-32602`, `-32000`, HTTP 400 tupu, na ukimya wa sekunde 10. Pia
  hutumia `-32010` kutoka kwenye probe. Ikilinganishwa na peer ya kisasa inayofuata masharti kikamilifu, hilo
  huishia `LegacyFallbackFailed` na makosa yote mawili.
- Baada ya `Auto` kutumia kama mbadala, `initialize` haina muda wa kusubiri, kwa hiyo funga uanzishaji ndani ya
  `tokio::time::timeout` katika hali zote mbili.
- rmcp haifanyi uthibitishaji `structuredContent` dhidi ya `outputSchema` kwenye
  client, kwa hiyo ile ya zoezi `try_tool` hufanya hivyo.

## Endesha ukaguzi wa ulinganifu

Tumia Rust 1.100.1 na Python 3.13.17 pamoja na `mcp==2.3.0`. Kutoka
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Tarajia:

- **Cargo:** `4 passed` (majaribio ya kitengo) na `2 passed` (`tests/wire.rs`).
- **Jaribio la itifaki:** `Ran 5 tests` na `OK`.
- **Jaribio la transkripti:** `Ran 1 test` na `OK`. Jaribio hurudia hatua zote tisa
  za transkripti ya waya iliyoshirikiwa.

Ili kuzalisha upya safu ya jedwali la uteuzi, endesha `lifecycle` mfano pamoja na
hali (`initialize`, `discover`, `auto`, au `auto-pinned`) na peer:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Tarajia `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Kwa
`discover`, tarajia `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` na msimbo wa kutoka 1. Muda hutofautiana.

Kwa peer ya HTTP, anza `http_peer.py` kwenye terminal moja. Huchapisha
`Serving http://127.0.0.1:<port>/mcp`. Kwenye terminal ya pili, toa URL hiyo:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Ili kuendesha jaribio la haraka la mteja wa somo la 06, kutoka
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Tarajia `1 passed` kutoka `tests/smoke.rs`.

Ukaguzi huu unajumuisha ugunduzi, bahasha ya kila ombi na hitilafu za toleo,
vidokezo vya akiba vyenye mpangilio thabiti wa zana, kishikio kilichofungamanishwa na mpigaji simu katika
nakala mbili, na uteuzi wa mzunguko wa maisha dhidi ya peers zilizogandishwa. Havijumuishi
MRTR `input_required` raundi, `subscriptions/listen`, rasilimali, au
kiendelezi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->