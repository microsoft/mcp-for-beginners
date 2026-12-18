# Komuniti dan sumbangan

Pelajaran ini ditujukan kepada [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pertengahan. **Anggaran masa:** 20–40 minit, tidak termasuk persediaan.
Pilihan [latihan amali CSV](samples/python/README.md) memerlukan
anggaran 45–90 minit, tidak termasuk persediaan.

**Sebelum anda bermula:** Selesaikan [Topik lanjutan Modul 05](../05-AdvancedTopics/README.md),
atau semak pelajarannya jika perlu. Anda harus tahu cara klien MCP memanggil sebuah
alat pelayan dan berasa selesa membaca fungsi Python dan JSON. Untuk
latihan pilihan, anda juga memerlukan terminal dan Python; README contoh
menyediakan arahan persediaan.

[![Cara menyumbang kepada MCP: alat, dokumentasi, kod dan banyak lagi](../../../translated_images/ms/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Pilih imej untuk menonton pelajaran. Gunakan sumber berversi di bawah apabila
video menunjukkan sintaks SDK atau prosedur sumbangan yang lebih lama.

## Gambaran Keseluruhan

Sumbang kepada Protokol Konteks Model (MCP) melalui dokumentasi, isu
yang dilaporkan, pembaikan kit pembangunan perisian (SDK) serta pelayan yang diselenggara secara bebas.
Pelajaran ini menggabungkan panduan komuniti dengan alat yang boleh dijalankan untuk
nilai yang dipisahkan dengan koma (CSV), iaitu format teks untuk data berjadual.

SDK ialah pustaka yang membantu anda melaksanakan protokol. Contoh ini menggunakan
Python SDK `mcp==2.3.0` dan CPython `3.13.17`. Versi pakejnya dan
semakan protokol ialah pengecam yang berbeza.

## Objektif pembelajaran

Pada akhir pelajaran ini, anda akan dapat:

- Cari saluran komuniti dan sumbangan MCP yang sesuai.
- Bezakan perubahan spesifikasi daripada sumbangan SDK dan pelayan.
- Jalankan dan terokai alat MCP tersuai.
- Sediakan sumbangan yang khusus dengan bukti yang boleh dihasilkan semula.
- Terangkan cara berkongsi pelayan tanpa mereka-reka API pakej pada peringkat protokol.

## Ekosistem komuniti MCP

Penyelenggara protokol, penyelenggara SDK, pengarang pelayan, penyedia integrasi,
dan pengguna menyumbang dalam repositori yang berbeza. Mulakan dengan panduan
sumbangan projek dan bukannya menganggap satu proses yang sama terpakai di semua tempat.
Satu **isu** menerangkan masalah atau cadangan; satu **permintaan tarik (PR)** mencadangkan
perubahan khusus untuk disemak oleh pihak lain. Pelayan mendedahkan operasi yang dipanggil
**alat**, dan klien meminta operasi tersebut bagi pihak hosnya.

### Saluran dan sumber rasmi

- [Organisasi GitHub MCP](https://github.com/modelcontextprotocol)
- [Dokumentasi MCP](https://modelcontextprotocol.io/)
- [Spesifikasi MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Saluran komunikasi MCP](https://modelcontextprotocol.io/community/communication)
- [Kumpulan kerja dan kumpulan minat](https://modelcontextprotocol.io/community/working-interest-groups)
- [Pelayan rujukan](https://github.com/modelcontextprotocol/servers)
- [Gambaran keseluruhan SDK rasmi](https://modelcontextprotocol.io/docs/sdk)
- [Registri MCP](https://modelcontextprotocol.io/registry/about)

### Sumber komuniti

Direktori yang diselenggarakan komuniti seperti
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) dan
[PulseMCP](https://www.pulsemcp.com/) membantu anda menemui projek. Direktori ini bukan
bukti bahawa pelayan itu selamat, diselenggarakan atau serasi dengan hos anda.
Semak kod sumbernya, sejarah keluaran, kebenaran yang diminta dan bukti ujian.
Gunakan halaman komunikasi rasmi untuk mencari saluran perbincangan terkini
dan bukannya bergantung pada jemputan atau tag yang belum disahkan.

## Menyumbang kepada MCP

### Pilih sumbangan yang tepat

Satu **skema** menerangkan struktur data. Satu **ujian regresi** mengesan satu
masalah yang pernah diperhatikan jika masalah itu berulang.

| Sumbangan | Bukti yang perlu disertakan |
| --- | --- |
| Spesifikasi atau skema | Masalah, semakan, perbincangan kumpulan, prototaip |
| Pembaikan pepijat SDK | Keluaran tepat, langkah penghasilan semula, ujian regresi yang gagal |
| Dokumentasi | Pembetulan yang disokong sumber, pautan, contoh yang boleh dijalankan |
| Alat atau pelayan baharu | Versi, skema, had, ujian, pemasangan |
| Sokongan komuniti | Butiran penghasilan semula tanpa data peribadi |

Gunakan panduan sumbangan spesifikasi untuk perubahan protokol, yang terjejas
penjejak isu SDK untuk pepijat SDK, dan panduan repositori dokumentasi
untuk pembaikan dokumentasi. Pelayan baharu boleh berada dalam repositori mereka sendiri.

Dokumentasi, triage isu, pengujian, bimbingan dan penambahbaikan kebolehcapaian
juga merupakan sumbangan yang bernilai. Patuhi tatakelakuan setiap repositori,
lesen, keperluan sumbangan dan dasar pendedahan bantuan AI.

### Proses menyumbang kepada spesifikasi

Panduan sumbangan rasmi [panduan sumbangan rasmi](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
memerlukan bukti pelaksanaan yang konkrit dan mengarahkan cadangan melalui
[Cadangan Penambahbaikan Spesifikasi (SEP) proses](https://modelcontextprotocol.io/community/sep-guidelines).
Bincangkan cadangan dengan kumpulan kerja yang berkaitan sebelum merangkanya, dan
dapatkan penajaan sebelum menandakan permintaan tarik SEP sebagai sedia untuk semakan.

Pada tarikh semakan, hanya ahli organisasi `modelcontextprotocol` GitHub
boleh membuka permintaan tarik ke repositori spesifikasi.
Bukan ahli hendaklah menggunakan templat isu atau kumpulan kerja supaya sesuatu perubahan dapat
dipertimbangkan. Sekatan ini bukan peraturan umum bagi SDK atau repositori
pelayan bebas; baca panduan masing-masing.

### Sediakan repositori sasaran

Bagi kerja spesifikasi, patuhi versi semasa
[arahan persediaan](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Gunakan tetapannya `.nvmrc` (versi Node) dan fail kunci (versi kebergantungan), bukannya
keperluan masa jalan bagi SDK yang tidak berkaitan. Nama skrip di bawah telah disemak berdasarkan
[`package.json` pada `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Tugas | Skrip hulu |
| --- | --- |
| Sahkan sumber skema TypeScript | `npm run check:schema:ts` |
| Jana semula artifak skema | `npm run generate:schema` |
| Semak dokumentasi | `npm run check:docs` |
| Formatkan kod sumber dan dokumentasi | `npm run format` |
| Pratonton dokumentasi | `npm run serve:docs` |

Latihan CSV setempat tidak menjalankan arahan daripada projek huluan ini. Sesetengahnya memerlukan
shell yang serasi dengan POSIX, seperti Bash; rujuk panduan huluan untuk
persekitaran anda. Jangan edit artifak skema yang dijana secara manual.

## Latihan sumbangan: pelayan CSV tempatan

Alat MCP ialah operasi yang didedahkan oleh pelayan, bukannya subkelas daripada suatu
“pustaka standard” yang ditakrifkan oleh protokol. Contoh yang ditulis khusus untuk kurikulum ini menggunakan
SDK Python rasmi untuk `MCPServer` dan `@mcp.tool()` API.

Buka [sampel yang boleh dijalankan dan arahan persediaan](samples/python/README.md).
Latihan ini pilihan: anda boleh membaca panduan sumbangan dan teruskan
ke Modul 07 tanpa memasang apa-apa. Ia berkomunikasi melalui input dan output standard
input dan output (stdio), saluran setempat antara proses.
Kod sumber lengkap adalah:

- [Pelayan](../../../06-CommunityContributions/samples/python/csv_server.py): ringkaskan CSV, tapis baris berdasarkan satu
  subrentetan literal, atau tukarkan baris kepada rekod yang serasi dengan JSON.
- [Klien](../../../06-CommunityContributions/samples/python/client.py): lancarkan pelayan melalui stdio, hantar
  permintaan penemuan, senaraikan alatnya dan uji setiap operasi.
- [Ujian](../../../06-CommunityContributions/samples/python/test_csv_server.py): sahkan tingkah laku CSV, input yang terhad,
  kegagalan yang kelihatan dan permintaan protokol sebenar.

Latihan ini hanya menerima teks CSV. Ia tidak mengambil URL, membaca fail setempat,
memuatkan model atau memerlukan pandas. Input dihadkan kepada 16,384 bait UTF-8
(pengekodan aksara), 100 baris data dan 32 lajur. Ia menolak
pengepala pendua atau kosong dan lebar baris yang tidak konsisten. Nilai CSV kekal
rentetan: penukaran tidak membuat inferens tentang
jenis numerik, melaksanakan formula atau mengubah suai fail.

### Sumbangkan pembetulan pepijat

Andaikan penapis CSV tersilap menganggap nilai carian pengguna sebagai ungkapan biasa
ungkapan. Rentetan literal `.` kemudian akan sepadan dengan hampir setiap baris dan bukannya satu
titik. Contoh ini
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) memaparkan perkara yang dimaksudkan
dari segi tingkah laku melalui panggilan alat sebenar. Ini ialah latihan kurikulum, bukannya dakwaan
bahawa SDK rasmi mengandungi pepijat itu.

Untuk sumbangan kepada projek sedia ada:

1. Hasilkan semula tingkah laku yang dilaporkan pada keluaran yang tepat.
2. Tambahkan ujian regresi khusus yang gagal sebelum pembaikan.
3. Buat pembetulan sekecil mungkin dan jalankan pemeriksaan yang ditetapkan oleh projek.
4. Huraikan punca, tingkah laku yang dijangka dan hasil yang diperhatikan dalam PR anda.

### Perluas alat

Pilih satu penambahbaikan, seperti memilih subset lajur. Takrifkan
input/kontrak output, kekalkan had sedia ada, tolak lajur yang tidak diketahui,
dan tambah ujian klien sebenar sebelum mengubah pelaksanaan. Jangan pulangkan
mesej kejayaan untuk operasi yang belum dilaksanakan.

Pelayan sudah pun melaksanakan ringkasan, penapisan dan penukaran. Operasi transformasi
sengaja tidak diiklankan; menambahkannya ialah tugasan peluasan,
bukan laluan yang belum selesai yang tersembunyi di sebalik respons yang berjaya.

### Fahami tingkah laku protokol semasa

MCP `2026-07-28` membawa versi, identiti dan keupayaan dalam setiap permintaan;
ia tidak menggunakan jabat tangan pemulaan atau ID sesi MCP. Lihat
[pengurusan versi dan keserasian](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Klien contoh membuat permintaan `server/discover` untuk bertanya kepada pelayan tentang protokol
versi dan keupayaan yang disokongnya. Ia mengesahkan balasan dan memilih
revisi sasaran. Klien Python yang versinya dikunci sebaliknya boleh menggunakan hasil
penemuan yang dibuat secara setempat, jadi permintaan eksplisit itu menyemak pelayan sebenar. Kemudian ia
menyenaraikan alat dan membuat panggilan stdio sebenar.

SDK menjana dan mengesahkan skema input alat (huraian tentang
argumen yang diterima) berdasarkan tandatangan fungsi beranotasinya. Aplikasi
masih menguatkuasakan had bait UTF-8 dan had baris semasa pengesahan.
CSV tidak sah menghasilkan keputusan alat berupa ralat, bukannya data rekaan atau respons kosong yang berjaya.
Ujian juga menyemak penolakan semakan protokol yang tidak disokong.

## Mencipta dan berkongsi pelayan MCP

### Gunakan SDK rasmi

Halaman [Gambaran keseluruhan SDK](https://modelcontextprotocol.io/docs/sdk) memautkan pelaksanaan bahasa
dan tahap sokongannya. Untuk bahasa lain, mulakan dengan
contoh semasa dan manifes pakejnya, bukannya menterjemahkan nama kelas Python
menjadi API yang diteka.

Contoh modul ini yang boleh dijalankan ditulis dalam Python. Untuk bahasa lain, ikuti panduan sumbangan
SDK dan sahkan keluaran yang dipilih sebelum menerbitkannya.

### Kongsi kod dan arahan pemasangan

Kongsi repositori pelayan yang mempunyai lesen, kebergantungan dengan versi tetap dan kod sumber boleh laksana
ujian dan README. Dokumentasikan pengangkutannya, revisi protokol yang disokong
revisi, skema input/skema output, kes ralat, kebenaran dan had sumber.
Bezakan proses stdio setempat daripada perkhidmatan jauh.

Jika mengedarkan pakej Python, ikuti
[Panduan Pengguna Pembungkusan Python](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Gunakan aliran kerja semasa `pyproject.toml` dan uji pemasangan artifak yang dibina
dalam persekitaran yang bersih. Jangan anggap bahawa mengimport pakej rekaan
`mcp_tools` atau `mcp_server` pakej melaksanakan SDK MCP. SDK rasmi
kebergantungan yang digunakan di sini ialah `mcp`.

Latihan ini tidak menerbitkan pakej, menghantar penyenaraian ke registri atau melancarkan
perkhidmatan jauh. Penerbitan memerlukan identiti pakej anda sendiri, kelayakan akses,
dan semakan keluaran. Jangan sekali-kali meletakkan kelayakan akses dalam kod sumber atau log.

### Gunakan MCP Registry yang sedia ada

Registri [MCP rasmi](https://modelcontextprotocol.io/registry/about)
sudah menyediakan penemuan metadata pelayan. Ia merujuk kepada pakej atau
pelayan jauh; ia bukan hos pakej atau registri panggilan alat individu.
Ia kini didokumenkan sebagai pratonton, jadi semak skema semasa dan
[panduan penerbitan](https://modelcontextprotocol.io/registry/quickstart)
sebelum menyerahkan metadata.

Untuk projek komuniti, pertimbangkan untuk menambah baik dokumentasi atau membina sebuah
direktori baca sahaja berdasarkan API yang didokumenkan. Jangan anggap demo dalam memori
CRUD sebagai registri produksi. Penerbitan dan pemadaman memerlukan pengesahan identiti
kebenaran, storan kekal, kawalan penyalahgunaan, dan seorang
pemilik operasi. Senarai dalam registri tidak menggantikan semakan pelayan.

### Makmal: menemui tidak sama dengan mempercayai

[Penemuan tidak sama dengan kepercayaan](discover-vs-trust/README.md) (45–60 minit,
serta elektif pilihan selama 15 minit) membandingkan penyenaraian Registry, satu Server
Card, `server/discover`, dan `tools/list`. Anda mengesahkan secara setempat `server.json`
berdasarkan skema yang ditetapkan dan metadata pakejnya, menetapkan definisi alat supaya
perihalan yang berubah memerlukan kelulusan baharu, dan memastikan proses penemuan berasingan daripada
kebenaran. Perbandingan [sambungan](discover-vs-trust/extensions-comparison.md)
melabelkan Skills, Server Cards dan Events dengan peringkat kitar hayat yang diterbitkan.
Tiada apa-apa diterbitkan ke Registry sebenar.

## Amalan terbaik untuk kolaborasi dan perkongsian

Pastikan permintaan tarik kekal berfokus dan berikan respons yang membina terhadap ulasan. Satu yang berguna
semakan ulasan:

- **Kejelasan:** bolehkah penyumbang lain memasang dan memahami contoh ini?
- **Ketepatan:** adakah ujian merangkumi tingkah laku protokol sebenar dan laluan kegagalan?
- **Keserasian:** adakah SDK, masa jalan dan semakan protokol dinyatakan dengan jelas?
- **Kebenaran:** adakah akses data, panggilan luaran dan kesan sampingan dinyatakan dengan jelas?
- **Kelengkapan:** adakah kebergantungan, batasan dan arahan didokumenkan?

Laporkan kebimbangan keselamatan secara sulit melalui dasar keselamatan
projek sasaran. Jangan dedahkan butiran yang belum diumumkan, token, data CSV peribadi atau
log reproduksi yang sensitif dalam isu atau PR awam.

## Perkara utama

- Pilih repositori yang betul dan ikuti proses sumbangannya yang sedang digunakan.
- Gunakan API SDK rasmi dan kenal pasti contoh kurikulum dengan jujur.
- Uji operasi yang berjaya dan kegagalan melalui pengangkutan sebenar.
- Kongsikan bukti yang boleh dihasilkan semula, bukan dakwaan bahawa contoh yang tidak dilaksanakan berfungsi.
- Asingkan pengedaran pakej, penemuan pelayan dan pemanggilan alat.

## Semak pemahaman anda

1. Pelayan memulangkan baris yang salah untuk penapis literal. Di manakah anda akan melaporkan
   masalah itu, dan bukti apakah yang dapat membantu penyelenggara menghasilkan semula masalah tersebut?
2. Mengapakah penyenaraian dalam registri bukan bukti bahawa pelayan selamat untuk dijalankan?
3. Mengapakah sampel itu secara jelas meminta `server/discover`?

<details>
<summary>Jawapan yang dicadangkan</summary>

1. Gunakan penjejak isu pelayan tersebut dan sertakan versinya, satu
   input yang tidak sensitif, hasil yang dijangka, hasil sebenar dan langkah-langkah untuk menghasilkan semula.
2. Penyenaraian menerangkan pelayan; ia tidak mengesahkan kodnya secara bebas,
   kebenaran, penyelenggaraan atau keserasian.
3. Permintaan ini menyemak versi dan keupayaan yang diiklankan oleh pelayan sebenar,
   dan bukannya bergantung pada hasil penemuan yang dibuat secara setempat oleh klien.

</details>

Untuk latihan, jalankan [latihan CSV pilihan](samples/python/README.md), kemudian
cuba penambahbaikan dalam [Kembangkan alat](#extend-the-tool). Jika anda berkongsi satu
perubahan, ikut dasar sumbangan projek sasaran.

## Sumber tambahan

- [Python SDK `v2.3.0` sumber](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Panduan sumbangan Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [Projek komuniti MCP](https://github.com/topics/model-context-protocol)

## Apa seterusnya

Sebelumnya: [Topik lanjutan](../05-AdvancedTopics/README.md) |
Latihan pilihan: [Contoh CSV setempat](samples/python/README.md) |
Seterusnya: [Pengajaran daripada penerimaan awal](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->