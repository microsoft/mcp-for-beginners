# Zoezi la peer ya zamani katika Rust

> Somo hili linalenga [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mradi huu wa Cargo unaendesha zoezi la somo la peer ya zamani la/zoezi la peer ya kisasa kwa kutumia
SDK rasmi ya Rust, `rmcp` 3.12.1. Majaribio huanzisha peers za Python zilizogandishwa katika
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), huunganisha kwa kila hali ya lifecycle ya rmcp, na kurekodi
kila ujumbe wa JSON-RPC. Huthibitisha toleo lililotumika, hushindwa iwapo kuna
downgrade ya kimya, na huripoti kipengele kisichotumika tofauti na kilichoshindwa.
Soma [somo](../../README.md) na
[kadi ya uhamishaji ya Rust](../../cards/rust.md) kwanza.

## Mahitaji ya awali

- Rust 1.100.1 (toleo la 2024, `rust-version = "1.100"`). Crate imeweka
  `rmcp = "=3.12.1"`, na `Cargo.lock` imejumuishwa kwenye hifadhi, kwa hiyo tumia kila mara
  `--locked`.
- Python 3.13 kwenye `PATH` kama `python`. Peers hutumia maktaba ya kawaida pekee,
  kwa hiyo hakuna cha kusakinisha. Ili kutumia mkalimani mwingine, weka kigezo cha `PYTHON`
  mazingira kiwe njia yake.

Majaribio ya HTTP hutumia usafirishaji wa reqwest wa rmcp bila TLS, kwa hiyo ujenzi hauhitaji
mkusanyaji wa C. Kwenye toolchain ya Windows GNU, fuata
[maelezo ya toolchain ya Windows GNU](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
kutoka somo la 17.

## Endesha majaribio

Kutoka kwenye folda hii:

```powershell
cargo test --locked
```

Tarajia mistari minne ya matokeo, mmoja kwa kila binary ya jaribio:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` huchukua takribani sekunde 13, kwa sababu `Auto` husubiri sekunde 10
kwa peer isiyojibu kabla ya kutumia njia mbadala. Kila uanzishaji huendeshwa chini ya kikomo cha muda,
kwa hiyo peer iliyoharibika husababisha jaribio kushindwa badala ya kukwama.

## Kilichomo kwenye mradi

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) ina visaidizi. Vinafanana na
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` hufunika usafirishaji wowote wa mteja wa rmcp na kuandika kila ujumbe kwenye
    `Trace`, kwa umbo lilelile `{"dir", "message"}` kama ufuatiliaji wa Python.
  - `connect` huita `serve_with_lifecycle` ndani ya `tokio::time::timeout`.
  - `refuse_downgrade` hushindwa isipokuwa rmcp ichague 2026-07-28.
  - `prove_revision` na `require_modern` huamua kutokana na ufuatiliaji pekee ni
    toleo gani lililotumika.
  - `try_tool` na `try_resources` hurejesha `ok`, `unsupported`, au `failed`.
  - `check_output` hukagua `structuredContent` kulingana na
    `outputSchema`. Inashughulikia `type`, `properties`, `required`, na `items`,
    ambayo inatosha kwa zana ya somo hili. Tumia kithibitishaji kamili cha JSON Schema
    katika mazingira ya uzalishaji.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) inashughulikia jinsi `Discover` na `Auto`
  huchagua toleo.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) inashughulikia majibu ya Streamable HTTP.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) inashughulikia matokeo yasiyotumika na yaliyoshindwa
  pamoja na schema ya matokeo.

Peers ni:

