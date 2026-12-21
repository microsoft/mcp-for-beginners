# Kejuruteraan konteks dalam ekosistem MCP

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Contoh konteks boleh laksana menggunakan Python **3.13.17** dan
`mcp` SDK **2.3.0**, yang dipinkan dalam [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Peringkat 5 · Lanjutan · Anggaran 60–120 minit**, tidak termasuk persediaan, muat turun,
dan penyediaan awan. Lengkapkan [Modul 09](../../09-CaseStudy/README.md)
dan [pelajaran konteks eksplisit](../mcp-root-contexts/README.md).
Pengekalan token memecahkan teks kepada unit yang diproses oleh model; token tidak semestinya
sepadan satu dengan satu dengan perkataan.

MCP tidak menyimpan perbualan atau memulakan sesi protokol secara tersirat.
Hantar konteks terpilih dalam argumen alat atau URI sumber, dan gunakan pemegang yang dibenarkan serta
dijana oleh pelayan untuk keadaan aplikasi merentas panggilan. Pelajaran
[konteks eksplisit](../mcp-root-contexts/README.md) menunjukkan alternatif
kepada Roots yang telah ditamatkan. Log operasi dihantar ke stderr atau
OpenTelemetry, bukannya ke keupayaan Logging protokol yang telah ditamatkan.

## Gambaran keseluruhan

Kejuruteraan konteks ialah konsep yang sedang berkembang dalam bidang AI, yang meneroka cara maklumat disusun, disampaikan dan dikekalkan sepanjang interaksi antara klien dengan perkhidmatan AI. Seiring perkembangan ekosistem Model Context Protocol (MCP) , pemahaman tentang cara mengurus konteks dengan berkesan menjadi semakin penting. Modul ini memperkenalkan konsep kejuruteraan konteks dan meneroka potensi penggunaannya dalam pelaksanaan MCP.

## Objektif Pembelajaran

Pada akhir modul ini, anda akan dapat:

- Memahami konsep kejuruteraan konteks yang sedang berkembang serta potensi peranannya dalam aplikasi MCP
- Mengenal pasti cabaran utama dalam pengurusan konteks yang ditangani oleh reka bentuk protokol MCP
- Meneroka teknik untuk meningkatkan prestasi model melalui pengendalian konteks yang lebih baik
- Mempertimbangkan pendekatan untuk mengukur dan menilai keberkesanan konteks
- Menggunakan konsep yang sedang berkembang ini untuk meningkatkan pengalaman AI melalui rangka kerja MCP

## Pengenalan kepada Kejuruteraan Konteks

Kejuruteraan konteks ialah konsep yang sedang berkembang dan berfokus pada reka bentuk serta pengurusan aliran maklumat secara sengaja antara pengguna, aplikasi dan model AI. Tidak seperti bidang yang sudah mantap seperti kejuruteraan prompt, kejuruteraan konteks masih ditakrifkan oleh pengamal yang berusaha menyelesaikan cabaran unik dalam membekalkan maklumat yang tepat kepada model AI pada masa yang tepat.

Seiring perkembangan model bahasa besar (LLM) , kepentingan konteks semakin ketara. Kualiti, kerelevanan dan struktur konteks yang kita berikan memberi kesan langsung kepada output model. Kejuruteraan konteks meneroka hubungan ini dan berusaha membangunkan prinsip untuk pengurusan konteks yang berkesan.

> "Pada tahun 2025, model yang ada sangat pintar. Namun, manusia yang paling bijak sekalipun tidak dapat melakukan tugas dengan berkesan tanpa konteks tentang perkara yang diminta... 'Kejuruteraan konteks' ialah tahap seterusnya dalam kejuruteraan prompt. Ia tentang melakukannya secara automatik dalam sistem dinamik." — Walden Yan, Cognition AI

Kejuruteraan konteks mungkin merangkumi:

1. **Pemilihan Konteks**: Menentukan maklumat yang relevan untuk tugasan tertentu
2. **Penstrukturan Konteks**: Menyusun maklumat untuk memaksimumkan pemahaman model
3. **Penyampaian Konteks**: Mengoptimumkan cara dan masa maklumat dihantar kepada model
4. **Penyelenggaraan Konteks**: Mengurus keadaan dan perkembangan konteks dari semasa ke semasa
5. **Penilaian Konteks**: Mengukur dan meningkatkan keberkesanan konteks

Bidang tumpuan ini amat relevan kepada ekosistem MCP, yang menyediakan cara piawai untuk aplikasi membekalkan konteks kepada LLM.


## Perspektif Perjalanan Konteks

Salah satu cara untuk menggambarkan kejuruteraan konteks adalah dengan menjejaki perjalanan maklumat melalui sistem MCP:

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

### Peringkat Utama dalam Perjalanan Konteks:

1. **Input Pengguna**: Maklumat mentah daripada pengguna (teks, imej, dokumen)
2. **Penghimpunan Konteks**: Menggabungkan input pengguna dengan konteks sistem, sejarah perbualan dan maklumat lain yang diperoleh
3. **Pemprosesan Model**: Model AI memproses konteks yang telah dihimpunkan
4. **Penjanaan Respons**: Model menghasilkan output berdasarkan konteks yang diberikan
5. **Pengurusan Keadaan**: Sistem mengemas kini keadaan dalamannya berdasarkan interaksi

Perspektif ini menonjolkan sifat dinamik konteks dalam sistem AI dan menimbulkan persoalan penting tentang cara terbaik mengurus maklumat pada setiap peringkat.

## Prinsip Kejuruteraan Konteks yang Sedang Berkembang

Apabila bidang kejuruteraan konteks mula terbentuk, beberapa prinsip awal mula muncul daripada kalangan pengamal. Prinsip ini mungkin membantu memaklumkan pilihan pelaksanaan MCP:

### Prinsip 1: Kongsi konteks yang relevan dan dibenarkan

Pastikan bukti yang diperlukan untuk sesuatu keputusan adalah konsisten merentas komponen yang
dibenarkan untuk membuat keputusan itu. Jangan kongsi keseluruhan sejarah, kelayakan,
atau dokumen peribadi semata-mata untuk mengelakkan pemecahan. Pilih bukti yang relevan,
kekalkan asal usulnya dan kuatkuasakan kebenaran setiap penerima.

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

Dalam aplikasi MCP, hantarkan himpunan bukti eksplisit merentasi sempadan yang
dibenarkan. Konsistensi tidak mengatasi prinsip keistimewaan minimum.

### Prinsip 2: Kenali Bahawa Tindakan Membawa Keputusan Tersirat

Setiap tindakan yang diambil oleh model merangkumi keputusan tersirat tentang cara mentafsir konteks. Apabila berbilang komponen bertindak berdasarkan konteks yang berbeza, keputusan tersirat ini boleh bercanggah lalu menghasilkan keputusan yang tidak konsisten.

Prinsip ini mempunyai implikasi penting terhadap aplikasi MCP:
- Utamakan pemprosesan linear bagi tugasan kompleks berbanding pelaksanaan selari dengan konteks yang berpecah
- Berikan setiap titik keputusan maklumat relevan yang dibenarkan untuk dibacanya
- Kekalkan keputusan terdahulu dan pengecam sumber tanpa memajukan rahsia

### Prinsip 3: Seimbangkan Kedalaman Konteks dengan Had Tetingkap

Apabila perbualan dan proses menjadi semakin panjang, tetingkap konteks akhirnya akan melimpah. Kejuruteraan konteks yang berkesan meneroka pendekatan untuk mengurus ketegangan antara konteks yang menyeluruh dengan batasan teknikal.

Antara pendekatan yang sedang diterokai termasuk:
- Pemampatan konteks yang mengekalkan maklumat penting sambil mengurangkan penggunaan token
- Pemuatan konteks secara berperingkat berdasarkan kerelevanan kepada keperluan semasa
- Peringkasan interaksi terdahulu sambil mengekalkan keputusan dan fakta utama

## Cabaran Konteks dan Reka Bentuk Protokol MCP

Model Context Protocol (MCP) direka bentuk dengan mengambil kira cabaran unik pengurusan konteks. Memahami cabaran ini membantu menjelaskan aspek utama reka bentuk protokol MCP:


### Cabaran 1: Had Tetingkap Konteks
Kebanyakan model AI mempunyai saiz tetingkap konteks yang tetap, lalu mengehadkan jumlah maklumat yang boleh diproses pada satu-satu masa.

**Respons Reka Bentuk MCP:** 
- Protokol ini menyokong konteks berstruktur berasaskan sumber yang boleh dirujuk dengan cekap
- Sumber boleh dipaginasi dan dimuatkan secara berperingkat

### Cabaran 2: Penentuan Kerelevanan
Menentukan maklumat yang paling relevan untuk disertakan dalam konteks adalah sukar.

**Respons Reka Bentuk MCP:**
- Peralatan yang fleksibel membolehkan maklumat diperoleh secara dinamik mengikut keperluan
- Prompt berstruktur membolehkan konteks disusun secara konsisten

### Cabaran 3: Pengekalan Konteks
Pengurusan keadaan merentas interaksi memerlukan penjejakan konteks yang teliti.

**Respons Reka Bentuk MCP:**
- Tiada sesi protokol atau sejarah perbualan tersirat
- Keadaan aplikasi eksplisit dihantar sebagai argumen atau pemegang yang dibenarkan
- Kebenaran semula, tamat tempoh dan pembatalan apabila pemegang tersimpan diselesaikan

### Cabaran 4: Konteks Berbilang Modal
Jenis data yang berbeza (teks, imej, data berstruktur) memerlukan pengendalian yang berbeza.

**Respons Reka Bentuk MCP:**
- Reka bentuk protokol menampung pelbagai jenis kandungan
- Perwakilan maklumat berbilang modal yang dipiawaikan

### Cabaran 5: Keselamatan dan Privasi
Konteks selalunya mengandungi maklumat sensitif yang mesti dilindungi.

**Respons Reka Bentuk MCP:**
- Sempadan yang jelas antara tanggungjawab klien dengan pelayan
- Pilihan pemprosesan setempat untuk meminimumkan pendedahan data

Memahami cabaran ini dan cara MCP menanganinya menjadi asas untuk meneroka teknik kejuruteraan konteks yang lebih maju.

## Pendekatan Kejuruteraan Konteks yang Sedang Berkembang

Seiring perkembangan bidang kejuruteraan konteks, beberapa pendekatan yang menjanjikan mula muncul. Pendekatan ini mencerminkan pemikiran semasa dan bukannya amalan terbaik yang telah mantap, dan berkemungkinan akan berubah apabila kita memperoleh lebih banyak pengalaman dengan pelaksanaan MCP.

### 1. Pemprosesan Linear Satu Aliran

Berbeza dengan seni bina berbilang ejen yang mengagihkan konteks, sesetengah pengamal mendapati pemprosesan linear satu aliran menghasilkan keputusan yang lebih konsisten. Ini selaras dengan prinsip mengekalkan konteks yang bersepadu.
Rajah berikut menunjukkan tugasan yang melalui tiga langkah pemprosesan
berurutan sebelum menghasilkan keputusan.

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

Pemprosesan linear membolehkan setiap langkah menerima hasil daripada langkah sebelumnya. Sama ada ia
lebih boleh dipercayai atau cekap berbanding pemprosesan selari bergantung pada tugasan;
bandingkan kedua-dua pendekatan menggunakan set penilaian yang sama.

### 2. Pengelompokan dan Pengutamaan Konteks

Memecahkan konteks besar kepada bahagian yang mudah diurus dan mengutamakan perkara yang paling penting.

Mulakan dengan [pelayan konteks](../../../../05-AdvancedTopics/samples/advanced_server.py) dan
[klien](../../../../05-AdvancedTopics/samples/advanced_client.py). Pelayan mendedahkan katalog yang dibenarkan dan templat sumber dokumen; klien memilih dokumen dan
menghantar pemegang eksplisit antara panggilan alat. Data contoh ini tidak melaksanakan pengelompokan, pemeringkatan atau penjanaan.
Untuk korpus yang lebih besar, benarkan dokumen sebelum membuat pemeringkatan, pecahkannya kepada

segmen yang terhad, susun kedudukannya berdasarkan pertanyaan dan kekalkan pengecam sumber semasa
menghimpunkan konteks yang dipilih. Ukur ingatan semula dan penggunaan token berbanding
set penilaian tetap. Ini ialah logik pemerolehan aplikasi, bukannya keupayaan MCP.
Kongsi hanya konteks yang relevan dan dibenarkan, bukan setiap
dokumen yang tersedia.
Dokumen.

Daripada `05-AdvancedTopics`, jalankan contoh ini:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Data contoh ini menggunakan dokumen awam setempat; ia tidak membuat pertanyaan kepada indeks pemerolehan langsung
atau menilai output model. Untuk menilai kedua-duanya secara berasingan, konfigurasikan
pembekal dan bandingkan hasilnya dengan set data penilaian.

Semak output untuk entri katalog `security` dan `weather`, diikuti
dokumen cuaca yang dipilih dan ringkasan untuk pemula. Pemegang konteks
merujuk kepada keadaan yang disimpan pada pelayan; ia bukan kelayakan atau sesi protokol.
Jika klien tidak dapat mengimport `mcp`, aktifkan persekitaran daripada
[persediaan modul](../README.md#run-and-validate) dan jalankannya semula.

Cuba semakan ini: jika soalan berkaitan cuaca, data contoh yang manakah patut anda
pilih, dan perlukah anda menghantar keseluruhan katalog sebagai konteks peribadi? Pilih
`weather` dan hantar hanya maklumat yang relevan serta dibenarkan. Katalog itu bersifat
sintetik; pemilihannya tidak membuktikan kualiti sistem pemerolehan langsung.

### 3. Pemuatan Konteks Berperingkat

Memuatkan konteks secara berperingkat apabila diperlukan, bukannya sekaligus.
Dalam rajah berikut, aplikasi menghantar permintaan awal, pelayan
bertanya kepada model menggunakan konteks minimum dan, jika perlu, menambahkan konteks sebelum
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

Pemuatan konteks berperingkat bermula dengan konteks minimum dan hanya menambahnya apabila perlu. Cara ini boleh mengurangkan penggunaan token dengan ketara untuk pertanyaan mudah, sambil mengekalkan keupayaan untuk mengendalikan soalan kompleks.

### 4. Pemampatan dan Peringkasan Konteks

Mengurangkan saiz konteks sambil mengekalkan maklumat penting.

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

Pemampatan konteks berfokus pada:
- Membuang maklumat berlebihan
- Meringkaskan kandungan yang panjang
- Mengekstrak fakta dan butiran utama
- Mengekalkan unsur konteks yang kritikal
- Mengoptimumkan kecekapan token

Pendekatan ini amat berguna untuk mengekalkan perbualan panjang dalam tetingkap konteks atau memproses dokumen besar dengan cekap. Sesetengah pengamal menggunakan model khusus untuk pemampatan konteks dan peringkasan sejarah perbualan.


## Pertimbangan Penerokaan Kejuruteraan Konteks

Semasa meneroka bidang kejuruteraan konteks yang sedang berkembang, terdapat beberapa pertimbangan yang wajar diingati ketika bekerja dengan pelaksanaan MCP. Ini bukan amalan terbaik yang wajib dipatuhi, tetapi bidang penerokaan yang mungkin membawa penambahbaikan untuk kes penggunaan khusus anda.

### Pertimbangkan Matlamat Konteks Anda

Sebelum melaksanakan penyelesaian pengurusan konteks yang kompleks, nyatakan dengan jelas perkara yang ingin anda capai:
- Apakah maklumat khusus yang diperlukan oleh model untuk berjaya?
- Maklumat manakah yang penting dan manakah yang sekadar tambahan?
- Apakah kekangan prestasi anda (kependaman, had token, kos)?

### Terokai Pendekatan Konteks Berlapis

Sesetengah pengamal mendapati konteks yang disusun mengikut lapisan konseptual berkesan:
- **Lapisan Teras**: Maklumat penting yang sentiasa diperlukan oleh model
- **Lapisan Situasi**: Konteks khusus untuk interaksi semasa
- **Lapisan Sokongan**: Maklumat tambahan yang mungkin berguna
- **Lapisan Sandaran**: Maklumat yang hanya dicapai apabila diperlukan

### Kaji Strategi Pemerolehan

Keberkesanan konteks anda selalunya bergantung pada cara anda memperoleh maklumat:
Pembenaman ialah perwakilan berangka yang digunakan untuk membandingkan persamaan semantik.

- Carian semantik dan pembenaman untuk mencari maklumat yang relevan dari segi konsep
- Carian berasaskan kata kunci untuk mendapatkan butiran fakta tertentu
- Pendekatan hibrid yang menggabungkan berbilang kaedah pemerolehan
- Penapisan metadata untuk mengecilkan skop berdasarkan kategori, tarikh atau sumber

### Uji Kesepaduan Konteks

Struktur dan aliran konteks anda mungkin mempengaruhi pemahaman model:
- Mengelompokkan maklumat yang berkaitan
- Menggunakan pemformatan dan penyusunan yang konsisten
- Mengekalkan susunan logik atau kronologi jika sesuai
- Mengelakkan maklumat yang bercanggah

### Pertimbangkan Imbangan Seni Bina Berbilang Ejen

Walaupun seni bina berbilang ejen popular dalam banyak rangka kerja AI, pendekatan ini membawa cabaran besar dalam pengurusan konteks:
- Pemecahan konteks boleh menyebabkan keputusan antara ejen tidak konsisten
- Pemprosesan selari mungkin menimbulkan konflik yang sukar diselaraskan
- Overhed komunikasi antara ejen boleh mengimbangi manfaat prestasi
- Pengurusan keadaan yang kompleks diperlukan untuk mengekalkan kesepaduan

Dalam banyak keadaan, pendekatan ejen tunggal dengan pengurusan konteks yang menyeluruh mungkin menghasilkan keputusan yang lebih boleh dipercayai berbanding berbilang ejen khusus dengan konteks yang berpecah.

### Bangunkan Kaedah Penilaian

Untuk meningkatkan kejuruteraan konteks dari semasa ke semasa, pertimbangkan cara anda akan mengukur kejayaan:
- Ujian/A/B terhadap struktur konteks yang berbeza
- Memantau penggunaan token dan masa respons
- Menjejaki kepuasan pengguna dan kadar penyelesaian tugasan
- Menganalisis bila dan sebab strategi konteks gagal

Pertimbangan ini merupakan bidang penerokaan aktif dalam kejuruteraan konteks. Apabila bidang ini semakin matang, corak dan amalan yang lebih jelas berkemungkinan akan muncul.

## Mengukur Keberkesanan Konteks: Rangka Kerja yang Sedang Berkembang

Memandangkan kejuruteraan konteks muncul sebagai suatu konsep, pengamal mula meneroka cara mengukur keberkesanannya. Belum ada rangka kerja yang mantap, tetapi pelbagai metrik sedang dipertimbangkan untuk membantu memandu usaha pada masa hadapan.

### Dimensi Pengukuran yang Berpotensi


#### 1. Pertimbangan Kecekapan Input

- **Nisbah Konteks kepada Respons**: Berapakah jumlah konteks yang diperlukan berbanding saiz respons?
- **Penggunaan Token**: Berapakah peratus token konteks yang diberikan yang kelihatan mempengaruhi respons?
- **Pengurangan Konteks**: Sejauh manakah maklumat mentah boleh dimampatkan dengan berkesan?

#### 2. Pertimbangan Prestasi

- **Kesan terhadap Latensi**: Bagaimanakah pengurusan konteks mempengaruhi masa respons?
- **Kecekapan Token**: Adakah penggunaan token dioptimumkan dengan berkesan?
- **Ketepatan Pengambilan**: Sejauh manakah maklumat yang diambil itu relevan?
- **Penggunaan Sumber**: Apakah sumber pengkomputeran yang diperlukan?

#### 3. Pertimbangan Kualiti

- **Relevansi Respons**: Sejauh manakah respons menjawab pertanyaan?
- **Ketepatan Fakta**: Adakah pengurusan konteks meningkatkan ketepatan fakta?
- **Ketekalan**: Adakah respons tekal merentas pertanyaan yang serupa?
- **Kadar Halusinasi**: Adakah konteks yang lebih baik mengurangkan halusinasi model?

#### 4. Pertimbangan Pengalaman Pengguna

- **Kadar Pertanyaan Susulan**: Berapa kerapkah pengguna memerlukan penjelasan?
- **Penyelesaian Tugas**: Adakah pengguna berjaya mencapai matlamat mereka?
- **Petunjuk Kepuasan**: Bagaimanakah pengguna menilai pengalaman mereka?

### Pendekatan Penerokaan untuk Pengukuran

Semasa mencuba kejuruteraan konteks dalam pelaksanaan MCP, pertimbangkan pendekatan penerokaan berikut:

1. **Perbandingan Garis Dasar**: Tetapkan garis dasar dengan pendekatan konteks yang ringkas sebelum menguji kaedah yang lebih canggih

2. **Perubahan Berperingkat**: Ubah satu aspek pengurusan konteks pada satu-satu masa untuk mengasingkan kesannya

3. **Penilaian Berpusatkan Pengguna**: Gabungkan metrik kuantitatif dengan maklum balas kualitatif daripada pengguna

4. **Analisis Kegagalan**: Teliti kes apabila strategi konteks gagal untuk memahami kemungkinan penambahbaikan

5. **Penilaian Pelbagai Dimensi**: Pertimbangkan pertukaran antara kecekapan, kualiti dan pengalaman pengguna

Pendekatan pengukuran yang bersifat eksperimen dan pelbagai aspek ini sejajar dengan sifat kejuruteraan konteks yang masih baharu.

## Penutup

Kejuruteraan konteks ialah bidang penerokaan baharu yang mungkin terbukti penting untuk aplikasi MCP yang berkesan. Dengan mempertimbangkan secara teliti cara maklumat mengalir melalui sistem anda, anda berpotensi mencipta pengalaman AI yang lebih cekap, tepat dan bermanfaat kepada pengguna.

Teknik dan pendekatan yang digariskan dalam modul ini mencerminkan pemikiran awal dalam bidang ini, bukannya amalan yang sudah mantap. Kejuruteraan konteks mungkin berkembang menjadi disiplin yang lebih jelas apabila keupayaan AI berevolusi dan pemahaman kita semakin mendalam. Buat masa ini, eksperimen yang digabungkan dengan pengukuran teliti nampaknya merupakan pendekatan yang paling produktif.

## Arah Masa Depan yang Berpotensi

Bidang kejuruteraan konteks masih di peringkat awal, namun beberapa hala tuju yang menjanjikan mula muncul:

- Prinsip kejuruteraan konteks mungkin memberi kesan besar terhadap prestasi model, kecekapan, pengalaman pengguna dan kebolehpercayaan
- Pendekatan satu utas dengan pengurusan konteks menyeluruh mungkin mengatasi seni bina berbilang ejen untuk banyak kegunaan
- Model pemampatan konteks khusus mungkin menjadi komponen standard dalam saluran paip AI
- Ketegangan antara kelengkapan konteks dengan had token berkemungkinan mendorong inovasi dalam pengendalian konteks
- Apabila model semakin berupaya berkomunikasi dengan cekap seperti manusia, kerjasama berbilang ejen yang sebenar mungkin menjadi lebih praktikal
- Pelaksanaan MCP mungkin berkembang untuk menyeragamkan corak pengurusan konteks yang muncul daripada eksperimen semasa

Rajah berikut menggambarkan satu kitaran: penerokaan menghasilkan
corak yang muncul, pengesahan membawa kepada amalan yang mantap, aplikasi membawa kepada cabaran baharu,
dan inovasi kembali kepada penerokaan.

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

## Sumber

### Sumber Rasmi MCP
- [Laman Web Model Context Protocol](https://modelcontextprotocol.io/)
- [Spesifikasi Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [Dokumentasi MCP](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [SDK Python MCP](https://github.com/modelcontextprotocol/python-sdk)
- [SDK TypeScript MCP](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Alat ujian visual untuk pelayan MCP

### Artikel Kejuruteraan Konteks
- [Jangan Bina Sistem Berbilang Ejen: Prinsip Kejuruteraan Konteks](https://cognition.ai/blog/dont-build-multi-agents) - Pandangan Walden Yan tentang prinsip kejuruteraan konteks
- [Panduan Praktikal untuk Membina Ejen](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - Panduan OpenAI tentang reka bentuk ejen yang berkesan
- [Membina Ejen yang Berkesan](https://www.anthropic.com/engineering/building-effective-agents) - Pendekatan Anthropic terhadap pembangunan ejen

### Penyelidikan Berkaitan
- [Penambahan Pengambilan Dinamik untuk Model Bahasa Besar](https://arxiv.org/abs/2310.01487) - Penyelidikan tentang pendekatan pengambilan dinamik
- [Hilang di Bahagian Tengah: Cara Model Bahasa Menggunakan Konteks Panjang](https://arxiv.org/abs/2307.03172) - Penyelidikan penting tentang corak pemprosesan konteks
- [Penjanaan Imej Berhierarki Bersyaratkan Teks dengan Latent CLIP](https://arxiv.org/abs/2204.06125) - Makalah DALL-E 2 dengan pandangan tentang penstrukturan konteks
- [Meneroka Peranan Konteks dalam Seni Bina Model Bahasa Besar](https://aclanthology.org/2023.findings-emnlp.124/) - Penyelidikan terkini tentang pengendalian konteks
- [Kerjasama Berbilang Ejen: Tinjauan](https://arxiv.org/abs/2304.03442) - Penyelidikan tentang sistem berbilang ejen dan cabarannya

### Sumber Tambahan
- [Urus sejarah perbualan dan tetingkap konteks](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: Pemilihan komuniti dinamik](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Dokumentasi Semantic Kernel](https://github.com/microsoft/semantic-kernel)
- [Microsoft Foundry Toolkit untuk Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Langkah seterusnya 

**Sebelumnya:** [Penyepaduan ejen Foundry](../mcp-foundry-agent-integration/README.md) ·
**Seterusnya:** [Pengangkutan tersuai MCP](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->