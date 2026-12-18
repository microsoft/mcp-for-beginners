# Teras tanpa keadaan dalam TypeScript

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pelajari rundingan moden, metadata bagi setiap panggilan, pemegang eksplisit dan penghalaan
Baca [pelajaran dan amaran identiti setempat sahaja](../../README.md)
sebelum menjalankan mod HTTP.

## Prasyarat dan persediaan

Gunakan Node.js 26.14.0 dan Python 3.13.17 untuk pelari ujian pustaka standard.
Dalam direktori ini:

```powershell
npm ci
npm run build
```

Klien modular/pelayan/pakej teras dipinkan kepada 2.4.0, penyesuai Node kepada
2.1.2, Zod kepada 4.6.7 dan TypeScript kepada 6.0.3. Paras minimum sokongan SDK modular
ialah 2.0.0; sampel ini menggunakan sasaran repositori yang lebih baharu.

Nilai `cross-spawn` memadankan pin commit keluaran huluan 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, mengikut konvensyen repositori
untuk kebergantungan yang ditampal bagi penciptaan proses Windows. npm mengesahkan
integriti arkib fail kunci; pintasan TLS tidak diperlukan.

## Jalankan

```powershell
npm run client
```

Klien menguji pelayan STDIO sebenar dengan rundingan automatik moden sahaja.
Jangkakan penemuan, dua nama alat dan hasil yang mengandungi `guide`.

Untuk HTTP, biarkan pelayan ini terus berjalan:

```powershell
npm start -- --http
```

Dalam terminal lain:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Jangkakan `guide` dalam hasil. Ujian mengesahkan bahawa replika yang dipulangkan berbeza
daripada replika penciptaan. Hentikan pelayan dengan Ctrl+C.

## Sahkan

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Jangkakan lima ujian lulus daripada `test_protocol.py`, kemudian satu ujian lulus daripada
yang dikongsi `test_transcript.py`, serta dua alat yang disenaraikan. Ujian melancarkan dan menghentikan
pelayan masing-masing. Asal usul API dan had bukti diterangkan dalam [pelajaran](../../README.md#inspector-and-source-provenance).

## Sebab pelayan membalut pengangkutan stdio

Spesifikasi menyatakan bahawa pelayan **MESTI** menjawab permintaan yang versi protokolnya
tidak dilaksanakan dengan `UnsupportedProtocolVersionError` (`-32022`), dan bahawa
ia menerima atau menolak setiap permintaan secara berasingan
([Rundingan versi protokol](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK 2.4.0 punya `serveStdio` hanya menyemak versi ketika sambungan dibuka.
Selepas permintaan moden yang pertama, ia meneruskan permintaan seterusnya tanpa semakan.

`server.ts` oleh itu memerlukan pengangkutan kecil `VersionCheckedStdio` kepada
`serveStdio`. Ia memulangkan `-32022` untuk sebarang permintaan yang mendakwa versi yang tidak disokong
dan meneruskan permintaan yang lain. Langkah dalam transkrip bersama
`unsupported-version` gagal tanpanya. Pengendali HTTP sudah menyemak setiap permintaan, jadi ia tidak memerlukan pembalut. Kad migrasi
TypeScript
[kad migrasi TypeScript](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
mengandungi butirannya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->