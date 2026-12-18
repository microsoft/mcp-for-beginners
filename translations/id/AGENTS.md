# AGENTS.md

## Ikhtisar Proyek

**MCP untuk Pemula** adalah kurikulum pendidikan sumber terbuka untuk mempelajari Model Context Protocol (MCP) - kerangka kerja terstandardisasi untuk interaksi antara model AI dan aplikasi klien. Repositori ini menyediakan materi pembelajaran komprehensif dengan contoh kode praktis dalam berbagai bahasa pemrograman.

### Teknologi Utama

- **Bahasa Pemrograman**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Kerangka Kerja & SDK**: 
  - Modular MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, sebelumnya FastMCP) untuk Python
  - LangChain4j (Java)
- **Basis Data**: PostgreSQL dengan ekstensi pgvector
- **Platform Cloud**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Alat Build**: npm, Maven, pip, Cargo
- **Dokumentasi**: Markdown dengan terjemahan multibahasa otomatis (48+ bahasa)

### Arsitektur

- **13 modul kurikulum (00-12)**: Jalur pembelajaran berurutan dari dasar hingga topik lanjutan
- **Lab Praktik**: Latihan praktis dengan kode solusi lengkap dalam berbagai bahasa
- **Proyek Contoh**: Implementasi server dan klien MCP yang berfungsi
- **Sistem Terjemahan**: Alur kerja GitHub Actions otomatis untuk dukungan multibahasa
- **Aset Gambar**: Direktori gambar terpusat dengan versi terjemahan

## Versi MCP saat ini

Diperiksa pada **2026-12-04 (UTC)** berdasarkan sumber resmi di bawah ini. Ini adalah
target migrasi, bukan pernyataan bahwa setiap contoh sudah dimigrasikan.
Halaman utama spesifikasi dan riwayat rilis lengkap yang diterbitkan
sama-sama mengidentifikasi **2026-07-28** sebagai revisi stabil terbaru. Jangan menargetkan
draf atau kandidat rilis.

