# Muundo wa hifadhidata na schema

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia CPython **3.13.17**, **mcp 2.3.0**, na Inspector ya hiari **2.18.0**.
SQL katika somo hili ni usanidi wa hifadhidata, si seva huru ya MCP.
Tenga dakika 45–90, bila kujumuisha usakinishaji na utoaji wa rasilimali. Kamilisha
[usanidi](../03-Setup/README.md); zoezi la moja kwa moja pia linahitaji
usakinishaji wa PostgreSQL wa muda, pgvector, `psql`, na jukumu la utoaji wa rasilimali.

## Malengo ya kujifunza

- Buni schema ya rejareja ya wapangaji wengi.
- Tumia PostgreSQL pamoja na pgvector.
- Sanidi RLS kwa ajili ya kutenganisha data.
- Tengeneza data ya majaribio ya kubuni.
- Boresha hoja za rejareja kwa kutumia mipango iliyopimwa.
- Tekeleza na uthibitishe taratibu za kuhifadhi nakala/na kurejesha.

## Unda modeli thabiti ya rejareja

Soma [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) kuanzia mwanzo hadi mwisho kabla ya kuitumia.
Inaunda majedwali sita yenye vitambulisho vya wapangaji:

| Jedwali | Lengo | Uhusiano muhimu |
| --- | --- | --- |
| `stores` | Sajili ya wapangaji | `store_id` ufunguo msingi |
| `products` | Katalogi, bei na hesabu ya bidhaa | `(store_id, product_id)` |
| `customers` | Rekodi za wateja za kubuni | `(store_id, customer_id)` |
| `sales` | Ununuzi wa wateja wenye tarehe | Ufunguo wa kigeni wa mteja wa pamoja |
| `sale_items` | Idadi ya bidhaa na bei wakati wa mauzo | Funguo za kigeni za mauzo na bidhaa za pamoja |
| `product_embeddings` | Vekta za utafutaji | Ufunguo wa kigeni wa bidhaa wa pamoja |

Bei wakati wa mauzo inapaswa kuwa kwenye kipengee cha mstari, ili mabadiliko ya baadaye ya bei za katalogi yasibadilishe
mapato ya kihistoria. Vizuizi vya nambari huzuia bei hasi na
hesabu ya bidhaa hasi na kiasi cha mauzo kisicho chanya. Funguo za pamoja huzuia
marejeleo ya kuvuka maduka hata pale maduka yanapotumia tena vitambulisho vilevile vya nambari vya bidhaa/na wateja.

Majedwali yote sita huwasha na kulazimisha RLS. Sera ya SELECT hulinganisha `store_id`
na mpangilio wa ndani ya muamala na hairudishi safu ikiwa mpangilio huo
haupo/au ni tupu. Jukumu la `mcp_reader` linapokea ruhusa ya SELECT pekee.

## Andaa hifadhidata ya majaribio ya muda

Tumia usakinishaji wa PostgreSQL uliotengwa, ambamo pgvector inapatikana, na
msikilizaji wa loopback unaolindwa kwa nenosiri au huduma ya faragha iliyoidhinishwa. Usiwashe
uthibitishaji wa trust, usifichue seva pangishi inayotumiwa na watu wengi, wala kutumia tena hifadhidata ya uzalishaji.

Kama opereta, unda **hifadhidata mpya tupu iliyotengwa** kwa kutumia
zana za hifadhidata zilizoidhinishwa. Kwa mfano, ukiwa umesakinisha zana za `createdb` PostgreSQL `psql` na
, chagua kwanza seva pangishi na mtumiaji wa utoaji wa rasilimali unaokusudiwa kupitia
usanidi wa libpq uliolindwa. Utambulisho wa utoaji wa rasilimali unahitaji ruhusa ya
kuunda hifadhidata, majukumu na kiendelezi. Kwenye klasta inayotumiwa na watu wengi, hakikisha kwanza kwamba
majina ya majukumu `mcp_reader` na `mcp_ingest` hayatumiki tayari: majukumu ni ya
klasta nzima.

