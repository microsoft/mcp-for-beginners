# Desain basis data dan skema

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector opsional **2.18.0**.
SQL dalam pelajaran ini digunakan untuk menyiapkan basis data, bukan sebagai server MCP mandiri.
Alokasikan 45–90 menit, di luar instalasi dan penyediaan. Selesaikan
[penyiapan](../03-Setup/README.md); latihan langsung juga memerlukan
instalasi PostgreSQL sementara, pgvector, `psql`, dan peran penyediaan.

## Tujuan pembelajaran

- Merancang skema ritel multi-tenant.
- Menggunakan PostgreSQL dengan pgvector.
- Mengonfigurasi RLS untuk isolasi data.
- Membuat data uji sintetis.
- Mengoptimalkan kueri ritel berdasarkan rencana yang diukur.
- Menerapkan dan memverifikasi prosedur pencadangan/dan pemulihan.

## Membuat model ritel yang koheren

Baca [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) dari awal hingga akhir sebelum menerapkannya.
File ini membuat enam tabel dengan kunci tenant:

| Tabel | Tujuan | Relasi penting |
| --- | --- | --- |
| `stores` | Registri tenant | `store_id` kunci utama |
| `products` | Katalog, harga, dan inventaris | `(store_id, product_id)` |
| `customers` | Catatan pelanggan sintetis | `(store_id, customer_id)` |
| `sales` | Pembelian pelanggan bertanggal | Kunci asing pelanggan komposit |
| `sale_items` | Kuantitas dan harga produk saat penjualan | Kunci asing penjualan dan produk komposit |
| `product_embeddings` | Vektor pencarian | Kunci asing produk komposit |

Harga saat penjualan disimpan pada item baris, sehingga perubahan harga katalog selanjutnya tidak
menulis ulang pendapatan historis. Batasan numerik mencegah harga dan
inventaris negatif, serta kuantitas penjualan nonpositif. Kunci komposit mencegah
referensi lintas toko, bahkan ketika toko menggunakan ulang ID produk numerik/dan pelanggan.

Semua enam tabel mengaktifkan dan mewajibkan RLS. Kebijakan SELECT membandingkan `store_id`
dengan pengaturan lokal transaksi dan tidak mengembalikan baris apa pun jika pengaturan itu
tidak ada/atau kosong. Peran `mcp_reader` hanya menerima izin SELECT.

## Menyiapkan basis data lab sementara

Gunakan instalasi PostgreSQL terisolasi dengan pgvector yang tersedia serta
listener loopback yang dilindungi kata sandi atau layanan privat yang disetujui. Jangan aktifkan
autentikasi trust, membuka host bersama, atau menggunakan ulang basis data produksi.

Sebagai operator, buat **basis data khusus baru yang kosong** menggunakan
perangkat basis data yang disetujui. Misalnya, dengan alat `createdb` dan `psql` PostgreSQL
yang terpasang, pilih terlebih dahulu host yang dimaksud dan pengguna penyediaan melalui
konfigurasi libpq yang terlindungi. Identitas penyediaan harus memiliki izin untuk
membuat basis data, peran, dan ekstensi. Pada klaster bersama, pastikan terlebih dahulu bahwa
nama peran `mcp_reader` dan `mcp_ingest` belum digunakan: peran memiliki cakupan
seluruh klaster.

