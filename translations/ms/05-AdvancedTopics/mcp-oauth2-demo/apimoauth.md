# Rancang pelaksanaan MCP yang dilindungi OAuth dengan Azure

Pelajaran ini ditujukan kepada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps menjadi hos kontena; Azure API Management (APIM) ialah
gerbang di hadapan titik akhir MCP-nya.

**Peringkat 5 · Lanjutan · Anggaran 60–120 minit**, tidak termasuk persediaan, muat turun,
dan penyediaan perkhidmatan awan. Lengkapkan dahulu [keselamatan Modul 02](../../02-Security/README.md),
satu [pelajaran OAuth tempatan](README.md), serta [Modul 09](../../09-CaseStudy/README.md).
APIM ialah gerbang yang boleh mengesahkan dan menghalakan permintaan sebelum permintaan itu sampai ke
sistem bahagian belakang anda; ia tidak menggantikan semakan kebenaran akses pada sistem bahagian belakang.
Perkongsian sumber rentas asal (CORS) mengawal asal pelayar yang boleh membaca
respons; ia bukan pengganti kebenaran akses.
OpenID Connect (OIDC) ialah lapisan identiti yang dibina berasaskan OAuth.

> [!IMPORTANT]
> Lampiran ini ialah senarai semak reka bentuk penyebaran, bukannya kaedah Azure yang telah diuji
> untuk penyebaran. Demo setempat yang tidak diubah suai belum
> bersedia untuk menerima trafik masuk awam. Tiada Container App, dasar APIM atau penyedia identiti luaran
> atau bukti kelayakan awan telah diuji dalam ujian setempat.

## Perkara yang akan anda pelajari

- Kenal pasti sumber MCP awam dan penerbit pelayan kebenaran.
- Huraikan pemeriksaan yang diperlukan di gerbang dan bahagian belakang.
- Rancang ujian penerimaan sebelum menganggap pelaksanaan sedia untuk pengeluaran.

## Versi sasaran dan sumber yang diuji

| Komponen | Sasaran |
|---|---|
| Spesifikasi MCP | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Lihat [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js for Inspector | 26.14.0 |

Mulakan dengan [persediaan setempat dan arahan Inspector](README.md). Pelaksanaan
sebenar, bukannya contoh konfigurasi kedua, ialah rujukan:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) mendaftarkan
  alat sapaan dan senarai dibenarkan Host loopback/senarai dibenarkan Origin.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  memisahkan penapis pelayan kebenaran dan pelayan sumber, menerbitkan
  metadata sumber terlindung, serta mengesahkan penerbit, khalayak sumber dan skop.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) mentakrifkan
  penerbit, sumber dan port setempat.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  menguji pengeluaran token setempat, metadata, panggilan MCP yang disahkan dan
  kes penolakan pengangkutan.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  memeriksa konfigurasi klien dan menolak penerbit serta khalayak JWT yang tidak betul.

Ujian tersebut tidak membuktikan bahawa gerbang mengekalkan tingkah laku yang sama.
Latihan ini tidak menyediakan dasar APIM yang sedia untuk dilaksanakan.

## Pilih sumber awam dan pengeluar

Pihak **penerbit** mengenal pasti pelayan kebenaran yang menandatangani token.
Nilai **audiens sumber** mengenal pasti API yang boleh diakses oleh token. ID klien
mengenal pasti aplikasi yang membuat panggilan; ia bukan audiens sumber MCP.

Sebagai contoh, yang berikut ialah ruang letak reka bentuk, bukannya endpoint yang telah digunakan:

| Tetapan | Contoh | Perjanjian yang diperlukan |
|---|---|---|
| Sumber MCP awam | `https://mcp.example.com/mcp` | Bagi klien `resource` parameter, audien JWT, semakan audien APIM dan semakan audien bahagian belakang |
| Penerbit pelayan kebenaran | `https://login.example.com/tenant` | Metadata pembekal, penerbit JWT, kepercayaan APIM dan kepercayaan bahagian belakang |
| Kebenaran yang diperlukan | `mcp.access` | Kebenaran token dan kedua-dua get laluan/peraturan kebenaran bahagian belakang |
| Metadata sumber terlindung | URL HTTPS awam yang diiklankan oleh cabaran MCP | Metadata `resource` ialah sumber MCP awam; `authorization_servers` menamakan penerbit yang dipercayai |

Gunakan URI sumber MCP awam sebagai audiens walaupun APIM mencapai nama hos bahagian belakang peribadi yang
berbeza. Pastikan nilai-nilai ini konsisten dan bukannya
melonggarkan pengesahan untuk menerima ID klien atau token API lain yang tidak berkaitan.

