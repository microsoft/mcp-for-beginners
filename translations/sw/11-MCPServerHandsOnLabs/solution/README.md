# Suluhisho la hifadhidata ya rejareja na urejeshaji

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia **CPython 3.13.17**, **mcp 2.3.0**, na ya hiari **Inspector 2.18.0**.
Hii ndiyo programu ya pamoja inayoweza kuendeshwa kwa
[maabara zote 13 za moduli ya 11](../README.md). Anza na
[utangulizi](../00-Introduction/README.md), kisha tumia mwongozo huu kwa usanidi.
Kila maabara huchukua dakika 45–90, bila kujumuisha usanidi, upakuaji na uandaji wa rasilimali.

## Utakachounda

Programu hutoa zana za afya, schema, muhtasari wa mauzo, semantiki/utafutaji mseto,
na mapendekezo za kusoma pekee. Seva hutumia rasmi `MCPServer` router.
Wateja hutambua zana kwa uwazi kwa kutumia `mode="2026-07-28"`. Uteuzi wa duka usipokuwepo
hutumia ombi lenye safari nyingi za kwenda na kurudi (MRTR): seva huomba ingizo na mteja
hujaribu tena kwa kutumia jibu. Majaribio hukagua matokeo yaliyokamilika na yale yanayohitaji ingizo
kwenye waya halisi ya stdio.

Uzalishaji hutumia PostgreSQL/pgvector na Azure OpenAI katika Microsoft Foundry.
Majaribio hubadilisha mipaka hiyo ya nje pekee kupitia uingizaji wa kiteuzi.
Hakuna swichi ya mock ya uzalishaji, mbadala bandia wa vekta, zana ya SQL ya kiholela,
au msikilizaji wa HTTP asiye na uthibitishaji.

## Endesha bila huduma za nje

Kutoka kwenye mzizi wa hazina katika PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Thibitisha kuwa Python inaripoti `3.13.17`. Kwenye macOS/Linux, badilisha kwa
`.venv/bin/python` na sintaksia inayolingana ya shell.

