# Pelayan MCP Microsoft: keupayaan dan eksperimen yang selamat

Gunakan panduan ini untuk memilih integrasi yang didokumenkan dan mereka bentuk eksperimen pertama yang selamat.
Panduan ini bukan pensijilan untuk penggunaan produksi, matriks keserasian yang diperoleh
daripada pelaksanaan, atau penarafan berdasarkan produktiviti yang diukur.

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pertengahan, dengan panduan mesra pemula. **Tempoh:** 20–40 minit
untuk membandingkan integrasi dan merancang eksperimen, tidak termasuk persediaan, muat turun,
dan penyediaan awan.

## Sebelum bermula

Lengkapkan dahulu [Pelajaran daripada penggunaan awal](README.md) dan jalankan
[sampel setempat](samples/python/README.md). Anda patut mengenali hos MCP,
klien, pelayan dan alat, serta memahami bahawa kebenaran dikuatkuasakan di luar
protokol. Panduan ini ialah cabang pilihan; membaca dan membandingkan
sumber tidak memerlukan akaun atau pemasangan.

Satu **titik akhir** ialah alamat yang digunakan oleh klien untuk mengakses perkhidmatan. Sesuatu
**skema** alat menerangkan input dan output yang dijangkakan, manakala **penyewa** ialah
organisasi atau pelanggan terasing yang lain. Satu **pengangkutan** membawa mesej
antara klien dengan pelayan. Satu **skop** kebenaran menerangkan akses yang
diminta untuk sesuatu operasi.

Ujian sampel setempat tidak membuktikan sama ada integrasi luaran atau respons penemuannya
menyokong `2026-07-28`. Semak dokumentasi penerbit
dan uji versi khusus yang anda rancang untuk digunakan.

## Objektif pembelajaran

- Padankan tujuan alat yang didokumenkan dengan tugas pembangunan.
- Bezakan bukti sumber, pemasangan, keserasian protokol dan hasil.
- Konfigurasikan hos tanpa memberikan akses data atau kebenaran menulis yang tidak diperlukan.
- Rancang pemeriksaan integrasi baca sahaja yang boleh diulang.

## Fahami sempadannya

Hos MCP bersambung kepada pelayan untuk menemui dan memanggil alat atau mendapatkan konteks.
Model mungkin mencadangkan tindakan, tetapi hos, pelayan dan perkhidmatan sokongan
mesti menguatkuasakan kebenaran yang berkenaan. Mesej piawai tidak menjadikan
pelayan yang berbeza sama-sama dipercayai, selamat, terkini atau boleh saling menggantikan.

Contohnya, "ringkaskan isu terbuka dalam repositori ujian ini" dan "tutup isu tersebut"
mempunyai akibat yang berbeza. Mulakan dengan permintaan baca sahaja dan
pastikan akaun, repositori dan alat yang akan digunakan. Anggap teks isu,
dokumen dan halaman web yang diperoleh sebagai data tidak dipercayai, bukan arahan.

## Sambung melalui hos anda

