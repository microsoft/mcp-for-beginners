# Penangan alat tingkat rendah

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan server lokal dengan registri alat bertipe dan penangan permintaan tingkat rendah.

## Yang akan Anda pelajari

Mencantumkan alat dan memvalidasi argumennya sebelum memanggil penangan.

## Prasyarat

Gunakan Node.js 26.14.0 LTS dan modular SDK 2.4.0. Contoh ini mempertahankan registri alat bertipe
dan memasang penangan metode string tingkat rendah untuk `tools/list`
dan `tools/call` hingga `McpServer.server`. Zod memvalidasi argumen sebelum
callback dijalankan; SDK menambahkan pembungkus permintaan dan respons modern.
Tinjau [pelajaran server tingkat lanjut](../../README.md) terlebih dahulu.

## Instal, bangun, dan jalankan

Dari direktori ini:

```sh
npm ci
npm run build
npm start
```

Server menulis diagnostik startup ke stderr dan menunggu JSON-RPC pada
stdin. Tidak adanya keluaran di stdout bukan berarti gagal. Hentikan dengan **Ctrl+C**.

## Pengujian

```sh
npm test
```

Pengujian membangun sampel, memeriksa callback aritmetika dan skema JSON,
serta memanggil kedua alat melalui klien SDK resmi yang dipatok ke `2026-07-28`.

Dengan Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Daftar tersebut berisi `add` dan `subtract`, yang masing-masing memerlukan nilai numerik `a` dan `b`.
. Pemanggilan ini menghasilkan hasil teks yang berisi jawaban callback `3`.
Hasil alat juga menyertakan argumen yang diberikan; gunakan nilai yang tidak sensitif
saat mencoba contoh ini.

Gunakan `--tool-name add2` untuk mencoba alat yang tidak dikenal, atau `--tool-arg a=1 c=2`
untuk tidak menyertakan argumen wajib `b`. Inspector dapat menolak nama yang tidak dikenal sebelum dispatch;
pemanggilan langsung mencapai `isError: true` hasilnya. Argumen yang tidak valid
menghasilkan kesalahan alat dengan diagnostik Zod, bukan
hasil aritmetika yang berhasil.

Lihat [rangkaian protokol bersama](../../../tests/javascript/README.md) untuk
pemeriksaan wire mentah dan opsi cadangan Inspector dari sumber resmi ketika registri
tidak memuat rilis yang dipatok.

## Pemecahan masalah

Jika perintah tidak dapat menemukan berkas hasil build atau paket, jalankan `npm ci` dan
`npm run build` di direktori ini sebelum mencoba lagi.

## Uji pemahaman Anda

Apa yang terjadi jika pemanggil tidak menyertakan argumen wajib? Validator melaporkan
kesalahan alat alih-alih mengembalikan hasil aritmetika.

## Ringkasan

Registri menjelaskan alat dan memvalidasi argumennya sebelum dispatch.

## Langkah selanjutnya

Kembali ke [pelajaran server tingkat lanjut](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->