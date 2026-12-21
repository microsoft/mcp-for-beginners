# Pelajaran dari adopsi awal

[![Video yang memperkenalkan pelajaran dari pengguna awal MCP](../../../translated_images/id/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Gunakan sumber berversi di bawah ini jika video menampilkan sintaks SDK yang lebih lama.

MCP menstandarkan akses ke alat, sumber daya, dan prompt. MCP tidak memilih
model, menegakkan kepatuhan industri, atau dengan sendirinya menjamin keamanan tindakan alat.
Modul ini membedakan **skenario pembelajaran ilustratif** dari **proyek eksternal yang
terdokumentasi**, lalu mengubah skenario tersebut menjadi aplikasi lokal yang dapat dijalankan.

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Menengah, dengan panduan yang ramah bagi pemula. **Waktu:** 20–40 menit
untuk pelajaran inti dan latihan lokal, tidak termasuk penyiapan dan unduhan. Proyek
opsional membutuhkan waktu lebih lama.

## Sebelum memulai

Lanjutkan dari [Modul 06: Komunitas dan kontribusi](../06-CommunityContributions/README.md).
Tinjau konsep-konsepnya dan pahami hubungan host, klien, server, alat, sumber daya, dan
prompt.
Jika konsep-konsep ini masih asing, tinjau kembali [Konsep inti](../01-CoreConcepts/README.md).
Latihan lokal memerlukan Python dan terminal;
[petunjuk penyiapannya](samples/python/README.md) mencantumkan versi yang diperlukan. Anda tidak memerlukan akun cloud
atau data pelanggan sungguhan.

Dalam pelajaran ini, **fixture** adalah data uji tetap, **perutean model** berarti
memilih penyedia model yang menangani permintaan, dan **otorisasi** berarti
memeriksa apakah suatu identitas diizinkan melakukan tindakan.
SDK **adalah** kit pengembangan perangkat lunak, **skema** menjelaskan bentuk
data, dan **transport** membawa pesan antara klien dan server.
**JSON-RPC** adalah format pesan yang digunakan MCP untuk permintaan, respons, dan
notifikasi; **metadata** adalah informasi tambahan yang disertakan pada pesan.
Cache **menyimpan** hasil untuk sementara agar dapat digunakan kembali; **tenant** adalah
organisasi atau pelanggan lain yang terisolasi.

Ikuti alur ini: jalankan klien lokal, baca tiga skenario, uji pemahaman Anda, lalu pilih apakah akan menjelajahi
panduan server
[Microsoft](microsoft-mcp-servers.md). Panduan tersebut merupakan
cabang opsional sebelum melanjutkan ke [Modul 10: Membuat alur kerja MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Tujuan pembelajaran

Di akhir modul ini, Anda akan mampu:

- Menganalisis persyaratan integrasi dukungan pelanggan, layanan kesehatan, dan keuangan.
- Membangun dan mencoba aplikasi MCP dengan alat, sumber daya, dan prompt.
- Membedakan kemampuan protokol dari kebijakan host, penyedia, dan otorisasi.
- Mengevaluasi implementasi eksternal menggunakan sumber dan bukti yang dapat dijalankan.
- Merancang eksperimen untuk perutean, pengelolaan prompt, dan pembuatan yang ditinjau.

## Menjalankan aplikasi pembelajaran

Mulailah dengan [contoh Python](samples/python/README.md). Contoh ini hanya menggunakan
`mcp==2.3.0` SDK dan data sintetis. Anda tidak memerlukan akun, kunci API, unduhan model,
rekam medis pasien, basis data, atau sumber daya berbayar.

Server [server](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) menyediakan tiga alat hanya-baca, sebuah sumber daya,
serta sebuah prompt. Klien [klien](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) menjalankan server tersebut melalui
masukan dan keluaran standar (stdio), menemukan kapabilitasnya, lalu memanggil setiap
fitur. Ikuti README contoh untuk menjalankannya sekali, lalu biarkan keluaran JSON tetap
terbuka saat membaca skenario di bawah. Jika penemuan waktu habis, lihat bagian pemecahan masalah
pada contoh dan gunakan nilai yang diharapkan di sana untuk mengikuti
konsep sambil menyelidiki kesalahannya.

Satu bahasa yang dapat dijalankan membuat pelajaran domain lebih mudah dibandingkan. Untuk bahasa lain,
pelajari implementasi yang berfungsi dalam
[contoh# C](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
dan [contoh Java](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Keduanya adalah artefak Modul 04 yang terpisah, bukan implementasi C#/Java dari
skenario Modul 07 ini.

### Perubahan pada protokol

Catatan perubahan [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
menjelaskan perubahan yang relevan untuk contoh-contoh ini. SDK menangani pesan protokol
sehingga kode aplikasi dapat berfokus pada alat dan datanya.

- Permintaan modern bersifat mandiri; permintaan tersebut tidak memerlukan
  `initialize`/`notifications/initialized` jabat tangan atau sesi tingkat protokol.
- `server/discover` mengiklankan versi dan kapabilitas yang didukung.
- Setiap permintaan menyertakan versi protokol dan kapabilitas klien di dalam `_meta`.
  Hasil menyertakan `resultType` untuk mengidentifikasi jenisnya. Untuk hasil yang dapat di-cache,
  `ttlMs` memberikan waktu kesegaran dalam milidetik dan `cacheScope` menunjukkan
  apakah respons ditujukan untuk publik atau privat.
- Sumber daya yang tidak ditemukan menggunakan JSON-RPC `-32602`; revisi yang tidak didukung menggunakan `-32022`.
- Permintaan Streamable HTTP memerlukan `Mcp-Method` dan, jika berlaku, `Mcp-Name`.
  Contoh ini menggunakan stdio dan **tidak menguji header HTTP atau otorisasi jarak jauh**.
- Aplikasi baru sebaiknya tidak menggunakan Roots, Sampling, atau Logging yang sudah usang.
  Simpan pemanggilan penyedia model di aplikasi dan diagnostik stdio di stderr.

SDK menangani pembungkus pesan. Python `Client(mode="2026-07-28")` saja bukan
bukti penemuan: mode tersebut mengisi hasil penemuan lokal. Contoh ini
secara eksplisit mengirim permintaan penemuan ke subproses dan menggunakan balasan yang telah divalidasi.
SDK juga mungkin mendukung klien lama; ini bukan contoh penolakan versi lama.

## Tiga skenario ilustratif

Ini adalah **skenario pelatihan rekaan**, bukan laporan tentang pelanggan yang disebutkan namanya maupun anonim.
Tidak ada bukti pengurangan biaya, peningkatan klinis, percepatan penerapan,
atau sertifikasi kepatuhan yang terukur di balik skenario ini.

### Skenario 1: Dukungan pelanggan perusahaan

**Masalah:** Tim dukungan yang berbeda menginginkan jawaban yang konsisten sambil bereksperimen
dengan penyedia model yang berbeda. Basis pengetahuan bersama tidak boleh bergantung pada data
pelatihan model atau memberi model izin untuk memperbarui akun pelanggan.

**Desain aplikasi:** Tempatkan artikel dukungan yang disetujui di balik alat hanya-baca,
tampilkan revisinya, dan sediakan prompt peninjauan yang dapat digunakan kembali. Host
memilih model dan menyajikan usulan respons kepada peninjau. Alat penulisan tiket terpisah,
jika ditambahkan nanti, memerlukan kebijakan otorisasi dan konfirmasi tersendiri;
prompt yang meminta persetujuan bukan mekanisme penegakan.

**Coba:** Di keluaran klien, temukan `support`. Klien memanggil
`lookup_support_article` dengan `topic="billing"`.
Hasilnya berisi artikel `KB-DEMO-001`, revisinya, panduan tetap, dan
`requires_human_review=true`. `account_access` Topiknya mengingatkan agar tidak meminta
kata sandi atau token akses. Topik yang tidak dikenal menghasilkan kesalahan alat yang jelas.

Prompt `review_support_response` menyertakan artikel dan revisi yang dipilih.
Mengambil prompt tidak menjalankan model atau mengirim respons kepada pelanggan.
`training://scenarios` Sumber daya tersebut menjelaskan kumpulan data tetap dan batas data.

**Pelajaran:** MCP menstandarkan antarmuka untuk konteks yang disetujui. Perutean model,
penyimpanan kredensial, isolasi cache, penegakan peninjauan, dan
izin sistem tiket tetap menjadi tanggung jawab aplikasi. Anotasi alat hanyalah petunjuk,
bukan kontrol akses.

**Latihan desain:** Usulkan kunci cache yang mencakup tenant, revisi artikel,
konteks otorisasi, dan konfigurasi model. Jelaskan bagaimana pencabutan akses
membatalkan jawaban yang tersimpan di cache. Jangan meng-cache teks pelanggan hanya karena dua
permintaan tampak mirip.

**Ukur sebelum menyatakan adanya peningkatan:** Gunakan pertanyaan sintetis yang sama dan
rubrik peninjauan yang sama untuk tiap penyedia. Catat ketepatan jawaban, atribusi sumber,
latensi, token, dan masukan harga aktual secara terpisah. Contoh ini tidak melakukan pemanggilan model,
jadi tidak menyediakan bukti tentang biaya model atau kualitas respons.

### Skenario 2: Referensi layanan kesehatan dan peninjauan manusia

**Masalah:** Tim klinis ingin berlatih meninjau ringkasan buatan AI
tanpa memaparkan data pasien atau mencampuradukkan pengambilan referensi dengan diagnosis.

**Desain aplikasi:** Mulailah dengan kasus fiktif tetap dan asal-usul data yang dinyatakan secara jelas.
Penerapan nyata memerlukan verifikasi identitas, otorisasi tingkat rekam medis,
akses seminimal mungkin, aturan retensi, dan peristiwa audit yang dilindungi
secara tepat. Organisasi layanan kesehatan harus menilai secara mandiri persyaratan hukum,
klinis, dan kontraktual yang berlaku; pengaturan SDK tidak dapat mensertifikasi
kepatuhan HIPAA.

**Coba:** Temukan `healthcare` di keluaran klien. Klien memanggil
`get_training_case` dengan `case_id="DEMO-001"` dan mengembalikan
alur kerja fiktif serta tiga langkah peninjauan: pastikan fixture, bandingkan dengan
sumber yang disetujui, dan mintalah peninjauan klinis yang kompeten untuk interpretasi.
Contoh ini tidak menerima gejala, riwayat, pengenal pasien, atau kueri sembarang.
ID kasus lain dan argumen wajib yang tidak diberikan akan gagal.

**Pelajaran:** Tentukan batas data sebelum menambahkan konektor rekam medis elektronik
(RME) . Contoh ini mengambil referensi pelatihan; contoh ini tidak
mendiagnosis, merekomendasikan perawatan, terintegrasi dengan RME, atau menunjukkan
efektivitas klinis.

**Latihan desain:** Gambarkan batas otorisasi antara host,
server MCP, dan penyimpanan RME. Tentukan di mana akses profesional yang meminta
diverifikasi pada **setiap permintaan**. Jelaskan peristiwa audit yang berguna tanpa memasukkan
teks pasien ke dalam log diagnostik.

**Ukur sebelum menyatakan adanya peningkatan:** Dengan fixture sintetis yang disetujui
klinisi, evaluasi kesetiaan terhadap sumber dan informasi yang terlewat. Contoh ini tidak
membuktikan keamanan klinis, efektivitas di dunia nyata, atau kepatuhan hukum: tidak ada
studi klinis, penerapan nyata, atau penilaian kepatuhan yang dilakukan.

### Skenario 3: Aritmetika risiko keuangan

**Masalah:** Beberapa departemen memerlukan perhitungan yang dapat direproduksi dengan masukan yang jelas
dan rumus yang dapat dilacak, bukan angka buatan model yang tidak ditinjau.

**Desain aplikasi:** Tempatkan perhitungan deterministik di dalam kode aplikasi.
Sediakan masukan terbatas dan keluaran terstruktur melalui MCP. Versikan rumus
secara terpisah dari protokol dan simpan informasi asal-usul yang memadai untuk peninjauan.

**Coba:** Temukan `finance` di keluaran klien. Klien memanggil
`estimate_demo_expected_loss` dengan argumen string berikut:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

Rumus demonstrasi adalah eksposur dikalikan probabilitas gagal bayar,
lalu dikalikan satu dikurangi tingkat pemulihan. Kerugian yang diharapkan adalah `"12.00"` USD.
Keluaran mencakup string masukan, `formula_version="demo-el-v1"`,
`synthetic=true`, dan batasan yang menyatakan bahwa ini bukan model risiko
terkalibrasi atau nasihat keuangan.

Jumlah dinyatakan sebagai string desimal dari nol hingga `999999999.99`, dengan paling banyak dua
angka di belakang koma. Probabilitas dan tingkat pemulihan berada dalam rentang nol hingga satu, dengan
paling banyak empat angka di belakang koma. Notasi ilmiah, nilai tak terhingga, dan
masukan di luar rentang ditolak. `Decimal` Aritmetika
menghindari penyimpangan floating-point biner; jumlah akhir dibulatkan ke sen dengan metode pembulatan setengah ke atas.

**Pelajaran:** Rumus yang dapat direproduksi tidak membuktikan kalibrasi model,
keadilan, persetujuan regulator, atau kesesuaian untuk pinjaman maupun investasi.
Semua itu memerlukan bukti dan tata kelola yang independen.

**Latihan desain:** Tambahkan versi rumus kedua menggunakan fixture sintetis.
Wajibkan pemilihan versi secara eksplisit dan kasus regresi pada batas pembulatan.
Jelaskan bagaimana auditor membedakan perubahan rumus dari perubahan masukan.

**Ukur sebelum menyatakan adanya peningkatan:** Periksa keluaran yang diketahui, kasus batas,
dan perilaku penolakan. Pengujian memverifikasi aritmetika dan perilaku transport,
bukan akurasi prediksi risiko, deteksi penipuan, atau kepatuhan terhadap regulasi.

## Belajar dari proyek eksternal yang terdokumentasi

Baca [panduan server MCP Microsoft](microsoft-mcp-servers.md) untuk mengetahui sumber,
batasan penyiapan, dan status kompatibilitas tiap server. Repositori publik
atau halaman web yang dapat diakses tidak membuktikan `2026-07-28` kompatibilitas wire.

### Otomatisasi browser dengan Playwright MCP

Sumber [Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
menjelaskan alat browser yang menggunakan snapshot aksesibilitas terstruktur.
Snapshot aksesibilitas merepresentasikan elemen halaman yang dapat diakses beserta
hubungannya sebagai data terstruktur.
Gunakan implementasi penerbit, alih-alih mereka-rekanya dengan
API `createServer` rekaan.

Untuk eksperimen pembelajaran, gunakan profil browser terisolasi dan halaman lokal
sementara. Minta navigasi dan pemeriksaan terlebih dahulu, lalu bandingkan pengujian yang dihasilkan
dengan asersi eksplisit. Perlakukan konten halaman sebagai masukan yang tidak tepercaya.
Akses browser dapat memaparkan kredensial dan melakukan penulisan; MCP sendiri tidak
mengisolasi browser dalam sandbox atau menjadikan setiap interaksi dapat diaudit.

Sebelum mengandalkan Playwright MCP, periksa revisi protokol yang didukung dan
perilaku browser untuk versi yang Anda gunakan; ukur dampaknya terhadap produktivitas
secara terpisah.

### Azure MCP dan hosting adalah hal yang berbeda

README [Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
menjelaskan alat untuk layanan Azure dan opsi hosting jarak jauh yang terpisah.
Azure MCP Server tidak sama dengan hosting terkelola untuk aplikasi MCP sembarang.
Jika memilih untuk menerapkan, gunakan templat penerapan yang terdokumentasi;
tidak ada `mcp.microsoft.com/v1` sumber daya kustom yang dapat dijalankan dalam pelajaran ini.

Untuk eksperimen, tentukan satu operasi hanya-baca dan peran dengan hak akses minimum
yang dibutuhkannya sebelum menghubungkan akun. Jangan aktifkan operasi tulis
hanya untuk menjelajahi katalog.

Periksa akses layanan Azure, penerapan, konfigurasi identitas, batas
izin cloud, dan revisi protokol di lingkungan Anda sendiri.

### NLWeb dan Foundry

README [NLWeb](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
menjelaskan antarmuka situs web percakapan yang menggunakan konten web terstruktur dan
kapabilitas `ask` yang menghadap MCP. README tersebut menyajikan implementasi bukti konsep,
bukan jaminan menyeluruh untuk setiap penerapan.

Repositori [Foundry eksperimental lama](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
kini mengarahkan pengguna ke pratinjau Foundry MCP Server jarak jauh. Jangan ikuti
petunjuk peluncuran eksperimental lama seolah-olah itu layanan terkini.

Periksa dukungan protokol dan kesiapan produksi untuk penerapan tertentu;
jangan berasumsi bahwa salah satu proyek memiliki hasil pelanggan yang terukur.

## Proyek praktik

Ini adalah tugas pengembangan, bukan contoh tambahan yang sudah selesai atau diuji.
Mulailah secara lokal dengan fixture sintetis dan penyedia yang dimock.

### Proyek 1: Membangun perutean multi-penyedia

**Tujuan:** Mempertahankan satu antarmuka MCP sambil membandingkan tiga adaptor model.

Terapkan kebijakan perutean di sisi host dengan ID penyedia dan model yang eksplisit.
Mulailah dengan tiga stub lokal deterministik, lalu uji penyedia yang tidak tersedia,
waktu tunggu habis, dan format respons yang berbeda. Simpan kredensial penyedia di luar
prompt dan kontrol sumber. Tambahkan cache yang memperhatikan tenant hanya setelah menetapkan aturan
invalidasinya. Laporkan keputusan perutean, latensi, dan kesalahan tanpa
mencatat isi permintaan yang sensitif.

**Bukti penerimaan:** Jalankan kumpulan fixture yang sama melalui setiap adaptor; tunjukkan
penyedia mana yang menangani setiap permintaan, uji penerusan waktu tunggu habis, dan buktikan
bahwa entri cache tidak dapat melintasi batas tenant atau otorisasi. Dasbor
hanya berguna jika mencerminkan pengukuran ini, bukan penghematan yang direkayasa.

### Proyek 2: Kelola versi prompt yang disetujui

**Tujuan:** Beri versi, tinjau, dan ambil prompt melalui API yang konsisten.

Kembangkan skenario dukungan dengan penyimpanan prompt berversi. Pisahkan versi draf dan
versi yang disetujui, terapkan persetujuan dalam kode aplikasi, serta otorisasi pembacaan
dan perubahan secara terpisah. Sertakan versi prompt dalam catatan evaluasi.
Untuk MCP modern, jangan membuat katalog alat bergantung pada permintaan sebelumnya
dalam suatu koneksi; terapkan kontrol akses ke data yang dilindungi saat eksekusi.

**Bukti penerimaan:** Tunjukkan bahwa perubahan tanpa izin gagal, versi yang belum disetujui
tidak dapat disajikan sebagai versi yang disetujui, dan evaluasi dapat direproduksi
menggunakan versi tertentu. Gunakan hanya penyimpanan pengujian lokal.

### Proyek 3: Buat konten dengan peninjauan

**Tujuan:** Bangun alur kerja pembuatan konten yang mencakup peninjauan, umpan balik, dan asal-usul.

Gunakan alat dukungan dan prompt untuk menyiapkan konteks bagi stub model lokal.
Pisahkan konten yang diambil dari instruksi tepercaya. Simpan revisi sumber,
konfigurasi model, dan keputusan peninjau bersama setiap draf.
Jadikan publikasi sebagai operasi terpisah yang memerlukan otorisasi eksplisit; jangan tambahkan
pengiriman email, tiket, atau unggahan media sosial sungguhan untuk latihan ini.

**Bukti penerimaan:** Peragakan pembuatan draf, alur peninjauan yang ditolak dan disetujui,
serta masukan yang berisi instruksi menyesatkan yang disisipkan.
Ukur kesesuaian faktual dengan artikel tetap, bukan hanya kelancaran keluaran.

## Arah dan riset mendatang

Anggap ini sebagai pertanyaan untuk diselidiki, bukan jaminan protokol yang telah diterapkan:

- Bagaimana otorisasi dan kesegaran cache sebaiknya berinteraksi di berbagai organisasi?
- Alur kerja multimodal mana yang lebih diuntungkan oleh sumber daya MCP daripada masukan alat?
- Bagaimana host dapat membandingkan perubahan skema, izin, dan versi sebelum mengaktifkan
  server yang telah ditingkatkan?
- Bukti apa yang sebaiknya diwajibkan oleh registri selain deskripsi penerbit?
- Bagaimana penerapan edge sebaiknya menyeimbangkan batas sumber daya dengan latensi respons?

Bandingkan proposal dengan
[spesifikasi saat ini](https://modelcontextprotocol.io/specification/2026-07-28/)
dan [ekstensi](https://modelcontextprotocol.io/extensions/overview).
Jangan gambarkan ekstensi kepatuhan atau proses sertifikasi yang diusulkan sebagai
fitur yang sudah tersedia.

## Uji pemahaman Anda

1. Dalam keluaran klien, kolom mana yang menunjukkan bahwa kasus layanan kesehatan tersebut
   bersifat sintetis? Mengapa hasil itu tidak membuktikan efektivitas klinis?
2. Pastikan bahwa `finance.expected_loss_usd` adalah `"12.00"`. Hitung
   1,000 × 0.02 × (1 − 0.40) dan bandingkan dengan hasilnya.
3. Jika prompt meminta persetujuan manusia, apa lagi yang harus dilakukan aplikasi
   sebelum memublikasikan respons?

**Periksa:** kolom objek layanan kesehatan `synthetic` adalah `true`; fixture fiktif
bukanlah studi klinis. Hasil perhitungannya adalah 12 USD. Aplikasi
harus menerapkan peninjauan dan otorisasi sendiri: teks prompt saja tidak
mencegah operasi tulis.

## Latihan lanjutan

1. Ganti kebijakan aplikasi pada salah satu skenario sambil mempertahankan antarmuka MCP-nya.
   Identifikasi pengujian mana yang harus berubah dan mana yang harus tetap sama.
2. Tulis spesifikasi teknis untuk satu proyek praktik, termasuk batas data,
   perilaku saat terjadi kegagalan, dan kriteria penerimaan yang dapat dieksekusi.
3. Pilih server eksternal dari panduan pendamping. Catat rilis persisnya, versi
   host, transport, respons penemuan, dan satu hasil alat hanya-baca.
   Catat langkah apa pun yang tidak dapat Anda jalankan dan jelaskan alasannya.
4. Usulkan eksperimen di industri lain. Pisahkan tujuan ilustratif dari
   hasil terukur, dan nyatakan hal yang akan membantah hipotesis Anda.

## Sumber tambahan

- [SDK Python resmi v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [siklus hidup 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [otorisasi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Direktori proyek MCP Microsoft](https://github.com/microsoft/mcp)

## Ringkasan dan langkah berikutnya

Sampel ini menggunakan MCP untuk menyediakan referensi sintetis dan aritmetika
deterministik. Aplikasi tetap bertanggung jawab atas izin, peninjauan, dan setiap pemanggilan
model. Deskripsi sumber tentang server eksternal tidak membuktikan kompatibilitas
atau keamanan.

Jelajahi juga [panduan server Microsoft](microsoft-mcp-servers.md), atau
lanjutkan perjalanan terpandu ke [Modul 10: Bangun alur kerja MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->