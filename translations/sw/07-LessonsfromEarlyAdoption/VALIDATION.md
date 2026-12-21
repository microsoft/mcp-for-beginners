# Ushahidi wa uthibitishaji wa Moduli 07

**Imekaguliwa:** 2026-12-03. **Wigo:** chanzo cha Kiingereza na Python mpya ya eneo husika
sampuli chini ya `07-LessonsfromEarlyAdoption` pekee. Rekodi hii haithibitishi
moduli nyingine, nakala zilizotafsiriwa, seva za nje, au uwekaji katika mazingira ya uzalishaji.

## Matokeo

Seva na mteja wa Python waliobadilishwa hufanya kazi dhidi ya rasmi
`mcp==2.3.0` kifurushi. **Majaribio tisa ya muunganisho yalifaulu** baada ya kurejesha
vitegemezi vya moja kwa moja vilivyobandikwa katika mazingira mapya. Yanajaribu
michakato halisi ya stdio na maombi ghafi ya kisasa, si SDK ya kuigwa.

Matukio matatu ya biashara ni ya mfano. Matokeo ya wateja yaliyodaiwa hapo awali
na uhakikisho wa utiifu havikuungwa mkono na ushahidi katika
makala na yameondolewa. Matokeo halisi ya wateja bado **HAYAJATHIBITISHWA**.

## Ushahidi wa matokeo na masuluhisho

