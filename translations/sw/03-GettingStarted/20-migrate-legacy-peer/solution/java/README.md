# Zoezi la peer ya zamani katika Java

> Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Hili ni toleo la Java la zoezi la somo la peer ya zamani na/peer ya kisasa. Una
unaunganisha rasmi
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
na [suluhisho la Python](../python/README.md) linatumia,
kisha unathibitisha kupitia mawasiliano ya mtandao ni toleo gani la itifaki lililotumika. Linashughulikia vipengele vya msingi
pekee. Hakuna mazoezi ya viendelezi kwa Java.

Java SDK 2.2.0 haina fallback ya kiotomatiki. Mteja wake wa kisasa
(`io.modelcontextprotocol.modern.client`) hutumia 2026-07-28 pekee na kamwe
hatumi `initialize`. Mteja wake wa zamani (`io.modelcontextprotocol.client`)
hutumia matoleo ya 2025 na huanza daima kwa `initialize`. Hakuna kati yao
anayebadilisha kwenda kwa mwingine. Kwa hiyo, suluhisho hili hufanya kurudi kwenye toleo la zamani kuwa chaguo la wazi,
la hiari, na majaribio yanaonyesha kuwa mteja anayohitaji 2026-07-28
hushindwa waziwazi anapokutana na peer ya zamani badala ya kuendesha 2025-11-25 kimyakimya.

Soma [somo](../../README.md) na
[kadi ya uhamishaji ya Java](../../cards/java.md) kwanza. Zinaeleza kanuni ambazo
seti hii ya majaribio hukagua.

## Masharti ya awali

- Temurin JDK 25 (iliyojaribiwa kwa 25.0.5.1+2) na Maven 3.9.x (iliyojaribiwa kwa
  3.9.11).
- Python 3.10 au toleo jipya zaidi kwenye kompyuta yako `PATH` kama `python`. Peer hutumia tu
  maktaba ya kawaida ya Python, kwa hiyo huhitaji kusakinisha chochote kwa ajili yake. Ikiwa
  mkalimani wako una jina jingine, weka `PYTHON` kigezo cha mazingira, kwa
  mfano `$env:PYTHON = "python3"`.

