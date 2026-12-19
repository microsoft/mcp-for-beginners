# Integrasi carian semantik

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector pilihan **2.18.0**.
Kedua-dua [penyesuai penyedia dan repositori](../../../../11-MCPServerHandsOnLabs/solution/retail.py) serta
[perintah penyerapan](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) ialah sumber yang boleh dijalankan untuk peringkat ini.
Benarkan 45–90 minit, tidak termasuk persediaan dan penyediaan perkhidmatan awan. Lengkapkan
[pembangunan alat](../06-Tools/README.md). Penyerapan dan carian langsung memerlukan
pangkalan data daripada makmal 04 dan konfigurasi penyedia pilihan daripada makmal 03;
ujian penyesuai tidak memerlukan kedua-dua perkhidmatan itu.

## Objektif pembelajaran

- Integrasikan embeddings Azure OpenAI dalam Microsoft Foundry.
- Gunakan keserupaan kosinus pgvector.
- Bina carian produk menggunakan bahasa semula jadi.
- Gabungkan isyarat teks penuh dan vektor.
- Ukur dan optimumkan pertanyaan vektor.
- Jana cadangan berdasarkan keserupaan produk.

## Pastikan penyerapan dan pengambilan serasi

Embedding ialah perwakilan berangka, bukannya pengecam dokumen atau
keizinan. Bandingkan vektor hanya jika vektor itu dihasilkan menggunakan
model/tetapan deployment dan dimensi yang serasi. Sampel ini meminta dimensi 1536
dan menyimpan `vector(1536)`. Pilih deployment yang menyokong permintaan itu;
jangan membuat kesimpulan tentang keserasian berdasarkan nama deployment yang dipilih pengguna.

