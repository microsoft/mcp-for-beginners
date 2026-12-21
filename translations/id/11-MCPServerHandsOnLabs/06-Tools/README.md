# Pengembangan tool

Pelajaran ini menargetkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector opsional **2.18.0**.
Semua tool berada di [server kanonis](../../../../11-MCPServerHandsOnLabs/solution/server.py); jangan merangkai
aplikasi kedua dari cuplikan parsial.
Alokasikan 45–90 menit, di luar waktu persiapan. Selesaikan
[implementasi server](../05-MCP-Server/README.md) dan instal
[persyaratan pengujian](../solution/README.md#run-without-external-services).

## Tujuan pembelajaran

- Merancang tool dengan parameter yang divalidasi.
- Menerapkan akses basis data yang tahan terhadap injeksi SQL.
- Menyediakan introspeksi skema yang berguna.
- Membangun analitik penjualan kustom.
- Menampilkan kesalahan secara eksplisit dan menurunkan kemampuan tanpa mengarang data.
- Membatasi pekerjaan tool dan mengukur kinerja.

## Pilih kontrak yang spesifik

| Tool | Argumen bisnis wajib | Hasil |
| --- | --- | --- |
| `health` | `store_id` | Kesiapan basis data |
| `schema` | `store_id` | Tabel retail yang terlihat/metadata kolom |
| `sales_summary` | `start`, `end`; `store_id` disediakan atau dipilih melalui MRTR | Agregat pendapatan 50 produk teratas |
| `search_products` | `store_id`, `query`; opsional dengan batas `limit`, `mode` | Kecocokan produk semantik atau hibrida |
| `recommend_products` | `store_id`, positif `product_id`; opsional dengan batas `limit` | Produk serupa yang diizinkan, tidak termasuk produk acuan |

Tanggal menunjukkan interval setengah terbuka `[start, end)` paling lama 366 hari. Teks pencarian
berisi 1–1000 karakter; batas hasil adalah 1–50. ID penyimpanan memiliki
format terbatas, tetapi **daftar izin milik principal**, —bukan format tersebut—yang memberikan akses.

Anotasi tool hanya-baca membantu host mengambil keputusan. Anotasi itu tidak menegakkan
izin. Otorisasi, transaksi hanya-baca, izin SELECT saja, RLS,
dan parameterisasi yang melakukannya.

## Ganti SQL arbitrer dengan kueri bernama

Aplikasi mendukung penemuan skema dan analisis pendapatan melalui operasi
eksplisit. Model tidak dapat mengirim SQL, memilih peran
koneksi, mengatur konteks RLS secara langsung, atau memberikan ID arbitrer.

Tinjau `SALES_SQL` dan `SEARCH_SQL` di [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
ID penyimpanan, tanggal, vektor, teks, dan batas dikirim sebagai nilai terikat. Daftar blokir kata kunci
atau pemeriksaan string "SELECT saja" bukanlah parser SQL ataupun batas keamanan.

Untuk menambahkan laporan baru, tentukan parameter bisnisnya, tulis kueri tetap,
batasi gabungan tenant, dan uji otorisasi serta pengikatan SQL sebelum mendaftarkan
tool tersebut. Jika ID harus bervariasi, petakan enum eksplisit berukuran kecil ke fragmen SQL tetap
; placeholder mengikat nilai, bukan sintaks SQL.

## Ikuti alur MRTR

Panggil `sales_summary` dengan tanggal, tetapi tanpa penyimpanan:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Ini adalah objek parameter pemanggilan tool, bukan amplop JSON-RPC mentah yang lengkap.
SDK menambahkan metadata permintaan saat ini.

Server mengembalikan `input_required` dengan sebuah `inputRequests.store` entri yang
metodenya adalah `elicitation/create` dan yang `params.requestedSchema` merupakan objek
skema. Klien yang kompatibel mengumpulkan pilihan, lalu mencoba kembali tool yang sama
dan argumen dengan `inputResponses`. Gema nilai opak `requestState` tanpa perubahan jika
SDK mengembalikannya.

Handler menggunakan `ctx.input_responses` dan `types.ElicitResult` dalam Python,
bukan tebakan atribut bergaya camelCase pada wire. Handler memeriksa apakah pilihan diterima/ditolak/atau dibatalkan,
memvalidasi nilai yang dipilih, dan mengotorisasi ulang sebelum membuat kueri. Tidak ada pekerjaan basis data
yang dilakukan pada putaran pertanyaan atau saat pembatalan.

Alur saat ini tidak memerlukan handle kelanjutan aplikasi: tanggal tetap
eksplisit, dan jawaban penyimpanan bukanlah kapabilitas. Jangan memercayai respons input yang diputar ulang atau
tidak diminta sebagai otorisasi. Jika latihan selanjutnya menambahkan pekerjaan yang memerlukan
persetujuan, ikat status/persetujuan ke pemanggil terautentikasi dan
tindakan yang tepat; contoh pemilihan penyimpanan ini bukan persetujuan untuk efek samping.

## Kembalikan fakta dan kegagalan yang berguna

Laporan menggunakan `CallToolResult` dengan konten yang mudah dibaca manusia dan
`structured_content`. Tool lainnya mengembalikan kamus yang dibungkus SDK dalam
hasil saat ini. Penyimpanan yang ditolak, rentang tidak valid, embedding yang tidak tersedia, atau kegagalan dependensi
merupakan kesalahan, bukan hasil kosong yang dianggap berhasil.

Pencarian tidak diam-diam mengembalikan hasil kata kunci jika layanan embedding gagal.
Tampilkan kegagalan agar host dapat menjelaskannya, mencoba ulang dengan kebijakan eksplisit yang
terbatas, atau memilih tool lain. Jangan bocorkan respons penyedia atau
detail koneksi basis data kepada model.

## Latihan

Dari `solution`, jalankan pengujian MRTR dan validasi:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Bandingkan pemanggilan dengan penyimpanan yang tidak disertakan, dibatalkan, dan tidak diizinkan di
[sumber pengujian](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Pastikan
bahwa pemilihan Redmond oleh principal yang hanya diizinkan untuk Seattle tidak menyentuh repositori maupun
penyedia.

Rancang laporan inventaris terbatas dengan menggunakan kolom stok produk yang sudah ada.
Nyatakan kontrak otorisasi dan keluarannya sebelum menambahkannya. Ukur
kueri pada data nyata, bukan dengan menganggap waktu pengujian luring yang singkat sebagai hasil
uji beban.

Uji pemahaman Anda: meminta penyimpanan melalui MRTR memberikan masukan,
bukan izin. Server harus mengotorisasi penyimpanan yang dipilih sebelum mengakses
repositori atau penyedia.

## Hal yang telah Anda pelajari

Tool yang baik menyediakan operasi bisnis, bukan otoritas mentah.
[Sebelumnya: implementasi server](../05-MCP-Server/README.md) |
[Berikutnya: pencarian semantik](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->