Sampel ini menggunakan pemberian kelayakan klien setempat, pendaftaran klien dalam ingatan
dan kunci tandatangan yang dijana semasa permulaan. Mengubah `DEMO_OAUTH_ISSUER` atau
`DEMO_OAUTH_RESOURCE` akan mengubah alamat demo; ia tidak berintegrasi dengan penyedia
identiti luaran, menyimpan kunci secara berterusan atau mengkonfigurasi kepercayaan untuk persekitaran produksi.

Untuk penggunaan produksi, laksanakan dan sahkan pelayan kebenaran khusus
yang mempunyai penggiliran kunci berterusan dan pengurusan kelayakan sebelum
pelaksanaan. Klien interaktif memerlukan kod kebenaran OAuth 2.1 dengan
PKCE, pengesahan penerbit respons kebenaran dan keperluan pendaftaran klien semasa,
dengan mengutamakan CIMD berbanding DCR yang telah ditamatkan. Demo mesin-ke-mesin setempat
tidak melaksanakan aliran interaktif tersebut. Ikuti
[keperluan kebenaran MCP semasa](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Sediakan sempadan Aplikasi Kontena

Gunakan aplikasi kontena kendiri untuk pelayan Java tersuai ini. Mengehos kontena
tidak secara automatik menambah atau menaik taraf kebenaran MCP.

1. Bina dan sahkan projek secara setempat menggunakan [README](README.md), kemudian
   bina [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) dalam persekitaran yang mempunyai Docker. Pelaksanaan kontena
   tidak diliputi oleh ujian Maven setempat.
2. Tetapkan port sasaran ingress kepada **8081**, seperti dalam contoh ini. Tetapan lalainya
   `SERVER_ADDRESS=127.0.0.1` tidak boleh dicapai melalui pemajuan port kontena.
   Pengikatan di dalam kontena menggunakan `SERVER_ADDRESS=0.0.0.0` diperlukan untuk
   ingress tetapi tidak menjadikan aplikasi sedia untuk kegunaan awam.
3. Kekalkan pengesah pengepala SDK. Gantikan senarai benarkan setempatnya dengan nilai
   backend gateway yang disemak dan dinyatakan secara eksplisit bagi/Host serta Origins pelayar yang diluluskan
   untuk topologi yang dipilih. Jangan buang pengesahan atau gunakan kad bebas tanpa sekatan untuk
   membolehkan penghalaan berfungsi. Percayai pengepala yang dimajukan hanya daripada
   gateway yang anda kawal.
4. Utamakan backend persendirian yang boleh dicapai oleh APIM, atau hadkan ingress backend kepada
   rangkaian gateway yang dimaksudkan. Jangan jadikan Container App boleh dicapai secara awam
   semata-mata untuk memudahkan konfigurasi gateway.
5. Wajibkan HTTPS di sempadan awam dan sahkan sijil TLS backend.
   Simpan bukti kelayakan dalam rahsia terurus atau Key Vault, bukan dalam lapisan imej,
   arahan atau fail sumber.
6. Selesaikan isu ketekalan kunci dan penyepaduan penyedia sebelum menambah replika.
   Kunci tandatangan bagi setiap proses dalam demo yang tidak diubah suai bukanlah perkhidmatan identiti
   yang dikongsi dan berubah apabila perkhidmatan dimulakan semula.

Untuk pilihan pengehosan dan ingress yang disokong, lihat
[MCP pada Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
dan [ingress Container Apps](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Konfigurasikan sempadan APIM

Gunakan APIM untuk melindungi dan menghalakan titik akhir HTTP MCP sedia ada. Jangan anggap
bahawa mendayakan ciri MCP terurus menaik taraf protokol bahagian belakang.

**Sahkan pada kedua-dua sempadan.** Konfigurasikan dasar pengesahan token yang sesuai
untuk menyemak tandatangan yang dipercayai, penerbit, tarikh luput, audiens MCP awam
serta kebenaran yang diperlukan sebelum menghalakan permintaan alat. Padankan format tuntutan skop atau kebenaran aplikasi sebenar penyedia.
Pastikan pengesahan JWT dan kebenaran bahagian belakang kekal diaktifkan walaupun APIM mengesahkan permintaan yang sama.
Kekalkan pengesahan JWT dan kebenaran bahagian belakang diaktifkan walaupun APIM mengesahkan permintaan yang sama.

APIM `validate-jwt` dasar boleh menggunakan dokumen penemuan OpenID Connect daripada penyedia
untuk mencari kunci tandatangan. Gunakan metadata sebenar yang disokong oleh penyedia
dan konfigurasi putaran kunci. Demo ini tidak mendayakan penemuan OIDC:
jangan anggap `/.well-known/openid-configuration` wujud, dan jangan kelirukan
penemuan pelayan kebenaran dengan metadata sumber terlindung MCP.

**Pastikan penemuan kekal boleh dicapai.** Halakan metadata sumber terlindung tanpa
memerlukan token akses yang cuba diperoleh oleh klien. Kekalkan 401
`WWW-Authenticate` cabaran dan `resource_metadata` URL.
dan metadata mesti mengandungi URL HTTPS awam yang boleh dicapai, bukan alamat gelung balik atau alamat kontena peribadi.
Jika APIM menolak permintaan sebelum permintaan itu sampai ke
bahagian belakang, 401 APIM sendiri mesti memberikan cabaran metadata yang sesuai.
Kekalkan penemuan pelayan kebenaran dan titik akhir token di luar keperluan token akses bagi laluan alat MCP; titik akhir token tetap memerlukan
pengesahan klien penyedianya.
.

Demo tempatan gabungan membina cabaran metadatanya daripada penerbit tempatannya
kerana kedua-dua peranan berkongsi satu asal. Memisahkan pelayan kebenaran
daripada sumber MCP memerlukan logik itu disesuaikan dan diuji melalui
get laluan; mengubah sifat alamat sahaja tidak mencukupi.

**Kekalkan protokol.** Majukan POST `/mcp`, badan JSON termasuk
setiap permintaan `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, dan
pengepala rundingan kandungan yang diperlukan. Kekalkan ralat JSON-RPC dan penstriman
respons POST tanpa menggantikan dengan HTML log masuk, menimbal kemajuan sehingga
selesai, atau mengenakan tamat masa yang tidak sesuai. Jangan tambah jabat tangan permulaan,
pengepala sesi atau pengangkutan GET yang boleh disambung semula. Jangan cache bersama hasil MCP yang disahkan
antara pemanggil.

**Jangan teruskan token yang tidak berkaitan.** Token pembawa yang sama yang terikat pada sumber MCP
boleh melalui APIM ke bahagian belakang MCP yang sepadan dengannya, tempat token itu disahkan sekali lagi.
Itu ialah pemajuan gerbang untuk satu sumber logik, bukannya kebenaran untuk menerima
token yang dikeluarkan untuk API lain atau menyampaikannya kepada perkhidmatan hiliran. Dapatkan
kelayakan yang dibenarkan secara berasingan dan disasarkan dengan betul untuk panggilan hiliran.
Jangan sekali-kali nyahdayakan pengesahan bahagian belakang atau menggantikan pemeriksaan audiens demi membolehkan token
diterima.

Lihat [mengamankan akses MCP dalam APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
dan [rujukan dasar validate-jwt](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Senarai semak penerimaan pelaksanaan

Jalankan pemeriksaan ini terhadap gerbang awam dan rekodkan arahan sebenar
serta output sebelum menyifatkan deployment sebagai berfungsi:

- Token yang tiada menghasilkan respons 401 dengan metadata sumber terlindung yang boleh dicapai
  dalam cabaran; metadata mengenal pasti sumber awam dan penerbit yang dipercayai.
- Penerbit, khalayak, kebenaran yang salah, token tamat tempoh dan tandatangan tidak sah
  ditolak oleh APIM dan bahagian belakang. Tiada laluan alternatif yang memintas pemeriksaan.
- Klien protokol semasa yang dibenarkan menemui pelayan, menyenaraikan dan memanggil
  `hello`, serta menerima ucapan yang dijangka melalui APIM.
- Respons mentah mengekalkan `resultType`; versi yang tidak disokong ditolak;
  Perlindungan Origin/dan Host serta tingkah laku POST sahaja kekal berkesan.
- Penstriman, jika digunakan, mengekalkan kemajuan dan penyelesaian. Cache get laluan,
  CORS, dasar ralat dan had masa tidak mengubah kontrak MCP.
- Ujian mula semula, penggiliran kunci tandatangan dan replika mengekalkan tingkah laku
  kebenaran yang dimaksudkan tanpa mendedahkan token dalam log.

Hasil Java dan Inspector setempat hanya terpakai pada sampel setempat; hasil tersebut tidak
membuktikan tingkah laku deployment Azure. Sahkan sumber Azure, penghalaan, dasar,
kepercayaan penyedia dan kos deployment berdasarkan deployment anda sendiri yang dikonfigurasikan.

## Semakan dan langkah seterusnya

Jika gerbang mengesahkan token, bolehkah bahagian belakang melangkau pemeriksaan audien dan
kebenarannya sendiri? Tidak. Laksanakan dan sahkan kebenaran pada kedua-dua sempadan.
Lampiran ini ialah latihan reka bentuk, bukan panduan pelaksanaan. Kembali ke
[indeks topik lanjutan](../README.md) untuk memilih topik Stage 5 yang lain.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->