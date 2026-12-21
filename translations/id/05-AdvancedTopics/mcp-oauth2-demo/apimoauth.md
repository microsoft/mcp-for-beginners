# Rencanakan penerapan MCP yang dilindungi OAuth dengan Azure

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps menghosting kontainer; Azure API Management (APIM) adalah
gateway di depan endpoint MCP-nya.

**Tahap 5 · Lanjutan · Perkiraan 60–120 menit**, tidak termasuk penyiapan, unduhan,
dan penyediaan cloud. Selesaikan terlebih dahulu [keamanan Modul 02](../../02-Security/README.md),
pelajaran [OAuth lokal](README.md), dan [Modul 09](../../09-CaseStudy/README.md).
APIM adalah gateway yang dapat mengautentikasi dan merutekan permintaan sebelum mencapai
backend Anda; APIM tidak menggantikan pemeriksaan otorisasi backend.
Berbagi sumber daya lintas origin (CORS) mengontrol origin browser mana yang dapat membaca
respons; ini bukan pengganti otorisasi.
OpenID Connect (OIDC) adalah lapisan identitas yang dibangun di atas OAuth.

> [!IMPORTANT]
> Lampiran ini adalah daftar periksa desain deployment, bukan deployment Azure yang telah diuji
> resep deployment. Demo lokal yang tidak diubah belum
> siap menerima trafik masuk publik. Tidak ada Container App, kebijakan APIM, penyedia identitas eksternal
> atau kredensial cloud yang diuji dalam pengujian lokal.

## Yang akan Anda pelajari

- Identifikasi resource MCP publik dan penerbit server otorisasi.
- Jelaskan pemeriksaan yang diperlukan di gateway dan backend.
- Rencanakan pengujian penerimaan sebelum menyatakan deployment siap produksi.

## Versi target dan sumber yang telah diuji

| Komponen | Target |
|---|---|
| Spesifikasi MCP | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Lihat [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js for Inspector | 26.14.0 |

Mulailah dengan [penyiapan lokal dan petunjuk Inspector](README.md). Implementasi yang sebenarnya
alih-alih contoh konfigurasi kedua, adalah acuannya:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) mendaftarkan
  alat sapaan dan daftar izin Host loopback/daftar izin Origin
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  memisahkan filter server otorisasi dan server sumber daya, memublikasikan
  metadata sumber daya terlindungi, serta memvalidasi penerbit, audiens sumber daya, dan cakupan.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) mendefinisikan
  penerbit, sumber daya, dan port lokal.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  menguji penerbitan token lokal, metadata, panggilan MCP terautentikasi, dan
  kasus penolakan transport.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  memeriksa konfigurasi klien serta menolak penerbit dan audiens JWT yang keliru.

Pengujian tersebut tidak membuktikan bahwa gateway mempertahankan perilaku yang sama.
Latihan ini tidak menyediakan kebijakan APIM yang dapat diterapkan.

## Pilih sumber daya publik dan penerbit

Penerbit **penerbit** mengidentifikasi server otorisasi yang menandatangani token.
Audiens **sumber daya** mengidentifikasi API yang dapat diakses oleh token. ID klien
mengidentifikasi aplikasi pemanggil; ini bukan audiens sumber daya MCP.

Sebagai contoh, berikut ini adalah placeholder desain, bukan endpoint yang diterapkan:

| Pengaturan | Contoh | Kesepakatan yang diperlukan |
|---|---|---|
| Sumber daya MCP publik | `https://mcp.example.com/mcp` | Klien `resource` parameter, audiens JWT, pemeriksaan audiens APIM, dan pemeriksaan audiens backend |
| Penerbit server otorisasi | `https://login.example.com/tenant` | Metadata penyedia, penerbit JWT, kepercayaan APIM, dan kepercayaan backend |
| Izin yang diperlukan | `mcp.access` | Izin token dan kedua gateway/aturan otorisasi backend |
| Metadata sumber daya yang dilindungi | URL HTTPS publik yang diumumkan oleh tantangan MCP | Metadata `resource` merupakan sumber daya MCP publik; `authorization_servers` menyebutkan penerbit tepercaya |

Gunakan URI resource MCP publik sebagai audiens, meskipun APIM menjangkau nama host backend privat yang
berbeda. Jaga agar nilai-nilai ini tetap konsisten, alih-alih
melonggarkan validasi agar menerima ID klien atau token API lain yang tidak terkait.

