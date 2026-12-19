# Topik lanjutan dalam MCP

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Contoh Python menggunakan **3.13.17** dan `mcp` SDK resmi **2.3.0**.
Contoh OAuth menggunakan Java **25.0.5.1+2**, Spring AI **2.1.0**, dan
SDK MCP Java **2.2.0**. Lihat [sampel yang dapat dijalankan](./samples/README.md) untuk semua versi provider yang dipatok
serta [penyiapan OAuth](./mcp-oauth2-demo/README.md) untuk versi Maven dan Spring Boot.

[![MCP Lanjutan: Agen AI Aman, Skalabel, dan Multi-modal](../../../translated_images/id/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Pilih gambar untuk menonton video pelajaran.

Jelajahi integrasi multimodal, skalabilitas, keamanan, dan enterprise
integrasi dalam Model Context Protocol (MCP) aplikasi.

## Posisi modul ini

Nomor modul tidak menunjukkan urutan untuk membaca setiap pelajaran. Kembali ke halaman
indeks ini pada dua titik dalam perjalanan terpandu:

1. **Tahap 3: otorisasi.** Selesaikan [Modul 02 keamanan](../02-Security/README.md)
   dan [autentikasi sederhana](../03-GettingStarted/11-simple-auth/README.md).
   Kemudian pelajari [OAuth](./mcp-oauth2-demo/README.md) dan
   [Microsoft Entra ID](./mcp-security-entra/README.md), dalam urutan tersebut. Kembali
   ke [pengujian](../03-GettingStarted/08-testing/README.md) dan penerapan.
2. **Tahap 5: topik lanjutan.** Setelah [Modul 09](../09-CaseStudy/README.md),
   kembali ke sini dan pilih pelajaran lain sesuai tujuan Anda. Mulailah dengan
   [integrasi](./mcp-integration/README.md), atau pilih topik dari tabel.

Pelajaran OAuth dan Entra tingkat menengah; pelajaran lainnya tingkat lanjut.
Alokasikan waktu sekitar **60–120 menit per pelajaran**, tidak termasuk penyiapan, unduhan,
dan penyediaan cloud. Indeks ini untuk navigasi, bukan pelajaran dengan durasi terjadwal.

## Ikhtisar

Gunakan contoh lokal untuk mempelajari perilaku protokol, lalu evaluasi identitas,
ketersediaan layanan, dan kapasitas secara terpisah sebelum menerapkan.

Pelajaran yang dapat dijalankan menggunakan discovery modern dan metadata per permintaan tanpa sebuah
jabat tangan inisialisasi atau sesi protokol. Contoh Roots dan Sampling yang sudah usang
telah digantikan dengan konteks eksplisit dan pemanggilan provider langsung.
Tasks adalah ekstensi opsional, bukan fitur inti eksperimental.
Permintaan bolak-balik beberapa kali (MRTR) memungkinkan server meminta input tambahan dan
klien mencoba kembali operasi dengan respons tersebut.

## Tujuan pembelajaran

Pada akhir pelajaran ini, Anda akan bisa:

- Menerapkan kemampuan multi-modal dalam kerangka kerja MCP
- Merancang arsitektur MCP yang skalabel untuk skenario permintaan tinggi
- Menerapkan praktik terbaik keamanan sesuai prinsip keamanan MCP
- Mengintegrasikan MCP dengan sistem dan kerangka kerja AI enterprise
- Mengoptimalkan kinerja dan keandalan di lingkungan produksi

## Pelajaran dan proyek contoh

| Tautan | Judul | Deskripsi |
| ------ | ------- | ------------- |
| [5.1 Integrasi dengan Azure](./mcp-integration/README.md) | Integrasikan dengan Azure | Pelajari cara mengintegrasikan MCP Server Anda di Azure |
| [5.2 Contoh multimodal](./mcp-multi-modality/README.md) | Contoh MCP multimodal | Contoh untuk audio, gambar, dan respons multimodal |
| [5.3 Contoh MCP OAuth2](./mcp-oauth2-demo/README.md) | Demo OAuth2 | Otorisasi lokal yang terikat pada sumber daya dan alat MCP nyata; deployment Azure memerlukan konfigurasi dan validasi terpisah. |
| [5.4 Konteks eksplisit](./mcp-root-contexts/README.md) | Konteks eksplisit | Teruskan konteks melalui argumen, URI sumber daya, dan handle resmi yang diterbitkan server |
| [5.5 Perutean](./mcp-routing/README.md) | Perutean | Pelajari berbagai jenis perutean |
| [5.6 Panggil model secara langsung](./mcp-sampling/README.md) | Panggil model secara langsung | Ganti Sampling yang sudah usang dengan pemanggilan penyedia yang dibatasi dan dikonfigurasi secara eksplisit |
| [5.7 Penskalaan](./mcp-scaling/README.md) | Penskalaan | Pelajari tentang penskalaan |
| [5.8 Keamanan](./mcp-security/README.md) | Keamanan | Amankan MCP Server Anda |
| [5.9 Contoh Pencarian Web](./web-search-mcp/README.md) | MCP Pencarian Web | Server dan klien MCP Python yang terintegrasi dengan SerpAPI untuk pencarian web, berita, produk, dan tanya jawab secara real-time. Menunjukkan orkestrasi multi-alat, integrasi API eksternal, dan penanganan kesalahan yang tangguh. |
| [5.10 Streaming Real-Time](./mcp-realtimestreaming/README.md) | Streaming | Streaming data real-time kini menjadi kebutuhan penting di dunia berbasis data, saat bisnis dan aplikasi memerlukan akses langsung ke informasi untuk mengambil keputusan tepat waktu. |
| [5.11 Pencarian Web Real-Time](./mcp-realtimesearch/README.md) | Pencarian Web | Pelajari bagaimana MCP mengubah pencarian web real-time dengan menyediakan pendekatan terstandardisasi untuk pengelolaan konteks di berbagai model AI, mesin pencari, dan aplikasi. |
| [5.12 Autentikasi Entra ID untuk Server Model Context Protocol](./mcp-security-entra/README.md) | Autentikasi Entra ID | Microsoft Entra ID menyediakan solusi manajemen identitas dan akses berbasis cloud yang tangguh, membantu memastikan hanya pengguna dan aplikasi yang berwenang yang dapat berinteraksi dengan MCP server Anda. |
| [5.13 Integrasi Agen Microsoft Foundry](./mcp-foundry-agent-integration/README.md) | Integrasi Microsoft Foundry | Pelajari cara mengintegrasikan server Model Context Protocol dengan agen Microsoft Foundry, yang memungkinkan orkestrasi alat yang andal dan kemampuan AI perusahaan melalui koneksi sumber data eksternal yang terstandardisasi. |
| [5.14 Rekayasa Konteks](./mcp-contextengineering/README.md) | Rekayasa Konteks | Peluang masa depan dari teknik rekayasa konteks untuk server MCP, termasuk optimisasi konteks, pengelolaan konteks dinamis, dan strategi rekayasa prompt yang efektif dalam kerangka kerja MCP. |
| [5.15 Transportasi Kustom MCP](./mcp-transport/README.md) | Transportasi Kustom | Pelajari cara menerapkan mekanisme transportasi kustom untuk skenario komunikasi MCP khusus. |
| [5.16 Pendalaman Fitur Protokol](./mcp-protocol-features/README.md) | Fitur Protokol | Kuasai fitur protokol tingkat lanjut, termasuk notifikasi progres, pembatalan permintaan, templat sumber daya, dan pola penanganan kesalahan. |
| [5.17 Penalaran Multi-Agen Adversarial](./mcp-adversarial-agents/README.md) | Agen Adversarial | Gunakan dua agen dengan posisi yang berlawanan dan berbagi satu set alat MCP untuk mendeteksi halusinasi, mengungkap kasus ekstrem, serta menghasilkan keluaran dengan kalibrasi lebih baik melalui debat terstruktur. |
| [5.18 Agen yang Dihosting dengan Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Opsional – memerlukan cloud.** Bangun agen terhosting dengan Python atau .NET yang mendapatkan alatnya dari Microsoft Foundry toolbox, tanyakan kepada pengguna sebelum menggunakan alat yang memerlukan persetujuan, tetapkan versi toolbox, dan gunakan pencarian alat. Memerlukan Azure (sumber daya berbayar). |
| [5.19 Ekstensi beta](./mcp-beta-extensions/README.md) | Ekstensi | **Pilihan.** Bandingkan Skills, Server Cards, dan Events berdasarkan tahap siklus hidup dan tanggal, lalu jalankan fixture Events mode-poll secara lokal. Semuanya bukan bagian inti yang wajib. |
| [5.20 Ekstensi Tasks: kembalikan task, bukan janji](./mcp-tasks/README.md) | Ekstensi | Negosiasikan ekstensi Beta Tasks, kembalikan handle task yang persisten untuk pemanggilan alat yang lama, lalu lakukan polling, berikan masukan dengan `tasks/update`, batalkan, dan lanjutkan setelah memulai ulang. Tasks tetap tidak digunakan jika tidak diaktifkan. |
| [5.21 Kebijakan gateway: otorisasi permintaan yang benar-benar diteruskan oleh gateway](./mcp-gateway-policy/README.md) | Gateway | Periksa perutean dan `Mcp-Param-*` header terhadap isi permintaan, lakukan otorisasi berdasarkan token, tingkatkan cakupan, teruskan konteks pelacakan W3C, dan coba lagi penulisan yang gagal secara aman. Python dan TypeScript, dengan kebijakan APIM opsional. |
| [5.22 Autentikasi perusahaan: siapa yang menerbitkan token ini, dan untuk siapa?](./mcp-enterprise-auth/README.md) | Otorisasi perusahaan (pilihan) | Bandingkan delegasi pengguna, kredensial klien, dan pertukaran Enterprise-Managed Authorization ID-JAG berdasarkan penerbit dan audiens, hanya menggunakan penerbit lokal. Python, TypeScript. |
## Jalankan dan validasi

Untuk contoh Python lokal, buka PowerShell di `05-AdvancedTopics` dan
buat dan aktifkan lingkungan virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

Klien mencetak protokol yang dipilih, alat, sebuah sumber daya, dan hasil observasi terbatas
hasil observasi. Perintah pengujian melaporkan ringkasan lulus/gagal. Jika suatu
Jika kebijakan PowerShell mencegah aktivasi, gunakan `.\.venv\Scripts\python.exe`
sebagai pengganti `python` di setiap perintah. Jika dependensi tidak dapat dipasang,
periksa versi Python dan kesalahan paket sebelum menjalankan ulang.

Di Windows dengan Python 3.13.14, klien stdio dan notebook offline mengalami timeout
saat discovery tanpa `PYTHONUNBUFFERED=1`; pengaturan seperti yang ditunjukkan memungkinkan
keduanya berjalan. Penyebab dasarnya tidak diketahui, dan solusi sementara ini mungkin berperilaku
berbeda pada Python 3.13.17. Jika discovery masih mengalami timeout, gunakan
latihan antrean dalam proses dan laporkan kegagalannya, alih-alih menganggapnya sebagai
proses yang berhasil.

Indeks [contoh](./samples/README.md) memetakan setiap pelajaran ke sumber yang dapat dieksekusi.
Pengujian menggunakan klien MCP resmi yang sesungguhnya dengan batas cloud/penyedia yang disimulasikan.
Notebook [luring](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
tidak memerlukan kredensial cloud. Untuk integrasi agen, gunakan jembatan Python
dan latihan protokol luring.

**BELUM DIVERIFIKASI:** Azure Langsung/Foundry, penyedia identitas eksternal, SerpAPI,
dan deployment broker belum diuji di sini karena sumber daya yang diperlukan
dan kredensial tidak tersedia. Karakteristik beban belum diukur;
ukur karakteristiknya terhadap deployment Anda.
Data lokal sintetis diberi label secara jelas dan
tidak pernah digunakan sebagai fallback produksi. Contoh HTTP aritmetika lokal bukan deployment yang diamankan;
gunakan contoh OAuth untuk transport yang terlindungi dan tinjau persyaratan
[otorisasi](./mcp-security/README.md) yang berlaku.

## Referensi tambahan

Untuk informasi terbaru tentang topik MCP lanjutan, lihat:

- [Dokumentasi MCP](https://modelcontextprotocol.io/)
- [Spesifikasi MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Repositori GitHub](https://github.com/modelcontextprotocol)
- [Proyek Keamanan Aplikasi Terbuka Seluruh Dunia (OWASP) risiko][owasp] -
  Risiko keamanan dan mitigasi
- [Lokakarya keamanan Sherpa](https://azure-samples.github.io/sherpa/) -
  Pelatihan keamanan praktis

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Poin-poin utama

- Implementasi MCP multimodal memperluas kemampuan AI melampaui pemrosesan teks
- Skalakan penerapan perusahaan dengan penskalaan horizontal dan vertikal yang terukur
- Langkah keamanan komprehensif melindungi data dan memastikan kontrol akses yang tepat
- Integrasikan Azure OpenAI dan Microsoft Foundry melalui batasan yang eksplisit
- Optimalkan arsitektur dan kelola sumber daya secara cermat

## Latihan

Rancang implementasi MCP tingkat enterprise untuk kasus penggunaan tertentu:

1. Identifikasi kebutuhan multi-modal untuk kasus penggunaan Anda
2. Gambarkan kontrol keamanan yang dibutuhkan untuk melindungi data sensitif
3. Rancang arsitektur skalabel yang dapat menangani beban yang bervariasi
4. Rencanakan titik integrasi dengan sistem AI enterprise
5. Dokumentasikan potensi hambatan kinerja dan strategi mitigasi

## Sumber daya tambahan

- [Dokumentasi Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Dokumentasi Microsoft Foundry](https://learn.microsoft.com/azure/foundry/)

---

## Selanjutnya

Pada Tahap 3, mulailah dengan [OAuth](./mcp-oauth2-demo/README.md). Pada Tahap 5,
mulailah dengan [integrasi](./mcp-integration/README.md) atau gunakan tabel pelajaran
untuk memilih topik lanjutan. Setelah menyelesaikan topik yang Anda pilih, lanjutkan ke
[kontribusi komunitas](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->