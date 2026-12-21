# Ushahidi wa uthibitishaji

Somo hili linalenga [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tarehe ya uthibitishaji: **2026-12-03 UTC**. Mazingira: Windows x64, yaliyotengwa
**CPython 3.13.17** mazingira pepe, rasmi **mcp 2.3.0**.

## Rudia ukaguzi

Kutoka `11-MCPServerHandsOnLabs/solution`, tumia:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Mazingira pepe yaliundwa kwa kutumia
kifasiri cha CPython 3.13.17 kilichochaguliwa. Vitegemezi vilisakinishwa kwa mafanikio kwa kutumia pip ya kawaida na
uthibitishaji wa cheti baada ya mazungumzo ya TLS ya upakuaji wa vifurushi ya uv kushindwa.
Hakuna vifurushi vya kimataifa au alama za kuruka uthibitishaji wa TLS zilizotumiwa.

## Ushahidi uliobainika

| Ukaguzi | Matokeo na mipaka |
| --- | --- |
| Urejeshaji wa vitegemezi | PASS katika mazingira mapya yaliyotengwa kwa kutumia mahitaji yaliyobandikwa |
| Jumla ya majaribio ya pytest | PASS: **39 yamefaulu, 1 yamerukwa**, na maonyo yakichukuliwa kama makosa (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); hakuna tena maonyo ya kuacha kutumia SDK |
| Ulinganifu wa vitegemezi | PASS: `python -m pip check` inaripoti kuwa hakuna mahitaji yaliyovunjika |
| Ukusanyaji wa Python | PASS: msimbo wa chanzo wa wakati wa utekelezaji na majaribio hukusanywa |
| Ukaguzi wa Markdown | PASS: markdownlint-cli2 0.24.2, faili 17 za Markdown, hakuna tatizo; jedwali refu/mistari ya msimbo imeondolewa kwenye ukaguzi na usanidi maalum wa moduli |
| Mifano ya PowerShell | PASS: vizuizi vyote vya PowerShell vilichanganuliwa kwa kichanganua asili cha PowerShell; amri za nje hazikutekelezwa kwa sababu tu zinachanganulika |
| Uelekezaji wa zana za SDK rasmi | PASS kwa zana zote tano, hali zote mbili za utafutaji, uthibitishaji, hifadhi zilizokataliwa, kughairi na hali za hitilafu za vitegemezi; ugunduzi dhahiri wa waya huthibitisha/kuwa jibu la seva linachukuliwa na toleo lililochaguliwa linathibitishwa |
| JSON-RPC ya Stdio | PASS: ugunduzi, aina za matokeo zinazohitajika, hitilafu ya toleo lisilotumika `-32022`, hitilafu ya rasilimali isiyopatikana `-32602`, MRTR, kumbukumbu za mwendeshaji kwenye stderr, na hakuna arifa ya kumbukumbu ya itifaki hata wakati `logLevel` imetolewa |
| Mpaka wa hifadhidata | PASS kwa kutumia pool iliyoingizwa: muktadha wa mpangaji wa ndani ya muamala, thamani za SQL zilizofungwa, urejeshaji wa muamala/utoaji wa rasilimali wakati wa hitilafu na kughairi |
| Mpaka wa mtoa huduma | PASS kwa kutumia mteja halisi wa HTTP na usafirishaji ulioingizwa: uwekaji, wigo, mwili wa ombi, uthibitishaji wa vekta na hitilafu zilizofichwa taarifa nyeti |
| Mifano ya hati | Dondoo za msimbo wa chanzo wa Python na sintaksia ya/usanidi wa SQL/ukaguzi wa umbo huendeshwa katika jumla ya majaribio ya pytest; haya si utekelezaji wa huduma za nje |
| Inspector 2.17.0 | PASS: ya kisasa `tools/list` na `tools/call` kwa zana zote tano dhidi ya programu halisi ya stdio/kipanga njia chenye vitegemezi vya nje vya majaribio pekee |

Inspector iliundwa kutoka kwenye msimbo wa chanzo rasmi wa toleo la 2.17.0 katika
`2069a1a4d8c777360621f4c90c04017012bd5fae`, kwa kutumia Node.js **26.14.0**.
Huu ni **ushahidi wa mwingiliano wa muundo ulioundwa kutoka kwenye msimbo wa chanzo**, si dai kwamba
kifurushi cha npm kilichochapishwa kilisakinishwa. Mwito wa CLI ulitumia kifasiri cha Python cha programu na
na
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, na
`--connect-timeout 15000`. Kisha kila zana iliitwa kwa kutumia `--method tools/call`,
yake `--tool-name`, na kwa uwazi `--tool-args-json`.

SDK inaweka alama kuwa msaidizi wake wa arifa za kumbukumbu umeacha kutumika (SEP-2577).
Programu haiiti tena msaidizi huo: zana ya ripoti huandika idadi ya safu iliyosafishwa
kupitia moduli ya Python ya `logging` kwenda stderr. Kabla ya mabadiliko haya, jumla ya majaribio
ilitoa ujumbe nne `MCPDeprecationWarning` kutoka kwa mwito wa msaidizi; sasa kwa
maonyo yanayochukuliwa kama makosa, majaribio hupita bila tatizo. Jaribio la waya la stdio huhakikisha
kuwa hakuna `notifications/message` inayotumwa hata ombi linapotoa
`io.modelcontextprotocol/logLevel`, kwamba mstari wa stderr unaonekana, na kwamba hakuna mabadiliko endelevu ya kiwango cha kumbukumbu
yanayofanyika.

### Uthibitishaji upya wa mabadiliko ya kumbukumbu wa 2026-12-04

Jumla ya majaribio iliendeshwa tena tarehe 2026-12-04 UTC kwa CPython 3.13.17 na toleo lililobandikwa
`mcp 2.3.0`. `httpx2` ilisuluhishwa kuwa **2.16.2** badala ya toleo lililobandikwa
**2.17.0**: faharasa ya vifurushi inayoweza kufikiwa ilisimama kwenye 2.16.2 na faili ya PyPI
mwenyeji ilishindwa kuanzisha mazungumzo ya TLS kutoka kwenye mashine hiyo. `mcp 2.3.0` inahitajika tu
`httpx2>=2.10.0`, lakini toleo halisi lililobandikwa la **2.17.0 HAIJATHIBITISHWA** hapa. Hakuna
alama za kuruka uthibitishaji wa TLS au usakinishaji wa kimataifa zilizotumiwa. Inspector **haiku** endeshwa tena kwa
mabadiliko haya ya kumbukumbu; ushahidi wa Inspector hapo juu ulipatikana kabla yake.

## Hitilafu ya urejeshaji wa ugunduzi wa hali isiyobadilika

SDK 2.3.0 hupakia mapema ugunduzi wa kubuni wa `Client(mode="2026-07-28")`;
`session.discover()` na inaweza kuurejesha bila kutuma ombi. Mfano na
majaribio ya itifaki sasa huita `send_discover("2026-07-28")`, huthibitisha jibu ghafi
kama `DiscoverResult`, hulichukua, na hukagua `session.protocol_version`.

Jaribio jipya la urejeshaji wa sehemu ya kuingilia ya mfano lilishindwa kwa mteja wa awali:
halikubaini ombi lolote la ugunduzi. Hufaulu kwa mteja uliorekebishwa kupitia
uelekezaji halisi wa SDK. Ukaguzi maalum wa itifaki, stdio na hati uliripoti
**24 yamefaulu** (wakati huo, pamoja na maonyo manne ya msaidizi wa kumbukumbu wa SDK, ambayo yameondolewa tangu wakati huo):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Jumla ya majaribio iliendeshwa tena na matokeo yaliyo hapo juu. Ushahidi wa awali wa Inspector
bado ni huru; Inspector haikuendeshwa tena kwa marekebisho haya ya mteja wa Python.

## Ambayo haijathibitishwa waziwazi

- **PostgreSQL ya moja kwa moja/pgvector/RLS:** hakuna hifadhidata ya majaribio iliyosanidiwa yenye data ya awali.
  `test_live_database.py` hurukwa waziwazi bila `TEST_DATABASE_URL`.
  Vijaribio bandia na kichanganuzi cha SQL havihesabiwi kama uthibitisho wa RLS.
- **Foundry:** hakuna kituo cha mwisho, uwekaji au kitambulisho cha Azure cha moja kwa moja; uwekaji halisi wa data,
  uidhinishaji wa mtoa huduma, ubora wa ufanano, muda wa kusubiri na tabia ya kikomo havijathibitishwa.
- **VS Code:** hakuna mwingiliano wa programu ya mezani au jaribio halisi la mwingiliano na muundo mahususi wa mwenyeji.
- **Kontena:** hakuna ujenzi wa Docker/ulioendeshwa au uthibitishaji wa jukwaa la/picha msingi.
- **Wingu:** hakuna uwekaji wa Azure au jaribio la lango la seva ya uidhinishaji wa HTTP/,
  ushindwa wa mfumo wa PostgreSQL HA/, upokeaji wa Application Insights au kipimo cha gharama za wingu.
- **Mzigo/nakala rudufu:** hakuna kipimo cha utendaji kwa kiwango cha uzalishaji au jaribio halisi la kurejesha nakala rudufu/.

Haya ni majaribio ya kukubali ya nje yenye masharti ya awali yaliyo wazi, si sababu
ya kuacha programu ya MCP inayoweza kuendeshwa kwenye itifaki ya zamani. Ramani ya
[somo/ya chanzo](../README.md) inatofautisha utekelezaji na kazi elekezi ya
mwendeshaji.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->