Mradi umebana toleo la `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 kwa kumbukumbu, na JUnit 6.1.3.

## Endesha majaribio

Kutoka kwenye folda hii:

```powershell
mvn -B -ntp verify
```

Tarajia `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` na
`BUILD SUCCESS` ndani ya takriban sekunde 20. Kila jaribio huanzisha mchakato wake wa peer
na kuusimamisha jaribio linapoisha. Ili kuendesha darasa moja, ongeza
`-Dtest=SilentDowngradeTest`.

Uendeshaji pia huchapisha mistari kadhaa ya kumbukumbu ya SDK kwa makusudi. Hii inatarajiwa:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: peer ya zamani ilijibu uchunguzi kwa `{}`.
- `Ignoring a malformed message from the server` na
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  peer mbovu, kama inavyoonekana na usafirishaji wa kisasa kisha wa zamani.
- `Tool call result validation failed`: mteja wa zamani anakataa
  `--bad-output`.
- `MCP server process failed with code 1`: Windows huripoti msimbo huu wa kutoka
  mteja wa zamani anaposimamisha peer.

## Jinsi seti ya majaribio inavyofanya kazi

Seti hii haina seva ya MCP. Majaribio huanzisha peer za Python
kutoka `../python` kwa `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | Maelezo yake |
| --- | --- |
| `auth_error_peer.py` | Seva kali ya stdio ya 2026-07-28. `get_forecast` inahitaji `WEATHER_TOKEN=let-me-in`, la sivyo hurudisha `-32010`. Hujibu `initialize` kwa `-32022`. Tokeni ikitumika, hii ndiyo peer ya kisasa. |
| `legacy_peer.py` | Seva ya stdio ya 2025-11-25 iliyogandishwa. `--discover-error` huchagua jinsi ya kujibu `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, au kutokujibu kabisa. |
| `broken_peer.py` | Peer isiyofanya kazi, ambayo hunyamaza au kuandika data isiyo na maana. |
| `http_peer.py` | Seva ya Streamable HTTP ya 2025-11-25 iliyogandishwa, ambayo hujibu `server/discover` kwa 400, 401, au 403. |
<!-- markdownlint-enable MD013 -->

Madarasa katika `src/main/java/com/microsoft/mcp/sample/migration` ndiyo yanayofanya kazi za
maabara:

- `Negotiator` ndiyo sera ya muunganisho. Hufanya uchunguzi kwa kutumia `server/discover`
  kupitia mteja wa kisasa na kubaini kipindi kutokana na jibu. Hurejea
  kwa mteja wa zamani ikiwa tu `Options.allowLegacy()` ni true.
  `Options.strict()` hairejei kamwe.
- `RecordingTransport` na `RecordingLegacyTransport` hufunika usafirishaji wa SDK wenyewe
  na kurekodi kila ujumbe wa JSON-RPC katika `WireTrace`.
- `RevisionProof.prove()` hubaini kutokana na ufuatiliaji pekee ni toleo gani lililotumika.
  `requireModern()` hutupa `SilentDowngrade` isipokuwa ufuatiliaji uonyeshe
  iliyofaulu `server/discover` na kila ombi lililofuata lilikuwa na `2026-07-28`
  ndani ya `_meta`. Itumie kama kizuizi cha CI.
- `Exercise.tryTool()` na `tryResources()` hurejesha `Outcome`:
  `unsupported` wakati peer haitangazi uwezo au kuorodhesha zana
  (hakuna kinachotumwa), `failed` wakati ombi limetumwa na likashindwa, au `ok`.
- `NegotiationException` ina darasa dogo moja kwa kila matokeo ya sera:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, na `SilentDowngrade`. Majaribio hukagua aina, si tu
  kwamba jambo fulani lilishindwa.

### Jinsi mawasiliano ya mtandao yanavyorekodiwa

Wateja wote wawili wa SDK hupokea usafirishaji unaouunda na kuupitisha. Mteja wa kisasa
`McpClientTransport` una mbinu moja, `exchange()`, kwa hiyo `RecordingTransport`
hurekodi kila ombi kabla ya kulikabidhi kwa usafirishaji halisi, na
hurekodi kila ujumbe unaorudi. `RecordingLegacyTransport` hufanya
vivyo hivyo kwa mteja wa zamani `sendMessage()` na `connect()` mbinu.

Kila ujumbe unaotumwa na mteja hupitia kifungashio, kwa hiyo orodha ya
mbinu zilizotumwa imekamilika. Jaribio linapothibitisha kuwa mteja alituma hasa
`server/discover`, `tools/list`, na `tools/call`, hilo linathibitisha kuwa hakuna
`initialize` iliyotumwa. Si lazima peer ishirkiane.

## Kila jaribio linathibitisha nini

Majina ya majaribio yanaonyeshwa kama `Class.method`. Kila darasa linaakisi darasa la Python
katika [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) ambalo jina lake huishia kwa
`Tests` badala ya `Test`. Kwa mfano, `StdioCompatibilityTest` linaakisi
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Jaribio | Linachothibitisha | Kanuni |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Dhidi ya peer ya kisasa, mteja mkali hufanya mazungumzo ya itifaki `2026-07-28`. Mteja hutuma hasa `server/discover`, `tools/list`, `tools/call`, kwa hiyo hakuna `initialize`. `structuredContent` inalingana na `outputSchema`, na `requireModern()` hufaulu. | Mteja wa vipindi vyote viwili "**SHOULD** afanye uchunguzi kwa kutumia `server/discover` kabla ya kutuma ombi lingine lolote" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | A `-32022` inayoorodhesha `2026-07-28` husababisha SDK kujaribu tena `server/discover` mara moja. Matokeo ni ya kisasa, bila kurudi kwenye toleo la zamani, hata pale ambapo toleo la zamani linaruhusiwa. Hutumia usafirishaji wa majaribio. | "Mteja **SHOULD** achague toleo linaloungwa mkono na pande zote kutoka kwenye `supported` orodha na kujaribu ombi tena" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | A `-32022` inayoorodhesha tu `2099-01-01` hutupa `NoMutualVersion`, hata pale ambapo toleo la zamani linaruhusiwa. Hutumia usafirishaji wa majaribio. | Versioning: "au onyesha hitilafu kwa mtumiaji ikiwa hakuna toleo linalooana"; stdio: "Usifanye **kamwe** kurudi kwenye `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` na `-32021` kutupa `ModernPeer`. Hutumia usafirishaji wa majaribio. | "hitilafu ya JSON-RPC inayotambulika ya kisasa ... hutambua seva ya kisasa" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, na `{}` zote hurudi kwenye `initialize` katika `2025-11-25` wakati toleo la zamani linaruhusiwa. Ufuatiliaji ni `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, na `requireModern()` huikataa kama `legacy`. | Kurudi kwenye toleo la zamani **MUST NOT** kutegemea msimbo mmoja maalum wa hitilafu" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Kutopokea jibu ndani ya muda wa sekunde 1 wa uchunguzi husababisha kurudi kwenye toleo la zamani ikiwa kunaruhusiwa. Mteja mkali hutupa `DowngradeRefused` ("hakuna jibu kwa ugunduzi wa seva ndani ya sekunde 1"/") badala yake. | "hujibu ndani ya muda unaofaa: seva ni ya zamani" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Peer iliyo kimya au inayotuma data isiyo na maana hutupa `PeerUnavailable` ndani ya sekunde 7, hata baada ya kurudi kwenye toleo la zamani. Ufuatiliaji hubaki `unproven`. | Mbinu bora: weka kikomo cha muda kwa kila kusubiri |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Mteja mkali akitumiwa dhidi ya `legacy_peer` (`-32601` na `-32000`) hutupa `DowngradeRefused` kwa ujumbe "ugunduzi wa seva/umeshindwa kwa -32601 (Mbinu haijapatikana). Peer inaweza kuwa seva ya 2025-11-25, lakini mteja huyu huhitaji 2026-07-28 na hatarudi kwenye initialize." Ni `server/discover` pekee iliyotumwa. | Mteja wa kisasa dhidi ya seva ya zamani: "Kwenye stdio, wateja **SHOULD** watume `server/discover` kwanza ili kushindwa kwa uhakika; kisha mteja huonyesha kwa mtumiaji hitilafu inayoweza kuchukuliwa hatua" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Mteja wa kisasa wa kawaida, bila uchunguzi, hutuma `tools/call` kwa `legacy_peer`. Peer huitumia chini ya kanuni za 2025, na SDK hurejesha utabiri bila hitilafu. Ni `requireModern()` pekee inayotambua: "ufuatiliaji unaonyesha kuwa haijathibitishwa: maombi yalijibiwa, lakini hakuna mazungumzo ya kuanzisha muunganisho au ugunduzi yaliyofaulu". | "uchunguzi bado **UNAPENDEKEZWA**: baadhi ya seva za zamani ... zingechakata mbinu isiyo na kipindi maalum (kama vile `tools/call`) kwa kutumia maana ya toleo la zamani" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Mteja wa zamani wa SDK hutuma `initialize` na `notifications/initialized` na hupokea `2025-11-25`. Unapata toleo la 2025 kwa kuchagua kifurushi hicho pekee. `requireModern()` bado hukataa ufuatiliaji kama `legacy`. | Mbinu bora: fanya kurudi kwenye toleo la zamani kuwa chaguo linaloonekana |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Ufuatiliaji ambapo zote mbili `server/discover` na `initialize` zilifaulu unathibitisha `conflict`, na `requireModern()` huukataa. | Mbinu bora: kizuizi cha ufuatiliaji cha maabara |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` kwenye uchunguzi (`--guard-discover`) hutupa `PermissionDenied`, hata pale ambapo toleo la zamani linaruhusiwa. | Kuondoka kwa makusudi kwa maabara kutoka kwenye maandishi halisi ya vipimo; tazama [Amua wakati wa kurudi kwenye toleo la zamani](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Bila tokeni, kipindi hubaki cha kisasa na `get_forecast` ni `failed` kwa "Hitilafu ya JSON-RPC -32010: Ruhusa imekataliwa: weka WEATHER_TOKEN". `requireModern()` bado hufaulu. | Mbinu bora: rekebisha vitambulisho, usirudi kamwe kwenye toleo la zamani |
| `PermissionTest.http401And403NeverTriggerDowngrade` | 401 na 403 za HTTP kwenye uchunguzi hutupa `PermissionDenied`, na ni `server/discover` pekee iliyotumwa. SDK `McpHttpStatusException` huweka `WWW-Authenticate` changamoto (`resource_metadata=` au `insufficient_scope`). | Mbinu bora: 401 na 403 hutokana na [uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), si udhibiti wa matoleo |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | 400 tupu husababisha mteja mkali kutupa hitilafu `DowngradeRefused`Inaporuhusiwa hali ya urithi, mteja wa HTTP wa urithi hurejea kwenye URL ileile, na `get_forecast` hufanya kazi bila vitambulisho vyovyote. Ndiyo maana urejeshaji ni wa hiari. | "Kwenye `400 Bad Request`, mteja **INAPASWA** kagua mwili wa jibu kabla ya kurejea"; "Ikiwa mwili hauna kitu au si hitilafu ya kisasa ya JSON-RPC inayotambulika, rejesha hadi `initialize`" ([HTTP inayoweza kutiririshwa](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Halali `structuredContent` ni `ok` katika enzi zote mbili. | "Seva **LAZIMA** zitoe matokeo yaliyopangwa yanayolingana na taratibu hii" ([zana](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Kwa `--bad-output`, mteja wa kisasa hurudisha maudhui mabovu bila kuyakagua, kwa hiyo `Exercise` huyathibitisha na kuripoti `failed` ("Maudhui yaliyopangwa si halali: ..."). Mteja wa urithi huyakataa yenyewe ("Uthibitishaji wa matokeo ya mwito wa zana umeshindwa"). Maudhui mabovu yako kwenye waya, kwa hiyo zana ilitekelezwa. | "Wateja **INAPASWA** kuthibitisha matokeo yaliyopangwa kwa kutumia taratibu hii" (zana) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | Katika enzi zote mbili, `resources` na `get_alerts` zana ni `unsupported`Baada ya kuunganisha, ombi pekee linalotumwa ni `tools/list`; wala `resources/list` wala `tools/call` hazitumwi. | Kwa vitendo: zisizoauniwa na zilizoshindwa zinahitaji marekebisho tofauti; tazama [Kisichoauniwa si sawa na kilichoshindwa](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Kizuizi cha ufuatiliaji cha Java kinakubaliana na cha Python kwenye nakala za mazungumzo katika `../python/traces`: `before` ni `legacy` katika `2025-11-25`, `after` hupita `requireModern()` bila `initialize`, na `fallback` ni `legacy` baada ya `-32601` jibu la uchunguzi. | Kwa vitendo: linganisha kila lugha na nakala moja ya mazungumzo |
<!-- markdownlint-enable MD013 -->

## Tabia iliyoonekana ya SDK

Haya yanatokana na majaribio yaliyotekelezwa tarehe 2026-12-05 kwa Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 na Python 3.13.14 kwenye Windows.

- **Hakuna urejeshaji wa kiotomatiki.** Mteja wa kisasa hatumi kamwe `initialize`, na
  huwezi kubadilisha orodha yake ya matoleo: njia ya `protocolVersions()` mjenzi
  inaonekana ndani ya kifurushi pekee (`McpClient.java` L165), na orodha hiyo hutumia kwa chaguomsingi
  `[2026-07-28]` (L91). Mteja wa urithi hutuma kila wakati `initialize`. Ili
  kuunga mkono enzi zote mbili, msimbo wako huchagua mteja, kama `Negotiator` inavyofanya.
- **Hakuna uchunguzi wa kiotomatiki.** Mteja wa kisasa huita `server/discover` tu pale ambapo
  unapoiita `discover()`. Bila hilo, mwito kwa mfumo wa zamani unaweza kufanikiwa
  bila kuonekana, kama `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` inavyoonyesha.
- **Kutokuwepo kwa `resultType` huchukuliwa kuwa `complete`.** Jibu la 2025 halina
  `resultType`, na mteja wa kisasa hulikubali. The
  [README ya Java ya somo la 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  inaeleza pengo hilohilo.
- **Jibu la `{}` hutatuliwa kama `DiscoverResult`.** SDK hujaza thamani chaguomsingi
  na kuandika onyo kwenye kumbukumbu. `Negotiator` hukagua jibu ghafi kwa ajili ya
  `supportedVersions`, kwa hiyo `{}` huhesabiwa kuwa ya urithi.
- **Mteja wa kisasa haukague `outputSchema`.** `Exercise` huthibitisha
  `structuredContent` kwa kutumia `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Mteja wa urithi hukagua `outputSchema`** unapowasha
  `enableCallToolSchemaCaching(true)`. Kisha hutupa hitilafu
  `IllegalArgumentException` ("Uthibitishaji wa matokeo ya mwito wa zana umeshindwa"). Ikiwa
  uhifadhi wa akiba umewashwa, pia hutuma `tools/list` ndani ya `initialize()`, ndiyo maana
  ufuatiliaji wa urejeshaji huishia na `tools/list`.
