# Menerapkan server MCP

Pelajaran ini ditujukan pada [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Menengah. **Perkiraan waktu:** 60–120 menit, tidak termasuk penyiapan
dan penyediaan. **Prasyarat:** [Pengujian](../08-testing/README.md) dan
tahap keamanan yang dijelaskan dalam [jalur pembelajaran](../README.md#your-learning-path).

**Perjalanan:** [Sebelumnya: Pengujian](../08-testing/README.md) |
[Berikutnya: Implementasi praktis](../../04-PracticalImplementation/README.md).

Paketkan server MCP terkini sebelum memilih platform hosting. Paket
upgrade saja tidak cukup: klien yang telah di-deploy harus menggunakan mekanisme penemuan modern dan
mengirim metadata permintaan dan header perutean HTTP pada setiap panggilan.

## Tujuan pembelajaran

- Pilih antara subprocess lokal dan layanan jaringan.
- Kemas server saat ini yang sudah masuk ke repositori ke dalam kontainer.
- Identifikasi kontrol otorisasi dan jaringan yang diperlukan sebelum penerapan di cloud.

## Subproses Lokal

Host stdio memulai server itu sendiri. Bangun
[server TypeScript pertama](../01-first-server/solution/typescript/README.md)
dengan Node.js 26.14.0 LTS:
Jalankan perintah berikut dari `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Konfigurasikan host agar menjalankan `node` dengan jalur absolut ke `build/index.js`.
Gunakan host yang mendukung `2026-07-28`; klien khusus harus mengunci revisi tersebut.
Jangan keluarkan diagnostik saat startup ke stdout.

## Kontainer HTTP Lokal

Gunakan yang sudah ada di repositori [kalkulator Java](../samples/java/calculator/README.md),
yang mengimplementasikan MCP modern, bukan server cuaca lama yang tidak terkait.
Dockerfile-nya dibangun menggunakan Java 25 dan Maven 3.9.16.

Dari `03-GettingStarted/samples/java/calculator`, jalankan:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Penggantian alamat memungkinkan layanan menerima lalu lintas **di dalam kontainer**.
Port host tetap hanya terikat ke loopback. Jangan ubah pengikatan port host menjadi
`0.0.0.0` atau memublikasikannya ke internet: kalkulator lokal ini bukan sebuah
layanan jarak jauh yang diautentikasi.

Hubungkan Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Modern Streamable HTTP menggunakan permintaan POST mandiri, bukan `/sse`,
`initialize`, ID sesi, atau aliran notifikasi GET mandiri. SDK
menetapkan `MCP-Protocol-Version`, `Mcp-Method`, dan, untuk operasi bernama,
`Mcp-Name`, secara konsisten dengan isi JSON-RPC.

## Penerapan cloud

Layanan kontainer, Kubernetes, dan platform serverless yang sesuai dapat meng-host
protokol yang sama. Sebelum mengekspos contoh lokal ini, implementasikan dan verifikasi:

1. HTTPS dan otorisasi sesuai dengan
   [persyaratan otorisasi saat ini](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Kebijakan Host dan Origin tepercaya yang tepat untuk endpoint yang diterapkan.
1. Penyimpanan rahasia, validasi audiens token, dan otorisasi pada setiap operasi.
1. Batas permintaan, pembatalan, batas waktu, probe kesehatan, dan pencatatan stderr atau telemetri.
1. Penyimpanan persisten bersama untuk handle aplikasi eksplisit bila diperlukan, dengan
   pengikatan ke pemanggil, kedaluwarsa, dan otorisasi per operasi.

Jangan gunakan sesi protokol sebagai identitas atau otorisasi. Konfigurasikan
klien untuk yang telah di-deploy `/mcp` endpoint dan verifikasi discovery, setiap
tool yang terekspos, penolakan header perutean, dan kesalahan versi yang tidak didukung `-32022`.

**Batas validasi:** pengujian protokol Java lokal berjalan tanpa sumber daya cloud.
Pembuatan image Docker, penyediaan platform, ingress publik, dan otorisasi cloud produksi
tetap perlu diperiksa di lingkungan Anda.
Latihan ini tidak mencakup deployment cloud atau pembuatan sumber daya yang dikenai biaya.

## Pemecahan Masalah

Jika kontainer lokal tidak dapat dijalankan, periksa keluaran Docker dan apakah port
8080 sedang digunakan. Jika Inspector tidak dapat terhubung, periksa apakah kontainer
sedang berjalan dan apakah port host terikat ke loopback.

## Periksa pemahaman Anda

1. Mengapa contoh kontainer mengikat port host ke `127.0.0.1`?
2. Apakah sesi protokol MCP merupakan mekanisme autentikasi?

Binding loopback membatasi akses dari host lain. Sesi protokol bukanlah
mekanisme autentikasi; terapkan otorisasi pada setiap operasi sebagai gantinya.

## Ringkasan

Jalankan server lokal dengan paparan terbatas, dan verifikasi transportasi serta otorisasi
kontrol sebelum menerapkan server untuk akses jarak jauh.

## Sumber daya tambahan

- [Ikhtisar Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [Persyaratan transportasi MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Praktik terbaik keamanan MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Selanjutnya apa

Lanjutkan ke [implementasi praktis](../../04-PracticalImplementation/README.md).
Untuk pembahasan lebih mendalam yang opsional, pelajari [topik server tingkat lanjut](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->