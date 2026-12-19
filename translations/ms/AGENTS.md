# AGENTS.md

## Gambaran Keseluruhan Projek

**MCP untuk Pemula** ialah kurikulum pendidikan sumber terbuka untuk mempelajari Model Context Protocol (MCP) - rangka kerja piawai untuk interaksi antara model AI dengan aplikasi klien. Repositori ini menyediakan bahan pembelajaran yang menyeluruh dengan contoh kod amali dalam pelbagai bahasa pengaturcaraan.

### Teknologi Utama

- **Bahasa Pengaturcaraan**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Rangka Kerja & SDK**: 
  - SDK MCP Modular (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - SDK MCP Python 2.x (`MCPServer`, dahulunya FastMCP) untuk Python
  - LangChain4j (Java)
- **Pangkalan Data**: PostgreSQL dengan sambungan pgvector
- **Platform Awan**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Alat Binaan**: npm, Maven, pip, Cargo
- **Dokumentasi**: Markdown dengan terjemahan berbilang bahasa automatik (48+ bahasa)

### Seni Bina

- **13 modul kurikulum (00-12)**: Laluan pembelajaran berurutan daripada asas hingga topik lanjutan
- **Makmal Amali**: Latihan praktikal dengan kod penyelesaian lengkap dalam pelbagai bahasa
- **Projek Contoh**: Pelaksanaan pelayan dan klien MCP yang berfungsi
- **Sistem Terjemahan**: Aliran kerja GitHub Actions automatik untuk sokongan berbilang bahasa
- **Aset Imej**: Direktori imej berpusat dengan versi terjemahan

## Versi MCP semasa

Disemak pada **2026-12-04 (UTC)** berdasarkan sumber rasmi di bawah. Ini ialah
sasaran migrasi, bukannya dakwaan bahawa setiap contoh telah dimigrasikan.
Halaman utama spesifikasi dan sejarah keluaran terbitan yang lengkap
kedua-duanya mengenal pasti **2026-07-28** sebagai semakan stabil terkini. Jangan sasarkan
draf atau calon keluaran.

| Komponen | Versi sasaran | Sokongan protokol atau dasar masa jalan | Sumber rasmi |
|---|---|---|---|
| Spesifikasi MCP | `2026-07-28` | Semakan stabil semasa | [Spesifikasi](https://modelcontextprotocol.io/specification/2026-07-28), [keluaran](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [log perubahan](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| SDK Python (`mcp`) | `2.3.0` | Gunakan `MCPServer` API semasa dan sahkan protokol sasaran | [Keluaran](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/SDK JavaScript | `2.4.0` | Gunakan pakej klien, pelayan dan teras modular; jangan gunakan penyesuai legasi untuk contoh baharu | [Keluaran](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/Penyesuai Node JavaScript | `2.1.2` | Keluaran penyesuai mempunyai urutan versinya sendiri | [Versi pakej SDK](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | Sahkan penemuan moden dan rundingan bagi setiap permintaan, bukan sekadar versi pakej; 2.4.1 (2026-12-04) membaiki pensirian kandungan beranotasi, menulis sifat yang ditentukan pengguna dengan nilai null dan membaiki pengekodan base64 berganda dalam pensampelan; sambungan Tasks ialah pakej berasingan `ModelContextProtocol.Extensions.Tasks` pakej 2.4.1 (kebergantungan versi tepat) | [Keluaran](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| SDK Java | `2.2.0` | Gunakan `io.modelcontextprotocol.modern`; API legasi bukan sasaran | [Keluaran](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Pilih `MODERN` secara eksplisit; tetapan lalai legasi tidak membuktikan pematuhan | [Keluaran](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| SDK Rust (`rmcp`) | `3.12.1` | Sahkan tingkah laku protokol sasaran selepas memigrasikan API | [Keluaran](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| SDK Go, jika pengganti memerlukan Go | `1.9.0` | Menyokong semakan sasaran; jangan tambah bahasa lain tanpa sebab khusus bagi sesuatu pelajaran | [Keluaran](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Gunakan keluaran stabil ini, bukan tetapan lalai cermin pakej yang lebih lama | [Keluaran](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Suite pematuhan huluan | `0.2.0-alpha.12` (serahan `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Dipinkan dalam [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); kegagalan yang dijangka direkodkan sebagai garis dasar dalam [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Pin prapelancaran: npm `latest` tag (`0.1.16`) mendahului `2026-07-28` dan tiada set keperluan untuknya. Pin semula kepada keluaran stabil apabila ada keluaran yang meliputi `2026-07-28` | [Repositori pematuhan](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Keluaran LTS terkini yang disemak; gunakan sasaran yang sama dalam arahan sampel dan CI | [Indeks keluaran](https://nodejs.org/dist/index.json) |
| SDK .NET / masa jalan | `10.0.404` / `10.0.15` | Saluran LTS aktif semasa; sasarkan `net10.0` | [Metadata keluaran](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | Keluarga Java LTS terkini ialah 25 | [Keluarga LTS](https://api.adoptium.net/v3/info/available_releases), [keluaran](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Keluaran CPython yang disokong dan dipilih untuk pengesahan sampel yang boleh dihasilkan semula; bukan dakwaan bahawa 3.13 ialah keluaran minor terbaharu | [Keluaran Windows](https://www.python.org/downloads/windows/), [keluaran](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Pengkompil stabil semasa yang disemak | [Manifes saluran stabil](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Setiap pelajaran semasa dan README sampel mesti menyatakan:

> Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan [log perubahan semakan](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
sebagai senarai semak migrasi. Naik taraf SDK sahaja tidak mencukupi: uji
`server/discover`, metadata permintaan, `resultType`, ralat versi dan setiap
ciri yang didedahkan oleh sampel. Naik taraf atau gantikan sampel dan bukannya membentangkan
tingkah laku protokol legasi sebagai yang terkini. Pastikan halangan yang tidak dapat dielakkan kelihatan dan
tandakan semakan yang belum dilaksanakan sebagai **BELUM DISAHKAN** beserta sebabnya.

Panggilan yang berjaya dalam MCP Inspector, pemulihan pakej yang berjaya dan
senario pematuhan huluan yang lulus menjawab tiga soalan yang berbeza: "adakah
rakan setara ini menjawab panggilan ini?", "adakah pakej ini dapat diselesaikan?", dan "adakah
pelaksanaan ini memenuhi semakan bagi senario ini?". Jangan jadikan satu daripadanya sebagai bukti
bagi yang lain.

**Sejarah audit:** Audit bertarikh dan analisis jurang terdahulu kekal dalam sejarah
untuk kebolehkesanan. Jika audit lebih baharu atau jadual ini bercanggah dengan yang lebih lama,
sumber bertarikh lebih baharu mengatasinya. Nyatakan perkara ini dengan jelas apabila anda mengemas kini
halaman yang memetik audit lama, bukannya memadam rekod terdahulu.

## Arahan Persediaan

Repositori ini berfokus pada dokumentasi. Kebanyakan persediaan dilakukan dalam projek sampel dan makmal masing-masing.

### Persediaan Repositori

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Mengendalikan Projek Sampel

Projek sampel terletak di:
- `03-GettingStarted/samples/` - Contoh khusus bahasa
- `03-GettingStarted/01-first-server/solution/` - Pelaksanaan pelayan pertama
- `03-GettingStarted/02-client/solution/` - Pelaksanaan klien
- `11-MCPServerHandsOnLabs/` - Makmal integrasi pangkalan data yang menyeluruh

Setiap projek sampel mempunyai arahan persediaan tersendiri:

#### TypeScript/Projek JavaScript
```bash
cd <project-directory>
npm install
npm start
```

#### Projek Python
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Projek Java
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Aliran Kerja Pembangunan

### Kesediaan MCP 7-28

#### Senarai semak kesediaan repositori

- [x] **Kejelasan untuk penyumbang baharu**: Fail ini menerangkan tujuan repositori,
  struktur, peraturan sumbangan dan laluan persediaan sampel.
- [x] **Arahan binaan/ujian/lint dengan bendera yang tepat**:
  - Lint dokumentasi repositori:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Audit corak pautan dokumentasi repositori:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Pengesahan sampel TypeScript:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Pengesahan sampel Python:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Pengesahan sampel Java:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Aliran kerja realistik yang boleh dijadikan alat MCP**:
  `validate_curriculum_change`
- [x] **Input/dan output dinyatakan dengan jelas** (lihat spesifikasi di bawah).
- [x] **Kebenaran dan mod kegagalan didokumenkan** (lihat spesifikasi di bawah).
- [x] **Kebolehujian CI dinyatakan dengan jelas** (arahan deterministik,
  kod keluar eksplisit dan output yang boleh dibaca mesin).

#### Aliran kerja alat MCP yang dicadangkan: `validate_curriculum_change`

##### Matlamat

Sahkan perubahan dokumentasi kurikulum dan keadaan kesihatan kod sampel yang mewakili
sebelum penggabungan.

##### Input

- `changed_paths: string[]` (diperlukan) - laluan relatif yang berubah dalam PR.
- `run_docs_lint: boolean` (lalai `true`)
- `run_links_audit: boolean` (lalai `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (semua secara lalai `false`)

##### Output

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Kebenaran

- Baca fail ruang kerja dan tulis artifak yang dijana alat (cth., laporan lint
  log ujian) sahaja; tiada penulisan pada `translations/` atau
  `translated_images/`.
- Laksanakan arahan shell setempat.
- Akses rangkaian pilihan hanya untuk pemulihan pakej (`npm ci`,
  `python -m pip install`, `mvn` penyelesaian kebergantungan).
- Tiada kebenaran untuk menolak, menggabungkan atau mengubah suai `translations/` atau
  `translated_images/`.

##### Mod kegagalan

- `E_NO_INPUT_PATHS`: `changed_paths` kosong.
- `E_INVALID_PATH`: laluan input keluar daripada punca repositori.
- `E_LINT_FAILED`: lint Markdown berakhir dengan kod bukan sifar.
- `E_LINK_AUDIT_FAILED`: arahan audit pautan berakhir dengan kod bukan sifar.
- `E_SAMPLE_TEST_FAILED`: ujian sampel/binaan berakhir dengan kod bukan sifar.
- `E_TIMEOUT`: arahan melebihi had masa yang dikonfigurasikan.

##### Kontrak CI yang disyorkan

Untuk mengautomatikkan pengesahan, konfigurasikan tugas CI yang:

- Dicetuskan apabila permintaan tarik menyentuh `*.md`, kod sampel atau fail ini.
- Menjalankan arahan tepat yang disenaraikan di atas.
- Menyimpan log sebagai artifak.
- Menggagalkan tugas jika mana-mana kod keluar bukan sifar.

#### Jika anda menghantar pelayan MCP daripada repositori ini

- [ ] Baca log perubahan MCP `2026-07-28` terkini:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Sahkan bahawa keluaran SDK yang dipilih menyokong MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Buang andaian sesi dan jabat tangan; anggap setiap permintaan sebagai
  kendiri:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Hantar `Mcp-Method` dan `Mcp-Name` pengepala untuk permintaan HTTP mentah:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Pulangkan Invalid Params (`-32602`) untuk sumber yang tiada.
- [ ] Migrasikan Roots, Sampling, Logging dan Pendaftaran Klien
  Dinamik yang tidak digunakan lagi:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Gunakan sambungan Tasks dan bukannya API teras eksperimen terdahulu:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Semak kebenaran untuk pengukuhan OAuth dan OpenID Connect:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Struktur Dokumentasi

- **Modul 00-12**: Kandungan kurikulum teras dalam susunan berurutan (modul 12 ialah `12-tooling`)
- **terjemahan/**: Versi khusus bahasa (dijana secara automatik, jangan edit secara langsung)
- **translated_images/**: Versi imej setempat (dijana secara automatik)
- **imej/**: Imej dan rajah sumber

### Membuat Perubahan Dokumentasi

1. Edit hanya fail Markdown bahasa Inggeris dalam direktori modul akar (00-12)
2. Kemas kini imej dalam direktori `images/` jika perlu
3. GitHub Action co-op-translator akan menjana terjemahan secara automatik
4. Terjemahan dijana semula apabila dihantar ke cawangan main

### Mengendalikan Terjemahan

- **Terjemahan Automatik**: Aliran kerja GitHub Actions mengendalikan semua terjemahan
- **JANGAN edit secara manual** fail dalam direktori `translations/` directory
- Metadata terjemahan disertakan dalam setiap fail terjemahan
- Bahasa yang disokong: 48+ bahasa termasuk bahasa Arab, Cina, Perancis, Jerman, Hindi, Jepun, Korea, Portugis, Rusia, Sepanyol dan banyak lagi

## Arahan Pengujian

### Pengesahan Dokumentasi

Oleh sebab ini terutamanya repositori dokumentasi, pengujian tertumpu pada:

1. **Audit Corak Pautan**: Senaraikan pautan Markdown untuk disemak

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Pengesahan Sampel Kod**: Uji bahawa contoh kod berjaya dikompil/dan jalankan

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Lint Markdown**: Semak konsistensi pemformatan

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Pengujian Projek Sampel

Setiap sampel khusus bahasa menyertakan pendekatan pengujiannya sendiri:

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

## Garis Panduan Gaya Kod

### Gaya Dokumentasi

- Gunakan bahasa yang jelas dan mudah difahami oleh pemula
- Sertakan contoh kod dalam berbilang bahasa jika berkenaan
- Ikuti amalan terbaik Markdown:
  - Gunakan pengepala gaya ATX (`#` sintaks)
  - Gunakan blok kod berpagar dengan pengecam bahasa
  - Sertakan teks alt yang deskriptif untuk imej
  - Pastikan panjang baris munasabah (tiada had ketat, tetapi gunakan pertimbangan yang wajar)

### Gaya Contoh Kod

#### TypeScript/JavaScript
- Gunakan modul ES (`import`/`export`)
- Ikuti konvensyen mod ketat TypeScript
- Sertakan anotasi jenis
- Sasarkan ES2022

#### Python
- Ikuti garis panduan gaya PEP 8
- Gunakan petunjuk jenis apabila sesuai
- Sertakan docstring untuk fungsi dan kelas
- Gunakan ciri Python moden (3.10+, minimum yang disokong oleh `mcp` SDK)

#### Java
- Ikuti konvensyen Spring Boot
- Gunakan ciri Java 21
- Ikuti struktur projek Maven standard
- Sertakan komen Javadoc

### Penyusunan Fail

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

## Pembinaan dan Penggunaan

### Penggunaan Dokumentasi

Repositori ini menggunakan GitHub Pages atau perkhidmatan serupa untuk mengehoskan dokumentasi (jika berkenaan). Perubahan pada cawangan utama mencetuskan:

1. Aliran kerja terjemahan (`.github/workflows/co-op-translator.yml`)
2. Terjemahan automatik semua fail markdown berbahasa Inggeris
3. Penyetempatan imej mengikut keperluan

### Tidak Memerlukan Proses Binaan

Repositori ini terutamanya mengandungi dokumentasi markdown. Tiada langkah penyusunan atau binaan diperlukan untuk kandungan kurikulum teras.

### Penggunaan Projek Contoh

Projek contoh individu mungkin mempunyai arahan penggunaan:
- Lihat `03-GettingStarted/09-deployment/` untuk panduan penggunaan pelayan MCP
- contoh penggunaan Azure Container Apps dalam `11-MCPServerHandsOnLabs/`

## Garis Panduan Penyumbang

### Proses Permintaan Tarik

1. **Fork dan Klon**: Fork repositori dan klon fork anda ke komputer setempat
2. **Cipta Cawangan**: Gunakan nama cawangan yang deskriptif (cth., `fix/typo-module-3`, `add/python-example`)
3. **Buat Perubahan**: Edit fail markdown berbahasa Inggeris sahaja (bukan terjemahan)
4. **Uji Secara Setempat**: Sahkan markdown dipaparkan dengan betul
5. **Hantar PR**: Gunakan tajuk dan perihalan PR yang jelas
6. **CLA**: Tandatangani Perjanjian Lesen Penyumbang Microsoft apabila diminta

### Format Tajuk PR

Gunakan tajuk yang jelas dan deskriptif:
- `[Module XX] Brief description` untuk perubahan khusus modul
- `[Samples] Description` untuk perubahan kod contoh
- `[Docs] Description` untuk kemas kini dokumentasi umum

### Perkara yang Boleh Disumbangkan

- Pembaikan pepijat dalam dokumentasi atau contoh kod
- Contoh kod baharu dalam bahasa tambahan
- Penjelasan dan penambahbaikan pada kandungan sedia ada
- Kajian kes atau contoh praktikal baharu
- Laporan isu tentang kandungan yang tidak jelas atau tidak tepat

### Perkara yang TIDAK Patut Dilakukan

- Jangan edit fail secara langsung dalam `translations/` direktori
- Jangan edit `translated_images/` direktori
- Jangan tambah fail binari besar tanpa perbincangan
- Jangan ubah fail aliran kerja terjemahan tanpa penyelarasan

## Nota Tambahan

### Penyelenggaraan Repositori

- **Log Perubahan**: Semua perubahan penting didokumenkan dalam `changelog.md`
- **Panduan Pembelajaran**: Gunakan `study_guide.md` untuk gambaran keseluruhan navigasi kurikulum
- **Templat Isu**: Gunakan templat isu GitHub untuk laporan pepijat dan permintaan ciri
- **Kod Tatakelakuan**: Semua penyumbang mesti mematuhi Kod Tatakelakuan Sumber Terbuka Microsoft

### Laluan Pembelajaran

Ikuti modul mengikut urutan (00-12) untuk pembelajaran yang optimum:
1. **00-02**: Asas (Pengenalan, Konsep Teras, Keselamatan)
2. **03**: Bermula dengan pelaksanaan secara amali
3. **04-05**: Pelaksanaan praktikal dan topik lanjutan
4. **06-10**: Komuniti, amalan terbaik dan aplikasi dunia sebenar
5. **11**: Makmal integrasi pangkalan data yang komprehensif (13 makmal mengikut urutan)
6. **12**: Peralatan untuk pembangunan MCP

### Sumber Sokongan

- **Dokumentasi**: https://modelcontextprotocol.io/
- **Spesifikasi**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Komuniti dan perbincangan**: [Discord Microsoft Foundry](https://aka.ms/foundry/discord)
- **Kursus Berkaitan**: Lihat README.md untuk laluan pembelajaran Microsoft yang lain

### Penyelesaian Masalah Lazim

**S: PR saya gagal dalam semakan terjemahan**
J: Pastikan anda hanya mengedit fail markdown berbahasa Inggeris dalam direktori modul akar, bukan versi terjemahan.

**S: Bagaimanakah cara menambah bahasa baharu?**
J: Sokongan bahasa diuruskan melalui aliran kerja co-op-translator. Buka isu untuk membincangkan penambahan bahasa baharu.

**S: Contoh kod tidak berfungsi**
J: Pastikan anda telah mengikuti arahan persediaan dalam README khusus bagi contoh tersebut. Semak bahawa versi kebergantungan yang betul telah dipasang.

**S: Imej tidak dipaparkan**
J: Sahkan bahawa laluan imej adalah relatif dan menggunakan garis miring ke hadapan. Imej hendaklah berada dalam `images/` direktori atau `translated_images/` untuk versi setempat.

### Pertimbangan Prestasi

- Aliran kerja terjemahan mungkin mengambil masa beberapa minit untuk diselesaikan
- Imej besar hendaklah dioptimumkan sebelum dikomit
- Pastikan setiap fail markdown mempunyai fokus yang jelas dan saiz yang munasabah
- Gunakan pautan relatif untuk kemudahalihan yang lebih baik

### Tadbir Urus Projek

Projek ini mengikuti amalan sumber terbuka Microsoft:
- Lesen MIT untuk kod dan dokumentasi
- Kod Tatakelakuan Sumber Terbuka Microsoft
- CLA diperlukan untuk sumbangan
- Isu keselamatan: Ikuti garis panduan SECURITY.md
- Sokongan: Lihat SUPPORT.md untuk sumber bantuan

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->