# Keamanan dan multi-tenant

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector opsional **2.18.0**.
Baca [persyaratan otorisasi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
dan [praktik terbaik keamanan](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
bersama [aplikasi yang dapat dijalankan](../solution/README.md).
Luangkan waktu 45–90 menit, tidak termasuk penyiapan dan pengunduhan. Baca
[lab arsitektur](../01-Architecture/README.md) terlebih dahulu; pemeriksaan isolasi langsung
juga memerlukan database khusus dari [lab 04](../04-Database/README.md).

## Tujuan pembelajaran

- Terapkan dan verifikasi RLS untuk isolasi data multi-tenant.
- Rancang autentikasi dan otorisasi dengan Microsoft Entra ID.
- Konfigurasikan pencatatan audit dengan perlindungan data yang sesuai.
- Terapkan pertahanan berlapis di seluruh aplikasi dan database.
- Validasi kontrol melalui pengujian sistematis.
- Pantau peristiwa keamanan dan tetapkan prosedur respons.

## Tetapkan batas kepercayaan

Aplikasi yang disertakan **hanya menggunakan stdio**. Operator lokal yang tepercaya menyediakan
`DATABASE_URL` dan `ALLOWED_STORES`. Argumen alat, respons elisitasi,
metadata klien, dan teks produk yang diambil tidak tepercaya. Tak satu pun dapat menambahkan store
ke daftar izin principal. Gunakan proses terpisah dan kredensial database
terbatas untuk setiap batas keamanan lokal.

`Principal.authorize` dijalankan untuk setiap operasi alat sebelum akses/provider
. MRTR hanya memperoleh pilihan store yang belum ada; MRTR tidak pernah memberikan akses.
Pemanggil dapat mengirim respons elisitasi sembarang, sehingga otorisasi dijalankan
lagi setelah pemilihan. Tidak ada panggilan alat sebelumnya, respons penemuan, koneksi,
atau status kelanjutan opak yang menjadi bukti identitas.

## Terapkan kontrol database berlapis

Tinjau [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) dan
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Gunakan login runtime non-pemilik dan non-superuser yang mewarisi `mcp_reader`,
   tidak memiliki `BYPASSRLS`, serta tidak memiliki hak istimewa untuk menulis atau membuat skema.
1. Aktifkan dan wajibkan RLS pada setiap tabel milik tenant, termasuk embeddings
   dan baris item. Kunci asing komposit mencakup kunci tenant.
1. Gunakan kebijakan SELECT dengan pengaturan store yang/kosong jika tidak tersedia, sehingga akses ditolak.
1. Buka transaksi hanya-baca sebelum mengatur konteks dengan
   `set_config('app.store_id', $1, true)`.
1. Ikat setiap nilai kueri. Sediakan operasi bernama, bukan SQL dari pemanggil atau pengenal
   tabel/kolom sembarang.
1. Batasi rentang tanggal, jumlah hasil, ukuran pool, dan waktu eksekusi.

Pengaturan PostgreSQL kustom **bukan mekanisme autentikasi**. Siapa pun yang memiliki
login database mungkin dapat mengaturnya. Aplikasi harus menjaga kerahasiaan
kredensial database, menolak store yang tidak diotorisasi, dan tidak menyediakan rute SQL
sembarang. Untuk perlindungan lebih kuat terhadap aplikasi yang disusupi, gunakan
kredensial tenant terpisah/database atau pemetaan identitas yang diberlakukan oleh database.

`FORCE ROW LEVEL SECURITY` tidak membatasi superuser atau `BYPASSRLS` peran.
Penyediaan dan penyerapan data menggunakan otoritas operator terpisah. Jangan pernah menaruh
kredensial tersebut dalam konfigurasi host MCP. Contoh ini hanya membaca nama
pelanggan sintetis; penambahan PII memerlukan peninjauan klasifikasi dan retensi data.

## Rancang batas otorisasi HTTP jarak jauh

Principal lokal saja tidak memadai untuk Azure Container Apps atau server HTTP bersama.
OAuth mendelegasikan akses menggunakan token; sebuah **penerbit** membuat token dan
audiensnya **mengidentifikasi penerima yang dituju. Proof Key for Code** Exchange
PKCE (mengikat) kode otorisasi ke klien yang memintanya.
Pemalsuan permintaan lintas situs (CSRF) mengelabui browser agar mengirim permintaan yang tidak diinginkan;
pemalsuan permintaan sisi server (SSRF) mengelabui server agar mengambil
tujuan yang tidak diinginkan. DNS rebinding mengubah hasil resolusi nama untuk mengarahkan
permintaan ke alamat yang tidak semestinya. Transport Layer Security (TLS) melindungi
lalu lintas jaringan. Selesaikan kontrol berikut sebelum mengekspos endpoint:

| Area | Rancangan yang diwajibkan |
| --- | --- |
| Penemuan sumber daya terlindungi | Publikasikan metadata RFC 9728 dan `WWW-Authenticate` challenge yang berguna; klien menemukan metadata server otorisasi tepercaya melalui RFC 8414 atau penemuan OpenID Connect. |
| Alur kode otorisasi | Gunakan OAuth 2.1, PKCE dengan S256, pencocokan URI pengalihan secara persis, perlindungan CSRF, dan state berumur singkat yang hanya dapat digunakan sekali. |
| Indikator sumber daya | Sertakan RFC 8707 `resource` dalam permintaan otorisasi dan token, yang mengidentifikasi URI kanonis server MCP. |
| Verifikasi token | Pada setiap permintaan, validasi tanda tangan,/algoritma, penerbit tepercaya, audiens server MCP, kedaluwarsa,/not-before, serta cakupan khusus operasi; petakan identitas terverifikasi ke store di sisi server. |
| Validasi respons penerbit | Catat penerbit yang diharapkan dan telah divalidasi bersama permintaan PKCE. Bandingkan setiap nilai yang disertakan `iss` secara persis, termasuk pada respons kesalahan, sebelum mengirim kode ke endpoint token. Tolak jika `iss` tidak ada `authorization_response_iss_parameter_supported=true`padahal metadata mengiklankannya; jika tidak diiklankan dan tidak ada, spesifikasi mengizinkan proses dilanjutkan. Jangan normalkan string penerbit. |
| Pendaftaran klien | Utamakan Client ID Metadata Documents (CIMD) atau prapendaftaran jika didukung. Dynamic Client Registration tidak digunakan lagi dan bukan pilihan bawaan contoh baru ini. Perlakukan metadata yang diambil sebagai tidak tepercaya dan lindungi dari SSRF serta DNS rebinding. |
| Kredensial untuk layanan hilir | Jangan teruskan token akses MCP milik klien ke PostgreSQL atau Foundry. Dapatkan token layanan hilir terpisah dengan cakupan yang sesuai/atau kredensial. |
| Batas jaringan | Gunakan TLS, validasi Host dan Origin terhadap daftar izin eksplisit, tolak origin yang tidak valid, lindungi resolusi DNS, dan batasi listener lokal ke loopback. Origin yang tidak ada bukanlah autentikasi. |
| Persetujuan dan cakupan | Minta hak akses minimum dan tingkatkan hanya untuk operasi saat ini. Proxy memerlukan persetujuan pengguna per klien sebelum otorisasi pihak ketiga. |

Gunakan dukungan Streamable HTTP stateless SDK terkini dan klien protokol saat ini.
Permintaan HTTP mentah memerlukan header perutean yang cocok (`Mcp-Method`,
serta `Mcp-Name` untuk operasi bernama), metadata versi, dan Authorization pada
setiap permintaan. Jangan memperkenalkan kembali handshake, ID sesi, endpoint SSE lama,
atau pengaturan `logging/setLevel` yang persisten.

Pelajaran ini menjelaskan batas jarak jauh; aplikasi ini tidak menyertakan pemverifikasi token
atau endpoint cloud. Uji interoperabilitas server otorisasi, gateway, dan Entra
dalam penerapan nyata, termasuk pengujian negatif.

## Audit dan validasi

Simpan peristiwa audit operator untuk penolakan otorisasi, hasil alat, durasi,
dan pengenal korelasi yang tidak sensitif. Batasi akses dan masa retensi.
Jangan catat token bearer, string koneksi, argumen lengkap, embeddings produk,
atau data pelanggan. Pesan log merupakan bukti untuk penyelidikan,
bukan bukti bahwa akses ditolak oleh PostgreSQL.

Jalankan [pengujian luring](../solution/README.md#run-without-external-services)
untuk store yang ditolak dan pembatalan MRTR. Jalankan
[pengujian database langsung](../solution/README.md#verify-real-postgresql-isolation)
untuk RLS nyata, penggunaan ulang pool, rollback, dan hak istimewa hanya-baca. Mock hanya menguji kontrak
aplikasi; pengujian parsing SQL hanya menguji sintaks.

## Uji

Buat tabel ancaman yang mencakup pemanggil alat yang tidak tepercaya, host yang disusupi, deskripsi produk berbahaya,
kredensial database yang bocor, dan peran operator yang keliru.
Untuk setiap ancaman, identifikasi pencegahan, deteksi, risiko residual, dan penanggung jawab.

Untuk otorisasi jarak jauh, tambahkan rencana pengujian negatif untuk audiens yang salah, token kedaluwarsa,
penerbit yang salah, nilai `iss`yang disertakan tetapi tidak cocok, `iss`,
Origin yang tidak tepercaya, akses store yang dicabut, dan penggunaan ulang handle lintas tenant. Catat
kegagalan protokol HTTP/yang diharapkan dan pastikan tidak ada panggilan ke layanan hilir.

Periksa tabel ancaman Anda: kredensial database runtime yang bocor merupakan risiko
residual karena pengaturan database saja tidak mengautentikasi store. Panggilan alat yang ditolak
tidak boleh mencapai repositori atau provider.

Saat terjadi insiden, batasi akses, simpan bukti yang telah disanitasi, cabut kredensial
atau/handle yang terdampak melalui proses yang disetujui, verifikasi batas tenant,
dan ikuti [kebijakan keamanan](../../SECURITY.md)repositori. Jangan publikasikan
detail kerentanan yang belum diungkapkan.

## Hal yang Anda pelajari

Autentikasi menetapkan siapa yang memanggil; otorisasi membatasi operasi;
RLS memberikan kontrol database tambahan.
[Sebelumnya: arsitektur](../01-Architecture/README.md) |
[Berikutnya: penyiapan lingkungan](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->