Viungo vya chanzo asili vilivyo hapa chini vimebandikwa kwenye msingi uliokaguliwa,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`, si kwenye tawi linalobadilika.

| Tokeo | Ushahidi asili | Suluhisho na ushahidi |
| --- | --- | --- |
| 07-01: Watumiaji na matokeo ya nambari yasiyo na vyanzo | [Dai la matokeo](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) linadai kupunguza gharama kwa 30% na kuboresha uthabiti kwa 45%; [dai la fedha](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) linadai uwekaji wa programu ulioharakishwa kwa 40%. Hakuna utafiti, mteja aliyetajwa, mkusanyiko wa data, au mbinu ya upimaji inayoambatana na takwimu hizo. | **HAIJATHIBITISHWA**, si matokeo yaliyopimwa. [README.md](README.md) sasa inatambua matukio yaliyobuniwa, inahifadhi mafunzo ya kikoa chake, na inaeleza jinsi matokeo yanavyoweza kupimwa. Hakuna takwimu mbadala za utendaji zilizotolewa. |
| 07-02: Kipande cha Python si mfano unaoweza kutekelezwa wa SDK rasmi | [Uingizaji na vishughulikiaji vya asili](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) vinatumia `modelcontextprotocol.create_server`, `ServerConfig`, pamoja na vishughulikiaji vya programu ambavyo havijafafanuliwa. Katika mazingira safi ya SDK rasmi, `find_spec("modelcontextprotocol")` iliingizwa `None`; `mcp.server.mcpserver.MCPServer` kwa mafanikio. | Imebadilishwa na [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) na [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), kwa msingi wa [mfano rasmi wa usajili](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), pamoja na majaribio halisi ya stdio. |
| 07-03: Kipande cha huduma za afya na uhakikisho wa utiifu havina msingi unaoweza kutekelezwa | [Kipande asili cha C# kipande](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) kinatumia `MCPHostClient`, `EncryptionLevel.Medical`, na `HIPAACompliantAuthProvider` bila utekelezaji wa mradi wa kifurushi/, kisha kinadai utiifu kamili wa HIPAA. | Kimebadilishwa na zana ya marejeo ya huduma za afya ya kubuni iliyotekelezwa. Umuhimu wa kimatibabu na utiifu bado **HAIJATHIBITISHWA**; hakuna tathmini ya kimatibabu au kisheria iliyofanywa. Hakuna dai kwamba kipande kilichoondolewa kilikusanywa. |
| 07-04: Kipande cha fedha hakina utekelezaji unaoweza kutekelezwa | [Kipande asili cha Java](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) kinarejelea `org.mcp`, `SOCCompliantAccessControl`, na watoa huduma mahususi wa programu bila msimbo wa chanzo au faili ya maelezo ya ujenzi. | Kimebadilishwa na hesabu ya desimali yenye mipaka kupitia MCP. Majaribio yanajumuisha matokeo yanayojulikana, uwezekano sifuri/na kamili pamoja na urejeshaji, kiwango cha juu cha hasara, kuzungusha nusu senti, na ingizo batili. Ukusanyaji wa Java wa kipande cha zamani **HAUJATHIBITISHWA**; hakukuwa na mradi kamili wa Java katika moduli hii. |
| 07-05: Mifano iliyoundwa upya ya Playwright na Azure si utekelezaji unaoweza kutekelezwa wa wachapishaji | [Msimbo asili wa kivinjari](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) unatumia `createServer` kutoka `modelcontextprotocol`; [sehemu ya Azure](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) inaonyesha upangishaji unaosimamiwa na `mcp.microsoft.com/v1` rasilimali maalum bila utekelezaji. | Imebadilishwa na viungo vya vyanzo vya wachapishaji na mipaka mahususi ya majaribio. Chanzo cha [Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) kinabainisha kifurushi chake halisi. Chanzo cha [Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) kinatofautisha zana za huduma na upangishaji wa mbali. Hakuna utekelezaji wa nje ulioendeshwa. |
| 07-06: Maelekezo ya usanidi yana vifurushi visivyolingana na mwongozo wa zamani wa seva | [Mwongozo wa awali wa muuzaji](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) unaelekeza usanidi wa VS Code kwenye `settings.json`; mistari ya 278, 319, na 338 ina majina ya zamani ya vifurushi vya MarkItDown, Playwright, na Dev Box. | [Mwongozo uliosasishwa](microsoft-mcp-servers.md) unaunganisha mwongozo wa sasa wa seva pangishi na ushahidi wa wachapishaji uliobandikwa. Majina sahihi yaliyorekodiwa ni Python `markitdown-mcp`, npm `@playwright/mcp`, na yaliyotajwa kwenye orodha ya saraka `@microsoft/devbox-mcp`. Usakinishaji bado **HAUJATHIBITISHWA**; amri za kubofya mara moja zisizobandikwa ziliondolewa badala ya kubadilishwa kimyakimya. |
| 07-07: Amri ya zamani ya Foundry si mwongozo wa huduma ya sasa | [Usanidi asili wa Foundry](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) husakinisha utekelezaji wa majaribio unaotegemea Git. | Taarifa ya [mchapishaji](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) inaweka wazi kuwa maelezo hayo yamepitwa na wakati na kuwaelekeza wasomaji kwenye onyesho la mbali. Mwongozo sasa unahifadhi tofauti hiyo. Upatikanaji wa onyesho na usaidizi wa itifaki bado **HAIJATHIBITISHWA**. |
| 07-08: Maelezo ya seva za nje yanatia chumvi kuhusu uoanifu na matokeo | [Muhtasari asili](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) unadai athari katika ulimwengu halisi bila vipimo; [simulizi la kivinjari](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) linadai jaribio lililotengenezwa lilifaulu mara ya kwanza bila kifaa kinachoweza kutekelezwa. | Kila muunganisho wa nje sasa una mpaka wa wazi wa **HAIJATHIBITISHWA** utekelezaji wa itifaki/Maelezo ya vyanzo si matokeo ya ugunduzi, vyeti vya usalama, au ushahidi wa tija iliyopimwa. Sifa ya blogu ya SQL ambayo haikupatikana na simulizi zisizoungwa mkono ziliondolewa. |

Haya ni matokeo kuhusu nyaraka na uwezo wa kuzalisha upya sampuli. Rekodi hii
haichapishi taarifa za faragha za udhaifu wala kudai kufanya tathmini kamili ya
usalama.

## Vyanzo na ukaguzi wa matoleo

URL ya [vipimo vya hivi karibuni](https://modelcontextprotocol.io/specification/latest)
ilielekeza upya kwa `2026-07-28.md` wakati wa ukaguzi huu. Rekodi ya mabadiliko ya
[toleo maalum](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
inafafanua maombi yasiyo na hali, ugunduzi, metadata ya matokeo, sehemu za akiba, na mabadiliko ya misimbo ya hitilafu yaliyotumiwa na majaribio.
mabadiliko ya misimbo ya hitilafu yaliyotumiwa na majaribio.

Lebo rasmi ya SDK ya Python `v2.3.0` ilipatikana kupitia API ya marejeo ya Git ya GitHub
kwenda kwenye commit `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
Kifurushi kilichosakinishwa kiliripoti toleo `2.3.0`. Viungo vya vyanzo vya usajili, vidokezo,
ugunduzi, na upitishaji viko kwenye [README ya sampuli](samples/python/README.md).
Vifaa vya kikoa na fomula ni msimbo wa kufundishia wa asili.

