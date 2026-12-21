# Contoh otorisasi CIMD

Pelajaran ini ditujukan untuk [Spesifikasi MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Lab lanjutan opsional. Perkiraan waktu:** 60–120 menit, tidak termasuk penyiapan,
unduhan, konfigurasi penyedia, dan penyediaan cloud. Selesaikan
[pelajaran keamanan](../../README.md), [autentikasi sederhana](../../../03-GettingStarted/11-simple-auth/README.md),
dan [pelajaran OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) terlebih dahulu.
Lab ini memerlukan penyedia otorisasi eksternal yang kompatibel dan endpoint publik
HTTPS; pengujian lokal tidak memerlukannya.
Istilah [lanjutan](../../README.md#terms-for-the-advanced-references)
menjelaskan JWT, PKCE, dan konsep otorisasi terkait.

Contoh TypeScript ini membandingkan dua cara klien OAuth dapat memperoleh identitas
sebelum mengakses server MCP yang dilindungi:

- **Client ID Metadata Documents (CIMD)** menggunakan URL HTTPS yang stabil sebagai
  `client_id`. Ini adalah mekanisme yang disukai untuk klien dan server otorisasi
  yang tidak memiliki hubungan sebelumnya.
- **Dynamic Client Registration (DCR)** meminta server otorisasi untuk menghasilkan
  client ID yang tidak dapat dibaca saat runtime. MCP `2026-07-28` mempertahankan DCR hanya demi
  kompatibilitas mundur.

Contoh ini menggunakan MCP TypeScript SDK v2 yang stabil dan model
MCP `2026-07-28` permintaan tanpa status. Contoh ini dirancang untuk server/OpenID
Connect authorization eksternal seperti Auth0. Server MCP adalah server
resource: server ini memvalidasi token akses, tetapi tidak mengautentikasi pengguna atau menerbitkan
token.

**Sasaran:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
server TypeScript/klien/inti **2.4.0**, adapter Node **2.1.2**, dan Express
adapter **2.0.2**. Server menolak lalu lintas lama; klien pengujian mengunci
revisi alih-alih mengaktifkan fallback otomatis untuk sistem lama. Ikuti
[persyaratan otorisasi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
dan [praktik terbaik keamanan](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Tujuan Pembelajaran

Dengan menyelesaikan contoh ini, Anda akan dapat:

- Menjelaskan mengapa CIMD lebih disukai daripada DCR untuk klien MCP baru.
- Menerbitkan dokumen CIMD yang valid untuk klien asli publik.
- Mengonfigurasi server sumber daya MCP untuk penemuan OAuth dan validasi JWT.
- Mencoba CIMD dan DCR dengan server MCP dan server otorisasi yang sama.
- Menerapkan cakupan OAuth di dalam alat MCP.
- Mengidentifikasi tanggung jawab yang dimiliki oleh klien, server sumber daya, dan
  server otorisasi.

## Arsitektur

```mermaid
flowchart LR
    Client[Inspektur atau klien MCP]
    CIMD[Dokumen metadata klien HTTPS]
    AS[Server otorisasi OAuth]
    MCP[Server sumber daya MCP]

    Client -->|CIMD: URL client_id| AS
    AS -->|ambil dan validasi| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|token akses| Client
    Client -->|Token Bearer dan permintaan MCP| MCP
    MCP -->|temukan kunci dan validasi token| AS
```

Server otorisasi memilih dan memvalidasi mekanisme pendaftaran.
Server MCP hanya melihat hasil yang telah diverifikasi `client_id` klaim. URL HTTPS
yang memiliki path berbentuk pengenal CIMD; ini tidak membuktikan bahwa penyedia
telah memvalidasi dokumen metadata. ID opak tidak cukup untuk membuktikan DCR karena sebuah
klien yang telah terdaftar sebelumnya juga dapat menggunakan ID opak; pengaturan opsional
`DCR_CLIENT_ID_PREFIX` memberikan petunjuk demo khusus penyedia.

## Prioritas Pendaftaran

Klien MCP yang mendukung semua mekanisme harus menggunakan urutan ini:

1. Gunakan informasi klien pra-registrasi jika sudah tersedia.
2. Gunakan CIMD saat server otorisasi mengiklankan
   `client_id_metadata_document_supported: true`.
3. Gunakan DCR hanya sebagai cadangan jika server mengiklankan
   `registration_endpoint`.
4. Minta pengguna informasi klien pra-registrasi jika tidak ada yang di atas yang
   tersedia.

## Tata Letak Proyek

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

- Node.js **26.14.0 LTS** atau yang lebih baru. Skrip menggunakan `--env-file` dan `--import`.
- Sebuah server otorisasi OAuth 2.1/OpenID Connect yang mendukung:
  - Alur kode otorisasi dengan PKCE S256.
  - OAuth Protected Resource Metadata dan Resource Indicators.
  - Token akses JWT dan endpoint JWKS.
  - CIMD, ditambah DCR jika Anda ingin membandingkan mekanisme fallback lama.
- MCP Inspector **2.18.0** atau klien MCP lain yang secara eksplisit modern `2026-07-28` klien.
- URL HTTPS publik untuk dokumen CIMD. Tunnel pengembangan cocok
  untuk lab; gunakan domain yang stabil di lingkungan produksi.

## Instalasi dan Pengujian

Dari root repositori, masuk ke direktori sampel:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

Di PowerShell, gunakan `cd 02-Security\samples\cimd-dcr-auth` sebagai gantinya. Kemudian jalankan:

```bash
npm ci
npm run build
npm test
```

Pengujian menggunakan kunci penandatanganan lokal sementara, penerbit pengujian loopback, dan
aplikasi HTTP serta verifier JWT yang sama dengan yang digunakan oleh `npm start`. Pengujian ini tidak memerlukan
akun server otorisasi. Eksekusi yang berhasil berakhir tanpa pengujian yang gagal.
Pengujian mencakup:

- Bentuk dokumen CIMD dan batasan URL.
- Klasifikasi jujur atas URL dan ID klien buram.
- Penanganan permintaan dan respons DCR.
- Penolakan endpoint DCR non-loopback yang tidak aman.
- Validasi tanda tangan, penerbit, audiens, masa berlaku, ID klien, dan cakupan JWT.
- Penemuan dan kedua alat melalui HTTP sungguhan, tanpa handshake atau header sesi.
- `resultType`, petunjuk cache privat, header HTTP wajib, dan `-32022` kesalahan.
- Host/Origin, pemeriksaan, penguraian Bearer, penolakan token, dan HTTP `403` peningkatan cakupan.
- Pertukaran kode otorisasi S256 dengan RFC 8707 `resource` dan yang dikunci berdasarkan penerbit
  kredensial menggunakan klien SDK resmi. Fixture menyimulasikan persetujuan pengguna;
  ini bukan pengujian login interaktif melalui browser atau login ke penyedia sungguhan.
- Pemeriksaan RFC 9207 sebelum pertukaran kode, termasuk keberadaan `iss` tanpa
  pengumuman dan ketiadaan `iss` saat dukungan diumumkan.
- Pendaftaran baru setelah memilih server otorisasi yang berbeda.

Fixture ini tidak mengambil URL CIMD publik atau mengimplementasikan versi produksi dari server
otorisasi. Hosting dokumen publik melalui HTTPS dan persetujuan dari penyedia Anda,
validasi CIMD, kebijakan token penyegaran, dan konfigurasi dasbor tetap perlu
diverifikasi secara manual.

### Integrasi inspektur

Atur `INSPECTOR_CLI` ke jalur absolut menuju titik masuk CLI Inspector
2.18.0 yang telah diinstal atau dibangun dari kode sumber, lalu jalankan:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Ini memulai layanan loopback terisolasi, menjalankan Inspector yang sebenarnya dengan
`--transport http --protocol-era modern --connect-timeout 15000`, mencantumkan
alat, memanggil kedua alat dengan JWT pengujian yang telah diverifikasi, lalu menghentikan semuanya.
Ini tidak menggunakan status OAuth tersimpan Anda.

## Konfigurasi Server Otorisasi

Nama kontrol tepat bervariasi menurut penyedia. Konfigurasikan kemampuan ini:

1. Buat server API atau server sumber daya yang pengidentifikasinya sama persis dengan MCP
   URL, termasuk `/mcp`, misalnya `http://127.0.0.1:3001/mcp`.
2. Gunakan token akses RS256 dan sertakan `client_id` atau `azp` sebagai klaim.
3. Tambahkan `tool:greet` sebagai izin atau cakupan.
4. Aktifkan alur kode otorisasi dengan S256 PKCE untuk klien native publik.
5. Aktifkan Client ID Metadata Documents.
6. Hanya untuk perbandingan, aktifkan Dynamic Client Registration.
7. Pastikan metadata server otorisasi mengiklankan:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` saat DCR diaktifkan
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` saat respons
     menyertakan RFC 9207 `iss`

### Contoh Auth0

Untuk Auth0, aktifkan Pendaftaran Dokumen Metadata ID Klien, Pendaftaran Aplikasi Dinamis OIDC,
dan kompatibilitas Parameter Sumber Daya. Buat API dengan pengenal URL MCP yang persis sama
dan tambahkan izin `tool:greet`.
Izinkan pengguna uji dan klien pihak ketiga untuk meminta izin itu.

Dasbor penyedia dan ketersediaan fitur berubah seiring waktu. Periksa dokumentasi
penyedia sebelum menggunakan pengaturan ini di luar lab ini.

## Konfigurasi Sampel

Buat `.env` dari contoh:

```powershell
Copy-Item .env.example .env
```

Di shell yang kompatibel bash:

```bash
cp .env.example .env
```

Tetapkan nilai berikut:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Detail penting:

- `AUTHORIZATION_SERVER_ISSUER` harus persis sama dengan `issuer` dalam metadata
  server otorisasi yang ditemukan, termasuk tanda slash akhir jika ada.
- `MCP_SERVER_URL` harus cocok dengan audiens token akses.
- `CLIENT_METADATA_URL` harus menggunakan HTTPS, mengandung jalur yang bukan root, dan
  merupakan URL publik yang menyajikan rute metadata. String kueri dan fragmen tidak
  diterima sehingga rute dan `client_id` tetap identik.
- `OAUTH_REDIRECT_URIS` adalah daftar izinkan yang dipisahkan koma. Defaultnya adalah
  callback loopback Inspektur MCP.
- `DCR_CLIENT_ID_PREFIX` bersifat opsional dan spesifik penyedia. Biarkan kosong jika
  penyedia Anda tidak memiliki prefix DCR yang dapat diandalkan.

## Publikasikan Dokumen CIMD

Mulai tunnel yang meneruskan origin HTTPS publiknya ke `127.0.0.1:3001`.
Tetapkan `CLIENT_METADATA_URL` ke origin tersebut ditambah `/client-metadata.json`, lalu jalankan:

```bash
npm run build
npm start
```

Verifikasi kedua dokumen penemuan:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Endpoint kesehatan mengembalikan `{"status":"ok"}`; endpoint metadata mengembalikan
JSON. Periksa `client_id` di metadata klien dan pengenal sumber daya
di metadata sumber daya yang dilindungi terhadap URL yang dikonfigurasi.

`client_id` yang dikembalikan oleh URL metadata HTTPS publik harus identik byte-per-byte
dengan URL itu. Server otorisasi harus memvalidasi dokumen dan
URI pengalihan sebelum mengeluarkan token.

> [!NOTE]
> Sampel menghosting dokumen klien dan server sumber daya MCP dalam satu proses
> untuk menjaga lab tetap kecil. Dalam produksi, klien MCP memiliki dan menghosting
> dokumen CIMD-nya secara terpisah dari server sumber daya.

## Bandingkan CIMD dan DCR

Mulai Inspektur MCP:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Gunakan Streamable HTTP dan sambungkan ke `http://127.0.0.1:3001/mcp`.
Gunakan Inspector 2.18.0 dalam **modern** mode protokol; jangan pilih fallback otomatis
versi lama. Jika registry belum menerbitkan 2.18.0, gunakan
[sumber rilis resmi](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
alih-alih menggantinya dengan Inspector versi yang lebih lama.

### CIMD (Diutamakan)

1. Masukkan nilai publik `CLIENT_METADATA_URL` sebagai ID Klien OAuth.
2. Minta `tool:greet` serta cakupan identitas apa pun yang diperlukan oleh penyedia Anda.
3. Selesaikan proses masuk dan persetujuan.
4. Panggil `registration-info`. Ini melaporkan `mechanism: "cimd"`.
5. Panggil `greet` dengan `{"name":"Ada"}`. Dengan `tool:greet`, hasil teksnya adalah
   `Hello, Ada.` Tanpa cakupan tersebut, server akan mengirim tantangan untuk permintaan tersebut.

### DCR (Fallback Kompatibilitas)

1. Bersihkan status OAuth tersimpan di Inspector.
2. Biarkan OAuth Client ID kosong agar Inspector dapat menggunakan
   `registration_endpoint` yang diiklankan.
3. Selesaikan masuk dan persetujuan.
4. Panggil `registration-info`.
5. Jika `DCR_CLIENT_ID_PREFIX` cocok dengan ID yang dibuat oleh penyedia, alat
   melaporkan `mechanism: "dcr"`; jika tidak, alat melaporkan dengan benar
   `opaque-client-id`.

Anda juga dapat mendemonstrasikan permintaan pendaftaran secara langsung:

```bash
npm run build
npm run register:dcr
```

Pembantu mencetak ID klien yang dikembalikan tetapi tidak pernah mencetak rahasia klien.
Perlakukan rahasia yang dikembalikan sebagai informasi sensitif dan simpan di tempat penyimpanan rahasia yang tepat.

## Pemecahan Masalah

- **Variabel lingkungan tidak ditemukan:** Periksa `.env` terhadap `.env.example` dan
  lalu mulai ulang server. Jangan membagikan token atau rahasia saat meminta bantuan.
- **Issuer atau audience tidak cocok:** Bandingkan issuer yang dikonfigurasi secara persis,
  termasuk garis miring di akhir, dengan metadata penyedia. Audience token
  harus cocok `MCP_SERVER_URL`, termasuk `/mcp`.
- **Cakupan tidak memadai:** Minta `tool:greet` dari penyedia dan dapatkan
  token baru sebelum memanggil `greet`.
- **CIMD tidak diambil:** Pastikan URL metadata HTTPS publik
  dapat dijangkau oleh penyedia dan sama persis dengan yang dikembalikannya `client_id`.
  Dukungan penyedia dan pengaturan persetujuan bervariasi.
- **Paket Inspector tidak tersedia:** Gunakan rilis sumber resmi yang ditautkan
  di atas; rangkaian pengujian lokal tidak memerlukan Inspector.

Hentikan server dengan Ctrl+C dan hentikan tunnel pengembangan setelah selesai.

## Alat

| Alat | Cakupan yang diperlukan | Tujuan |
| --- | --- | --- |
| `registration-info` | Klien terverifikasi | Melaporkan jenis ID klien |
| `greet` | `tool:greet` | Menunjukkan otorisasi per alat |

## Catatan Keamanan

- Validasi tanda tangan JWT melalui endpoint JWKS server otorisasi.
- Wajibkan kecocokan persis untuk penerbit dan audiens.
- Wajibkan klaim kedaluwarsa dan ID klien.
- Jangan pernah menerima token yang diterbitkan untuk sumber daya lain.
- Jangan pernah meneruskan token MCP ke API hilir.
- Pastikan kredensial DCR tetap terikat pada penerbit yang membuatnya.
- Kelompokkan token dan pendaftaran berdasarkan penerbit; daftarkan ulang saat mengganti
  server otorisasi. Sebelum menukar kode, bandingkan setiap nilai yang ada
  `iss` secara persis dengan penerbit yang dicatat sebelum pengalihan, meskipun nilai itu tidak
  diiklankan. Tolak nilai yang tidak ada `iss` ketika metadata mengiklankan dukungan.
- Validasi URI pengalihan CIMD dengan pencocokan persis.
- Terapkan kontrol SSRF saat server otorisasi mengambil URL CIMD.
- Terapkan kebijakan alamat hasil resolusi dan pengalihan untuk OAuth/pengambilan CIMD, dengan batas
  ukuran respons/dan batas waktu, serta pembatasan lalu lintas jaringan keluar. Lab lokal ini memeriksa
  skema endpoint yang dikonfigurasi dan identitas penerbit, bukan kebijakan SSRF serbaguna
  untuk metadata publik sembarang.
- Gunakan HTTPS untuk endpoint otorisasi dan metadata di luar lingkungan pengembangan
  loopback.
- Jangan menyimpulkan bahwa DCR digunakan hanya dari ID klien yang tidak transparan, kecuali penyedia mendokumentasikan
  konvensi pengenal yang andal.

## Perilaku kabel saat ini

Setiap permintaan membawa versi protokol yang dicadangkan, info klien, dan kapabilitas
di `_meta`. HTTP juga memerlukan `MCP-Protocol-Version`, `Mcp-Method`,
serta `Mcp-Name` untuk `tools/call`. SDK menyediakan dan memvalidasi kolom-kolom ini.
Gunakan `server/discover`bukan `initialize`; GET dan DELETE mengembalikan `405`.
Server memvalidasi `Host` serta keberadaan `Origin`, memverifikasi setiap JWT, dan
menantang `greet` dengan `403 insufficient_scope` sebelum pemanggilan jika diperlukan.
`registration-info` tetap berfungsi dengan token terverifikasi yang tidak memiliki `tool:greet`.

SDK menghasilkan `resultType: "complete"` dan secara default menetapkan penemuan yang dapat di-cache/list
hasil menjadi `ttlMs: 0`, `cacheScope: "private"`. Contoh ini hanya mengiklankan tools
saja: resource, prompt, langganan, atau interaksi MRTR tidak diimplementasikan.
Untuk MRTR, pengelolaan state eksplisit, isolasi sistem file, dan pencatatan per permintaan
panduan, lihat [daftar periksa modul](../../README.md#secure-the-current-request-model).

### Catatan lama

[Roots, Sampling, Logging, dan DCR sudah tidak digunakan lagi (deprecated), bukan dihapus](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Helper DCR opsional membandingkan mekanisme pendaftaran; helper ini tidak mengaktifkan
layanan protokol MCP lama. Untuk klien baru, utamakan CIMD atau prapendaftaran.

## Referensi

- [Spesifikasi otorisasi MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Pendaftaran klien MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [Praktik keamanan terbaik MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Panduan otorisasi SDK TypeScript MCP v2](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [Pendaftaran Klien Dinamis OAuth (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [Draf Dokumen Metadata Client ID OAuth](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Pengakuan

Pendekatan pengajaran berdampingan ini terinspirasi oleh
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Ini
adalah contoh implementasi netral penyedia yang asli yang dibangun dengan MCP
SDK TypeScript resmi v2 untuk kurikulum ini.

## Yang telah Anda pelajari

Server lokal memvalidasi token pada setiap permintaan dan memerlukan `tool:greet`
untuk `greet`. CIMD dan DCR adalah cara untuk mengidentifikasi atau mendaftarkan klien; keduanya tidak
menggantikan validasi token atau otorisasi oleh server sumber daya.

## Lanjutkan perjalanan Anda

**Sebelumnya:** [Pelajaran keamanan](../../README.md) dan
[Pelajaran OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Selanjutnya:** [Keamanan Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->