| Peer | Tabia |
| --- | --- |
| `auth_error_peer.py` iliyo na `WEATHER_TOKEN=let-me-in` | Seva madhubuti ya 2026-07-28. Inakataa `initialize` iliyo na `-32022`. Bila tokeni, `get_forecast` hurejesha `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Seva iliyogandishwa ya 2025-11-25 yenye uwezo wa `tools` pekee. `<reply>` huamua jinsi inavyojibu `server/discover`. |
| `broken_peer.py --mode silent` | Husoma maombi na haijibu kamwe. |
| `http_peer.py --discover-status <status>` | Seva ya Streamable HTTP iliyogandishwa ya 2025-11-25 inayojibu `server/discover` ikiwa na `<status>`. |

## Kile ambacho kila jaribio linathibitisha

| Jaribio | Kile linachothibitisha | Kanuni ya vipimo |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` huchagua 2026-07-28. Mawasiliano ya waya ni `server/discover`, `tools/list`, `tools/call`, bila `initialize`. `get_forecast` hurejesha `structuredContent` inayolingana na yake `outputSchema`, na `require_modern` inakubali ufuatiliaji. | Mteja wa vipindi vyote viwili "**INAPASWA** kuchunguza kwa kutumia `server/discover` kabla ya kutuma ombi jingine lolote" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Dhidi ya `-32601`, `-32602`, na `-32000`, `Discover` hurejesha hitilafu ya peer baada ya kutuma `server/discover`. `Auto` hutuma `initialize` kwenye 2025-11-25 na kuchagua 2025-11-25, na `refuse_downgrade` huinasa. Matokeo ya `{}` husimamisha hali zote mbili kwa `ExpectedInitResult`. Dhidi ya peer ya kisasa, `Auto` pia huchagua 2026-07-28. | "Njia mbadala **HAIPASWI** kutegemea msimbo mmoja mahususi wa hitilafu" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Mteja wa toleo la kisasa pekee akitumiwa dhidi ya seva ya zamani hushindwa: "Kwenye stdio, wateja **INAPASWA** kutuma `server/discover` kwanza ili kushindwa kwa uhakika; kisha mteja humweleza mtumiaji hitilafu inayoweza kuchukuliwa hatua" ([udhibiti wa matoleo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Bila `legacy_version`, njia mbadala `initialize` huomba 2026-07-28, toleo la `ClientConfig` . Peer ya zamani bado hujibu 2025-11-25. | tabia ya SDK. Tazama [kadi](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Kikagua ufuatiliaji hukataa ufuatiliaji wa 2025-11-25 hata kama mwito wa zana ulifanya kazi. Mwito ulioshindwa `Discover` huacha ufuatiliaji ambao haujathibitishwa, ambao kikagua pia hukataa. | Kanuni hiyo hiyo ya udhibiti wa matoleo: toa hitilafu inayoweza kuchukuliwa hatua, usiendelee kimyakimya. |
| `silent_peers_are_bounded` | `Auto` hutumia njia mbadala baada ya sekunde 10 za ukimya. `Discover` hairejeshi matokeo yenyewe, kwa hiyo kikomo cha mpigaji (sekunde 3 hapa) huisimamisha. Baada ya `Auto` kutumia njia mbadala, husubiri kwenye `initialize` bila kikomo chake yenyewe, kwa hiyo peer iliyokufa husimamishwa tu na kikomo cha mpigaji (sekunde 13 hapa). | Peer ambayo "haijibu ndani ya muda unaofaa" ni ya zamani ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | 401 au 403 kwenye `server/discover` husimamisha hali zote mbili, huku `WWW-Authenticate` changamoto kutoka `auth_challenge()`. Hakuna inayotuma `initialize`. | 401 na 403 hutokana na [idhini](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), si udhibiti wa matoleo, kwa hiyo si ushahidi wa kipindi (sera ya somo). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp hubadilisha 400 tupu kuwa `-32600`. `Discover` huirejesha; `Auto` hutumia njia mbadala hadi 2025-11-25. | Mteja wa vipindi vyote viwili "**ANAWEZA** kubaini kipindi ambacho seva inatekeleza kwa kujaribu ombi la kisasa kwanza. Kwenye `400 Bad Request`, mteja **INAPASWA** kukagua mwili wa jibu kabla ya kutumia njia mbadala" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Peer ya zamani haina uwezo wa `resources` na haina `get_alerts` ya zana. Vyote viwili ni `unsupported`, na mawasiliano ya waya hayana `resources/list` na ina `tools/call`pekee, kwa `get_forecast`. | pande zote mbili **LAZIMA** "Zitumikie tu uwezo uliojadiliwa kwa mafanikio" ([lifecycle ya 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Bila tokeni, `get_forecast` hurejesha `-32010`. Matokeo ni `failed`, mteja hubaki kwenye 2026-07-28, na hakuna kinachotuma `initialize`, katika hali zote mbili. | Ni uchunguzi pekee unaoamua kipindi. Mwito ulioshindwa ni kushindwa kuchunguza (sera ya somo). |
| `a_guarded_discover_fails_both_modes` | Peer inapokataa `server/discover` yenye `-32010`, `Discover` hurejesha `-32010`. `Auto` huichukulia kuwa ya zamani, hutuma `initialize`, na hurejesha `LegacyFallbackFailed` yenye `-32010` na ya peer madhubuti `-32022`. | Kitu chochote isipokuwa hitilafu ya kisasa inayotambulika "hutambua seva ya zamani" ([udhibiti wa matoleo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Sera ya somo haitumii njia mbadala inapokuwa na hitilafu ya ruhusa; katika Rust, tumia `Discover` kwa hilo. |
| `output_that_breaks_the_schema_is_a_failure` | Kwa kutumia `--bad-output`, `call_tool` hurejesha `structuredContent` isiyo sahihi kama mafanikio. `try_tool` huripoti `failed`, katika vipindi vyote viwili. | "Seva **LAZIMA** itoe matokeo yenye muundo yanayolingana na schema hii. Wateja **WANAPASWA** kuthibitisha matokeo yenye muundo dhidi ya schema hii" ([zana](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Majaribio mawili ya unit katika `src/lib.rs` hukagua `check_output` na kwamba
`prove_revision` huashiria ombi lisilo na toleo la 2026-07-28 `_meta` .

## rmcp hufanya na haifanyi nini

Tuliona tabia hizi katika rmcp 3.12.1. Mistari ya msimbo chanzo imo kwenye
[kadi ya uhamishaji ya Rust](../../cards/rust.md).

- `Discover` haitumii njia mbadala kamwe. Hurejesha hitilafu ya peer, na haina
  kikomo chake cha muda.
- `Auto` hutumia njia mbadala kwa hitilafu yoyote ya JSON-RPC wakati wa uchunguzi isipokuwa hitilafu za kisasa
  hizi `-32022`, `-32021`, na `-32020`. Majaribio yanaonyesha hili kwa `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), na `-32010`. Pia hutumia njia mbadala baada ya
  sekunde 10 za ukimya. Kikomo hicho cha muda hakiwezi kusanidiwa.
- Baada ya `Auto` kutumia njia mbadala, `initialize` ombi halina kikomo cha muda. Funga
  uanzishaji ndani ya `tokio::time::timeout` katika hali zote mbili.
- Mafanikio ambayo si `DiscoverResult`, kama vile `{}`, husimamisha hali zote mbili
  kwa `ExpectedInitResult`. Jedwali la stdio la somo linaainisha jibu hilo kuwa
  la zamani, kwa hiyo `Auto` haitumii njia mbadala pale ambapo somo linasema inaweza.
- Kupitia HTTP, 401 au 403 hubaki kuwa hitilafu ya usafirishaji, kwa hiyo `Auto` haishushi
  toleo. `auth_challenge()` hurejesha thamani ya `WWW-Authenticate` zote mbili,
  lakini `is_authorization_required()` ni `true` kwa 401 pekee.
- rmcp haikagui `structuredContent` dhidi ya `outputSchema` kwenye
  mteja. Lithibitishe wewe mwenyewe, kama `try_tool` inavyofanya.

## HAIJATHIBITISHWA

- **Mifumo mingine.** Tuliendesha majaribio kwenye Windows pekee kwa kutumia toolchain ya
  `x86_64-pc-windows-gnu` . Ujenzi wa Linux, macOS na MSVC hauku
  endeshwa.
- **Uumbizaji na ukaguzi wa lint.** `rustfmt` na `clippy` havikusakinishwa katika
  toolchain ya uthibitishaji, kwa hiyo `cargo fmt --check` na `cargo clippy` haviku
  endeshwa.
- **Haijashughulikiwa.** Majaribio hayajaribu `-32022` jaribio tena,
  `-32020` au `-32021` kwenye uchunguzi, raundi za MRTR `input_required` au kiendelezi cha Tasks. Hakuna peer iliyogandishwa katika somo hili inayotoa majibu hayo.
  Hakuna peer iliyogandishwa katika somo hili inayotoa majibu hayo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->