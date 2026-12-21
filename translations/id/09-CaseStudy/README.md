# MCP dalam Aksi: Studi Kasus Dunia Nyata

[![MCP dalam Aksi: Studi Kasus Dunia Nyata](../../../translated_images/id/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Klik gambar di atas untuk melihat video pelajaran ini)_

Model Context Protocol (MCP) mengubah cara aplikasi AI berinteraksi dengan data, alat, dan layanan. Bagian ini menyajikan studi kasus dunia nyata yang menunjukkan penerapan praktis MCP dalam berbagai skenario perusahaan.

## Ikhtisar

Bagian ini menampilkan contoh konkret penerapan MCP, yang menyoroti cara organisasi memanfaatkan protokol ini untuk mengatasi tantangan bisnis yang kompleks. Dengan menelaah studi kasus ini, Anda akan memahami fleksibilitas, skalabilitas, dan manfaat praktis MCP dalam skenario dunia nyata.

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Server eksternal mungkin mendukung revisi yang berbeda; periksa kompatibilitasnya
sebelum menghubungkan. Contoh dokumentasi lokal mendukung revisi yang ditargetkan.

## Alur Anda menelusuri kasus

Setelah [modul 8](../08-BestPractices/README.md), mulailah dengan
[kasus dokumentasi](./docs-mcp/README.md): latihan luringnya memerlukan Python
tetapi tidak memerlukan akun cloud. Lalu pilih kasus yang menarik bagi Anda. Kasus lainnya
terutama merupakan kajian desain; alur kerja langsung opsionalnya memerlukan
layanan eksternal dan mungkin menimbulkan biaya.

| Kasus | Hal yang akan Anda latih | Tingkat dan durasi |
|---|---|---|
| [Pengambilan dokumentasi](./docs-mcp/README.md) | Jalankan klien lokal dan bandingkan hasil luring dengan dokumentasi langsung. | Menengah, 45–90 menit |
| [Agen perjalanan](./travelagentsample.md) | Telusuri permintaan melalui aplikasi dan alat MCP. | Menengah, 20–40 menit |
| [Azure DevOps dan YouTube](./UpdateADOItemsFromYT.md) | Rancang pembaruan yang disetujui dan diperiksa revisinya. | Menengah, 20–40 menit |
| [API Management](./apimsample.md) | Ekspos operasi REST sebagai alat dan pertimbangkan kontrol akses. | Menengah, 20–40 menit |
| [Publikasi sosial](./publora-social-publishing.md) | Rancang pengamanan untuk alat yang mengubah data eksternal. | Menengah, 20–40 menit |
| [Direktori GitHub MCP](#7-github-mcp-registry--accelerating-agentic-integration) | Evaluasi integrasi sebelum memercayainya. | Menengah, 20–40 menit |

Perkiraan tidak mencakup instalasi, unduhan, penyiapan akun, dan penyediaan
cloud. Indeks ini untuk navigasi, bukan pelajaran berwaktu tambahan.
Sebelum memulai, selesaikan latihan inti server dan klien di
[modul 3](../03-GettingStarted/README.md) dan tinjau
[keamanan](../02-Security/README.md). Sebuah *host* MCP adalah aplikasi yang
menggunakan klien MCP untuk berkomunikasi dengan server; sebuah *alat* adalah operasi yang
diekspos server. Lihat [konsep inti](../01-CoreConcepts/README.md) untuk penyegaran.

## Tujuan Pembelajaran Utama

Dengan mempelajari studi kasus ini, Anda akan:

- Memahami cara MCP dapat diterapkan untuk mengatasi masalah bisnis tertentu
- Mempelajari berbagai pola integrasi dan pendekatan arsitektur
- Mengenali praktik terbaik untuk menerapkan MCP di lingkungan perusahaan
- Memperoleh wawasan tentang tantangan dan solusi yang ditemui dalam penerapan dunia nyata
- Mengidentifikasi peluang untuk menerapkan pola serupa dalam proyek Anda sendiri

## Studi Kasus Unggulan

### 1. [Agen Perjalanan Azure AI – Implementasi Referensi](./travelagentsample.md)

Telusuri permintaan perjalanan melalui orkestrator aplikasi dan alat MCP yang
dihosting secara independen. Orkestrator mengoordinasikan agen; MCP menyediakan
batas alat klien-server.

### 2. [Memperbarui Item Azure DevOps dari Data YouTube](./UpdateADOItemsFromYT.md)

Rencanakan pembaruan yang disetujui untuk item kerja Azure DevOps menggunakan
jumlah penayangan YouTube. Tinjau sumber, jumlah, stempel waktu, dan revisi item sebelum menulis apa pun.

### 3. [Pengambilan Dokumentasi Waktu Nyata dengan MCP](./docs-mcp/README.md)

Jalankan klien Python terhadap server dokumentasi lokal yang telah dikurasi. Secara opsional,
bandingkan hasilnya dengan pencarian Microsoft Learn langsung menggunakan kompatibilitas
warisan secara eksplisit.

### 4. [Generator rencana belajar interaktif dengan MCP](./docs-mcp/README.md)

Dalam kasus dokumentasi yang sama, masukkan topik dan durasi untuk menyusun bagian mingguan
dari hasil pencarian. Keluaran ini bukan jawaban yang dihasilkan LLM atau
silabus sertifikasi yang terverifikasi.

### 5. [Dokumentasi dalam Editor dengan Server MCP di VS Code](./docs-mcp/README.md)

Kasus dokumentasi yang sama menyediakan panduan opsional untuk VS Code. Konfigurasikan
server jarak jauh, minta pencarian hanya-baca, dan periksa sumbernya.

### 6. [Pembuatan Server APIM MCP](./apimsample.md)

Pilih operasi API untuk diekspos sebagai alat dan pertimbangkan kontrol akses.
Panduan opsional menggunakan Azure API Management (APIM), yang mungkin menimbulkan biaya.

### 7. [Registri GitHub MCP — Mempercepat Integrasi Agentik](https://github.com/mcp)

Direktori GitHub MCP membantu Anda menemukan integrasi server.

#### Ikhtisar
Server menghubungkan aplikasi ke alat dan data eksternal. Direktori dapat membantu
Anda menemukan kandidat; direktori tidak memastikan keamanan atau kompatibilitasnya.

#### Pernyataan Masalah
Server berbeda dalam penerbit, izin, kualitas, dan versi protokol yang didukung.
Integrasi yang belum dikenal perlu ditinjau sebelum Anda menghubungkannya.

#### Arsitektur Solusi
Periksa entri dan sumber serta petunjuk penyiapan dari penerbit. Periksa
izin yang diminta dan kompatibilitas dengan klien Anda sebelum menghubungkannya.

#### Manfaat potensial
Entri dapat memudahkan pencarian detail konfigurasi. Entri tersebut merupakan titik
awal untuk evaluasi, bukan dukungan resmi.

#### Nilai Strategis
Catat versi dan izin yang Anda tinjau agar orang lain dapat
mengulangi evaluasi tersebut.

#### Coba: Evaluasi sebuah entri

Buka [direktori GitHub MCP](https://github.com/mcp), pilih satu entri,
dan catat penerbit, repositori sumber, izin yang diminta, serta
versi protokol yang didokumentasikan. Jangan instal untuk latihan ini. Jika salah satu
detail tersebut tidak tersedia, tandai sebagai tidak diketahui dan periksa dokumentasi
penerbit sebelum menghubungkannya. Entri direktori membantu penemuan, bukan
bukti bahwa server aman atau mendukung revisi protokol tertentu.

### 8. [Menerbitkan ke Jejaring Sosial dari Agen](./publora-social-publishing.md)

Studi kasus ini membahas **server MCP jarak jauh yang dapat menulis** — server dengan alat yang
dapat melakukan tindakan eksternal — menggunakan publikasi sosial sebagai contoh. Studi ini
mempertimbangkan draf, persetujuan manusia, dan penjadwalan tanpa memerlukan kiriman sungguhan.

Pertimbangkan otorisasi, persetujuan manusia, percobaan ulang yang aman, dan pengujian terisolasi.
Anotasi alat hanyalah petunjuk, bukan penegakan izin.

## Kesimpulan

Kasus-kasus ini menunjukkan beragam penggunaan MCP: membaca dokumentasi, menghubungkan
API yang sudah ada, dan mengoordinasikan pekerjaan yang dapat mengubah data eksternal. Gunakan
pola-pola ini sebagai titik awal, bukan sertifikasi kesiapan produksi.
Verifikasi revisi protokol, SDK, perilaku penyedia, dan otorisasi yang dipilih
di lingkungan tempat Anda hendak menjalankan setiap integrasi.

## Sumber Daya Tambahan

- [Repositori GitHub Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Alat MCP Azure DevOps](https://github.com/microsoft/azure-devops-mcp)
- [Alat MCP Playwright](https://github.com/microsoft/playwright-mcp)
- [Server MCP Microsoft Docs](https://github.com/MicrosoftDocs/mcp)
- [Registri GitHub MCP — Mempercepat Integrasi Agentik](https://github.com/mcp)
- [Contoh Komunitas MCP](https://github.com/microsoft/mcp)

## Uji pemahaman Anda

Pilih satu kasus dan jelaskan aplikasi mana yang mengoordinasikan pekerjaan, operasi mana
yang merupakan alat MCP, dan izin apa yang diperlukan alat tersebut. Misalnya, dalam
kasus dokumentasi, klien Python memanggil alat pencarian hanya-baca; server
tidak mengoordinasikan rencana belajar.

## Selanjutnya

- Sebelumnya: [Modul 8: Praktik terbaik](../08-BestPractices/README.md)
- Mulai: [Pengambilan dokumentasi](./docs-mcp/README.md)
- Setelah kasus-kasus ini: [Modul 5: Topik lanjutan](../05-AdvancedTopics/README.md)
- Lab opsional berikutnya: [Modul 10: Alur kerja AI](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->