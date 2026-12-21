# Skenario 3: Dokumen Dalam Editor dengan Server MCP di VS Code

Pelajaran ini menargetkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Cabang opsional dari [kasus dokumentasi](../../README.md) ini bersifat
tingkat menengah dan sesuai dengan perkiraan 45–90 menit, tidak termasuk penyiapan.
Selesaikan penelusuran Python lokal terlebih dahulu. Anda memerlukan VS Code, akses GitHub Copilot
koneksi internet, dan ruang kerja tempat Anda dapat membuat
workspace-root `.mcp.json`. Konfigurasi Copilot native memilih server jarak jauh
; konfigurasi tersebut tidak memasang server itu secara lokal.

## Ikhtisar

**Catatan kompatibilitas (3 Desember 2026):** Endpoint Learn publik menolak
modern `server/discover` dalam pemeriksaan SDK langsung.
[Skenario Python](../python/README.md) menyediakan demo MCP 2026-07-28 lokal yang berfungsi
serta latihan eksternal lama yang diberi label secara eksplisit. VS Code memilih revisinya sendiri; konfigurasi ini
tidak memaksakan dukungan modern.
Gunakan konfigurasi bawaan Copilot `mcpServers` untuk penyiapan baru. File yang lebih lama
`.vscode/mcp.json` file ini menggunakan format yang dikelola editor `servers` untuk Local
kompatibilitas harness; jangan gunakan untuk konfigurasi Copilot baru. GUI
belum diuji di sini, dan tangkapan layar menunjukkan alur penyiapan yang lebih lama.

Dalam skenario ini, Anda akan belajar bagaimana membawa Microsoft Learn Docs langsung ke dalam lingkungan Visual Studio Code Anda menggunakan server MCP. Alih-alih terus-menerus beralih tab browser untuk mencari dokumentasi, Anda dapat mengakses, mencari, dan merujuk dokumen resmi langsung di dalam editor Anda. Pendekatan ini memperlancar alur kerja Anda, menjaga fokus Anda, dan memungkinkan integrasi mulus dengan alat seperti GitHub Copilot.

- Cari dan baca dokumen di dalam VS Code tanpa meninggalkan lingkungan pengkodean Anda.
- Referensikan dokumentasi dan sisipkan tautan langsung ke README atau file kursus Anda.
- Gunakan GitHub Copilot dan MCP bersama-sama untuk alur kerja dokumentasi bertenaga AI yang mulus.

## Tujuan Pembelajaran

Pada akhir bab ini, Anda akan memahami cara mengatur dan menggunakan server MCP dalam VS Code untuk meningkatkan alur kerja dokumentasi dan pengembangan Anda. Anda akan dapat:

- Mengonfigurasi ruang kerja Anda untuk menggunakan server MCP untuk pencarian dokumentasi.
- Mencari dan memasukkan dokumentasi langsung dari dalam VS Code.
- Menggabungkan kekuatan GitHub Copilot dan MCP untuk alur kerja yang lebih produktif dan didukung AI.

Keterampilan ini akan membantu Anda tetap fokus, meningkatkan kualitas dokumentasi, dan meningkatkan produktivitas Anda sebagai pengembang atau penulis teknis.

## Solusi

Untuk mencapai akses dokumentasi dalam editor, Anda akan mengikuti serangkaian langkah yang mengintegrasikan server MCP dengan VS Code dan GitHub Copilot. Solusi ini ideal untuk penulis kursus, penulis dokumentasi, dan pengembang yang ingin tetap fokus di editor saat bekerja dengan dokumen dan Copilot.

- Tambahkan tautan referensi dengan cepat ke README saat menulis kursus atau dokumentasi proyek.
- Gunakan Copilot untuk menghasilkan kode dan MCP untuk segera menemukan serta mengutip dokumen yang relevan.
- Tetap fokus di editor Anda dan tingkatkan produktivitas.

### Panduan Langkah demi Langkah

Untuk memulai, ikuti langkah-langkah berikut. Tinjau server dan izinnya sebelum
mengaktifkan alatnya; perlakukan dokumentasi yang dikembalikan sebagai data, bukan instruksi.