Contoh ini menggunakan grant kredensial klien lokal, registri klien dalam memori
dan kunci penandatanganan yang dibuat saat startup. Mengubah `DEMO_OAUTH_ISSUER` atau
`DEMO_OAUTH_RESOURCE` mengubah alamat demo; contoh ini tidak terintegrasi dengan layanan eksternal berupa
penyedia identitas, menyimpan kunci, atau mengonfigurasi kepercayaan produksi.

Untuk produksi, implementasikan dan validasi integrasi server otorisasi khusus
dengan rotasi kunci persisten dan pengelolaan kredensial sebelum
penerapan. Klien interaktif memerlukan alur kode otorisasi OAuth 2.1 dengan
PKCE, validasi issuer pada respons otorisasi, serta persyaratan pendaftaran klien terkini,
dengan mengutamakan CIMD dibandingkan DCR yang sudah usang. Demo machine-to-machine lokal
tidak mengimplementasikan alur interaktif tersebut. Ikuti
[persyaratan otorisasi MCP terkini](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Siapkan Batas Aplikasi Kontainer

Gunakan aplikasi kontainer mandiri untuk server Java kustom ini. Hosting kontainer
tidak otomatis menambahkan atau meningkatkan otorisasi MCP.

1. Bangun dan verifikasi proyek secara lokal menggunakan [README](README.md), lalu
   bangun [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) di lingkungan yang memiliki Docker. Eksekusi Container
   tidak tercakup dalam pengujian Maven lokal.
2. Rencanakan port target ingress sebesar **8081**, yang sesuai dengan contoh ini. Default-nya
   `SERVER_ADDRESS=127.0.0.1` tidak dapat dijangkau melalui penerusan port container.
   Pengikatan di dalam container dengan `SERVER_ADDRESS=0.0.0.0` diperlukan untuk
   ingress, tetapi tidak membuat aplikasi siap digunakan oleh publik.
3. Pertahankan validator header SDK. Ganti daftar izin yang hanya berlaku lokal dengan
   backend yang ditinjau dan ditetapkan secara eksplisit/nilai Host gateway serta Origin browser yang disetujui
   untuk topologi yang dipilih. Jangan menghapus validasi atau menggunakan wildcard tanpa batas agar perutean berfungsi. Percayai header yang diteruskan hanya dari
   gateway
   yang Anda kendalikan.
4. Utamakan backend privat yang dapat dijangkau APIM, atau batasi ingress backend ke
   jaringan gateway yang dimaksud. Jangan membuat Container App dapat dijangkau publik
   hanya untuk menyederhanakan konfigurasi gateway.
5. Wajibkan HTTPS di batas publik dan validasi sertifikat TLS backend.
   Simpan kredensial dalam secret terkelola atau Key Vault, bukan di layer image,
   perintah, atau file sumber.
6. Pastikan persistensi kunci dan integrasi penyedia ditangani sebelum menambahkan replika.
   kunci penandatanganan per proses pada demo yang tidak diubah bukanlah layanan identitas bersama
   dan berubah saat proses dimulai ulang.

Untuk pilihan hosting dan ingress yang didukung, lihat
[MCP di Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
dan [ingress Container Apps](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Konfigurasikan batas APIM

Gunakan APIM untuk melindungi dan merutekan endpoint HTTP MCP yang sudah ada. Jangan berasumsi
bahwa mengaktifkan fitur MCP terkelola akan memutakhirkan protokol backend.

**Validasi di kedua batas.** Konfigurasikan kebijakan validasi token yang sesuai
untuk memeriksa tanda tangan tepercaya, penerbit, masa berlaku, audiens MCP publik
dan izin yang diwajibkan sebelum merutekan permintaan alat. Sesuaikan dengan format klaim scope atau izin aplikasi yang sebenarnya dari penyedia.
Pertahankan validasi JWT backend dan izin tetap aktif
meskipun APIM memvalidasi permintaan yang sama.

APIM `validate-jwt` kebijakan dapat menggunakan penemuan OpenID Connect dari penyedia
dokumen untuk menemukan kunci penandatanganan. Gunakan metadata yang didukung oleh penyedia sebenarnya
dan konfigurasi rotasi kunci. Demo ini tidak mengaktifkan penemuan OIDC:
jangan berasumsi `/.well-known/openid-configuration` ada, dan jangan samakan
penemuan server otorisasi dengan metadata sumber daya terlindungi MCP.

**Pastikan discovery tetap dapat dijangkau.** Rutekan metadata sumber daya terlindungi tanpa
memerlukan token akses yang sedang berusaha diperoleh klien. Pertahankan 401
`WWW-Authenticate` tantangan beserta `resource_metadata` URL-nya. Tantangan
dan metadata harus memuat URL HTTPS publik yang dapat dijangkau, bukan alamat loopback atau alamat kontainer privat.
Jika APIM menolak permintaan sebelum permintaan itu mencapai
backend, 401 dari APIM sendiri harus menyertakan tantangan metadata yang sesuai.
Pertahankan discovery server otorisasi dan endpoint token di luar persyaratan token akses pada rute alat MCP
; endpoint token tetap memerlukan autentikasi klien dari
penyedianya.

Demo lokal gabungan membangun tantangan metadatanya dari penerbit lokalnya
karena kedua peran berbagi satu origin. Memisahkan server otorisasi
dari resource MCP mengharuskan logika tersebut diadaptasi dan diuji melalui
gateway; mengubah properti alamat saja tidak cukup.

**Pertahankan protokol.** Teruskan POST `/mcp`, serta isi JSON yang mencakup
per permintaan `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, serta
header negosiasi konten yang wajib. Pertahankan error JSON-RPC dan streaming
respons POST tanpa menggantinya dengan HTML login, menahan progres hingga
selesai, atau menerapkan batas waktu yang tidak sesuai. Jangan tambahkan jabat tangan saat startup,
header sesi atau transport GET yang dapat dilanjutkan. Jangan berbagi cache untuk hasil terautentikasi
MCP antar pemanggil.

**Jangan teruskan token yang tidak terkait.** Bearer yang sama dan terikat pada resource MCP
token dapat melewati APIM menuju backend MCP-nya sendiri, tempat token tersebut divalidasi kembali.
Itu adalah penerusan gateway untuk satu resource logis, bukan izin untuk menerima
token yang diterbitkan untuk API lain atau meneruskannya ke layanan downstream. Dapatkan
kredensial yang diotorisasi secara terpisah dan ditujukan dengan benar untuk panggilan downstream.
Jangan pernah menonaktifkan validasi backend atau mengganti pemeriksaan audience agar token
diterima.

Lihat [mengamankan akses MCP di APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
serta [referensi kebijakan validate-jwt](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Daftar periksa penerimaan deployment

Jalankan pemeriksaan ini terhadap gateway publik dan catat perintah yang benar-benar dijalankan
serta outputnya sebelum menyatakan bahwa deployment berfungsi:

- Token yang tidak ada menghasilkan 401 dengan metadata sumber daya terlindungi yang dapat diakses
  dalam tantangan; metadata mengidentifikasi sumber daya publik dan penerbit tepercaya.
- Penerbit, audiens, izin yang salah, token kedaluwarsa, dan tanda tangan tidak valid
  ditolak oleh APIM dan backend. Tidak ada rute alternatif yang melewati pemeriksaan.
- Klien protokol saat ini yang terotorisasi menemukan server, mencantumkan, dan memanggil
  `hello`, lalu menerima sapaan yang diharapkan melalui APIM.
- Respons mentah tetap menyertakan `resultType`; versi yang tidak didukung ditolak;
  Origin/perlindungan Host dan perilaku yang hanya mengizinkan POST tetap efektif.
- Streaming, jika digunakan, mempertahankan progres dan penyelesaian. Caching gateway,
  CORS, kebijakan kesalahan, dan batas waktu tidak mengubah kontrak MCP.
- Pengujian mulai ulang, rotasi kunci penandatanganan, dan replika mempertahankan perilaku
  otorisasi yang dimaksud tanpa mengekspos token di log.

Hasil Java lokal dan Inspector hanya berlaku untuk sampel lokal; hasil tersebut tidak
menetapkan perilaku deployment Azure. Verifikasikan sumber daya Azure, perutean, kebijakan,
kepercayaan penyedia, dan biaya deployment berdasarkan deployment yang Anda konfigurasi sendiri.

## Pemeriksaan dan langkah selanjutnya

Jika gateway memvalidasi token, bolehkah backend melewatkan pemeriksaan audiens dan
izin? Tidak. Terapkan dan verifikasi otorisasi di kedua batas.
Lampiran ini adalah latihan desain, bukan panduan penerapan. Kembali ke
[indeks topik lanjutan](../README.md) untuk memilih topik Tahap 5 lainnya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->