# Endesha hali za mfano

Programu hii ya ndani inajaribu upataji wa marejeo ya usaidizi kwa wateja,
upataji wa visa vya mafunzo ya afya, na hesabu za kifedha kupitia
SDK rasmi ya MCP ya Python. Data zote za mfano zimetungwa. Haiiti modeli,
haitumi tiketi, haifikii rekodi ya afya ya kielektroniki (EHR), haifanyi uamuzi wa kifedha
, wala kutumia huduma ya nje.

Somo hili linalenga [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Hili ni zoezi la ndani la [Mafunzo kutoka kwa watumiaji wa mapema](../../README.md).
Tenga dakika 10–15 kuendesha na kukagua zoezi hili, bila kujumuisha usakinishaji wa Python na
upakuaji wa vitegemezi.

Somo kuu linaeleza stdio, JSON-RPC, skima na istilahi nyingine za MCP.
Katika Python, dekorata husajili chaguo za kukokotoa kwenye seva, na modeli ya Pydantic
hufafanua na kuthibitisha data iliyopangwa.

## Malengo ya kujifunza

- Endesha mteja na utambue matokeo ya zana zake tatu za kubuni.
- Eleza kwa nini kidokezo kilichopatikana hakilazimishi ukaguzi wa binadamu chenyewe.

## Mahitaji

- Python 3.10 au matoleo mapya zaidi; toleo la msingi la mfano huu ni CPython `3.13.17`.
- `mcp==2.3.0`, lililowekwa mahususi katika `requirements.txt`.
- `pytest==9.2.0` kwa ajili ya majaribio, lililowekwa mahususi katika `requirements-test.txt`.

Matoleo ya SDK na itifaki ni tofauti.

## Sakinisha na uendeshe

Fungua terminal kwenye mzizi wa hazina, kisha nenda kwenye saraka ya mfano:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

Katika PowerShell kwenye Windows:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

Kwenye macOS au Linux, nenda kwenye `07-LessonsfromEarlyAdoption/samples/python`,
tumia `python3` kuunda mazingira, endesha `export PYTHONUNBUFFERED=1`, kisha
badilisha `.\.venv\Scripts\python.exe` na `./.venv/bin/python`.
Huhitaji vitambulisho. Mteja huwasha na kufunga mchakato mdogo wa stdio;
hauachi huduma ya mtandao inayosikiliza ikiwa imewashwa.

Uendeshaji ukifaulu, mteja hutoa JSON yenye thamani hizi, miongoni mwa
sehemu nyingine:

| Sehemu | Thamani inayotarajiwa |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Amri ya majaribio inapaswa kukamilika huku idadi ya majaribio yaliyofaulu ikiwa kubwa kuliko sufuri na bila
hitilafu. Mteja huita zana zote tatu, husoma rasilimali na kupata
kidokezo cha ukaguzi katika uendeshaji mmoja; haiiti modeli.

Endesha `server.py` moja kwa moja tu unapounganisha mteja wa MCP wa stdio. Husubiri
JSON-RPC kupitia stdin; si programu ya terminal shirikishi. Usichapishe kamwe
taarifa za uchunguzi kwenye stdout kwa kuwa mkondo huo hubeba ujumbe wa itifaki.

## Utatuzi wa matatizo

- **Python haipatikani:** Sakinisha Python na ufungue tena terminal; tumia
  `python --version` (au `python3 --version` kwenye macOS/na Linux) kuikagua.
- **Kitegemezi hakiwezi kusakinishwa:** Kagua muunganisho wa mtandao na upatikanaji wa vifurushi,
  kisha endesha tena amri ya usakinishaji kwenye saraka ya mfano. Faili za
  mahitaji huweka matoleo mahususi ya vitegemezi vya moja kwa moja, lakini si kila kifurushi tegemezi cha ngazi nyingine.
- **Moduli haipatikani:** Endesha amri za usakinishaji na za mteja ukitumia Python ya
  mazingira pepe, si mkalimani wa mfumo.
- **Seva inaonekana kusubiri:** Simamisha mchakato wa `server.py` ulioanzishwa moja kwa moja kwa kutumia
  Ctrl+C na endesha `client.py` badala yake. Seva inatarajia ujumbe wa itifaki kupitia
  stdin, si amri unazoandika.
- **`server/discover` imepitisha muda wa kusubiri:** Thibitisha kuwa `PYTHONUNBUFFERED=1` imewekwa kwenye
  terminal kisha ujaribu tena mteja. Haijulikani kama hili litasaidia: SDK haipe
  kigezo hicho mchakato mdogo wa seva, na muda wa kusubiri umekwisha hata
  kikiwa kimewekwa. Tatizo likiendelea, rekodi ujumbe kamili wa hitilafu, toleo la Python,
  na matoleo ya vifurushi vilivyosakinishwa. Vitegemezi vya ngazi nyingine ambavyo havijawekewa matoleo mahususi vinaweza kutofautiana
  kati ya usakinishaji.
- **Jaribio linashindwa au matokeo yanatofautiana:** Kagua matoleo ya Python na SDK iliyosakinishwa
  kisha usome ujumbe wa hitilafu ulioripotiwa.

## Soma utekelezaji

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) husajili zana, rasilimali na kidokezo kwa kutumia
`MCPServer` dekorata. Modeli za Pydantic hutengeneza skima za matokeo ya zana zilizopangwa.
Aina za `Literal` Python huzuia ingizo za usaidizi na afya kuwa thamani maalum;
skima za mfuatano wa desimali huweka mipaka kwa ingizo za kifedha. Seva hurejesha
hitilafu za zana zilizo wazi kwa ingizo batili. Maelezo ya zana hufafanua tabia
lakini hayatoi wala kutekeleza ruhusa.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) hutumia ya mazingira yenyewe `sys.executable` kwa ajili ya mchakato mdogo.
Katika SDK hii, hali ya mteja iliyowekwa mahususi pekee ndiyo hutoa ugunduzi wa mfano,
kwa hiyo hutuma waziwazi `server/discover`, huthibitisha matoleo yaliyorejeshwa,
na kutumia matokeo halisi. Ugunduzi wowote uliohifadhiwa kwenye akiba haukubaliwi kama ushahidi.

