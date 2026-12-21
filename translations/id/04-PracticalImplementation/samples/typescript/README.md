# Server TypeScript praktis

Pelajaran ini ditujukan untuk [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`, dan Zod
`4.6.7`. Ini adalah salah satu opsi dalam
[pelajaran implementasi praktis](../../README.md), diperkirakan memerlukan 60–120
menit, tidak termasuk penyiapan dan unduhan. Pahami dasar-dasar TypeScript dan alat MCP.
Anda akan membangun dan menjalankan server, menguji alat dan resource bertipe, serta
mengidentifikasi respons mana yang disimulasikan.
SDK adalah pustaka yang digunakan untuk membangun server. Templat resource menentukan
alamat dengan bagian variabel, dan validasi memeriksa jenis argumen alat.
Peristiwa pemantauan adalah pesan yang dikeluarkan program untuk mencatat apa yang terjadi.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) menunjukkan pendaftaran alat bertipe, validasi,
peristiwa pemantauan, dan `test://{query}` templat resource. Hasil `demo-model`
penyelesaian dan pencariannya disimulasikan; kredensial penyedia tidak
diperlukan. Opsi penyelesaian bukanlah implementasi streaming atau pembuatan
model yang sesungguhnya.

## Instal, bangun, dan jalankan

Dari direktori ini:

```powershell
npm ci
npm run build
npm start
```

Server menunggu klien melalui masukan standar/keluaran (stdio). Server menggunakan
`serveStdio` untuk memulai protokol saat ini dan menolak upaya koneksi
yang menggunakan pembukaan versi lama. Log dikirim ke aliran kesalahan standar (stderr), bukan aliran keluaran standar (stdout),
yang membawa pesan protokol.
Tekan Ctrl+C untuk menghentikannya. Untuk mengujinya tanpa Inspector, hentikan server lalu jalankan
pengujian bersama di bawah ini; pengujian tersebut menjalankan servernya sendiri.

## Uji kedua implementasi Node

Rangkaian pengujian bersama berada di
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Instal juga dependensi kliennya:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Penemuan memungkinkan klien mengetahui kemampuan server. Keempat pemeriksaan menjalankan
kedua server dan mencakup penemuan, operasi alat dan resource, model tidak valid,
serta versi yang tidak didukung. Pengujian juga memeriksa
metadata hasil dan cache: metadata cache menjelaskan apakah hasil dapat
disimpan dan digunakan kembali.
Harapkan empat pengujian berhasil tanpa kegagalan. Jika ada dependensi yang hilang, periksa
bahwa `npm ci` berhasil di kedua direktori. Jika hasil build tidak ada, jalankan ulang
`npm run build` di direktori ini.

## Periksa server yang telah dikompilasi

Ikuti [penyiapan CLI Inspector](../../README.md#inspector-cli-setup) terlebih dahulu:

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Contoh ini tidak memiliki listener HTTP atau implementasi OAuth. OAuth adalah
kerangka kerja untuk memberikan akses ke layanan. Jangan paparkan transport
subproses ini sebagai layanan jarak jauh tanpa autentikasi.

## Periksa dan lanjutkan

Temukan pendaftaran alat `completion` bertipe di [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Apa yang dikembalikannya tanpa menghubungi model?

Server menggunakan pendaftaran alat bertipe dan memvalidasi masukan. Hasil penyelesaian
dan resource-nya disimulasikan; tidak ada penyedia yang dihubungi. Kembali ke
[latihan pelajaran](../../README.md#exercise) atau coba
[paginasi](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->