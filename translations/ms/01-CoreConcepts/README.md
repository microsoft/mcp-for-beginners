# Konsep teras MCP: hos, klien dan pelayan

**Sebelumnya:** [Pengenalan kepada MCP](../00-Introduction/README.md) ·
**Seterusnya:** [Semakan 2026-07-28](./mcp-2026-07-28.md)

Pelajaran ini berdasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Konsep Teras MCP](../../../translated_images/ms/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Pilih imej di atas untuk menonton video pelajaran pilihan. Video itu mungkin memaparkan
semakan protokol yang lebih awal; gunakan pelajaran ini untuk model permintaan semasa.

Protokol [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
menyediakan cara standard untuk aplikasi menyambung kepada alat luaran dan
data. Model bahasa besar (LLM) mungkin mencadangkan penggunaan alat, tetapi
aplikasi yang menentukan sama ada permintaan dihantar dan perkara yang dikongsi.

**Prasyarat:** Baca [pengenalan](../00-Introduction/README.md). Tiada
persekitaran pengaturcaraan, akaun atau pengalaman MCP terdahulu diperlukan untuk
latihan konseptual ini.

**Anggaran masa:** 20–40 minit, tidak termasuk persediaan dan muat turun. Baca
seni bina, primitif pelayan, aliran maklumat dan perkara penting, kemudian
lengkapkan latihan. Butiran protokol dan kod khusus bahasa ialah
bahan rujukan pilihan; kembali kepadanya selepas pelajaran pelayan pertama.

## Istilah yang perlu diketahui

- **Protokol:** peraturan yang dipersetujui untuk bertukar-tukar mesej.
- **Hos:** aplikasi yang anda gunakan. Kliennya **klien** menghantar mesej MCP kepada
  **pelayan**, program yang menyediakan keupayaan.
- **Pengangkutan:** cara mesej dihantar. Input/output standard (stdio) menyambungkan
  proses setempat; Streamable HTTP menghantar mesej melalui HTTP.
- **JSON-RPC:** format untuk permintaan dan respons yang ditulis dalam JSON. Skema
  **skema** menerangkan bentuk dan kekangan data seperti input alat.
- **Keupayaan:** ciri yang disokong. **Penemuan** membolehkan klien mengetahui perkara yang disokong oleh
  pelayan; URI **URI** ialah pengecam bagi sumber.
- **Permintaan berbilang perjalanan pergi balik (MRTR):** permintaan yang pelayannya memulangkan hasil yang
  memerlukan input dan klien boleh mencuba semula dengan input yang diminta.

## Objektif pembelajaran utama

Pada akhir pelajaran ini, anda akan dapat:

- Memahami seni bina klien-pelayan MCP.
- Mengenal pasti peranan dan tanggungjawab Hos, Klien dan Pelayan.
- Menganalisis ciri teras yang menjadikan MCP lapisan penyepaduan yang fleksibel.
- Mempelajari aliran maklumat dalam ekosistem MCP.
- Menerangkan permintaan alat yang selamat dan menguji pemahaman anda dengan contoh.

## Seni bina MCP: tinjauan lebih mendalam

Ekosistem MCP dibina berasaskan model klien-pelayan. Struktur modular ini membolehkan aplikasi AI berinteraksi dengan alat, pangkalan data, API dan sumber kontekstual dengan cekap. Mari kita huraikan seni bina ini kepada komponen terasnya.

Pada asasnya, MCP mengikuti seni bina klien-pelayan yang membolehkan aplikasi hos bersambung kepada berbilang pelayan:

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

- **Hos MCP**: Program seperti VSCode, Claude Desktop, IDE atau alat AI yang ingin mengakses data melalui MCP
- **Klien MCP**: Komponen protokol yang mengekalkan satu hubungan logik
  dengan pelayan; permintaan MCP `2026-07-28` tidak bergantung pada satu sambungan atau sesi
  berterusan
- **Pelayan MCP**: Program ringan yang setiap satunya mendedahkan keupayaan tertentu melalui Model Context Protocol yang distandardkan
- **Sumber Data Setempat**: Fail, pangkalan data dan perkhidmatan komputer anda yang boleh diakses dengan selamat oleh pelayan MCP
- **Perkhidmatan Jauh**: Sistem luaran yang tersedia melalui internet dan boleh disambungkan oleh pelayan MCP melalui API.

Spesifikasi MCP ialah piawaian yang terus berkembang dan menggunakan penentuan versi berasaskan tarikh
(format YYYY-MM-DD). Versi protokol stabil semasa ialah **2026-07-28**
(disemak pada 3 Disember 2026). Lihat
[spesifikasi protokol 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Keluaran semasa:** MCP `2026-07-28` menjadikan protokol tanpa keadaan pada
> lapisan pengangkutan dengan membuang `initialize` jabat tangan dan
> ID sesi peringkat protokol. Ia juga memformalkan rangka kerja Extensions dan menamatkan penggunaan
> Roots, Sampling dan Logging demi corak yang lebih baharu. Lihat
> [Perubahan dalam MCP: Spesifikasi 2026-07-28](./mcp-2026-07-28.md)
> untuk penjelasan dan panduan migrasi. Contoh kod pilihan di bawah
> menyasarkan `2026-07-28`; pelajaran keluaran itu melabelkan perbandingan sejarahnya.

### 1. Hos

Dalam Model Context Protocol (MCP), **Hos** ialah aplikasi AI yang menjadi antara muka utama pengguna untuk berinteraksi dengan protokol. Hos menyelaraskan berbilang pelayan MCP melalui klien khusus, dengan satu hubungan klien logik bagi setiap pelayan. Contoh Hos termasuk:

- **Aplikasi AI**: Claude Desktop, Visual Studio Code, Claude Code
- **Persekitaran Pembangunan**: IDE dan penyunting kod dengan penyepaduan MCP  
- **Aplikasi Tersuai**: Ejen dan alat AI yang dibina khusus

**Hos** ialah aplikasi yang menyelaraskan interaksi model AI. Hos:

- **Menyelaraskan Model AI**: Melaksanakan atau berinteraksi dengan LLM untuk menjana respons dan menyelaraskan aliran kerja AI
- **Mengurus Hubungan Klien**: Mewujudkan dan mengurus satu klien MCP bagi setiap
  pelayan yang digunakan oleh hos
- **Mengawal Antara Muka Pengguna**: Mengendalikan aliran perbualan, interaksi pengguna dan persembahan respons  
- **Menguatkuasakan Keselamatan**: Mengawal kebenaran, kekangan keselamatan dan pengesahan
- **Mengendalikan Persetujuan Pengguna**: Mengurus kelulusan pengguna untuk perkongsian data dan pelaksanaan alat

### 2. Klien

**Klien** ialah komponen protokol yang dicipta oleh hos untuk
pelayan MCP tertentu. Ini ialah hubungan logik satu dengan satu, bukannya keperluan untuk
sambungan rangkaian yang berterusan. Dalam MCP `2026-07-28`, setiap permintaan
berdiri sendiri dan boleh dikendalikan oleh mana-mana tika pelayan.

**Klien** ialah komponen penyambung dalam aplikasi hos. Klien:

- **Komunikasi Protokol**: Menghantar permintaan JSON-RPC 2.0 seperti `tools/call`, `resources/read`, dan `prompts/get`; mesej sembang pengguna bukanlah permintaan MCP
- **Penemuan Keupayaan**: Menggunakan `server/discover` untuk mengetahui versi
  protokol, keupayaan dan sambungan yang disokong oleh pelayan
- **Pelaksanaan Alat**: Menghantar panggilan alat yang dibenarkan oleh hos dan memulangkan hasilnya kepada hos
- **Kemas Kini Masa Nyata**: Memilih untuk menerima pemberitahuan perubahan yang disokong menggunakan `subscriptions/listen`
- **Pemprosesan Respons**: Menyahkod hasil protokol; hos menentukan perkara yang sampai kepada model dan antara muka pengguna

### 3. Pelayan

**Pelayan** ialah program yang menyediakan konteks, alat dan keupayaan kepada klien MCP. Pelayan boleh berjalan secara setempat (pada mesin yang sama dengan Hos) atau dari jauh (pada platform luaran), dan bertanggungjawab mengendalikan permintaan klien serta memberikan respons berstruktur. Pelayan mendedahkan fungsi tertentu melalui Model Context Protocol yang distandardkan.

**Pelayan** ialah perkhidmatan yang menyediakan konteks dan keupayaan. Pelayan:

- **Pendaftaran Ciri**: Mendaftarkan dan mendedahkan primitif yang tersedia (sumber, prompt, alat) kepada klien
- **Pemprosesan Permintaan**: Menerima dan melaksanakan panggilan alat, permintaan sumber dan permintaan prompt daripada klien
- **Penyediaan Konteks**: Menyediakan maklumat dan data kontekstual untuk meningkatkan respons model
- **Pengurusan Keadaan**: Mengekalkan keadaan aplikasi dengan pemegang nyata yang dihantar
  dalam permintaan apabila perlu; MCP `2026-07-28` tidak mempunyai sesi peringkat protokol
- **Pemberitahuan Masa Nyata**: Menghantar pemberitahuan perubahan hanya kepada klien yang memilih untuk menerimanya melalui `subscriptions/listen`; kemajuan berkaitan permintaan kekal dalam strim respons permintaan asal

Sesiapa sahaja boleh membangunkan pelayan untuk memperluas keupayaan model dengan fungsi khusus, dan pelayan menyokong penggunaan setempat serta jauh.

### 4. Primitif pelayan

Pelayan dalam Model Context Protocol (MCP) menyediakan tiga **primitif teras** yang mentakrifkan blok binaan asas bagi interaksi yang kaya antara klien, hos dan model bahasa. Primitif ini menentukan jenis maklumat kontekstual dan tindakan yang tersedia melalui protokol.

Pelayan MCP boleh mendedahkan sebarang gabungan daripada tiga primitif teras berikut:

#### Sumber

**Sumber** ialah sumber data yang menyediakan maklumat kontekstual kepada aplikasi AI. Sumber mewakili kandungan statik atau dinamik yang dapat meningkatkan pemahaman dan pembuatan keputusan model:

- **Data Kontekstual**: Maklumat dan konteks berstruktur untuk digunakan oleh model AI
- **Pangkalan Pengetahuan**: Repositori dokumen, artikel, manual dan kertas penyelidikan
- **Sumber Data Setempat**: Fail, pangkalan data dan maklumat sistem setempat  
- **Data Luaran**: Respons API, perkhidmatan web dan data sistem jauh
- **Kandungan Dinamik**: Data masa nyata yang dikemas kini berdasarkan keadaan luaran

Sumber dikenal pasti melalui URI dan menyokong penemuan melalui `resources/list` serta pengambilan melalui kaedah `resources/read` :

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

URI ini ialah pengecam ilustrasi, bukannya permintaan untuk mengakses sistem tersebut.
Sumber berparameter diiklankan melalui `resources/templates/list`.
Hos memilih kandungan sumber yang hendak disertakan dalam konteks model.

#### Prompt

**Prompt** ialah templat boleh guna semula yang membantu menyusun interaksi dengan model bahasa. Prompt menyediakan corak interaksi piawai dan aliran kerja bertemplat:

- **Interaksi Berasaskan Templat**: Mesej dan pembuka perbualan yang telah distrukturkan
- **Templat Aliran Kerja**: Jujukan piawai untuk tugasan dan interaksi lazim
- **Contoh Few-shot**: Templat berasaskan contoh untuk arahan model
- **Arahan Dipilih Hos**: Templat yang boleh disertakan oleh hos dalam konteks model, bukannya cara untuk pelayan mengatasi arahan sistem hos
- **Templat Dinamik**: Prompt berparameter yang disesuaikan dengan konteks tertentu

Prompt menyokong penggantian pemboleh ubah dan boleh ditemui melalui `prompts/list` serta diambil menggunakan `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Ini ialah teks templat ilustrasi, bukannya mesej MCP pada talian atau sintaks
interpolasi yang diwajibkan. Pelayan melaksanakan penggantian argumen; pengguna
biasanya memilih prompt melalui hos.

#### Alat

**Alat** ialah fungsi boleh laksana yang boleh dicadangkan penggunaannya oleh model. Hos menerapkan semakan dasar dan persetujuan, kemudian klien MCP hos menghantar seruan itu kepada pelayan. Alat mewakili “kata kerja” dalam ekosistem MCP:

- **Fungsi Boleh Laksana**: Operasi diskret yang boleh dipanggil oleh model dengan parameter tertentu
- **Penyepaduan Sistem Luaran**: Panggilan API, pertanyaan pangkalan data, operasi fail dan pengiraan
- **Identiti Unik**: Setiap alat mempunyai nama, perihalan dan skema parameter yang berbeza
- **Input Berstruktur/Output**: Alat menerima parameter yang disahkan dan memulangkan respons berstruktur serta bertip
- **Keupayaan Tindakan**: Membolehkan model melaksanakan tindakan dunia sebenar dan mendapatkan data langsung

Alat ditakrifkan dengan JSON Schema untuk pengesahan parameter dan ditemui melalui `tools/list` serta dilaksanakan melalui `tools/call`. Alat juga boleh menyertakan **ikon** sebagai metadata tambahan untuk persembahan UI yang lebih baik.

**Anotasi Alat**: Alat menyokong anotasi tingkah laku (cth., `readOnlyHint`, `destructiveHint`) yang menerangkan tingkah laku yang dimaksudkan. Anotasi ini ialah petunjuk yang tidak dipercayai, bukannya pemberian kebenaran atau bukti keselamatan.

Takrifan alat konseptual ini ialah data protokol, bukannya panggilan pendaftaran SDK:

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

Pelayan mengesahkan argumen dan menggunakan nilai lalai bagi argumen yang tidak dinyatakan dalam
pelaksanaannya; anotasi JSON Schema `default` tidak mengisi nilai.
Apabila menyesuaikan alat MCP untuk penyedia model, kekalkan keseluruhan
`inputSchema`, termasuk `$defs`, rujukan dan kata kunci gubahan. Jangan
membina semulanya hanya daripada `properties` dan `required`. Jika penyedia tidak
menyokong ciri skema tertentu, laporkan batasan itu dan bukannya menggugurkan
kekangan secara senyap. Kekalkan pengesahan di pihak pelayan walaupun hos turut mengesahkan.
Lihat [peraturan skema alat](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Primitif klien

Dalam Model Context Protocol (MCP), **klien** boleh mendedahkan primitif yang membolehkan pelayan meminta keupayaan tambahan daripada aplikasi hos. Primitif di pihak klien ini membolehkan pelaksanaan pelayan yang lebih kaya dan interaktif, yang boleh mengakses keupayaan model AI dan interaksi pengguna.

### Sampling

> **Dimansuhkan dalam MCP `2026-07-28`:** Sampling masih tersedia untuk
> keserasian, tetapi pelaksanaan baharu patut disepadukan terus dengan API penyedia
> LLM. Ciri ini layak untuk dibuang dalam semakan spesifikasi pertama yang
> dikeluarkan pada atau selepas 28 Julai 2027. Lihat
> [Perubahan dalam MCP: Spesifikasi 2026-07-28](./mcp-2026-07-28.md).

**Sampling** membolehkan pelayan meminta pelengkapan model bahasa daripada aplikasi AI klien. Primitif ini membolehkan pelayan mengakses keupayaan LLM tanpa memasukkan kebergantungan model mereka sendiri:

- **Akses Bebas Model**: Pelayan boleh meminta pelengkapan tanpa menyertakan SDK LLM atau mengurus akses model
- **AI Terikat pada Permintaan**: Pelayan boleh meminta pelengkapan semasa mengendalikan permintaan klien yang disokong, tertakluk pada dasar hos
- **Interaksi LLM Rekursif**: Menyokong senario kompleks apabila pelayan memerlukan bantuan AI untuk pemprosesan
- **Penjanaan Kandungan Dinamik**: Membolehkan pelayan mencipta respons kontekstual menggunakan model hos
- **Sokongan Panggilan Alat**: Pelayan boleh menyertakan `tools` dan `toolChoice` parameter untuk membolehkan model klien memanggil alat semasa sampling

Dalam semakan ini, sampling keserasian membenamkan `sampling/createMessage` dalam
mesej `InputRequiredResult`; ia bukan RPC kendiri daripada pelayan kepada klien.

### Roots

> **Dimansuhkan dalam MCP `2026-07-28`:** Roots masih tersedia untuk
> keserasian, tetapi pelaksanaan baharu patut menghantar direktori atau fail melalui
> parameter alat, URI sumber atau konfigurasi pelayan. Roots layak
> untuk dialih keluar dalam semakan spesifikasi pertama yang dikeluarkan pada atau selepas 28 Julai
> 2027. Lihat
> [Perkara Baharu dalam MCP: Spesifikasi 2026-07-28](./mcp-2026-07-28.md).

**Roots** menyediakan cara piawai untuk klien mengenal pasti lokasi sistem fail
yang berkaitan dengan pelayan:

- **Petunjuk Sistem Fail**: Mengenal pasti direktori dan fail yang berkaitan dengan permintaan
- **Pengesahan Berasingan**: Jangan berikan akses atau kuatkuasakan sempadan keselamatan
- **Keupayaan Mengikut Permintaan**: Klien mengiklankan sokongan Roots dalam metadata permintaan
- **Pengenalpastian Berasaskan URI**: Roots menggunakan `file://` URI untuk mengenal pasti direktori dan fail yang boleh diakses

Dalam MCP `2026-07-28`, pelayan meminta `roots/list` melalui
`InputRequiredResult` semasa memproses permintaan klien yang disokong. Klien
memulangkan Roots apabila ia mencuba semula permintaan asal tersebut.

### Elicitation

**Elicitation** membolehkan pelayan meminta maklumat tambahan atau pengesahan daripada pengguna melalui antara muka klien:

- **Permintaan Input Pengguna**: Pelayan boleh meminta maklumat tambahan apabila diperlukan untuk pelaksanaan alat
- **Dialog Pengesahan**: Meminta kelulusan pengguna untuk operasi yang sensitif atau memberi kesan besar
- **Aliran Kerja Interaktif**: Membolehkan pelayan mewujudkan interaksi pengguna langkah demi langkah
- **Pengumpulan Parameter Dinamik**: Mengumpulkan parameter yang tiada atau pilihan semasa pelaksanaan alat

Elicitation menggunakan kaedah `elicitation/create` di dalam
`InputRequiredResult` untuk mengumpulkan input pengguna melalui antara muka klien.
Hos mesti mengiklankan keupayaan elicitation yang berkaitan. Ia boleh menolak
atau membatalkannya, dan pelayan tidak boleh menganggap cubaan semula akan berlaku. Elicitation borang
tidak boleh mengumpulkan kata laluan, token atau kelayakan sensitif yang lain.

**Elicitation Mod URL**: Pelayan boleh meminta interaksi web di luar jalur.
Hos memaparkan destinasi untuk semakan pengguna; melengkapkan interaksi itu
tidak dengan sendirinya menjadi kebenaran untuk melakukan tindakan alat yang tidak berkaitan. Dalam
semakan ini, klien mengetahui hasilnya dengan mencuba semula permintaan asal, bukan
melalui `notifications/elicitation/complete`.

### Pengelogan

> **Tidak lagi digunakan dalam MCP `2026-07-28`:** Pengelogan kekal tersedia untuk
> keserasian, tetapi pelaksanaan baharu patut menggunakan `stderr` dengan stdio dan
> OpenTelemetry untuk kebolehcerapan berstruktur. Pengelogan layak dialih keluar
> dalam semakan spesifikasi pertama yang dikeluarkan pada atau selepas 28 Julai 2027. Lihat
> [Perkara Baharu dalam MCP: Spesifikasi 2026-07-28](./mcp-2026-07-28.md).

**Pengelogan** membolehkan pelayan menghantar mesej log berstruktur kepada klien untuk penyahpepijatan, pemantauan dan keterlihatan operasi:

- **Sokongan Penyahpepijatan**: Membolehkan pelayan menyediakan log pelaksanaan terperinci untuk penyelesaian masalah
- **Pemantauan Operasi**: Menghantar kemas kini status dan metrik prestasi kepada klien
- **Pelaporan Ralat**: Menyediakan konteks ralat dan maklumat diagnostik terperinci
- **Jejak Audit**: Mewujudkan log menyeluruh bagi operasi dan keputusan pelayan

Pengelogan keserasian memerlukan `io.modelcontextprotocol/logLevel` dalam
permintaan asal `_meta`; tanpanya, pelayan tidak boleh mengeluarkan
`notifications/message`. `logging/setLevel` telah dialih keluar. Jangan sekali-kali menulis log diagnostik
ke stdout pelayan stdio, yang dikhaskan untuk mesej protokol.

## Aliran maklumat dalam MCP

Model Context Protocol (MCP) mentakrifkan aliran maklumat berstruktur antara hos, klien, pelayan dan model. Memahami aliran ini membantu menjelaskan cara permintaan pengguna diproses dan cara alat serta data luaran disepadukan ke dalam respons model.

- **Hos Mencipta Klien**
  Hos mencipta klien protokol untuk pelayan menggunakan stdio atau Streamable HTTP, iaitu dua pengangkutan piawai. Pengangkutan tersuai memerlukan persetujuan yang jelas; WebSocket bukan pengangkutan MCP piawai.

- **Penemuan Versi dan Keupayaan**
  Klien boleh memanggil `server/discover` untuk mengetahui versi dan keupayaan pelayan yang disokong. Setiap permintaan membawa versi dan keupayaan kliennya dalam `_meta`; tiada jabat tangan pemulaan mewujudkan sesi.

- **Permintaan Pengguna**  
  Pengguna berinteraksi dengan hos (contohnya, memasukkan gesaan atau perintah). Hos menyelaraskan perbualan model; klien MCP tidak menggantikan hos atau memanggil model bagi pihaknya.

- **Penggunaan Sumber atau Alat**  
  - Klien boleh meminta konteks atau sumber tambahan daripada pelayan (seperti fail, entri pangkalan data atau artikel pangkalan pengetahuan) untuk memperkaya pemahaman model.
  - Jika model mencadangkan alat (contohnya, untuk mengambil data atau melakukan pengiraan), hos menyemak kebenaran dan sebarang kelulusan yang diperlukan sebelum kliennya menghantar nama dan argumen kepada pelayan.

- **Pelaksanaan Pelayan**  
  Pelayan menerima permintaan sumber atau alat, melaksanakan operasi yang diperlukan (seperti menjalankan fungsi, membuat pertanyaan pangkalan data atau mendapatkan fail), lalu memulangkan hasil kepada klien dalam format berstruktur.

- **Penjanaan Respons**  
  Klien memulangkan hasil protokol kepada hos. Hos menganggap kandungan pelayan sebagai data tidak dipercayai dan menentukan perkara yang hendak disertakan dalam interaksi model.

- **Penyampaian Hasil**  
  Hos menyampaikan respons model serta hasil alat atau sumber yang berkaitan kepada pengguna. MCP tidak menyeragamkan API penyedia model atau antara muka pengguna hos.

Aliran ini membolehkan MCP menyokong aplikasi AI yang canggih, interaktif dan peka konteks dengan menghubungkan model secara lancar kepada alat dan sumber data luaran.

## Seni bina dan lapisan protokol

MCP terdiri daripada dua lapisan seni bina berbeza yang bekerjasama untuk menyediakan rangka kerja komunikasi yang lengkap:

### Lapisan data

Lapisan **Data** melaksanakan protokol teras MCP menggunakan **JSON-RPC 2.0** sebagai asasnya. Lapisan ini mentakrifkan struktur mesej, semantik dan corak interaksi:

#### Komponen teras

- **Protokol JSON-RPC 2.0**: Semua komunikasi menggunakan format mesej JSON-RPC 2.0 piawai untuk panggilan kaedah, respons dan pemberitahuan
- **Pewajaran Versi dan Penemuan**: Mengisytiharkan versi protokol dan keupayaan klien bagi setiap permintaan; `server/discover` mendedahkan sokongan pelayan
- **Primitif Pelayan**: Membolehkan pelayan menyediakan fungsi teras melalui alat, sumber dan gesaan
- **Input Klien**: Menggunakan MRTR untuk elicitation pengguna (meminta input tambahan); Sampling dan Roots kekal sebagai ciri keserasian yang tidak lagi digunakan
- **Pemberitahuan**: Memisahkan langganan perubahan pilihan daripada kemajuan berkaitan permintaan

#### Ciri utama

- **Rundingan Versi Protokol**: Menggunakan pewajaran berasaskan tarikh (YYYY-MM-DD) untuk memastikan keserasian
- **Penemuan Keupayaan**: Klien boleh menemui keupayaan pelayan dan mengisytiharkan keupayaan mereka sendiri dalam setiap permintaan
- **Keadaan Aplikasi yang Jelas**: Keadaan diwakilkan melalui argumen biasa seperti pemegang bakul yang dikeluarkan oleh pelayan, bukannya sesi protokol tersembunyi; pemegang tidak pernah menggantikan kebenaran

### Lapisan pengangkutan

Lapisan **Pengangkutan** mengurus saluran komunikasi, pembingkaian mesej dan pengesahan antara peserta MCP:

#### Mekanisme pengangkutan yang disokong

1. **Pengangkutan STDIO**:
   - Menggunakan JSON yang dipisahkan baris baharu pada input standard/dan output untuk komunikasi proses langsung
   - Sesuai untuk proses setempat pada mesin yang sama tanpa pendengar HTTP
   - Lazim digunakan untuk pelaksanaan pelayan MCP setempat

2. **Pengangkutan Streamable HTTP**:
   - Menggunakan HTTP POST untuk mesej daripada klien kepada pelayan  
   - Memulangkan sama ada JSON atau Server-Sent Events yang khusus untuk permintaan (SSE) sebagai respons, iaitu aliran peristiwa melalui HTTP; klien HTTP mesti menyokong kedua-duanya
   - Membolehkan komunikasi pelayan jauh merentas rangkaian
   - Menggunakan spesifikasi kebenaran OAuth MCP untuk pelayan jauh yang dilindungi
   - Tiada aliran peristiwa GET kendiri; perubahan yang dipilih untuk diterima menggunakan aliran respons `subscriptions/listen` POST

#### Abstraksi pengangkutan

Lapisan pengangkutan mengabstrakkan butiran komunikasi daripada lapisan data, membolehkan format mesej JSON-RPC 2.0 yang sama digunakan merentas semua mekanisme pengangkutan. Abstraksi ini membolehkan aplikasi bertukar antara pelayan setempat dan jauh dengan lancar.

### Pertimbangan keselamatan

Pelaksanaan MCP mesti mematuhi beberapa prinsip keselamatan kritikal untuk memastikan interaksi yang selamat, boleh dipercayai dan terjamin merentas semua operasi protokol:

- **Persetujuan dan Kawalan Pengguna**: Pengguna mesti memberikan persetujuan yang jelas sebelum sebarang data diakses atau operasi dilakukan. Mereka patut mempunyai kawalan yang nyata terhadap data yang dikongsi dan tindakan yang dibenarkan, dengan sokongan antara muka pengguna intuitif untuk menyemak dan meluluskan aktiviti.

- **Privasi Data**: Data pengguna hanya patut didedahkan dengan persetujuan yang jelas dan mesti dilindungi oleh kawalan akses yang sesuai. Pelaksanaan MCP mesti melindungi daripada penghantaran data tanpa kebenaran dan memastikan privasi dikekalkan sepanjang semua interaksi.

- **Keselamatan Alat**: Jadikan alat yang tersedia dan penggunaannya kelihatan, pastikan pengguna boleh menolaknya, dan sahkan operasi yang sensitif atau berakibat besar. MCP tidak mewajibkan dialog pengesahan berasingan untuk setiap panggilan. Kebenaran pada bahagian pelayan tetap diperlukan walaupun hos telah meluluskan panggilan.

Ini ialah tanggungjawab pelaksanaan, bukannya jaminan yang diberikan hanya dengan
menggunakan MCP. Untuk HTTP, sahkan `Origin`, ikat pendengar pembangunan setempat pada
loopback dan sahkan permintaan yang dilindungi. Lihat
[keperluan keselamatan pengangkutan](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Contoh kod: komponen utama

Pelayan stdio lengkap ini mendedahkan `add` alat. Aritmetik memastikan contoh
bersifat deterministik: tiada API cuaca, kelayakan atau akaun penyedia model diperlukan.
Setiap SDK mengendalikan pembingkaian, penemuan, metadata bagi setiap permintaan dan sampul hasil.
Gunakan klien yang dikonfigurasikan untuk MCP `2026-07-28`, bukan klien yang hanya `initialize`-sahaja.
Ini ialah pelaksanaan rujukan, bukannya prasyarat untuk
latihan konsep. Untuk persediaan berpandu, jalankan
[pelajaran pelayan pertama](../03-GettingStarted/01-first-server/README.md) sebaliknya;
ia menyediakan persekitaran dan aliran kerja pengujian.

### .NET: atribut dan suntikan kebergantungan

Dengan .NET SDK 10, cipta projek konsol dan tambah pakej yang dipinkan:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Gantikan `Program.cs` dengan:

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

Bina dengan `dotnet build`. Konfigurasikan klien MCP anda untuk melancarkan `dotnet` dengan
laluan `ConceptsServer.dll` yang telah dikompil. Gunakan DLL yang dikompil
dan bukannya `dotnet run` supaya output binaan tidak mencemarkan stdout.
Atribut menerangkan alat; hos generik .NET mendaftarkannya dan mengurus
penutupan proses pelayan. Abstraksi pengehosan .NET ini bukan hos AI
yang diterangkan lebih awal dalam pelajaran.
Versi protokol yang dinyatakan secara jelas menolak pemulaan legasi.

Sumber: [Panduan mula pantas SDK C# v2.4.0](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
dan [pilihan versi protokol](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: ciri pelayan moden

SDK Java memisahkan protokol moden kepada
`io.modelcontextprotocol.modern`. Ciri alat menyediakan kedua-dua operasi penyenaraian
dan carian mengikut nama; pengangkutan menyediakan protokol tanpa jabat tangan
pemulaan.

Dengan JDK 25 dan Maven, cipta direktori projek kosong dan letakkan fail ini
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

Cipta direktori `src/main/java` di dalam projek, kemudian simpan fail ini sebagai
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

Bina kelas dan salin kebergantungan masa jalannya:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Konfigurasikan klien anda untuk melancarkan `java` dengan argumen `-cp`,
`target/classes;target/dependency/*`dan `AddServer`, menggunakan direktori projek
sebagai direktori kerjanya. Pada Linux dan macOS, gunakan `:` dan bukannya
`;` sebagai pemisah classpath. Ciri ini mengesahkan argumen sebelum
pengendali dijalankan. Pastikan proses terus hidup dengan `start().block()` sehingga stdin ditutup.

Untuk projek Java berasaskan rangka kerja dan arahan binaan, gunakan
[penyelesaian Java pelayan pertama](../03-GettingStarted/01-first-server/solution/java/README.md).
Sumber: [lekapan pelayan stdio moden](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
dan [ciri alat yang disahkan](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: petunjuk jenis dan penghias

Gunakan Python 3.13.17 dan pakej rasmi `mcp` , bukan pakej
pihak ketiga `fastmcp` :

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Jalankan perintah pemasangan dengan pip terkini yang menyokong `--python`, atau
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

Konfigurasikan klien anda untuk melancarkan penterjemah Python persekitaran maya
dengan laluan mutlak `server.py` . Petunjuk jenis menghasilkan skema argumen;
penghias mendaftarkan fungsi tersebut. Pelayan ini menyokong permintaan moden;
SDK ini juga menyokong klien legasi, jadi konfigurasikan klien anda secara jelas untuk
`2026-07-28` semasa mengikuti pelajaran ini.

Sumber: [pelayan minimum Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
dan [pelaksanaan pelayan](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: skema dan kilang pelayan

Gunakan Node.js 26.14.0. Dalam direktori kosong, pasang pakej pelayan modular
dan Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Simpan ini sebagai `server.mjs` (sambungan `.mjs` membolehkan modul ES):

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

Konfigurasikan klien anda untuk melancarkan `node` dengan laluan mutlak `server.mjs` .
`registerTool` mengaitkan skema yang disahkan dengan pelaksanaannya.
`serveStdio` memilih tingkah laku penyajian moden; menyambungkan pelayan terus kepada
`StdioServerTransport` ialah laluan legasi dalam SDK ini, walaupun versi
telah dikonfigurasikan. `legacy: "reject"` menghalang sandaran yang tidak disengajakan.

Sumber: [Contoh pendaftaran TypeScript SDK v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
dan [titik masuk stdio moden](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Cuba operasi yang sama merentas bahasa

Jika anda telah mengkonfigurasi klien moden, hantar `server/discover`, kemudian `tools/list`, dan panggil `add`
dengan `{"a": 2, "b": 3}`. Hasilnya sepatutnya mewakili `5`. SDK mungkin membungkus hasil primitif secara berbeza, jadi periksa
dan, jika ada, `content` serta
`structuredContent` bukannya menganggap setiap SDK mengembalikan teks yang sama.
Hantar juga argumen bukan angka dan pastikan ia gagal, bukannya menghasilkan jumlah yang
berjaya. Periksa versi yang disokong oleh penemuan serta metadata permintaan sebenar:
proses yang sedang berjalan sahaja tidak membuktikan protokol yang disediakannya.

Keempat-empat pelayan sebaris menggunakan stdio dan menunggu input klien; menjalankannya dalam
terminal biasa tidak akan memaparkan respons sembang. Kekalkan stdout khusus
untuk mesej MCP dan gunakan stderr untuk diagnostik. Jika klien tidak dapat memulakan
pelayan, periksa boleh laku serta laluan skrip atau DLL mutlak, direktori kerjanya,
dan versi SDK yang dipasang. Jika penemuan gagal, pastikan klien menggunakan
bukan `2026-07-28` jabat tangan pemulaan yang lebih lama.
Periksa stderr pelayan dan bukannya menganggap proses yang sedang berjalan itu
memberikan respons. Untuk klien berpandu, lihat
[pelajaran klien](../03-GettingStarted/02-client/README.md).

## Keselamatan dan kebenaran

MCP merangkumi beberapa konsep dan mekanisme terbina dalam untuk mengurus keselamatan dan kebenaran sepanjang protokol:

1. **Kawalan Kebenaran Alat**:  
  Klien boleh menentukan alat yang boleh digunakan oleh model bagi setiap permintaan atau aliran kerja.
  Ini mengurangkan pendedahan tidak sengaja kepada model, tetapi bukan kawalan
  akses pada bahagian pelayan. Pelayan mesti membenarkan pemanggil secara bebas bagi setiap permintaan.

2. **Pengesahan**:  
  Pelayan jauh yang dilindungi mematuhi spesifikasi kebenaran OAuth MCP.
  Sahkan token pembawa untuk sumber yang dimaksudkan, dan bezakan
  pengesahan (siapa yang membuat panggilan) daripada kebenaran (perkara yang boleh mereka lakukan).

3. **Pengesahan input**:  
  Setiap alat mentakrifkan jenis dan kekangan yang dijangkakan, dan pelayan mesti mengesahkan
  argumen sebelum pelaksanaan. Pengesahan skema sahaja tidak mencegah suntikan:
  gunakan pertanyaan pangkalan data berparameter, API subprocess yang selamat dan sempadan
  laluan yang jelas dalam pelaksanaan.

4. **Pengehadan Kadar**:  
  Untuk mencegah penyalahgunaan dan memastikan penggunaan sumber pelayan yang adil, pelayan MCP boleh
  melaksanakan pengehadan kadar bagi panggilan alat dan akses sumber. Had kadar boleh
  dikenakan mengikut pengguna, kelayakan, operasi atau secara global.

Dengan menggabungkan mekanisme ini, MCP menyediakan asas yang selamat untuk menyepadukan model bahasa dengan alat dan sumber data luaran, sambil memberikan pengguna dan pembangun kawalan terperinci terhadap akses dan penggunaan.

## Mesej protokol dan aliran komunikasi

Komunikasi MCP menggunakan mesej **JSON-RPC 2.0** berstruktur untuk memudahkan interaksi yang jelas dan boleh dipercayai antara hos, klien dan pelayan. Protokol ini mentakrifkan corak mesej tertentu untuk pelbagai jenis operasi:

### Jenis mesej teras

#### Metadata permintaan dan penemuan

- **Metadata bagi setiap permintaan**: Setiap `2026-07-28` permintaan adalah lengkap dengan sendirinya.
  Versi protokol dan keupayaan klien dalam `_meta` adalah wajib. Identiti klien
  klien (`clientInfo`) ialah SHOULD: contoh dalam kursus ini menghantarnya sebagai
  konvensyen dan menerima permintaan tanpanya. Ketiga-tiganya ialah pernyataan klien yang diisytiharkan sendiri,
  bukannya pengesahan; jangan sekali-kali membenarkan permintaan berdasarkan
  pernyataan itu. Langkah `identity-is-optional` dalam transkrip wayar
  [3.17](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  menguji perkara ini.
- **`server/discover` Permintaan**: Mendapatkan versi protokol yang disokong, identiti pelayan,
  keupayaan dan sambungan apabila klien memerlukannya.
- **Pengepala Streamable HTTP**: Permintaan HTTP merangkumi `MCP-Protocol-Version` dan
  `Mcp-Method`; `tools/call`, `resources/read`, serta `prompts/get` turut merangkumi
  `Mcp-Name`, sepadan dengan `name` atau sumber dalam isi mesej. Pengepala protokol `uri`sumber
  mesti sepadan dengan metadata versi dalam isi mesej.

Pengecam sesi `initialize`/`notifications/initialized` jabat tangan dan peringkat protokol tergolong dalam
semakan protokol terdahulu dan bukan sebahagian daripada MCP `2026-07-28`.

#### Mesej penemuan

- **`tools/list` Permintaan**: Menemui alat yang tersedia daripada pelayan
- **`resources/list` Permintaan**: Menyenaraikan sumber yang tersedia (sumber data)
- **`prompts/list` Permintaan**: Mendapatkan templat gesaan yang tersedia

#### Mesej pelaksanaan

- **`tools/call` Permintaan**: Melaksanakan alat tertentu dengan parameter yang diberikan
- **`resources/read` Permintaan**: Mendapatkan kandungan daripada sumber tertentu
- **`prompts/get` Permintaan**: Mendapatkan templat gesaan dengan parameter pilihan

#### Permintaan input pada pihak klien

- **`elicitation/create`**: Pelayan meminta input pengguna melalui klien
  semasa memproses permintaan klien.
- **`sampling/createMessage`**: Permintaan pelayan yang sudah lapuk untuk pelengkapan LLM.
- **`roots/list`**: Permintaan pelayan yang sudah lapuk untuk punca sistem fail klien.

Di bawah `2026-07-28`, permintaan input pelayan-ke-klien menggunakan corak
`InputRequiredResult` berbilang perjalanan pergi balik dan bukannya bergantung pada sesi berterusan.

#### Mesej pemberitahuan

Pemberitahuan perubahan memerlukan `subscriptions/listen` permintaan yang disokong dengan
penapis ikut serta yang sepadan serta pengakuan. Pemberitahuan ini tidak disiarkan
kepada setiap klien yang disambungkan:

- **`notifications/tools/list_changed`**: Pelayan memberitahu klien tentang perubahan alat
- **`notifications/resources/list_changed`**: Pelayan memberitahu klien tentang perubahan sumber  
- **`notifications/prompts/list_changed`**: Pelayan memberitahu klien tentang perubahan gesaan

Kemajuan berskop permintaan `notifications/progress` memerlukan token kemajuan daripada
klien dan kekal dikaitkan dengan permintaan asalnya, bukannya aliran
langganan perubahan. Hasil penemuan, senarai dan bacaan sumber yang boleh dicache dan telah selesai memerlukan
serta `ttlMs` dan `cacheScope`; gunakan tempoh kesegaran yang diiklankan
dan asingkan cache peribadi mengikut konteks kebenaran, bukan sekadar mengikut
pengguna. Jangan cache hasil sementara MRTR atau hasil percubaan semula yang membawa
`inputResponses` atau `requestState`. Lihat
[langganan](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
dan [caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Struktur mesej

Semua mesej MCP mengikut format JSON-RPC 2.0 yang mengandungi:

- **Mesej Permintaan**: Mengandungi `id` dan `method`; permintaan MCP moden juga memerlukan `params._meta`, walaupun JSON-RPC asas menjadikan `params` pilihan
- **Mesej Respons**: Mengandungi `id` dan sama ada `result` atau `error`  
- **Mesej Pemberitahuan**: Mengandungi `method` dan `params` (tiada `id` atau respons dijangkakan)

Objek hasil yang berjaya juga memerlukan `resultType`: `"complete"` untuk hasil akhir, atau
untuk hasil sementara MRTR. Anggap `"input_required"` yang tiada
`resultType` sebagai `"complete"` hanya daripada pelayan pada semakan protokol terdahulu;
pelayan 2026-07-28 MESTI menghantarnya. Klien MESTI menganggap
`resultType` nilai yang tidak dikenalinya sebagai tidak sah. Ralat protokol
menggunakan ralat JSON-RPC `error`; kegagalan pelaksanaan alat boleh juga berupa hasil alat yang telah selesai dengan
medan `isError: true`. Jangan anggap kedua-duanya sebagai output yang berjaya.

Komunikasi berstruktur ini memastikan interaksi yang boleh dipercayai, dijejaki dan boleh diperluas, serta menyokong senario lanjutan seperti kemas kini masa nyata, rantaian alat dan pengendalian ralat yang mantap.

### Sambungan Tasks

Dalam MCP `2026-07-28`, Tasks ialah sambungan rasmi dan bukannya ciri
teras yang bersifat eksperimen. Ia menggunakan reka bentuk semula `tasks/get`, `tasks/update`, serta
`tasks/cancel` kitar hayat; `tasks/list` telah dialih keluar. API Tasks eksperimen
`2025-11-25` tidak serasi ke belakang dengan sambungan ini. Lihat
[Perkara yang Berubah dalam MCP: Spesifikasi 2026-07-28](./mcp-2026-07-28.md).

**Tasks** menyediakan pembungkus pelaksanaan berterusan untuk mendapatkan hasil tertangguh dan menjejak
status:

- **Operasi Berjalan Lama**: Menjejak pengiraan yang mahal, automasi aliran kerja dan pemprosesan kelompok
- **Hasil Tertangguh**: Menyemak status tugas dan mendapatkan hasil apabila operasi selesai
- **Penjejakan Status**: Memantau kemajuan tugas melalui keadaan kitar hayat yang ditakrifkan
- **Operasi Berbilang Langkah**: Menyokong aliran kerja rumit yang merangkumi pelbagai interaksi

Tasks membungkus permintaan MCP standard untuk membolehkan corak pelaksanaan tak segerak bagi operasi yang tidak dapat diselesaikan serta-merta.

## Perkara utama

- **Seni bina**: MCP menggunakan seni bina klien-pelayan yang hosnya mengurus berbilang sambungan klien kepada pelayan
- **Peserta**: Ekosistem ini merangkumi hos (aplikasi AI), klien (penyambung protokol)dan pelayan (penyedia keupayaan)
- **Mekanisme Pengangkutan**: Komunikasi menyokong stdio (setempat) dan Streamable
  HTTP (jauh); `2026-07-28` menghapuskan aliran peristiwa GET kendiri
- **Primitif Teras**: Pelayan mendedahkan alat (fungsi boleh laksana), sumber (sumber data)dan gesaan (templat)
- **Primitif Klien**: Elicitation menyokong input pengguna, manakala Sampling dan
  Roots dikekalkan hanya sebagai ciri keserasian yang sudah lapuk
- **Sambungan**: Sambungan Tasks rasmi menyediakan pembungkus pelaksanaan berterusan
  untuk operasi yang berjalan lama
- **Asas Protokol**: Dibina pada JSON-RPC 2.0 dengan penentuan versi berasaskan tarikh
  (semasa: `2026-07-28`)
- **Keupayaan Masa Nyata**: Menyokong langganan perubahan ikut serta dan pemberitahuan kemajuan berskop permintaan
- **Keselamatan Diutamakan**: Persetujuan pengguna yang jelas, perlindungan privasi data dan pengangkutan selamat ialah keperluan teras

## Latihan

Berlatih tanpa memasang apa-apa:

1. Seorang pengguna meminta pembantu menjumlahkan 2 dan 3. Kenal pasti hos, klien, pelayan,
   alat, input dan hasil dalam senario ini.
2. Namakan satu tindakan yang patut diambil oleh hos sebelum panggilan alat yang penting.
3. Reka alat yang berguna dalam bidang anda. Tulis namanya, parameter input,
   output yang dijangkakan dan situasi yang mungkin menyebabkan model mencadangkannya.

**Semak jawapan anda:** Aplikasi pembantu ialah hos, komponen MCPnya
ialah klien, dan program kalkulator ialah pelayan. Alatnya `add` alat
menerima `2` serta `3` dan mengembalikan `5`. Hos patut memaparkan tindakan itu dan meminta
pengesahan apabila tindakan itu sensitif atau penting; pelayan tetap mesti
membenarkan permintaan tersebut. Jawapan bagi alat anda sendiri mungkin berbeza.

---

## Langkah seterusnya

Teruskan ke [semakan 2026-07-28](./mcp-2026-07-28.md) untuk memahami
model permintaan semasa dan mengenali contoh yang lebih lama. Kemudian bina
[pelayan pertama](../03-GettingStarted/01-first-server/README.md).
[Pelajaran keselamatan](../02-Security/README.md) menyusuli urutan pengenalan
yang berasaskan latihan amali.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->