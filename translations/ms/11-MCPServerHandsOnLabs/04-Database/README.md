# Reka bentuk pangkalan data dan skema

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector pilihan **2.18.0**.
SQL dalam pelajaran ini ialah persediaan pangkalan data, bukannya pelayan MCP kendiri.
Peruntukkan 45–90 minit, tidak termasuk pemasangan dan penyediaan. Lengkapkan
[persediaan](../03-Setup/README.md); latihan langsung juga memerlukan pemasangan PostgreSQL
sementara, pgvector, `psql`, dan peranan penyediaan.

## Objektif pembelajaran

- Reka bentuk skema runcit berbilang penyewa.
- Gunakan PostgreSQL dengan pgvector.
- Konfigurasikan RLS untuk pengasingan data.
- Jana data ujian sintetik.
- Optimumkan pertanyaan runcit berdasarkan pelan yang diukur.
- Laksanakan dan sahkan prosedur sandaran/dan pemulihan.

## Cipta model runcit yang koheren

Baca [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) dari atas ke bawah sebelum menggunakannya.
Fail ini mencipta enam jadual dengan kunci penyewa:

| Jadual | Tujuan | Hubungan penting |
| --- | --- | --- |
| `stores` | Daftar penyewa | `store_id` kunci primer |
| `products` | Katalog, harga dan inventori | `(store_id, product_id)` |
| `customers` | Rekod pelanggan sintetik | `(store_id, customer_id)` |
| `sales` | Pembelian pelanggan bertarikh | Kunci asing pelanggan komposit |
| `sale_items` | Kuantiti dan harga produk pada masa jualan | Kunci asing jualan dan produk komposit |
| `product_embeddings` | Vektor carian | Kunci asing produk komposit |

Harga semasa jualan disimpan pada item baris, supaya perubahan harga katalog kemudian tidak
menulis semula hasil sejarah. Kekangan numerik menghalang harga dan
inventori negatif serta kuantiti jualan bukan positif. Kunci komposit menghalang rujukan merentas kedai
walaupun kedai menggunakan semula ID produk berangka yang sama/dan ID pelanggan.

Kesemua enam jadual mengaktifkan dan mewajibkan RLS. Dasar SELECT membandingkan `store_id`
dengan tetapan setempat transaksi dan tidak memulangkan sebarang baris jika tetapan itu
tiada atau/kosong. Peranan `mcp_reader` hanya menerima kebenaran SELECT.

## Sediakan pangkalan data makmal sementara

Gunakan pemasangan PostgreSQL terpencil dengan pgvector tersedia dan pendengar gelung balik
yang dilindungi kata laluan atau perkhidmatan persendirian yang diluluskan. Jangan dayakan
pengesahan trust, dedahkan hos kongsi atau gunakan semula pangkalan data pengeluaran.

Sebagai operator, cipta **pangkalan data khusus baharu yang kosong** menggunakan
alatan pangkalan data anda yang diluluskan. Contohnya, dengan alatan `createdb` PostgreSQL `psql` dan alatan
yang dipasang, pilih hos yang dimaksudkan dan pengguna penyediaan melalui
konfigurasi libpq yang dilindungi. Identiti penyediaan memerlukan kebenaran untuk
mencipta pangkalan data, peranan dan sambungan. Pada kluster kongsi, semak dahulu bahawa
nama peranan `mcp_reader` dan `mcp_ingest` belum digunakan: peranan adalah pada peringkat
seluruh kluster.

