# Microsoft Entra ID dan otorisasi MCP

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Latihan Python lokal menggunakan Python **3.13.17**, `mcp` **2.3.0**, dan
`azure-identity` **1.27.0**. Yang dilindungi
[Contoh Java](../mcp-oauth2-demo/README.md) menggunakan Java **25.0.5.1+2**,
Spring AI **2.1.0**, dan MCP Java SDK **2.2.0**.

**Tahap 3 · Menengah · Perkiraan 60–120 menit**, tidak termasuk penyiapan,
unduhan, dan penyediaan cloud. Selesaikan terlebih dahulu [Keamanan Modul 02](../../02-Security/README.md),
[autentikasi sederhana](../../03-GettingStarted/11-simple-auth/README.md),
dan [pelajaran OAuth lokal](../mcp-oauth2-demo/README.md).

Microsoft Entra ID adalah penyedia identitas. Layanan ini menerbitkan token yang dapat divalidasi oleh server MCP yang dikonfigurasi secara terpisah; mendaftarkan aplikasi saja tidak
melindungi endpoint.
Alur di bawah ini menggunakan istilah berikut:

Alur di bawah ini menggunakan istilah berikut:

| Istilah | Makna |
| --- | --- |
| Penerbit | Server otorisasi yang menerbitkan token |
| Audiens | Sumber daya yang menjadi tujuan token |
| Cakupan atau peran | Izin yang diminta atau diberikan untuk suatu operasi |
| JWT | JSON Web Token yang berisi klaim bertanda tangan, seperti penerbit dan audiens |
| OIDC | OpenID Connect, lapisan identitas yang dibangun di atas OAuth |
| SSRF | Pemalsuan permintaan sisi server, ketika server dibujuk untuk mengambil sumber daya dari tujuan yang tidak dimaksudkan |
| PKCE | Proof Key for Code Exchange, yang mengikat kode otorisasi ke klien yang memintanya |
| CIMD | Dokumen Metadata ID Klien, cara untuk memublikasikan informasi pendaftaran klien |
| DCR | Pendaftaran Klien Dinamis, mekanisme pendaftaran yang sudah usang dalam spesifikasi MCP saat ini |

## Tujuan pembelajaran

- Bedakan klien OAuth publik dan rahasia dari server MCP.
- Rencanakan pendaftaran Entra untuk sumber daya MCP jarak jauh.
- Validasi audiens, penerbit, cakupan, dan peran aplikasi pada setiap operasi.
- Pisahkan otorisasi MCP dari kredensial Foundry hilir.
- Uji batas otorisasi lokal sebelum penerapan yang bergantung pada kredensial.

## Peran dan alur

Server MCP adalah sumber daya yang dilindungi. Klien MCP memperoleh token akses
untuk sumber daya tersebut. Entra ID adalah penyedia identitas dan otorisasi
eksternal; model bukan salah satu dari komponen ini.

Aplikasi desktop atau browser biasanya merupakan **klien publik**, baik
server MCP-nya lokal maupun jarak jauh. Aplikasi tersebut tidak dapat menyimpan rahasia klien dengan aman.
Daemon dengan kredensial yang dilindungi adalah **klien rahasia**. Lokasi server
saja tidak menentukan jenis klien.

Untuk klien HTTP interaktif:

1. Baca tantangan 401 server dan Protected Resource Metadata RFC 9728.
2. Temukan server otorisasi yang dipilih melalui metadata OAuth atau/OIDC yang telah divalidasi.
3. Gunakan klien yang telah terdaftar atau CIMD jika penyedia mendukungnya.
4. Minta kode otorisasi plus PKCE S256, dengan perlindungan state dan
   indikator `resource` RFC 8707 untuk sumber daya MCP ini.
5. Sebelum menukarkan kode, bandingkan nilai respons otorisasi yang ada
   `iss` secara persis dengan penerbit yang tercatat. Jika metadata mengiklankan dukungan penerbit, tolak jika nilai
   tidak ada `iss` juga.
6. Sertakan indikator sumber daya yang sama dalam permintaan token.
7. Kirim token akses yang terikat pada audiens di setiap permintaan HTTP MCP.

Jangan normalkan penerbit dalam respons otorisasi sebelum membandingkannya.
Simpan kredensial berdasarkan server otorisasi penerbit, bukan hanya berdasarkan
nama tampilan server. DCR sudah usang; jika tetap dipertahankan demi kompatibilitas,
gunakan `application_type` yang benar dan terikat pada penerbit.

Pendaftaran aplikasi Entra dan parameter token yang didukung bergantung pada
tenant dan alur yang dipilih. Validasi integrasi berdasarkan panduan Entra dan MCP
terbaru; jangan mengklaim kesesuaian protokol hanya karena token bearer OAuth
generik berfungsi.

## Konfigurasikan sumber daya jarak jauh dengan sengaja

Daftarkan aplikasi sumber daya dan tampilkan izin delegasi dengan cakupan sempit
serta/atau peran aplikasi. Daftarkan klien secara terpisah dengan jenis
publik atau/rahasia yang sesuai serta URI pengalihan yang persis. Gunakan penerbit tepercaya khusus tenant, kecuali Anda telah menerapkan dan
menguji kebijakan kepercayaan multi-tenant secara eksplisit.
Server sumber daya harus memvalidasi tanda tangan JWT menggunakan kunci tepercaya dari penerbit,