- **`-32022` hujaribiwa tena mara moja** kwa kutumia toleo la kwanza kwenye orodha ya mteja ambalo
  orodha ya `supported` hitilafu ina. Vinginevyo mteja hutupa hitilafu
  `McpException`. `-32021` hufika kama `McpMissingClientCapabilityException`,
  darasa dogo la `McpException`.
- **Hitilafu za HTTP huhifadhi maelezo yake.** `McpHttpStatusException` ina
  `statusCode()`, `headers()`, na `body()`, kwa hiyo unaweza kusoma
  `WWW-Authenticate` changamoto na kuanza mtiririko wa uthibitishaji.
- **Usafirishaji wa kisasa wa stdio huondoa mistari ambayo si JSON-RPC**, kwa hiyo mfumo wa rika unaotuma
  takataka huonekana kama mfumo rika ulio kimya: uchunguzi huishia na
  `McpTimeoutException`.
- **Urejeshaji wa stdio huwasha upya mfumo rika.** Wateja hao wawili hawashiriki
  usafirishaji, kwa hiyo mteja wa urithi huanzisha mchakato mpya. Kupitia HTTP, hutumia tena URL.
  hutumia tena URL.

## Zisizoauniwa zinazotarajiwa

Haya ni mambo ambayo Java SDK 2.2.0 haitoi. Majaribio huyachukulia kuwa
yanatarajiwa, wala si kushindwa:

