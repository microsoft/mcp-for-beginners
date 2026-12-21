# Pengenalan kepada Model Context Protocol (MCP)

[![Video pilihan: pengenalan kepada Model Context Protocol](../../../translated_images/ms/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Video ini pilihan; pelajaran bertulis ini mengandungi maklumat yang anda perlukan.
Video ini mempunyai sari kata automatik dalam bahasa Inggeris, tetapi ketepatannya belum
disahkan. Video ini mungkin menerangkan semakan protokol yang lebih awal.

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pembantu AI mungkin perlu mencari dokumen atau mengira sesuatu hasil sebelum
menjawab. Bagaimanakah aplikasinya boleh menyambung kepada ciri-ciri ini tanpa
membina integrasi yang berbeza untuk setiap satunya? MCP menyediakan cara umum untuk
aplikasi berkomunikasi dengan perisian yang menawarkannya.

**Anggaran masa:** 20–40 minit untuk konsep, tidak termasuk persediaan. Tiada
pemasangan, akaun, kunci API atau pengalaman pengaturcaraan diperlukan untuk membaca
pelajaran atau melengkapkan latihan pemikiran ini. Pengalaman menggunakan pembantu AI
berguna tetapi tidak diperlukan. Latihan amali setempat pilihan di penghujung mengambil masa
tambahan 45–90 minit, tidak termasuk muat turun pakej.

## Objektif pembelajaran

Selepas pelajaran ini, anda akan dapat:

- Menerangkan perkara yang disambungkan oleh MCP dan sebab protokol umum membantu.
- Mengenal pasti hos, klien, pelayan dan model dalam interaksi mudah.
- Membezakan alat, sumber dan gesaan.
- Menghuraikan peranan kebenaran dan kelulusan pengguna dalam permintaan alat.

## Apakah itu Model Context Protocol?

Model **Context Protocol (MCP)** ialah **protokol terbuka** yang membolehkan AI
berhubung dengan data dan operasi. Satu **protokol** ialah set peraturan
untuk bertukar-tukar mesej. Satu **model bahasa besar (LLM)** ialah model yang dilatih
untuk memahami dan menjana bahasa. Satu **alat** ialah operasi yang boleh
diminta oleh aplikasi, seperti carian atau pengiraan. MCP **server** ialah program
yang menawarkan alat atau data. MCP **client** ialah sebahagian daripada aplikasi yang
menghantar permintaan kepada pelayan. Antara muka pengaturcaraan aplikasi (API) ialah
cara perisian meminta kefungsian komponen lain. LLM boleh
mencadangkan tindakan, tetapi aplikasi menentukan sama ada tindakan itu akan dilakukan dan hasil yang
akan dikongsi dengan model.

---

## Mengapa protokol umum penting

Apabila aplikasi AI berkembang, protokol umum boleh menjadikan integrasi lebih mudah untuk
dibina, diubah dan digunakan semula. MCP membantu dengan:

- Menyediakan antara muka umum antara klien dan pelayan aplikasi
- Mengurangkan penyelesaian tersuai sekali guna yang rapuh
- Membolehkan pelayan yang serasi digunakan semula merentas aplikasi hos yang berbeza

Ikuti
[repositori MCP rasmi](https://github.com/modelcontextprotocol/modelcontextprotocol)
untuk perubahan protokol dan tadbir urus. Protokol terbuka tidak menjamin
bahawa setiap pelaksanaan menyokong semakan atau ciri pilihan yang sama.

## Cara MCP mengurangkan kerja integrasi berulang

Tanpa protokol umum, aplikasi mungkin memerlukan integrasi berasingan
untuk setiap alat atau sumber data. MCP menggantikan sebahagian kerja berulang itu dengan
mesej umum. Setiap pelayan masih memerlukan integrasinya sendiri dengan perkhidmatan
yang didedahkannya, dan keserasian serta penyelenggaraan masih penting.

### Manfaat protokol umum

| Manfaat | Penerangan |
| --- | --- |
| Keserasian | Cara umum untuk aplikasi berbeza berkomunikasi |
| Ketekalan | Format mesej yang umum |
| Penggunaan semula | Pelayan boleh dikongsi dengan hos yang mempunyai kebenaran untuk menggunakannya |
| Kelajuan pembangunan | Pustaka umum mengurangkan kerja integrasi berulang |

---

## Seni bina MCP

MCP menggunakan **model klien-pelayan**, yang terdiri daripada:

- **Hos MCP** ialah aplikasi, seperti editor kod atau pembantu, yang menyelaraskan
  akses model, interaksi pengguna dan kebenaran. Hos boleh menggunakan model setempat
  atau penyedia model jauh.
- **Klien MCP** ialah komponen protokol dalam hos yang menghantar permintaan kepada
  pelayan MCP.
- **Pelayan MCP** menawarkan alat, sumber, gesaan dan ciri protokol lain.

### Perkara yang boleh ditawarkan oleh pelayan

- **Sumber** – Data yang boleh dibaca oleh klien, seperti dokumen.
- **Gesaan** – Templat mesej boleh guna semula yang membantu pengguna atau aplikasi
  memandu model.
- **Alat** – Operasi yang boleh diminta oleh klien, seperti carian atau pengiraan.

Butiran protokol pilihan berikut tidak diperlukan untuk latihan ini:

- **Input tambahan** – Jika pelayan memerlukan maklumat lanjut untuk menyelesaikan sesuatu
  operasi, pelayan boleh meminta hos mendapatkan maklumat tersebut. Hos boleh bertanya
  kepada pengguna, menyemak peraturannya dan menghantar permintaan baharu dengan jawapan yang diluluskan.
- **Sampling** – Ciri lama yang membolehkan pelayan meminta hos menggunakan
  modelnya. Sampling telah ditamatkan (tidak lagi disyorkan untuk pelaksanaan baharu
  dalam MCP) dalam MCP `2026-07-28`. Pelayan baharu tidak sepatutnya menggunakan Sampling.
  Pelayan yang memerlukan model boleh menggunakan sambungan berasingan yang diluluskan kepada
  perkhidmatan yang menyediakan model. MCP tidak menjalankan model.
- **Roots** – Ciri lama untuk berkongsi lokasi sistem fail dengan pelayan.
  Roots telah ditamatkan (tidak lagi disyorkan untuk pelaksanaan baharu) dalam MCP
  `2026-07-28`. Sebaliknya, gunakan input alat, pengecam sumber atau
  konfigurasi pelayan yang dipercayai.

### Cara mesej dihantar

MCP mentakrifkan mesej dan cara mesej dihantar:

- **Mesej**: MCP menggunakan JSON-RPC 2.0, cara umum untuk perisian menghantar
  permintaan dan respons.
- **Pengangkutan**: Input dan output standard (stdio) membolehkan hos berkomunikasi
  dengan program setempat. Streamable HTTP menyambung kepada pelayan melalui HTTP;
  pelayan boleh berjalan pada komputer yang sama atau komputer lain. Ia boleh menggunakan
  peristiwa (SSE) untuk menghantar respons secara berperingkat apabila setiap bahagian sedia. Pengangkutan HTTP+SSE yang lebih lama
  telah ditamatkan (tidak lagi disyorkan untuk pelaksanaan baharu).

Anda belum perlu menghafal butiran mesej. Dalam MCP `2026-07-28`, setiap
permintaan menyertakan butiran protokol dan klien dalam metadata (maklumat
tambahan yang dilampirkan pada permintaan). Pelayan boleh memberitahu klien ciri yang
disokongnya. Jika versi protokol mereka tidak sepadan, pelayan
akan mengembalikan ralat. Aplikasi tetap bertanggungjawab menjejak keadaannya sendiri
dan menentukan pihak yang dibenarkan melakukan setiap tindakan.

---

## Cara permintaan MCP berfungsi

Contohnya, pembantu mungkin menggunakan pelayan kalkulator untuk menjawab soalan:

1. Pengguna mengemukakan soalan kepada hos. Hos menyemak ciri yang ditawarkan oleh pelayan
   dan menyenaraikan alat yang tersedia melalui klien MCPnya.
2. Model menerima konteks yang dibenarkan dan penerangan alat, lalu mungkin mencadangkan
   panggilan alat.
3. Hos menyemak peraturannya untuk tindakan yang dibenarkan, mendapatkan sebarang kelulusan yang diperlukan,
   dan menghantar panggilan itu melalui klien. Pelayan secara berasingan menyemak
   sama ada permintaan itu dibenarkan.
4. Pelayan melaksanakan operasi dan mengembalikan hasil kepada hos. Hos
   boleh berkongsi hasil itu dengan model, kemudian memaparkan jawapan kepada pengguna.

Rajah berikut turut menunjukkan pelayan kedua yang pilihan. Hos
berkomunikasi dengan modelnya secara berasingan daripada klien MCPnya.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Penerangan teks:** Aplikasi berkomunikasi dengan model AI secara berasingan. Aplikasi itu
menggunakan satu klien MCP untuk berkomunikasi dengan pelayan kalkulator setempat dan satu lagi klien MCP
untuk berkomunikasi dengan pelayan carian jauh. Pengguna menghantar soalan kepada aplikasi
dan menerima jawapannya.

## Bina pelayan kemudian

Pelayan MCP membolehkan aplikasi AI menggunakan lebih banyak alat dan data.

Selepas pelajaran konsep teras, pelajaran permulaan akan membimbing anda
membina pelayan dan klien. Kit pembangunan perisian (SDK) menyediakan
pustaka dan contoh untuk menggunakan MCP:

- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)

- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)

- [SDK Java](https://github.com/modelcontextprotocol/java-sdk)

- [SDK# C](https://github.com/modelcontextprotocol/csharp-sdk)

Pelajaran [pelayan pertama](../03-GettingStarted/01-first-server/README.md) ialah
titik permulaan amali selepas konsep teras. Bahagian
[pelaksanaan praktikal](../04-PracticalImplementation/README.md) ialah
rujukan pilihan kemudian. Ikuti panduan persediaan dan keserasian setiap pelajaran; versi SDK semata-mata tidak menjamin keserasian protokol.
rujukan pilihan kemudian. Ikuti panduan persediaan dan keserasian setiap pelajaran; versi SDK semata-mata tidak menjamin keserasian protokol.

## Contoh penggunaan MCP

MCP membolehkan aplikasi AI menggunakan pelbagai alat dan data:

| Aplikasi | Penerangan |
| --- | --- |
| Maklumat perniagaan | Cari maklumat dalam sistem perniagaan yang diluluskan |
| Tugas berbilang langkah | Gabungkan alat yang dibenarkan untuk menyelesaikan tugas |
| Aplikasi teks, imej dan audio | Gunakan jenis kandungan yang disokong |
| Data semasa | Dapatkan maklumat terkini daripada sumber data |

### Antara muka umum, bukan API model

Analogi USB-C berguna untuk memahami antara muka umum, tetapi ada
batasannya. MCP menyeragamkan komunikasi antara klien dan pelayan aplikasi,
bukan cara model bahasa menghasilkan jawapan atau cara setiap perkhidmatan berfungsi. Pelayan
masih memerlukan kod untuk menyambung kepada sumber datanya, dan hos masih perlu
menyambung kepada model bahasa, menyemak kebenarannya dan menyokong versi MCP yang sama
seperti pelayannya.

Pelayan boleh menawarkan berbilang alat. Setiap alat mempunyai nama, penerangan dan
skema input (penerangan tentang maklumat yang dijangkakannya). Klien yang serasi
boleh menyenaraikan alat dan meminta pelayan menjalankan salah satunya. Alat ialah satu
operasi yang ditawarkan oleh pelayan, bukannya nama lain bagi pelayan.

### Akses kepada maklumat

Pelayan juga boleh menyediakan maklumat kepada aplikasi. Contohnya,
pelayan mungkin membolehkan aplikasi mencari dokumen dalam pustaka syarikat. Pelayan lain
mungkin menawarkan alat untuk menghantar e-mel atau mengemas kini rekod. Klien mungkin membaca
dokumen sebagai sumber atau meminta pelayan menjalankan alat carian; sumber dan
alat ialah ciri yang berbeza.

Selepas pelayan disediakan dan diluluskan untuk digunakan, hos boleh mengetahui ciri
yang ditawarkannya serta menyenaraikan alat atau sumber yang dibenarkan melalui format
standard. Konfigurasi, butiran log masuk, kelulusan pengguna atau model yang disokong mungkin
masih diperlukan. Penerangan dan kandungan yang dikembalikan ialah data yang tidak dipercayai, bukannya
kebenaran untuk mengetepikan peraturan hos.

Rajah berikut menunjukkan aplikasi menggunakan dua pelayan untuk maklumat dan
operasi yang berbeza.

### Contoh: aplikasi dengan dua pelayan

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Penerangan teks:** Pengguna mengemukakan soalan kepada aplikasi. Aplikasi itu
menggunakan sambungan model untuk model AI dan klien MCP berasingan untuk dua
pelayan. Setiap pelayan boleh menyediakan maklumat dan alat. Aplikasi
mengawal hasil yang dikongsi dengan model.

Hos menggabungkan alat dan data yang dibenarkan daripada berbilang pelayan. MCP tidak
menyambungkan pelayan antara satu sama lain secara automatik. Pelayan juga boleh menggunakan klien MCP
untuk menyambung kepada pelayan lain, tetapi hal itu memerlukan persediaan,
butiran log masuk, kebenaran dan pemeriksaan keselamatan tersendiri.

Menggabungkan pelayan tidak menggabungkan kebenarannya. Berikan setiap sambungan hanya
akses yang diperlukan. Jangan sekali-kali hantarkan token akses satu perkhidmatan (bukti kelayakan yang
membuktikan akses) kepada perkhidmatan lain.

### Pilihan: input tambahan semasa panggilan alat

Contoh pilihan ini menghuraikan ciri input tambahan di atas. Jika pelayan
tidak dapat menyelesaikan operasi tanpa maklumat lanjut, pelayan memintanya daripada hos
hos menentukan sama ada hendak bertanya kepada pengguna dan sama ada jawapannya
dibenarkan. Hos kemudian menghantar permintaan baharu kepada pelayan. Pelayan mengembalikan
hasil kepada hos, yang menentukan maklumat yang hendak dikongsi dengan model.

## Manfaat dan batasan praktikal

MCP boleh membantu aplikasi:

- **Mencari maklumat semasa**: Model boleh menggunakan maklumat daripada sumber di luar
  data latihannya.
- **Menggunakan operasi khusus**: Model boleh meminta alat melaksanakan tugas yang tidak dapat
  dilakukannya sendiri.
- **Menggunakan konteks tambahan**: Maklumat yang diperoleh boleh membantu menjawab soalan,
  tetapi mungkin tidak lengkap, tidak tepat atau berniat jahat dan perlu diperiksa.
- **Mengawal data yang dikongsi**: Hos boleh mengehadkan data yang sampai kepada model.
  MCP sahaja tidak menjamin privasi atau menghalang data sensitif daripada memasuki
  gesaan, log atau hasil alat

## Amali pilihan: jalankan pelayan kalkulator setempat

Latihan pemikiran di bawah tidak memerlukan perisian. Jika anda ingin melihat klien MCP
berkomunikasi dengan pelayan sebenar, jalankan ujian kalkulator Python dalam repositori.
Ujian ini memulakan pelayan sebagai proses setempat, menyemak sokongan protokolnya
dan memanggil alat kalkulatornya melalui input dan output standard
(stdio). Ujian ini tidak memanggil perkhidmatan awan atau memerlukan kunci API. Kod
sumber pelayan dan ujiannya terdapat dalam
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Keperluan:** Salinan setempat repositori ini, CPython 3.13.17 dan
sambungan internet untuk memuat turun pakej. Muat turun dan ekstrak repositori,
atau gunakan salinan kerja sedia ada. Dalam arahan ini, akar repositori ialah
folder yang mengandungi `03-GettingStarted`; mulakan dari situ. Contoh ini menetapkan SDK
MCP Python pada versi 2.3.0. Arahan ini mewujudkan persekitaran maya di dalam
folder contoh, jadi pakej tidak dipasang ke dalam Python sistem anda. Anda
tidak perlu mengaktifkan persekitaran atau memulakan pelayan sendiri.

1. Beralih ke folder contoh dan semak bahawa Python telah dipasang. Arahan
   versi sepatutnya memaparkan `Python 3.13.17`.
2. Cipta persekitaran terpencil, pasang sampel dan kebergantungan ujian,
   kemudian jalankan ujian.

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS dan Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Hasil yang dijangka:** Pytest melaporkan `1 passed`. Ujian ini mengesahkan bahawa
klien menemui sokongan MCP pelayan `2026-07-28`, kemudian memanggil
alat kalkulator untuk menyemak bahawa penambahan, penolakan, pendaraban dan
pembahagian memberikan hasil yang dijangka, dan pembahagian dengan sifar menghasilkan ralat.

**Penyelesaian masalah:** Jika Python melaporkan versi yang berbeza, pasang CPython
3.13.17 dan gunakan pentafsir itu untuk mencipta persekitaran. Jika anda melihat
`ModuleNotFoundError` untuk `mcp` atau `pytest`, jalankan semula `pip install` arahan
di atas, kemudian jalankan ujian menggunakan boleh laku Python daripada persekitaran maya yang sama
. Jika folder sampel tidak ditemukan, kembali ke akar repositori
dan cuba semula. Ujian yang gagal akan menyertakan pernyataan penegasan atau ralat pelayan yang perlu
ditangani; jangan anggapnya sebagai hasil yang lulus.

## Latihan: jejak permintaan

Tiada perisian atau akaun diperlukan untuk latihan ini. Bayangkan anda meminta pembantu
mengira `12 + 8`. Hosnya mempunyai akses kepada pelayan MCP kalkulator.

1. Kenal pasti hos, klien, pelayan dan model dalam senario ini.
2. Jejak permintaan daripada soalan pengguna hingga jawapan. Siapakah yang menentukan
   sama ada pengiraan yang dicadangkan itu dijalankan?
3. Jika pelayan itu turut menawarkan alat untuk memadam fail, patutkah cadangan model sahaja
   membenarkan tindakan itu?

### Uji pemahaman anda

1. Aplikasi pembantu ialah **hos**. Klien MCP-nya **klien** menghantar
   permintaan kepada kalkulator **pelayan**. Model **bahasa** mentafsir
   soalan itu dan mungkin mencadangkan pengiraan.
2. Hos membekalkan huraian alat yang dibenarkan kepada model. Jika model
   mencadangkan pengiraan, hos menyemak dasar dan mendapatkan sebarang kelulusan yang diperlukan,
   kemudian kliennya menghantar permintaan kepada pelayan. Pelayan memulangkan `20`;
   hasil itu kepada hos, yang boleh menyampaikannya kepada model dan memaparkan jawapannya. Tiada pelayan
   yang benar-benar dijalankan dalam latihan pemikiran ini.
3. Tidak. Hos mesti menguatkuasakan dasarnya dan mendapatkan sebarang kelulusan yang diperlukan;
   pelayan pula menguatkuasakan kawalan akses secara berasingan. Anggap hasil alat sebagai
   data yang tidak dipercayai, bukannya arahan untuk memintas semakan tersebut.

Jika anda keliru antara klien dengan pelayan, rujuk semula [seni bina MCP](#mcp-architecture)
dan baca teks alternatif selepas rajahnya. Jika anda tidak pasti tentang
kelulusan, semak [Cara permintaan MCP berfungsi](#how-an-mcp-request-works).

## Perkara utama

Berikut ialah perkara utama untuk menggunakan MCP:

- **MCP** menyeragamkan cara klien aplikasi berkomunikasi dengan pelayan yang
  menawarkan alat dan data; penyepaduan model adalah berasingan
- Memudahkan **penambahan alat dan data** pada aplikasi
- Menggunakan **mesej yang konsisten** untuk komunikasi
- Membolehkan aplikasi **menggunakan semula pelayan yang serasi** untuk lebih banyak tugas

## Sumber tambahan

- [Repositori GitHub MCP](https://github.com/modelcontextprotocol)

## Teruskan perjalanan

Sebelumnya: [Gambaran keseluruhan kurikulum](../README.md) · Seterusnya:
[Konsep teras](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->