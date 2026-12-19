# Amankan aplikasi MCP tingkat lanjut

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Contoh Python menggunakan **3.13.17** dan `mcp` **2.3.0**. Sampel Java yang dilindungi
menggunakan Java **25.0.5.1+2**, Spring AI **2.1.0**, dan MCP Java SDK **2.2.0**.
Lihat [versi Python yang dipatok](../../../../05-AdvancedTopics/requirements.txt) dan
[contoh OAuth](../mcp-oauth2-demo/README.md) untuk penyiapan lengkap.

**Tahap 5 · Lanjutan · Estimasi 60–120 menit**, tidak termasuk penyiapan, unduhan,
dan penyediaan cloud. Selesaikan terlebih dahulu [keamanan Modul 02](../../02-Security/README.md),
[autentikasi sederhana](../../03-GettingStarted/11-simple-auth/README.md),
dan pelajaran [OAuth](../mcp-oauth2-demo/README.md) serta
[Entra ID](../mcp-security-entra/README.md) di Tahap 3.

Keputusan otorisasi menanyakan apakah pemanggil yang telah terautentikasi boleh melakukan
suatu operasi. Persetujuan mencatat izin dari seseorang; persetujuan tidak menggantikan
pemeriksaan otorisasi server. Pemalsuan permintaan sisi server (SSRF) terjadi
ketika penyerang menyebabkan server mengambil data dari tujuan jaringan yang tidak dimaksudkan.
Pemalsuan permintaan lintas situs (CSRF) menipu browser agar mengirimkan sesuatu yang tidak diinginkan
berupa permintaan menggunakan kredensial pengguna yang sudah ada.
Permintaan dengan beberapa putaran bolak-balik (MRTR) memungkinkan server meminta masukan sebelum klien
mencoba kembali operasi dengan respons.

## Tujuan pembelajaran

- Pisahkan autentikasi, otorisasi, persetujuan, dan keamanan model.
- Terapkan discovery OAuth terkini dan persyaratan token yang terikat pada sumber daya.
- Cegah perilaku confused deputy, penerusan token, SSRF, dan penyalahgunaan handle.
- Batasi eksekusi alat dan perlakukan instruksi yang diambil sebagai data yang tidak tepercaya.
- Rencanakan pemantauan operasional dan kontrol rantai pasok tanpa melebih-lebihkan cakupannya.

## Identifikasi batas kepercayaan

Model dapat
menyarankan pemanggilan alat, tetapi host dan server tetap bertanggung jawab atas kebijakan.
Deskripsi alat, prompt, dan anotasi output bukanlah otorisasi.
Autentikasi pemanggil, periksa izin operasi, dan validasi argumennya
dapatkan persetujuan yang diwajibkan, dan hanya setelah itu jalankan operasi tersebut.

Untuk stdio, host meluncurkan proses lokal dan menyediakan kredensial melalui
lingkungannya atau mekanisme pengelolaan rahasia. Alur OAuth HTTP bukan mekanisme autentikasi stdio.
Proses lokal tetap memerlukan isolasi sistem berkas,
hak akses minimum, dan konfigurasi peluncuran yang telah ditinjau.

## Daftar periksa otorisasi HTTP

