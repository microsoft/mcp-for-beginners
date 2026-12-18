# Inti stateless dalam TypeScript

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pelajari negosiasi modern, metadata per-panggilan, handle eksplisit, dan
perutean round-robin. Baca [pelajaran dan peringatan identitas khusus lokal](../../README.md)
sebelum menjalankan mode HTTP.

## Prasyarat dan penyiapan

Gunakan Node.js 26.14.0 dan Python 3.13.17 untuk pelari pengujian pustaka standar.
Di direktori ini:

```powershell
npm ci
npm run build
```

klien modular/server/paket inti dipatok ke versi 2.4.0, adapter Node ke
versi 2.1.2, Zod ke versi 4.6.7, dan TypeScript ke versi 6.0.3. Batas dukungan SDK modular
adalah versi 2.0.0; contoh ini menggunakan target repositori yang lebih baru.

Paket `cross-spawn` mematok commit rilis upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, mengikuti konvensi repositori
untuk dependensi pemanggilan proses Windows yang ditambal. npm memverifikasi
integritas arsip lockfile; tidak diperlukan bypass TLS.

## Jalankan

```powershell
npm run client
```

Klien memeriksa server STDIO sungguhan dengan negosiasi otomatis khusus versi modern.
Harapkan penemuan, dua nama alat, dan hasil yang berisi `guide`.

Untuk HTTP, biarkan server ini tetap berjalan:

```powershell
npm start -- --http
```

Di terminal lain:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Harapkan `guide` di dalam hasil. Pengujian memverifikasi bahwa replika yang dikembalikan berbeda
dari replika saat pembuatan. Hentikan server dengan Ctrl+C.

## Verifikasi

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Harapkan lima pengujian lulus dari `test_protocol.py`, lalu satu pengujian lulus dari
yang dibagikan `test_transcript.py`, dan dua alat tercantum. Pengujian menjalankan dan menghentikan
servernya sendiri. Asal-usul API dan batas bukti dijelaskan dalam [pelajaran](../../README.md#inspector-and-source-provenance).

## Alasan server membungkus transport STDIO

Spesifikasi menyatakan bahwa server **WAJIB** menjawab permintaan yang versi protokolnya tidak
diimplementasikan dengan `UnsupportedProtocolVersionError` (`-32022`), dan bahwa
server menerima atau menolak setiap permintaan secara independen
([Negosiasi versi protokol](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK 2.4.0 `serveStdio` hanya memeriksa versi saat koneksi dibuka.
Setelah permintaan modern pertama, SDK meneruskan permintaan berikutnya tanpa pemeriksaan.

`server.ts` Karena itu, implementasi ini meneruskan `VersionCheckedStdio` transport kecil ke
`serveStdio`. Implementasi ini mengembalikan `-32022` untuk permintaan apa pun yang menyatakan versi yang tidak didukung
dan meneruskan semua permintaan lainnya. Langkah dalam transkrip bersama
`unsupported-version` gagal tanpanya. Handler HTTP sudah memeriksa setiap permintaan, jadi tidak memerlukan pembungkus. Detailnya ada di
setiap permintaan, jadi tidak memerlukan pembungkus. Kartu migrasi
[TypeScript](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
berisi detailnya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->