- **Hali ya kiotomatiki ya enzi mbili.** ya Python `mode="auto"` na ya TypeScript
  `versionNegotiation: { mode: 'auto' }` hazina zinazolingana katika Java;
  ushahidi uko kwenye [Tabia iliyoonekana ya SDK](#observed-sdk-behavior). Kwa hiyo
  ya Python `test_sdk_auto_mode_downgrades_on_a_bare_401` haina inayolingana katika Java
  : hakuna hali ya kiotomatiki ya kushusha kiwango.
- **Kuchagua toleo la itifaki kwenye mteja wa kisasa.**
- **Uthibitishaji wa taratibu ya matokeo kwenye mteja wa kisasa.** `Exercise` hufanya hivyo.
- **Kukataa `resultType`.** Matokeo yaliyotatuliwa hayasemi
  iwapo sehemu hiyo haikuwepo, kwa hiyo kizuizi cha ufuatiliaji ndicho ukaguzi pekee.
- **Viendelezi, ikijumuisha Tasks.** Tazama
  [kadi](../../cards/java.md#tier-and-extensions).

## SDK rasmi, si LangChain4j

Seti hii hutumia `io.modelcontextprotocol.sdk:mcp`, SDK rasmi ya Java kwenye
orodha ya [SDK](https://modelcontextprotocol.io/docs/sdk). LangChain4j si
SDK rasmi ya MCP, na sampuli ya LangChain4j haionyeshi ulinganifu wa 2026-07-28
Spring AI 2.1.0 imejengwa juu ya SDK rasmi, lakini hubaki kwenye itifaki ya
urithi isipokuwa uweke `protocol: MODERN`; tazama
[kadi](../../cards/java.md#choose-the-library).

## HAIJATHIBITISHWA

- **CI ya sampuli.** Folda imesajiliwa katika `.github/samples.json`, na
  `python .github/scripts/samples_ci.py --run` ilipita majaribio kwenye kompyuta ya ndani (majaribio 19).
  Bado haijaendeshwa katika GitHub Actions. Kazi ya Maven inahitaji Python kwenye
  mashine ya uendeshaji ili kuwasha mifumo rika.
- **macOS na Linux.** Ni Windows pekee iliyojaribiwa. Mifumo rika na muda wa kusubiri haitegemei
  mfumo wa uendeshaji, lakini mistari ya kumbukumbu inaweza kutofautiana.
- **Spring AI `protocol: MODERN`.** Seti hii hutumia SDK moja kwa moja.
- **`-32022`, `-32020`, na `-32021` kutoka kwa mfumo rika halisi.** Hakuna mfumo rika uliorekodiwa awali unaotuma
  hizo, kwa hiyo majaribio haya hutumia usafirishaji wa kiigaji.
- **Muda wa HTTP 5xx, 405, 3xx na HTTP kuisha.** `Negotiator` huzichukulia kama hitilafu ya
  huduma (`PeerUnavailable`), lakini hakuna mfumo rika uliorekodiwa awali unaozituma, kwa hiyo hakuna jaribio
  linalozijumuisha.
- **Mstari wa takataka kwenye ufuatiliaji.** Usafirishaji wa kisasa wa stdio huondoa mstari huo
  kabla ya `RecordingTransport` kuuona, kwa hiyo ufuatiliaji hauwezi kuuonyesha.
- **`modern_peer.py`.** Inahitaji SDK ya Python. Seti hii hutumia
  maktaba ya kawaida `auth_error_peer.py` ikiwa na tokeni kama mfumo rika wa kisasa, kwa hiyo
  huhitaji kusakinisha chochote kwa ajili ya Python.
- **Ukaguzi mwingine wa Python.** `RegistrationTests` hukagua usajili wa seva ya Python, na
  `x-mcp-header` hurekodi upya nakala za mazungumzo
  `test_fresh_captures_match_the_committed_traces` kwa kutumia SDK ya Python. Seti hii ni ya mteja pekee na haina mojawapo.
  kwa kutumia SDK ya Python. Seti hii ni ya mteja pekee na haina mojawapo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->