Maelezo ya uwezo wa nje yalikaguliwa kulingana na vyanzo hivi vya wachapishaji:

| Hifadhi ya mchapishaji | Toleo lililokaguliwa | Chanzo |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Saraka](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) na [README ya Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README ya MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Taarifa ya kuacha kutumia](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Maelezo ya Dev Box, SQL, na Microsoft 365 Agents Toolkit yanahusishwa na
saraka ya Microsoft, wala si uchunguzi wa utekelezaji wake.
Hakuna dai kwamba mojawapo ya miunganisho kumi ya nje iliendeshwa.

## Rudia ukaguzi wa eneo husika

Kutoka kwenye mzizi wa hazina katika PowerShell:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

Katika utekelezaji uliorekodiwa, mazingira pepe yaliwekwa kwenye hifadhi ya
vitu vya kipindi badala ya kuingizwa kwenye hazina. Amri zilitumia njia kamili ya
kitekelezaji cha Python cha mazingira hayo; toleo lenye njia ya kulinganisha hapo juu ndilo
mtiririko sawa wa kazi kwa wachangiaji.

| Ukaguzi | Matokeo yaliyoonekana |
| --- | --- |
| Mazingira ya utekelezaji | Windows x64, CPython `3.13.17` |
| Urejeshaji mpya wa vitegemezi | Msimbo wa kutoka 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Msimbo wa kutoka 0; `No broken requirements found.` |
| Ukusanyaji wa Python | Msimbo wa kutoka 0 |
| Pytest | Msimbo wa kutoka 0; `9 passed` |
| Mteja aliyerekodiwa | Msimbo wa kutoka 0; sehemu zilizoonekana hapa chini |
| Ukaguzi wa Markdown | Msimbo wa kutoka 0; CLI `0.24.2`, injini `0.42.2` |

Sehemu za mteja zilizoonekana (dondoo, si matokeo kamili):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Majaribio ya [muunganisho](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) yanathibitisha:

- Ugunduzi halisi kutoka kwa seva huku uhifadhi wa akiba ukiwa umezimwa, ukifuatiwa na ukaguzi wa uwezo wenye aina maalum, zana, rasilimali, na vidokezo.
  Ukaguzi wa uwezo wenye aina maalum, zana, rasilimali, na vidokezo.
- Mada zote mbili za usaidizi na viashiria vya ukaguzi wa binadamu, kifaa kisichobadilika cha huduma za afya,
  na `"12.00"` matokeo ya hasara inayotarajiwa.
- Matukio matano ya mipaka ya fedha, yakiwemo uwezekano sifuri/na kamili, mipaka ya hasara, kiwango cha juu cha
  hasara, na tabia ya kuzungusha nusu kwenda juu kwenye nusu senti.
- Hitilafu wazi kwa/ukosefu wa hoja za kifaa na thamani kumi na nne batili za
  fedha, ikijumuisha zisizo na ukomo, hasi, nje ya masafa,
  usahihi wa ziada, aina isiyo sahihi, nukuu ya kisayansi, na ingizo lenye mstari mpya mwishoni.
- Hitilafu ya JSON-RPC ya rasilimali isiyopatikana `-32602`.
- Mteja kamili uliorekodiwa kama mchakato tofauti.
- Ugunduzi na uorodheshaji ghafi wa stdio **bila uanzishaji**, matokeo yanayohitajika
  na sehemu za akiba, metadata ya utambulisho wa seva, na toleo lisilotumika `-32022`.

Maombi ghafi hayategemei usanifishaji wa mteja wa kiwango cha juu.
Huu si upimaji kamili wa ulinganifu wa itifaki.

## Ukaguzi huru kwa Inspector CLI

Tarehe 2026-12-03, Inspector CLI rasmi iliripoti toleo `2.17.0` na
iliorodhesha na kuita zana za seva mpya kwa mafanikio katika hali ya **kisasa** .
Nakala ya chanzo ya kusoma tu ilithibitishwa kwenye
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js iliripoti `v26.14.0`. Huu ni ushahidi wa **CLI iliyojengwa kutoka kwenye chanzo**,
si kifurushi cha npm kilichochapishwa, kiolesura cha kivinjari, au ukaguzi wa mti wa Inspector.

Miito yote miwili ilitoka kwa mafanikio. `tools/list` ilirudisha zana tatu:
`lookup_support_article`, `get_training_case`, na `estimate_demo_expected_loss`.
Kuita `estimate_demo_expected_loss` kulirudisha `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, na `formula_version="demo-el-v1"`.

Amri zilizo hapa chini zinatumia mazingira yale yale ya Python kama hapo juu. Weka `$node` kwenye
kitekelezaji cha Node, `$inspector` kwenye
`clients\cli\build\index.js`ya muundo wa chanzo, na `$artifacts` kwenye saraka ya muda ya faragha iliyopo
yenye `inspector-client.json` pamoja na `{}`. Mipangilio na hali hubaki
katika saraka hiyo ya muda, si kwenye usanidi wa Inspector wa mtumiaji mwingine.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` huhifadhi ingizo za desimali kama mifuatano badala ya kutegemea
ufunguo/ubadilishaji wa thamani. Kila amri huanzisha mchakato wake wa seva ya stdio.
Utekelezaji uliorekodiwa ulihifadhi faili kamili za JSON za matokeo pamoja na
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, na
`module07-inspector-loss.stderr.log` kwenye hifadhi ya vitu vya kipindi. Matokeo yaliyochanganuliwa
yalikaguliwa ili yawe na zana tatu haswa na matokeo ya mafanikio ya hasara inayotarajiwa ya kubuni
ya `"12.00"`.

Hii inaongeza ushahidi wa wateja mbalimbali kwa seva ya eneo husika pekee. Hailatibi
miunganisho ya nje, HTTP, mtiririko wa kazi wa kiolesura, au ulinganifu kamili wa itifaki.

## Mipaka na uthibitishaji unaoendelea

**HAIJATHIBITISHWA:** Usafirishaji na vichwa vya HTTP, idhini ya OAuth ya mbali,/uwekaji katika wingu,
mtiririko wa kazi wa kivinjari, miunganisho ya hifadhidata ya EHR,/miito ya watoa huduma,
ufanisi wa kimatibabu, uhalali wa modeli ya hatari, utiifu, marekebisho ya seva za nje,
utekelezaji usio wa Windows, na matoleo ya mazingira ya utekelezaji isipokuwa CPython
`3.13.17`. Hakuna kati ya haya yaliyohitajika au kujaribiwa katika majaribio ya kifaa cha eneo husika.

Vitegemezi vimebandikwa kwa matoleo ya moja kwa moja, si faili kamili ya kufunga vitegemezi vya ndani.
Upatikanaji wa vifurushi siku zijazo na urejeshaji mpya wa mazingira safi vinahitaji ushahidi mpya.
Kufaulu ukaguzi huu hakuthibitishi usasishaji au usalama wa siku zijazo.

Mkataba wa uthibitishaji unajumuisha `requirements-test.txt`, amri ya pytest
hapo juu, na amri ya mteja iliyoandikwa. Iliwasilishwa kwa
mwenye jukumu la CI ya mzizi anayeshirikiana; mabadiliko haya ya moduli pekee hayahariri mtiririko wa kazi wa mzizi
wala kudai kwamba mtiririko huo wa kazi umeendeshwa.

Mabadiliko ya Kiingereza yanayohitaji kutafsiriwa tena kwa kawaida kwa njia ya kiotomatiki:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, na
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Hakuna faili zilizo chini ya `translations/` au `translated_images/` zilizobadilishwa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->