Mahitaji ya majaribio yanajumuisha mahitaji ya wakati wa utekelezaji. Matoleo yote ya moja kwa moja ya wakati wa utekelezaji
yamewekewa matoleo mahususi katika [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Mahitaji ya majaribio
pia husakinisha kichanganuzi cha PostgreSQL kwa ukaguzi wa sintaksia ya SQL. Hakuna kuingia kwenye cloud,
hifadhidata, daemon ya Docker, huduma ya kulipia, au host ya kompyuta ya mezani inayohitajika.

Kutokuwepo kwa `TEST_DATABASE_URL` husababisha kurukwa mara moja kwa uwazi kwa hifadhidata ya moja kwa moja. Utekelezaji
uliofaulu bila huduma za mtandaoni hauna majaribio yaliyofeli; kurukwa huko hakuthibitishi RLS.
Madarasa bandia ya matumizi bila huduma za mtandaoni ni msimbo wa majaribio pekee katika `tests/fakes.py` na
`tests/stdio_server.py`; usiyaanzishe kama seva yako ya uzalishaji.

## Sanidi programu halisi

Kagua [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Nakili kwenye kompyuta yako ikiwa inafaa, lakini kumbuka kuwa
Python haiisomi `.env` kiotomatiki. Toa thamani kupitia shell yako
au host. Usihifadhi kamwe mifuatano ya muunganisho au tokeni zenye thamani halisi kwenye hazina.

| Mpangilio | Maana |
| --- | --- |
| `DATABASE_URL` | DSN ya PostgreSQL asyncpg yenye vizuizi na iliyolindwa kwa nenosiri; si ya kuingia kwa/msimamizi mkuu wa utoaji |
| `ALLOWED_STORES` | Vitambulisho vya duka vilivyotenganishwa kwa koma, vilivyochaguliwa na opereta wa ndani anayeaminika, kwa mfano `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Hiari hadi utafutaji/uingizaji wa data: endpoint ya rasilimali ya HTTPS bila njia ya mradi |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Jina la deployment halisi ya embedding yako inayooana |
| `EMBEDDING_DIMENSIONS` | `1536`, linalolingana na schema na adapta |
| `INGEST_DATABASE_URL` | DSN ya uingizaji wa data kwa opereta pekee; haitolewi kamwe kwa host ya MCP |
| `TEST_DATABASE_URL` | Hifadhidata ya hiari inayoweza kutupwa, iliyopandwa data ya awali kwa kutumia kuingia kwa wakati wa utekelezaji wenye vizuizi |

Huu ni **mpaka wa uaminifu wa stdio wa ndani**. Usikubali `ALLOWED_STORES` kutoka kwa
wapigaji wa zana, metadata ya mteja, au vichwa vya HTTP visivyothibitishwa. Kwa huduma ya mbali ya/watumiaji wengi
, kamilisha [muundo wa ziada wa uidhinishaji](../02-Security/README.md)
kabla ya kufichua msikilizaji.

## Andaa PostgreSQL

Tumia hifadhidata mpya maalum inayoweza kutupwa, iliyo na pgvector na usanidi unaofaa wa
nenosiri/TLS/mtandao. Kama opereta wa utoaji, tekeleza
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) mara moja, kisha [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Fuata [maabara ya hifadhidata](../04-Database/README.md) kwa hatua za/nenosiri.

Schema huunda jukumu la SELECT pekee `mcp_reader` na hulazimisha RLS kwenye majedwali yote ya wapangaji. Ipe programu akaunti tofauti isiyo ya mmiliki inayorithi jukumu hili. Kamwe
usiipatie
ruhusa za superuser, `BYPASSRLS`, ruhusa za kuandika, au uwezo wa kuunda schema kiholela.
Wakati wa kuanza, programu hukataa majukumu yanayoonekana wazi kuwa yanaweza kukwepa vizuizi; ruhusa za hifadhidata/na umiliki bado vinahitaji
ukaguzi wa opereta na uthibitishaji wa moja kwa moja.

Data ya awali ni ya kubuni na ina jumla zinazojulikana: mapato ya jaketi za mvua za Seattle ni
`"160.00"` kwa vipande viwili; mapato ya glavu za bustani za Redmond ni `"36.00"` kwa vipande vitatu.
Hakuna embeddings zilizobuniwa kwenye script ya kuweka data ya awali.

## Endesha kwa kutegemea vitegemezi halisi

Kwa kutumia `DATABASE_URL` na `ALLOWED_STORES=seattle` zikiwa zimetolewa, endesha:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Weka DSN kamili ya wakati wa utekelezaji kwenye kidokezo kilichofichwa, kwa mfano
`postgresql://zava_app:<password>@<host>:5432/zava_lab` ukitumia
nenosiri lako halisi na host. Encode herufi zilizohifadhiwa kwenye nenosiri kwa asilimia kama
inavyohitajika na URI za muunganisho za PostgreSQL. Usibandike vitambulisho kwenye
faili inayofuatiliwa au suala.
Kigezo cha mazingira kinachotokana kinaweza kusomwa na mchakato huu na michakato yake tanzu; tumia terminal inayoaminika na ukifute ukimaliza kwa
ukimaliza.
`Remove-Item Env:DATABASE_URL`.

Mteja hutumia Python ya mazingira haya kuzindua `server.py`, hutambua zana kwa uwazi,
na kuomba ripoti ya mauzo ya Seattle. Amri ya host ya
seva yenyewe ni `python server.py` kwa kutumia mazingira haya pepe.
Husubiri ingizo la MCP stdio; si URL ya kivinjari.

Utafutaji na uingizaji wa data pekee ndizo zinazohitaji usanidi wa Foundry. Tumia
[maabara ya utafutaji](../07-Semantic-Search/README.md) ili kuipa
utambulisho tofauti wa mtoa huduma ruhusa, kuzalisha vekta halisi kwa kutumia `python ingest.py`, na kulinganisha
matokeo ya kisemantiki/ya mseto/na ya mapendekezo. Mabadiliko ya modeli yanahitaji
uingizaji upya wa data badala ya kuchanganya nafasi za vekta.

## Thibitisha utengaji halisi wa PostgreSQL

Weka `TEST_DATABASE_URL` kuwa akaunti ya wakati wa utekelezaji yenye vizuizi kwa
hifadhidata maalum ambayo tayari ina data ya awali. Kisha endesha kutoka `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Kwanza weka `DATABASE_URL` kwa kutumia kidokezo kilichofichwa hapo juu. Jaribio la moja kwa moja linahitaji
ruhusa ya kufikia maduka yote mawili yaliyopandwa data ya awali, kwa hiyo tumia akaunti ya hifadhidata yenye vizuizi
kutoka maabara ya 04, si akaunti ya utoaji. Futa vigezo vyote viwili vya mazingira
ukimaliza mazoezi ya moja kwa moja.

Jaribio halitoi hifadhidata,/haliondoi hifadhidata, halitengenezi majukumu, wala halisambazi chochote.
Hukagua kunyimwa kwa RLS halisi bila muktadha, maduka yote mawili kwenye muunganisho uliotumiwa tena,
shughuli za wakati mmoja, usafishaji wa urejeshaji wa mabadiliko, na uandishi uliokataliwa. Bila DSN,
pytest huruka ukaguzi huu; mocks hazithibitishi tabia halisi ya RLS.

## Ulichojifunza

Programu moja iliyoshikamana inaweza kufundisha uelekezaji wa itifaki, ufikiaji salama wa hifadhidata, urejeshaji,
na mipaka ya kiutendaji bila kurudia vijisehemu visivyokamilika.
Rudi kwenye [ramani ya somo](../README.md) au anza
[utangulizi](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->