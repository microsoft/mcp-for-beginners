# Bukti migrasi Modul 02

Diamati pada **3 Desember 2026 (UTC)**. Laporan ini mencakup pelajaran berbahasa Inggris
Modul 02 dan `samples/cimd-dcr-auth`, bukan seluruh kurikulum.
Migrasi ini dibangun berdasarkan pembaruan dependensi terpisah pada
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Permintaan pull tersebut tidak digabungkan, diubah, atau digantikan olehnya.

## Target dan asal

- Protokol: [MCP `2026-07-28`][spec], revisi stabil resmi terbaru
  yang diamati pada tanggal validasi.
- Runtime: Node.js **26.14.0**, npm **11.21.3**.
- SDK TypeScript resmi: server/klien/core **2.4.0**, Adaptor Node
  **2.1.2**, Adaptor Express **2.0.2**.
- Inspector: **2.17.0**, dibangun dari sumber rilis resmi pada commit
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  CLI hasil build tersebut `--version` menghasilkan `2.17.0`.

Sampel ini mengikuti deklarasi SDK terverifikasi dan sumber upstream berikut:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([factory penyajian modern][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([pendaftaran primitif dan tantangan cakupan][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([orkestrasi OAuth dan pengikatan penerbit][oauth]).

Ini adalah referensi sumber, bukan klaim bahwa sampel kursus disalin
dari sampel upstream. Pengujian kursus adalah kode integrasi orisinal.

## Hasil perintah native

Jalankan dari `02-Security/samples/cimd-dcr-auth` dengan runtime di atas:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Pemeriksaan | Hasil yang diamati |
| --- | --- |
| Instalasi lockfile bersih | Lulus |
| Build TypeScript strict | Lulus |
| Pengujian native | 21 lulus, termasuk 12 pengujian orisinal |
| Integrasi CLI Inspector nyata | 1 lulus: daftar tools, panggil kedua tools |
| Audit npm native sebelumnya | Keluar 0; tidak ada temuan |
| Penyegaran audit terakhir | TIDAK TERVERIFIKASI: HTTP 429; kegagalan TLS registry langsung |

`test:inspector` memerlukan `INSPECTOR_CLI` untuk menyebut titik entri CLI 2.17.0 yang terpasang atau dibangun dari
sumber. CLI tersebut menjalankan file itu dengan executable Node yang sama
dengan runner pengujian. CLI tersebut tidak memasang Inspector secara global atau
menggunakan kredensial OAuth tersimpan seseorang.

Artefak npm Inspector tidak divalidasi: registry yang dikonfigurasi
tidak menyediakan artefak 2.17.0 selama persiapan audit. Eksekusi yang
berhasil di sini merupakan bukti untuk **build dari sumber resmi**, bukan bukti
bahwa `npx` rilis tersebut dapat diambil di setiap registry.

Penyegaran advisori terakhir terhadap registry yang dikonfigurasi menghasilkan HTTP
`429 Too Many Requests`. Permintaan terpisah ke `registry.npmjs.org` gagal
dalam berjabat tangan TLS; verifikasi TLS tidak dinonaktifkan. Audit sebelumnya yang berhasil
menemukan nol temuan, tetapi kedua penyegaran yang gagal bukan audit bersih.

## Hal yang diuji

Server sumber daya menggunakan factory aplikasi dan verifier JWT yang sama dalam
pengujian maupun startup normal. Tidak ada bypass autentikasi produksi.
Penerbit terisolasi hanya ada di bawah `test/` dan menghasilkan kunci penandatanganan baru
untuk setiap fixture.

- HTTP nyata `server/discover`, `tools/list`, dan kedua `tools/call`
  operasi; metadata permintaan modern dan header yang dicerminkan.
- `resultType: "complete"`, discovery privat/petunjuk cache daftar, yang tidak didukung
  versi `-32022`, penolakan inisialisasi lama, dan `405` untuk
  operasi GET bergaya sesi/DELETE.
- Verifikasi JWT, otorisasi yang tidak ada dan malformed, kedaluwarsa, penerbit,
  audiens, identitas klien, cakupan, Host, dan perilaku Origin.
- `403 insufficient_scope` dengan tantangan cakupan yang dapat ditemukan sebelum
  `greet` dijalankan; `registration-info` tetap tersedia bagi pemanggil terverifikasi.
- Pertukaran kode otorisasi S256 SDK resmi dengan indikator sumber daya.
  Penerbit pengujian mengikat kode ke challenge, URI pengalihan,
  dan sumber daya, lalu menerbitkan JWT nyata yang diterima server sumber daya.
- Pemeriksaan penerbit RFC 9207 sebelum pertukaran, perbandingan penerbit
  yang persis, dan pendaftaran berkunci penerbit saat memilih server otorisasi lain.
- Permintaan DCR/kompatibilitas respons, pengenal CIMD/bentuk dokumen, dan
  mempertahankan kegagalan layanan sebagai error, bukan sebagai autentikasi
  berhasil atau fallback token pengguna tidak valid.

Sampel ini tidak mengiklankan resource, prompt, subscription, handle status aplikasi, atau interaksi MRTR.
Persyaratan keamanannya
dijelaskan dalam pelajaran, bukan disajikan sebagai cakupan pengujian yang diimplementasikan.

## Dokumentasi dan batas cakupan

Keenam pelajaran keamanan berbahasa Inggris dan README sampel mengidentifikasi revisi target
serta sumber keamanan otorisasi terkini/. Perbaikan tautan referensi
yang disediakan sudah disertakan. Terjemahan dan gambar terjemahan tidak berubah;
alur kerja penerjemahan harus membuatnya ulang dari sumber berbahasa Inggris ini.

Sumber terjemahan, relatif terhadap `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

Lint Markdown terlingkup standar tetap **gagal** pada pemformatan yang sudah ada:
659 temuan dibandingkan 666 pada baseline keamanan yang tidak berubah, di antara
tujuh dokumen asli. Perbandingan terpisah yang mengecualikan panjang baris
menghasilkan 272 dibandingkan 278 temuan. Migrasi ini tidak mengklaim hasil lint
yang bersih atau menonaktifkan aturan lint di seluruh repositori.

Audit tautan Markdown terlingkup menyelesaikan semua 37 tautan file lokal dan memeriksa
anchor model permintaan baru. Dari 77 URL eksternal yang berbeda, 75 merespons
dengan sukses. Halaman ISO 27001 mengembalikan HTTP 403, dan artikel Microsoft
Tech Community API Management yang ditautkan mengembalikan HTTP 400; keduanya
**belum terverifikasi**, tidak dipastikan rusak atau diam-diam dihitung sebagai berhasil.
Tautan HTML mentah, URL di dalam blok kode, dan anchor yang tidak terkait tidak
termasuk dalam pemeriksaan ini.

Pengujian OAuth menyimulasikan persetujuan dan pengalihan dengan penerbit loopback.
Pengujian ini bukan pengujian browser penyedia identitas sungguhan. Hosting CIMD HTTPS publik/serta pengambilan, persetujuan pengguna nyata, pengaturan dasbor penyedia,
kebijakan token refresh, deployment cloud, dan
egress SSRF produksi/keluar
tetap **belum terverifikasi**. Gunakan penyedia otorisasi yang terpelihara
dan terapkan [otorisasi terkini][auth] serta [panduan keamanan][security]
sebelum deployment.

Audit dependensi merupakan hasil pengelola paket pada satu titik waktu, bukan
jaminan keamanan, penyelesaian peringatan GitHub, atau audit terhadap perilaku setiap
alat. Catatan peringatan mentah dan data audit privat tidak disertakan
dalam laporan publik ini.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->