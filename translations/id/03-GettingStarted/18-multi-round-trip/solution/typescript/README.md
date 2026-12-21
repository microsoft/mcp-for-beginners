# Input multi-perjalanan pulang pergi di TypeScript

Pelajaran ini mengacu pada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pelajari helper elicitation bertipe, state bertanda tangan, input pengguna eksplisit, dan percobaan ulang
dengan ID baru. Baca [batas identitas dan pemutaran ulang](../../README.md#protect-continuation-state).

## Prasyarat dan penyiapan

Gunakan Node.js 26.14.0 dan Python 3.13.17 untuk runner pengujian pustaka standar.
Di direktori ini:

```powershell
npm ci
npm run build
```

klien modular/server/paket inti dikunci ke versi 2.4.0, adapter Node ke
2.1.2, Zod ke 4.6.7, dan TypeScript ke 6.0.3. Versi minimum dukungan SDK
adalah 2.0.0; sampel ini menggunakan target repositori yang lebih baru.

Entri `cross-spawn` mengunci commit rilis upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, mengikuti konvensi repositori
untuk dependensi pemanggilan proses Windows yang ditambal. npm memverifikasi integritas arsip pada
lockfile; tidak diperlukan bypass TLS.

## Jalankan

```powershell
npm run client
```

Harapkan `input_required: original request has ended`. Ketik `brief` saat
diminta. Array `complete:` konten berisi `brief note about MCP`.
Ulangi dengan `decline` atau `cancel`; harapkan hasil error tanpa catatan.

Untuk HTTP, biarkan server ini tetap berjalan:

```powershell
npm start -- --http
```

Di terminal lain:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

Interaksinya sama. Hentikan server dengan Ctrl+C.

## Verifikasi

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Harapkan lima pengujian lulus dan `preview_note` tool tersebut. Pengujian menjalankan dan menghentikan
servernya sendiri. Inspector memeriksa penemuan; pengujian klien SDK menjalankan
seluruh proses pulang pergi. Lihat [sumber API dan bukti](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->