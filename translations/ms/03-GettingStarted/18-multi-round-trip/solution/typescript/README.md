# Input berbilang pusingan pergi-balik dalam TypeScript

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pelajari pembantu elisitasi bertip, keadaan bertandatangan, input pengguna yang jelas dan percubaan semula
dengan ID baharu. Baca [sempadan identiti dan main semula](../../README.md#protect-continuation-state).

## Prasyarat dan persediaan

Gunakan Node.js 26.14.0 dan Python 3.13.17 untuk pelari ujian pustaka standard.
Dalam direktori ini:

```powershell
npm ci
npm run build
```

Klien modular/pelayan/pakej teras ditetapkan pada 2.4.0, penyesuai Node kepada
2.1.2, Zod kepada 4.6.7 dan TypeScript kepada 6.0.3. Had sokongan SDK modular
ialah 2.0.0; sampel ini menggunakan sasaran repositori yang lebih baharu.

Tetapan `cross-spawn` menetapkan commit keluaran huluan 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, mengikut konvensyen repositori
untuk kebergantungan pemancaran proses Windows yang ditampal. npm mengesahkan
integriti arkib fail kunci; pintasan TLS tidak diperlukan.

## Jalankan

```powershell
npm run client
```

Jangkakan `input_required: original request has ended`. Taip `brief` apabila
diminta. Tatasusunan `complete:` tatasusunan kandungan mengandungi `brief note about MCP`.
Ulangi dengan `decline` atau `cancel`; jangkakan hasil ralat tanpa nota.

Untuk HTTP, biarkan pelayan ini berjalan:

```powershell
npm start -- --http
```

Dalam terminal lain:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

Interaksinya sama. Hentikan pelayan dengan Ctrl+C.

## Sahkan

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Jangkakan lima ujian lulus dan alat `preview_note` Ujian melancarkan dan menghentikan
pelayan mereka sendiri. Inspector memeriksa penemuan; klien SDK menguji
keseluruhan perjalanan pergi-balik. Lihat [sumber API dan bukti](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->