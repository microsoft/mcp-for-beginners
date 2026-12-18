# Otorisasi JWT lokal

Pelajaran ini menargetkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan server lokal yang memeriksa token pengajaran bertanda tangan dan cakupannya.

## Yang akan dipelajari

Buat token, panggil alat yang dilindungi, dan pelajari cakupan yang ditolak.

## Prasyarat

Gunakan Node.js 26.14.0 LTS. Latihan HS256 lokal ini mengajarkan validasi token dan
pemeriksaan cakupan, bukan OAuth untuk produksi. Jangan mengeksposnya ke publik atau menggunakan kembali
token pengajarannya.
Tinjau [pelajaran autentikasi](../../README.md) terlebih dahulu.

## Penyiapan dan menjalankan

Dari direktori ini, instal dependensi dan lakukan build:

```sh
npm ci
npm run build
```

Buat rahasia penandatanganan di PowerShell, lalu buat token berumur pendek:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Generator menyimpan token di `.env.token` berkas
tanpa mencetaknya atau mengubah `.env`. Membuat token lain akan menggantikan `.env.token`.
Jangan bagikan token atau commit berkas tersebut. Batasi akses ke berkas menggunakan
izin sistem operasi Anda. Token kedaluwarsa setelah satu jam.
Pada sistem POSIX, generator menetapkan izin hanya untuk pemilik sebelum menulis,
termasuk saat mengganti berkas yang sudah ada. Di Windows, atur ACL berkas
sendiri; bit mode POSIX tidak memberikan perlindungan ACL Windows.
Di terminal kedua pada direktori ini, jalankan `npm run client`. Klien membaca
token ini dan mengunci `2026-07-28`;
server memverifikasi HS256, masa berlaku, penerbit, audiens, pengguna, dan `User.Read` cakupan
pada setiap permintaan. Tetapkan `JWT_SECRET` yang sama saat memulai ulang server.

Server terikat ke `127.0.0.1:8000/mcp`, menolak Host yang tidak tepercaya/dan nilai Origin,
serta tidak mempertahankan transport sesi. `process-files` menerima daftar berkasnya
secara eksplisit, bukan dengan menyimpan status tersembunyi per sesi. Klien
melaporkan `Files processed: 3`: contoh ini menghitung nama yang diberikan; contoh ini tidak
membaca berkas tersebut. Di `src/server.ts`ubah cakupan yang diwajibkan dari `User.Read`
menjadi `User.Write`, lakukan build, lalu mulai ulang untuk melihat `403`. Pulihkan
cakupan semula dan lakukan build setelah selesai.

## Konsep

JSON Web Token (JWT) berisi klaim seperti penerbit dan audiensnya.
HS256 menandatangani token menggunakan rahasia bersama; cakupan mengidentifikasi izin.
Latihan lokal ini bukan server otorisasi OAuth.

## Pemecahan masalah

Jika klien atau skrip pemeriksaan token melaporkan `Run npm run generate first`,
jalankan `npm run generate` dari direktori ini untuk membuat `.env.token`, lalu coba lagi.

Jika klien menerima `401`, buat token baru dengan `JWT_SECRET`
yang sama seperti yang digunakan server yang sedang berjalan. Periksa apakah server sedang berjalan jika koneksi
ditolak.

## Jalankan tes regresi

Jalankan `npm test` dari direktori ini untuk tes regresi pembuatan token dan berkas token
. Rangkaian validasi JavaScript bersama juga menjalankan tes ini.
Tes izin POSIX dilewati di Windows dan tidak memvalidasi ACL Windows.

## Uji pemahaman Anda

Apakah tanda tangan yang valid saja memberikan akses? Tidak. Server ini juga memeriksa
klaim token dan cakupan yang diwajibkan.

## Ringkasan

Server memeriksa tanda tangan token, klaim, dan cakupan yang diwajibkan.

## Selanjutnya

Lanjutkan ke [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->