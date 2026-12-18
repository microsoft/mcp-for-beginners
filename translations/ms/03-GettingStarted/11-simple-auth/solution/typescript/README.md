# Pengesahan JWT setempat

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan pelayan setempat yang menyemak token pengajaran bertandatangan dan skopnya.

## Perkara yang akan dipelajari

Jana token, panggil alat yang dilindungi dan terokai skop yang ditolak.

## Prasyarat

Gunakan Node.js 26.14.0 LTS. Latihan HS256 setempat ini mengajar pengesahan token dan
semakan skop, bukan OAuth untuk produksi. Jangan dedahkannya kepada umum atau gunakan semula
token pengajarannya.
Semak dahulu [pelajaran pengesahan](../../README.md) .

## Sediakan dan jalankan

Dari direktori ini, pasang kebergantungan dan bina:

```sh
npm ci
npm run build
```

Jana rahsia penandatanganan dalam PowerShell, kemudian token yang berjangka hayat pendek:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Penjana menyimpan token dalam `.env.token` fail yang diabaikan tanpa
mencetaknya atau mengubah `.env`. Menjana token lain akan menggantikan `.env.token`.
Jangan kongsi token atau buat komit pada fail itu. Hadkan akses kepada fail menggunakan
kebenaran sistem pengendalian anda. Token tamat tempoh selepas satu jam.
Pada sistem POSIX, penjana menetapkan kebenaran untuk pemilik sahaja sebelum menulis,
termasuk apabila menggantikan fail sedia ada. Pada Windows, konfigurasikan ACL fail itu
sendiri; bit mod POSIX tidak memberikan perlindungan ACL Windows.
Dalam terminal kedua di direktori ini, jalankan `npm run client`. Klien membaca
token ini dan mematok `2026-07-28`;
pelayan mengesahkan HS256, tamat tempoh, penerbit, khalayak, pengguna dan `User.Read` skop
pada setiap permintaan. Tetapkan `JWT_SECRET` yang sama apabila memulakan semula pelayan.

Pelayan terikat pada `127.0.0.1:8000/mcp`dan menolak/nilai Origin yang tidak dipercayai,
serta tidak mengekalkan pengangkutan sesi. `process-files` menerima senarai failnya
secara jelas dan bukannya mengekalkan keadaan tersembunyi bagi setiap sesi. Klien
melaporkan `Files processed: 3`: contoh ini mengira nama yang diberikan; ia tidak
membaca fail tersebut. Dalam `src/server.ts`, tukar skop yang diperlukan daripada `User.Read`
kepada `User.Write`, bina semula dan mulakan semula untuk melihat `403`. Pulihkan
skop asal dan bina semula apabila selesai.

## Konsep

Token Web JSON (JWT) mengandungi tuntutan seperti penerbit dan khalayaknya.
HS256 menandatangani token menggunakan rahsia kongsi; skop mengenal pasti kebenaran.
Latihan setempat ini bukan pelayan kebenaran OAuth.

## Penyelesaian masalah

Jika klien atau skrip semakan token melaporkan `Run npm run generate first`,
jalankan `npm run generate` dari direktori ini untuk mencipta `.env.token`, kemudian cuba lagi.

Jika klien menerima `401`, jana token baharu dengan `JWT_SECRET`
yang sama seperti yang digunakan oleh pelayan yang sedang berjalan. Periksa sama ada pelayan sedang berjalan jika sambungan
ditolak.

## Jalankan ujian regresi

Jalankan `npm test` dari direktori ini untuk regresi penjanaan token dan fail token.
Suit pengesahan JavaScript kongsi juga menjalankan ujian ini.
Ujian kebenaran POSIX dilangkau pada Windows dan tidak mengesahkan ACL Windows.

## Uji pemahaman anda

Adakah tandatangan yang sah sahaja memberikan akses? Tidak. Pelayan ini turut menyemak
tuntutan token dan skop yang diperlukan.

## Ringkasan

Pelayan menyemak tandatangan, tuntutan dan skop yang diperlukan bagi token.

## Langkah seterusnya

Teruskan ke [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->