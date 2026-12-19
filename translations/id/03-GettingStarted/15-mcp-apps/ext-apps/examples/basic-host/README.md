# Contoh: Host Dasar

Pelajaran ini ditujukan untuk [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Host referensi lokal yang terhubung ke server MCP saat ini dan merender
UI alat melalui sandbox iframe dengan origin terpisah. Ini bukan batas keamanan tingkat produksi untuk aplikasi sembarang yang tidak tepercaya
.

Host dasar ini juga dapat digunakan untuk menguji Aplikasi MCP selama pengembangan lokal.

## Yang akan Anda pelajari

Hubungkan host ke server aplikasi lokal dan periksa cara server tersebut merender UI alat.

## Prasyarat

Gunakan Node.js 26.14.0 LTS dan browser. Mulailah dari klona repositori lengkap dan
tinjau [pelajaran MCP Apps](../../../README.md).

## File Utama

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - Host React
  untuk pemilihan alat, parameter, dan pengelolaan iframe.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Eksternal
  proxy iframe dengan validasi dan penyampaian pesan dua arah.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Koneksi server,
  pemanggilan alat, dan penyiapan AppBridge.

## Memulai

Jalankan `npm test` untuk pemeriksaan regresi tema dengan Vitest 4, dan
`npm run build` untuk memeriksa tipe dan memaketkan kedua halaman host.
Pertama, build dan jalankan [server aplikasi](../../../code/typescript/README.md).
Lalu, dari direktori ini, jalankan host:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Secara default, host terhubung ke `http://127.0.0.1:3001/mcp` menggunakan
`2026-07-28` discovery, tanpa SSE atau fallback lama. Kedua port host
8080 dan 8081 harus tersedia. Server hanya mengikat ke `127.0.0.1` dan menolak
Host dan Origin yang tidak tercantum. Konfigurasikan endpoint MCP yang berbeda dengan sebuah JSON
array di `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

Di browser, pilih server dan `get-time` alat, lalu pilih **Panggil
Alat**. Periksa stempel waktu yang dikembalikan dan antarmuka yang dirender; stempel waktu
bervariasi.

## Arsitektur

Contoh ini menggunakan pola sandbox dengan iframe ganda untuk mengisolasi UI:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Mengapa dua iframe?**

- iframe luar berjalan pada origin terpisah (port 8081), sehingga mencegah akses langsung
  ke host.
- iframe dalam menerima HTML melalui `srcdoc` dan dibatasi oleh sandbox
  atribut.
- Pesan mengalir melalui iframe luar, yang memvalidasi dan meneruskannya.

Pemisahan origin dan pembatasan sandbox mengurangi akses ke DOM host.
Tinjau validasi pesan, CSP, domain sumber daya yang diizinkan, otorisasi,
dan konfigurasi deployment sebelum memercayai konten aplikasi eksternal.

## Pemecahan Masalah

Jika host tidak dapat terhubung, periksa apakah server aplikasi berjalan di
`http://127.0.0.1:3001/mcp` dan apakah port 8080 dan 8081 tersedia.
Jika antarmuka tidak muncul, periksa hasil alat dan buat ulang antarmuka
server aplikasi.

## Periksa pemahaman Anda

Apakah pembatasan iframe menggantikan peninjauan kontrol keamanan aplikasi? Tidak.
Tinjau juga validasi pesan, izin, dan pengaturan deployment.

## Ringkasan

Host terhubung ke server MCP dan merender resource aplikasi yang ditautkan.

## Apa selanjutnya

Kembali ke [pelajaran MCP Apps](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->