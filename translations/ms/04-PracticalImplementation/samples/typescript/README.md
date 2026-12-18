# Pelayan praktikal TypeScript

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`, dan Zod
`4.6.7`. Ini ialah satu pilihan dalam
[pelajaran pelaksanaan praktikal](../../README.md), dianggarkan mengambil masa 60–120
minit, tidak termasuk persediaan dan muat turun. Ketahui asas TypeScript dan alat MCP.
Anda akan membina dan menjalankan pelayan, menguji alat dan sumber bertipnya, serta
mengenal pasti respons yang disimulasikan.
SDK ialah pustaka yang digunakan untuk membina pelayan. Templat sumber mentakrifkan
alamat dengan bahagian berubah-ubah, dan pengesahan menyemak jenis argumen alat.
Peristiwa pemantauan ialah mesej yang dikeluarkan oleh program untuk merekodkan perkara yang berlaku.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) menunjukkan pendaftaran alat bertip, pengesahan,
peristiwa pemantauan dan `test://{query}` templat sumber. Hasil `demo-model`
pelengkapan dan carian disimulasikan; tiada kelayakan penyedia
diperlukan. Pilihan pelengkapan bukan pelaksanaan penstriman atau penjanaan
model yang sebenar.

## Pasang, bina dan jalankan

Dari direktori ini:

```powershell
npm ci
npm run build
npm start
```

Pelayan menunggu klien melalui input/output standard (stdio). Ia menggunakan
`serveStdio` untuk memulakan protokol semasa dan menolak sambungan yang dimulakan menggunakan protokol lebih lama
Permulaan sambungan. Log dihantar ke aliran ralat standard (stderr), bukan aliran output standard (stdout),
yang membawa mesej protokol.
Tekan Ctrl+C untuk menghentikannya. Untuk mengujinya tanpa Inspector, hentikannya dan jalankan
ujian kongsi di bawah; ujian tersebut memulakan pelayannya sendiri.

## Uji kedua-dua pelaksanaan Node

Suite kongsi terletak dalam
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Pasang juga kebergantungan kliennya:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Penemuan membolehkan klien mengetahui perkara yang disokong oleh pelayan. Empat semakan itu memulakan
kedua-dua pelayan dan merangkumi penemuan, operasi alat dan sumber, model yang tidak sah,
serta versi yang tidak disokong. Semakan itu turut memeriksa
metadata hasil dan cache: metadata cache menerangkan sama ada hasil boleh
disimpan dan digunakan semula.
Jangkakan empat ujian lulus dan tiada kegagalan. Jika kebergantungan tiada, semak
bahawa `npm ci` berjaya dalam kedua-dua direktori. Jika binaan tiada, jalankan semula
`npm run build` dalam direktori ini.

## Periksa pelayan yang dikompil

Ikuti [persediaan CLI Inspector](../../README.md#inspector-cli-setup) dahulu:

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Sampel ini tidak mempunyai pendengar HTTP atau pelaksanaan OAuth. OAuth ialah
rangka kerja untuk memberikan akses kepada perkhidmatan. Jangan dedahkan pengangkutan
subproses ini sebagai perkhidmatan jauh tanpa pengesahan.

## Semak dan teruskan

Cari pendaftaran `completion` bertip dalam [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Apakah yang dipulangkannya tanpa menghubungi model?

Pelayan menggunakan pendaftaran alat bertip dan mengesahkan input. Hasil pelengkapan
dan sumbernya disimulasikan; tiada penyedia dihubungi. Kembali ke
[latihan pelajaran](../../README.md#exercise) atau cuba
[pempaginan](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->