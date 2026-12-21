# Zoezi la peer ya zamani katika TypeScript

> Somo hili linalenga [specification ya MCP ya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Hili ni toleo la TypeScript la zoezi la peer ya zamani la somo na/la peer ya kisasa.
Unaunganisha mteja rasmi wa TypeScript na peers zilezile zilizofungwa ambazo
[suluhisho la Python](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) linatumia, kisha unathibitisha kupitia data ya mawasiliano ni toleo gani la itifaki
lililotumika. Majaribio yanaonyesha SDK 2.4.0 inarudia kutumia 2025-11-25, mahali inapokataa, na jinsi ya kufanya kushushwa kwa toleo kimyakimya kushindwe.
linatumia, kisha unathibitisha kupitia data ya mawasiliano ni toleo gani la itifaki

Soma [somo](../../README.md) na
[kadi ya uhamishaji ya TypeScript](../../cards/typescript.md) kwanza. Zinaeleza
kanuni ambazo seti hii ya majaribio hukagua.

## Unachohitaji

- Node.js 26.14.0.
- Python 3.10 au toleo jipya zaidi kwenye `PATH` kama `python`. Peers hutumia maktaba ya kawaida ya Python pekee, kwa hiyo huhitaji kusakinisha chochote kwa ajili yao. Ikiwa
  Python 3.10 au toleo jipya zaidi kwenye
  inataja `python3`, weka `PYTHON=python3` kabla ya kuendesha
  majaribio.

Mteja ni `@modelcontextprotocol/client` imefungwa kwenye toleo la 2.4.0. TypeScript ime
fungwa kwenye toleo la 6.0.3 na `@types/node` kwenye toleo la 26.0.0. The `cross-spawn` ufungaji wa matoleo maalum
commit ya toleo la juu la 7.1.1 `f408280b07671b1c24d22c7282259016da80403a`,
hutumia kanuni ileile ya hifadhi ambayo [suluhisho kuu lisilo na hali](../../../17-stateless-core/solution/typescript/README.md)
hutumia. npm hukagua uadilifu wa kumbukumbu ya faili ya lock.

## Endesha majaribio

Kutoka kwenye folda hii:

```powershell
npm ci
npm run build
npm test
```

Tarajia `tests 30`, `pass 30` na `fail 0` chini ya sekunde 15. Kila jaribio
huanzisha mchakato wake wa peer na kuusimamisha jaribio linapoisha.

## Jinsi seti ya majaribio inavyofanya kazi

Majaribio hayajumuishi seva ya MCP. Huanzisha peers za Python kutoka
`../python` kwa kutumia `python <peer>.py`:

| Peer | Ni nini |
| --- | --- |
| `auth_error_peer.py` | Seva kali ya stdio ya 2026-07-28. `get_forecast` huhitaji `WEATHER_TOKEN=let-me-in`, la sivyo hurudisha `-32010`. Hujibu `initialize` kwa `-32022`. |
| `legacy_peer.py` | Seva ya stdio ya 2025-11-25 iliyofungwa. `--discover-error` huchagua jinsi ya kujibu `server/discover`. |
| `broken_peer.py` | Peer iliyokufa ambayo iko kimya au huandika takataka. |
| `http_peer.py` | Seva ya Streamable HTTP ya 2025-11-25 iliyofungwa inayojibu `server/discover` kwa 400, 401 au 403. |

Vishikizi saidizi katika `src` ndivyo hufanya kazi ya maabara:

- `trace.ts` hurekodi kila ujumbe wa JSON-RPC, kupitia stdio (`recordTransport`) au
  HTTP (`recordingFetch`). `proveRevision()` huamua kutokana na ufuatiliaji pekee
  ni toleo gani lililotumika. `requireModern()` hutupa hitilafu `SilentDowngradeError` isipokuwa
  ufuatiliaji uonyeshe mafanikio ya `server/discover` na kila ombi la baadaye
  libebe `2026-07-28` katika `_meta`. Itumie kama kinga ya CI.
- `peers.ts` huanzisha peers. `InPlaceStdioClientTransport` ni
  darasa dogo tupu la `StdioClientTransport`. SDK 2.4.0 huendesha uchunguzi wa stdio kwenye mchakato mwingine wa muda mfupi kwa darasa la msingi pekee, kwa hiyo darasa dogo huweka
  uchunguzi kwenye mchakato wa kipindi, ambapo ufuatiliaji unaweza kuuona.
  uchunguzi kwenye mchakato wa kipindi, ambapo ufuatiliaji unaweza kuuona.
- `outcomes.ts` huripoti `unsupported` wakati peer haitangazi
  uwezo au kuorodhesha zana, bila kutuma ombi. Huripoti
  `failed` wakati ombi lilipotumwa na likashindikana.
- `policy.ts` ina kanuni ya ruhusa ya maabara, iliyoelezwa katika
  [Tabia ya SDK iliyoonekana](#observed-sdk-behavior).

## Kila jaribio linathibitisha nini

Majina ya majaribio yanaonyeshwa kama `suite > test`.

| Jaribio | Linathibitisha nini | Kanuni |
| --- | --- | --- |
| peer ya 2026-07-28 katika hali ya kiotomatiki > hugundua 2026-07-28, haitumi initialize kamwe, na hupokea maudhui yaliyopangwa yaliyo halali kwa schema | `mode: 'auto'` hutoa `getProtocolEra() === 'modern'` na `2026-07-28`. Ufuatiliaji ni `server/discover`, `tools/list`, `tools/call`, kila ombi hubeba `2026-07-28` katika `_meta`, na `requireModern()` hufaulu. | stdio: mteja wa enzi mbili "**INAPASWA** kuchunguza kwa kutumia `server/discover` kabla ya kutuma ombi jingine lolote" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| peer ya 2026-07-28 katika hali ya kiotomatiki > huchunguza kwenye mchakato mwingine kwa kutumia Base StdioClientTransport, kwa hiyo ufuatiliaji wa kipindi hauwezi kuthibitisha enzi hiyo | Kwa Base `StdioClientTransport`, ufuatiliaji wa kipindi huanza na `tools/list`, kwa hiyo `proveRevision()` inasema `unproven` na `requireModern()` hutupa hitilafu, ingawa `getProtocolEra()` inasema `modern`. | Mazoezi: thibitisha enzi kupitia data ya waya uliyonasa |
| peer ya 2025-11-25 katika hali ya kiotomatiki > hurudia kutumia initialize wakati server/discover inapata method-not-found, invalid-params, implementation-defined au matokeo tupu (majaribio 4) | `-32601`, `-32602`, `-32000` na matokeo tupu vyote hurudia kutumia `initialize` katika `2025-11-25`. Wito bado hufanya kazi, na `requireModern()` hutupa hitilafu. | stdio: "Kurudia kutumia toleo la awali **LAZIMA KUSIWE** kunategemea msimbo mmoja maalum wa hitilafu" |
| peer ya 2025-11-25 katika hali ya kiotomatiki > huonyesha initialize lakini si uchunguzi wakati Base StdioClientTransport huchunguza kwenye mchakato mwingine | Kwa uchunguzi wa mchakato mwingine, ufuatiliaji wa kipindi huonyesha `initialize` na `notifications/initialized` bila `server/discover`. | Mazoezi, kama hapo juu |
| kushushwa kwa toleo kimyakimya hushindwa > hali ya pin hukataa peer ya 2025-11-25 kabla ya initialize | `{ pin: '2026-07-28' }` hukataa kwa `SdkError` msimbo `EraNegotiationFailed`. Ni `server/discover` iliyotumwa. | [Matoleo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): mteja wa kisasa dhidi ya seva ya zamani: "Kwenye stdio, wateja **INAPASWA** kutuma `server/discover` kwanza ili kushindwa kwa namna inayotabirika" |
| kushushwa kwa toleo kimyakimya hushindwa > hali ya pin yenye uchunguzi wa mchakato mwingine haiwashi kamwe mchakato wa kipindi chenyewe | Kwa uchunguzi wa mchakato mwingine, hali ya pin hushindwa kabla mchakato wa kipindi haujatuma chochote. | Matoleo, kama hapo juu |
| kushushwa kwa toleo kimyakimya hushindwa > hali chaguomsingi hutumia 2025-11-25 bila uchunguzi, na kinga ya ufuatiliaji hunasa hilo | Hali chaguomsingi (`'legacy'`) hutuma `initialize` kwanza, huunganisha kwa kutumia `2025-11-25`, na wito hufanya kazi. Ni `requireModern()` ndiyo hugundua. | Mazoezi: kinga ya ufuatiliaji ya maabara |
| kushushwa kwa toleo kimyakimya hushindwa > hali chaguomsingi hushindwa kwa uwazi dhidi ya peer inayotumia 2026-07-28 pekee | Peer kali hukataa `initialize` kwa `UnsupportedProtocolVersionError` (`-32022`) na `supported: ['2026-07-28']`, kwa hiyo `connect()` hukataa. | [Matoleo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): mteja wa zamani dhidi ya seva ya kisasa hushindwa, na msimbo wa hitilafu hufafanuliwa na utekelezaji. Seva inayotumia matoleo ya kisasa pekee "**INAPASWA** kutaja matoleo ya itifaki inayotumia katika hitilafu yoyote inayorudisha kwa ombi la `initialize` " |
| peer isiyojibu kamwe uchunguzi > huchukuliwa kuwa ya zamani kwenye stdio baada ya muda wa kuisha wa uchunguzi wa ms 500 katika hali ya kiotomatiki | Hakuna jibu ndani ya `probe.timeoutMs` hurudia kutumia `initialize`. | stdio: "isipojibu ndani ya muda unaofaa: seva ni ya zamani" |
| peer isiyojibu kamwe uchunguzi > hushindwa katika hali ya pin badala ya kurudia kutumia toleo la awali | Ukimya huohuo hukataliwa kwa `EraNegotiationFailed` katika hali ya pin. | Matoleo, kama hapo juu: shindwa kwa namna inayotabirika |
| peer isiyojibu kamwe uchunguzi > hushindwa ndani ya muda uliowekwa peer inapokuwa imekufa (kimya, takataka) | Peer iliyokufa hukataliwa kwa `SdkError` msimbo `RequestTimeout` ndani ya muda wa uchunguzi na wa ombi kuisha. Ufuatiliaji hubaki `unproven`. | Mazoezi: weka kikomo cha muda kwa kila kusubiri |
| uthibitishaji hauchagui enzi yoyote kupitia Streamable HTTP > 401 kwenye uchunguzi hukataa muunganisho() na haitumi initialize kamwe | 401 hukataa kwa `SdkHttpError` msimbo `ClientHttpAuthentication`, hali ya 401. Mabadilishano pekee ya HTTP ni uchunguzi. | Mazoezi: 401 na 403 hutokana na [idhini](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), si matoleo |
| uthibitishaji hauchagui enzi yoyote kupitia Streamable HTTP > 403 yenye insufficient_scope hutolewa kama InsufficientScopeError na haitumi initialize kamwe | 403 yenye `WWW-Authenticate: Bearer error="insufficient_scope"` hukataa kwa `InsufficientScopeError`, ambayo si `SdkError`. Hakuna `initialize`. | Sawa na hapo juu |
| uthibitishaji hauchagui enzi yoyote kupitia Streamable HTTP > 403 tupu kwenye uchunguzi hukataa kwa ClientHttpForbidden | 403 bila kichwa hicho hukataa kwa `SdkHttpError` msimbo `ClientHttpForbidden`. Jaribio hujibu uchunguzi kwa `fetch` kiigaji cha ndani. | Sawa na hapo juu |
| hitilafu ya huduma si ushahidi wa enzi kupitia Streamable HTTP > 500 kwenye uchunguzi hukataa kwa EraNegotiationFailed | 500 hukataa kwa `SdkHttpError` msimbo `EraNegotiationFailed`, hali ya 500. Hutumia kiigaji. | Mazoezi: hitilafu ya huduma si ushahidi wa enzi |
| hitilafu ya huduma si ushahidi wa enzi kupitia Streamable HTTP > kutopata jibu ndani ya muda wa uchunguzi hukataa kwa RequestTimeout | Uchunguzi uliokwama hukataa kwa `SdkError` msimbo `RequestTimeout` kupitia HTTP. Haikurudii kutumia toleo la awali. Hutumia kiigaji. | Sawa na hapo juu |
| 400 tupu kwenye uchunguzi > hurudia kutumia 2025-11-25 katika hali ya kiotomatiki | 400 tupu hurudia kutumia `initialize`, kisha `tools/list` na `tools/call` hufanya kazi. | Streamable HTTP: kwa 400, mteja "**INAPASWA** kukagua mwili wa jibu"; mwili tupu humaanisha "rudia kutumia `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| 400 tupu kwenye uchunguzi > hushindwa katika hali ya pin badala ya kurudia kutumia toleo la awali | 400 hiyo hiyo hukataa kwa `EraNegotiationFailed` katika hali ya pin. | Sawa na hapo juu |
| kutotumika si kushindwa > huripoti uwezo usiopo na zana isiyopo kuwa havitumiki bila kuvituma | `resources` na `get_alerts` ni `unsupported`. Hakuna kati ya hivyo `resources/list` au `tools/call` hutumwa. | Mazoezi: visivyotumika na vilivyoshindwa vinahitaji marekebisho tofauti |
| hitilafu ya ruhusa ni kushindwa, si sababu ya kurudia kutumia toleo la awali > wito wa tools uliokataliwa/umeshindwa, na kipindi hubaki kwenye 2026-07-28 | `-32010` katika `tools/call` ni `failed`, enzi hubaki `modern`, na hakuna `initialize` inayotumwa. Ukiwa na tokeni, wito huo `ok`. | Mazoezi: rekebisha kitambulisho, usirudie kamwe kutumia toleo la awali |
| hitilafu ya ruhusa ni kushindwa, si sababu ya kurudia kutumia toleo la awali > Hali ya kiotomatiki ya SDK 2.4.0 husoma uchunguzi wa stdio uliokataliwa kama wa zamani na hutuma initialize | Kwa `--guard-discover`, uchunguzi hupokea `-32010`, na `'auto'` hutuma `initialize` hata hivyo. Hurekodi tabia ya SDK. | stdio, kwa mujibu wa maandishi halisi: "hitilafu nyingine yoyote ... seva ni ya zamani" |
| hitilafu ya ruhusa ni kushindwa, si sababu ya kurudia kutumia toleo la awali > kinga ya maabara husimamisha uchunguzi wa stdio uliokataliwa kabla ya initialize | `refusePermissionFallback()` hukataa `connect()` kwa `PermissionDeniedError` kabla ya `initialize` kutumwa. | Mazoezi: kuondoka kwa makusudi kwa maabara kutoka kwenye maandishi halisi |
| hitilafu ya ruhusa ni kushindwa, si sababu ya kurudia kutumia toleo la awali > hali ya pin pia husimamisha uchunguzi wa stdio uliokataliwa kabla ya initialize | Hali ya pin hukataa kwa `EraNegotiationFailed`, na ni `server/discover` iliyotumwa. | Matoleo, kama hapo juu: shindwa kwa namna inayotabirika |
| Maudhui yaliyopangwa ambayo yanakiuka skima ya matokeo > hukataliwa na mteja na kuripotiwa kuwa yameshindwa (ya kisasa, ya zamani) | Kwa `--bad-output`, `callTool()` hutupa `ProtocolError` `-32602` "Structured content does not match the tool's output schema", katika matoleo yote mawili. Maudhui yasiyo sahihi yako kwenye ujumbe unaotumwa, kwa hiyo zana ilifanya kazi. | [Zana](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): "Seva **MUST** itoe matokeo yaliyopangwa yanayolingana na skima hii" na "Wateja **SHOULD** wathibitishe matokeo yaliyopangwa dhidi ya skima hii" |
| Maudhui yaliyopangwa ambayo yanakiuka skima ya matokeo > hayakaguliwi na SDK 2.4.0 wakati callTool() inaendeshwa kabla ya listTools() | Bila `listTools()`, `callTool()` hurejesha maudhui yasiyo sahihi bila hitilafu. Hurekodi tabia ya SDK. | Kama hapo juu |

## Tabia ya SDK iliyozingatiwa

Haya yametokana na majaribio yaliyofanywa tarehe 2026-12-05 kwa SDK 2.4.0, Node.js 26.14.0
na Python 3.13.14 kwenye Windows.

- **Uchunguzi wa stdio huendeshwa katika mchakato jirani.** Darasa la msingi
  `StdioClientTransport` hufanya uchunguzi katika mchakato wa pili unaodumu kwa muda mfupi, kwa hiyo
  ufuatiliaji wa kipindi chako hauonyeshi kamwe `server/discover`. Tumia darasa dogo, kama
  `InPlaceStdioClientTransport`, ikiwa unahitaji uchunguzi katika ufuatiliaji huo huo.
- **Uthibitishaji kwenye HTTP hauchagui toleo.** 401 hutoa
  `SdkHttpError(ClientHttpAuthentication)` na 403 tupu hutoa
  `SdkHttpError(ClientHttpForbidden)`. 403 iliyo na
  `error="insufficient_scope"` hutoa `InsufficientScopeError` badala yake: njia ya
  kupandisha kiwango cha scope ya usafirishaji huitupa wakati hujasanidi mtoa huduma wa
  OAuth, na hitilafu humfikia `connect()` bila mabadiliko. Shika zote mbili ikiwa
  unashughulikia 403. Python SDK 2.3.0 hurudia kwa kutumia toleo la awali kwa 401 tupu; TypeScript SDK
  2.4.0 haifanyi hivyo.
- **Hitilafu ya ruhusa kwenye uchunguzi wa stdio huchagua toleo.** `'auto'`
  huchukulia `-32010` kama hitilafu nyingine yoyote isiyotambuliwa na hutuma `initialize`.
  Hiyo inafuata matakwa ya kanuni ya stdio, lakini inaficha tatizo halisi.
  Tumia hali ya pin, au kinga kama `refusePermissionFallback()`.
- **Uthibitishaji wa matokeo unahitaji akiba iliyopashwa.** `callTool()` hukagua
  `structuredContent` dhidi ya `outputSchema` iliyowekwa akibani na
  `listTools()`, katika matoleo yote mawili. Bila mwito huo, haithibitishi. Hiyo ndiyo
  sababu `tryTool()` ya kuorodhesha zana kwanza.
- **Rika la stdio lisilojibu hufikia `initialize`.** Ukimya kwenye uchunguzi wa stdio
  humaanisha toleo la zamani, kwa hiyo `'auto'` hutuma `initialize` kisha muda huisha kwa
  `RequestTimeout`. Pitisha `{ timeout }` kwa `connect()` ili kuweka kikomo cha muda huo wa kusubiri.

## Haijashughulikiwa

**UNVERIFIED:**

- **Linux na macOS.** Seti ya majaribio iliendeshwa kwenye Windows pekee. CI ya sampuli huiendesha kwenye
  Linux, na hakuna utekelezaji wa CI ambao umeiendesha bado.
- **Jaribio la `-32022` kurudia kwa marekebisho.** Seti ya majaribio ya Python hukagua kuwa mteja
  anajaribu tena mara moja kwa kutumia toleo linalokubaliwa na wote baada ya `-32022`. Port hii haifanyi hivyo, kwa sababu
  ingehitaji mteja anayotoa kwanza toleo lisilojulikana. Chaguo la SDK la
  `supportedProtocolVersions` chaguo
- **`-32020` na `-32021` kwenye uchunguzi.** Hakuna rika lililogandishwa linalotuma hayo, kwa hiyo namna
  SDK inavyoyashughulikia haikujaribiwa.
- **Umma `npm ci`.** lockfile hurekodi proksi ya ndani ya npm ambayo
  lockfile nyingine zilizowasilishwa hutumia. `npm ci` kutoka kwenye sajili ya umma hakukujaribiwa
  .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->