# Glosarium MCP

Gunakan glosarium ini ketika ada istilah yang tidak familiar, lalu kembali ke
[panduan belajar](../study_guide.md) atau [pendahuluan](./README.md).
Definisi menjelaskan MCP, bukan antarmuka aplikasi host tertentu.
Tiga entri terakhir menyebut produk Microsoft Foundry dan pola kursus.

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Referensi protokol di bawah ini diperiksa pada 3 Desember 2026.

## Cari istilah

[MCP](#model-context-protocol-mcp), [Host](#host), [Klien](#client),
[Server](#server), [LLM](#large-language-model-llm), [Agen](#agent),
[Alat](#tool), [Sumber daya](#resource), [Prompt](#prompt),
[Konteks](#context), [Transport](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Skema](#schema), [SDK](#software-development-kit-sdk),
[Penemuan](#discovery), [Kapabilitas](#capability),
[Metadata permintaan](#request-metadata), [Jenis hasil](#result-type),
[Tanpa status](#stateless), [Elicitation](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Ekstensi](#extension),
[Tugas](#task), [Autentikasi](#authentication),
[Otorisasi](#authorization), [OAuth](#oauth), [Token](#access-token),
[Cakupan](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Injeksi prompt](#prompt-injection), [Anotasi alat](#tool-annotation),
[Paginasi](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Embedding](#embedding), [Roots](#roots), [Sampling](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[Jembatan MCP](#mcp-bridge)

## Model Context Protocol (MCP)

Protokol terbuka untuk bertukar konteks dan memanggil kapabilitas antara
aplikasi dan server. MCP menstandardisasi batas klien/server, bukan
API yang digunakan untuk memanggil model. Mulailah dengan [pendahuluan](./README.md).

## Host

Aplikasi yang mengoordinasikan antarmuka pengguna, akses model, izin,
dan klien MCP. Misalnya, editor dapat menjadi host. Host menentukan apakah
panggilan alat yang diusulkan model akan dikirim; model itu sendiri bukan klien MCP.

## Klien

Komponen protokol yang dibuat oleh host untuk berkomunikasi dengan satu server MCP.
Host dapat mengelola beberapa klien, yang masing-masing terkait dengan server berbeda.
Pelajari perbedaannya di [konsep inti](../01-CoreConcepts/README.md).

## Server

Proses lokal atau layanan jarak jauh yang menyediakan kapabilitas MCP, seperti alat,
sumber daya, dan prompt. Server kalkulator dapat menyediakan `add` alat tanpa
menjalankan LLM. Coba [server pertama](../03-GettingStarted/01-first-server/README.md).

## Model bahasa besar (LLM)

Model yang memproses dan menghasilkan bahasa. Aplikasi dapat memberikan deskripsi alat kepada LLM
dan memintanya mengusulkan pemanggilan. Aplikasi tetap mengendalikan
eksekusi dan hasil apa yang dibagikan kepada model.

## Agen

Alur kerja aplikasi yang menggunakan model untuk membantu memilih tindakan demi mencapai sasaran.
Agen mungkin menggunakan alat MCP, tetapi MCP tidak mendefinisikan siklus perencanaannya atau
secara otomatis memberinya izin untuk bertindak.

## Alat

Operasi bernama yang dapat dipanggil klien dengan argumen terstruktur, seperti
`add(a, b)` atau pencarian dokumen. Alat dapat menimbulkan efek samping. Skema input
menjelaskan argumen yang valid; skema tersebut tidak memberikan izin untuk menjalankannya.

## Sumber daya

Data yang disediakan server melalui URI, seperti dokumen atau skema basis data.
Templat sumber daya menjelaskan sekumpulan URI yang memiliki parameter. Mengetahui
URI sumber daya tidak memberikan akses ke isinya.

## Prompt

Dalam penggunaan AI sehari-hari, masukan atau instruksi yang diberikan kepada model. Sebuah **prompt MCP**
adalah templat pesan pakai ulang yang disediakan server dan dapat diambil oleh klien,
secara opsional dengan argumen. Mengambil prompt tidak dengan sendirinya memanggil model.
Bandingkan [alat, sumber daya, dan prompt](../04-PracticalImplementation/README.md).

## Konteks

Informasi yang diberikan untuk membantu model atau aplikasi menyelesaikan tugas, seperti
kutipan dokumen atau hasil alat. Konteks tidak otomatis tepercaya dan
tidak mengesampingkan izin. Pelajari
[konteks eksplisit](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Transport

Mekanisme yang membawa pesan protokol. MCP mendefinisikan binding stdio dan Streamable
HTTP; keduanya membawa semantik pesan inti yang sama. Lihat
[ringkasan transport resmi](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Input standar dan output standar, digunakan untuk bertukar pesan dengan
subproses yang dijalankan klien. Kirim log diagnostik ke standard error, (`stderr`),
bukan ke standard output protokol (`stdout`). Coba
[pelajaran stdio](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

Transport HTTP standar untuk MCP. Setiap pesan adalah HTTP POST ke sebuah endpoint MCP;
respons dapat berupa JSON atau aliran SSE yang cakupannya hanya untuk permintaan tersebut. Transport ini tidak
memerlukan sesi protokol MCP. Coba
[streaming HTTP](../03-GettingStarted/06-http-streaming/README.md).

## Server-sent events (SSE)

Format respons HTTP untuk melakukan streaming peristiwa dari server. Streamable HTTP
dapat menggunakan pembingkaian SSE; itu tidak sama dengan transport HTTP+SSE yang sudah ditinggalkan.
Respons SSE tidak membuktikan bahwa model sedang melakukan streaming teks yang dihasilkan.

## JSON-RPC

Format pesan terstruktur untuk permintaan, respons, kesalahan, dan notifikasi.
MCP menggunakan JSON-RPC 2.0. Permintaan memiliki ID agar responsnya dapat dicocokkan;
notifikasi tidak meminta respons.

## Skema

Deskripsi struktur data yang dapat dibaca mesin. Skema input alat menggunakan
JSON Schema untuk menjelaskan argumen, seperti properti wajib dan jenis angka.
Validasi memeriksa bentuk, bukan apakah suatu operasi diizinkan.

## Kit pengembangan perangkat lunak (SDK)

Pustaka dan alat pendukung untuk mengimplementasikan klien atau server dalam
bahasa pemrograman. Versi paket SDK dan revisi spesifikasi MCP
merupakan pengenal yang berbeda. Periksa dependensi dan revisi protokol yang didukung
oleh sampel secara terpisah di [Memulai](../03-GettingStarted/README.md).

## Penemuan

Menemukan versi dan kapabilitas yang diumumkan server melalui
`server/discover`. Penemuan bukan autentikasi, dan dukungan yang diumumkan bukan
izin untuk memanggil alat. Lihat
[penemuan server](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Kapabilitas

Deklarasi bahwa klien atau server mendukung suatu fitur. Klien menyertakan kapabilitasnya
dalam setiap permintaan; server mengumumkan kapabilitasnya melalui penemuan.
Fitur opsional memerlukan dukungan yang sesuai dari kedua pihak.
Lihat [arsitektur resmi](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Metadata permintaan

Informasi protokol yang dibawa dalam `_meta` permintaan, termasuk versi dan kapabilitas kliennya. Streamable HTTP juga mencerminkan bidang tertentu
di header. Metadata bukan bukti identitas pemanggil.
Metadata tidak membuktikan identitas pemanggil.

## Jenis hasil

Bidang `resultType` yang menunjukkan jenis hasil protokol yang berhasil,
seperti `complete` atau `input_required`. Kesalahan JSON-RPC adalah respons kesalahan terpisah,
bukan hasil yang berhasil. Pelajari lebih lanjut dalam
[pelajaran fitur protokol](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Tanpa status

Setiap permintaan protokol berdiri sendiri, alih-alih bergantung pada jabat tangan inisialisasi
atau sesi protokol sebelumnya. Aplikasi tetap dapat mengelola
status secara eksplisit, misalnya melalui handle yang diotorisasi. Tanpa status tidak
berarti setiap operasi dapat diulang atau aman untuk dicoba kembali.

## Elicitation

Cara bagi server untuk meminta masukan tambahan dari pengguna sebagai bagian dari respons.
Host menampilkan permintaan dan mengumpulkan masukan yang disetujui. Dalam
protokol saat ini, ini menggunakan pola MRTR, bukan callback server yang tidak diminta.

## Permintaan multi-perjalanan bolak-balik (MRTR)

Pola saat server mengembalikan `input_required`, klien memperoleh
masukan yang diminta, lalu klien mencoba kembali operasi dengan respons masukan
dan status permintaan yang opak. Permintaan baru tetap harus diotorisasi.
Lihat [definisi MRTR resmi](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Ekstensi

Tambahan MCP yang bersifat ikut serta dan memerlukan dukungan kapabilitas secara eksplisit.
Ekstensi tidak otomatis tersedia di setiap host atau server.
Contohnya mencakup Tasks dan MCP Apps; lihat
[ringkasan spesifikasi](https://modelcontextprotocol.io/specification/2026-07-28).

## Tugas

Dalam ekstensi Tasks opsional, operasi berdurasi panjang direpresentasikan oleh
handle yang dapat digunakan klien untuk memeriksa kemajuan dan mengambil hasil.
Ini tidak sama dengan pemanggilan alat biasa atau latihan kurikulum.
Baca [konsep inti](../01-CoreConcepts/README.md) sebelum menggunakan ekstensi tersebut.

## Autentikasi

Menetapkan siapa atau apa yang membuat permintaan. Misalnya, memvalidasi kredensial
dapat menetapkan identitas pemanggil. Ini berbeda dari menentukan
operasi tertentu yang boleh dilakukan oleh identitas tersebut.

## Otorisasi

Menentukan apa yang boleh diakses atau dilakukan oleh pemanggil terautentikasi. Terapkan pada setiap
operasi dan sumber daya yang diminta, bukan hanya saat koneksi dibuat.
Mulailah dengan [keamanan MCP](../02-Security/README.md).

## OAuth

Kerangka kerja untuk akses terdelegasi menggunakan token akses. Dalam alur
otorisasi HTTP MCP, server MCP adalah server sumber daya terlindungi dan klien MCP
memperoleh token dari server otorisasi. OAuth saja bukan protokol
untuk masuk pengguna; OpenID Connect menambahkan lapisan identitas.
Lihat [otorisasi MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
dan [latihan OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Token akses

Kredensial yang disajikan kepada layanan terlindungi. Server harus memvalidasi
token, termasuk penerbit, audiens yang dituju, masa berlaku, dan izin yang berlaku.
Jangan pernah mencatat token ke log atau meneruskan token yang ditujukan untuk satu layanan ke
layanan lain sebagai jalan pintas.

## Cakupan

Izin bernama yang diminta atau diberikan melalui alur otorisasi.
Cakupan membatasi akses; cakupan tidak menggantikan pemeriksaan terhadap data atau
operasi tertentu. Minta hanya izin yang diperlukan.

## Kunci bukti untuk pertukaran kode (PKCE)

Perlindungan OAuth yang mengikat pertukaran kode otorisasi ke suatu rahasia
yang dibuat klien dan disebut code verifier. Permintaan otorisasi mengirim
challenge turunan; permintaan token membuktikan bahwa verifier diketahui.
Otorisasi MCP menggunakan metode challenge S256.

## JSON Web Token (JWT)

Format untuk merepresentasikan klaim, sering digunakan untuk token akses. JWT bertanda tangan
tidak tepercaya hanya karena dapat didekode: verifikasi tanda tangan, penerbit,
audiens, masa berlaku, dan izin yang berlaku sebelum menerimanya.
Lihat [autentikasi sederhana](../03-GettingStarted/11-simple-auth/README.md).

## Dokumen Metadata ID Klien (CIMD)

Dokumen metadata klien OAuth yang diambil menggunakan URL HTTPS sebagai ID klien.
Server otorisasi memvalidasi dokumen tersebut dan lokasi pengalihan yang
terdaftar. Dokumen ini menjelaskan klien; dokumen ini tidak memberikan akses ke data.
Lihat [otorisasi MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Pendaftaran Klien Dinamis (DCR)

Mekanisme OAuth untuk mendaftarkan klien secara terprogram. DCR sudah ditinggalkan
di MCP 2026-07-28; integrasi baru sebaiknya menggunakan Dokumen Metadata ID Klien
atau prapendaftaran yang sesuai. Sampel
[perbandingan](../02-Security/samples/cimd-dcr-auth/README.md)
mempertahankan jalur lama untuk pembelajaran, bukan sebagai pilihan bawaan untuk pekerjaan baru.

## Injeksi prompt

Konten tidak tepercaya yang berupaya mengalihkan model atau aplikasi dari
instruksi yang semestinya. Halaman yang diambil atau hasil alat dapat memuat konten semacam ini.
Perlakukan teks eksternal sebagai data, dan tegakkan izin di luar model.
Jelajahi [kontrol keamanan](../02-Security/mcp-security-controls.md).

## Anotasi alat

Petunjuk metadata tentang alat, seperti `readOnlyHint`, `destructiveHint`, atau
`idempotentHint`. Petunjuk membantu klien menjelaskan atau menangani pemanggilan; petunjuk bukan
penegakan keamanan atau bukti bahwa alat aman.

## Paginasi

Mengembalikan sebagian daftar dalam batas tertentu dengan kursor untuk mengambil halaman berikutnya.
Ini membatasi ukuran respons dan memungkinkan klien mengambil sisanya secara terencana.
Coba [paginasi](../04-PracticalImplementation/pagination/README.md).

## Generasi yang ditingkatkan dengan pengambilan (RAG)

Pola aplikasi yang mengambil informasi relevan dan memberikannya kepada
model sebelum menghasilkan jawaban. MCP dapat menyediakan alat atau data untuk pengambilan,
tetapi MCP tidak menetapkan atau menjamin kualitas pipeline RAG.
Jelajahi [lab database dan RAG](../11-MCPServerHandsOnLabs/README.md).

## Embedding

Representasi numerik dari konten yang digunakan untuk operasi seperti pencarian
kemiripan. Kemiripan bukan bukti kebenaran atau izin untuk mengakses hasil.
Coba [pencarian semantik](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

Fitur MCP yang sudah tidak digunakan lagi untuk menjelaskan lokasi sistem berkas yang relevan.
Roots hanya bersifat informatif, bukan batas kontrol akses. Untuk pekerjaan baru, berikan
jalur yang disetujui melalui argumen alat, URI sumber daya, atau konfigurasi server,
dan terapkan kontrol akses secara terpisah.

## Sampling

Fitur MCP yang sudah tidak digunakan lagi, yang memungkinkan server meminta pembuatan model
dari klien. Ini tidak berarti pembuatan model biasa sudah tidak digunakan lagi.
Untuk integrasi sisi server yang baru, gunakan API penyedia model yang secara eksplisit diotorisasi;
lihat [pembuatan langsung oleh penyedia](../05-AdvancedTopics/mcp-sampling/README.md).
Registry [deprekasi resmi](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
membedakan fitur yang sudah tidak digunakan lagi dari fitur yang dihapus.

## Foundry Toolkit

Microsoft Foundry Toolkit untuk Visual Studio Code: ekstensi untuk membangun
dan menguji agen, model, serta server MCP di editor Anda. Ini adalah alat
pengembangan, bukan endpoint MCP, meskipun dapat membuat kerangka kode awal
untuk [Foundry Toolbox](#foundry-toolbox). Ini bukan [jembatan MCP](#mcp-bridge).
Coba [pelajaran Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
atau baca [ringkasan Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Endpoint MCP terkelola dalam proyek Microsoft Foundry. Endpoint ini memberi agen satu
endpoint untuk banyak alat, seperti server MCP, OpenAPI, A2A, dan pencarian web,
serta memerlukan sumber daya Azure (berbayar). Alat yang ditandai `require_approval=always`
tidak memblokir `tools/call`; kode agen harus meminta persetujuan pengguna terlebih dahulu.
Kompatibilitas dengan MCP 2026-07-28 belum diuji
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Bandingkan [Foundry Toolkit](#foundry-toolkit) dan [jembatan MCP](#mcp-bridge), atau
baca [ringkasan Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## Jembatan MCP

Dalam kursus ini, kode host menawarkan alat dari server MCP kepada agen Foundry
sebagai alat fungsi. Host memeriksa daftar izin, meminta Anda menyetujui setiap
pemanggilan, menjalankannya dengan klien MCP, dan mengembalikan hasilnya. Ini adalah pola
kursus, bukan produk Microsoft, dan berbeda dari
[Foundry Toolbox](#foundry-toolbox) dan [Foundry Toolkit](#foundry-toolkit).
Lihat [pelajaran 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
dan [pemanggilan fungsi Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Lanjutkan belajar

Kembali ke [jalur pembelajaran lima tahap](../study_guide.md#five-stage-learning-path)
atau [konsep inti](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->