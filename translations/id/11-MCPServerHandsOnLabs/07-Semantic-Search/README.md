# Integrasi pencarian semantik

Pelajaran ini mengacu pada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector opsional **2.18.0**.
Adapter [provider dan repositori](../../../../11-MCPServerHandsOnLabs/solution/retail.py) serta
[perintah ingestion](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) merupakan sumber yang dapat dijalankan untuk tahap ini.
Sediakan waktu 45–90 menit, di luar penyiapan dan penyediaan cloud. Selesaikan
[pengembangan tool](../06-Tools/README.md). Ingestion dan pencarian langsung memerlukan
database dari lab 04 dan konfigurasi provider opsional dari lab 03;
pengujian adapter tidak memerlukan kedua layanan tersebut.

## Tujuan pembelajaran

- Integrasikan embedding Azure OpenAI di Microsoft Foundry.
- Gunakan kemiripan kosinus pgvector.
- Bangun pencarian produk dengan bahasa alami.
- Gabungkan sinyal teks lengkap dan vektor.
- Ukur dan optimalkan kueri vektor.
- Buat rekomendasi berdasarkan kemiripan produk.

## Pastikan ingestion dan pengambilan data tetap kompatibel

Embedding adalah representasi numerik, bukan pengenal dokumen atau
izin. Bandingkan vektor hanya jika vektor tersebut dihasilkan menggunakan
model/dan pengaturan deployment yang kompatibel. Contoh ini meminta 1536 dimensi
dan menyimpannya di `vector(1536)`. Pilih deployment yang mendukung permintaan tersebut;
jangan menyimpulkan kompatibilitas dari nama deployment yang dipilih pengguna.