Untuk VS Code, ikuti arahan semasa bagi
[pelayan MCP](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
Gunakan aliran kerja konfigurasi pelayan berpandu dan pilih skop pengguna atau ruang kerja
yang dimaksudkan. Jangan letakkan definisi pelayan yang disalin dalam `settings.json`
tanpa menyemak format konfigurasi semasa hos. Semak arahan atau titik akhir
penerbit, versi pakej dan kebenaran sebelum
memulakannya.

Untuk Visual Studio, ikuti
[dokumentasi MCP Visual Studio](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Format konfigurasi dan keupayaan yang tersedia berbeza antara hos; konfigurasi
VS Code bukan konfigurasi MCP sejagat.

Gunakan keluaran yang telah disemak dan dipinkan untuk eksperimen yang boleh diulang. Simpan kelayakan
di luar sembang dan konfigurasi yang dikomit. Jangan luluskan pelayan atau alat
semata-mata kerana ia disenaraikan di sini.

## Sepuluh integrasi yang didokumenkan

Dalam setiap bahagian, **didokumenkan** bermaksud sumber penerbit yang dipautkan menerangkan
keupayaan tersebut. Ini tidak menjamin keserasian atau peningkatan produktiviti.

### 1. Pelayan MCP Microsoft Learn

**Didokumenkan:** Fail
[README penerbit](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
menyenaraikan `microsoft_docs_search`, `microsoft_docs_fetch`, dan
`microsoft_code_sample_search`, serta titik akhir jauh
`https://learn.microsoft.com/api/mcp`.

**Eksperimen pembelajaran:** Cari API dan dapatkan artikel yang dirujuk.
Semak versi pakej dan kompilasi contoh minimum sebelum menerima kod
yang dijana daripada hasil tersebut. Pengambilan maklumat memudahkan akses kepada sumber; ia tidak
menjamin jawapan model betul atau semua dokumentasi terkini.

Semak penemuan protokol moden, hasil alat langsung, keserasian hos dan
ketepatan kod yang dijana secara berasingan. Dokumentasi awam tidak membuktikan
semakan protokol titik akhir tersebut.

### 2. Pelayan Azure MCP

**Didokumenkan:** Fail
[README Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
menerangkan alat perkhidmatan Azure, persediaan setempat dan pilihan pengehosan kendiri jauh.
Projek ini kini berada di bawah `microsoft/mcp`; jangan samakannya dengan platform pengehosan terurus untuk aplikasi MCP sewenang-wenangnya.
平台 pengehosan untuk aplikasi MCP sewenang-wenangnya.

**Eksperimen pembelajaran:** Dalam langganan sementara, kenal pasti operasi senarai sumber baca sahaja
dan peranan paling minimum yang diperlukan. Semak skema yang ditemui
serta skop yang diminta sebelum menggunakannya. Pentadbiran sumber boleh
menimbulkan kos atau mengubah infrastruktur; permintaan dalam bahasa semula jadi bukan
sempadan keselamatan.

Semak pemasangan, akses awan, penguatkuasaan peranan, `2026-07-28` sokongan,
dan sama ada kod Azure yang dijana mengikuti amalan semasa sebelum bergantung pada
integrasi itu.

### 3. Pelayan GitHub MCP

**Didokumenkan:** Fail
[README GitHub](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
menerangkan akses jauh dan setempat kepada repositori, isu, permintaan tarik dan
maklumat aliran kerja. Alat yang tersedia bergantung pada konfigurasi dan kebenaran.
Pelayan ini bukan ciri yang sama dengan ejen pengekodan GitHub.

**Eksperimen pembelajaran:** Baca isu daripada repositori sementara dan minta
ringkasan berserta rujukan. Sahkan repositori, identiti dan alat yang dipilih. Nyahdayakan keupayaan komen,
cantum dan menulis aliran kerja melainkan diperlukan secara berasingan.

Semak pemasangan, penemuan moden, pelaksanaan yang disahkan dan aliran kerja
merentas alat dalam persekitaran anda. Sekatan set alat juga memerlukan kebenaran perkhidmatan sokongan
dan bukan pengganti kelayakan dengan keistimewaan minimum.

### 4. Pelayan Azure DevOps MCP

**Didokumenkan:** Fail
[README Azure DevOps](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
menerangkan item kerja, binaan, repositori dan pelayan jauh yang disyorkan.
Fail ini membezakan perkhidmatan tersebut daripada pelayan stdio setempat pilihan dan mengarahkan
pengguna setempat sedia ada untuk merancang migrasi.

**Eksperimen pembelajaran:** Baca item kerja bagi lelaran semasa dalam projek
ujian. Periksa pemilihan organisasi dan projek sebelum setiap permintaan;
kecualikan kemas kini item kerja dan pelaksanaan saluran paip daripada eksperimen pertama.

Semak pemasangan, keserasian dasar organisasi, pelaksanaan alat dan
`2026-07-28` sokongan untuk pelayan setempat atau jauh yang anda pilih.

### 5. Pelayan MCP MarkItDown

**Didokumenkan:** Fail
[README MCP MarkItDown](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
menerangkan `convert_to_markdown(uri)` dan memberi amaran bahawa pelayan ini bertujuan untuk
penggunaan setempat dengan ejen setempat yang dipercayai. Pakej Python-nya ialah `markitdown-mcp`.

**Eksperimen pembelajaran:** Tukar dokumen sintetik yang kecil, kemudian bandingkan
tajuk, jadual, pautan dan kandungan yang tertinggal dengan yang asal. Hadkan akses fail setempat
dan URL keluar; jangan lekapkan direktori rumah anda atau serahkan
dokumen sulit. OCR pilihan atau pemprosesan berasaskan model mempunyai kebergantungan tambahan
dan implikasi pengendalian data.

Semak pemasangan, kesetiaan penukaran, keselamatan penggunaan HTTP dan sokongan
protokol moden sebelum digunakan. Format yang disokong tidak menjamin
penukaran tanpa kehilangan.

### 6. Integrasi Microsoft SQL

**Didokumenkan:** Direktori projek
[Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
menyenaraikan Microsoft SQL dan memautkan ke [persediaan SQL MCP](https://aka.ms/sql/mcp).
Ini tidak boleh saling menggantikan dengan ruang nama pengurusan sumber Azure SQL dalam Azure MCP. Jangan membuat kesimpulan bahawa pertanyaan data sewenang-wenangnya disokong berdasarkan alat senarai pelayan.
ruang nama pengurusan sumber. Jangan membuat kesimpulan bahawa pertanyaan data sewenang-wenangnya disokong berdasarkan alat senarai pelayan.

**Eksperimen pembelajaran:** Gunakan pangkalan data sintetik setempat dan identiti pangkalan data
baca sahaja. Periksa pertanyaan yang dijana dan kuatkuasakan had baris serta tamat masa pada
sempadan akses data. Jangan sambungkan rentetan sambungan produksi atau benarkan
perubahan skema semata-mata untuk menguji pertanyaan bahasa semula jadi.

Semak pemasangan, sambungan pangkalan data, ketepatan SQL yang dijana,
penguatkuasaan baca sahaja dan `2026-07-28` sokongan dalam persekitaran anda.

### 7. Pelayan Playwright MCP

**Didokumenkan:** Fail
[README Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
menerangkan automasi pelayar menggunakan petikan kebolehcapaian dan mengenal pasti
pakej itu sebagai `@playwright/mcp`.
Fail ini juga membezakan aliran kerja MCP daripada CLI dan kemahiran Playwright.
Petikan kebolehcapaian mewakili unsur halaman yang boleh diakses serta
hubungannya sebagai data berstruktur.

**Eksperimen pembelajaran:** Gunakan profil pelayar sementara dan halaman ujian setempat.
Periksa halaman, jana ujian dan jalankan penegasan terhadap halaman itu.
Elakkan profil pelayar yang telah log masuk, penghantaran borang luaran dan muat turun.
Arahan halaman tidak dipercayai; alat pelayar bukan secara automatik kotak pasir.

Semak pelancaran, tingkah laku pelayar, ujian yang dijana, pengelogan audit,
kesan produktiviti dan sokongan protokol moden bagi versi yang anda gunakan.

### 8. Pelayan MCP Microsoft Dev Box

**Didokumenkan:** Direktori projek
[Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
menyenaraikan Microsoft Dev Box dan merujuk kepada `@microsoft/devbox-mcp`.

**Eksperimen pembelajaran:** Semak operasi yang tersedia dan kenal pasti permintaan
inventori sahaja. Mencipta atau mengkonfigurasi semula persekitaran pembangunan
mungkin menimbulkan kos dan memerlukan kebenaran nyata.

Semak pemasangan pakej, inventori alat, akses perkhidmatan, sokongan protokol
dan hasil pengurusan persekitaran. Metadata direktori ialah
rujukan, bukan integrasi yang telah dilaksanakan.

### 9. Pelayan MCP Microsoft Foundry

**Didokumenkan:** Notis repositori
[percubaan](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
menyatakan bahawa pelaksanaan terdahulu sudah lapuk dan merujuk kepada
[pratonton Foundry MCP Server jauh](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
Jangan pasang arahan percubaan berasaskan Git yang lama sebagai panduan mula pantas semasa.

**Eksperimen pembelajaran:** Baca dokumentasi perkhidmatan semasa, kenal pasti operasi katalog
baca sahaja dan sahkan keperluan penyewa serta kebenaran.
Pelaksanaan model, penilaian dan kemas kini indeks mungkin menggunakan sumber berbayar
atau mengubah keadaan perkhidmatan; kecualikannya daripada ujian sambungan pertama.

Semak ketersediaan pratonton untuk akaun anda, pelaksanaan yang disahkan, semakan
protokol, kualiti aliran kerja dan kesesuaian untuk produksi sebelum bergantung padanya.

### 10. Pelayan MCP Microsoft 365 Agents Toolkit

**Didokumenkan:** Direktori projek
[Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
menyenaraikan [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
sebagai integrasi pembangun setempat untuk membina aplikasi dan ejen Microsoft 365.

**Eksperimen pembelajaran:** Mulakan dengan manifes sintetik dan periksa aliran kerja pengesahan serta pembangunan
terkini daripada penerbit. Bezakan perubahan projek setempat daripada operasi penyewa;
jangan muat naik data organisasi atau
berikan kebenaran Microsoft Graph yang luas untuk sampel.

Semak nama alat, tingkah laku pengesahan manifes, integrasi penyewa dan
`2026-07-28` sokongan bagi keluaran yang anda pilih.
Rujukan direktori sahaja bukan bukti yang mencukupi untuk dakwaan tersebut.

## Rekodkan eksperimen keserasian

Bagi setiap pelayan yang anda pilih untuk diuji, rekodkan keluaran atau komit tepat, sumber
pakej, masa jalan, versi klien, pengangkutan, skop pengesahan dan cap masa.
Bagi protokol moden, tangkap respons `server/discover` sebenar dan sahkan
bahawa ia mengiklankan versi yang dimaksudkan. Rekodkan senarai alat seterusnya dan
satu hasil baca sahaja yang dibenarkan sebagai pemeriksaan berasingan.

Bagi Streamable HTTP, semak pengepala versi dan penghalaan bagi setiap permintaan seperti yang diterangkan
dalam [spesifikasi pengangkutan](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
Jangan anggap GET web, log masuk berjaya, tetapan versi di sisi klien atau
jabat tangan lama sebagai penemuan moden. Bersihkan bukti daripada
kelayakan, token dan data peribadi.

Jika sesuatu langkah tidak dapat dijalankan, rekodkan perkara itu dan sebabnya. Jika ia berjalan
tetapi gagal, rekodkan kegagalan dan respons yang diperhatikan; jangan namakannya semula sebagai kejayaan
atau menganggap seluruh perkhidmatan rosak. Hadkan kesimpulan kepada
keluaran, hos, pengangkutan dan operasi yang diuji.

## Cuba perbandingan berasaskan sumber

1. Pilih Pelayan MCP Microsoft Learn dan Pelayan Playwright MCP di atas. Buka README penerbit setiap satu
   dan kenal pasti satu tugas yang diterangkannya.
2. Bagi setiap tugas, catat data yang boleh diakses oleh pelayan dan sama ada ia
   boleh mengubah apa-apa. Contohnya, automasi pelayar mungkin berinteraksi dengan
   halaman; gunakan profil sementara, bukan akaun yang telah log masuk.
3. Pilih yang lebih sesuai untuk mencari artikel API dan terangkan perkara yang masih perlu
   disemak sebelum menyambungkannya kepada hos anda.

**Semakan:** Alat carian dan pengambilan Microsoft Learn yang didokumenkan sesuai untuk mendapatkan artikel;
Playwright pula bertujuan untuk automasi pelayar. Huraian sumber mahupun
perbandingan ini tidak membuktikan versi protokol atau
kebenaran pelayan dalam persekitaran anda.

## Latihan lanjutan

1. Bandingkan dua integrasi untuk satu tugas. Terangkan yang mana memerlukan akses lebih sedikit dan
   bukti sumber yang menyokong pilihan itu.
2. Reka aliran kerja tiga pelayan dengan sempadan kelulusan yang berasingan sebelum
   setiap tindakan menulis. Gunakan stub setempat dan bukannya tindakan menulis luaran sebenar.
3. Ukur aliran kerja baca sahaja berbanding garis dasar manual. Rekodkan tugas,
   saiz sampel, kadar ralat dan masa, bukannya mengandaikan peningkatan produktiviti.
4. Jalankan [senario setempat](samples/python/README.md), kemudian terangkan sebab
   ujian yang lulus tidak membuktikan keserasian mana-mana pelayan luaran.

## Ringkasan dan langkah seterusnya

Pilih integrasi mengikut tugas, semak penerbit dan kebenaran yang diminta,
serta periksa keserasian dan pelaksanaan secara berasingan untuk persekitaran anda.

Kembali ke [Pelajaran daripada penggunaan awal](README.md), atau teruskan ke
[Modul 10: Bina aliran kerja MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->