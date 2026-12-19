# Pelajari klaim JWT bertanda tangan di TypeScript

Pelajaran ini ditujukan untuk [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Latihan lokal ini menandatangani dan memverifikasi JSON Web Token (JWT) menggunakan sebuah
rahasia tetap untuk pembelajaran. Latihan ini tidak menjalankan server MCP atau mengimplementasikan OAuth. Jangan gunakan
rahasia atau token yang dihasilkan untuk autentikasi sungguhan.

## Yang akan Anda pelajari

Menandatangani JWT dan memeriksa klaim yang dikembalikan oleh verifikasi.

## Prasyarat

Gunakan Node.js 26.14.0 LTS dan tinjau
[pelajaran autentikasi](../../../README.md) terlebih dahulu. Dari direktori ini,
instal dependensi yang sudah dikunci:

```sh
npm ci
```

## Jalankan kode

```sh
npm run build
```

```sh
npm start
```

Output berisi token yang dihasilkan dan klaim yang didekodekan. Waktu penerbitan dan kedaluwarsa
bervariasi. Jika verifikasi gagal, periksa kesalahan yang dicetak oleh program; jangan
bagikan kredensial atau token sungguhan saat meminta bantuan.

## Konsep

JWT membawa klaim, seperti subjek dan waktu kedaluwarsa. Tanda tangannya membantu mendeteksi
perubahan pada klaim tersebut; menandatangani token tidak mengimplementasikan login OAuth.

## Uji pemahaman Anda

Haruskah Anda menggunakan rahasia tetap dalam lab ini untuk autentikasi sungguhan? Tidak. Nilainya
hanya untuk pembelajaran.

## Ringkasan

Contoh ini menandatangani dan memverifikasi token untuk pembelajaran dengan rahasia bersama.

## Langkah selanjutnya

Jelajahi [solusi otorisasi JWT lokal](../../../solution/typescript/README.md),
yang menggunakan rahasia yang dihasilkan dan memeriksa cakupan otorisasi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->