# Konsep inti MCP: host, klien, dan server

**Sebelumnya:** [Pengantar MCP](../00-Introduction/README.md) ·
**Berikutnya:** [Revisi 2026-07-28](./mcp-2026-07-28.md)

Pelajaran ini mengacu pada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Konsep Inti MCP](../../../translated_images/id/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Pilih gambar di atas untuk menonton video pelajaran opsional. Video tersebut mungkin menampilkan
revisi protokol yang lebih lama; gunakan pelajaran ini untuk model permintaan terkini.

Model Context Protocol [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
menyediakan cara standar bagi aplikasi untuk terhubung ke alat eksternal dan
data. Model bahasa besar (LLM) mungkin menyarankan penggunaan alat, tetapi
aplikasilah yang memutuskan apakah permintaan dikirim dan apa yang dibagikan.

**Prasyarat:** Baca [pengantar](../00-Introduction/README.md). Tidak diperlukan
lingkungan pemrograman, akun, ataupun pengalaman MCP sebelumnya untuk
latihan konseptual ini.

**Perkiraan waktu:** 20–40 menit, tidak termasuk penyiapan dan unduhan. Baca
arsitektur, primitif server, alur informasi, dan poin-poin penting, lalu
selesaikan latihan. Detail protokol dan kode khusus bahasa merupakan
bahan referensi opsional; pelajari setelah pelajaran server pertama.

## Istilah yang perlu diketahui

- **Protokol:** aturan yang disepakati untuk bertukar pesan.
- **Host:** aplikasi yang Anda gunakan. Komponen **klien** mengirim pesan MCP ke sebuah
  **server**, program yang menyediakan kapabilitas.
- **Transport:** cara pesan dikirim. Input standar/output (stdio) menghubungkan
  proses lokal; Streamable HTTP mengirim pesan melalui HTTP.
- **JSON-RPC:** format untuk permintaan dan respons yang ditulis dalam JSON. Sebuah
  **skema** menjelaskan bentuk dan batasan data, seperti input alat.
- **Kapabilitas:** fitur yang didukung. **Penemuan** memungkinkan klien mengetahui apa yang didukung sebuah
  server; sebuah **URI** merupakan pengenal untuk suatu sumber daya.
- **Permintaan multi-langkah bolak-balik (MRTR):** permintaan yang servernya mengembalikan hasil
  input-dibutuhkan dan klien dapat mencoba lagi dengan input yang diminta.

## Tujuan pembelajaran utama

Di akhir pelajaran ini, Anda akan dapat:

- Memahami arsitektur klien-server MCP.
- Mengidentifikasi peran dan tanggung jawab Host, Klien, dan Server.
- Menganalisis fitur inti yang menjadikan MCP lapisan integrasi yang fleksibel.
- Mempelajari alur informasi dalam ekosistem MCP.
- Menjelaskan permintaan alat yang aman dan menguji pemahaman dengan sebuah contoh.

## Arsitektur MCP: pembahasan lebih mendalam

Ekosistem MCP dibangun dengan model klien-server. Struktur modular ini memungkinkan aplikasi AI berinteraksi secara efisien dengan alat, basis data, API, dan sumber daya kontekstual. Mari kita uraikan arsitektur ini menjadi komponen-komponen intinya.

Pada intinya, MCP mengikuti arsitektur klien-server, di mana aplikasi host dapat terhubung ke beberapa server:

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **Host MCP**: Program seperti VSCode, Claude Desktop, IDE, atau alat AI yang ingin mengakses data melalui MCP
- **Klien MCP**: Komponen protokol yang mempertahankan satu hubungan logis
  dengan sebuah server; permintaan MCP `2026-07-28` tidak bergantung pada satu
  koneksi atau sesi persisten
- **Server MCP**: Program ringan yang masing-masing mengekspos kapabilitas tertentu melalui Model Context Protocol yang terstandardisasi
- **Sumber Data Lokal**: File, basis data, dan layanan di komputer Anda yang dapat diakses server MCP dengan aman
- **Layanan Jarak Jauh**: Sistem eksternal yang tersedia melalui internet dan dapat dihubungkan oleh server MCP lewat API.

Spesifikasi MCP adalah standar yang terus berkembang dan menggunakan versi berbasis tanggal
(format YYYY-MM-DD). Versi protokol stabil saat ini adalah **2026-07-28**
(diperiksa pada 3 Desember 2026). Lihat
[spesifikasi protokol 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Rilis saat ini:** MCP `2026-07-28` menjadikan protokol tidak memiliki status pada
> lapisan transport dengan menghapus `initialize` jabat tangan dan ID sesi tingkat protokol. MCP juga meresmikan kerangka Extensions dan menghentikan penggunaan
> Roots, Sampling, dan Logging demi pola yang lebih baru. Lihat
> untuk
> [Yang Berubah di MCP: Spesifikasi 2026-07-28](./mcp-2026-07-28.md)
> penjelasan dan panduan migrasi. Contoh kode opsional di bawah ini
> mengacu pada `2026-07-28`; pelajaran rilis tersebut menjelaskan perbandingan historisnya.

### 1. Host

Dalam Model Context Protocol (MCP), **Host** adalah aplikasi AI yang menjadi antarmuka utama bagi pengguna untuk berinteraksi dengan protokol. Host mengoordinasikan beberapa server MCP melalui klien khusus, dengan satu hubungan klien logis untuk setiap server. Contoh Host meliputi:

- **Aplikasi AI**: Claude Desktop, Visual Studio Code, Claude Code
- **Lingkungan Pengembangan**: IDE dan editor kode dengan integrasi MCP  
- **Aplikasi Kustom**: Agen dan alat AI yang dibuat untuk tujuan tertentu

**Host** adalah aplikasi yang mengoordinasikan interaksi model AI. Host:

- **Mengorkestrasi Model AI**: Menjalankan atau berinteraksi dengan LLM untuk menghasilkan respons dan mengoordinasikan alur kerja AI
- **Mengelola Hubungan Klien**: Membuat dan mengelola satu klien MCP untuk setiap
  server yang digunakan host
- **Mengendalikan Antarmuka Pengguna**: Menangani alur percakapan, interaksi pengguna, dan penyajian respons  
- **Menegakkan Keamanan**: Mengendalikan izin, batasan keamanan, dan autentikasi
- **Menangani Persetujuan Pengguna**: Mengelola persetujuan pengguna untuk berbagi data dan menjalankan alat

### 2. Klien

**Klien** adalah komponen protokol yang dibuat oleh host untuk
server MCP tertentu. Ini adalah hubungan logis satu-ke-satu, bukan persyaratan adanya
koneksi jaringan persisten. Dalam MCP `2026-07-28`, setiap permintaan bersifat
mandiri dan dapat ditangani oleh instans server mana pun.

**Klien** adalah komponen penghubung di dalam aplikasi host. Klien:

- **Komunikasi Protokol**: Mengirim permintaan JSON-RPC 2.0 seperti `tools/call`, `resources/read`, dan `prompts/get`; pesan obrolan pengguna itu sendiri bukan permintaan MCP
- **Penemuan Kapabilitas**: Menggunakan `server/discover` untuk mengetahui versi protokol, kapabilitas, dan ekstensi yang
  didukung server
- **Eksekusi Alat**: Mengirim pemanggilan alat yang diizinkan oleh host dan mengembalikan hasilnya kepada host
- **Pembaruan Waktu Nyata**: Memilih untuk menerima notifikasi perubahan yang didukung melalui `subscriptions/listen`
- **Pemrosesan Respons**: Mendekode hasil protokol; host menentukan apa yang diteruskan ke model dan antarmuka pengguna

### 3. Server

**Server** adalah program yang menyediakan konteks, alat, dan kapabilitas kepada klien MCP. Server dapat dijalankan secara lokal (di mesin yang sama dengan Host) atau dari jarak jauh (di platform eksternal), dan bertanggung jawab menangani permintaan klien serta memberikan respons terstruktur. Server mengekspos fungsi tertentu melalui Model Context Protocol yang terstandardisasi.

**Server** adalah layanan yang menyediakan konteks dan kapabilitas. Server:

- **Pendaftaran Fitur**: Mendaftarkan dan mengekspos primitif yang tersedia (sumber daya, prompt, alat) kepada klien
- **Pemrosesan Permintaan**: Menerima dan menjalankan pemanggilan alat, permintaan sumber daya, dan permintaan prompt dari klien
- **Penyediaan Konteks**: Menyediakan informasi dan data kontekstual untuk menyempurnakan respons model
- **Pengelolaan Status**: Mempertahankan status aplikasi dengan handle eksplisit yang diteruskan
  dalam permintaan bila diperlukan; MCP `2026-07-28` tidak memiliki sesi tingkat protokol
- **Notifikasi Waktu Nyata**: Mengirim notifikasi perubahan hanya kepada klien yang memilih untuk menerimanya melalui `subscriptions/listen`; progres terkait permintaan tetap berada pada aliran respons permintaan asal

Siapa pun dapat mengembangkan server untuk memperluas kapabilitas model dengan fungsi khusus, dan server mendukung skenario penerapan lokal maupun jarak jauh.

### 4. Primitif server

Server dalam Model Context Protocol (MCP) menyediakan tiga **primitif inti** yang menentukan blok pembangun dasar untuk interaksi yang kaya antara klien, host, dan model bahasa. Primitif ini menetapkan jenis informasi kontekstual dan tindakan yang tersedia melalui protokol.

Server MCP dapat mengekspos kombinasi apa pun dari tiga primitif inti berikut:

#### Sumber Daya

**Sumber daya** adalah sumber data yang menyediakan informasi kontekstual bagi aplikasi AI. Sumber daya mewakili konten statis atau dinamis yang dapat meningkatkan pemahaman dan pengambilan keputusan model:

- **Data Kontekstual**: Informasi dan konteks terstruktur untuk digunakan model AI
- **Basis Pengetahuan**: Repositori dokumen, artikel, panduan, dan makalah penelitian
- **Sumber Data Lokal**: File, basis data, dan informasi sistem lokal  
- **Data Eksternal**: Respons API, layanan web, dan data sistem jarak jauh
- **Konten Dinamis**: Data waktu nyata yang diperbarui berdasarkan kondisi eksternal

Sumber daya diidentifikasi menggunakan URI dan mendukung penemuan melalui `resources/list` serta pengambilan melalui metode `resources/read` :

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

URI ini adalah pengenal ilustratif, bukan permintaan untuk mengakses sistem tersebut.
Sumber daya berparameter diiklankan melalui `resources/templates/list`.
Host memilih konten sumber daya yang akan disertakan dalam konteks model.

#### Prompt

**Prompt** adalah templat yang dapat digunakan kembali untuk membantu menyusun interaksi dengan model bahasa. Prompt menyediakan pola interaksi standar dan alur kerja bertemplat:

- **Interaksi Berbasis Templat**: Pesan yang telah disusun dan pembuka percakapan
- **Templat Alur Kerja**: Urutan standar untuk tugas dan interaksi umum
- **Contoh Few-shot**: Templat berbasis contoh untuk memberikan instruksi kepada model
- **Instruksi yang Dipilih Host**: Templat yang dapat disertakan host dalam konteks model, bukan cara bagi server untuk mengganti instruksi sistem host
- **Templat Dinamis**: Prompt berparameter yang menyesuaikan diri dengan konteks tertentu

Prompt mendukung penggantian variabel dan dapat ditemukan melalui `prompts/list` serta diambil dengan `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Ini adalah teks templat ilustratif, bukan pesan MCP pada wire atau sintaks
interpolasi yang diwajibkan. Server menerapkan penggantian argumen; pengguna
biasanya memilih prompt melalui host.

#### Alat

**Alat** adalah fungsi yang dapat diusulkan penggunaannya oleh model. Host menerapkan kebijakan dan pemeriksaan persetujuan, lalu klien MCP-nya mengirim pemanggilan ke server. Alat mewakili "kata kerja" dalam ekosistem MCP:

- **Fungsi yang Dapat Dieksekusi**: Operasi tersendiri yang dapat dipanggil model dengan parameter tertentu
- **Integrasi Sistem Eksternal**: Pemanggilan API, kueri basis data, operasi file, perhitungan
- **Identitas Unik**: Setiap alat memiliki nama, deskripsi, dan skema parameter yang berbeda
- **I/O**: Alat menerima parameter yang divalidasi dan mengembalikan respons terstruktur dengan tipe tertentu
- **Kapabilitas Tindakan**: Memungkinkan model melakukan tindakan di dunia nyata dan mengambil data langsung

Alat didefinisikan dengan JSON Schema untuk validasi parameter dan ditemukan melalui `tools/list` serta dijalankan melalui `tools/call`. Alat juga dapat menyertakan **ikon** sebagai metadata tambahan untuk penyajian UI yang lebih baik.

**Anotasi Alat**: Alat mendukung anotasi perilaku (misalnya, `readOnlyHint`, `destructiveHint`) yang menjelaskan perilaku yang dimaksud. Anotasi ini adalah petunjuk yang tidak tepercaya, bukan pemberian izin atau bukti keamanan.

Definisi alat konseptual ini adalah data protokol, bukan pemanggilan pendaftaran SDK:

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

Server memvalidasi argumen dan menerapkan nilai bawaan untuk argumen yang tidak disertakan dalam
implementasinya; anotasi JSON Schema `default` tidak mengisi nilai.
Saat menyesuaikan alat MCP untuk penyedia model, pertahankan seluruh
`inputSchema`, termasuk `$defs`, referensi, dan kata kunci komposisi. Jangan
menyusunnya ulang hanya dari `properties` dan `required`. Jika penyedia tidak
mendukung suatu fitur skema, laporkan batasan tersebut alih-alih diam-diam menghapus
batasan. Pertahankan validasi sisi server meskipun host juga melakukan validasi.
Lihat [aturan skema alat](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Primitif klien

Dalam Model Context Protocol (MCP), **klien** dapat mengekspos primitif yang memungkinkan server meminta kapabilitas tambahan dari aplikasi host. Primitif sisi klien ini memungkinkan implementasi server yang lebih kaya dan interaktif, yang dapat mengakses kapabilitas model AI dan interaksi pengguna.

### Sampling

> **Tidak digunakan lagi di MCP `2026-07-28`:** Sampling tetap tersedia untuk
> kompatibilitas, tetapi implementasi baru sebaiknya terintegrasi langsung dengan API
> penyedia LLM. Fitur ini dapat dihapus pada revisi spesifikasi pertama yang
> dirilis pada atau setelah 28 Juli 2027. Lihat
> [Yang Berubah di MCP: Spesifikasi 2026-07-28](./mcp-2026-07-28.md).

**Sampling** memungkinkan server meminta penyelesaian model bahasa dari aplikasi AI klien. Primitif ini memungkinkan server mengakses kapabilitas LLM tanpa menyertakan dependensi modelnya sendiri:

- **Akses Independen Model**: Server dapat meminta penyelesaian tanpa menyertakan SDK LLM atau mengelola akses model
- **AI dengan Cakupan Permintaan**: Server dapat meminta penyelesaian saat menangani permintaan klien yang didukung, sesuai kebijakan host
- **Interaksi LLM Rekursif**: Mendukung skenario kompleks ketika server memerlukan bantuan AI untuk pemrosesan
- **Pembuatan Konten Dinamis**: Memungkinkan server membuat respons kontekstual menggunakan model host
- **Dukungan Pemanggilan Alat**: Server dapat menyertakan `tools` dan `toolChoice` parameter agar model klien dapat memanggil alat selama sampling

Dalam revisi ini, sampling kompatibilitas menyematkan `sampling/createMessage` di dalam
sebuah `InputRequiredResult`; ini bukan RPC server-ke-klien yang berdiri sendiri.

### Roots

> **Tidak digunakan lagi di MCP `2026-07-28`:** Roots tetap tersedia untuk
> kompatibilitas, tetapi implementasi baru sebaiknya meneruskan direktori atau file melalui
> parameter alat, URI sumber daya, atau konfigurasi server. Root memenuhi syarat
> untuk dihapus dalam revisi spesifikasi pertama yang dirilis pada atau setelah 28 Juli
> 2027. Lihat
> [Perubahan di MCP: Spesifikasi 2026-07-28](./mcp-2026-07-28.md).

**Roots** menyediakan cara standar bagi klien untuk mengidentifikasi lokasi sistem berkas
yang relevan bagi server:

- **Petunjuk Sistem Berkas**: Mengidentifikasi direktori dan berkas yang relevan dengan permintaan
- **Otorisasi Terpisah**: Tidak memberikan akses atau menerapkan batas keamanan
- **Kapabilitas per Permintaan**: Klien mengiklankan dukungan Roots dalam metadata permintaan
- **Identifikasi Berbasis URI**: Roots menggunakan `file://` URI untuk mengidentifikasi direktori dan berkas yang dapat diakses

Di MCP `2026-07-28`, server meminta `roots/list` melalui sebuah
`InputRequiredResult` saat memproses permintaan klien yang didukung. Klien
mengembalikan roots saat mencoba kembali permintaan awal tersebut.

### Elicitation

**Elicitation** memungkinkan server meminta informasi tambahan atau konfirmasi dari pengguna melalui antarmuka klien:

- **Permintaan Masukan Pengguna**: Server dapat meminta informasi tambahan bila diperlukan untuk menjalankan alat
- **Dialog Konfirmasi**: Meminta persetujuan pengguna untuk operasi yang sensitif atau berdampak besar
- **Alur Kerja Interaktif**: Memungkinkan server membuat interaksi pengguna langkah demi langkah
- **Pengumpulan Parameter Dinamis**: Mengumpulkan parameter yang hilang atau opsional selama eksekusi alat

Elicitation menggunakan metode `elicitation/create` di dalam sebuah
`InputRequiredResult` untuk mengumpulkan masukan pengguna melalui antarmuka klien.
Host harus mengiklankan kapabilitas elicitation yang relevan. Host dapat menolak
atau membatalkan, dan server tidak boleh menganggap bahwa percobaan ulang akan dilakukan. Elicitation formulir
tidak boleh mengumpulkan kata sandi, token, atau kredensial sensitif lainnya.

**Elicitation Mode URL**: Server dapat meminta interaksi web di luar jalur.
Host menampilkan tujuan untuk ditinjau pengguna; menyelesaikan interaksi tersebut
tidak dengan sendirinya merupakan otorisasi untuk melakukan tindakan alat yang tidak terkait. Dalam
revisi ini, klien mengetahui hasilnya dengan mencoba kembali permintaan awal, bukan
melalui `notifications/elicitation/complete`.

### Pencatatan

> **Tidak digunakan lagi di MCP `2026-07-28`:** Pencatatan tetap tersedia untuk
> kompatibilitas, tetapi implementasi baru sebaiknya menggunakan `stderr` dengan stdio dan
> OpenTelemetry untuk observabilitas terstruktur. Pencatatan memenuhi syarat untuk dihapus
> dalam revisi spesifikasi pertama yang dirilis pada atau setelah 28 Juli 2027. Lihat
> [Perubahan di MCP: Spesifikasi 2026-07-28](./mcp-2026-07-28.md).

**Pencatatan** memungkinkan server mengirim pesan log terstruktur ke klien untuk debugging, pemantauan, dan visibilitas operasional:

- **Dukungan Debugging**: Memungkinkan server menyediakan log eksekusi terperinci untuk pemecahan masalah
- **Pemantauan Operasional**: Mengirim pembaruan status dan metrik kinerja ke klien
- **Pelaporan Kesalahan**: Menyediakan konteks kesalahan dan informasi diagnostik yang terperinci
- **Jejak Audit**: Membuat log komprehensif tentang operasi dan keputusan server

Pencatatan kompatibilitas memerlukan `io.modelcontextprotocol/logLevel` dalam
permintaan asal; `_meta`tanpanya, server tidak boleh mengirim
`notifications/message`. `logging/setLevel` telah dihapus. Jangan pernah menulis diagnostik
log ke stdout server stdio, yang dikhususkan untuk pesan protokol.

## Alur informasi di MCP

Model Context Protocol (MCP) menetapkan alur informasi terstruktur antara host, klien, server, dan model. Memahami alur ini membantu memperjelas cara permintaan pengguna diproses dan cara alat serta data eksternal diintegrasikan ke dalam respons model.

- **Host Membuat Klien**
  Host membuat klien protokol untuk server menggunakan stdio atau Streamable HTTP, dua transport standar. Transport khusus memerlukan kesepakatan eksplisit; WebSocket bukan transport MCP standar.

- **Penemuan Versi dan Kapabilitas**
  Klien dapat memanggil `server/discover` untuk mengetahui versi dan kapabilitas yang didukung server. Setiap permintaan menyertakan versinya dan kapabilitas klien dalam `_meta`; jabat tangan inisialisasi tidak membuat sesi.

- **Permintaan Pengguna**  
  Pengguna berinteraksi dengan host (misalnya, memasukkan prompt atau perintah). Host mengoordinasikan percakapan model; klien MCP tidak menggantikan host atau memanggil model atas namanya.

- **Penggunaan Sumber Daya atau Alat**  
  - Klien dapat meminta konteks atau sumber daya tambahan dari server (seperti berkas, entri basis data, atau artikel basis pengetahuan) untuk memperkaya pemahaman model.
  - Jika model mengusulkan penggunaan alat (misalnya, untuk mengambil data atau melakukan perhitungan), host memeriksa izin dan persetujuan yang diwajibkan sebelum kliennya mengirim nama dan argumen ke server.

- **Eksekusi Server**  
  Server menerima permintaan sumber daya atau alat, menjalankan operasi yang diperlukan (seperti menjalankan fungsi, melakukan kueri ke basis data, atau mengambil berkas), lalu mengembalikan hasil kepada klien dalam format terstruktur.

- **Pembuatan Respons**  
  Klien mengembalikan hasil protokol kepada host. Host memperlakukan konten server sebagai data yang tidak tepercaya dan memutuskan apa yang akan disertakan dalam interaksi model.

- **Penyajian Hasil**  
  Host menyajikan respons model dan hasil alat atau sumber daya yang relevan kepada pengguna. MCP tidak menstandarkan API penyedia model atau antarmuka pengguna host.

Alur ini memungkinkan MCP mendukung aplikasi AI canggih, interaktif, dan peka konteks dengan menghubungkan model secara mulus ke alat dan sumber data eksternal.

## Arsitektur dan lapisan protokol

MCP terdiri dari dua lapisan arsitektur berbeda yang bekerja sama untuk menyediakan kerangka komunikasi lengkap:

### Lapisan data

Lapisan **Data** menerapkan protokol inti MCP dengan menggunakan **JSON-RPC 2.0** sebagai dasarnya. Lapisan ini menetapkan struktur pesan, semantik, dan pola interaksi:

#### Komponen inti

- **Protokol JSON-RPC 2.0**: Semua komunikasi menggunakan format pesan JSON-RPC 2.0 terstandar untuk pemanggilan metode, respons, dan notifikasi
- **Pembuatan Versi dan Penemuan**: Menyatakan versi protokol dan kapabilitas klien per permintaan; `server/discover` mengekspos dukungan server
- **Primitif Server**: Memungkinkan server menyediakan fungsi inti melalui alat, sumber daya, dan prompt
- **Masukan Klien**: Menggunakan MRTR untuk elicitation pengguna (meminta masukan tambahan); Sampling dan Roots tetap menjadi fitur kompatibilitas yang tidak digunakan lagi
- **Notifikasi**: Memisahkan langganan perubahan yang bersifat opt-in dari progres terkait permintaan

#### Fitur utama

- **Negosiasi Versi Protokol**: Menggunakan pembuatan versi berbasis tanggal (YYYY-MM-DD) untuk memastikan kompatibilitas
- **Penemuan Kapabilitas**: Klien dapat menemukan kapabilitas server dan menyatakan kapabilitasnya sendiri di setiap permintaan
- **Keadaan Aplikasi Eksplisit**: Keadaan ditangani melalui argumen biasa, seperti pegangan keranjang yang dibuat server, bukan sesi protokol tersembunyi; pegangan tidak pernah menggantikan otorisasi

### Lapisan transport

Lapisan **Transport** mengelola saluran komunikasi, pembingkaian pesan, dan autentikasi di antara peserta MCP:

#### Mekanisme transport yang didukung

1. **Transport STDIO**:
   - Menggunakan JSON yang dipisahkan baris baru pada masukan standar/dan keluaran untuk komunikasi proses langsung
   - Cocok untuk proses lokal di mesin yang sama tanpa listener HTTP
   - Umumnya digunakan untuk implementasi server MCP lokal

2. **Transport Streamable HTTP**:
   - Menggunakan HTTP POST untuk pesan dari klien ke server  
   - Mengembalikan JSON atau Server-Sent Events yang cakupannya terbatas pada permintaan (SSE) sebagai respons, yaitu aliran peristiwa melalui HTTP; klien HTTP harus mendukung keduanya
   - Memungkinkan komunikasi server jarak jauh melalui jaringan
   - Menggunakan spesifikasi otorisasi OAuth MCP untuk server jarak jauh yang dilindungi
   - Tidak memiliki aliran peristiwa GET tersendiri; perubahan yang diaktifkan secara opt-in menggunakan aliran respons `subscriptions/listen` POST

#### Abstraksi transport

Lapisan transport mengabstraksikan detail komunikasi dari lapisan data, sehingga format pesan JSON-RPC 2.0 yang sama dapat digunakan di semua mekanisme transport. Abstraksi ini memungkinkan aplikasi beralih dengan mulus antara server lokal dan jarak jauh.

### Pertimbangan keamanan

Implementasi MCP harus mematuhi beberapa prinsip keamanan penting untuk memastikan interaksi yang aman, tepercaya, dan terlindungi di seluruh operasi protokol:

- **Persetujuan dan Kendali Pengguna**: Pengguna harus memberikan persetujuan eksplisit sebelum data apa pun diakses atau operasi apa pun dilakukan. Pengguna harus memiliki kendali yang jelas atas data yang dibagikan dan tindakan yang diotorisasi, dengan dukungan antarmuka pengguna intuitif untuk meninjau dan menyetujui aktivitas.

- **Privasi Data**: Data pengguna hanya boleh diekspos dengan persetujuan eksplisit dan harus dilindungi dengan kontrol akses yang sesuai. Implementasi MCP harus melindungi dari transmisi data tanpa izin dan memastikan privasi tetap terjaga selama seluruh interaksi.

- **Keamanan Alat**: Tampilkan alat yang tersedia beserta pemanggilannya, pastikan pengguna tetap dapat menolaknya, dan konfirmasikan operasi yang sensitif atau berdampak besar. MCP tidak mewajibkan dialog konfirmasi terpisah untuk setiap pemanggilan. Otorisasi sisi server tetap diperlukan meskipun host telah menyetujui pemanggilan tersebut.

Hal-hal ini merupakan tanggung jawab implementasi, bukan jaminan yang otomatis diberikan hanya dengan
menggunakan MCP. Untuk HTTP, validasi `Origin`, ikat listener pengembangan lokal ke
loopback, dan autentikasi permintaan yang dilindungi. Lihat
[persyaratan keamanan transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Contoh kode: komponen utama

Server stdio lengkap ini mengekspos sebuah `add` alat. Operasi aritmetika membuat contoh ini
deterministik: tidak diperlukan API cuaca, kredensial, atau akun penyedia model.
Setiap SDK menangani pembingkaian, penemuan, metadata per permintaan, dan amplop hasil.
Gunakan klien yang dikonfigurasi untuk MCP `2026-07-28`, bukan klien yang hanya mendukung `initialize`.
Ini adalah implementasi referensi, bukan prasyarat untuk latihan konseptual.
Untuk penyiapan terpandu, jalankan
[pelajaran server pertama](../03-GettingStarted/01-first-server/README.md) sebagai gantinya;
pelajaran tersebut menyediakan lingkungan dan alur kerja pengujian.

### .NET: atribut dan injeksi dependensi

Dengan .NET SDK 10, buat proyek konsol dan tambahkan paket yang versinya dipatok:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Ganti `Program.cs` dengan:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

Bangun dengan `dotnet build`. Konfigurasikan klien MCP Anda untuk meluncurkan `dotnet` dengan
hasil kompilasi `ConceptsServer.dll` sebagai argumennya. Gunakan DLL hasil kompilasi
alih-alih `dotnet run` agar keluaran build tidak merusak stdout.
Atribut mendeskripsikan alat; host generik .NET mendaftarkannya dan menangani
penghentian proses server. Abstraksi hosting .NET ini bukan host AI yang
dijelaskan sebelumnya dalam pelajaran.
Versi protokol eksplisit menolak inisialisasi lama.

Sumber: [Panduan memulai cepat# SDK C v2.4.0](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
dan [opsi versi protokol](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: fitur server modern

SDK Java memisahkan protokol modern menjadi
`io.modelcontextprotocol.modern`. Fitur alat menyediakan operasi daftar
dan pencarian berdasarkan nama; transport melayani protokol tanpa jabat tangan
inisialisasi.

Dengan JDK 25 dan Maven, buat direktori proyek kosong dan letakkan berkas ini
`pom.xml` di dalamnya:

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

Buat direktori `src/main/java` di dalam proyek, lalu simpan ini sebagai
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

Bangun kelas dan salin dependensi runtime-nya:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Konfigurasikan klien Anda untuk meluncurkan `java` dengan argumen `-cp`,
`target/classes;target/dependency/*`dan `AddServer`, dengan direktori proyek
sebagai direktori kerjanya. Di Linux dan macOS, gunakan `:` alih-alih
`;` sebagai pemisah classpath. Fitur ini memvalidasi argumen sebelum
handler dijalankan. Biarkan proses tetap hidup dengan `start().block()` sampai stdin ditutup.

Untuk proyek Java berbasis kerangka kerja dan petunjuk build, gunakan
[solusi server pertama untuk Java](../03-GettingStarted/01-first-server/solution/java/README.md).
Sumber: [perlengkapan server stdio modern](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
dan [fitur alat tervalidasi](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: petunjuk tipe dan dekorator

Gunakan Python 3.13.17 dan paket resmi `mcp` , bukan paket
pihak ketiga `fastmcp` :

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Jalankan perintah instalasi dengan pip terbaru yang mendukung `--python`, atau
aktifkan `.venv` dan jalankan `python -m pip install "mcp==2.3.0"`.
Simpan ini sebagai `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Konfigurasikan klien Anda untuk meluncurkan interpreter Python lingkungan virtual
dengan jalur absolut `server.py` . Petunjuk tipe menghasilkan skema argumen;
dekorator mendaftarkan fungsi tersebut. Server ini mendukung permintaan modern;
SDK juga mendukung klien lama, jadi konfigurasikan klien secara eksplisit untuk
`2026-07-28` saat mengikuti pelajaran ini.

Sumber: [server minimal Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
dan [implementasi server](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: skema dan factory server

Gunakan Node.js 26.14.0. Di direktori kosong, instal paket server modular
dan Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Simpan ini sebagai `server.mjs` (ekstensi `.mjs` mengaktifkan modul ES):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

Konfigurasikan klien Anda untuk meluncurkan `node` dengan jalur absolut `server.mjs` .
`registerTool` mengaitkan skema tervalidasi dengan implementasinya.
`serveStdio` memilih perilaku penyajian modern; menghubungkan server secara langsung ke
`StdioServerTransport` merupakan jalur lama di SDK ini, meskipun suatu versi telah
dikonfigurasi. `legacy: "reject"` mencegah penggunaan jalur lama secara tidak sengaja.

Sumber: [Contoh registrasi TypeScript SDK v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
dan [titik masuk stdio modern](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Coba operasi yang sama dalam berbagai bahasa

Jika Anda sudah mengonfigurasi klien modern, kirim `server/discover`, lalu `tools/list`, dan panggil `add`
dengan `{"a": 2, "b": 3}`. Hasilnya seharusnya merepresentasikan `5`. SDK mungkin membungkus
hasil primitif secara berbeda, jadi periksa `content` dan, jika ada,
`structuredContent` alih-alih menganggap setiap SDK mengembalikan teks yang identik.
Kirim juga argumen nonnumerik dan pastikan argumen tersebut gagal, bukan menghasilkan
penjumlahan yang berhasil. Periksa versi yang didukung dalam discovery dan metadata
permintaan yang sebenarnya: proses yang berjalan saja tidak membuktikan protokol apa yang dilayaninya.

Keempat server inline menggunakan stdio dan menunggu input klien; menjalankan salah satunya di
terminal biasa tidak akan mencetak respons obrolan. Gunakan stdout hanya
untuk pesan MCP dan stderr untuk diagnostik. Jika klien tidak dapat memulai
server, periksa executable dan jalur absolut skrip atau DLL, direktori kerjanya,
serta versi SDK yang terpasang. Jika discovery gagal, pastikan
klien menggunakan `2026-07-28` alih-alih handshake inisialisasi yang lebih lama.
Periksa stderr server alih-alih berasumsi bahwa proses yang berjalan sedang
merespons. Untuk klien terpandu, lihat
[pelajaran klien](../03-GettingStarted/02-client/README.md).

## Keamanan dan otorisasi

MCP mencakup beberapa konsep dan mekanisme bawaan untuk mengelola keamanan dan otorisasi di seluruh protokol:

1. **Kontrol Izin Tool**:  
  Klien dapat menentukan tool mana yang boleh digunakan model untuk setiap permintaan atau alur kerja.
  Hal ini mengurangi paparan yang tidak disengaja kepada model, tetapi bukan kontrol
  akses sisi server. Server harus mengotorisasi pemanggil secara mandiri pada setiap permintaan.

2. **Autentikasi**:  
  Server jarak jauh yang dilindungi mengikuti spesifikasi otorisasi OAuth MCP.
  Validasi token bearer untuk resource yang dimaksud, dan bedakan
  autentikasi (siapa yang melakukan panggilan) dari otorisasi (apa yang boleh mereka lakukan).

3. **Validasi**:  
  Setiap tool menetapkan tipe dan batasan yang diharapkan, dan server harus memvalidasi
  argumen sebelum eksekusi. Validasi skema saja tidak mencegah injeksi:
  gunakan kueri database berparameter, API subprocess yang aman, dan batas jalur
  yang eksplisit dalam implementasi.

4. **Pembatasan Laju**:  
  Untuk mencegah penyalahgunaan dan memastikan penggunaan sumber daya server yang adil, server MCP dapat
  menerapkan pembatasan laju untuk pemanggilan tool dan akses resource. Batas laju dapat
  diterapkan per pengguna, kredensial, operasi, atau secara global.

Dengan menggabungkan mekanisme ini, MCP menyediakan fondasi yang aman untuk mengintegrasikan model bahasa dengan tool dan sumber data eksternal, sekaligus memberi pengguna dan pengembang kendali terperinci atas akses dan penggunaan.

## Pesan protokol dan alur komunikasi

Komunikasi MCP menggunakan pesan **JSON-RPC 2.0** terstruktur untuk memfasilitasi interaksi yang jelas dan andal antara host, klien, dan server. Protokol ini menetapkan pola pesan khusus untuk berbagai jenis operasi:

### Jenis pesan inti

#### Metadata permintaan dan discovery

- **Metadata per permintaan**: Setiap `2026-07-28` permintaan bersifat mandiri.
  Versi protokol dan kemampuan klien di `_meta` wajib disertakan. Identitas
  klien (`clientInfo`) bersifat SHOULD: contoh dalam kursus ini mengirimkannya sebagai
  konvensi dan menerima permintaan tanpa menyertakannya. Ketiganya merupakan pernyataan klien
  yang dinyatakan sendiri, bukan autentikasi; jangan pernah mengotorisasi permintaan berdasarkan
  hal-hal tersebut. Langkah `identity-is-optional` dalam
  [transkrip wire 3.17](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  menguji hal ini.
- **`server/discover` Permintaan**: Mengambil versi protokol yang didukung, identitas server,
  kemampuan, dan ekstensi saat klien membutuhkannya.
- **Header Streamable HTTP**: Permintaan HTTP menyertakan `MCP-Protocol-Version` dan
  `Mcp-Method`; `tools/call`, `resources/read`, serta `prompts/get` juga menyertakan
  `Mcp-Name`, yang cocok dengan `name` resource `uri`atau isi permintaan. Header protokol
  harus cocok dengan metadata versi dalam isi permintaan.

Handshake dan ID sesi tingkat protokol `initialize`/`notifications/initialized` termasuk dalam
revisi protokol terdahulu dan bukan bagian dari MCP `2026-07-28`.

#### Pesan discovery

- **`tools/list` Permintaan**: Menemukan tool yang tersedia dari server
- **`resources/list` Permintaan**: Mencantumkan resource yang tersedia (sumber data)
- **`prompts/list` Permintaan**: Mengambil templat prompt yang tersedia

#### Pesan eksekusi

- **`tools/call` Permintaan**: Menjalankan tool tertentu dengan parameter yang diberikan
- **`resources/read` Permintaan**: Mengambil konten dari resource tertentu
- **`prompts/get` Permintaan**: Mengambil templat prompt dengan parameter opsional

#### Permintaan input sisi klien

- **`elicitation/create`**: Server meminta input pengguna melalui klien
  saat memproses permintaan klien.
- **`sampling/createMessage`**: Permintaan server untuk penyelesaian LLM yang sudah tidak digunakan.
- **`roots/list`**: Permintaan server untuk akar sistem berkas klien yang sudah tidak digunakan.

Dalam `2026-07-28`, permintaan input server-ke-klien menggunakan pola
`InputRequiredResult` beberapa putaran bolak-balik, bukan mengandalkan sesi persisten.

#### Pesan notifikasi

Notifikasi perubahan memerlukan permintaan `subscriptions/listen` yang didukung dengan
filter opt-in yang sesuai dan pengakuan. Notifikasi tidak disiarkan
ke setiap klien yang terhubung:

- **`notifications/tools/list_changed`**: Server memberi tahu klien tentang perubahan tool
- **`notifications/resources/list_changed`**: Server memberi tahu klien tentang perubahan resource  
- **`notifications/prompts/list_changed`**: Server memberi tahu klien tentang perubahan prompt

Notifikasi kemajuan yang tercakup dalam permintaan `notifications/progress` memerlukan token kemajuan dari
klien dan tetap terkait dengan permintaan asalnya, bukan aliran
langganan perubahan. Hasil discovery, daftar, dan pembacaan resource yang dapat disimpan dalam cache setelah selesai
memerlukan `ttlMs` serta `cacheScope`; gunakan
masa berlaku yang diumumkan dan pisahkan cache privat berdasarkan konteks otorisasi, bukan hanya berdasarkan
pengguna. Jangan menyimpan hasil sementara MRTR atau hasil percobaan ulang yang membawa
`inputResponses` atau `requestState`. Lihat
[langganan](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
dan [penyimpanan dalam cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Struktur pesan

Semua pesan MCP mengikuti format JSON-RPC 2.0 dengan:

- **Pesan Permintaan**: Menyertakan `id` dan `method`; permintaan MCP modern juga mewajibkan `params._meta`, meskipun JSON-RPC dasar menjadikan `params` opsional
- **Pesan Respons**: Menyertakan `id` dan salah satu dari `result` atau `error`  
- **Pesan Notifikasi**: Menyertakan `method` dan secara opsional `params` (tidak ada `id` atau respons yang diharapkan)

Objek hasil yang berhasil juga memerlukan `resultType`: `"complete"` untuk hasil akhir
atau `"input_required"` untuk hasil sementara MRTR. Perlakukan
`resultType` yang tidak ada sebagai `"complete"` hanya dari server yang menggunakan revisi protokol lebih lama; server 2026-07-28 WAJIB mengirimkannya. Klien WAJIB menganggap
nilai yang tidak dikenalnya tidak valid. Kesalahan protokol
`resultType` adalah
JSON-RPC; kegagalan eksekusi tool bisa berupa hasil tool yang selesai dengan `error`. Jangan menganggap keduanya sebagai keluaran yang berhasil.
Kesalahan protokol `isError: true`menggunakan JSON-RPC

Komunikasi terstruktur ini memastikan interaksi yang andal, dapat dilacak, dan dapat diperluas untuk mendukung skenario tingkat lanjut seperti pembaruan waktu nyata, perangkaian tool, dan penanganan kesalahan yang tangguh.

### Ekstensi Tasks

Dalam MCP `2026-07-28`, Tasks adalah ekstensi resmi, bukan fitur inti
eksperimental. Ekstensi ini menggunakan `tasks/get`, `tasks/update`yang didesain ulang, dan
`tasks/cancel` siklus hidup; `tasks/list` dihapus. API Tasks eksperimental
`2025-11-25` tidak kompatibel ke belakang dengan ekstensi ini. Lihat
[Perubahan dalam MCP: Spesifikasi 2026-07-28](./mcp-2026-07-28.md).

**Tasks** menyediakan pembungkus eksekusi persisten untuk pengambilan hasil yang ditangguhkan dan
pelacakan status:

- **Operasi Berdurasi Panjang**: Melacak komputasi mahal, otomatisasi alur kerja, dan pemrosesan batch
- **Hasil yang Ditangguhkan**: Memeriksa status tugas dan mengambil hasil saat operasi selesai
- **Pelacakan Status**: Memantau kemajuan tugas melalui status siklus hidup yang ditentukan
- **Operasi Multi-Langkah**: Mendukung alur kerja kompleks yang mencakup banyak interaksi

Tasks membungkus permintaan MCP standar untuk mengaktifkan pola eksekusi asinkron bagi operasi yang tidak dapat segera diselesaikan.

## Poin-poin utama

- **Arsitektur**: MCP menggunakan arsitektur klien-server, dengan host yang mengelola beberapa koneksi klien ke server
- **Partisipan**: Ekosistem ini mencakup host (aplikasi AI), klien (konektor protokol), dan server (penyedia kemampuan)
- **Mekanisme Transportasi**: Komunikasi mendukung stdio (lokal) dan Streamable
  HTTP (jarak jauh); `2026-07-28` menghapus aliran peristiwa GET mandiri
- **Primitif Inti**: Server mengekspos tool (fungsi yang dapat dieksekusi), resource (sumber data), dan prompt (templat)
- **Primitif Klien**: Elicitation mendukung input pengguna, sedangkan Sampling dan
  Roots dipertahankan hanya sebagai fitur kompatibilitas yang sudah tidak digunakan
- **Ekstensi**: Ekstensi Tasks resmi menyediakan eksekusi persisten
  untuk operasi berdurasi panjang
- **Fondasi Protokol**: Dibangun di atas JSON-RPC 2.0 dengan pembuatan versi berbasis tanggal
  (saat ini: `2026-07-28`)
- **Kemampuan Waktu Nyata**: Mendukung langganan perubahan opt-in dan notifikasi kemajuan yang tercakup dalam permintaan
- **Mengutamakan Keamanan**: Persetujuan eksplisit pengguna, perlindungan privasi data, dan transportasi aman merupakan persyaratan inti

## Latihan

Berlatih tanpa memasang apa pun:

1. Seorang pengguna meminta asisten menjumlahkan 2 dan 3. Identifikasi host, klien, server,
   tool, input, dan hasil dalam skenario ini.
2. Sebutkan satu tindakan yang harus dilakukan host sebelum pemanggilan tool yang berdampak penting.
3. Rancang tool yang berguna dalam bidang Anda. Tuliskan namanya, parameter input,
   keluaran yang diharapkan, dan situasi saat model mungkin menyarankannya.

**Periksa jawaban Anda:** Aplikasi asisten adalah host, komponen MCP-nya
adalah klien, dan program kalkulator adalah server. Tool-nya `add` menerima
sebagai input `2` dan `3` mengembalikan `5`. Host harus menampilkan tindakan tersebut dan meminta
konfirmasi jika tindakan itu sensitif atau berdampak penting; server tetap harus
mengotorisasi permintaan. Jawaban untuk tool buatan Anda akan bervariasi.

---

## Selanjutnya

Lanjutkan ke [revisi 2026-07-28](./mcp-2026-07-28.md) untuk memahami
model permintaan saat ini dan mengenali contoh-contoh lama. Lalu buat
[server pertama](../03-GettingStarted/01-first-server/README.md).
[Pelajaran keamanan](../02-Security/README.md) mengikuti rangkaian praktik langsung pengantar
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->