Perintah berikut dijalankan dari `solution`. Gunakan permintaan kata sandi atau
file kredensial terlindungi alih-alih menyematkan kata sandi dalam perintah:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` biasanya tidak menampilkan apa pun jika berhasil; setiap `psql` perintah diakhiri dengan
`COMMIT`. Hentikan proses jika ada perintah yang gagal. Berkas-berkas tersebut membuat objek; berkas itu tidak menghapus
basis data yang sudah ada atau secara diam-diam menimpa lab sebelumnya. Seed memerlukan
superuser penyediaan karena RLS wajib berlaku bagi pemilik biasa.

Di klaster khusus tersebut, sediakan login non-pemilik yang mewarisi
`mcp_reader`. Gunakan permintaan kata sandi interaktif, bukan kata sandi SQL yang dimasukkan ke repositori:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

Di psql, jalankan `\password zava_app`, lalu berikan izin CONNECT pada basis data lab khusus
sesuai kebutuhan kebijakan akses basis data Anda. Pisahkan peran penyediaan
dan peran pemasukan data dari `zava_app`. Pastikan login runtime tidak dapat
membuat objek di `public` atau `retail`; cabut hak istimewa pembuatan skema publik
jika pengaturan bawaan klaster Anda masih memberikannya.

Untuk tahap embedding, buat login **yang berbeda** yang mewarisi `mcp_ingest`
dan tetapkan kata sandinya secara interaktif:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Skema memberikan akses baca ke grup ini, serta INSERT/dan UPDATE hanya pada embedding,
dengan kebijakan penulisan yang dibatasi per toko. Skema tidak memberikan izin penulisan pada penjualan/atau pelanggan, maupun
keanggotaan bagi login runtime. Gunakan login ini hanya untuk `INGEST_DATABASE_URL`.

File seed berisi dua toko, tiga produk, pelanggan sintetis, dan
penjualan dengan total yang diketahui. File ini tidak berisi **embedding rekaan**. Jalankan file tersebut sebagai
superuser penyediaan khusus; RLS wajib berlaku dan bukan alasan untuk
memberikan izin penulisan kepada peran runtime.

## Memverifikasi isolasi yang sebenarnya

Konfigurasikan `TEST_DATABASE_URL` dengan login runtime terbatas, lalu jalankan
[uji RLS langsung](../solution/README.md#verify-real-postgresql-isolation).
Uji ini memeriksa konteks yang tidak ada, kedua toko pada kumpulan koneksi satu koneksi, permintaan serentak,
pembersihan rollback, dan penolakan penulisan.

Mock transaksi offline tidak membuktikan RLS. Parser PostgreSQL tidak membuktikan
bahwa ekstensi pgvector tersedia atau bahwa pemberian peran dan kebijakan berfungsi. Jalankan
pengujian langsung pada basis data Anda sendiri untuk memeriksa hal-hal tersebut.

## Memahami penyimpanan vektor dan indeks

Contoh ini menggunakan `vector(1536)`, jarak kosinus, dan indeks HNSW. Ini adalah
pilihan skema yang eksplisit, bukan klaim mengenai keluaran setiap model. Embedding untuk pemasukan data dan
kueri harus menggunakan konfigurasi model deployment dan dimensi yang/sama.
Tinjau [pencarian semantik](../07-Semantic-Search/README.md) sebelum membuat vektor.
Jarak kosinus membandingkan arah vektor. Hierarchical Navigable Small World
((HNSW)) adalah indeks untuk menemukan vektor terdekat secara efisien.

Kueri penjualan dengan batasan memiliki `(store_id, sold_on)` indeks. Deskripsi produk
memiliki Generalized Inverted Index ((GIN)) untuk pencarian teks lengkap. Kueri pemeringkatan hibrida gabungan yang sederhana
mungkin tidak
menggunakan indeks teks/atau vektor secara optimal; gunakan pemeringkatan eksak untuk lab kecil,
lalu evaluasi pengambilan kandidat/dan penggabungan peringkat serta rencana selektif-tenant dengan data nyata.

Gunakan `EXPLAIN (ANALYZE, BUFFERS)` pada kueri hanya-baca yang representatif dalam basis data
uji. Bandingkan rencana dan hasil sebelum dan/sesudah pengindeksan. Jangan memaksakan
`enable_seqscan=off`, menetapkan pengaturan server berhak istimewa pada koneksi kumpulan biasa,
atau mengklaim angka throughput tanpa pengukuran.

## Latihan pencadangan dan pemulihan

Dengan menggunakan `pg_dump`, cadangkan hanya basis data lab khusus Anda dalam format
khusus. Pulihkan ke **basis data sementara lain yang kosong** menggunakan `pg_restore`
dan hentikan jika terjadi kesalahan. Peran adalah objek tingkat klaster; buat ulang keanggotaan
peran terbatas dengan cermat dan tinjau izin setelah pemulihan.

Verifikasi jumlah baris, total pendapatan yang diketahui, dimensi vektor, penolakan RLS tanpa
konteks, dan hasil untuk toko yang diizinkan terhadap basis data yang dipulihkan. Keberadaan file
di disk bukan berarti uji pemulihan berhasil. Lindungi file cadangan sebagai
data sensitif dan terapkan kebijakan retensi organisasi Anda.

Uji pemahaman Anda: login runtime tidak boleh memiliki tabel atau melewati
RLS. Seed mencakup pendapatan Seattle sebesar `"160.00"` untuk dua jaket hujan;
pengujian langsung memverifikasi hal ini terhadap basis data sebenarnya.

## Hal yang telah Anda pelajari

Integritas skema, hak akses minimum, RLS, dan cakupan transaksi saling memperkuat.
satu sama lain. [Sebelumnya: penyiapan](../03-Setup/README.md) |
[Berikutnya: implementasi server](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->