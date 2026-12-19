# Integrasyon ng semantic search

Itinatampok ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gamitin ang CPython **3.13.17**, **mcp 2.3.0**, at opsyonal na Inspector **2.18.0**.
Ang [mga adapter ng provider at repository](../../../../11-MCPServerHandsOnLabs/solution/retail.py) at
[utos sa ingestion](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) ang tumatakbong source para sa yugtong ito.
Maglaan ng 45–90 minuto, hindi kasama ang setup at paglalaan ng mga cloud resource. Kumpletuhin ang
[pagbuo ng tool](../06-Tools/README.md). Nangangailangan ang live ingestion at search ng
database mula sa lab 04 at opsyonal na configuration ng provider mula sa lab 03;
hindi kailangan ng mga test ng adapter ang alinman sa mga serbisyong ito.

## Mga layunin sa pagkatuto

- Isama ang Azure OpenAI embeddings sa Microsoft Foundry.
- Gamitin ang cosine similarity ng pgvector.
- Bumuo ng paghahanap ng produkto gamit ang natural na wika.
- Pagsamahin ang mga signal mula sa full-text at vector.
- Sukatin at i-optimize ang mga vector query.
- Bumuo ng mga rekomendasyon batay sa pagkakatulad ng mga produkto.

## Panatilihing magkatugma ang ingestion at retrieval

Ang embedding ay numerikal na representasyon, hindi identifier ng dokumento o
pahintulot. Paghambingin lamang ang mga vector kung ginawa ang mga ito gamit ang magkakatugmang
modelo/mga setting ng deployment at mga dimensyon. Humihiling ang halimbawang ito ng 1536 dimensyon
at nag-iimbak ng `vector(1536)`. Pumili ng deployment na sumusuporta sa kahilingang iyon;
huwag ipagpalagay na magkatugma ang mga ito batay lang sa pangalang pinili ng user para sa deployment.

