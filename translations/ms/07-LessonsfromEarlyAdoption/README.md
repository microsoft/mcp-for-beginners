# Pengajaran daripada penggunaan awal

[![Video yang memperkenalkan pengajaran daripada pengguna MCP terawal](../../../translated_images/ms/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Gunakan sumber berversi di bawah jika video memaparkan sintaks SDK yang lebih lama.

MCP menyeragamkan akses kepada alat, sumber dan gesaan. Ia tidak memilih
model, menguatkuasakan pematuhan industri atau menjadikan tindakan alat selamat dengan sendirinya.
Modul ini membezakan **senario pembelajaran ilustrasi** daripada **yang didokumenkan
projek luaran**, kemudian menukar senario itu menjadi aplikasi setempat yang boleh dijalankan.

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pertengahan, dengan panduan mesra pemula. **Tempoh:** 20–40 minit
untuk pelajaran teras dan latihan setempat, tidak termasuk persediaan dan muat turun. Projek
pilihan mengambil masa lebih lama.

## Sebelum anda bermula

Teruskan daripada [Modul 06: Komuniti dan sumbangan](../06-CommunityContributions/README.md).
Semak konsepnya dan fahami cara hos, klien, pelayan, alat, sumber dan
gesaan berfungsi bersama.
Jika perkara ini masih asing, ulang kaji [Konsep teras](../01-CoreConcepts/README.md).
Latihan setempat memerlukan Python dan terminal; arahan
[persediaan](samples/python/README.md) menyatakan versi yang diperlukan. Akaun awan atau
data pelanggan sebenar tidak diperlukan.

Dalam pelajaran ini, **data ujian tetap** ialah data ujian yang ditetapkan, **penghalaan model** bermaksud
memilih penyedia model yang mengendalikan permintaan, dan **keizinan** bermaksud
menyemak sama ada identiti dibenarkan untuk melakukan sesuatu tindakan.
SDK **SDK** ialah kit pembangunan perisian, **skema** menerangkan bentuk
data, dan **pengangkutan** membawa mesej antara klien dengan pelayan.
**JSON-RPC** ialah format mesej yang digunakan MCP untuk permintaan, respons dan
pemberitahuan; **metadata** ialah maklumat tambahan yang dilampirkan pada mesej.
Cache **cache** menyimpan hasil buat sementara waktu untuk digunakan semula; **penyewa** ialah
organisasi atau pelanggan lain yang diasingkan.

Ikuti laluan ini: jalankan klien setempat, baca tiga senario, uji pemahaman anda, kemudian tentukan sama ada mahu meneroka
panduan pelayan
[Microsoft](microsoft-mcp-servers.md). Panduan itu ialah
cabang pilihan sebelum meneruskan ke [Modul 10: Bina aliran kerja MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Objektif pembelajaran

Pada akhir modul ini, anda akan dapat:

- Menganalisis keperluan integrasi sokongan pelanggan, penjagaan kesihatan dan kewangan.
- Membina dan menguji aplikasi MCP dengan alat, sumber dan gesaan.
- Membezakan keupayaan protokol daripada dasar hos, penyedia dan keizinan.
- Menilai pelaksanaan luaran menggunakan sumber dan bukti yang boleh dilaksanakan.
- Mereka bentuk eksperimen untuk penghalaan, pengurusan gesaan dan penjanaan yang disemak.

## Jalankan aplikasi pembelajaran

Mulakan dengan [sampel Python](samples/python/README.md). Ia hanya menggunakan
`mcp==2.3.0` SDK dan data sintetik. Akaun, kunci API, muat turun model,
rekod pesakit, pangkalan data atau sumber berbayar tidak diperlukan.

Pelayan [pelayan](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) mendedahkan tiga alat baca sahaja, satu sumber,
dan satu gesaan. Klien [klien](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) memulakan pelayan itu melalui
input dan output standard (stdio), menemui keupayaannya dan memanggil setiap
ciri. Ikuti README sampel untuk menjalankannya sekali, kemudian biarkan output JSON
terbuka sambil membaca senario di bawah. Jika penemuan tamat masa, rujuk bahagian
penyelesaian masalah sampel dan gunakan nilai jangkaan yang disenaraikan untuk mengikuti
konsep sambil menyiasat ralat tersebut.

Satu bahasa yang boleh dijalankan memastikan pelajaran domain dapat dibandingkan. Untuk bahasa lain,
kaji pelaksanaan berfungsi dalam sampel berversi
[C# sampel](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
dan [sampel Java](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Semua itu ialah artifak Modul 04 yang berasingan, bukannya pelaksanaan C#/dan Java bagi
senario Modul 07 ini.

### Perubahan pada protokol

Log perubahan [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
menerangkan perubahan yang penting untuk contoh ini. SDK mengendalikan mesej protokol
supaya kod aplikasi boleh menumpukan perhatian pada alat dan datanya.

- Permintaan moden adalah kendiri; ia tidak memerlukan
  `initialize`/`notifications/initialized` jabat tangan atau sesi pada peringkat protokol.
- `server/discover` mengiklankan versi dan keupayaan yang disokong.
- Setiap permintaan membawa versi protokol dan keupayaan klien dalam `_meta`.
  Hasil membawa `resultType` untuk mengenal pasti jenisnya. Bagi hasil yang boleh dicache,
  `ttlMs` memberikan masa kesegaran dalam milisaat dan `cacheScope` menunjukkan
  sama ada respons itu dimaksudkan untuk umum atau peribadi.
- Sumber yang tiada menggunakan JSON-RPC `-32602`; revisi yang tidak disokong menggunakan `-32022`.
- Permintaan Streamable HTTP memerlukan `Mcp-Method` dan, jika berkenaan, `Mcp-Name`.
  Sampel ini menggunakan stdio dan **tidak menguji pengepala HTTP atau keizinan jauh**.
- Aplikasi baharu tidak sepatutnya menggunakan Roots, Sampling atau Logging yang sudah lapuk.
  Kekalkan panggilan penyedia model dalam aplikasi dan diagnostik stdio pada stderr.

SDK mengendalikan sampul mesej. Python `Client(mode="2026-07-28")` sahaja bukan
bukti penemuan: mod itu mengisi hasil penemuan setempat. Sampel ini
secara jelas menghantar penemuan kepada subproses dan menggunakan balasan yang disahkan.
SDK juga mungkin menyokong klien lama; ini bukan contoh penolakan sistem lama.

## Tiga senario ilustrasi

Semua ini ialah **senario latihan rekaan**, dan bukan laporan tentang pelanggan yang dinamakan atau tanpa nama.
Tiada pengurangan kos, peningkatan klinikal, penambahbaikan kelajuan penggunaan atau pensijilan pematuhan yang diukur
atau mendasari senario ini.

### Senario 1: Sokongan pelanggan perusahaan

**Masalah:** Pasukan sokongan yang berbeza mahukan jawapan yang konsisten sambil mencuba
penyedia model yang berbeza. Pengetahuan bersama tidak sepatutnya bergantung pada data latihan model atau memberi model kebenaran untuk mengemas kini akaun pelanggan.
akaun pelanggan.

**Reka bentuk aplikasi:** Letakkan artikel sokongan yang diluluskan di sebalik alat baca sahaja,
jadikan semakan artikelnya kelihatan dan dedahkan gesaan semakan yang boleh digunakan semula. Hos
memilih model dan membentangkan respons yang dicadangkan kepada penyemak. Alat berasingan untuk menulis tiket,
jika ditambah kemudian, memerlukan dasar keizinan dan pengesahan tersendiri;
gesaan yang meminta kelulusan bukan mekanisme penguatkuasaan.

**Cuba:** Dalam output klien, cari `support`. Klien memanggil
`lookup_support_article` dengan `topic="billing"`.
Hasilnya mengandungi artikel `KB-DEMO-001`, revisinya, panduan tetap dan
`requires_human_review=true`. `account_access` Topik itu memberi amaran supaya tidak meminta
kata laluan atau token akses. Topik yang tidak diketahui menghasilkan ralat alat yang jelas.

Gesaan `review_support_response` merangkumi artikel dan revisi yang dipilih.
Mendapatkan gesaan tidak menjalankan model atau menghantar respons kepada pelanggan. Sumber itu
`training://scenarios` menerangkan set data tetap dan sempadan data.

**Pengajaran:** MCP menyeragamkan antara muka kepada konteks yang diluluskan. Penghalaan model,
penyimpanan kelayakan, pengasingan cache, penguatkuasaan semakan dan keizinan
sistem tiket kekal sebagai tanggungjawab aplikasi. Anotasi alat ialah petunjuk,
bukannya kawalan akses.

**Latihan reka bentuk:** Cadangkan kunci cache yang mengandungi penyewa, revisi artikel,
konteks keizinan dan konfigurasi model. Terangkan cara pembatalan akses
membatalkan jawapan yang dicache. Jangan cache teks pelanggan semata-mata kerana dua
permintaan kelihatan serupa.

**Ukur sebelum mendakwa terdapat penambahbaikan:** Gunakan soalan sintetik dan
rubrik semakan yang sama bagi setiap penyedia. Catat ketepatan jawapan, atribusi sumber,
latensi, token dan input harga sebenar secara berasingan. Sampel ini tidak membuat panggilan model,
jadi ia tidak memberikan bukti tentang kos model atau kualiti respons.

### Senario 2: Rujukan penjagaan kesihatan dan semakan manusia

**Masalah:** Pasukan klinikal mahu berlatih menyemak ringkasan yang dijana AI
tanpa mendedahkan data pesakit atau mengelirukan pencarian rujukan dengan diagnosis.

**Reka bentuk aplikasi:** Mulakan dengan kes fiksyen tetap dan asal usul yang dinyatakan dengan jelas.
Penggunaan sebenar memerlukan pengesahan identiti, keizinan pada peringkat rekod,
akses minimum yang diperlukan, peraturan pengekalan dan peristiwa audit yang dilindungi
dengan sewajarnya. Organisasi penjagaan kesihatan mesti menilai secara bebas keperluan undang-undang,
klinikal dan kontrak yang berkenaan; tetapan SDK tidak dapat mengesahkan
pematuhan HIPAA.

**Cuba:** Cari `healthcare` dalam output klien. Klien memanggil
`get_training_case` dengan `case_id="DEMO-001"` dan memulangkan
aliran kerja fiksyen serta tiga langkah semakan: sahkan data ujian tetap, bandingkan dengan
sumber yang diluluskan dan dapatkan semakan klinikal yang layak untuk tafsiran.
Ia tidak menerima gejala, sejarah, pengecam pesakit atau pertanyaan sewenang-wenangnya.
ID kes lain dan argumen wajib yang tiada akan gagal.

**Pengajaran:** Tentukan sempadan data sebelum menambah penyambung rekod kesihatan elektronik
(EHR) . Contoh ini mendapatkan rujukan latihan; ia tidak
mendiagnosis, mengesyorkan rawatan, berintegrasi dengan EHR atau menunjukkan keberkesanan klinikal.
keberkesanan klinikal.

**Latihan reka bentuk:** Lukiskan sempadan keizinan antara hos, pelayan
MCP dan stor EHR. Tentukan di mana akses profesional yang membuat permintaan akan
disahkan pada **setiap permintaan**. Terangkan peristiwa audit yang berguna tanpa meletakkan
teks pesakit dalam log diagnostik.

**Ukur sebelum mendakwa terdapat penambahbaikan:** Dengan data ujian tetap sintetik yang diluluskan oleh klinisian,
nilai kesetiaan sumber dan maklumat yang tertinggal. Contoh ini tidak
membuktikan keselamatan klinikal, keberkesanan dunia sebenar atau pematuhan undang-undang: tiada
kajian klinikal, penggunaan sebenar atau penilaian pematuhan dijalankan.

### Senario 3: Pengiraan risiko kewangan

**Masalah:** Beberapa jabatan memerlukan pengiraan yang boleh diulang dengan input yang jelas
dan formula yang boleh dijejaki, bukannya nombor janaan model yang tidak disemak.

**Reka bentuk aplikasi:** Kekalkan pengiraan deterministik dalam kod aplikasi.
Dedahkan input terbatas dan output berstruktur melalui MCP. Versikan formula
secara berasingan daripada protokol dan kekalkan maklumat asal usul yang mencukupi untuk semakan.

**Cuba:** Cari `finance` dalam output klien. Klien memanggil
`estimate_demo_expected_loss` dengan argumen rentetan berikut:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

Formula demonstrasi ialah pendedahan didarab dengan kebarangkalian mungkir,
kemudian didarab dengan satu tolak kadar pemulihan. Jangkaan kerugian ialah `"12.00"` USD.
Output merangkumi rentetan input, `formula_version="demo-el-v1"`,
`synthetic=true`, dan batasan yang menyatakan bahawa ini bukan model risiko terkalibrasi
atau nasihat kewangan.

Amaun ialah rentetan perpuluhan dari sifar hingga `999999999.99`, dengan maksimum dua
tempat perpuluhan. Kebarangkalian dan kadar pemulihan berjulat dari sifar hingga satu, dengan
maksimum empat tempat perpuluhan. Notasi saintifik, nilai bukan terhingga dan
input di luar julat ditolak. `Decimal` Pengiraan aritmetik mengelakkan hanyutan
titik apung binari; amaun akhir menggunakan pembundaran separuh ke atas kepada sen.

**Pengajaran:** Formula yang boleh diulang tidak membuktikan kalibrasi model,
keadilan, kelulusan kawal selia atau kesesuaian untuk pemberian pinjaman atau pelaburan.
Perkara tersebut memerlukan bukti dan tadbir urus yang bebas.

**Latihan reka bentuk:** Tambah versi formula kedua menggunakan data ujian sintetik.
Wajibkan pemilihan versi yang jelas dan kes regresi pada sempadan pembundaran.
Terangkan cara juruaudit membezakan perubahan formula daripada perubahan input.

**Ukur sebelum mendakwa terdapat penambahbaikan:** Semak output yang diketahui, kes sempadan
dan tingkah laku penolakan. Ujian mengesahkan aritmetik dan tingkah laku pengangkutan,
bukan ketepatan ramalan risiko, pengesanan penipuan atau pematuhan kawal selia.

## Belajar daripada projek luaran yang didokumenkan

Baca [panduan pelayan MCP Microsoft](microsoft-mcp-servers.md) untuk mengetahui sumber,
sempadan persediaan dan status keserasian bagi setiap pelayan. Repositori awam
atau halaman web yang boleh diakses tidak membuktikan `2026-07-28` keserasian protokol pada wayar.

### Automasi pelayar dengan Playwright MCP

Sumber [Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
menerangkan alat pelayar yang menggunakan petikan kebolehcapaian berstruktur.
Petikan kebolehcapaian mewakili elemen halaman yang boleh diakses dan
hubungannya sebagai data berstruktur.
Gunakan pelaksanaan penerbit dan bukannya membinanya semula dengan
rekaan `createServer` API.

Untuk eksperimen pembelajaran, gunakan profil pelayar terpencil dan halaman setempat sementara.
Minta navigasi dan pemeriksaan dahulu, kemudian bandingkan sebarang ujian yang dijana
dengan penegasan yang jelas. Anggap kandungan halaman sebagai input yang tidak dipercayai.
Akses pelayar boleh mendedahkan kelayakan dan melakukan penulisan; MCP sendiri tidak
mengasingkan pelayar atau menjadikan setiap interaksi boleh diaudit.

Sebelum bergantung pada Playwright MCP, semak revisi protokol dan tingkah laku pelayar yang disokong
untuk versi yang anda gunakan; ukur kesan produktiviti
secara berasingan.

### Azure MCP dan pengehosan ialah perkara yang berbeza

README [Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
menerangkan alat untuk perkhidmatan Azure dan pilihan pengehosan jauh yang berasingan.
Azure MCP Server tidak sama dengan pengehosan terurus untuk aplikasi MCP sewenang-wenangnya.
Gunakan templat penggunaan yang didokumenkan jika anda memilih untuk menggunakan;
tiada sumber tersuai `mcp.microsoft.com/v1` yang boleh dijalankan dalam pelajaran ini.

Untuk eksperimen, kenal pasti satu operasi baca sahaja dan peranan dengan keistimewaan minimum
yang diperlukannya sebelum menyambungkan akaun. Jangan dayakan operasi tulis
semata-mata untuk meneroka katalog.

Semak akses perkhidmatan Azure, penggunaan, konfigurasi identiti, sempadan
keizinan awan dan revisi protokol untuk persekitaran anda sendiri.

### NLWeb dan Foundry

README [NLWeb](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
menerangkan antara muka laman web perbualan yang menggunakan kandungan web berstruktur dan
keupayaan yang menghadap MCP `ask` . Ia membentangkan pelaksanaan bukti konsep,
bukan jaminan menyeluruh bagi setiap penggunaan.

Repositori [Foundry percubaan lama](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
kini mengarahkan pengguna kepada pratonton Foundry MCP Server jauh. Jangan ikuti arahan pelancaran percubaan lama
seolah-olah ia perkhidmatan semasa.

Semak sokongan protokol dan kesediaan pengeluaran untuk penggunaan tertentu;
jangan anggap mana-mana projek itu mempunyai hasil pelanggan yang telah diukur.

## Projek amali

Ini ialah tugasan lanjutan, bukannya sampel tambahan yang telah disiapkan atau diuji.
Mulakan secara setempat dengan data ujian sintetik dan penyedia olokan.

### Projek 1: Bina penghalaan berbilang penyedia

**Objektif:** Kekalkan satu antara muka MCP sambil membandingkan tiga penyesuai model.

Laksanakan dasar penghalaan pada bahagian hos dengan ID penyedia dan model yang jelas.
Mulakan dengan tiga stub setempat yang deterministik, kemudian uji penyedia yang
tidak tersedia, tamat masa dan format respons yang berbeza. Simpan kelayakan penyedia di luar
prom dan kawalan sumber. Tambahkan cache yang peka penyewa hanya selepas menetapkan peraturan
pembatalan sahnya. Laporkan keputusan penghalaan, kependaman dan ralat tanpa
merekod isi permintaan yang sensitif.

**Bukti penerimaan:** Jalankan set lekapan yang sama melalui setiap penyesuai; tunjukkan
penyedia yang mengendalikan setiap permintaan, uji penyebaran tamat masa dan buktikan
bahawa entri cache tidak boleh merentas sempadan penyewa atau kebenaran. Papan pemuka
hanya berguna jika mencerminkan ukuran ini, bukannya penjimatan yang direka-reka.

### Projek 2: Urus versi prom yang diluluskan

**Objektif:** Versikan, semak dan dapatkan prom melalui API yang konsisten.

Kembangkan senario sokongan dengan stor prom berversi. Asingkan versi draf dan
versi yang diluluskan, kuatkuasakan kelulusan dalam kod aplikasi dan benarkan akses baca
serta perubahan secara berasingan. Sertakan versi prom dalam rekod penilaian.
Untuk MCP moden, jangan jadikan katalog alat bergantung pada permintaan terdahulu
sesuatu sambungan; kuatkuasakan akses kepada data terlindung pada masa pelaksanaan.

**Bukti penerimaan:** Tunjukkan bahawa perubahan tanpa kebenaran gagal, versi yang belum diluluskan
tidak boleh disediakan sebagai versi yang diluluskan dan penilaian boleh dihasilkan semula
berdasarkan versi yang ditetapkan. Gunakan stor ujian setempat sahaja.

### Projek 3: Jana kandungan dengan semakan

**Objektif:** Bina aliran kerja penjanaan dengan semakan, maklum balas dan asal usul.

Gunakan alat sokongan dan prom untuk menyediakan konteks bagi stub model setempat.
Asingkan kandungan yang diperoleh daripada arahan yang dipercayai. Simpan semakan sumber
serta konfigurasi model dan keputusan penyemak bersama setiap draf.
Jadikan penerbitan operasi berasingan yang memerlukan kebenaran secara jelas; jangan tambahkan
penulisan sebenar pada e-mel, tiket atau media sosial untuk latihan ini.

**Bukti penerimaan:** Tunjukkan penjanaan draf, aliran semakan yang ditolak dan diluluskan
serta input yang mengandungi arahan mengelirukan yang disisipkan.
Ukur kesepadanan fakta dengan artikel tetap, bukan kelancaran output sahaja.

## Hala tuju masa depan dan penyelidikan

Anggap perkara ini sebagai soalan untuk disiasat, bukannya jaminan protokol yang telah dilaksanakan:

- Bagaimanakah kebenaran dan kesegaran cache patut berinteraksi merentas organisasi?
- Aliran kerja multimodal yang manakah mendapat manfaat daripada sumber MCP berbanding input alat?
- Bagaimanakah hos boleh membandingkan perubahan skema, kebenaran dan versi sebelum mengaktifkan
  pelayan yang dinaik taraf?
- Apakah bukti yang patut diwajibkan oleh daftar selain penerangan penerbit?
- Bagaimanakah pelaksanaan pinggir patut mengimbangi had sumber dengan kependaman respons?

Bandingkan cadangan dengan
[spesifikasi semasa](https://modelcontextprotocol.io/specification/2026-07-28/)
dan [sambungan](https://modelcontextprotocol.io/extensions/overview).
Jangan gambarkan sambungan pematuhan yang dicadangkan atau proses pensijilan sebagai
ciri yang sudah wujud.

## Uji pemahaman anda

1. Dalam output klien, medan yang manakah menunjukkan bahawa kes penjagaan kesihatan itu
   sintetik? Mengapakah hasil itu tidak membuktikan keberkesanan klinikal?
2. Sahkan bahawa `finance.expected_loss_usd` ialah `"12.00"`. Kira
   1,000 × 0.02 × (1 − 0.40) dan bandingkannya dengan hasil tersebut.
3. Jika prom meminta kelulusan manusia, apakah lagi yang perlu dilakukan oleh aplikasi
   sebelum menerbitkan respons?

**Semak:** Medan `synthetic` objek penjagaan kesihatan itu `true`; lekapan fiksyen
ialah
bukan kajian klinikal. Pengiraannya ialah 12 USD. Aplikasi
mesti menguatkuasakan semakan dan kebenaran sendiri: teks prom sahaja tidak

## menghalang penulisan.

1. Latihan lanjutan
   Gantikan dasar aplikasi bagi satu senario sambil mengekalkan antara muka MCPnya.
2. Kenal pasti ujian yang patut berubah dan yang patut kekal sama.
   Tulis spesifikasi teknikal untuk satu projek amali, termasuk sempadan data,
3. tingkah laku kegagalan dan kriteria penerimaan yang boleh dilaksanakan.
   Pilih pelayan luaran daripada panduan pendamping. Catat keluaran tepatnya,
   versi hos, pengangkutan, respons penemuan dan satu hasil alat baca sahaja.
4. Catat sebarang langkah yang tidak dapat dijalankan dan jelaskan sebabnya.
   Cadangkan eksperimen dalam industri lain. Asingkan matlamat ilustrasi daripada

## hasil yang diukur dan nyatakan perkara yang akan menyangkal hipotesis anda.

- [Sumber tambahan](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [SDK Python rasmi v2.3.0](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Kitar hayat 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Kebenaran 2026-07-28](https://github.com/microsoft/mcp)

## Direktori projek MCP Microsoft

Ringkasan dan langkah seterusnya
Sampel ini menggunakan MCP untuk mendedahkan rujukan sintetik dan aritmetik
deterministik. Aplikasi tetap bertanggungjawab terhadap kebenaran, semakan dan sebarang panggilan
model. Penerangan sumber tentang pelayan luaran tidak membuktikan keserasian

atau keselamatan. [Terokai secara pilihan](microsoft-mcp-servers.md)panduan pelayan Microsoft
, atau [teruskan perjalanan berpandu ke Modul 10: Bina aliran kerja MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->