| Komponen | Versi target | Dukungan protokol atau kebijakan runtime | Sumber resmi |
|---|---|---|---|
| Spesifikasi MCP | `2026-07-28` | Revisi stabil saat ini | [Spesifikasi](https://modelcontextprotocol.io/specification/2026-07-28), [rilis](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [catatan perubahan](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | Gunakan `MCPServer` API saat ini dan verifikasi protokol target | [Rilis](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | Gunakan paket klien, server, dan inti modular; jangan gunakan adaptor lama untuk contoh baru | [Rilis](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/Adaptor Node.js JavaScript | `2.1.2` | Rilis adaptor memiliki urutan versinya sendiri | [Versi paket SDK](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| SDK# C (`ModelContextProtocol`) | `2.4.1` | Verifikasi penemuan modern dan negosiasi per permintaan, bukan hanya versi paket; 2.4.1 (2026-12-04) memperbaiki serialisasi konten beranotasi, menulis properti yang ditentukan pengguna dengan nilai null, dan memperbaiki base64 ganda dalam sampling; ekstensi Tasks adalah paket `ModelContextProtocol.Extensions.Tasks` 2.4.1 yang terpisah (dependensi versi persis) | [Rilis](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | Gunakan `io.modelcontextprotocol.modern`; API lama bukan target | [Rilis](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Pilih `MODERN` secara eksplisit; nilai default lama tidak membuktikan kesesuaian | [Rilis](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | Verifikasi perilaku protokol target setelah memigrasikan API | [Rilis](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK, jika pengganti memerlukan Go | `1.9.0` | Mendukung revisi target; jangan tambahkan bahasa lain tanpa alasan khusus untuk pelajaran | [Rilis](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Gunakan rilis stabil ini, bukan nilai default lama dari cermin paket | [Rilis](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Rangkaian pengujian kesesuaian upstream | `0.2.0-alpha.12` (commit `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Dikunci di [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); kegagalan yang diharapkan dicatat sebagai baseline di [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Pin prarilis: npm `latest` tag (`0.1.16`) dirilis sebelum `2026-07-28` dan tidak memiliki rangkaian persyaratan untuknya. Kunci ulang ke rilis stabil saat tersedia yang mencakup `2026-07-28` | [Repositori kesesuaian](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Rilis LTS terbaru yang diperiksa; gunakan target yang sama dalam instruksi contoh dan CI | [Indeks rilis](https://nodejs.org/dist/index.json) |
| SDK .NET / runtime | `10.0.404` / `10.0.15` | Kanal LTS aktif saat ini; targetkan `net10.0` | [Metadata rilis](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | Keluarga Java LTS terbaru adalah 25 | [Keluarga LTS](https://api.adoptium.net/v3/info/available_releases), [rilis](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Rilis CPython yang didukung dan dipilih untuk validasi contoh yang dapat direproduksi; bukan pernyataan bahwa 3.13 adalah rilis minor terbaru | [Rilis Windows](https://www.python.org/downloads/windows/), [rilis](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Kompilator stabil saat ini telah diperiksa | [Manifest kanal stabil](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Setiap pelajaran dan README contoh saat ini harus menyatakan:

> Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan [catatan perubahan revisi](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
sebagai daftar periksa migrasi. Peningkatan SDK saja tidak cukup: uji
`server/discover`, metadata permintaan, `resultType`, kesalahan versi, dan setiap
fitur yang disediakan contoh. Tingkatkan atau ganti contoh alih-alih menyajikan
perilaku protokol lama sebagai perilaku terkini. Tampilkan hambatan yang tak dapat dihindari dan
tandai pemeriksaan yang belum dijalankan sebagai **BELUM DIVERIFIKASI** beserta alasannya.

Panggilan yang berhasil di MCP Inspector, pemulihan paket yang berhasil, dan
skenario kesesuaian upstream yang lolos menjawab tiga pertanyaan berbeda: "apakah
peer ini menjawab panggilan tersebut?", "apakah paket-paket ini berhasil di-resolve?", dan "apakah
implementasi ini memenuhi pemeriksaan skenario ini?". Jangan sajikan salah satunya sebagai bukti
untuk yang lain.

**Riwayat audit:** Audit dan analisis kesenjangan terdahulu yang bertanggal tetap ada dalam riwayat
demi keterlacakan. Jika audit yang lebih baru atau tabel ini berbeda dari yang lebih lama,
sumber bertanggal yang lebih baru menggantikannya. Nyatakan hal ini secara eksplisit saat memperbarui
halaman yang mengutip audit lama, alih-alih menghapus catatan terdahulu.

## Perintah Penyiapan

Repositori ini berfokus pada dokumentasi. Sebagian besar penyiapan dilakukan di dalam proyek contoh dan lab masing-masing.

### Penyiapan Repositori

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Bekerja dengan Proyek Contoh

Proyek contoh berada di:
- `03-GettingStarted/samples/` - Contoh khusus bahasa
- `03-GettingStarted/01-first-server/solution/` - Implementasi server pertama
- `03-GettingStarted/02-client/solution/` - Implementasi klien
- `11-MCPServerHandsOnLabs/` - Lab integrasi basis data komprehensif

Setiap proyek contoh memiliki instruksi penyiapannya sendiri:

#### TypeScript/Proyek JavaScript
```bash
cd <project-directory>
npm install
npm start
```

#### Proyek Python
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Proyek Java
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Alur Kerja Pengembangan

### Kesiapan MCP 7-28

#### Daftar periksa kesiapan repositori

- [x] **Kejelasan bagi kontributor baru**: File ini menjelaskan tujuan repositori,
  struktur, aturan kontribusi, dan jalur penyiapan contoh.
- [x] **Perintah build/pengujian/lint dengan flag yang tepat**:
  - Lint dokumentasi repositori:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Audit pola tautan dokumentasi repositori:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Validasi contoh TypeScript:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Validasi contoh Python:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Validasi contoh Java:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Satu alur kerja realistis yang dapat dijadikan alat MCP**:
  `validate_curriculum_change`
- [x] **Input/dan output dinyatakan secara eksplisit** (lihat spesifikasi di bawah).
- [x] **Izin dan mode kegagalan didokumentasikan** (lihat spesifikasi di bawah).
- [x] **Kemampuan pengujian CI dinyatakan secara eksplisit** (perintah deterministik,
  kode keluar yang jelas, dan output yang dapat dibaca mesin).

#### Kandidat alur kerja alat MCP: `validate_curriculum_change`

##### Tujuan

Validasi perubahan dokumentasi kurikulum dan kondisi kesehatan
kode contoh yang representatif sebelum penggabungan.

##### Input

- `changed_paths: string[]` (wajib) - jalur relatif yang berubah dalam PR.
- `run_docs_lint: boolean` (default `true`)
- `run_links_audit: boolean` (default `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (default semua `false`)

##### Output

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Izin

- Membaca berkas ruang kerja dan menulis artefak yang dihasilkan alat (misalnya laporan
  lint dan log pengujian) saja; tidak menulis ke `translations/` atau
  `translated_images/`.
- Menjalankan perintah shell lokal.
- Akses jaringan opsional hanya untuk pemulihan paket (`npm ci`,
  `python -m pip install`, `mvn` resolusi dependensi).
- Tidak memiliki izin untuk mendorong, menggabungkan, atau mengubah `translations/` atau
  `translated_images/`.

##### Mode kegagalan

- `E_NO_INPUT_PATHS`: `changed_paths` kosong.
- `E_INVALID_PATH`: jalur input keluar dari akar repositori.
- `E_LINT_FAILED`: lint Markdown menghasilkan kode keluar bukan nol.
- `E_LINK_AUDIT_FAILED`: perintah audit tautan menghasilkan kode keluar bukan nol.
- `E_SAMPLE_TEST_FAILED`: pengujian contoh/atau build menghasilkan kode keluar bukan nol.
- `E_TIMEOUT`: perintah melampaui batas waktu yang dikonfigurasi.

##### Kontrak CI yang disarankan

Untuk mengotomatiskan validasi, konfigurasi tugas CI yang:

- Terpicu pada pull request yang menyentuh `*.md`, kode contoh, atau file ini.
- Menjalankan perintah persis seperti yang tercantum di atas.
- Menyimpan log sebagai artefak.
- Menggagalkan tugas untuk setiap kode keluar bukan nol.

#### Jika Anda mengirimkan server MCP dari repositori ini

- [ ] Baca catatan perubahan MCP final `2026-07-28` terbaru:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Verifikasi bahwa rilis SDK yang dipilih mendukung MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Hapus asumsi sesi dan jabat tangan; perlakukan setiap permintaan sebagai sesuatu yang
  mandiri:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Kirim `Mcp-Method` dan `Mcp-Name` header untuk permintaan HTTP mentah:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Kembalikan Invalid Params (`-32602`) jika resource tidak ada.
- [ ] Migrasikan Roots, Sampling, Logging, dan Dynamic Client Registration yang sudah usang:
  Pendaftaran:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Gunakan ekstensi Tasks, bukan API inti eksperimental sebelumnya:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Tinjau otorisasi untuk penguatan OAuth dan OpenID Connect:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Struktur Dokumentasi

- **Modul 00-12**: Konten kurikulum inti dalam urutan berurutan (modul 12 adalah `12-tooling`)
- **terjemahan/**: Versi khusus bahasa (dibuat otomatis, jangan diedit langsung)
- **translated_images/**: Versi gambar yang dilokalkan (dibuat otomatis)
- **gambar/**: Gambar sumber dan diagram

### Membuat Perubahan Dokumentasi

1. Edit hanya berkas Markdown bahasa Inggris di direktori modul root (00-12)
2. Perbarui gambar di direktori `images/` jika diperlukan
3. GitHub Action co-op-translator akan membuat terjemahan secara otomatis
4. Terjemahan dibuat ulang saat push ke cabang main

### Bekerja dengan Terjemahan

- **Terjemahan Otomatis**: Alur kerja GitHub Actions menangani semua terjemahan
- **JANGAN mengedit secara manual** berkas di direktori `translations/` direktori
- Metadata terjemahan disematkan di setiap berkas terjemahan
- Bahasa yang didukung: 48+ bahasa termasuk Arab, Mandarin, Prancis, Jerman, Hindi, Jepang, Korea, Portugis, Rusia, Spanyol, dan banyak lagi

## Instruksi Pengujian

### Validasi Dokumentasi

Karena ini terutama merupakan repositori dokumentasi, pengujian berfokus pada:

1. **Audit Pola Tautan**: Daftar tautan Markdown untuk ditinjau

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Validasi Contoh Kode**: Uji apakah contoh kode dapat dikompilasi/jalankan

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Lint Markdown**: Periksa konsistensi pemformatan

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Pengujian Proyek Contoh

Setiap contoh khusus bahasa memiliki pendekatan pengujiannya sendiri:

#### TypeScript/JavaScript
```bash
npm test
npm run build
```

#### Python
```bash
pytest
python -m pytest tests/
```

#### Java
```bash
mvn test
mvn verify
```

## Panduan Gaya Penulisan Kode

### Gaya Dokumentasi

- Gunakan bahasa yang jelas dan mudah dipahami pemula
- Sertakan contoh kode dalam beberapa bahasa jika sesuai
- Ikuti praktik terbaik Markdown:
  - Gunakan header bergaya ATX (`#` sintaks)
  - Gunakan blok kode berpagar dengan penanda bahasa
  - Sertakan teks alternatif yang deskriptif untuk gambar
  - Jaga panjang baris tetap wajar (tidak ada batas pasti, tetapi gunakan pertimbangan yang baik)

### Gaya Contoh Kode

#### TypeScript/JavaScript
- Gunakan modul ES (`import`/`export`)
- Ikuti konvensi mode ketat TypeScript
- Sertakan anotasi tipe
- Targetkan ES2022

#### Python
- Ikuti panduan gaya PEP 8
- Gunakan petunjuk tipe jika sesuai
- Sertakan docstring untuk fungsi dan kelas
- Gunakan fitur Python modern (3.10+, versi minimum yang didukung oleh `mcp` SDK)

#### Java
- Ikuti konvensi Spring Boot
- Gunakan fitur Java 21
- Ikuti struktur proyek Maven standar
- Sertakan komentar Javadoc

### Pengorganisasian File

```
<module-number>-<ModuleName>/
├── README.md              # Main module content
├── samples/               # Code examples (if applicable)
│   ├── typescript/
│   ├── python/
│   ├── java/
│   └── ...
└── solution/              # Complete working solutions
    └── <language>/
```

## Pembuatan dan Deployment

### Deployment Dokumentasi

Repositori ini menggunakan GitHub Pages atau layanan serupa untuk hosting dokumentasi (jika berlaku). Perubahan pada cabang utama memicu:

1. Alur kerja penerjemahan (`.github/workflows/co-op-translator.yml`)
2. Penerjemahan otomatis semua file Markdown berbahasa Inggris
3. Pelokalan gambar sesuai kebutuhan

### Tidak Memerlukan Proses Build

Repositori ini terutama berisi dokumentasi Markdown. Tidak diperlukan langkah kompilasi atau build untuk materi kurikulum inti.

### Deployment Proyek Contoh

Proyek contoh tertentu mungkin memiliki petunjuk deployment:
- Lihat `03-GettingStarted/09-deployment/` untuk panduan deployment server MCP
- Contoh deployment Azure Container Apps di `11-MCPServerHandsOnLabs/`

## Panduan Kontribusi

### Proses Pull Request

1. **Fork dan Kloning**: Fork repositori dan kloning fork Anda ke komputer lokal
2. **Buat Cabang**: Gunakan nama cabang yang deskriptif (misalnya, `fix/typo-module-3`, `add/python-example`)
3. **Buat Perubahan**: Edit hanya file Markdown berbahasa Inggris (bukan terjemahannya)
4. **Uji Secara Lokal**: Pastikan Markdown ditampilkan dengan benar
5. **Kirim PR**: Gunakan judul dan deskripsi PR yang jelas
6. **CLA**: Tanda tangani Microsoft Contributor License Agreement saat diminta

### Format Judul PR

Gunakan judul yang jelas dan deskriptif:
- `[Module XX] Brief description` untuk perubahan khusus modul
- `[Samples] Description` untuk perubahan kode contoh
- `[Docs] Description` untuk pembaruan dokumentasi umum

### Hal yang Dapat Dik kontribusikan

- Perbaikan bug dalam dokumentasi atau contoh kode
- Contoh kode baru dalam bahasa tambahan
- Klarifikasi dan penyempurnaan konten yang ada
- Studi kasus atau contoh praktis baru
- Laporan masalah terkait konten yang tidak jelas atau keliru

### Hal yang TIDAK Boleh Dilakukan

- Jangan mengedit file secara langsung di `translations/` direktori
- Jangan mengedit `translated_images/` direktori
- Jangan menambahkan file biner berukuran besar tanpa berdiskusi terlebih dahulu
- Jangan mengubah file alur kerja penerjemahan tanpa koordinasi

## Catatan Tambahan

### Pemeliharaan Repositori

- **Log Perubahan**: Semua perubahan signifikan didokumentasikan di `changelog.md`
- **Panduan Belajar**: Gunakan `study_guide.md` untuk melihat ikhtisar navigasi kurikulum
- **Templat Isu**: Gunakan templat isu GitHub untuk laporan bug dan permintaan fitur
- **Kode Etik**: Semua kontributor harus mematuhi Microsoft Open Source Code of Conduct

### Jalur Pembelajaran

Ikuti modul secara berurutan (00-12) untuk pembelajaran yang optimal:
1. **00-02**: Dasar-Dasar (Pengantar, Konsep Inti, Keamanan)
2. **03**: Memulai dengan implementasi langsung
3. **04-05**: Implementasi praktis dan topik lanjutan
4. **06-10**: Komunitas, praktik terbaik, dan penerapan di dunia nyata
5. **11**: Lab integrasi basis data yang komprehensif (13 lab berurutan)
6. **12**: Perangkat untuk pengembangan MCP

### Sumber Dukungan

- **Dokumentasi**: https://modelcontextprotocol.io/
- **Spesifikasi**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Komunitas dan diskusi**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- **Kursus Terkait**: Lihat README.md untuk jalur pembelajaran Microsoft lainnya

### Pemecahan Masalah Umum

**T: PR saya gagal dalam pemeriksaan terjemahan**
J: Pastikan Anda hanya mengedit file Markdown berbahasa Inggris di direktori modul tingkat akar, bukan versi terjemahannya.

**T: Bagaimana cara menambahkan bahasa baru?**
J: Dukungan bahasa dikelola melalui alur kerja co-op-translator. Buat isu untuk membahas penambahan bahasa baru.

**T: Contoh kode tidak berfungsi**
J: Pastikan Anda telah mengikuti petunjuk penyiapan di README contoh terkait. Periksa apakah versi dependensi yang terpasang sudah benar.

**T: Gambar tidak ditampilkan**
J: Pastikan jalur gambar bersifat relatif dan menggunakan garis miring. Gambar seharusnya berada di `images/` direktori atau `translated_images/` untuk versi yang dilokalkan.

### Pertimbangan Performa

- Alur kerja penerjemahan mungkin memerlukan waktu beberapa menit untuk diselesaikan
- Gambar berukuran besar sebaiknya dioptimalkan sebelum di-commit
- Pastikan setiap file Markdown memiliki fokus yang jelas dan ukuran yang wajar
- Gunakan tautan relatif agar lebih mudah dipindahkan

### Tata Kelola Proyek

Proyek ini mengikuti praktik sumber terbuka Microsoft:
- Lisensi MIT untuk kode dan dokumentasi
- Microsoft Open Source Code of Conduct
- CLA wajib untuk kontribusi
- Masalah keamanan: Ikuti panduan SECURITY.md
- Dukungan: Lihat SUPPORT.md untuk sumber bantuan

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->