[Majaribio/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) hushughulikia mada zote mbili za usaidizi,
kesi ya afya, vipengele vyote vilivyotangazwa, mipaka halisi ya upotevu na kuzungusha namba,
hoja batili, kukosekana kwa rasilimali `-32602`, mteja ulioandikwa
kwenye nyaraka, metadata ghafi ya matokeo ya kisasa, na toleo lisilotumika `-32022`.

## Asili na vikwazo

Usajili unafuata msimbo rasmi wa chanzo katika
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Mfano wa zana na rasilimali](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Mfano wa kidokezo](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Utekelezaji wa mteja](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Utekelezaji wa ugunduzi na matumizi](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Data za mfano za nyanja na hesabu ni mifano asilia ya kufundishia, si nakala za
utekelezaji wa wateja au modeli za kliniki na/kifedha. Ni stdio ya ndani pekee iliyojaribiwa.
HTTP, uthibitishaji, uchapishaji, uelekezaji wa modeli, uzingatiaji wa kanuni, seva za nje,
na uendeshaji usio wa Windows havikujaribiwa. Ulinganifu wa zamani wa SDK
haujazimwa wala kujumuishwa katika majaribio haya.

## Muhtasari na hatua zinazofuata

Rudi kwenye [hali tatu za mfano](../../README.md#three-illustrative-scenarios)
na ulinganishe maelezo yake na matokeo. Mfano huu hupata data ya kubuni
na kidokezo cha ukaguzi; haulazimishi idhini wala hauiti modeli. Kisha
jaribu jaribio la maarifa katika somo kuu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->