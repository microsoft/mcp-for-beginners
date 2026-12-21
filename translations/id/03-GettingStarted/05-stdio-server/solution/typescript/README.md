# Server stdio TypeScript

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan server MCP lokal yang berkomunikasi melalui input dan output standar.
Host memulai server sebagai subprocess dan bertukar pesan JSON-RPC terstruktur
permintaan dan respons melalui aliran tersebut.

## Yang akan Anda pelajari

Temukan dan panggil alat menggunakan transportasi stdio.

## Prasyarat

Gunakan Node.js 26.14.0 LTS dan SDK modular 2.4.0.
Sampel ini menyertai [pelajaran stdio](../../README.md).

## Penyiapan dan menjalankan

Dari direktori ini:

```sh
npm ci
npm run build
npm run inspector
```

Pilih era protokol modern di Inspector. Untuk pemeriksaan khusus CLI:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Daftar alat mencakup `add`, `multiply`, `get_greeting`, dan `get_server_info`.
Misalnya, `add` dengan `a` diatur ke `2` dan `b` diatur ke `3` menghasilkan
`2 + 3 = 5`.

Jika registri paket Anda tidak dapat menemukan Inspector 2.18.0, gunakan
[petunjuk membangun dari sumber](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
sebagai alternatif khusus CLI.

Panggil `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, dan `get_server_info()`.
`serveStdio(createServer)` menangani penemuan serta envelope permintaan modern
(informasi yang menyertai setiap permintaan). SDK menambahkan wire `resultType`
dan kolom cache untuk menjelaskan kelengkapan dan penggunaan ulang respons; pemanggil tidak
menginisialisasi sesi MCP. Diagnostik saat startup dikirim ke stderr, bukan stdout.

`npm start` menunggu input JSON-RPC dan tidak membuka port HTTP. Host
biasanya memulai proses ini sendiri. Gunakan host yang mendukung `2026-07-28`
penemuan dan tetapkan versinya, alih-alih mengasumsikan nilai default SDK.

## Pemecahan masalah

Jika Inspector tidak dapat memulai server, pastikan `npm ci` dan `npm run build`
telah selesai di direktori ini sebelum mencoba lagi.

## Uji pemahaman Anda

Apakah `npm start` membuka port HTTP? Tidak. Server menunggu pesan stdio.

## Ringkasan

Host MCP memulai server sebagai subprocess dan bertukar pesan melalui stdio.

## Langkah selanjutnya

Lanjutkan dengan [HTTP yang Dapat Dialirkan](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->