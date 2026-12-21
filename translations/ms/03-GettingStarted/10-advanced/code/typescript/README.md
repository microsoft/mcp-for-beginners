# Pengendali alat peringkat rendah

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan pelayan setempat dengan pendaftaran alat bertip dan pengendali permintaan peringkat rendah.

## Perkara yang akan dipelajari

Senaraikan alat dan sahkan argumennya sebelum memanggil pengendali.

## Prasyarat

Gunakan Node.js 26.14.0 LTS dan SDK modular 2.4.0. Contoh ini mengekalkan pendaftaran alat bertip
dan memasang pengendali kaedah rentetan peringkat rendah untuk `tools/list`
dan `tools/call` hingga `McpServer.server`. Zod mengesahkan argumen sebelum
panggilan balik dijalankan; SDK menambahkan sampul permintaan dan respons moden.
Semak [pelajaran pelayan lanjutan](../../README.md) dahulu.

## Pasang, bina dan jalankan

Dari direktori ini:

```sh
npm ci
npm run build
npm start
```

Pelayan menulis diagnostik permulaan ke stderr dan menunggu JSON-RPC pada
stdin. Tiada output pada stdout bukanlah kegagalan. Hentikannya dengan **Ctrl+C**.

## Uji

```sh
npm test
```

Ujian ini membina contoh, menyemak panggilan balik aritmetik dan skema JSON,
serta memanggil kedua-dua alat melalui klien SDK rasmi yang dipinkan kepada `2026-07-28`.

Dengan Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Senarai itu mengandungi `add` dan `subtract`, setiap satunya memerlukan nilai angka `a` dan `b`.
Panggilan itu mengembalikan hasil teks yang mengandungi jawapan panggilan balik `3`.
Hasil alat itu turut menyertakan argumen yang diberikan; gunakan nilai yang tidak sensitif
semasa mencuba contoh ini.

Gunakan `--tool-name add2` untuk mencuba alat yang tidak diketahui, atau `--tool-arg a=1 c=2`
untuk tidak menyertakan argumen yang diperlukan `b`. Inspector mungkin menolak nama yang tidak diketahui sebelum penghantaran;
panggilan langsung mencapai hasil `isError: true` nya yang dihantar oleh pelayan. Argumen yang tidak sah
mengembalikan ralat alat bersama diagnostik Zod, bukannya hasil
aritmetik yang berjaya.

Lihat [suite protokol kongsi](../../../tests/javascript/README.md) untuk
semakan wayar mentah dan pilihan sandaran Inspector daripada sumber rasmi apabila pendaftaran
tidak mengandungi keluaran yang dipinkan.

## Penyelesaian masalah

Jika arahan tidak dapat mencari fail atau pakej yang telah dibina, jalankan `npm ci` dan
`npm run build` dalam direktori ini sebelum mencuba semula.

## Uji kefahaman anda

Apakah yang berlaku apabila pemanggil tidak menyertakan argumen yang diperlukan? Pengesah melaporkan
ralat alat dan bukannya mengembalikan hasil aritmetik.

## Ringkasan

Pendaftaran menerangkan alat dan mengesahkan argumennya sebelum penghantaran.

## Langkah seterusnya

Kembali ke [pelajaran pelayan lanjutan](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->