Gumagamit ang adapter ng provider ng app sa resource endpoint kasama ang
`/openai/v1/embeddings`. Ang `model` ng kahilingan ang aktuwal na pangalan ng deployment.
Kumukuha ito ng hiwalay na Entra access token para sa provider at hindi ipinapasa ang
MCP token. Tingnan ang [opisyal na gabay sa embeddings](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Walang fallback sa mga random na vector o inimbentong ranking. Nakikitang error ang mga pagkabigo sa HTTP; tinatanggihan ang mga vector na mali ang format, hindi finite, sero, o mali ang haba.
Ang test ng provider na ini-inject ay nagsusuri sa hugis ng papalabas na kahilingan at tugon,
ngunit kailangan ng live na tawag na may
naaangkop na mga kredensyal upang masuri ang aktuwal na deployment at pagkakakilanlan.
naaangkop na mga kredensyal.

## Bumuo ng mga vector ng produkto

Kumpletuhin ang [pag-setup ng database](../04-Database/README.md) at
[configuration ng provider](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Suriin ang mga paglalarawan bago ipadala ang mga ito sa anumang external na provider. Synthetic ang mga
kasamang rekord; maaaring may karagdagang/mga kinakailangan sa
residensiya ng data at pagiging kumpidensiyal ang data ng customer.

Ibigay ang `INGEST_DATABASE_URL` lamang sa proseso ng ingestion ng operator, gamit ang
hiwalay na pinaghihigpitang login na nagmamana ng mga pahintulot `mcp_ingest` mula sa lab 04. Maaari itong magbasa ng
mga paglalarawan ng produkto at mag-upsert ng mga embedding sa ilalim ng mga patakarang saklaw ng store, ngunit hindi nito maaaring
baguhin ang data ng benta o customer. Hiwalay ito sa runtime login. Hindi tumatanggap ang ingestion ng arbitraryong text mula sa tumatawag ng MCP at hindi ito inilalantad bilang tool.
Hindi tumatanggap ang ingestion ng arbitraryong text mula sa tumatawag ng MCP at hindi ito inilalantad bilang tool.

Mula sa `solution`, patakbuhin ang:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Ibigay rin ang `DATABASE_URL` at `ALLOWED_STORES` gaya ng inilalarawan sa
[pag-setup ng solusyon](../solution/README.md#run-against-real-dependencies), at
ang mga setting ng provider mula sa lab 03. Walang ipinapakitang banner ng tagumpay ang ingestion program:
nangangahulugan ang normal na pagtatapos na natapos ito; may ipi-print na error kung pumalya. Burahin ang
ingestion DSN mula sa terminal pagkatapos, gamit ang `Remove-Item Env:INGEST_DATABASE_URL`.

Nililimitahan ng ingestion ang bawat transaksyon ayon sa store, tinatawag ang aktuwal na provider sa labas
ng transaksyon, at pagkatapos ay ipinapasa ang ibinalik na vector bilang SQL value. Hindi nito
pinananatiling bukas ang isang transaksyon sa database habang naghihintay ng external na kahilingan para sa embedding.
Ina-update ng muling pagpapatakbo ang mga kasalukuyang `(store_id, product_id)` embedding.

Gumagamit ang maliit na lab ng iisang naka-configure na deployment at walang cache ng embedding. Para sa
paglipat ng modelo, buuing muli ang vector corpus sa isang may bersiyong table at/index, at
ilipat nang atomic ang mga query; huwag paghaluin ang luma at/bagong mga vector. Dapat kabilang sa cache key sa production ang
tenant,/pag-uuri ng data, bersiyon ng modelo, mga dimensyon, at
naka-normalize na text, kasama ang takdang laki, expiry, at pagpapawalang-bisa.

## Paghambingin ang semantic at hybrid retrieval

Tumawag sa `search_products` gamit ang katugmang host, gaya ng opsyonal na
[setup ng VS Code](../09-VS-Code/README.md), kasama ang:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Ito ang object ng mga argumento ng tool. Sinusuri ng tool ang awtorisasyon **bago**
tumawag sa provider, kaya hindi kumokonsumo ng gawain sa provider o mga pagbasa sa database ang mga store na tinanggihan.
Ang ibinigay na `client.py` ay nagpapakita lamang `sales_summary` ng halimbawa;
hindi nito isinasagawa ang paghahanap na ito. Kung walang katugmang host, gamitin sa halip ang mga offline na
test ng provider at protocol; hindi nila sinusubukan ang live search.

Sa semantic mode, niraranggo batay sa `1 - cosine_distance`. Pinagsasama ng hybrid mode ang score na iyon
sa ranggo ng PostgreSQL full-text gamit ang mga tahasang timbang sa halimbawa na 0.7 at 0.3.
Hindi calibrated na mga probabilidad ng kaugnayan ang mga score na iyon, at hindi
pinakamainam batay sa ebidensiya ang mga timbang. Pinatatatag ng deterministikong tie-breaker ng product ID ang
pagkakasunod-sunod kapag magkakapantay ang mga score.

Pinapaboran ng nakapirming hybrid query ang kalinawan at eksaktong pagsusuri sa maliit na dataset.
Hindi nito sinasabing mahusay ang pagkuha ng mga kandidatong HNSW. Para sa mas malaking data, paghambingin ang
mga hanay ng kandidatong na-filter ayon sa tenant, reciprocal-rank fusion, at mga eksaktong baseline
bago baguhin ang gawi ng retrieval. Pinagsasama ng reciprocal-rank fusion ang mga ranking
gamit ang posisyon ng bawat item sa mga listahan; sinusukat ng recall kung ilang kaugnay na
item ang natatagpuan ng isang paghahanap. Suriin ang recall pagkatapos ng pag-filter sa RLS.

## Magrekomenda ng mga kaugnay na produkto

`recommend_products(store_id, product_id, limit)` binabasa ang vector ng seed product
sa ilalim ng parehong konteksto ng store, naghahanap ng mga kahawig na produkto, at hindi isinasama ang seed.
Hindi nakalalampas sa RLS o pagsusuri ng store ng application ang product ID mula sa ibang store.
Malinaw na ipinapakita ang mga nawawalang embedding bilang mga error.

Ibinabalik ng search ang mga source product ID, pangalan, paglalarawan, at similarity. Maaaring gamitin ng host
ang mga katotohanang iyon bilang konteksto para sa retrieval-augmented generation, kasama ang mga citation
at paghihiwalay ng mga tagubilin at/data. Hindi nag-iimbento ang halimbawang ito ng deployment ng chat model
o palihim na nagpapadala ng mga resulta ng search sa pangalawang provider.

## Magsanay

Maghanda ng maliit na hanay para sa pagsusuri ng kaugnayan: text ng query, awtorisadong store, inaasahang mga produkto,
at mga item na sadyang walang kaugnayan. Paghambingin ang recall ng semantic at hybrid sa
nakapirming limitasyon, latency, at gastos ng provider. Isama ang mga walang-resultang paghahanap at store na walang
mga vector. Huwag kailanman mag-angkin ng mga sukat mula sa mga ginayang tugon ng provider.

Patakbuhin muna ang mga test ng adapter ng provider mula sa `solution` :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Dapat matapos ang mga test nang walang pagkabigo; gumagamit ang mga ito ng ini-inject na provider.
Pagkatapos ng live ingestion, tiyakin ang bilang ng vector/at mga dimensyon sa bawat store at magpatakbo ng search
gamit ang runtime role. Itala ang aktuwal na modelo,/deployment,/bersiyon at mga petsa kasama ng
mga sukat mo.

Suriin ang pagkaunawa mo: kung pumalya ang mga embedding ng provider, nagbabalik ang search ng
error sa halip na mga gawa-gawang resulta. Nangangailangan ng mga aktuwal na vector na ginawa gamit ang magkakatugmang setting ng modelo at dimensyon ang paghahambing ng kaugnayan sa live na paggamit.
Nangangailangan ng mga aktuwal na vector na ginawa gamit ang magkakatugmang setting ng modelo at dimensyon ang paghahambing ng kaugnayan sa live na paggamit.

## Mga natutuhan mo

Nangangailangan ang kapaki-pakinabang na retrieval ng magkakatugmang vector, paghihiwalay ng tenant, at pagsukat sa
kaugnayan. [Nakaraan: pagbuo ng tool](../06-Tools/README.md) |
[Susunod: pagsubok at pag-debug](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->