penerbit, audiens yang diharapkan, klaim waktu, serta cakupan atau peran
yang diwajibkan oleh setiap alat. Menerima token apa pun dari tenant yang dikenal
tidaklah cukup. Simpan kunci dengan aman dan dukung rotasi; jangan nonaktifkan validasi tanda tangan
atau masa berlaku ketika pengambilan metadata gagal.
Publikasikan metadata sumber daya terlindungi yang benar dan tantangan yang berguna melalui

aplikasi MCP atau gateway Anda. Pendaftaran aplikasi Entra saja
tidak memublikasikan metadata RFC 9728 untuk endpoint MCP Anda.
Kontrol transportasi dan aplikasi

## Sajikan endpoint jarak jauh melalui HTTPS. Untuk HTTP lokal, ikat ke

dan `127.0.0.1` validasi Host dan Origin terhadap daftar yang diizinkan secara eksplisit untuk mengurangi risiko DNS
rebinding. Perlakukan pengambilan metadata OAuth
CIMD sebagai batas SSRF, termasuk pemeriksaan/pengalihan dan resolusi ulang DNS.
Jangan teruskan token Foundry atau Graph yang masuk ke MCP, atau token MCP

tanpa perubahan ke sumber daya hilir. Dapatkan kredensial hilir terpisah yang
terotorisasi. Jika bertindak sebagai proksi OAuth, berlakukan persetujuan pengguna per klien
sebelum alur upstream; cookie persetujuan upstream yang sudah ada tidak cukup.
MCP bersifat stateless: metadata klien bukan identitas. Ketika aplikasi menyimpan

state di antara permintaan, ikat akses ke pemanggil yang telah divalidasi dan periksa ulang
otorisasi pada setiap penggunaan. Daftar periksa keamanan Tahap 5
membahas handle dan permintaan bolak-balik multi putaran secara lebih terperinci. [daftar periksa keamanan](../mcp-security/README.md)
membahas handle dan permintaan bolak-balik multi putaran secara lebih terperinci.

## Latih batas otorisasi

Gunakan [sapaan MCP yang dilindungi OAuth](../mcp-oauth2-demo/README.md) untuk mempelajari metadata,
token yang terikat pada sumber daya, penegakan penerbit/dan audiens, serta pemanggilan alat modern.
Server otorisasi dalam prosesnya adalah fixture mesin-ke-mesin lokal,
**bukan Entra ID**, dan tidak menerapkan PKCE browser atau CIMD.

Jembatan [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
menggunakan `DefaultAzureCredential` untuk koneksi cloud terpisah dan klien MCP modern resmi untuk subproses lokal. Pengujiannya memalsukan Foundry
dan menguji batas persetujuan serta pembersihan tanpa kredensial.
Latihan lokal ini tidak mencakup proses masuk Entra aktif, persetujuan tenant, penemuan server

otorisasi eksternal, atau penerapan Azure. Hal-hal ini memerlukan
tenant dan sumber daya yang telah dikonfigurasi. Selesaikan pengujian tersebut sebelum menyebut suatu
penerapan telah diamankan dengan Entra ID.
Latihan

## Latihan

Dokumentasikan penerbit yang Anda maksud, URI sumber daya MCP/audiens, cakupan delegasi atau
peran aplikasi, URI pengalihan, dan jenis klien. Uji penerbit yang salah, audiens yang salah, token kedaluwarsa, cakupan yang hilang, metadata yang berubah, serta persetujuan yang ditolak.
Jangan pernah menempelkan token sungguhan ke kode sumber, notebook, fixture pengujian, atau teks laporan masalah.
Untuk pemeriksaan lokal, tinjau kembali

contoh OAuth dengan perintah `mvn clean verify` command.
Pengujiannya seharusnya berakhir dengan `BUILD SUCCESS` dan menunjukkan otorisasi yang terikat pada sumber daya
tanpa tenant Entra. Jika pemeriksaan lokal gagal, gunakan pesan kesalahan Maven
dan langkah pemecahan masalah dalam pelajaran OAuth sebelum melanjutkan.

## Periksa pemahaman Anda

Apakah token valid dari tenant Anda otomatis mengizinkan setiap alat MCP?
Tidak. Server juga harus memvalidasi audiens yang dituju dan memeriksa cakupan
atau peran yang diwajibkan untuk setiap operasi. Latihan lokal tidak memverifikasi
penerapan Entra aktif.

## Referensi

- [Otorisasi MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Praktik terbaik keamanan MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Platform identitas Microsoft](https://learn.microsoft.com/entra/identity-platform/)
- [Autentikasi Entra Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Selanjutnya

**Sebelumnya:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Berikutnya:** [menguji implementasi MCP](../../03-GettingStarted/08-testing/README.md),
lalu penerapan.
Tinjau kembali [integrasi agen Foundry](../mcp-foundry-agent-integration/README.md)
di Tahap 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->