Amri zifuatazo huendeshwa kutoka `solution`. Tumia kidokezo cha nenosiri au
faili ya kitambulisho iliyolindwa badala ya kuweka nenosiri ndani ya amri:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` kwa kawaida haitoi chochote ikifaulu; kila `psql` amri huishia kwa
`COMMIT`. Simama ikiwa amri yoyote itashindwa. Faili hizi huunda vipengee; hazifuti
hifadhidata zilizopo wala kubadilisha kimyakimya maabara iliyotangulia. Mbegu inahitaji
mtumiaji mkuu wa utoaji wa rasilimali kwa sababu RLS ya lazima hutumika kwa wamiliki wa kawaida.

Katika klasta hiyo iliyotengwa, toa akaunti ya kuingia isiyo mmiliki inayorithi
`mcp_reader`. Tumia kidokezo cha nenosiri shirikishi, si nenosiri la SQL lililohifadhiwa kwenye hazina:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

Katika psql, endesha `\password zava_app`, kisha toa ruhusa ya CONNECT kwenye hifadhidata ya maabara iliyotengwa
kama inavyohitajika na sera yako ya ufikiaji wa hifadhidata. Weka jukumu la utoaji wa rasilimali
na jukumu la uingizaji tofauti na `zava_app`. Thibitisha kuwa akaunti ya kuingia ya wakati wa utekelezaji haiwezi
kuunda vipengee katika `public` au `retail`; ondoa ruhusa za kuunda schema ya umma
ikiwa mipangilio chaguomsingi ya klasta yako bado inazitoa.

Kwa hatua ya uwekaji wa vekta, unda **akaunti tofauti ya** kuingia inayorithi `mcp_ingest`
na uweke nenosiri lake kwa njia shirikishi:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Schema hii hulipa kundi hili ufikiaji wa kusoma pamoja na INSERT/na UPDATE kwenye embeddings pekee,
ikiwa na sera za uandishi zinazotegemea duka. Haitoi ruhusa za kuandika kwenye mauzo/au wateja, wala
uanachama kwa akaunti ya kuingia ya wakati wa utekelezaji. Tumia akaunti hii ya kuingia kwa `INGEST_DATABASE_URL`.

Faili ya mbegu ina maduka mawili, bidhaa tatu, wateja wa kubuni, na
mauzo yenye jumla zinazojulikana. Haina **embeddings zilizobuniwa**. Iendeshe kama
mtumiaji mkuu maalum wa utoaji wa rasilimali; RLS ya lazima si sababu ya
kutoa ruhusa za kuandika kwa jukumu la wakati wa utekelezaji.

## Thibitisha utenganishaji halisi

Sanidi `TEST_DATABASE_URL` kwa kutumia akaunti ya kuingia ya wakati wa utekelezaji yenye vizuizi na uendeshe
[jaribio la moja kwa moja la RLS](../solution/README.md#verify-real-postgresql-isolation).
Hukagua muktadha usiokuwepo, maduka yote mawili kwenye kundi la muunganisho lenye muunganisho mmoja, maombi ya wakati mmoja,
usafishaji wa kurejesha nyuma, na uandishi uliokataliwa.

Mijaribio ya miamala ya nje ya mtandao haithibitishi RLS. Kichanganuzi cha PostgreSQL hakithibitishi
kuwa kiendelezi cha pgvector kipo au kwamba ruhusa za majukumu na sera zinafanya kazi. Endesha
jaribio la moja kwa moja kwenye hifadhidata yako ili kukagua sifa hizo.

## Elewa uhifadhi na faharasa za vekta

Sampuli hutumia `vector(1536)`, umbali wa cosine, na faharasa ya HNSW. Huu ni
uamuzi wa wazi wa schema, si dai kuhusu matokeo ya kila modeli. Uingizaji na
embeddings za hoja lazima zitumie usanidi uleule wa modeli ya/utumiaji na vipimo.
Kagua [utafutaji wa kisemantiki](../07-Semantic-Search/README.md) kabla ya kutengeneza vekta.
Umbali wa cosine hulinganisha mielekeo ya vekta. Hierarchical Navigable Small World
(HNSW) ni faharasa ya kutafuta vekta zilizo karibu kwa ufanisi.

Hoja ya mauzo yenye ukomo ina faharasa ya `(store_id, sold_on)` . Maelezo ya bidhaa
yana faharasa ya Generalized Inverted Index (GIN) kwa utafutaji wa maandishi kamili. Hoja rahisi ya
kuunganisha upangaji mseto huenda isitumie
faharasa ya maandishi au vekta/kwa ufanisi zaidi; dumisha upangaji sahihi kwa maabara ndogo,
kisha tathmini urejeshaji wa watahiniwa/mchanganyiko na mipango inayochagua wapangaji kwenye data halisi.

Tumia `EXPLAIN (ANALYZE, BUFFERS)` kwenye hoja za kusoma pekee zinazowakilisha matumizi halisi katika
hifadhidata ya majaribio. Linganisha mipango na matokeo kabla/na baada ya kuweka faharasa. Usilazimishe
`enable_seqscan=off`, usiweke mipangilio ya seva yenye upendeleo kwenye miunganisho ya kawaida ya kundi
la miunganisho, wala kudai takwimu za upitishaji bila vipimo.

## Zoezi la kuhifadhi nakala na kurejesha

Kwa kutumia `pg_dump`, hifadhi nakala ya hifadhidata yako maalum ya maabara pekee katika
umbizo maalum. Rejesha kwenye hifadhidata **tofauti, tupu na ya muda** kwa kutumia `pg_restore`
na simama kunapotokea hitilafu. Majukumu ni vipengee vya kiwango cha klasta; unda upya uanachama wa
jukumu lenye vizuizi kwa makusudi na ukague ruhusa baada ya kurejesha.

Thibitisha idadi ya safu, jumla za mapato zinazojulikana, vipimo vya vekta, kunyimwa kwa RLS bila
muktadha, na matokeo ya maduka yaliyoidhinishwa dhidi ya hifadhidata iliyorejeshwa. Faili
kuwepo kwenye diski hakumaanishi jaribio la kurejesha limefaulu. Linda faili za nakala
kama data nyeti na ufuate sera ya shirika lako ya muda wa kuhifadhi.

Jihakiki uelewa wako: akaunti ya kuingia ya wakati wa utekelezaji haipaswi kumiliki majedwali wala kupita
RLS. Mbegu inajumuisha mapato ya Seattle ya `"160.00"` kwa jaketi mbili za mvua;
jaribio la moja kwa moja huthibitisha hili dhidi ya hifadhidata halisi.

## Ulichojifunza

Uadilifu wa schema, ruhusa chache zinazohitajika, RLS na wigo wa miamala huimarishana.
kila kimoja. [Iliyotangulia: usanidi](../03-Setup/README.md) |
[Inayofuata: utekelezaji wa seva](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->