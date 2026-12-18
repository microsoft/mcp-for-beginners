# Server praktis JavaScript

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan Node.js `26.14.0`, `@modelcontextprotocol/server` dan klien pengujian `2.4.0`,
dan Zod `4.6.7`. Ini adalah salah satu opsi dalam
[pelajaran implementasi praktis](../../README.md), diperkirakan 60–120
menit, tidak termasuk penyiapan dan unduhan. Ketahui dasar-dasar JavaScript dan alat MCP.
Anda akan menjalankan server, menguji alat dan sumber daya, serta mengidentifikasi respons mana yang
disimulasikan.
SDK adalah pustaka yang digunakan untuk membangun server. Templat sumber daya menentukan
alamat dengan bagian variabel; validasi skema memeriksa apakah argumen alat
memiliki bentuk yang diharapkan. Peristiwa pemantauan adalah pesan yang dikeluarkan program
untuk mencatat apa yang terjadi.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) memperagakan alat penyelesaian, sumber daya bertemplat
`search://{query}` , validasi skema, dan peristiwa pemantauan lokal.
Pengidentifikasi modelnya `demo-model`: respons, jumlah token, dan jeda
disimulasikan. Tidak ada penyedia AI atau pencarian yang dihubungi, dan ini bukan contoh
pembuatan streaming. Token adalah potongan teks yang digunakan model; jumlah token dalam contoh ini
disimulasikan, bukan pengukuran penggunaan model.

## Instal dan jalankan

Dari direktori ini:

```powershell
npm ci
npm start
```

Server menunggu klien melalui input standar/keluaran (stdio). Jangan ketik
perintah shell ke dalamnya. Log dikirim ke aliran kesalahan standar (stderr); keluaran standar
(stdout) dikhususkan untuk pesan MCP.
Tekan Ctrl+C untuk menghentikan server. Untuk mengujinya tanpa Inspector, hentikan server
dan jalankan rangkaian pengujian bersama di bawah ini; rangkaian tersebut menjalankan servernya sendiri.

Implementasi ini menggunakan `registerTool` dan `registerResource`
metode. `serveStdio` memulai komunikasi menggunakan protokol saat ini dan
menolak pembukaan koneksi yang lebih lama. Daftar versi yang didukung saja
tidak menentukan cara pengiriman pesan.

## Jalankan pengujian protokol bersama

Rangkaian pengujian menjalankan server ini dan varian TypeScript yang telah dibangun:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Penemuan memungkinkan klien mengetahui apa yang didukung server. Keempat pengujian
menguji penemuan aktual, alat penyelesaian, masukan model yang tidak valid,
templat dan pembacaan sumber daya, daftar alat yang konsisten, metadata permintaan dan
tembolok, versi yang tidak didukung, serta tidak adanya jabat tangan lama. Metadata tembolok
menjelaskan apakah hasil boleh disimpan dan digunakan kembali.
Pengujian ini menggunakan SDK resmi yang sebenarnya dan pesan stdio mentah, bukan protokol tiruan.
Harapkan empat pengujian lulus tanpa kegagalan. Jika `npm ci` gagal, periksa
versi Node dan koneksi ke registri paket. Jika rangkaian pengujian tidak menemukan hasil build
TypeScript, ulangi langkah instalasi dan build-nya sebelum menjalankan `npm test`.

## Periksa dan lanjutkan

Ikuti [penyiapan CLI Inspector](../../README.md#inspector-cli-setup) terlebih dahulu.
Dari direktori ini:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Jika tidak, perintah Inspector ad hoc menggunakan era protokol lama secara default.
Contoh ini tidak memiliki pendengar jarak jauh atau implementasi OAuth. OAuth adalah
kerangka kerja untuk memberikan akses ke layanan; di sini, batas kepercayaannya adalah
proses lokal yang menjalankan server.

## Periksa dan lanjutkan

Temukan `completion` pendaftaran di [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Apa yang dikembalikannya
tanpa menghubungi model?

Server memvalidasi masukan alat dan menyediakan templat sumber daya; baik respons
penyelesaian maupun pencariannya disimulasikan. Kembali ke
[latihan pelajaran](../../README.md#exercise) atau coba
[paginasi.](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->