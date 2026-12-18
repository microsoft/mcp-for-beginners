# Autentikasi bearer lokal

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan server lokal yang dilindungi kredensial bearer.

## Yang akan Anda pelajari

Kirim token untuk pembelajaran dengan permintaan dan amati penolakan token yang tidak valid.

## Prasyarat

Gunakan Node.js 26.14.0 LTS. Ini adalah kredensial untuk pembelajaran lokal, bukan server
otorisasi OAuth atau desain autentikasi produksi. Penerapan jarak jauh
memerlukan HTTPS dan alur otorisasi yang ditetapkan spesifikasi.
Tinjau [pelajaran autentikasi](../../../README.md) terlebih dahulu.

## Siapkan dan jalankan

Dari direktori ini, instal dependensi dan build sampel:

```sh
npm ci
npm run build
```

Di PowerShell, buat token acak untuk pembelajaran dan jalankan server:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Salin token yang ditampilkan secara pribadi; jangan commit token tersebut atau membagikan keluaran terminal.
Di terminal PowerShell kedua pada direktori ini, tetapkan
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` lalu jalankan
`npm run client`.
Klien yang versinya dipatok menemukan server dan memanggil `get-current-time`.
Keluaran mencantumkan alat tersebut dan menyertakan waktu UTC saat ini; waktunya bervariasi.
Server hanya mengikat ke `127.0.0.1:8000`, memeriksa Host dan Origin, serta memvalidasi
kredensial bearer pada setiap permintaan. Server tidak membuat sesi MCP.

Ubah nilai environment klien untuk memverifikasi `401 Unauthorized`. Kredensial yang tidak ada
dan kredensial tanpa awalan `Bearer` juga ditolak.

## Konsep

Kredensial bearer memberikan akses kepada siapa pun yang menyajikannya. Jaga kerahasiaannya.
Sampel ini membandingkan token lokal; sampel ini tidak menerbitkan atau memvalidasi token OAuth.

## Pemecahan masalah

Jika klien tidak dapat terhubung, periksa apakah server masih berjalan, apakah kedua
terminal menggunakan token yang sama, dan apakah port 8000 tidak digunakan oleh proses lain.

## Uji pemahaman Anda

Apakah token untuk pembelajaran ini merupakan implementasi OAuth produksi? Tidak. Contoh ini
menggunakan kredensial bearer lokal dan tidak mengimplementasikan server otorisasi.

## Ringkasan

Klien mengirim token untuk pembelajaran lokal bersama setiap permintaan ke server.

## Langkah selanjutnya

Lanjutkan dengan [solusi autentikasi](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->