# Disenyo ng database at schema

Nakaayon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gumamit ng CPython **3.13.17**, **mcp 2.3.0**, at opsyonal na Inspector **2.18.0**.
Ginagamit ang SQL sa araling ito para sa pagse-set up ng database, hindi para sa isang hiwalay na MCP server.
Maglaan ng 45–90 minuto, hindi kasama ang pag-install at paglalaan ng mga mapagkukunan. Kumpletuhin ang
[pagse-set up](../03-Setup/README.md); kailangan din sa aktuwal na pagsasanay ang
isang disposable na PostgreSQL installation, pgvector, `psql`, at isang provisioning role.

## Mga layunin sa pagkatuto

- Magdisenyo ng retail schema na sumusuporta sa maraming tenant.
- Gumamit ng PostgreSQL at pgvector.
- I-configure ang RLS para sa paghihiwalay ng data.
- Bumuo ng sintetikong test data.
- I-optimize ang mga retail query batay sa mga sinukat na execution plan.
- Magpatupad at mag-verify ng mga pamamaraan sa pag-backup at/pagbawi.

## Bumuo ng magkakaugnay na retail model

Basahin ang [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) mula simula hanggang dulo bago ito ilapat.
Gumagawa ito ng anim na talahanayan na may mga tenant key:

| Talahanayan | Layunin | Mahalagang ugnayan |
| --- | --- | --- |
| `stores` | Rehistro ng tenant | `store_id` pangunahing key |
| `products` | Katalogo, presyo at imbentaryo | `(store_id, product_id)` |
| `customers` | Mga sintetikong rekord ng customer | `(store_id, customer_id)` |
| `sales` | Mga pagbili ng customer na may petsa | Composite na foreign key ng customer |
| `sale_items` | Dami at presyo ng produkto noong ibenta | Composite na foreign key ng bentahan at produkto |
| `product_embeddings` | Mga vector para sa paghahanap | Composite na foreign key ng produkto |

Dapat nasa item ng bentahan ang presyong ginamit noong bentahan, para hindi mabago ng mga pagbabago sa presyo ng katalogo sa hinaharap ang
mga rekord ng makasaysayang kita. Pinipigilan ng mga numeric constraint ang mga negatibong presyo at
imbentaryo, gayundin ang mga dami ng bentahang hindi positibo. Pinipigilan ng mga composite key ang mga cross-store
na reference kahit magkapareho ang numeric na ID ng produkto/at customer sa magkakaibang tindahan.

In-e-enable at ipinipilit ang RLS sa lahat ng anim na talahanayan. Inihahambing ng SELECT policy ang `store_id`
sa isang transaction-local na setting at walang ibinabalik na row kapag
wala/o walang laman. Ang `mcp_reader` role ay SELECT lang ang natatanggap.

## Maglaan ng disposable na database para sa pagsasanay

Gumamit ng nakahiwalay na PostgreSQL installation na may available na pgvector at
listener na loopback na protektado ng password o aprubadong pribadong serbisyo. Huwag i-enable ang
trust authentication, maglantad ng shared host, o gumamit muli ng production database.

Bilang operator, gumawa ng **bagong bakanteng database na nakalaan para rito** gamit ang aprubado mong
mga tool sa database. Halimbawa, kung naka-install ang PostgreSQL `createdb` at `psql` tools
nito, piliin muna ang nilalayong host at provisioning user sa pamamagitan ng
protektadong configuration ng libpq. Kailangang may pahintulot ang provisioning identity na
gumawa ng database, mga role at extension. Sa isang shared cluster, tiyakin muna na
hindi pa ginagamit ang mga pangalan ng role na `mcp_reader` at `mcp_ingest` : saklaw ng buong cluster ang mga role
.