Gunakan dokumen normatif berupa
[spesifikasi otorisasi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
bersama dengan
[praktik terbaik keamanan](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Batas | Perilaku implementasi yang diwajibkan |
| --- | --- |
| Penemuan resource | Metadata RFC 9728 dan tantangan 401 publik |
| Penemuan penerbit | Validasi RFC 8414/Metadata penerbit OpenID Connect |
| Alur browser | PKCE S256, state, dan URI pengalihan terdaftar yang persis |
| Penargetan token | RFC 8707 `resource` untuk resource MCP kanonis |
| Respons otorisasi | Ikat penerbit yang diharapkan; validasi keberadaan `iss` |
| Diiklankan `iss` dukungan | Tolak jika tidak ada `iss` saat dukungan diiklankan |
| Validasi token | Tanda tangan, penerbit, audiens, masa berlaku, cakupan atau peran |
| Penyimpanan kredensial | Pisahkan kredensial berdasarkan penerbit server otorisasi |
| Pendaftaran klien | CIMD atau prapendaftaran; DCR tidak digunakan lagi |

Gunakan alur kode otorisasi dengan PKCE S256 untuk klien interaktif. Kirim
RFC 8707 `resource` dalam permintaan otorisasi dan token. Catat
penerbit yang diharapkan bersama transaksi PKCE dan bandingkan setiap respons yang ada
`iss` dengan membandingkan string secara persis sebelum menukar kode. Jika metadata menetapkan
`authorization_response_iss_parameter_supported: true`, tolak jika tidak ada
`iss` juga. Validasi token dan izin khusus operasi pada setiap
permintaan sumber daya, bukan hanya selama penemuan.

Utamakan Dokumen Metadata ID Klien (CIMD) jika didukung, atau
pendaftaran sebelumnya. Jangan gunakan kembali kredensial klien setelah terjadi perubahan penerbit.

CIMD tidak membuat metadata HTTPS sembarang menjadi aman. Batasi ukuran dan waktu pengambilan,
validasi pengalihan, resolusikan dan validasi ulang alamat tujuan, serta blokir
target privat, loopback, link-local, dan metadata cloud kecuali secara eksplisit
diizinkan oleh kebijakan pengembangan lokal yang terpisah. Terapkan kontrol SSRF yang sama
pada metadata sumber daya, metadata penerbit, dan pengambilan URL yang dipicu oleh alat.

Klien publik tidak dapat menyimpan rahasia klien. Klien rahasia harus melindungi
kredensial mereka, sebaiknya melalui identitas terkelola atau penyimpanan kredensial yang aman
Jangan gunakan kemampuan model untuk mengulangi rahasia sebagai autentikasi.

## Tidak ada penerusan token

Server MCP harus menolak token yang tidak diterbitkan untuk audiens resource-nya sendiri.
Jangan menerima token yang ditujukan untuk Microsoft Graph atau Foundry lalu meneruskannya
tanpa perubahan. Dapatkan kredensial hilir yang terpisah melalui pertukaran yang secara eksplisit
diotorisasi, alur delegasi, atau identitas beban kerja. Terapkan kedua
otorisasi operasi MCP dan otorisasi API hilir.

Saat bertindak sebagai proksi OAuth, dapatkan **persetujuan per klien sebelum** memulai
alur upstream. Ikat persetujuan pada pengguna, ID klien, cakupan, dan
URI pengalihan yang persis. Cookie persetujuan yang sudah ada dari penyedia upstream tidak mengizinkan
klien MCP yang baru terdaftar. Gunakan perlindungan CSRF, state sekali pakai, cookie
aman, dan kontrol anti-pembingkaian untuk persetujuan melalui browser.

## Stateless bukan berarti tanpa izin.

Tidak ada sesi protokol atau jabat tangan inisialisasi pada core saat ini.
Setiap permintaan menyertakan versi dan kapabilitas dalam `_meta`; perutean HTTP menggunakan
`Mcp-Method` dan `Mcp-Name` jika diperlukan. Kolom-kolom ini merupakan metadata yang tidak tepercaya,
bukan identitas. Jangan pernah memberikan otorisasi berdasarkan nama klien, ID koneksi, atau sebuah
sesi yang diingat.

Sebuah [contoh konteks](../../../../05-AdvancedTopics/samples/advanced_server.py) menunjukkan secara eksplisit
handle yang diterbitkan server dengan masa berlaku, pencabutan, dan pemeriksaan pemilik. Pengikatan pengguna OS-nya
hanya berlaku untuk stdio lokal. Server jarak jauh harus mengikat handle ke
prinsipal yang telah divalidasi dan mengotorisasi ulang setiap penggunaan berdasarkan penyimpanan bersama. Perlindungan terhadap tebakan
saja bukan otorisasi.

MRTR `requestState` dikendalikan penyerang saat dikembalikan oleh klien.
Lindungi status yang memengaruhi logika bisnis dengan pengikatan integritas, prinsipal, operasi,
parameter, dan masa berlaku. Tambahkan penegakan penggunaan satu kali di sisi server untuk
tindakan sekali pakai. Jangan menganggap permintaan pengisian formulir sebagai pengganti
autentikasi atau persetujuan atas efek samping.

## Kontrol transportasi lokal

Sebuah [server HTTP untuk fixture](../../../../05-AdvancedTopics/samples/http_server.py) terikat pada `127.0.0.1`
dan mengaktifkan daftar izin Host dan Origin yang eksplisit. Server ini hanya mengekspos operasi aritmetika
dan **bukan** endpoint produksi yang aman. Pemeriksaan loopback dan Origin
mengurangi risiko DNS rebinding; pemeriksaan tersebut tidak menggantikan autentikasi.

Gunakan [sapaan OAuth](../mcp-oauth2-demo/README.md) untuk alur lokal yang dilindungi
mesin-ke-mesin. Pengujiannya mencakup penerbitan token nyata, serta
penolakan resource yang salah, pemeriksaan penerbit dan audiens, serta pemanggilan alat SDK resmi.
Ini bukan server otorisasi untuk produksi atau implementasi masuk melalui browser.

## Keamanan model dan alat

Perlakukan cuplikan pencarian, dokumen, keluaran alat, dan argumen agen sebagai
data yang tidak tepercaya. Pisahkan instruksi, pertahankan asal-usul, batasi alat dan tujuan pada daftar yang diizinkan,
dan wajibkan persetujuan eksplisit untuk tindakan sensitif.
Batasi ukuran input, ukuran output, konkurensi, waktu eksekusi, dan biaya penyedia.
Gunakan isolasi proses/kontainer untuk beban kerja yang dapat dieksekusi; jangan paparkan shell atau alat penulisan berkas yang
tanpa pembatasan sebagai contoh untuk pemula.

Microsoft Prompt Shields dan Azure AI Content Safety dapat menambahkan sinyal deteksi
sinyal; keduanya bukan jaminan perlindungan terhadap injeksi prompt atau batas otorisasi
batas. Uji positif palsu, negatif palsu, gangguan, dan persyaratan retensi data
sebelum mengaktifkannya. Tidak ada integrasi Content Safety aktif yang
diklaim di sini.

## Pemantauan dan rantai pasok

Tulis log stdio ke stderr dan gunakan OpenTelemetry atau telemetri yang telah disetujui
untuk deployment. Samarkan token, kunci API pada string kueri, konten pribadi
dan pengecualian mentah dari penyedia. Catat nama operasi, kode status yang aman
durasi, pengenal korelasi, dan keputusan kebijakan. Batasi
akses ke telemetri dan tetapkan retensi dengan cermat.

Tetapkan versi dependensi secara spesifik, tinjau rilis upstream, jalankan pemindaian dependensi bawaan,
dan simpan lockfile yang telah diuji jika ekosistem menggunakannya. Unit test yang berhasil
tidak membuktikan cakupan pemindaian dependensi. Tinjau temuan keamanan yang dilaporkan
melalui proses keamanan privat repositori.

## Latihan dan bukti

Dari `05-AdvancedTopics`, jalankan:

```powershell
python -m pytest tests -q
```

Periksa pengujian terfokus untuk pemilik yang salah/handle kedaluwarsa, Host dan
Origin tidak valid, kesalahan versi protokol, kegagalan penyedia, dan persetujuan Foundry eksplisit.
Jalankan pengujian sampel Java secara terpisah dari direktorinya seperti yang didokumentasikan.
Ini adalah pemeriksaan perilaku, bukan uji penetrasi atau sertifikasi keamanan.
Pemeriksaan ini tidak mencakup Entra aktif, OAuth eksternal, deployment Azure, atau
panggilan layanan keamanan; hal-hal tersebut memerlukan sumber daya dan kredensial yang telah dikonfigurasi.

## Periksa dan rangkum

Apakah token OAuth untuk API lain cukup untuk memanggil resource MCP ini? Tidak.
Validasi audiens yang dituju token dan izin untuk setiap operasi.
Metadata penemuan dan handle yang diberikan klien bukan bukti identitas.

## Apa selanjutnya

**Sebelumnya:** [penskalaan](../mcp-scaling/README.md) ·
**Berikutnya:** [pencarian web](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->