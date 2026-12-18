# Pelayan praktikal JavaScript

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan Node.js `26.14.0`, `@modelcontextprotocol/server` dan klien ujian `2.4.0`,
dan Zod `4.6.7`. Ini ialah satu pilihan dalam
[pelajaran pelaksanaan praktikal](../../README.md), dianggarkan mengambil masa 60–120
minit, tidak termasuk persediaan dan muat turun. Ketahui asas JavaScript dan alat MCP.
Anda akan menjalankan pelayan, menguji alat dan sumber, serta mengenal pasti respons yang
disimulasikan.
SDK ialah pustaka yang digunakan untuk membina pelayan. Templat sumber mentakrifkan
alamat yang mempunyai bahagian pemboleh ubah; pengesahan skema memastikan argumen alat
mempunyai bentuk yang dijangkakan. Peristiwa pemantauan ialah mesej yang dikeluarkan oleh program
untuk merekodkan perkara yang berlaku.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) menunjukkan alat pelengkapan, sumber bertemplat,
`search://{query}` pengesahan skema dan peristiwa pemantauan setempat.
Pengecam model ialah `demo-model`: respons, kiraan token dan kelewatan
disimulasikan. Tiada penyedia AI atau carian dihubungi, dan ini bukan contoh penjanaan
penstriman. Token ialah cebisan teks yang digunakan oleh model; kiraan token dalam contoh ini
disimulasikan, bukan ukuran penggunaan model.

## Pasang dan jalankan

Dari direktori ini:

```powershell
npm ci
npm start
```

Pelayan menunggu klien melalui input standard/output (stdio). Jangan taip
arahan shell ke dalamnya. Log dihantar ke ralat standard (stderr); output standard
(stdout) dikhaskan untuk mesej MCP.
Tekan Ctrl+C untuk menghentikan pelayan. Untuk mengujinya tanpa Inspector, hentikan pelayan
dan jalankan suite ujian kongsi di bawah; suite itu melancarkan pelayannya sendiri.

Pelaksanaan ini menggunakan kaedah SDK `registerTool` dan `registerResource`
kaedah. `serveStdio` memulakan komunikasi menggunakan protokol semasa dan
menolak pembukaan sambungan versi lebih lama. Senarai versi yang disokong sahaja
tidak menentukan cara mesej dihantar.

## Jalankan ujian protokol kongsi

Suite ini melancarkan pelayan ini dan varian TypeScript yang dibina:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Penemuan membolehkan klien mengetahui perkara yang disokong oleh pelayan. Empat ujian
menguji penemuan sebenar, alat pelengkapan, input model yang tidak sah,
templat dan bacaan sumber, penyenaraian alat yang konsisten, permintaan dan
metadata cache, versi yang tidak disokong serta ketiadaan jabat tangan lama. Metadata cache
menerangkan sama ada hasil boleh disimpan dan digunakan semula.
Ujian ini menggunakan SDK rasmi sebenar dan mesej stdio mentah, bukan protokol olok-olok.
Jangkakan empat ujian lulus tanpa kegagalan. Jika `npm ci` gagal, semak versi
Node dan sambungan ke pendaftaran pakej. Jika suite tidak menemui binaan
TypeScript, ulang langkah pemasangan dan binaannya sebelum menjalankan `npm test`.

## Periksa pelayan

Ikuti [persediaan CLI Inspector](../../README.md#inspector-cli-setup) terlebih dahulu.
Dari direktori ini:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Jika tidak, arahan Inspector ad hoc menggunakan era protokol legasi secara lalai.
Sampel ini tidak mempunyai pendengar jauh atau pelaksanaan OAuth. OAuth ialah
rangka kerja untuk memberikan akses kepada perkhidmatan; di sini, sempadan kepercayaan ialah
proses setempat yang melancarkan pelayan.

## Semak dan teruskan

Cari `completion` pendaftaran dalam [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Apakah yang dipulangkan olehnya
tanpa menghubungi model?

Pelayan mengesahkan input alat dan menyediakan templat sumber; kedua-dua respons
pelengkapan dan carian disimulasikan. Kembali ke
[latihan pelajaran](../../README.md#exercise) atau cuba
[pengepaginan](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->