Patakbuhin ang mga sumusunod na command mula sa `solution`. Gumamit ng prompt para sa password o protektadong
credential file sa halip na isama ang password sa isang command:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` karaniwang walang inilalabas kapag matagumpay; nagtatapos ang bawat `psql` command sa
`COMMIT`. Ihinto ang proseso kung may mabigong command. Gumagawa ng mga object ang mga file; hindi nito binubura ang
mga umiiral na database o tahimik na pinapatungan ang naunang lab. Nangangailangan ang seed ng
provisioning superuser dahil naaangkop ang forced RLS sa mga karaniwang may-ari.

Sa nakalaang cluster na iyon, maglaan ng login na hindi may-ari at nagmamana ng
`mcp_reader`. Gumamit ng interactive na prompt para sa password, hindi ng password sa SQL na isinusumite sa repository:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

Sa psql, patakbuhin ang `\password zava_app`, at pagkatapos ay ibigay ang CONNECT sa nakalaang lab
database ayon sa pangangailangan ng patakaran mo sa pag-access sa database. Panatilihing hiwalay ang provisioning role
at ingestion role sa `zava_app`. Tiyaking hindi makakagawa ng
mga object sa `public` o `retail`ang runtime login; bawiin ang pribilehiyo ng paggawa sa public schema
kung ibinibigay pa rin ito ng mga default ng cluster mo.

Para sa yugto ng pag-embed, gumawa ng **ibang** login na nagmamana ng `mcp_ingest`
at itakda ang password nito gamit ang interactive na prompt:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Nagbibigay ang schema ng read access sa grupong ito, pati INSERT/at UPDATE sa mga embedding lamang,
na may mga write policy na nakatali sa tindahan. Hindi nito ipinagkakaloob ang pagsulat sa mga bentahan/o customer, o pagiging
miyembro sa runtime login. Gamitin lang ang login na ito para sa `INGEST_DATABASE_URL`.

May dalawang tindahan, tatlong produkto, mga sintetikong customer, at
mga bentahang may tiyak na kabuuan sa seed file. Wala itong **pekeng embedding**. Patakbuhin ito bilang
nakalaang provisioning superuser; hindi dahilan ang forced RLS para
bigyan ng pahintulot sa pagsulat ang runtime role.

## Tiyakin ang aktuwal na paghihiwalay

I-configure ang `TEST_DATABASE_URL` gamit ang runtime login na may limitadong pahintulot, at patakbuhin ang
[aktuwal na RLS test](../solution/README.md#verify-real-postgresql-isolation).
Sinusuri nito ang nawawalang konteksto, ang dalawang tindahan sa iisang connection pool, mga kasabay na kahilingan, paglilinis matapos ang rollback, at pagtanggi sa mga pagsulat.
Hindi napapatunayan ng mga offline na transaction mock ang RLS. Hindi rin napapatunayan ng PostgreSQL parser na umiiral ang pgvector extension o gumagana ang mga grant at policy ng role. Patakbuhin ang

offline na test laban sa sarili mong database para masuri ang mga katangiang iyon.
Nauunawaan ang pag-iimbak ng vector at mga index
Gumagamit ang halimbawa ng

## cosine distance at HNSW index. Tahasang pinili ang schema na ito; hindi ito pahayag tungkol sa output ng bawat modelo. Kailangang gumamit ang mga embedding sa ingestion at

query ng magkaparehong deployment `vector(1536)`configuration ng modelo at dimensiyon.
Suriin ang
semantic search/bago bumuo ng mga vector.
Inihahambing ng cosine distance ang mga direksiyon ng vector. Ang Hierarchical Navigable Small World [HNSW](../07-Semantic-Search/README.md) ay isang index para mahusay na makahanap ng mga kalapit na vector.
May
(index ang query ng bentahang may hangganan. May Generalized Inverted Index naman ang mga paglalarawan ng produkto) GIN

para sa full-text search. Maaaring hindi `(store_id, sold_on)` gumamit nang mahusay ng text o
vector index ang simple (pinagsamang hybrid-ranking query; panatilihin ang eksaktong ranking para sa maliliit na lab,) pagkatapos ay suriin ang pagkuha ng mga kandidato,
pagsasanib ng mga resulta, at mga planong pumipili batay sa tenant gamit ang totoong data.
Gamitin ang/sa mga kinatawang query na read-only sa isang test
database. Ihambing ang mga execution plan at resulta bago at/pagkatapos mag-index. Huwag pilitin ang

, magtakda ng mga pribilehiyadong server setting sa mga ordinaryong koneksiyon ng pool, o magpahayag ng mga bilang ng throughput nang walang mga sukat. `EXPLAIN (ANALYZE, BUFFERS)` Pagsasanay sa pag-backup at pagbawi
Gamit ang aprubadong/, i-back up lamang ang nakalaang lab database mo sa custom
`enable_seqscan=off`format. Ibalik ito sa isang
ibang bakanteng disposable na database

## gamit ang

at ihinto kapag may error. Mga object sa antas ng cluster ang mga role; likhain muli nang sinasadya ang membership ng role na may limitadong pahintulot at suriin ang mga grant matapos ang restore. `pg_dump`Tiyakin ang dami ng row, mga kilalang kabuuan ng kita, dimensiyon ng vector, pagtanggi ng RLS kapag walang konteksto, at mga resulta para sa awtorisadong tindahan sa na-restore na database. Hindi nangangahulugang matagumpay ang pagsubok sa pagbawi dahil lang may file
sa disk. Ituring na sensitibong data ang mga backup file at sundin ang patakaran ng organisasyon mo sa pagpapanatili ng data. **Suriin ang iyong pagkaunawa: hindi dapat nagmamay-ari ng mga talahanayan o lumalampas sa** RLS ang runtime login. Kasama sa seed ang kita sa Seattle na `pg_restore`
para sa dalawang kapote;
bine-verify ito ng aktuwal na test laban sa totoong database.

Mga natutuhan mo
Magkakaugnay ang integridad ng schema, pinakamababang pribilehiyo, RLS, at saklaw ng transaksiyon.
Nakaraan: pagse-set up
Susunod: pagpapatupad ng server

Magpatupad ng backup at
pagbawi. `"160.00"` Composite na foreign key ng customer
Composite na foreign key ng bentahan at produkto

## Composite na foreign key ng produkto

sa
para sa [Gamitin ang](../03-Setup/README.md) |
[sa mga query na read-only na kinatawan sa isang test database.](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->