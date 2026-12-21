# Bukti migrasi Modul 02

Diperhatikan pada **3 Disember 2026 (UTC)**. Laporan ini meliputi pelajaran berbahasa Inggeris
Modul 02 dan `samples/cimd-dcr-auth`, bukan keseluruhan kurikulum.
Migrasi ini dibina berdasarkan kemas kini kebergantungan berasingan dalam
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Ia tidak menggabungkan, mengubah suai atau menggantikan permintaan tarik itu.

## Sasaran dan sumber

- Protokol: [MCP `2026-07-28`][spec], semakan stabil rasmi terkini
  yang diperhatikan pada tarikh pengesahan.
- Runtime: Node.js **26.14.0**, npm **11.21.3**.
- SDK TypeScript rasmi: server/client/core **2.4.0**, Penyesuai Node
  **2.1.2**, Penyesuai Express **2.0.2**.
- Inspector: **2.17.0**, dibina daripada sumber keluaran rasmi pada commit
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  CLI yang dibina `--version` memulangkan `2.17.0`.

Sampel ini mengikut deklarasi SDK yang disahkan dan sumber huluan berikut:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([kilang penyajian moden][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([pendaftaran primitif dan cabaran skop][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([orkestrasi OAuth dan pengikatan penerbit][oauth]).

Ini ialah rujukan sumber, bukan dakwaan bahawa sampel kursus disalin
daripada sampel huluan. Ujian kursus ialah kod integrasi asal.

## Hasil arahan asli

Jalankan dari `02-Security/samples/cimd-dcr-auth` dengan runtime di atas:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Semakan | Hasil diperhatikan |
| --- | --- |
| Pemasangan fail kunci bersih | Lulus |
| Binaan ketat TypeScript | Lulus |
| Ujian asli | 21 lulus, termasuk 12 ujian asal |
| Integrasi CLI Inspector sebenar | 1 lulus: senaraikan alat, panggil kedua-dua alat |
| Audit npm asli terdahulu | Kod keluar 0; sifar dapatan dipulangkan |
| Muat semula audit akhir | TIDAK DISAHKAN: HTTP 429; kegagalan TLS registry langsung |

`test:inspector` memerlukan `INSPECTOR_CLI` untuk menamakan titik masuk CLI 2.17.0 yang dipasang atau
dibina daripada sumber. Ia menjalankan fail itu dengan boleh laku Node yang sama
seperti pelari ujian. Ia tidak memasang Inspector secara global atau
menggunakan kelayakan OAuth tersimpan seseorang.

Artifak npm Inspector tidak disahkan: registry yang dikonfigurasikan
tidak menyediakan artifak 2.17.0 semasa penyediaan audit. Pelaksanaan yang
berjaya di sini ialah bukti bagi binaan rasmi **daripada sumber**, bukan bukti
bahawa `npx` menyelesaikan keluaran itu dalam setiap registry.

Muat semula nasihat akhir terhadap registry yang dikonfigurasikan memulangkan HTTP
`429 Too Many Requests`. Permintaan berasingan kepada `registry.npmjs.org` gagal
jabat tangan TLS; pengesahan TLS tidak dinyahdayakan. Audit terdahulu yang berjaya
memulangkan sifar dapatan, tetapi kedua-dua muat semula yang gagal bukan audit yang bersih.

## Perkara yang diuji

Pelayan sumber menggunakan kilang aplikasi dan pengesah JWT yang sama dalam
ujian dan permulaan biasa. Tiada pintasan pengesahan pengeluaran.
Penerbit terpencil hanya wujud di bawah `test/` dan menjana kunci tandatangan baharu
bagi setiap lekapan.

- HTTP sebenar `server/discover`, `tools/list`, dan kedua-dua `tools/call`
  operasi; metadata permintaan moden dan pengepala yang dicerminkan.
- `resultType: "complete"`, penemuan peribadi/petunjuk cache senarai, versi yang tidak disokong
  versi `-32022`, penolakan pemulaan warisan, dan `405` untuk
  operasi GET/DELETE gaya sesi.
- Pengesahan JWT, kebenaran tiada dan cacat format, tamat tempoh, penerbit,
  khalayak, identiti klien, skop, Host dan tingkah laku Origin.
- `403 insufficient_scope` dengan cabaran skop yang boleh ditemui sebelum
  `greet` dijalankan; `registration-info` kekal tersedia kepada pemanggil yang disahkan.
- Pertukaran kod kebenaran S256 SDK rasmi dengan penunjuk sumber.
  Penerbit ujian mengikat kod kepada cabarannya, klien, URI pengalihan,
  dan sumber, kemudian mengeluarkan JWT sebenar yang diterima oleh pelayan sumber.
- Semakan penerbit RFC 9207 sebelum pertukaran, perbandingan penerbit yang tepat, dan
  pendaftaran berkunci penerbit apabila memilih pelayan kebenaran lain.
- Permintaan DCR/keserasian respons, pengecam CIMD/bentuk dokumen, dan
  pengekalan kegagalan perkhidmatan sebagai ralat dan bukannya
  kejayaan pengesahan atau sandaran token pengguna tidak sah.

Tiada sumber, gesaan, langganan, pemegang keadaan aplikasi atau interaksi MRTR
diiklankan oleh sampel ini. Keperluan keselamatannya
diterangkan dalam pelajaran, bukan dipersembahkan sebagai liputan ujian yang dilaksanakan.

## Dokumentasi dan had liputan

Kesemua enam pelajaran keselamatan berbahasa Inggeris dan README sampel mengenal pasti sasaran
semakan dan kebenaran semasa/sumber keselamatan. Pembaikan pautan rujukan
yang dibekalkan disertakan. Terjemahan dan imej terjemahan tidak berubah;
aliran kerja terjemahan mesti menjana semulanya daripada sumber bahasa Inggeris ini.

Sumber terjemahan, berbanding dengan `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

Lint Markdown berskop standard masih **gagal** disebabkan pemformatan sedia ada:
659 dapatan berbanding 666 pada garis dasar keselamatan yang tidak berubah, merentas
tujuh dokumen asal. Perbandingan berasingan yang mengecualikan panjang baris
mendapati 272 berbanding 278 dapatan. Migrasi ini tidak mendakwa hasil lint
yang bersih atau menyekat peraturan lint seluruh repositori.

Audit pautan Markdown berskop menyelesaikan kesemua 37 pautan fail tempatan dan menyemak
sauh model permintaan baharu. Daripada 77 URL luaran yang berbeza, 75 memberikan respons
dengan jayanya. Halaman ISO 27001 memulangkan HTTP 403, dan artikel Microsoft
Tech Community API Management yang dipautkan memulangkan HTTP 400; kedua-duanya
**tidak disahkan**, dan tidak disahkan rosak atau dikira lulus secara senyap.
Pautan HTML mentah, URL di dalam blok kod dan sauh yang tidak berkaitan bukan
sebahagian daripada semakan ini.

Ujian OAuth mensimulasikan persetujuan dan pengalihan dengan penerbit gelung balik.
Ujian ini bukan ujian pelayar penyedia identiti sebenar./Pengehosan HTTPS awam CIMD
dan pengambilan, persetujuan pengguna sebenar, tetapan papan pemuka penyedia,
dasar token muat semula, penggunaan awan dan egress SSRF pengeluaran/egress
penguatkuasaan kekal **tidak disahkan**. Gunakan penyedia kebenaran yang diselenggara
dan gunakan [kebenaran semasa][auth] dan [panduan keselamatan][security]
sebelum menggunakan sistem.

Audit kebergantungan ialah hasil pengurus pakej pada satu titik masa, bukan
pelepasan keselamatan, penyelesaian amaran GitHub atau audit tingkah laku setiap
alat. Rekod amaran mentah dan data audit peribadi tidak disertakan
dalam laporan awam ini.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->