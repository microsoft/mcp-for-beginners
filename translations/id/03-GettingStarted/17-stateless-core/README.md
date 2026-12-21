# Permintaan tanpa status dan handle eksplisit

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Buat keranjang di server A, lalu tambahkan dokumen di server B. Sebuah
gateway round-robin biasa menggilir permintaan tanpa perutean lekat. Keranjang tersebut adalah
data aplikasi, bukan sesi protokol.

## Tujuan pembelajaran

- Temukan server melalui STDIO dan pilih revisi protokol yang didukung.
- Kirim metadata permintaan yang independen dan header perutean HTTP yang sesuai.
- Teruskan handle yang dibuat server antar-pemanggilan dan otorisasi setiap penggunaannya.
- Ganti Roots dengan argumen dokumen yang diizinkan.
- Amati `resultType`, petunjuk cache privat, dan kesalahan versi pada wire.

## Prasyarat

Selesaikan [server pertama Anda](../01-first-server/README.md) dan
[klien pertama Anda](../02-client/README.md). Pilih satu implementasi lokal:

| Bahasa | Runtime | SDK yang dipatok versinya | Petunjuk |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solusi Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Paket modular 2.4.0; adaptor Node 2.1.2 | [Solusi TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` dan integrasi ASP.NET Core 2.4.1 | [Solusi# C](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (API modern) | [Solusi Java](solution/java/README.md) |
| Rust | Rust 1.100.1, edisi 2024 | `rmcp` 3.12.1 | [Solusi Rust](solution/rust/README.md) |

Tidak diperlukan sumber daya cloud, API model, atau kredensial privat. Rilis SDK stabil pertama yang mendukung
didokumentasikan dalam
[tabel batas minimum dukungan](../../working/mcp-2026-07-28-migration.md#sdk-support).
Sampel ini mematok target repositori yang lebih baru, bukan menurunkannya ke batas minimum tersebut. Kelima server lulus
pengujian wire yang sama. Port Java dan Rust mencakup inti `test_protocol.py` serta
`test_transcript.py` pertukaran saja: penemuan, per
permintaan, `_meta`, `-32022`, berurutan, `tools/list`,
serta handle keranjang. README-nya mencantumkan hal-hal yang tidak dicakup.

## Jalankan latihan

Di folder solusi pilihan Anda, ikuti perintah penyiapannya. Jalankan klien terlebih dahulu:
klien akan memulai server STDIO sungguhan dan menguji penemuan, alih-alih menganggap bahwa
paket yang versinya dipatok sudah membuktikan kompatibilitas. Dalam mode HTTP, mulai server di satu terminal
dan jalankan klien dengan `--url http://127.0.0.1:8017/mcp` di terminal lain.

Program HTTP memulai dua listener MCP independen dan sebuah gateway dalam satu
proses. Kedua listener menggunakan penyimpanan aplikasi berbatas yang sama. Program ini mencetak:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Klien membuat keranjang dan meneruskan `basket_id` yang tak terduga
`add_document` ke `document: "guide"`dengan `guide`. Output mencakup
; Python juga `Created on A; continued on B` (mencetak bahwa urutannya dapat dibalik).
Pengujian protokol memastikan bahwa pembuatan dan kelanjutan mencapai replika yang berbeda
di setiap bahasa.

Setiap permintaan HTTP membawa `Mcp-Method`, `MCP-Protocol-Version`, dan, untuk
`tools/call`, `Mcp-Name`. Gateway mempertahankan header ini; SDK memeriksanya
terhadap amplop JSON-RPC. Metadata berisi versi protokol, kapabilitas klien,
serta informasi klien pada **setiap** pemanggilan.

## Batasan yang penting

> [!WARNING]
> String publik `Bearer local-alice` dan `Bearer local-bob` merupakan identitas untuk pembelajaran,
> bukan autentikasi produksi. Pengguna lokal mana pun yang mengetahuinya dapat menyamar sebagai salah satu identitas. Semua listener mengikat ke loopback, membatasi Host,
> dan hanya menerima header
> Origin untuk `http` atau `localhost` . Origin yang kosong, tidak valid, atau lainnya akan ditolak. Jangan mengekspos atau menerowongkan endpoint ini. `127.0.0.1`.
> Proses STDIO menyediakan identitas tetap
> Tidak ada

yang dapat menetapkan identitas. Kredensial pengajaran HTTP yang tidak dikenal ditolak sebelum handler SDK dijalankan. `local-process`.
juga `clientInfo` tidak menetapkan identitas, begitu pula argumen tool. Kredensial pengajaran HTTP yang tidak dikenal
ditolak sebelum handler SDK dijalankan.

Keranjang dimiliki oleh pembuatnya, kedaluwarsa setelah lima menit, dan hanya berisi kunci dokumen yang diizinkan. Identitas lain tidak dapat menggunakannya. Anggap
sebagai tiket klaim, bukan kunci ke keranjang milik orang lain: ini memberi tahu
`basket_id` server keranjang mana yang Anda maksud, tetapi bukan bukti bahwa Anda boleh menggunakannya. Server
memeriksa identitas pemanggil terhadap pemilik keranjang pada setiap pemanggilan.
bukan jalur untuk membuka berkas: ini adalah kunci yang tidak dikenal. Penambahan berulang tidak membuat duplikat. Penyimpanan menampung paling banyak 100 keranjang aktif dan hilang saat proses dimulai ulang.
`../private.txt`
bukan jalur untuk membuka berkas: ini adalah kunci yang tidak dikenal. Penambahan berulang tidak membuat duplikat. Penyimpanan menampung paling banyak 100 keranjang aktif dan hilang saat proses dimulai ulang.
Penyimpanan menampung paling banyak 100 keranjang aktif dan hilang saat proses dimulai ulang.

Ini **bukan** contoh persistensi terdistribusi: proses terpisah memerlukan
basis data bersama dengan otorisasi dan pembaruan atomik. Pembuatan handle
tidak idempoten; jangan langsung mencoba ulang setelah respons yang tidak pasti.

## Amati kompatibilitas, caching, dan kegagalan

Hasil normal membawa `resultType: "complete"`. Hasil daftar/penemuan menampilkan
petunjuk cache SDK; latihan ini mempertahankan daftar tool pada `ttlMs: 0`,
`cacheScope: "private"`. Latihan ini tidak menerapkan cache atau menjamin isolasi cache-hit
. Jangan pernah berbagi data cache khusus pemanggil hanya karena nama metodenya
sama.

Pengujian mengirim revisi yang tidak didukung dalam proses STDIO baru dan mengharapkan
`-32022`, lalu menunjukkan permintaan HTTP yang valid setelah penolakan versi.
Klien Python juga menunjukkan pemulihan hanya-baca ini secara langsung.
Negosiasi otomatis TypeScript hanya mengizinkan `2026-07-28`; C# mematok revisi tersebut.
Tidak ada yang secara diam-diam kembali ke handshake lama.

Pengujian yang sama memeriksa urutan tool yang stabil, metadata yang hilang (`-32602`),
header bernama yang tidak cocok (`-32020`), kepemilikan privat, kunci dokumen yang tidak diizinkan
, penambahan berulang, dan metadata HTTP dari klien SDK yang sebenarnya. Perekam pengujian transparan meneruskan permintaan ke server SDK sungguhan; perekam ini tidak
menggantikan server MCP tiruan. Permintaan terpotong menjadi beberapa bagian dikirim langsung melalui
gateway tanpa perekam. Saat menyangga permintaan, gateway TypeScript
menghapus header framing yang masuk sehingga
membingkai hop berikutnya. `fetch` membingkai hop berikutnya.

## Inspector dan asal-usul sumber

Gunakan perintah Inspector 2.18.0 dari README bahasa terkait. Pilih mode modern
secara eksplisit: mode default Inspector adalah mode lama. `tools/list` seharusnya menampilkan
`create_basket` dan `add_document`; `tools/call create_basket` mengembalikan handle.
Perintah Inspector memulai proses STDIO baru, jadi handle tidak bertahan
di antara pemanggilan CLI yang terpisah. Gunakan klien SDK atau pengujian untuk alur tersebut.

Sumber API yang menjadi acuan:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` serta
  `src/mcp/server/mcpserver/server.py`
  ([rilis](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([sumber](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([sumber](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Lihat [aturan pembuatan versi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
dan [registri fitur yang sudah usang](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Catatan proses dan batasan tersedia dalam [laporan migrasi](../../working/mcp-2026-07-28-migration.md).

## Langkah selanjutnya

Lanjutkan dengan [input pengguna multi-putaran](../18-multi-round-trip/README.md),
kembali ke [jalur pembelajaran modul](../README.md#your-learning-path), atau pelajari
[klien penyedia langsung](../03-llm-client/README.md) untuk integrasi model.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->