Arahan berikut dijalankan daripada `solution`. Gunakan gesaan kata laluan atau fail
kredensial yang dilindungi dan bukannya membenamkan kata laluan dalam arahan:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` biasanya tidak memaparkan apa-apa apabila berjaya; setiap `psql` arahan berakhir dengan
`COMMIT`. Hentikan jika mana-mana arahan gagal. Fail-fail ini mencipta objek; fail-fail ini tidak menggugurkan
pangkalan data sedia ada atau menulis ganti makmal terdahulu secara senyap. Data benih memerlukan
pengguna super penyediaan kerana RLS paksa terpakai kepada pemilik biasa.

Dalam kluster khusus itu, sediakan log masuk bukan pemilik yang mewarisi
`mcp_reader`. Gunakan gesaan kata laluan interaktif, bukan kata laluan SQL yang dimasukkan ke dalam kod:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

Dalam psql, jalankan `\password zava_app`, kemudian berikan CONNECT pada pangkalan data makmal khusus
mengikut keperluan dasar akses pangkalan data anda. Asingkan peranan penyediaan
dan peranan pemasukan data daripada `zava_app`. Sahkan bahawa log masuk masa jalan tidak boleh
mencipta objek dalam `public` atau `retail`; tarik balik keistimewaan penciptaan skema awam
jika tetapan lalai kluster anda masih memberikannya.

Untuk peringkat pembenaman, cipta **log masuk yang** berbeza dan mewarisi `mcp_ingest`
serta tetapkan kata laluannya secara interaktif:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Skema ini memberikan kumpulan tersebut akses baca serta INSERT/dan UPDATE pada pembenaman sahaja,
dengan dasar penulisan yang terhad kepada kedai. Skema ini tidak memberikan kebenaran menulis kepada jualan/atau pelanggan dan tidak memberikan
keahlian kepada log masuk masa jalan. Gunakan log masuk ini hanya untuk `INGEST_DATABASE_URL`.

Fail benih mengandungi dua kedai, tiga produk, pelanggan sintetik dan
jualan dengan jumlah yang diketahui. Fail ini mengandungi **tiada pembenaman rekaan**. Jalankannya sebagai
pengguna super penyediaan khusus; RLS paksa bukan alasan untuk
memberikan kebenaran menulis kepada peranan masa jalan.

## Sahkan pengasingan sebenar

Konfigurasikan `TEST_DATABASE_URL` dengan log masuk masa jalan terhad dan jalankan
[ujian RLS langsung](../solution/README.md#verify-real-postgresql-isolation).
Ujian ini memeriksa konteks yang tiada, kedua-dua kedai pada kumpulan sambungan satu sambungan, permintaan serentak,
pembersihan rollback dan penulisan yang dinafikan.

Mock transaksi luar talian tidak membuktikan RLS. Penghurai PostgreSQL tidak membuktikan
bahawa sambungan pgvector wujud atau geran peranan dan dasar berfungsi. Jalankan
ujian langsung terhadap pangkalan data anda sendiri untuk menyemak sifat-sifat tersebut.

## Fahami storan vektor dan indeks

Contoh ini menggunakan `vector(1536)`, jarak kosinus dan indeks HNSW. Ini ialah
pilihan skema yang jelas, bukannya dakwaan tentang output setiap model. Pembenaman
pertanyaan dan pemasukan data mesti menggunakan konfigurasi model/dan dimensi yang sama.
Semak [carian semantik](../07-Semantic-Search/README.md) sebelum menjana vektor.
Jarak kosinus membandingkan arah vektor. Hierarchical Navigable Small World
((HNSW)) ialah indeks untuk mencari vektor berdekatan dengan cekap.

Pertanyaan jualan yang terhad menggunakan indeks `(store_id, sold_on)` . Perihalan produk
mempunyai Generalized Inverted Index ((GIN)) untuk carian teks penuh. Pertanyaan
kedudukan hibrid gabungan yang ringkas mungkin tidak
menggunakan indeks teks atau/vektor dengan optimum; kekalkan kedudukan tepat untuk makmal kecil,
kemudian nilai pengambilan calon/dan gabungan serta pelan pemilihan penyewa pada data sebenar.

Gunakan `EXPLAIN (ANALYZE, BUFFERS)` pada pertanyaan baca sahaja yang mewakili keadaan sebenar dalam pangkalan data
. Bandingkan pelan dan hasil sebelum dan/selepas pengindeksan. Jangan paksa
`enable_seqscan=off`, tetapkan tetapan pelayan istimewa pada sambungan kumpulan biasa,
atau dakwa angka daya pemprosesan tanpa pengukuran.

## Latihan sandaran dan pemulihan

Dengan menggunakan `pg_dump`yang diluluskan, sandarkan pangkalan data makmal khusus sahaja dalam format
tersuai. Pulihkan ke **pangkalan data sementara berbeza yang kosong** dengan `pg_restore`
dan hentikan jika berlaku ralat. Peranan ialah objek pada peringkat kluster; cipta semula keahlian
peranan terhad dengan teliti dan semak geran selepas pemulihan.

Sahkan bilangan baris, jumlah hasil yang diketahui, dimensi vektor, penafian RLS tanpa
konteks dan hasil kedai yang dibenarkan terhadap pangkalan data yang dipulihkan. Fail
yang wujud pada cakera belum membuktikan ujian pemulihan berjaya. Lindungi fail sandaran sebagai
data sensitif dan patuhi dasar pengekalan organisasi anda.

Semak pemahaman anda: log masuk masa jalan tidak boleh memiliki jadual atau memintas
RLS. Data benih merangkumi hasil Seattle sebanyak `"160.00"` untuk dua jaket hujan;
ujian langsung mengesahkannya terhadap pangkalan data sebenar.

## Perkara yang telah dipelajari

Integriti skema, keistimewaan minimum, RLS dan skop transaksi saling
mengukuhkan. [Sebelumnya: persediaan](../03-Setup/README.md) |
[Seterusnya: pelaksanaan pelayan](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->