# Ujumuishaji wa utafutaji wa kisemantiki

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia CPython **3.13.17**, **mcp 2.3.0**, na Inspector ya hiari **2.18.0**.
Viunganishi vya [mtoa huduma na hazina](../../../../11-MCPServerHandsOnLabs/solution/retail.py) na
[amri ya uingizaji](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) ndivyo chanzo kinachoweza kuendeshwa kwa hatua hii.
Tenga dakika 45–90, bila kujumuisha usanidi na utoaji wa rasilimali za wingu. Kamilisha
[uundaji wa zana](../06-Tools/README.md). Uingizaji na utafutaji wa moja kwa moja unahitaji
hifadhidata ya maabara ya 04 na usanidi wa hiari wa mtoa huduma kutoka maabara ya 03;
majaribio ya viunganishi hayahitaji huduma yoyote kati ya hizo.

## Malengo ya kujifunza

- Unganisha embedding za Azure OpenAI katika Microsoft Foundry.
- Tumia ufanano wa cosine wa pgvector.
- Unda utafutaji wa bidhaa kwa lugha ya kawaida.
- Changanya ishara za utafutaji wa maandishi kamili na vekta.
- Pima na uboreshe hoja za vekta.
- Tengeneza mapendekezo kwa kutumia ufanano wa bidhaa.

## Dumisha uoanifu kati ya uingizaji na urejeshaji

Embedding ni uwakilisho wa nambari, si kitambulisho cha hati wala
ruhusa. Linganisha vekta tu ikiwa zilitengenezwa kwa kutumia mipangilio ya
modeli/utumiaji na vipimo vinavyooana. Sampuli hii inaomba vipimo 1536
na kuhifadhi `vector(1536)`. Chagua utumiaji unaotumia ombi hilo;
usihitimishe kuwa vinaoana kutokana na jina la utumiaji lililochaguliwa na mtumiaji.

