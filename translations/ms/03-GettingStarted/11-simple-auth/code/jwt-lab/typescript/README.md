# Pelajari tuntutan JWT bertandatangan dalam TypeScript

Pelajaran ini menyasarkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Latihan tempatan ini menandatangani dan mengesahkan JSON Web Token (JWT) menggunakan
rahsia pengajaran yang tetap. Ia tidak memulakan pelayan MCP atau melaksanakan OAuth. Jangan gunakan
rahsia atau token yang dijana untuk pengesahan sebenar.

## Perkara yang akan dipelajari

Tandatangani JWT dan periksa tuntutan yang dikembalikan selepas pengesahan.

## Prasyarat

Gunakan Node.js 26.14.0 LTS dan semak
[pelajaran pengesahan](../../../README.md) terlebih dahulu. Dari direktori ini,
pasang kebergantungan yang dikunci:

```sh
npm ci
```

## Jalankan kod

```sh
npm run build
```

```sh
npm start
```

Output mengandungi token yang dijana dan tuntutan yang dinyahkod. Masa pengeluaran dan luput
berubah-ubah. Jika pengesahan gagal, semak ralat yang dicetak oleh program; jangan
kongsi bukti kelayakan atau token sebenar semasa meminta bantuan.

## Konsep

JWT membawa tuntutan, seperti subjek dan masa luput. Tandatangannya membantu mengesan
perubahan pada tuntutan tersebut; menandatangani token tidak melaksanakan log masuk OAuth.

## Uji pemahaman anda

Patutkah anda menggunakan rahsia tetap dalam makmal ini untuk pengesahan sebenar? Tidak. Ia
hanya nilai untuk tujuan pengajaran.

## Ringkasan

Contoh ini menandatangani dan mengesahkan token pengajaran dengan rahsia kongsi.

## Langkah seterusnya

Terokai [penyelesaian kebenaran JWT tempatan](../../../solution/typescript/README.md),
yang menggunakan rahsia yang dijana dan menyemak skop kebenaran.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->