Adapter provider aplikasi menggunakan endpoint resource ditambah
`/openai/v1/embeddings`. Nilai `model` dalam permintaan adalah nama deployment yang sebenarnya.
Adapter memperoleh token akses Entra terpisah untuk provider dan tidak meneruskan
token MCP. Lihat [panduan embedding resmi](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Tidak ada fallback ke vektor acak atau peringkat yang dibuat-buat. Kegagalan HTTP
ditampilkan sebagai error; vektor yang formatnya salah, tidak terbatas, nol, atau panjangnya tidak sesuai akan ditolak.
Pengujian provider yang diinjeksi memverifikasi permintaan keluar dan bentuk respons,
tetapi pemeriksaan deployment dan identitas nyata memerlukan panggilan langsung dengan
kredensial yang sesuai.

## Buat vektor produk

Selesaikan [penyiapan database](../04-Database/README.md) dan
[konfigurasi provider](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Tinjau deskripsi sebelum mengirimkannya ke provider eksternal mana pun. Data
yang disertakan bersifat sintetis; data katalog/dan pelanggan nyata mungkin memiliki persyaratan tambahan terkait
residensi dan kerahasiaan data.

Berikan `INGEST_DATABASE_URL` hanya kepada proses ingestion operator, menggunakan
login terbatas terpisah yang mewarisi izin `mcp_ingest` dari lab 04. Login ini dapat membaca
deskripsi produk dan melakukan upsert embedding dengan kebijakan yang tercakup dalam lingkup toko, tetapi tidak dapat
mengubah data penjualan atau pelanggan. Login ini terpisah dari login runtime. Ingestion
tidak menerima teks sembarang dari pemanggil MCP dan tidak diekspos sebagai tool.

Dari `solution`, jalankan:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Berikan juga `DATABASE_URL` dan `ALLOWED_STORES` seperti yang dijelaskan dalam
[penyiapan solusi](../solution/README.md#run-against-real-dependencies), serta
pengaturan provider dari lab 03. Program ingestion tidak menampilkan pesan sukses:
keluar normal berarti proses selesai; jika gagal, error akan dicetak. Hapus
DSN ingestion dari terminal setelahnya dengan `Remove-Item Env:INGEST_DATABASE_URL`.

Ingestion membatasi setiap transaksi berdasarkan toko, memanggil provider sebenarnya di luar
transaksi, lalu mengikat vektor yang dikembalikan sebagai nilai SQL. Ingestion tidak
membiarkan transaksi database terbuka sambil menunggu permintaan embedding eksternal.
Menjalankan ulang akan memperbarui `(store_id, product_id)` embedding yang sudah ada.

Lab singkat ini menggunakan satu deployment yang dikonfigurasi dan tanpa cache embedding. Untuk
migrasi model, bangun ulang korpus vektor dalam tabel berversi/yang memiliki indeks, lalu
alihkah kueri secara atomik; jangan campur vektor lama dan/baru. Kunci cache produksi
harus mencakup tenant,/klasifikasi data, versi model, dimensi, dan
teks yang dinormalisasi, dengan ukuran terbatas, masa kedaluwarsa, dan invalidasi.

## Bandingkan pengambilan semantik dan hibrida

Panggil `search_products` melalui host yang kompatibel, seperti konfigurasi opsional
[VS Code](../09-VS-Code/README.md), dengan:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Ini adalah objek argumen tool. Tool memeriksa otorisasi **sebelum**
memanggil provider, sehingga toko yang aksesnya ditolak tidak menggunakan sumber daya provider maupun
membaca database. Contoh yang diberikan `client.py` hanya menunjukkan `sales_summary` ;
contoh tersebut tidak menjalankan pencarian ini. Jika tidak memiliki host yang kompatibel, gunakan
pengujian provider dan protokol offline; pengujian itu tidak mencakup pencarian langsung.

Mode semantik memberi peringkat berdasarkan `1 - cosine_distance`. Mode hibrida menggabungkan skor tersebut
dengan peringkat teks lengkap PostgreSQL menggunakan bobot sampel eksplisit, 0,7 dan 0,3.
Skor tersebut bukan probabilitas relevansi yang terkalibrasi, dan bobotnya bukan
nilai optimum yang didukung bukti. Pemecah seri berdasarkan ID produk yang deterministik menstabilkan
peringkat untuk skor yang sama.

Kueri hibrida tetap ini mengutamakan kejelasan dan evaluasi yang tepat pada set data kecil.
Kueri ini tidak mengklaim pengambilan kandidat HNSW yang efisien. Untuk data yang lebih besar, bandingkan
set kandidat yang difilter berdasarkan tenant, reciprocal-rank fusion, dan baseline eksak
sebelum mengubah perilaku pengambilan data. Reciprocal-rank fusion menggabungkan peringkat
menggunakan posisi setiap item dalam daftar; recall mengukur berapa banyak item relevan
yang ditemukan oleh pencarian. Evaluasi recall setelah pemfilteran RLS.

## Rekomendasikan produk terkait

`recommend_products(store_id, product_id, limit)` membaca vektor produk awal
dalam konteks toko yang sama, mencari produk serupa, dan mengecualikan produk awal.
ID produk dari toko lain tidak dapat melewati RLS atau pemeriksaan toko aplikasi
. Embedding yang tidak ada akan menghasilkan error secara eksplisit.

Pencarian mengembalikan ID produk sumber, nama, deskripsi, dan kemiripan. Host
dapat menggunakan fakta tersebut sebagai konteks untuk generasi yang ditambah pengambilan data, dengan sitasi
dan pemisahan/data instruksi. Contoh ini tidak mengada-adakan deployment model chat
atau diam-diam mengirim hasil pencarian ke provider kedua.

## Latihan

Siapkan set relevansi kecil: teks kueri, toko yang diotorisasi, produk yang diharapkan,
dan item yang sengaja dibuat tidak relevan. Bandingkan recall semantik dan hibrida pada
batas hasil yang tetap, latensi, dan biaya provider. Sertakan hasil kosong dan toko yang
tidak memiliki vektor. Jangan pernah mengklaim pengukuran ini berdasarkan respons provider yang di-mock.

Jalankan pengujian adapter provider dari `solution` terlebih dahulu:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Pengujian harus selesai tanpa kegagalan; pengujian ini menggunakan provider yang diinjeksi.
Setelah ingestion langsung, verifikasi jumlah vektor dan/dimensi per toko, lalu jalankan pencarian
menggunakan peran runtime. Catat model sebenarnya,/deployment,/versi, dan tanggal bersama
pengukuran Anda.

Uji pemahaman Anda: jika embedding provider gagal, pencarian mengembalikan
error, bukan hasil yang direkayasa. Perbandingan relevansi langsung memerlukan
vektor nyata yang dihasilkan dengan pengaturan model dan dimensi yang kompatibel.

## Hal yang Anda pelajari

Pengambilan data yang bermanfaat memerlukan vektor yang kompatibel, isolasi tenant, dan relevansi yang
diukur. [Sebelumnya: pengembangan tool](../06-Tools/README.md) |
[Berikutnya: pengujian dan debugging](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->