Kiunganishi cha mtoa huduma cha programu hutumia ncha ya rasilimali pamoja na
`/openai/v1/embeddings`. Ombi la `model` ndilo jina halisi la utumiaji.
Kinapata tokeni tofauti ya ufikiaji ya Entra kwa mtoa huduma na hakipeleki mbele
tokeni ya MCP. Tazama [mwongozo rasmi wa embeddings](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Hakuna njia mbadala inayotumia vekta za nasibu au viwango vilivyobuniwa. Hitilafu za HTTP huonyeshwa
kama hitilafu; vekta zenye muundo usio sahihi, zisizo na thamani finiti, sifuri au zenye urefu usio sahihi hukataliwa.
Jaribio la mtoa huduma lililodungwa huthibitisha ombi linalotumwa na muundo wa jibu,
lakini kukagua utumiaji halisi na utambulisho kunahitaji simu ya moja kwa moja yenye
vitambulisho vinavyofaa.

## Tengeneza vekta za bidhaa

Kamilisha [usanidi wa hifadhidata](../04-Database/README.md) na
[usanidi wa mtoa huduma](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Kagua maelezo kabla ya kuyatuma kwa mtoa huduma yeyote wa nje. Rekodi
zilizojumuishwa ni za kubuni; data halisi ya katalogi/ya wateja inaweza kuwa na masharti ya ziada kuhusu
mahali data inapohifadhiwa na usiri.

Toa `INGEST_DATABASE_URL` kwa mchakato wa uingizaji wa mwendeshaji pekee, ukitumia
ingia tofauti yenye vizuizi inayorithi ruhusa `mcp_ingest` kutoka maabara ya 04. Inaweza kusoma
maelezo ya bidhaa na kuongeza au kusasisha embeddings chini ya sera zinazohusu duka pekee, lakini haiwezi
kurekebisha data ya mauzo au wateja. Hii ni tofauti na akaunti ya wakati wa utekelezaji. Mchakato wa uingizaji
haupokei maandishi holela kutoka kwa mpigaji wa MCP, wala haupatikani kama zana.

Kutoka `solution`, endesha:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Pia toa `DATABASE_URL` na `ALLOWED_STORES` kama ilivyoelezwa katika
[usanidi wa suluhisho](../solution/README.md#run-against-real-dependencies), na
mipangilio ya mtoa huduma kutoka maabara ya 03. Programu ya uingizaji haina ujumbe wa mafanikio:
ikitoka kawaida, inamaanisha imekamilika; ikishindwa, kosa huchapishwa. Futa
DSN ya uingizaji kutoka kwenye terminal baadaye kwa kutumia `Remove-Item Env:INGEST_DATABASE_URL`.

Uingizaji huweka kila muamala katika wigo wa duka, huita mtoa huduma halisi nje ya
muamala, kisha huunganisha vekta iliyorejeshwa kama thamani ya SQL. Haifungui
muamala wa hifadhidata huku ikisubiri ombi la embedding kutoka kwa mtoa huduma wa nje.
Kuendesha tena husasisha `(store_id, product_id)` embeddings zilizopo.

Maabara hii ndogo hutumia utumiaji mmoja uliosanidiwa na haina akiba ya embeddings. Kwa
uhamishaji wa modeli, jenga upya mkusanyiko wa vekta katika jedwali lenye toleo na/faharasa, kisha
badilisha hoja atomiki; usichanganye vekta za zamani na/mpya. Ufunguo wa akiba ya uzalishaji
lazima ujumuishe mpangaji/uainishaji wa data, toleo la modeli, vipimo na
maandishi yaliyosanifishwa, pamoja na ukubwa wenye kikomo, muda wa kuisha na ubatilishaji.

## Linganisha urejeshaji wa kisemantiki na mseto

Piga simu kwa `search_products` kupitia seva pangishi inayoendana, kama vile usanidi wa hiari wa
[VS Code](../09-VS-Code/README.md), ukitumia:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Hiki ni kifaa cha hoja za zana. Zana hukagua uidhinishaji **kabla ya**
kupiga simu kwa mtoa huduma, hivyo maduka yaliyokataliwa hayatatumia rasilimali za mtoa huduma wala
kusoma hifadhidata. Kile kilichotolewa cha `client.py` kinaonyesha `sales_summary` tu;
hakitekelezi utafutaji huu. Bila seva pangishi inayoendana, tumia majaribio ya
mtoa huduma na itifaki ya nje ya mtandao badala yake; hayajaribu utafutaji wa moja kwa moja.

Hali ya kisemantiki hupanga kwa kutumia `1 - cosine_distance`. Hali ya mseto huchanganya alama hiyo
na nafasi ya utafutaji wa maandishi kamili wa PostgreSQL kwa kutumia uzani wa sampuli uliowekwa wazi, 0.7 na 0.3.
Alama hizo si uwezekano wa umuhimu uliosawazishwa, na uzani huo si
kiwango bora kilichothibitishwa kwa ushahidi. Kigezo thabiti cha kuvunja sare kwa kutumia kitambulisho cha bidhaa
hudumisha mpangilio thabiti alama zinapolingana.

Hoja isiyobadilika ya mseto hupendelea uwazi na tathmini sahihi kwenye mkusanyiko mdogo wa data.
Haidai kuwa inafanya urejeshaji bora wa wagombea wa HNSW. Kwa data kubwa zaidi, linganisha
seti za wagombea zilizochujwa kwa mpangaji, muunganiko wa nafasi za kinyume, na viwango vya msingi
sahihi kabla ya kubadilisha tabia ya urejeshaji. Muunganiko wa nafasi za kinyume huchanganya nafasi
kwa kutumia nafasi ya kila kipengee katika orodha; recall hupima ni vipengee vingapi muhimu
vinavyopatikana kwa utafutaji. Tathmini recall baada ya kuchuja kwa RLS.

## Pendekeza bidhaa zinazohusiana

`recommend_products(store_id, product_id, limit)` husoma vekta ya bidhaa chanzo
katika muktadha huohuo wa duka, hutafuta bidhaa zinazofanana na kuondoa bidhaa chanzo.
Kitambulisho cha bidhaa kutoka duka jingine hakiwezi kukwepa RLS wala ukaguzi wa duka wa
programu. Embeddings zinazokosekana huripotiwa wazi kama hitilafu.

Utafutaji hurejesha vitambulisho vya bidhaa chanzo, majina, maelezo na ufanano. Seva pangishi
inaweza kutumia taarifa hizo kama muktadha wa uzalishaji ulioboreshwa kwa urejeshaji, pamoja na marejeo
na utenganishaji wa maagizo na/data. Sampuli hii haibuni utumiaji wa modeli ya mazungumzo wala kutuma matokeo ya utafutaji kimyakimya kwa
mtoa huduma wa pili.

## Fanya majaribio

Andaa seti ndogo ya umuhimu: maandishi ya hoja, duka lililoidhinishwa, bidhaa zinazotarajiwa,
na bidhaa zisizohusika zilizochaguliwa kimakusudi. Linganisha recall ya kisemantiki na ya mseto katika
kikomo kisichobadilika, muda wa majibu na gharama ya mtoa huduma. Jumuisha matokeo tupu na duka lisilo na
vekta. Usidai kuwa vipimo hivi vimetokana na majibu ya mtoa huduma yaliyotolewa kwa dhihaka.

Endesha majaribio ya kiunganishi cha mtoa huduma kutoka `solution` kwanza:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Majaribio yanapaswa kukamilika bila hitilafu; yanatumia mtoa huduma aliyedungwa.
Baada ya uingizaji wa moja kwa moja, thibitisha idadi ya vekta/na vipimo kwa kila duka, kisha endesha utafutaji
kwa kutumia jukumu la wakati wa utekelezaji. Andika modeli halisi/ya utumiaji,/toleo na tarehe pamoja na
vipimo vyako.

Jibu la kuelewa: embeddings za mtoa huduma zikishindwa, utafutaji hurejesha
hitilafu badala ya matokeo yaliyobuniwa. Ulinganisho wa umuhimu wa moja kwa moja unahitaji
vekta halisi zilizotengenezwa kwa mipangilio inayoendana ya modeli na vipimo.

## Ulichojifunza

Urejeshaji wenye manufaa unahitaji vekta zinazoendana, utenganishaji wa wapangaji na umuhimu uliopimwa
. [Iliyotangulia: uundaji wa zana](../06-Tools/README.md) |
[Inayofuata: majaribio na utatuzi wa hitilafu](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->