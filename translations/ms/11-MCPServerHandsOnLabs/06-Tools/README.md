# Pembangunan alat

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector pilihan **2.18.0**.
Semua alat berada dalam [pelayan kanonik](../../../../11-MCPServerHandsOnLabs/solution/server.py); jangan bina
aplikasi kedua daripada cebisan kod.
Peruntukkan 45–90 minit, tidak termasuk persediaan. Lengkapkan
[pelaksanaan pelayan](../05-MCP-Server/README.md) dan pasang
[keperluan ujian](../solution/README.md#run-without-external-services).

## Objektif pembelajaran

- Reka alat dengan parameter yang disahkan.
- Laksanakan akses pangkalan data yang tahan terhadap suntikan SQL.
- Dedahkan introspeksi skema yang berguna.
- Bina analitik jualan tersuai.
- Paparkan ralat dengan jelas dan jangan mereka-reka data sebagai pengganti.
- Hadkan kerja alat dan ukur prestasi.

## Pilih kontrak yang terhad

| Alat | Hujah perniagaan wajib | Hasil |
| --- | --- | --- |
| `health` | `store_id` | Kesediaan pangkalan data |
| `schema` | `store_id` | Jadual runcit yang kelihatan/metadata lajur |
| `sales_summary` | `start`, `end`; `store_id` dibekalkan atau dipilih melalui MRTR | Agregat hasil 50 produk teratas |
| `search_products` | `store_id`, `query`; pilihan, terhad `limit`, `mode` | Padanan produk semantik atau hibrid |
| `recommend_products` | `store_id`, positif `product_id`; pilihan, terhad `limit` | Produk serupa yang dibenarkan, tidak termasuk produk benih |

Tarikh mentakrifkan selang separuh terbuka `[start, end)` paling lama 366 hari. Teks
ialah 1–1000 aksara; had hasil ialah 1–50. Pengecam kedai mempunyai format
terhad, tetapi **senarai izin prinsipal**, —bukan format itu—yang memberikan akses.

Anotasi alat baca sahaja membantu hos membuat keputusan. Anotasi itu tidak menguatkuasakan
kebenaran. Kebenaran, transaksi baca sahaja, geran SELECT sahaja, RLS,
dan pengikatan parameterlah yang berbuat demikian.

## Gantikan SQL arbitrari dengan pertanyaan bernama

Aplikasi ini menyokong penemuan skema dan analisis hasil melalui operasi
yang jelas. Model tidak boleh menghantar SQL, memilih peranan
sambungan, menetapkan konteks RLS secara langsung atau memberikan pengecam arbitrari.

Semak `SALES_SQL` dan `SEARCH_SQL` dalam [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
ID kedai, tarikh, vektor, teks dan had diikat sebagai nilai. Senarai sekatan kata kunci
atau semakan rentetan "SELECT sahaja" bukan penghurai SQL atau sempadan keselamatan.

Untuk menambah laporan baharu, tentukan parameter perniagaannya, tulis pertanyaan tetap,
hadkan gabungan penyewanya dan uji kebenaran serta pengikatan SQL sebelum mendaftarkan
alat itu. Jika pengecam perlu berubah-ubah, petakan enum eksplisit yang kecil kepada
serpihan SQL tetap; pemegang tempat mengikat nilai, bukan sintaks SQL.

## Ikuti aliran MRTR

Panggil `sales_summary` dengan tarikh tetapi tanpa kedai:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Ini ialah objek parameter panggilan alat, bukan sampul JSON-RPC mentah yang lengkap.
SDK menambah metadata permintaan semasa.

Pelayan mengembalikan `input_required` dengan entri `inputRequests.store` yang mempunyai
kaedah `elicitation/create` dan `params.requestedSchema` ialah skema
objek. Klien yang serasi mengumpulkan pilihan itu, kemudian mencuba semula alat yang sama
dan hujah dengan `inputResponses`. Gema nilai legap `requestState` tanpa perubahan jika
SDK memulangkannya.

Pengendali menggunakan `ctx.input_responses` dan `types.ElicitResult` dalam Python,
bukan tekaan atribut camelCase gaya wayar. Ia menyemak penerimaan/penolakan/pembatalan,
mengesahkan nilai yang dipilih dan mengesahkan kebenaran semula sebelum membuat pertanyaan. Tiada kerja pangkalan data
dilakukan pada pusingan pertanyaan atau semasa pembatalan.

Aliran semasa tidak memerlukan pemegang sambungan aplikasi: tarikh kekal
jelas, dan jawapan kedai bukan keupayaan. Jangan anggap respons input yang dimainkan semula atau
tidak diminta sebagai kebenaran. Jika latihan kemudian menambah kerja yang memerlukan
kelulusan, ikat keadaan kelulusan/pada pemanggil yang disahkan dan
tindakan tepat; contoh pemilihan kedai ini bukan kelulusan untuk kesan sampingan.

## Kembalikan fakta dan kegagalan yang berguna

Laporan ini menggunakan `CallToolResult` dengan kandungan yang boleh dibaca manusia dan
`structured_content`. Alat lain mengembalikan kamus yang dibalut oleh SDK dalam
hasil semasa. Kedai yang ditolak, julat tidak sah, pembenaman yang tiada atau kegagalan kebergantungan
ialah ralat, bukan pengganti kosong yang berjaya.

Carian tidak akan secara senyap memulangkan hasil kata kunci jika perkhidmatan pembenaman gagal.
Jadikan kegagalan itu jelas supaya hos boleh menerangkannya, mencuba semula dengan dasar yang
terhad secara eksplisit atau memilih alat lain. Jangan bocorkan respons penyedia atau
butiran sambungan pangkalan data kepada model.

## Latihan

Dari `solution`, jalankan ujian MRTR dan pengesahan:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Bandingkan panggilan kedai tiada, kedai dibatalkan dan kedai tidak dibenarkan dalam
[sumber ujian](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Pastikan
bahawa pilihan Redmond di bawah prinsipal yang hanya dibenarkan untuk Seattle tidak menyentuh repositori atau
penyedia.

Reka laporan inventori terhad menggunakan lajur stok produk sedia ada.
Nyatakan kontrak kebenaran dan output sebelum menambahkannya. Ukur
pertanyaan pada data sebenar dan bukannya menganggap masa ujian luar talian yang singkat sebagai keputusan
ujian beban.

Semak pemahaman anda: meminta kedai melalui MRTR membekalkan input,
bukan kebenaran. Pelayan mesti mengesahkan kebenaran kedai yang dipilih sebelum mengakses
repositori atau penyedia.

## Perkara yang anda pelajari

Alat yang baik mendedahkan operasi perniagaan, bukan kuasa mentah.
[Sebelumnya: pelaksanaan pelayan](../05-MCP-Server/README.md) |
[Seterusnya: carian semantik](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->