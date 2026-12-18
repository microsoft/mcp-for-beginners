# Sampel kebenaran CIMD

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Makmal lanjutan pilihan. Anggaran masa:** 60–120 minit, tidak termasuk persediaan,
muat turun, konfigurasi penyedia dan penyediaan awan. Lengkapkan
[pelajaran keselamatan](../../README.md), [pengesahan ringkas](../../../03-GettingStarted/11-simple-auth/README.md),
dan [pelajaran OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) terlebih dahulu.
Makmal ini memerlukan penyedia kebenaran luaran yang serasi dan titik akhir
HTTPS awam; ujian setempat tidak memerlukannya.
Istilah [lanjutan](../../README.md#terms-for-the-advanced-references)
mentakrifkan JWT, PKCE dan konsep kebenaran yang berkaitan.

Contoh TypeScript ini membandingkan dua cara klien OAuth boleh memperoleh identiti
sebelum mengakses pelayan MCP yang dilindungi:

- **Dokumen Metadata Pengenal Pelanggan (CIMD)** menggunakan URL HTTPS yang stabil sebagai
  `client_id`. Ini adalah mekanisme yang disukai untuk klien dan pelayan kebenaran
  yang tiada hubungan sedia ada.
- **Pendaftaran Klien Dinamik (DCR)** meminta pelayan kebenaran untuk mencipta
  ID klien tidak jelas semasa masa jalan. MCP `2026-07-28` mengekalkan DCR hanya untuk
  keserasian ke belakang.

Sampel ini menggunakan SDK TypeScript MCP v2 yang stabil serta tanpa menyimpan keadaan bagi
MCP `2026-07-28` model permintaan. Ia direka untuk pelayan kebenaran OAuth 2.1 luaran/OpenID
Connect seperti Auth0. Pelayan MCP ialah pelayan sumber
: ia mengesahkan token akses tetapi tidak mengesahkan pengguna atau mengeluarkan
token.

**Sasaran:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
pelayan TypeScript/klien/teras **2.4.0**, penyesuai Node **2.1.2**, dan Express
penyesuai **2.0.2**. Pelayan menolak trafik legasi; klien ujian mengunci
revisi tersebut dan bukannya mendayakan sandaran legasi automatik. Ikuti
[keperluan kebenaran](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
dan [amalan terbaik keselamatan](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Objektif Pembelajaran

Dengan melengkapkan contoh ini, anda akan boleh:

- Jelaskan mengapa CIMD lebih disukai berbanding DCR untuk klien MCP baru.
- Terbitkan dokumen CIMD yang sah untuk klien asli awam.
- Konfigurasikan pelayan sumber MCP untuk penemuan OAuth dan pengesahan JWT.
- Amalkan CIMD dan DCR dengan pelayan MCP dan pelayan kebenaran yang sama.
- Laksana skop OAuth dalam alat MCP.
- Kenal pasti tanggungjawab yang dimiliki oleh klien, pelayan sumber, dan
  pelayan kebenaran.

## Seni Bina

```mermaid
flowchart LR
    Client[Pemeriksa MCP atau klien]
    CIMD[dokumen metadata klien HTTPS]
    AS[pelayan kebenaran OAuth]
    MCP[pelayan sumber MCP]

    Client -->|CIMD: URL client_id| AS
    AS -->|ambil dan sahkan| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|token capaian| Client
    Client -->|token Pembawa dan permintaan MCP| MCP
    MCP -->|temui kekunci dan sahkan token| AS
```

Pelayan kebenaran memilih dan mengesahkan mekanisme pendaftaran.
Pelayan MCP hanya melihat tuntutan yang disahkan `client_id` yang terhasil. URL HTTPS
dengan laluan mempunyai bentuk pengecam CIMD; ini tidak membuktikan bahawa penyedia
mengesahkan dokumen metadata. ID legap tidak mencukupi untuk membuktikan DCR kerana
klien prapendaftaran juga boleh menggunakan ID legap; tetapan pilihan
`DCR_CLIENT_ID_PREFIX` membekalkan petunjuk demo khusus penyedia.

## Keutamaan Pendaftaran

Klien MCP yang menyokong setiap mekanisme harus menggunakan urutan ini:

1. Gunakan maklumat klien pra-berdaftar apabila ia sudah tersedia.
2. Gunakan CIMD apabila pelayan kebenaran mengiklankan
   `client_id_metadata_document_supported: true`.
3. Gunakan DCR hanya sebagai pilihan apabila pelayan mengiklankan
   `registration_endpoint`.
4. Tanyakan pengguna untuk maklumat klien pra-berdaftar apabila tiada yang di atas
   tersedia.

## Susun Atur Projek

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## Prasyarat

- Node.js **26.14.0 LTS** atau lebih baharu. Skrip menggunakan `--env-file` dan `--import`.
- Satu OAuth 2.1/pelayan kebenaran OpenID Connect yang menyokong:
  - Aliran kod kebenaran dengan PKCE S256.
  - Metadata Sumber Terlindung OAuth dan Penunjuk Sumber.
  - Token akses JWT dan titik akhir JWKS.
  - CIMD, serta DCR jika anda mahu membandingkan pilihan sandaran legasi.
- MCP Inspector **2.18.0** atau klien MCP moden lain yang dinyatakan secara jelas `2026-07-28` klien.
- URL HTTPS awam untuk dokumen CIMD. Terowong pembangunan sesuai
  untuk makmal; gunakan domain stabil dalam persekitaran produksi.

## Pasang dan Uji

Dari akar repositori, masuk ke direktori sampel:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

Dalam PowerShell, gunakan `cd 02-Security\samples\cimd-dcr-auth` sebaliknya. Kemudian jalankan:

```bash
npm ci
npm run build
npm test
```

Ujian menggunakan kunci tandatangan tempatan sementara, penerbit ujian gelung balik, dan
aplikasi HTTP serta pengesah JWT yang sama yang digunakan oleh `npm start`. Mereka tidak memerlukan akaun
pelayan kebenaran. Pelaksanaan yang berjaya selesai tanpa ujian yang gagal.
Ujian ini merangkumi:

- Bentuk dokumen CIMD dan kekangan URL.
- Pengelasan jujur bagi URL dan ID klien legap.
- Pengendalian permintaan dan respons DCR.
- Penolakan titik akhir DCR bukan gelung balik yang tidak selamat.
- Pengesahan tandatangan JWT, penerbit, khalayak, tamat tempoh, ID klien dan skop.
- Penemuan dan kedua-dua alat melalui HTTP sebenar, tanpa pengepala jabat tangan atau sesi
- `resultType`, petunjuk cache peribadi, pengepala HTTP wajib dan `-32022` ralat.
- Host/semakan Origin, penghuraian Bearer, penolakan token dan HTTP `403` peningkatan skop.
- Pertukaran kod kebenaran S256 dengan RFC 8707 `resource` dan kelayakan yang dikunci mengikut penerbit
  menggunakan klien SDK rasmi. Persekitaran ujian mensimulasikan persetujuan pengguna;
  ini bukan ujian log masuk interaktif melalui pelayar atau log masuk dengan penyedia sebenar.
- Semakan RFC 9207 sebelum pertukaran kod, termasuk kehadiran `iss` tanpa
  pengiklanan dan ketiadaan `iss` apabila sokongan diiklankan.
- Pendaftaran baharu selepas memilih pelayan kebenaran yang berbeza.

Fixture ini tidak mengambil URL CIMD awam atau melaksanakan pelayan kebenaran untuk produksi
Pengehosan dokumen HTTPS awam dan persetujuan penyedia anda,
pengesahan CIMD, dasar token muat semula dan konfigurasi papan pemuka masih memerlukan
pengesahan manual.

### Penyepaduan Inspector

Tetapkan `INSPECTOR_CLI` kepada laluan mutlak titik masuk CLI Inspector yang dipasang atau dibina daripada sumber
versi 2.18.0, kemudian jalankan:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Ini memulakan perkhidmatan loopback terpencil, menjalankan Inspector sebenar dengan
`--transport http --protocol-era modern --connect-timeout 15000`, menyenaraikan
alat, memanggil kedua-dua alat dengan JWT ujian yang disahkan, dan menghentikan semuanya.
Ia tidak menggunakan keadaan OAuth tersimpan anda.

## Konfigurasikan Pelayan Kebenaran

Nama kawalan tepat berbeza mengikut penyedia. Konfigurasikan kebolehan ini:

1. Buat API atau pelayan sumber yang pengecamnya sepadan tepat dengan MCP anda
   URL, termasuk `/mcp`, contohnya `http://127.0.0.1:3001/mcp`.
2. Gunakan token akses RS256 dan sertakan tuntutan `client_id` atau `azp` .
3. Tambahkan `tool:greet` kebenaran atau skop.
4. Dayakan aliran kod kebenaran dengan PKCE S256 untuk klien natif awam.
5. Dayakan Dokumen Metadata ID Klien.
6. Untuk perbandingan sahaja, dayakan Pendaftaran Klien Dinamik.
7. Pastikan metadata pelayan kebenaran mengiklankan:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` apabila DCR didayakan
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` apabila respons
     menyertakan RFC 9207 `iss`

### Contoh Auth0

Untuk Auth0, dayakan Pendaftaran Dokumen Metadata ID Klien, Pendaftaran Aplikasi Dinamik OIDC,
dan keserasian Parameter Sumber. Cipta API yang pengenalnya adalah URL MCP tepat dan tambah
kebenaran `tool:greet`.
Benarkan pengguna ujian dan klien pihak ketiga untuk memohon kebenaran itu.

Papan pemuka penyedia dan ketersediaan ciri berubah dari masa ke masa. Semak
dokumentasi penyedia sebelum menggunakan tetapan ini di luar makmal ini.

## Konfigurasikan Contoh

Cipta `.env` dari contoh:

```powershell
Copy-Item .env.example .env
```

Pada cangkang yang serasi bash:

```bash
cp .env.example .env
```

Tetapkan nilai ini:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Butiran penting:

- `AUTHORIZATION_SERVER_ISSUER` mesti tepat padan dengan `issuer` dalam metadata pelayan
  kebenaran yang ditemui, termasuk sebarang slash hujung.
- `MCP_SERVER_URL` mesti padan dengan penonton token akses.
- `CLIENT_METADATA_URL` mesti menggunakan HTTPS, mengandungi laluan bukan akar, dan merupakan
  URL awam yang menyajikan laluan metadata. String pertanyaan dan fragmen
  ditolak supaya laluan dan `client_id` kekal sama.
- `OAUTH_REDIRECT_URIS` ialah senarai benarkan yang dipisahkan koma. Lalai adalah loopback
  balik panggilan MCP Inspector.
- `DCR_CLIENT_ID_PREFIX` adalah pilihan dan khusus penyedia. Biarkan kosong apabila
  penyedia anda tiada awalan DCR yang boleh dipercayai.

## Terbitkan Dokumen CIMD

Mulakan terowong yang memajukan asal HTTPS awamnya ke `127.0.0.1:3001`.
Tetapkan `CLIENT_METADATA_URL` ke asal itu tambah `/client-metadata.json`, kemudian jalankan:

```bash
npm run build
npm start
```

Sahkan kedua-dua dokumen penemuan:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Titik akhir kesihatan mengembalikan `{"status":"ok"}`; titik akhir metadata mengembalikan
JSON. Semak `client_id` dalam metadata klien dan pengecam sumber
dalam metadata sumber terlindung berbanding dengan URL yang anda konfigurasikan.

`client_id` yang dikembalikan oleh URL metadata HTTPS awam mesti sama tepat dengan URL itu.
Pelayan kebenaran mesti memvalidasi dokumen dan URI redirect sebelum mengeluarkan token.

> [!NOTE]
> Contoh ini menghoskan dokumen klien dan pelayan sumber MCP dalam satu proses
> untuk mengekalkan makmal kecil. Dalam produksi, klien MCP memiliki dan menghoskan dokumen CIMD
> nya secara berasingan daripada pelayan sumber.

## Bandingkan CIMD dan DCR

Mulakan MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Gunakan Streamable HTTP dan sambungkan ke `http://127.0.0.1:3001/mcp`.
Gunakan Inspector 2.18.0 dalam **moden** mod protokol; jangan pilih automatik
sebagai sandaran legasi. Jika registri belum menerbitkan 2.18.0, gunakan
[sumber keluaran rasmi](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
dan bukannya menggantikannya dengan Inspector yang lebih lama.

### CIMD (Pilihan Utama)

1. Masukkan nilai awam `CLIENT_METADATA_URL` sebagai ID Klien OAuth.
2. Minta `tool:greet` serta sebarang skop identiti yang diperlukan oleh penyedia anda.
3. Lengkapkan log masuk dan persetujuan.
4. Panggil `registration-info`. Ia melaporkan `mechanism: "cimd"`.
5. Panggil `greet` dengan `{"name":"Ada"}`. Dengan `tool:greet`, hasil teksnya ialah
   `Hello, Ada.` Tanpa skop itu, pelayan akan mencabar permintaan tersebut.

### DCR (Keserasian Fallback)

1. Kosongkan keadaan OAuth yang disimpan oleh Inspector.
2. Biarkan ID Klien OAuth kosong supaya Inspector boleh menggunakan
   `registration_endpoint` yang diiklankan.
3. Selesaikan log masuk dan persetujuan.
4. Panggil `registration-info`.
5. Jika `DCR_CLIENT_ID_PREFIX` sepadan dengan ID yang dihasilkan oleh pembekal,
   alat ini melaporkan `mechanism: "dcr"`; jika tidak, ia dengan betul
   melaporkan `opaque-client-id`.

Anda juga boleh menunjukkan permintaan pendaftaran secara langsung:

```bash
npm run build
npm run register:dcr
```

Pembantu mencetak ID klien yang dikembalikan tetapi tidak pernah mencetak rahsia klien.
Anggap sebarang rahsia yang dikembalikan sebagai sensitif dan simpan dalam stor rahsia yang betul.

## Penyelesaian masalah

- **Pemboleh ubah persekitaran tiada:** Semak `.env` terhadap `.env.example` dan
  mulakan semula pelayan. Jangan kongsi token atau rahsia semasa meminta bantuan.
- **Ketidakpadanan penerbit atau audiens:** Bandingkan penerbit yang dikonfigurasikan dengan tepat,
  termasuk garis miring di hujung, dengan metadata penyedia. Audiens token
  mesti sepadan `MCP_SERVER_URL`, termasuk `/mcp`.
- **Skop tidak mencukupi:** Minta `tool:greet` daripada penyedia dan dapatkan
  token baharu sebelum membuat panggilan `greet`.
- **CIMD tidak diambil:** Sahkan bahawa URL metadata HTTPS awam ialah
  boleh dicapai oleh penyedia dan sepadan tepat dengan nilai yang dipulangkan `client_id`.
  Sokongan penyedia dan tetapan persetujuan berbeza-beza.
- **Pakej Inspector tidak tersedia:** Gunakan keluaran kod sumber rasmi yang dipautkan
  di atas; suite ujian setempat tidak memerlukan Inspector.

Hentikan pelayan dengan Ctrl+C dan hentikan terowong pembangunan apabila selesai.

## Alat

| Alat | Skop Diperlukan | Tujuan |
| --- | --- | --- |
| `registration-info` | Klien yang disahkan | Melaporkan jenis ID klien |
| `greet` | `tool:greet` | Menunjukkan kebenaran per alat |

## Nota Keselamatan

- Sahkan tandatangan JWT melalui endpoint JWKS pelayan kebenaran.
- Wajibkan padanan tepat bagi penerbit dan audien.
- Wajibkan tuntutan tamat tempoh dan ID klien.
- Jangan sekali-kali terima token yang dikeluarkan untuk sumber yang berbeza.
- Jangan sekali-kali hantar token MCP kepada API hiliran.
- Pastikan kelayakan DCR terikat pada penerbit yang menciptanya.
- Ikat token dan pendaftaran pada penerbit; daftar semula apabila menukar
  pelayan kebenaran. Sebelum menukar kod, bandingkan nilai
  `iss` dengan tepat dengan penerbit yang direkodkan sebelum pengalihan hala, walaupun ia tidak
  diiklankan. Tolak ketiadaan `iss` apabila metadata mengiklankan sokongan.
- Sahkan URI pengalihan CIMD dengan padanan tepat.
- Gunakan kawalan SSRF apabila pelayan kebenaran mengambil URL CIMD.
- Kuatkuasakan dasar alamat yang diselesaikan dan pengalihan untuk OAuth/pengambilan CIMD, dengan had
  saiz respons/masa tamat, serta egress rangkaian yang terhad. Makmal setempat ini menyemak
  skema endpoint yang dikonfigurasikan dan identiti penerbit, bukan dasar SSRF serba guna
  untuk metadata awam sewenang-wenangnya.
- Gunakan HTTPS untuk endpoint kebenaran dan metadata di luar loopback
  untuk pembangunan.
- Jangan membuat andaian bahawa DCR digunakan berdasarkan ID klien legap melainkan pembekal mendokumenkan
  konvensyen pengecam yang boleh dipercayai.

## Tingkah laku wayar semasa

Setiap permintaan membawa versi protokol terpelihara, maklumat klien dan keupayaan
dalam `_meta`. HTTP juga memerlukan `MCP-Protocol-Version`, `Mcp-Method`,
serta `Mcp-Name` untuk `tools/call`. SDK menyediakan dan mengesahkan medan ini.
Gunakan `server/discover`bukan `initialize`; GET dan DELETE memulangkan `405`.
Pelayan mengesahkan `Host` dan jika ada `Origin`, mengesahkan setiap JWT, dan
mencabar `greet` dengan `403 insufficient_scope` sebelum pemanggilan apabila perlu.
`registration-info` masih berfungsi dengan token yang telah disahkan tetapi tidak mempunyai `tool:greet`.

SDK mengeluarkan `resultType: "complete"` dan menetapkan hasil penemuan yang boleh dicache/senarai
kepada `ttlMs: 0`, `cacheScope: "private"`. Contoh ini mengiklankan alat
sahaja: tiada sumber, gesaan, langganan atau interaksi MRTR dilaksanakan.
Untuk MRTR, mengenai pemegang keadaan eksplisit, pengasingan sistem fail dan pengelogan setiap permintaan
untuk panduan, lihat [senarai semak modul](../../README.md#secure-the-current-request-model).

### Nota legasi

[Roots, Sampling, Logging dan DCR telah ditandai usang, bukan dibuang](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Pembantu DCR pilihan membandingkan mekanisme pendaftaran; ia tidak mengaktifkan
penyajian protokol MCP legasi. Utamakan CIMD atau prapendaftaran untuk klien baharu.

## Rujukan

- [Spesifikasi kebenaran MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Pendaftaran klien MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [Amalan keselamatan terbaik MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Panduan kebenaran SDK MCP TypeScript v2](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [Pendaftaran Klien Dinamik OAuth (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [Draf Dokumen Metadata ID Klien OAuth](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Penghargaan

Pendekatan pengajaran berdampingan diilhamkan oleh
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Ini
sampel adalah pelaksanaan asli, neutral pembekal yang dibina dengan SDK MCP
TypeScript rasmi v2 untuk kurikulum ini.

## Perkara yang anda pelajari

Pelayan setempat mengesahkan token pada setiap permintaan dan memerlukan `tool:greet`
untuk `greet`. CIMD dan DCR ialah cara untuk mengenal pasti atau mendaftarkan klien; kedua-duanya tidak
menggantikan pengesahan token atau kebenaran oleh pelayan sumber.

## Teruskan perjalanan anda

**Sebelumnya:** [Pelajaran keselamatan](../../README.md) dan
[Pelajaran OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Seterusnya:** [Keselamatan Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->