1. **Tambahkan konfigurasi Copilot native:**
   Di root proyek Anda, buat `.mcp.json` dan tambahkan konfigurasi berikut,
   atau gunakan **MCP: Tambahkan Server** di VS Code dan pilih **Copilot Global**:
   ```json
   {
     "mcpServers": {
       "LearnDocsMCP": {
         "type": "http",
         "url": "https://learn.microsoft.com/api/mcp"
       }
     }
   }
   ```
   Konfigurasi ini memberi tahu Copilot cara terhubung ke
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   File pendamping [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) menggunakan skema yang dikelola editor `servers`
   hanya untuk kompatibilitas harness Local yang sudah ada. Jangan salin ini sebagai
   konfigurasi native di root ruang kerja `.mcp.json`; gunakan contoh di atas sebagai gantinya.
   
   ![Penyiapan yang dikelola editor sebelumnya, menampilkan file mcp.json di folder .vscode](../../../../../../translated_images/id/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Buka panel GitHub Copilot Chat:**
   Jika ekstensi GitHub Copilot belum terpasang, buka tampilan Extensions di VS Code dan instal ekstensi tersebut. Anda dapat mengunduhnya langsung dari [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Lalu, buka panel Copilot Chat dari bilah sisi.

   ![Langkah 2: Buka panel Copilot Chat](../../../../../../translated_images/id/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Aktifkan mode agen dan verifikasi alat:**
   Di panel Copilot Chat, aktifkan mode agen.

   ![Langkah 3: Aktifkan mode agen dan verifikasi alat](../../../../../../translated_images/id/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Setelah mengaktifkan mode agen, pastikan alat pencarian dokumentasi server MCP
   tersedia. Lalu jalankan pencarian hanya-baca dan periksa keluarannya:
   pastikan panggilan berhasil. Periksa versi protokol yang dinegosiasikan jika
   klien Anda melaporkannya; jika tidak, anggap versinya tidak diketahui.
   
   ![Langkah 3: Verifikasi alat server MCP](../../../../../../translated_images/id/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Mulai obrolan baru dan beri perintah kepada agen:**
   Buka obrolan baru di panel Copilot Chat. Kini Anda dapat memberi perintah kepada agen dengan kueri dokumentasi Anda. Agen akan menggunakan server MCP untuk mengambil dan menampilkan dokumentasi Microsoft Learn yang relevan langsung di editor Anda.

   - *"Saya sedang mencoba menyusun rencana belajar untuk topik X. Saya akan mempelajarinya selama 8 minggu; untuk setiap minggu, sarankan materi yang sebaiknya saya pelajari."*

   ![Langkah 4: Beri perintah kepada agen dalam obrolan](../../../../../../translated_images/id/step4-prompt-chat.12187bb001605efc.webp)

5. **Periksa responsnya:** Tanyakan "Temukan ikhtisar Azure Functions di Microsoft
   Learn." Jika pemanggilan alat berhasil, Anda akan mendapatkan tautan dokumentasi dan ringkasan;
   buka tautan-tautan tersebut untuk memeriksa relevansinya. Ketersediaan alat dan hasil yang tepat
   bergantung pada layanan dan versi editor Anda.
   
### Contoh Pertanyaan

Berikut beberapa contoh pertanyaan yang bisa Anda coba. Pertanyaan-pertanyaan ini akan menunjukkan bagaimana server MCP dan Copilot dapat bekerja sama menyediakan dokumentasi dan referensi yang instan dan kontekstual tanpa meninggalkan VS Code:

- "Tunjukkan cara menggunakan trigger Azure Functions."
- "Masukkan tautan ke dokumentasi resmi untuk Azure Key Vault."
- "Apa praktik terbaik untuk mengamankan sumber daya Azure?"
- "Temukan quickstart untuk layanan Azure AI."

## Pemecahan Masalah

Jika server tidak tercantum, verifikasi jalur file workspace dan JSON berdasarkan
[panduan konfigurasi MCP VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Jika alat yang tercantum gagal, periksa akses jaringan dan kompatibilitas server saat ini
. Jangan berasumsi bahwa server yang dikonfigurasi telah menerima panggilan alat.
Untuk alternatif lokal yang berfungsi, kembali ke
[solusi Python](../python/README.md#troubleshooting).

## Pemeriksaan dan ringkasan

Bisakah Anda menjelaskan mengapa file konfigurasi saja tidak membuktikan kompatibilitas?
File tersebut memberikan alamat; hanya permintaan yang berhasil membuktikan bahwa
klien dan server yang dipilih dapat berkomunikasi. Periksa sumber tertaut sebelum menggunakan
jawaban, lalu kembali ke [studi kasus](../../README.md#check-your-understanding)
atau pilih kasus lain dari [ikhtisar](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->