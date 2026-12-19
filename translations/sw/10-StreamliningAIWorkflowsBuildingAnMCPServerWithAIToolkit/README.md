# Tengeneza mtiririko wa kazi wa MCP ukitumia Microsoft Foundry Toolkit

Somo lililotangulia la mfululizo: [Moduli ya 07: Mafunzo kutoka kwa watumiaji wa awali](../07-LessonsfromEarlyAdoption/README.md).
Tumia dhana zake za MCP kwa wakala wa kivinjari, seva ya hali ya hewa na mtiririko wa kazi wa
Git iliyoidhinishwa/wa kihariri.
Somo hili linalenga [Maalum ya MCP ya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Huu ni upanuzi wa **kiwango cha kati** wa njia ya wanaoanza. Kamilisha
masomo ya awali kuhusu wateja, seva na zana za MCP kwanza. Kila zoezi la maabara huchukua
**dakika 45–90**, bila kujumuisha usanidi wa programu, upakuaji na utoaji wa rasilimali zozote za
wingu. Mazoezi ya maabara hujengana; ukurasa wa Inspector ni
marejeo ya hiari yanayotumiwa na Maabara ya 2–4.

Wakala ni **programu** inayotumia modeli na zana kutekeleza
kazi. Seva mwenyeji **huendesha wakala, mteja wa MCP** huunganisha na **mteja** seva, na seva hutoa uwezo kama vile zana. Zana hutekeleza
**operesheni; rasilimali hutoa data; kidokezo hutoa kiolezo cha ujumbe kinachoweza kutumiwa tena. Uwekaji**, huwa na
wa seva ni mfano wa modeli uliopewa jina na mtoa huduma wako.
Kwa mfano, wakala wa Python wa maabara ya kivinjari ndiye mwenyeji, **ni** mteja, na adapta ya kivinjari ndiyo seva.
stdio `mcp.Client` huunganisha mteja na seva ya ndani kupitia ingizo na towe la kawaida.
Streamable HTTP hutumia maombi ya HTTP badala yake;
**ni anwani ya** loopback ya kompyuta ya sasa, si anwani ya mtandao wa umma.
Njia ya mafunzo `127.0.0.1` Maabara
Utajifunza nini

## Sampuli inayoweza kuendeshwa

| 1: Chunguza modeli na mawakala | Linganisha uwekaji wa seva, tengeneza vidokezo na utambue mwenyeji | mteja |
| --- | --- | --- |
| [na mpaka wa seva](lab1/README.md) | Hakuna seva ya MCP katika zoezi hili linalotumia kiolesura pekee/2: Unganisha wakala wa kivinjari/Gundua zana, otomatisha Chromium na tafsiri miito ya zana kwa mtoa huduma wa modeli | Adapta ya kivinjari na wakala |
| [3: Tengeneza seva ya hali ya hewa](lab2/README.md) | Chapisha zana zenye aina, rasilimali na vidokezo; tatua hitilafu za stdio na HTTP | [Sampuli ya hali ya hewa](lab2/code/README.md) |
| [4: Ototamisha mtiririko wa kazi ya uendelezaji](lab3/README.md) | Idhinisha uundaji wa nakala kutoka GitHub na uzinduzi wa vihariri; jaribu bila mabadiliko ya nje | [Sampuli ya Git](lab3/code/weather_mcp/README.md) |
| [ya kihariri](lab4/README.md) | Video na picha za skrini za | [warsha ya awali/zilitangulia uhamishaji huu. Tumia msimbo na amri zilizojumuishwa badala ya](lab4/code/github_mcp_server/README.md) |

kuunda upya faili za violezo vya zamani vya Toolkit. [Matoleo na mahitaji ya awali](https://youtu.be/r34Csn3rkeQ) Msingi unaoweza kurudiwa ni CPython
SDK ya Python ya MCP
SDK ya Python ya OpenAI

## Playwright

debugpy **3.13.17**, pytest **2.3.0**,
na Inspector ya hiari **3.65.0**, yenye Node.js **1.65.2**, 26.14.0 LTS **1.8.22**,
Pini za mtoa huduma wa modeli na maktaba ya kivinjari ni matoleo yaliyopo yaliyojaribiwa, **9.2.0**, si madai kwamba ni vifurushi vipya zaidi vilivyochapishwa. **2.18.0** Sakinisha Python na Git kwanza. Kwa mazoezi ya kuona, sakinisha VS Code, **viendelezi vya Python na Python Debugger, pamoja na**.
Microsoft Foundry Toolkit
GitHub Copilot ni ya hiari. Hakuna rasilimali au kitambulisho cha Azure kinachohitajika kwa

mtiririko chaguomsingi wa kivinjari
na hali ya hewa au majaribio otomatiki.
[Microsoft Foundry](https://github.com/microsoft/foundry-dev-tools).
ndilo jina la sasa la bidhaa. Lebo za kiolesura cha Toolkit na
upatikanaji wa mtoa huduma hutegemea toleo la kiendelezi na akaunti. Jina la/uwekaji wa modeli ni la rasilimali yako; usibadilishe jina la modeli kwa jina lililo kwenye

**picha ya skrini ya zamani. Wakala wa hiari hutumia** Azure OpenAI katika API ya v1 ya Microsoft Foundry Models
kwenye
, si kituo cha mwisho cha GitHub Models kilichostaafishwa wala API ya onyesho la awali iliyopitwa na wakati.
Sakinisha na ujaribu moduli nzima
[Tekeleza amri hizi za PowerShell kutoka saraka hii. Njia fupi ya mazingira pepe](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
huepusha kikomo cha zamani cha urefu wa juu wa njia katika `/openai/v1/`utegemezi.

## Tumia mazingira mapya badala ya kutumia tena mkalimani wa mradi mwingine.

Tarajia idadi fulani ya majaribio na kusiwe na hitilafu. Uendeshaji chaguomsingi wa wakala huzindua
Chromium, hutembelea ukurasa uliounganishwa na kuchapisha `pywin32` kwa kutumia
iliyo sawa na

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

. Haiiti modeli.
Kwenye macOS `resultType: "complete"` na Linux, tumia
`structuredContent.title` , njia fupi kama vile `MCP browser lesson`, na ya mazingira hayo
; mahitaji ya mfumo wa Linux ya Playwright yanaweza kuhitaji/Faili za kufunga zilizowekwa kwenye hazina hurekodi matoleo halisi ya utegemezi na heshi. Kama `python3`mbadala wa pip, sakinisha uv `/tmp/mcp10-env`kisha utekeleze:
Haya ni masomo yanayoendeshwa kutoka kwenye msimbo chanzo, si usambazaji wa Python uliosakinishwa. Ikiwa `bin/python`mwenyeji wa kifurushi hapatikani, tumia kioo kilichoidhinishwa au tatua
`python -m playwright install --with-deps chromium`.

tatizo la TLS; usizime uthibitishaji wa cheti. Tazama
usanidi wa Inspector **0.13.10** kwa njia yake ya hiari ya kujenga kutoka kwenye msimbo chanzo.

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Kubadilisha utegemezi
Hakikisha
, na
[vinaendelea kulingana. Baada ya](inspector/README.md) mabadiliko ya utegemezi yaliyokusudiwa, tumia toleo la uv lililoandikwa ili kutengeneza upya

### faili zote mbili za kufunga kutoka kwenye saraka hii:

Sasisha msingi wa matoleo hapo juu inapohitajika. Mtiririko wa kazi wa uthibitishaji wa Sample `pyproject.toml`, `uv.lock`hukagua kuwa faili ya manifest inalingana na `requirements.lock` na kwamba mahitaji yaliyohakikiwa kwa heshi yanalingana na uhamishaji uliogandishwa. Kisha hujaribu njia
zote mbili za usakinishaji zilizoandikwa katika mazingira tofauti safi, ikijumuisha majaribio ya mteja
na seva ya HTTP ya ndani

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

na mtiririko chaguomsingi wa wakala wa kivinjari wa ukurasa wa ndani. Ukaguzi huu
hauthibitishi ufikiaji wa hiari wa modeli ya moja kwa moja, kuingia kwa Azure au uandishi wa nje kwenye GitHub. `uv.lock` Elewa muunganisho
Katika mifano hii, ugunduzi humwezesha mteja kujifunza utambulisho wa seva,
matoleo yanayotumika na uwezo. Mteja hutumia/ikifuatiwa na
, huthibitisha jibu lenye aina maalum,
kisha hulitumia. Hili huruka akiba ya ugunduzi ya kubuni iliyojazwa na

## hali ya toleo lililobainishwa wazi. Hukagua toleo lililotangazwa na kamwe haishuki

kurudi kwenye
. SDK 2.3.0 hushughulikia toleo kwa kila ombi, uwezo wa mteja,
`Client(..., mode="2026-07-28")` na metadata ya utambulisho, vichwa vya HTTP
`client.session.send_discover("2026-07-28")`, utambulisho wa seva,
vidokezo vya akiba na
. Kila ombi la HTTP hujitosheleza; mifano
haitumii `initialize`, SSE inayoweza kuendelea tena, wala hali ya muunganisho fiche.
Majaribio hutumia njia za SDK kwa zana, rasilimali na vidokezo. Hutumia `Mcp-Method`/`Mcp-Name` hali ya hewa ya kubuni, hazina ya Git ya muda ya ndani, mwito wa kihariri uliorekodiwa
na majibu ya mtoa huduma yaliyoigizwa. Hayatengenezi hazina za GitHub, `resultType`hayafungui kihariri, hayapelekwi Azure wala kusababisha gharama za modeli.
Unganisha na upeleke kwa usalama `Mcp-Session-Id`Pendelea stdio kwa zana za kompyuta za mezani. HTTP hufungamana tu na

; orodha ya kuruhusu ya Host
na Origin imewezeshwa. Wakala mwenyeji wa wingu hawezi kufikia anwani yako ya loopback
ya ndani. Seva za HTTP za maabara hazina uthibitishaji na si huduma za
uzalishaji. Usizifichue kupitia handaki za umma au kubadilisha anwani ya kufungamana

## kuwa

kama njia ya mkato. `127.0.0.1`Kwa matumizi ya uzalishaji, tekeleza TLS, uidhinishaji wa MCP wenye tokeni zilizofungwa kwa hadhira,/ruhusa za zana kwa kila mtumiaji, orodha ya wazi ya asili zinazoruhusiwa, vikomo, muda wa kuisha,
na wafanyakazi waliotengwa. Usisambaze vitambulisho vya mtoa huduma kwa seva za MCP au
kukubali maandishi ya ukurasa wa seva kama mamlaka ya kutekeleza mabadiliko. Kagua
mbinu bora za usalama za MCP
kabla ya kupeleka. `0.0.0.0` Utatuzi wa matatizo

Ikiwa
si 3.13.17, sakinisha toleo hilo na uunde upya mazingira
kabla ya kusakinisha faili ya kufunga.
Ikiwa Chromium haijasakinishwa, endesha tena amri ya/amri
[kwa kutumia mkalimani yuleyule](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
aliyetumika kuendesha wakala.

## Ikiwa lango la 3001 tayari linatumika, simamisha seva nyingine kabla ya kuanzisha

- inayofuata, au weka `python --version` na usasishe URL ya mteja.
  Ikiwa
- muda wake umeisha, kagua toleo la Python, mazingira na `playwright install chromium` hitilafu za seva. Uendeshaji haujafaulu hadi ugunduzi ukamilike.
  Jaribio linalotumia kifaa cha majaribio halithibitishi kuwa mtoa huduma wa moja kwa moja, uundaji wa nakala ya GitHub, `$python` au mwenyeji wa kompyuta ya mezani unafanya kazi. Fuata hatua za hiari za moja kwa moja za kila maabara kivyake.
- Hatua zinazofuata
  Anza na `PORT` Maabara ya 1
- . Baada ya Maabara ya 4, endelea kwenye `server/discover` Moduli ya 11: Mazoezi ya vitendo ya seva za MCP.
  Endelea
- sasa
  .

## .

. [.](lab1/README.md).
[.](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->