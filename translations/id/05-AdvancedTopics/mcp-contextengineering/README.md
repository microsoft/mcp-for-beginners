# Rekayasa konteks dalam ekosistem MCP

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Contoh konteks yang dapat dijalankan menggunakan Python **3.13.17** dan
`mcp` SDK **2.3.0**, yang dipatok di [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Tahap 5 · Lanjutan · Estimasi 60–120 menit**, tidak termasuk penyiapan, pengunduhan,
dan penyediaan cloud. Selesaikan [Modul 09](../../09-CaseStudy/README.md)
dan [pelajaran konteks eksplisit](../mcp-root-contexts/README.md).
Tokenisasi membagi teks menjadi unit-unit yang diproses model; token tidak selalu
berkorespondensi satu banding satu dengan kata.

MCP tidak secara implisit mempertahankan percakapan atau memulai sesi protokol.
Teruskan konteks yang dipilih melalui argumen alat atau URI sumber daya, dan gunakan
handle yang diotorisasi dan diterbitkan server untuk status aplikasi lintas pemanggilan. Pelajaran
[konteks eksplisit](../mcp-root-contexts/README.md) menunjukkan alternatif
untuk Roots yang sudah usang. Log operasional dikirim ke stderr atau
OpenTelemetry, bukan ke kapabilitas Logging protokol yang sudah usang.

## Ikhtisar

Rekayasa konteks adalah konsep yang sedang berkembang di bidang AI yang mengkaji cara informasi disusun, disampaikan, dan dipertahankan sepanjang interaksi antara klien dan layanan AI. Seiring berkembangnya ekosistem Model Context Protocol (MCP) , pemahaman tentang cara mengelola konteks secara efektif menjadi semakin penting. Modul ini memperkenalkan konsep rekayasa konteks dan mengkaji potensi penerapannya dalam implementasi MCP.

## Tujuan Pembelajaran

Di akhir modul ini, Anda akan mampu:

- Memahami konsep rekayasa konteks yang sedang berkembang dan potensi perannya dalam aplikasi MCP
- Mengidentifikasi tantangan utama dalam pengelolaan konteks yang ditangani oleh desain protokol MCP
- Mengeksplorasi teknik untuk meningkatkan kinerja model melalui penanganan konteks yang lebih baik
- Mempertimbangkan pendekatan untuk mengukur dan mengevaluasi efektivitas konteks
- Menerapkan konsep-konsep yang sedang berkembang ini untuk meningkatkan pengalaman AI melalui kerangka kerja MCP

## Pengantar Rekayasa Konteks

Rekayasa konteks adalah konsep yang sedang berkembang dan berfokus pada perancangan serta pengelolaan aliran informasi antara pengguna, aplikasi, dan model AI secara sengaja. Tidak seperti bidang yang sudah mapan, seperti rekayasa prompt, rekayasa konteks masih dirumuskan oleh para praktisi saat mereka berupaya mengatasi tantangan unik dalam menyediakan informasi yang tepat bagi model AI pada saat yang tepat.

Seiring berkembangnya model bahasa besar (LLM) , pentingnya konteks semakin nyata. Kualitas, relevansi, dan struktur konteks yang kita berikan berdampak langsung pada keluaran model. Rekayasa konteks mengkaji hubungan ini dan berupaya mengembangkan prinsip-prinsip untuk pengelolaan konteks yang efektif.

> "Pada 2025, model-model yang ada sangat cerdas. Namun, bahkan manusia terpintar pun tidak akan dapat bekerja secara efektif tanpa konteks tentang apa yang diminta untuk mereka lakukan... 'Rekayasa konteks' adalah tingkat berikutnya dari rekayasa prompt. Ini tentang melakukannya secara otomatis dalam sistem dinamis." — Walden Yan, Cognition AI

Rekayasa konteks dapat mencakup:

1. **Pemilihan Konteks**: Menentukan informasi yang relevan untuk tugas tertentu
2. **Penataan Konteks**: Mengatur informasi untuk memaksimalkan pemahaman model
3. **Penyampaian Konteks**: Mengoptimalkan cara dan waktu penyampaian informasi kepada model
4. **Pemeliharaan Konteks**: Mengelola status dan perubahan konteks dari waktu ke waktu
5. **Evaluasi Konteks**: Mengukur dan meningkatkan efektivitas konteks

Bidang-bidang fokus ini sangat relevan bagi ekosistem MCP, yang menyediakan cara terstandardisasi bagi aplikasi untuk memberikan konteks kepada LLM.


## Sudut Pandang Perjalanan Konteks

Salah satu cara untuk memvisualisasikan rekayasa konteks adalah dengan menelusuri perjalanan informasi melalui sistem MCP:

```mermaid
graph LR
    A[User Input] --> B[Context Assembly]
    B --> C[Model Processing]
    C --> D[Response Generation]
    D --> E[State Management]
    E -->|Next Interaction| A
    
    style A fill:#A8D5BA,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#7FB3D5,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#C39BD3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

### Tahapan Utama dalam Perjalanan Konteks:

1. **Masukan Pengguna**: Informasi mentah dari pengguna (teks, gambar, dokumen)
2. **Perakitan Konteks**: Menggabungkan masukan pengguna dengan konteks sistem, riwayat percakapan, dan informasi lain yang diambil
3. **Pemrosesan Model**: Model AI memproses konteks yang telah dirakit
4. **Pembuatan Respons**: Model menghasilkan keluaran berdasarkan konteks yang diberikan
5. **Pengelolaan Status**: Sistem memperbarui status internalnya berdasarkan interaksi

Sudut pandang ini menyoroti sifat dinamis konteks dalam sistem AI dan memunculkan pertanyaan penting tentang cara terbaik mengelola informasi di setiap tahap.

## Prinsip Rekayasa Konteks yang Sedang Berkembang

Seiring terbentuknya bidang rekayasa konteks, beberapa prinsip awal mulai muncul dari kalangan praktisi. Prinsip-prinsip ini dapat membantu menentukan pilihan implementasi MCP:

### Prinsip 1: Bagikan konteks yang relevan dan diotorisasi

Pastikan bukti yang diperlukan untuk mengambil keputusan tetap konsisten di antara komponen-komponen
yang berwenang mengambil keputusan tersebut. Jangan membagikan seluruh riwayat, kredensial,
atau dokumen pribadi hanya untuk menghindari fragmentasi. Pilih bukti yang relevan,
pertahankan asal-usulnya, dan tegakkan izin setiap penerima.

```mermaid
graph TD
    subgraph "Fragmented Context Approach"
    A1[Agent 1] --- C1[Context 1]
    A2[Agent 2] --- C2[Context 2]
    A3[Agent 3] --- C3[Context 3]
    end
    
    subgraph "Unified Context Approach"
    B1[Agent] --- D1[Authorized shared evidence]
    end
    
    style A1 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A2 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A3 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B1 fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C1 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C2 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C3 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D1 fill:#D7BDE2,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Dalam aplikasi MCP, teruskan kumpulan bukti eksplisit melintasi batas-batas yang
diotorisasi. Konsistensi tidak mengesampingkan prinsip hak akses minimum.

### Prinsip 2: Sadari bahwa tindakan mengandung keputusan tersirat

Setiap tindakan yang diambil model mengandung keputusan tersirat tentang cara menafsirkan konteks. Ketika beberapa komponen bertindak berdasarkan konteks yang berbeda, keputusan tersirat ini dapat bertentangan dan menghasilkan keluaran yang tidak konsisten.

Prinsip ini memiliki implikasi penting bagi aplikasi MCP:
- Utamakan pemrosesan linear untuk tugas kompleks daripada eksekusi paralel dengan konteks yang terfragmentasi
- Berikan kepada setiap titik pengambilan keputusan informasi relevan yang diizinkan untuk dibacanya
- Pertahankan keputusan sebelumnya dan pengenal sumber tanpa meneruskan rahasia

### Prinsip 3: Seimbangkan Kedalaman Konteks dengan Batasan Jendela

Seiring makin panjangnya percakapan dan proses, jendela konteks pada akhirnya akan meluap. Rekayasa konteks yang efektif mengkaji pendekatan untuk mengelola ketegangan antara konteks yang menyeluruh dan keterbatasan teknis.

Pendekatan yang sedang dijajaki meliputi:
- Kompresi konteks yang mempertahankan informasi penting sekaligus mengurangi penggunaan token
- Pemuatan konteks secara bertahap berdasarkan relevansinya dengan kebutuhan saat ini
- Perangkuman interaksi sebelumnya sambil mempertahankan keputusan dan fakta utama

## Tantangan Konteks dan Desain Protokol MCP

Model Context Protocol (MCP) dirancang dengan mempertimbangkan tantangan unik dalam pengelolaan konteks. Memahami tantangan ini membantu menjelaskan aspek-aspek utama desain protokol MCP:


### Tantangan 1: Batasan Jendela Konteks
Sebagian besar model AI memiliki ukuran jendela konteks yang tetap, sehingga membatasi jumlah informasi yang dapat diproses sekaligus.

**Respons Desain MCP:** 
- Protokol ini mendukung konteks terstruktur berbasis sumber daya yang dapat dirujuk secara efisien
- Sumber daya dapat dipaginasi dan dimuat secara bertahap

### Tantangan 2: Penentuan Relevansi
Menentukan informasi mana yang paling relevan untuk disertakan dalam konteks merupakan hal yang sulit.

**Respons Desain MCP:**
- Peralatan yang fleksibel memungkinkan pengambilan informasi secara dinamis berdasarkan kebutuhan
- Prompt terstruktur memungkinkan pengaturan konteks yang konsisten

### Tantangan 3: Persistensi Konteks
Pengelolaan status lintas interaksi memerlukan pelacakan konteks yang cermat.

**Respons Desain MCP:**
- Tidak ada sesi protokol atau riwayat percakapan implisit
- Status aplikasi eksplisit yang diteruskan sebagai argumen atau handle terotorisasi
- Otorisasi ulang, kedaluwarsa, dan pencabutan saat menyelesaikan handle tersimpan

### Tantangan 4: Konteks Multimodal
Berbagai jenis data (teks, gambar, data terstruktur) memerlukan penanganan yang berbeda.

**Respons Desain MCP:**
- Desain protokol mengakomodasi berbagai jenis konten
- Representasi informasi multimodal yang terstandardisasi

### Tantangan 5: Keamanan dan Privasi
Konteks sering kali berisi informasi sensitif yang harus dilindungi.

**Respons Desain MCP:**
- Batasan yang jelas antara tanggung jawab klien dan server
- Opsi pemrosesan lokal untuk meminimalkan paparan data

Memahami tantangan ini dan cara MCP menanganinya memberikan landasan untuk menjelajahi teknik rekayasa konteks yang lebih lanjut.

## Pendekatan Rekayasa Konteks yang Sedang Berkembang

Seiring berkembangnya bidang rekayasa konteks, beberapa pendekatan yang menjanjikan mulai muncul. Pendekatan ini mencerminkan pemikiran saat ini, bukan praktik terbaik yang sudah mapan, dan kemungkinan akan berkembang seiring bertambahnya pengalaman kita dengan implementasi MCP.

### 1. Pemrosesan Linear Satu Alur

Berbeda dengan arsitektur multiagen yang mendistribusikan konteks, beberapa praktisi mendapati bahwa pemrosesan linear satu alur menghasilkan hasil yang lebih konsisten. Hal ini selaras dengan prinsip mempertahankan konteks yang terpadu.
Diagram berikut menunjukkan tugas yang melewati tiga tahap pemrosesan
berurutan sebelum menghasilkan suatu keluaran.

```mermaid
graph TD
    A[Task Start] --> B[Process Step 1]
    B --> C[Process Step 2]
    C --> D[Process Step 3]
    D --> E[Result]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Pemrosesan linear memungkinkan setiap tahap menerima hasil dari tahap sebelumnya. Apakah cara ini
lebih andal atau efisien daripada pemrosesan paralel bergantung pada tugasnya;
bandingkan kedua pendekatan dengan set evaluasi yang sama.

### 2. Pemecahan dan Pemrioritasan Konteks

Memecah konteks besar menjadi bagian-bagian yang mudah dikelola dan memprioritaskan hal yang paling penting.

Mulailah dengan [server konteks](../../../../05-AdvancedTopics/samples/advanced_server.py) dan
[klien](../../../../05-AdvancedTopics/samples/advanced_client.py). Server menyediakan
katalog yang diizinkan dan templat sumber daya dokumen; klien memilih dokumen dan
meneruskan handle eksplisit antar-pemanggilan alat. Fixture ini tidak menerapkan pemecahan, pemeringkatan, atau pembuatan konten.

Untuk korpus yang lebih besar, otorisasi dokumen sebelum memeringkatnya, pecah menjadi
bagian-bagian terbatas, beri peringkat berdasarkan kueri, dan pertahankan pengenal sumber saat
merakit konteks yang dipilih. Ukur perolehan kembali dan penggunaan token dengan
set evaluasi tetap. Ini adalah logika pengambilan pada aplikasi, bukan
kapabilitas MCP. Bagikan hanya konteks yang relevan dan diotorisasi, bukan setiap
dokumen yang tersedia.

Dari `05-AdvancedTopics`, jalankan contoh berikut:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Fixture ini menggunakan dokumen lokal publik; fixture ini tidak mengkueri indeks pengambilan
langsung atau mengevaluasi keluaran model. Untuk menilai hal-hal tersebut secara terpisah, konfigurasikan
penyedia dan bandingkan hasilnya dengan set data evaluasi.

Periksa keluaran untuk melihat entri katalog `security` dan `weather`, diikuti
dokumen cuaca yang dipilih dan ringkasan untuk pemula. Handle konteks
merujuk pada status yang disimpan di server; ini bukan kredensial atau sesi protokol.
Jika klien tidak dapat mengimpor `mcp`, aktifkan lingkungan dari
[penyiapan modul](../README.md#run-and-validate) lalu jalankan kembali.

Coba pertanyaan ini: jika pertanyaannya tentang cuaca, fixture mana yang sebaiknya Anda
pilih, dan apakah Anda perlu mengirim seluruh katalog sebagai konteks pribadi? Pilih
`weather` dan kirim hanya informasi yang relevan dan diotorisasi. Katalog ini bersifat
sintetis; memilihnya tidak membuktikan kualitas sistem pengambilan langsung.

### 3. Pemuatan Konteks Bertahap

Memuat konteks secara bertahap sesuai kebutuhan, alih-alih sekaligus.
Dalam diagram berikut, aplikasi mengirim permintaan awal, server
mengajukan pertanyaan kepada model dengan konteks minimal, lalu, jika diperlukan, menambahkan konteks sebelum
mengembalikan respons akhir kepada pengguna.

```mermaid
sequenceDiagram
    participant User
    participant App
    participant MCP Server
    participant AI Model

    User->>App: Ask Question
    App->>MCP Server: Initial Request
    MCP Server->>AI Model: Minimal Context
    AI Model->>MCP Server: Initial Response
    
    alt Needs More Context
        MCP Server->>MCP Server: Identify Missing Context
        MCP Server->>MCP Server: Load Additional Context
        MCP Server->>AI Model: Enhanced Context
        AI Model->>MCP Server: Final Response
    end
    
    MCP Server->>App: Response
    App->>User: Answer
```

Pemuatan konteks bertahap dimulai dengan konteks minimal dan hanya menambahkannya saat diperlukan. Cara ini dapat mengurangi penggunaan token secara signifikan untuk kueri sederhana sekaligus mempertahankan kemampuan menangani pertanyaan kompleks.

### 4. Kompresi dan Peringkasan Konteks

Mengurangi ukuran konteks sambil mempertahankan informasi penting.

```mermaid
graph TD
    A[Full Context] --> B[Compression Model]
    B --> C[Compressed Context]
    C --> D[Main Processing Model]
    D --> E[Response]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Kompresi konteks berfokus pada:
- Menghapus informasi yang berulang
- Meringkas konten yang panjang
- Mengekstrak fakta dan detail utama
- Mempertahankan unsur konteks yang penting
- Mengoptimalkan efisiensi penggunaan token

Pendekatan ini khususnya bermanfaat untuk mempertahankan percakapan panjang dalam batas jendela konteks atau memproses dokumen besar secara efisien. Beberapa praktisi menggunakan model khusus untuk mengompresi konteks dan meringkas riwayat percakapan.


## Pertimbangan Eksploratif Rekayasa Konteks

Saat mengeksplorasi bidang rekayasa konteks yang sedang berkembang, ada beberapa pertimbangan yang perlu diingat ketika bekerja dengan implementasi MCP. Ini bukan praktik terbaik yang bersifat preskriptif, melainkan bidang eksplorasi yang dapat menghasilkan peningkatan untuk kasus penggunaan spesifik Anda.

### Pertimbangkan Tujuan Konteks Anda

Sebelum menerapkan solusi pengelolaan konteks yang kompleks, jelaskan dengan gamblang apa yang ingin Anda capai:
- Informasi spesifik apa yang dibutuhkan model agar berhasil?
- Informasi mana yang penting dan mana yang hanya pelengkap?
- Apa batasan kinerja Anda (latensi, batas token, biaya)?

### Jelajahi Pendekatan Konteks Berlapis

Beberapa praktisi berhasil dengan konteks yang disusun dalam lapisan konseptual:
- **Lapisan Inti**: Informasi penting yang selalu dibutuhkan model
- **Lapisan Situasional**: Konteks khusus untuk interaksi saat ini
- **Lapisan Pendukung**: Informasi tambahan yang mungkin berguna
- **Lapisan Cadangan**: Informasi yang hanya diakses saat diperlukan

### Telusuri Strategi Pengambilan

Efektivitas konteks Anda sering kali bergantung pada cara Anda mengambil informasi:
Embedding adalah representasi numerik yang digunakan untuk membandingkan kemiripan semantik.

- Pencarian semantik dan embedding untuk menemukan informasi yang relevan secara konseptual
- Pencarian berbasis kata kunci untuk detail faktual tertentu
- Pendekatan hibrida yang menggabungkan beberapa metode pengambilan
- Pemfilteran metadata untuk mempersempit cakupan berdasarkan kategori, tanggal, atau sumber

### Bereksperimenlah dengan Koherensi Konteks

Struktur dan alur konteks Anda dapat memengaruhi pemahaman model:
- Mengelompokkan informasi yang berkaitan
- Menggunakan pemformatan dan pengaturan yang konsisten
- Mempertahankan urutan logis atau kronologis jika sesuai
- Menghindari informasi yang saling bertentangan

### Pertimbangkan Kompromi Arsitektur Multiagen

Meskipun arsitektur multiagen populer di banyak kerangka kerja AI, arsitektur ini membawa tantangan signifikan dalam pengelolaan konteks:
- Fragmentasi konteks dapat menyebabkan keputusan yang tidak konsisten di antara agen
- Pemrosesan paralel dapat menimbulkan konflik yang sulit diselaraskan
- Biaya komunikasi antaragen dapat mengimbangi peningkatan kinerja
- Pengelolaan status yang kompleks diperlukan untuk mempertahankan koherensi

Dalam banyak kasus, pendekatan agen tunggal dengan pengelolaan konteks menyeluruh dapat menghasilkan hasil yang lebih andal daripada beberapa agen khusus dengan konteks yang terfragmentasi.

### Kembangkan Metode Evaluasi

Untuk meningkatkan rekayasa konteks dari waktu ke waktu, pertimbangkan cara mengukur keberhasilan:
- Pengujian/A/B terhadap berbagai struktur konteks
- Memantau penggunaan token dan waktu respons
- Melacak kepuasan pengguna dan tingkat penyelesaian tugas
- Menganalisis kapan dan mengapa strategi konteks gagal

Pertimbangan ini mencerminkan bidang eksplorasi aktif dalam rekayasa konteks. Seiring matangnya bidang ini, pola dan praktik yang lebih pasti kemungkinan akan muncul.

## Mengukur Efektivitas Konteks: Kerangka Kerja yang Terus Berkembang

Seiring munculnya rekayasa konteks sebagai sebuah konsep, para praktisi mulai menjajaki cara mengukur efektivitasnya. Belum ada kerangka kerja yang mapan, tetapi berbagai metrik sedang dipertimbangkan untuk membantu memandu pekerjaan di masa mendatang.

### Dimensi Pengukuran Potensial


#### 1. Pertimbangan Efisiensi Masukan

- **Rasio Konteks terhadap Respons**: Berapa banyak konteks yang dibutuhkan dibandingkan dengan ukuran respons?
- **Pemanfaatan Token**: Berapa persen token konteks yang diberikan tampaknya memengaruhi respons?
- **Pengurangan Konteks**: Seberapa efektif informasi mentah dapat dikompresi?

#### 2. Pertimbangan Kinerja

- **Dampak terhadap Latensi**: Bagaimana pengelolaan konteks memengaruhi waktu respons?
- **Efisiensi Token**: Apakah penggunaan token kita sudah dioptimalkan secara efektif?
- **Presisi Pengambilan**: Seberapa relevan informasi yang diambil?
- **Pemanfaatan Sumber Daya**: Sumber daya komputasi apa yang diperlukan?

#### 3. Pertimbangan Kualitas

- **Relevansi Respons**: Seberapa baik respons menjawab kueri?
- **Akurasi Faktual**: Apakah pengelolaan konteks meningkatkan kebenaran faktual?
- **Konsistensi**: Apakah respons konsisten untuk kueri yang serupa?
- **Tingkat Halusinasi**: Apakah konteks yang lebih baik mengurangi halusinasi model?

#### 4. Pertimbangan Pengalaman Pengguna

- **Tingkat Pertanyaan Lanjutan**: Seberapa sering pengguna memerlukan klarifikasi?
- **Penyelesaian Tugas**: Apakah pengguna berhasil mencapai tujuan mereka?
- **Indikator Kepuasan**: Bagaimana pengguna menilai pengalaman mereka?

### Pendekatan Eksploratif untuk Pengukuran

Saat bereksperimen dengan rekayasa konteks dalam implementasi MCP, pertimbangkan pendekatan eksploratif berikut:

1. **Perbandingan Dasar**: Tetapkan tolok ukur dasar dengan pendekatan konteks sederhana sebelum menguji metode yang lebih canggih

2. **Perubahan Bertahap**: Ubah satu aspek pengelolaan konteks pada satu waktu untuk mengisolasi dampaknya

3. **Evaluasi yang Berpusat pada Pengguna**: Gabungkan metrik kuantitatif dengan umpan balik kualitatif dari pengguna

4. **Analisis Kegagalan**: Periksa kasus ketika strategi konteks gagal untuk memahami kemungkinan perbaikannya

5. **Penilaian Multidimensi**: Pertimbangkan kompromi antara efisiensi, kualitas, dan pengalaman pengguna

Pendekatan pengukuran yang eksperimental dan multifaset ini selaras dengan sifat rekayasa konteks yang masih berkembang.

## Pemikiran Penutup

Rekayasa konteks adalah bidang eksplorasi yang sedang berkembang dan mungkin terbukti penting bagi aplikasi MCP yang efektif. Dengan mempertimbangkan secara cermat bagaimana informasi mengalir melalui sistem, Anda berpotensi menciptakan pengalaman AI yang lebih efisien, akurat, dan bermanfaat bagi pengguna.

Teknik dan pendekatan yang diuraikan dalam modul ini merupakan gagasan awal di bidang ini, bukan praktik yang sudah mapan. Rekayasa konteks mungkin berkembang menjadi disiplin yang lebih terdefinisi seiring evolusi kemampuan AI dan semakin mendalamnya pemahaman kita. Untuk saat ini, eksperimen yang disertai pengukuran cermat tampaknya menjadi pendekatan yang paling produktif.

## Arah Potensial di Masa Depan

Bidang rekayasa konteks masih berada pada tahap awal, tetapi beberapa arah yang menjanjikan mulai muncul:

- Prinsip rekayasa konteks mungkin berdampak signifikan pada kinerja model, efisiensi, pengalaman pengguna, dan keandalan
- Pendekatan satu alur dengan pengelolaan konteks yang menyeluruh mungkin mengungguli arsitektur multi-agen untuk banyak kasus penggunaan
- Model khusus untuk kompresi konteks mungkin menjadi komponen standar dalam alur kerja AI
- Ketegangan antara kelengkapan konteks dan batasan token kemungkinan akan mendorong inovasi dalam penanganan konteks
- Seiring model menjadi lebih mampu berkomunikasi secara efisien seperti manusia, kolaborasi multi-agen yang sesungguhnya mungkin semakin layak dilakukan
- Implementasi MCP mungkin berkembang untuk menstandardisasi pola pengelolaan konteks yang muncul dari eksperimen saat ini

Diagram berikut menggambarkan sebuah siklus: eksplorasi menghasilkan
pola yang mulai muncul, validasi menghasilkan praktik yang mapan, penerapan menghadirkan tantangan baru,
dan inovasi membawa kembali ke eksplorasi.

```mermaid
graph TD
    A[Early Explorations] -->|Experimentation| B[Emerging Patterns]
    B -->|Validation| C[Established Practices]
    C -->|Application| D[New Challenges]
    D -->|Innovation| A
    
    style A fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F4D03F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

## Sumber Daya

### Sumber Daya Resmi MCP
- [Situs Web Model Context Protocol](https://modelcontextprotocol.io/)
- [Spesifikasi Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [Dokumentasi MCP](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [SDK MCP Python](https://github.com/modelcontextprotocol/python-sdk)
- [SDK MCP TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Alat pengujian visual untuk server MCP

### Artikel Rekayasa Konteks
- [Jangan Membangun Multi-Agen: Prinsip Rekayasa Konteks](https://cognition.ai/blog/dont-build-multi-agents) - Wawasan Walden Yan tentang prinsip rekayasa konteks
- [Panduan Praktis untuk Membangun Agen](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - Panduan OpenAI tentang desain agen yang efektif
- [Membangun Agen yang Efektif](https://www.anthropic.com/engineering/building-effective-agents) - Pendekatan Anthropic untuk pengembangan agen

### Penelitian Terkait
- [Augmentasi Pengambilan Dinamis untuk Model Bahasa Besar](https://arxiv.org/abs/2310.01487) - Penelitian tentang pendekatan pengambilan dinamis
- [Hilang di Tengah: Cara Model Bahasa Menggunakan Konteks Panjang](https://arxiv.org/abs/2307.03172) - Penelitian penting tentang pola pemrosesan konteks
- [Pembuatan Gambar Hierarkis yang Dikondisikan Teks dengan CLIP Latents](https://arxiv.org/abs/2204.06125) - Makalah DALL-E 2 dengan wawasan tentang penataan konteks
- [Mengeksplorasi Peran Konteks dalam Arsitektur Model Bahasa Besar](https://aclanthology.org/2023.findings-emnlp.124/) - Penelitian terbaru tentang penanganan konteks
- [Kolaborasi Multi-Agen: Sebuah Tinjauan](https://arxiv.org/abs/2304.03442) - Penelitian tentang sistem multi-agen dan tantangannya

### Sumber Daya Tambahan
- [Kelola riwayat percakapan dan jendela konteks](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: Pemilihan komunitas dinamis](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Dokumentasi Semantic Kernel](https://github.com/microsoft/semantic-kernel)
- [Microsoft Foundry Toolkit untuk Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Selanjutnya 

**Sebelumnya:** [Integrasi agen Foundry](../mcp-foundry-agent-integration/README.md) ·
**Berikutnya:** [Transportasi kustom MCP](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->