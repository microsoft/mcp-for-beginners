# Utafutaji wa nyaraka na mipango ya kujifunza kwa kutumia MCP

Tumia SDK rasmi ya Python ya MCP kutafuta nyaraka na kuunda
mpango wa masomo wa wiki baada ya wiki. Matukio yote mawili ya mstari wa amri huendeshwa dhidi ya seva halisi ya ndani ya
MCP kwa chaguomsingi, bila vitambulisho vya kuingia au ufikiaji wa mtandao baada ya usakinishaji.
Wateja hao hao pia hutumia ncha za mbali za Streamable HTTP.

Somo hili linalenga [Uainisho wa MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Suluhisho hili linaunga mkono [hali ya nyaraka](../../README.md), zoezi la
kiwango cha kati linalokadiriwa kuchukua dakika 45–90 bila kujumuisha usanidi. Kamilisha
huu [utangulizi wa mteja](../../../../03-GettingStarted/02-client/README.md)
kwanza. Mteja anaomba utafutaji; seva ya ndani hutoa seti ndogo,
iliyopangwa kwa uangalifu ya marejeleo. Mwongozo ulio hapa chini unaunganisha kwenye seva ya ndani
kupitia HTTP ya Streamable kwa kutumia `--server`. Bila `--server` (au kwa kutumia
`--server demo`), mteja huwasha seva ya ndani na kuwasiliana kupitia
ingizo na matokeo ya kawaida (stdio) badala yake.

## Mahitaji ya awali na usakinishaji

Tumia Python 3.10 au toleo la baadaye. Sampuli hii ilijaribiwa kwa Python 3.13.17 na
`mcp==2.3.0`. Kutoka kwenye saraka hii:

```shell
python -m venv .venv
```

Washa mazingira:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Hakuna modeli ya Azure OpenAI, kitambulisho cha Azure, au utumaji unaolipiwa unaohitajika.

## Anzisha seva ya nje ya mtandao

Kutoka kwenye saraka hii, anzisha onyesho kwenye loopback katika terminali iliyoamilishwa:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Iache ikiendelea kufanya kazi wakati wa mazoezi, na endesha amri za mteja zilizo hapa chini kwenye
terminali ya pili iliyowashwa katika saraka hiyo hiyo. Simamisha seva kwa Ctrl+C
ukimaliza. Loopback hupokea miunganisho kutoka kwa mashine yako pekee; onyesho hili
halina uthibitishaji na si usanidi wa matumizi ya uzalishaji.

## Hali ya 1: Tafuta nyaraka

Tekeleza utafutaji shirikishi:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Ingiza `Azure Functions`, `Key Vault`, au `MCP`; ingiza `exit` au `quit` ili kusitisha.
Kwa hoja moja inayoweza kurudiwa:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Hiyo `demo_server.py` seva hutoa `microsoft_docs_search` zana kwa kutumia
`MCPServer`. Hutafuta seti ndogo ya marejeleo yaliyochaguliwa kwa uangalifu na kuweka lebo kwa
kila jibu `OFFLINE DEMO`; haijifanyi kuwa inapata maudhui ya Learn ya moja kwa moja.
Mada isiyolingana hutoa ujumbe wazi wa "Hakuna marejeleo ya ndani yanayolingana".
Kwa amri ya swali moja, tarajia `MCP 2026-07-28: server discovery verified.`
na `OFFLINE DEMO` matokeo yaliyo na URL ya muhtasari wa Azure Functions.

## Hali ya 2: Tengeneza mpango wa masomo

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Acha kutoa hoja ili uweke mada na muda kwa njia shirikishi. Muda ni
wiki 1–12 pekee ili kuweka kikomo kwa maombi ya mbali. Mteja hutafuta
misingi katika wiki ya 1, mafunzo katika wiki za kati, na mradi/mapitio katika
wiki ya mwisho. Mpango wa wiki moja huanza kwa misingi.

Matokeo yanajumuisha sehemu moja kwa kila wiki na maudhui ya nyaraka za zana,
ikiwemo URL zozote za chanzo. Huu ni mpango wa utafutaji wenye matokeo yanayojirudia kwa uhakika, **siyo**
jibu lililozalishwa na LLM au silabasi ya uidhinishaji iliyothibitishwa. Matokeo yanaweza kujirudia
katika wiki tofauti; onyesho la nje ya mtandao lina marejeleo machache tu kimakusudi. Kagua
vyanzo na ubadilishe mazoezi kulingana na malengo yako ya kujifunza.
Kwa amri iliyo hapo juu, angalia kama kuna `# Study plan: Azure Functions` na sehemu
`## Week 1` hadi `## Week 4`.

## Utatuzi wa matatizo

- **`No module named mcp`:** Washa mazingira pepe na utekeleze tena
  amri za usakinishaji zilizo hapo juu kwa kutumia `python` kitekelezi hicho hicho.
- **Uanzishaji umezuiwa katika PowerShell:** Tumia
  mkalimani wa mazingira pepe moja kwa moja kwa kutumia `-m pip` kwa usakinishaji na kwa amri zote mbili za seva
  na mteja zilizo hapo juu, ukibadilisha `python` na `.\.venv\Scripts\python.exe`.
- **Hakuna marejeleo ya ndani yanayolingana:** Jaribu `Azure Functions`, `Key Vault`, au `MCP`.
  Onyesho la nje ya mtandao halitafuti mada zozote kiholela.
- **Ugunduzi wa mbali unashindwa:** Angalia URL na toleo linalotumika na mtoa huduma.
  Tumia tu `--legacy-server` kwa makusudi kwa sehemu ya mwisho ya zamani; haithibitishi
  usaidizi wa itifaki ya sasa.
- **Zana ya utafutaji haipo:** Thibitisha kuwa seva iliyochaguliwa inatoa
  `microsoft_docs_search`; si kila seva ya MCP hutoa zana hiyo.
- **Ugunduzi wa ndani wa stdio unazidi muda uliowekwa:** Kwenye Windows yenye Python 3.13.14 na
  `mcp==2.3.0`, onyesho chaguomsingi lilizidi muda uliowekwa wakati wa `server/discover` katika mojawapo ya
  mazingira. Kuweka `$env:PYTHONUNBUFFERED = "1"` katika PowerShell kuliruhusu
  baadhi ya miito ya stdio kufanikiwa katika mazingira hayo, lakini hakukuondoa kila
  muda uliowekwa. Tumia [seva ya HTTP ya loopback](#start-the-offline-server) badala yake
  ikiwa mwito bado unashindwa. Matokeo yanaweza kutofautiana kulingana na usanidi mwingine.

## Seva za kisasa za mbali

Chagua endpoint yako ya kisasa mwenyewe kwa kutumia `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Hiyo [seva ya nje ya mtandao](#start-the-offline-server) iliyo hapo juu ni mfano mmoja. Iweke ikiwa
imefungwa kwenye loopback; haina uthibitishaji.

Mteja hutumia **MCP 2026-07-28** waziwazi. Hutuma `server/discover`,
huthibitisha thamani ya seva ya `supportedVersions`, hutumia matokeo hayo, huorodhesha zana, na
kisha huita `microsoft_docs_search`. Hali ya tarehe ya SDK pekee inaweza kuanzisha ugunduzi
ndani ya kifaa, kwa hiyo kutaja wazi `send_discover` ni muhimu wakati wa kukagua seva.
Hakuna utaratibu wa kisasa unaoitwa `initialize` wa kuanzisha muunganisho. SDK hutoa metadata kwa kila ombi
na vichwa vya uelekezaji vya HTTP, ikijumuisha `Mcp-Method` na `Mcp-Name` kwa miito ya zana.

Ugunduzi uliokataliwa husababisha mchakato kuisha kwa msimbo wa kutoka usio sifuri. Mteja kamwe
haushushi kiwango kiotomatiki. Maudhui ya maandishi hayachukuliwi kuwa JSON; matokeo yenye muundo pekee
huserialishwa, na hitilafu za zana, matokeo matupu, na maudhui yasiyo ya maandishi yasiyoungwa mkono
hushindwa waziwazi badala ya kugeuka kuwa mpango wa masomo uliofanikiwa.

## Microsoft Learn: Utangamano dhahiri na mifumo ya urithi

Mnamo **3 Desemba 2026**, ombi halisi la SDK kwa
`https://learn.microsoft.com/api/mcp` ilirudisha
`Method 'server/discover' is not available.` Utafutaji wa moja kwa moja na mpango wa wiki mbili
ilifanikiwa tu kwa ushirikiano wa wazi na mifumo ya zamani, ikijadiliana kuhusu **2025-06-18**.
Hilo si ushahidi kwamba huduma ya nje inasaidia MCP 2026-07-28.

Huo [uchunguzi wa waya wa tarehe 5 Desemba](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
huhifadhi hitilafu ya kisasa ya ugunduzi na utaratibu tofauti wa kuanzisha mawasiliano wa mfumo wa zamani/katalogi
orodha. Waliona tena tarehe 2025-06-18, bila kutumia zana yoyote. Rekodi hizi za tarehe
zinakamilisha, badala ya kuchukua nafasi ya, uchunguzi wa tarehe 3 Desemba.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Hizi ni simu za mtandao za kusoma pekee. `--legacy-server` huchapisha
toleo lililokubaliwa kwa kweli kwenye stderr na huhitaji endpoint iliyochaguliwa waziwazi. Itumie tu wakati
unakusudia kujaribu seva ya nje ya zamani, si kuthibitisha usaidizi wa kisasa.
Mtoa huduma akisasisha, ondoa bendera hiyo na utekeleze tena ukaguzi mkali wa ugunduzi.
Hakuna ufunguo wa API wala akaunti ya Azure inayohitajika kwa hoja hizi za Learn.

## Uthibitishaji wa nje ya mtandao unaoweza kurudiwa

Kutoka kwenye mzizi wa hazina, baada ya kusakinisha mahitaji ya sampuli hii:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Majaribio huanzisha halisi `MCPServer` matukio, hutumia kilichosakinishwa `Client`, na
Majaribio ya HTTP hukagua maombi yaliyotumwa kweli
kupitia loopback: ugunduzi, kuorodhesha zana/na kuziita, metadata ya toleo,
`Mcp-Method`, `Mcp-Name`, na kutokuwepo kwa ujumbe wa kuanzisha au kichwa cha kipindi
kichwa. Pia hujaribu michakato midogo ya CLI, chaguo-msingi la stdio, maudhui ya kila wiki
vikomo vya ingizo, na upitishaji wa makosa. Haviwasiliani na huduma za wingu.

Majaribio ya nje ya mtandao hayathibitishi kwamba VS Code, watoa huduma walioidhinishwa, au
utekelezaji wa wingu wa wahusika wengine unaunga mkono marekebisho lengwa.

## Hali ya 3: Nyaraka ndani ya kihariri

Kwa usanidi asilia wa Copilot, angalia `mcpServers` mfano katika
[mwongozo wa ndani ya kihariri](../scenario3/README.md). Faili ya usanidi inayoambatana
[ya usanidi](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) hutumia inayodhibitiwa na kihariri `servers`
umbizo kwa ajili ya uoanifu na Local harness zilizopo pekee; usilitumie kwa matumizi asilia ya
workspace-root `.mcp.json`. VS Code hushughulikia uoanifu wake wa itifaki, kwa hivyo
usanidi pekee hauthibitishi usaidizi kwa toleo lengwa.

## Vyanzo

- [SDK rasmi ya Python katika v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Utekelezaji wa mteja](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Utekelezaji wa ugunduzi wa kipindi](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [Udhibiti wa matoleo wa MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Seva ya MCP ya Microsoft Learn](https://github.com/MicrosoftDocs/mcp)

## Nini kinafuata

Rudi kwenye [uchunguzi kifani](../../README.md#check-your-understanding) ili kulinganisha
utafutaji wa ndani na wa mbali, au jaribu chaguo la [tawi la VS Code](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->