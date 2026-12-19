# Tasks katika Python

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jijumuishe kwenye `io.modelcontextprotocol/tasks` kiendelezi, hifadhi kishikio cha kazi,
washa upya, na ufuatilie kishikio hicho hicho hadi upate matokeo yake. Soma
[muhtasari wa somo](../../README.md) kwanza.

## Mahitaji ya awali na usanidi

Tumia Python 3.13.17. Katika saraka hii:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Kwenye macOS/Linux, washa kwa kutumia `source .venv/bin/activate` badala yake.
Kifurushi pekee kilichowekwa kwa toleo mahususi ni MCP SDK 2.3.0. SQLite huja pamoja na Python.

## Faili

| Faili | Kazi yake |
| --- | --- |
| `server.py` | Seva ya ripoti. `TasksExtension` hutekeleza mkataba wa mawasiliano wa Tasks na huhifadhi kazi katika SQLite. |
| `client.py` | Miundo ya Tasks, `TaskClient`, `TasksClientExtension`, na onyesho la stdio linalowasha upya katikati ya kazi. |
| `wire_trace.py` | Huendesha seva kupitia Streamable HTTP ya ndani ya kumbukumbu, ikiwa na wateja wawili wa onyesho, na kurekodi mawasiliano. |
| `fixtures/wire-trace-2026-07-28.json` | Rekodi ya mawasiliano iliyowekwa kwenye hazina. |
| `test_tasks.py` | Majaribio 21, moja kwa kila tabia katika [somo](../../README.md#verify-the-behavior). |

## Endesha

```powershell
python -W error client.py
```

Mteja huwasha `server.py` mara tatu kupitia stdio. Kila mchakato wa seva
hutumia faili moja ya SQLite, kwa hivyo mchakato wa tatu unaweza kuendelea na kazi ambayo mchakato wa pili
uliianzisha. Mteja huchapisha ripoti ya JSON. Linganisha na
[matokeo yanayotarajiwa](../../README.md#run-the-lab).

Mteja hufuta saraka yake ya hali (`.task-state`) unapotoka. Ili kuhifadhi
`tasks.db` na `handle.json` ili uweze kuzikagua, endesha
`python -W error client.py --keep-state`.

## Kagua rekodi ya mawasiliano

```powershell
python -W error wire_trace.py --check
```

Tarajia mstari unaoanza na `Checked 8 exchanges` na kuishia na
`every request sent 2026-07-28.` Ukaguzi pia unathibitisha kwamba kila
`tasks/*` ombi lilikuwa na kitambulisho cha kazi kwenye kichwa cha `Mcp-Name` .

Faili ya sampuli huhifadhi jina na toleo la mteja wake yenyewe kutoka kwa SDK. Baada ya kusasisha
SDK, itengeneze upya kwa kutumia `python -W error wire_trace.py` na ukague
tofauti kabla ya kuiwasilisha.

## Thibitisha

```powershell
python -W error -m unittest -v test_tasks
```

Tarajia majaribio 21 kufaulu. Mengi huendeshwa dhidi ya seva ya Streamable HTTP ya ndani ya kumbukumbu
yenye saa bandia, kwa hivyo hakuna kinachosubiri na hakuna kinachosikiliza kwenye mlango. Jaribio la
kuwasha upya hufunga seva na mteja mmoja, kisha kufungua seva na mteja mpya
kwenye faili ileile ya SQLite. Jaribio la mteja aliyerekodiwa huendesha `client.py` kama
mchakato mdogo.

Unaweza pia kuendesha majaribio hayo hayo kwa kutumia pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

Tarajia `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->