Penyesuai penyedia aplikasi menggunakan titik akhir sumber bersama
`/openai/v1/embeddings`. Permintaan `model` ialah nama deployment sebenar.
Ia memperoleh token akses Entra yang berasingan untuk penyedia dan tidak meneruskan
token MCP. Lihat [panduan embeddings rasmi](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Tiada fallback kepada vektor rawak atau kedudukan yang direka-reka. Kegagalan HTTP ialah
ralat yang jelas; vektor yang cacat, bukan nombor terhingga, sifar atau panjangnya salah akan ditolak.
Ujian penyedia yang disuntik mengesahkan permintaan keluar dan bentuk respons,
tetapi menyemak deployment dan identiti sebenar memerlukan panggilan langsung dengan
kelayakan yang sesuai.

## Jana vektor produk

Lengkapkan [persediaan pangkalan data](../04-Database/README.md) dan
[konfigurasi penyedia](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Semak penerangan sebelum menghantarnya kepada mana-mana penyedia luaran. Rekod
yang disertakan ialah data sintetik; data katalog sebenar/dan data pelanggan mungkin mempunyai
keperluan residensi data dan kerahsiaan.

Berikan `INGEST_DATABASE_URL` hanya kepada proses penyerapan operator, menggunakan
log masuk terhad yang berasingan dan mewarisi kebenaran `mcp_ingest` daripada makmal 04. Ia boleh membaca
penerangan produk dan membuat upsert embeddings di bawah dasar berskop kedai, tetapi tidak boleh
mengubah suai data jualan atau pelanggan. Ini berasingan daripada log masuk masa jalan. Penyerapan
tidak menerima teks sewenang-wenangnya daripada pemanggil MCP dan tidak didedahkan sebagai alat.

Daripada `solution`, jalankan:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Berikan juga `DATABASE_URL` dan `ALLOWED_STORES` seperti yang diterangkan dalam
[persediaan penyelesaian](../solution/README.md#run-against-real-dependencies), serta
tetapan penyedia daripada makmal 03. Program penyerapan tidak memaparkan sepanduk kejayaan:
keluar secara normal bermaksud proses selesai; ralat akan dicetak jika gagal. Kosongkan
DSN penyerapan daripada terminal selepas itu dengan `Remove-Item Env:INGEST_DATABASE_URL`.

Penyerapan mengehadkan setiap transaksi mengikut kedai, memanggil penyedia sebenar di luar
transaksi, kemudian mengikat vektor yang dipulangkan sebagai nilai SQL. Proses ini tidak
membiarkan transaksi pangkalan data terbuka sementara menunggu permintaan embedding luaran.
Menjalankan semula akan mengemas kini `(store_id, product_id)` embeddings sedia ada.

Makmal kecil ini menggunakan satu deployment yang dikonfigurasikan dan tiada cache embedding. Untuk
pemindahan model, bina semula korpus vektor dalam jadual dan indeks berversi/serta
tukar pertanyaan secara atomik; jangan campurkan vektor lama/dengan vektor baharu. Kunci cache pengeluaran
mesti merangkumi tenant/klasifikasi data, versi model, dimensi dan
teks yang dinormalkan, dengan saiz terhad, tempoh luput dan pembatalan.

## Bandingkan pengambilan semantik dan hibrid

Panggil `search_products` melalui hos yang serasi, seperti pilihan
[persediaan VS Code](../09-VS-Code/README.md), dengan:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Ini ialah objek argumen alat. Alat menyemak kebenaran **sebelum**
memanggil penyedia, jadi kedai yang aksesnya ditolak tidak menggunakan sumber penyedia atau
bacaan pangkalan data. Yang dibekalkan `client.py` hanya menunjukkan `sales_summary` sahaja;
ia tidak melaksanakan carian ini. Tanpa hos yang serasi, gunakan ujian penyedia
dan protokol luar talian; ujian tersebut tidak menguji carian langsung.

Mod semantik menyusun kedudukan berdasarkan `1 - cosine_distance`. Mod hibrid menggabungkan skor itu
dengan skor teks penuh PostgreSQL menggunakan pemberat sampel yang dinyatakan secara jelas, 0.7 dan 0.3.
Skor tersebut bukan kebarangkalian kerelevanan yang ditentukur, dan pemberat itu bukan
nilai optimum yang disokong bukti. Pemutus seri ID produk yang deterministik menstabilkan
kedudukan bagi skor yang sama.

Pertanyaan hibrid tetap ini mengutamakan kejelasan dan penilaian tepat pada set data kecil.
Ia tidak mendakwa menyediakan pengambilan calon HNSW yang cekap. Untuk data yang lebih besar, bandingkan
set calon yang ditapis mengikut tenant, gabungan reciprocal-rank dan garis dasar tepat
sebelum mengubah tingkah laku pengambilan. Gabungan reciprocal-rank menggabungkan kedudukan
berdasarkan kedudukan setiap item dalam senarai; recall mengukur bilangan item relevan
yang ditemui oleh carian. Nilai recall selepas penapisan RLS.

## Cadangkan produk berkaitan

`recommend_products(store_id, product_id, limit)` membaca vektor produk benih
dalam konteks kedai yang sama, membuat pertanyaan untuk produk serupa dan mengecualikan produk benih.
ID produk daripada kedai lain tidak memintas RLS atau semakan kedai aplikasi
. Embedding yang tiada akan menghasilkan ralat yang jelas.

Carian memulangkan ID produk sumber, nama, penerangan dan keserupaan. Hos
boleh menggunakan fakta tersebut sebagai konteks penjanaan diperkukuh pengambilan, berserta petikan
dan pemisahan data/arahan. Sampel ini tidak mereka-reka deployment model sembang
atau menghantar hasil carian secara senyap kepada penyedia kedua.

## Uji

Sediakan set kerelevanan kecil: teks pertanyaan, kedai yang dibenarkan, produk yang dijangka,
serta item yang sengaja tidak relevan. Bandingkan recall semantik dan hibrid pada had
tetap, kependaman dan kos penyedia. Sertakan hasil kosong dan kedai yang
tiada vektor. Jangan sekali-kali mendakwa ukuran ini berdasarkan respons penyedia olok-olok.

Jalankan ujian penyesuai penyedia daripada `solution` terlebih dahulu:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Ujian sepatutnya selesai tanpa kegagalan; ujian ini menggunakan penyedia yang disuntik.
Selepas penyerapan langsung, sahkan bilangan vektor/dan dimensi bagi setiap kedai, kemudian jalankan carian
menggunakan peranan masa jalan. Catat model sebenar/deployment/dan versi serta tarikh
bersama ukuran anda.

Uji pemahaman anda: jika embeddings penyedia gagal, carian akan memulangkan
ralat dan bukannya hasil rekaan. Perbandingan kerelevanan langsung memerlukan
vektor sebenar yang dijana menggunakan tetapan model dan dimensi yang serasi.

## Perkara yang dipelajari

Pengambilan yang berguna memerlukan vektor yang serasi, pengasingan tenant dan kerelevanan yang
diukur. [Sebelumnya: pembangunan alat](../06-Tools/README.md) |
[Seterusnya: pengujian dan penyahpepijatan](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->