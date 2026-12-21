# Amalan terbaik dan pengoptimuman

Pelajaran ini ditujukan kepada [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector pilihan **2.18.0**.
Lengkapkan [penyelesaian bersama](../solution/README.md) sebelum projek kemuncak.
Peruntukkan 45–90 minit, tidak termasuk persediaan dan penyediaan sumber. Semak makmal sebelumnya
terlebih dahulu. Tugasan mendapatkan semula data secara langsung, pangkalan data, pemakejan dan awan memerlukan
kebergantungan pilihan masing-masing.

## Objektif pembelajaran

- Laksanakan pengoptimuman prestasi berdasarkan pengukuran.
- Kukuhkan sempadan aplikasi, identiti, rangkaian dan pangkalan data.
- Reka bentuk corak pelaksanaan yang boleh diskalakan.
- Wujudkan prosedur pemantauan, penyelenggaraan dan pemulihan.
- Kawal kos tanpa menyembunyikan kegagalan.
- Sumbangkan penambahbaikan yang boleh diulang kepada komuniti MCP.

## Optimumkan berdasarkan bukti

Kekalkan sempadan named-query dan tenant semasa penalaan. Mulakan dengan
pelan pertanyaan, masa menunggu pool dan kependaman penyedia pada set data yang diketahui. Kekalkan hasil yang tepat
dan pengasingan tenant apabila membandingkan indeks, cache atau perubahan pemeringkatan.

Jangan nyahdayakan imbasan berjujukan secara global, jangan tetapkan tetapan pelayan berkeistimewaan pada
pengambilan sambungan biasa daripada pool, atau tingkatkan had pool berdasarkan bilangan CPU semata-mata. Ambil kira
setiap replika, proses pemasukan data, tugas penyelenggaraan dan kuota hiliran.
Tamat masa dan pembatalan mesti membuat rollback dan melepaskan sambungan.

Cache menambah sempadan data baharu. Kunci hasil berdasarkan penyewa, yang relevan dari segi autorisasi
identiti/versi dasar, argumen pertanyaan dan model/versi korpus yang berkenaan.
Hadkan saiz dan tempoh hayat cache. Pembatalan akses dan kemas kini data memerlukan pembatalan cache.
Aplikasi pengajaran ini sengaja mengelakkan cache hasil yang global pada peringkat proses, dalam bentuk/cache pembenaman,
supaya tiada cache tersembunyi yang boleh membocorkan hasil daripada satu stor kepada stor yang lain.

## Kekalkan model keselamatan seperti sedia ada

Semak [makmal keselamatan](../02-Security/README.md) sebelum mendedahkan sebarang rangkaian
titik akhir. Senarai semak produksi merangkumi metadata OAuth terkini/PKCE/sumber
penunjuk, pengesahan respons pengeluar yang tepat, semakan audience, tiada token
penerusan token, Host/Origin/perlindungan DNS, keistimewaan minimum, SQL berparameter,
kunci yang selamat untuk tenant, dan ujian negatif RLS sebenar.

Tiada model/argumen alat memberikan akses storan. Pemegang kesinambungan mestilah
dinyatakan secara eksplisit, terikat kepada pemanggil, mempunyai skop, mempunyai tempoh luput dan boleh dibatalkan, dengan kebenaran
disemak semula pada setiap penggunaan. Jangan sekali-kali jadikan requestState, penemuan, tetapan pangkalan data,
atau sambungan kekal sebagai bukti kelayakan identiti.

Asingkan identiti masa jalan, pengingesan, migrasi, sandaran dan penggunaan.
Putarkan kelayakan menggunakan aliran kerja operator yang diluluskan dan sahkan bahawa kelayakan lama
kelayakan/pemegang tidak lagi berfungsi. Jangan putarkan kelayakan sebenar atau melemahkan
tetapan keselamatan sebagai sebahagian daripada perintah ujian lalai tutorial.

## Rancang operasi yang boleh dipercayai

Promosikan artifak tidak boleh ubah bersama semakan sumber, penyelesaian kebergantungan,
bukti ujian yang dilaksanakan dan jurang yang diketahui. Semak semula tingkah laku protokol selepas naik taraf SDK: penemuan,
jenis hasil yang diperlukan, ralat versi, MRTR dan permintaan
metadata ialah tingkah laku yang boleh diperhatikan, bukannya sekadar kotak semak versi pakej.

Kekalkan sandaran yang telah diuji/runbook pemulihan, pelan failover, artifak rollback,
pemilik bertugas, dasar pengekalan dan dasar percubaan semula yang terhad. Peruntukkan belanjawan untuk log,
storan pangkalan data/indeks, embedding, rangkaian dan kapasiti melahu. Penyedia
ralat bukan kebenaran untuk memulangkan embedding yang direka-reka atau mendakwa bahawa hasil yang kosong
berjaya diperoleh.

Penerapan awan, kesalingoperasian hos dan objektif tahap perkhidmatan memerlukan
pemeriksaan dalam persekitaran yang berkenaan.

## Penilaian kemuncak

| Tugas | Bukti penerimaan |
| --- | --- |
| Lancarkan klien rasmi | Penemuan semasa serta laporan berstruktur dengan jumlah data benih yang dijangka |
| Demonstrasikan MRTR | Sesi soal jawab tanpa kerja DB; hasil terima dan batal |
| Tolak stor yang tidak dibenarkan | Tiada repositori/panggilan penyedia dan ralat yang jelas |
| Sahkan pengikatan SQL/konteks | Ujian kontrak luar talian serta ujian RLS sebenar dengan kumpulan satu sambungan |
| Bandingkan pengambilan | Semantik yang dibenarkan/hasil hibrid dan set perkaitan terukur menggunakan embedding sebenar |
| Laraskan pertanyaan | Sebelum/pelan selepas, ketepatan yang sama, data kependaman yang realistik |
| Pakejkan aplikasi | Kandungan imej yang disemak, masa jalan bukan akar, tiada kelayakan terbenam |
| Rancang penggunaan jauh | Token yang diuji/Origin/sempadan penyewa sebelum pendedahan ingress |
| Berlatih mengendalikan operasi | Hasil pemulihan, kriteria undur balik, pemilik amaran dan telemetri yang dinyahredaksi |

Lengkapkan setiap pemeriksaan yang berkenaan sebelum menganggap projek capstone selesai.
Lulus suite luar talian sahaja tidak membuktikan pangkalan data langsung/tingkah laku awan
atau kesediaan untuk produksi.

## Menyumbang secara bertanggungjawab

Kemukakan perubahan dengan reproduksi minimum dan spesifikasi SDK/versi semasa, arahan ujian yang jelas
serta sumber setiap contoh. Gunakan repositori
[panduan sumbangan](../../CONTRIBUTING.md) dan
[dasar keselamatan](../../SECURITY.md) sebagai saluran pelaporan yang sesuai.

Untuk kerja seterusnya, tambahkan satu laporan perniagaan dengan skop terhad atau nilai strategi lain untuk
mendapatkan semula data. Jangan luaskan pelayan untuk membenarkan SQL sewenang-wenangnya hanya untuk menjadikan
demo itu lebih fleksibel.

## Perkara yang anda pelajari

Laluan penuh menggabungkan mekanisme MCP semasa, autoriti yang jelas serta kesepaduan
model pangkalan data, penyesuai pengambilan sebenar dan operasi berasaskan bukti.
[Sebelumnya: pemantauan](../11-Monitoring/README.md) |
[Seterusnya: modul 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->