# Praktik terbaik dan optimalisasi

Pelajaran ini mengacu pada [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector opsional **2.18.0**.
Lengkapi [solusi bersama](../solution/README.md) sebelum proyek akhir.
Alokasikan 45–90 menit, tidak termasuk penyiapan dan penyediaan sumber daya. Tinjau
lab sebelumnya terlebih dahulu. Tugas pengambilan data langsung, database, pengemasan, dan cloud memerlukan
dependensi opsional masing-masing.

## Tujuan pembelajaran

- Terapkan optimasi performa yang terukur.
- Perkuat batas keamanan aplikasi, identitas, jaringan, dan basis data.
- Rancang pola deployment yang dapat diskalakan.
- Tetapkan prosedur pemantauan, pemeliharaan, dan pemulihan.
- Kendalikan biaya tanpa menyembunyikan kegagalan.
- Sumbangkan peningkatan yang dapat direproduksi kepada komunitas MCP.

## Optimalkan berdasarkan bukti

Pertahankan batas named-query dan tenant saat melakukan penyetelan. Mulailah dengan
rencana kueri, waktu tunggu pool, dan latensi provider pada dataset yang diketahui. Pertahankan hasil yang persis
serta isolasi tenant saat membandingkan perubahan indeks, cache, atau pemeringkatan.

Jangan nonaktifkan pemindaian sekuensial secara global atau menetapkan pengaturan server istimewa pada
checkout pool biasa, atau memperbesar batas pool hanya berdasarkan jumlah CPU. Perhitungkan
setiap replika, proses ingest, tugas pemeliharaan, dan kuota downstream.
Timeout dan pembatalan harus melakukan rollback dan melepas koneksi.

Caching menambahkan batas data baru. Kunci hasil berdasarkan tenant, dengan mempertimbangkan otorisasi atas
identitas/versi kebijakan, argumen kueri, dan model/versi korpus sebagaimana berlaku.
Batasi ukuran dan masa berlaku cache. Pencabutan akses dan pembaruan data memerlukan invalidasi.
Aplikasi pembelajaran ini sengaja menghindari cache global pada proses untuk hasil/embedding,
agar cache tersembunyi tidak dapat membocorkan hasil dari satu penyimpanan ke penyimpanan lain.

## Pertahankan model keamanan tetap utuh

Tinjau [lab keamanan](../02-Security/README.md) sebelum mengekspos jaringan apa pun
endpoint. Daftar periksa produksi mencakup metadata OAuth terkini/PKCE/resource
indikator, validasi respons issuer yang tepat, pemeriksaan audience, token tidak
diteruskan, Host/Origin/perlindungan DNS, hak akses minimum, SQL berparameter,
kunci yang aman per tenant, dan pengujian negatif RLS yang sesungguhnya.

Tidak ada model/argumen alat yang memberikan akses ke penyimpanan. Pegangan kelanjutan harus
eksplisit, terikat pada pemanggil, memiliki cakupan, kedaluwarsa, dan dapat dicabut, dengan otorisasi
diperiksa ulang pada setiap penggunaan. Jangan pernah menjadikan requestState, proses penemuan, pengaturan basis data,
atau koneksi persisten sebagai kredensial identitas.

Pisahkan identitas runtime, penyerapan data, migrasi, pencadangan, dan deployment.
Rotasikan kredensial menggunakan alur kerja operator yang disetujui dan verifikasi bahwa versi lama dari
kredensial/handle tidak lagi berfungsi. Jangan merotasi kredensial sungguhan atau melemahkan
pengaturan keamanan sebagai bagian dari perintah pengujian default tutorial.

## Rencanakan operasional yang andal

Promosikan artefak immutable beserta revisi sumbernya, resolusi dependensi,
bukti pengujian yang dijalankan, dan celah yang diketahui. Periksa ulang perilaku protokol setelah peningkatan SDK
: penemuan, jenis hasil yang diwajibkan, kesalahan versi, MRTR, dan metadata permintaan
merupakan perilaku yang dapat diamati, bukan sekadar kotak centang versi paket.

Pertahankan cadangan yang telah diuji/runbook pemulihan, rencana failover, artefak rollback,
penanggung jawab piket, kebijakan retensi, dan kebijakan percobaan ulang yang dibatasi. Anggarkan biaya untuk log,
penyimpanan basis data/indeks, embedding, jaringan, dan kapasitas menganggur. Penyedia
yang mengalami kesalahan tidak boleh mengembalikan embedding rekaan atau mengklaim hasil kosong yang
berhasil.

Penerapan cloud, interoperabilitas host, dan sasaran tingkat layanan memerlukan
pemeriksaan di lingkungan yang sesuai.

## Penilaian akhir

| Tugas | Bukti penerimaan |
| --- | --- |
| Luncurkan klien resmi | Penemuan terkini beserta laporan terstruktur dengan jumlah seed yang diharapkan |
| Demonstrasikan MRTR | Sesi tanya jawab tanpa pekerjaan DB; hasil terima dan batal |
| Tolak penyimpanan yang tidak berwenang | Tidak ada/pemanggilan provider repositori dan kesalahan eksplisit |
| Verifikasi pengikatan SQL/konteks | Pengujian kontrak offline ditambah pengujian RLS nyata dengan satu pool koneksi |
| Bandingkan hasil pengambilan | Semantik yang berwenang/hasil hybrid dan kumpulan relevansi terukur menggunakan embedding nyata |
| Sesuaikan kueri | Sebelum/rencana sesudahnya, kebenaran yang sama, data latensi yang realistis |
| Kemas aplikasi | Konten image yang ditinjau, runtime non-root, tanpa kredensial tertanam |
| Rancang deployment jarak jauh | Token yang diuji/Origin/batas tenant sebelum paparan ingress |
| Latih operasional | Hasil pemulihan, kriteria rollback, penanggung jawab alert, dan telemetri yang disamarkan |

Selesaikan setiap pemeriksaan yang berlaku sebelum menganggap proyek akhir selesai.
Lulusnya rangkaian pengujian offline saja tidak membuktikan database live/perilaku cloud
atau kesiapan produksi.

## Berkontribusilah secara bertanggung jawab

Ajukan perubahan dengan reproduksi minimal dan SDK saat ini/revisi spesifikasi yang eksplisit
perintah pengujian, dan sumber setiap contoh. Gunakan
[panduan kontribusi](../../CONTRIBUTING.md) serta
[kebijakan keamanan](../../SECURITY.md) untuk kanal pelaporan yang sesuai.

Untuk pekerjaan selanjutnya, tambahkan satu laporan bisnis dengan cakupan terbatas atau evaluasi strategi
pengambilan yang berbeda. Jangan memperluas server agar menerima SQL arbitrer hanya untuk membuat
demo lebih fleksibel.

## Yang Anda pelajari

Jalur lengkap menggabungkan mekanisme MCP saat ini, otoritas eksplisit, model
database yang koheren, adaptor pengambilan nyata, dan operasi berbasis bukti.
[Sebelumnya: pemantauan](../11-Monitoring/README.md) |
[Berikutnya: modul 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->