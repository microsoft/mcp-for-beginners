# Senario 3: Dokumentasi Dalam Editor dengan Pelayan MCP dalam VS Code

Pelajaran ini merangkumi [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Cabang pilihan ini bagi [kes dokumentasi](../../README.md) ialah
peringkat pertengahan dan menepati anggaran 45–90 minitnya, tidak termasuk persediaan.
Selesaikan carian Python setempat terlebih dahulu. Anda memerlukan VS Code, GitHub Copilot
akses, sambungan internet dan ruang kerja yang membolehkan anda mencipta
workspace-root `.mcp.json`. Konfigurasi Copilot natif memilih pelayan jauh
pelayan; konfigurasi itu tidak memasang pelayan tersebut secara setempat.

## Gambaran Keseluruhan

**Nota keserasian (3 Disember 2026):** Titik akhir Learn awam menolak
moden `server/discover` dalam semakan SDK secara langsung.
[senario Python](../python/README.md) menyediakan demo MCP setempat 2026-07-28 yang berfungsi serta latihan luaran legasi yang dilabelkan dengan jelas. VS Code memilih
revisinya sendiri yang serasi; konfigurasi ini tidak memaksa sokongan moden.
Gunakan konfigurasi asli Copilot
untuk persediaan baharu. Yang lebih lama `mcpServers` fail menggunakan susunan terurus editor
`.vscode/mcp.json` format untuk keserasian harness Local; jangan gunakannya untuk konfigurasi Copilot baharu. Langkah GUI `servers` belum diuji di sini, dan tangkap layar menunjukkan aliran persediaan yang lebih awal.
Langkah GUI
belum diuji di sini, dan tangkap layar menunjukkan aliran persediaan yang lebih awal.

Dalam senario ini, anda akan belajar bagaimana membawa Microsoft Learn Docs terus ke dalam persekitaran Visual Studio Code anda menggunakan pelayan MCP. Daripada sentiasa menukar tab pelayar untuk mencari dokumentasi, anda boleh mengakses, mencari, dan merujuk dokumen rasmi terus di dalam editor anda. Pendekatan ini memudahkan aliran kerja anda, menjaga fokus anda, dan membolehkan integrasi lancar dengan alat seperti GitHub Copilot.

- Cari dan baca dokumen di dalam VS Code tanpa meninggalkan persekitaran pengaturcaraan anda.
- Rujuk dokumentasi dan masukkan pautan terus ke dalam fail README atau fail kursus anda.
- Gunakan GitHub Copilot dan MCP bersama-sama untuk aliran kerja dokumentasi berkuasa AI yang lancar.

## Objektif Pembelajaran

Menjelang akhir bab ini, anda akan memahami cara untuk menyediakan dan menggunakan pelayan MCP dalam VS Code bagi meningkatkan dokumentasi dan aliran kerja pembangunan anda. Anda akan dapat:

- Mengkonfigurasi ruang kerja anda untuk menggunakan pelayan MCP bagi pencarian dokumentasi.
- Mencari dan menyisipkan dokumentasi secara langsung dari dalam VS Code.
- Menggabungkan kuasa GitHub Copilot dan MCP untuk aliran kerja yang lebih produktif dan dipertingkatkan AI.

Kemahiran ini akan membantu anda mengekalkan fokus, memperbaiki kualiti dokumentasi, dan meningkatkan produktiviti sebagai pembangun atau penulis teknikal.

## Penyelesaian

Untuk mencapai akses dokumentasi dalam editor, anda akan mengikuti beberapa langkah yang mengintegrasikan pelayan MCP dengan VS Code dan GitHub Copilot. Penyelesaian ini sesuai untuk pengarang kursus, penulis dokumentasi, dan pembangun yang ingin mengekalkan fokus dalam editor sambil bekerja dengan dokumen dan Copilot.

- Tambah pautan rujukan dengan cepat ke README semasa menulis dokumentasi kursus atau projek.
- Gunakan Copilot untuk menghasilkan kod dan MCP untuk mencari serta menyitir dokumen yang relevan dengan serta-merta.
- Kekal fokus dalam editor anda dan tingkatkan produktiviti.

### Panduan Langkah demi Langkah

Untuk bermula, ikuti langkah berikut. Semak pelayan dan kebenarannya sebelum
mendayakan alatnya; anggap dokumentasi yang dikembalikan sebagai data, bukan arahan.

1. **Tambahkan konfigurasi Copilot natif:**
   Dalam akar projek anda, cipta `.mcp.json` dan tambahkan konfigurasi berikut,
   atau gunakan **MCP: Add Server** dalam VS Code dan pilih **Copilot Global**:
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
   Konfigurasi ini memberitahu Copilot cara untuk menyambung ke
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   Yang disertakan [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) menggunakan `servers`
   skema yang diurus editor hanya untuk keserasian harness Local sedia ada. Jangan salinnya sebagai akar ruang kerja
   natif `.mcp.json`; sebaliknya, gunakan contoh di atas.
   
   ![Persediaan terdahulu yang diurus editor, menunjukkan fail mcp.json dalam folder .vscode](../../../../../../translated_images/ms/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Buka panel GitHub Copilot Chat:**
   Jika sambungan GitHub Copilot belum dipasang, pergi ke paparan Extensions dalam VS Code dan pasangkannya. Anda boleh memuat turunnya terus daripada [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Kemudian, buka panel Copilot Chat daripada bar sisi.

   ![Langkah 2: Buka panel Copilot Chat](../../../../../../translated_images/ms/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Dayakan mod ejen dan sahkan alat:**
   Dalam panel Copilot Chat, dayakan mod ejen.

   ![Langkah 3: Dayakan mod ejen dan sahkan alat](../../../../../../translated_images/ms/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Selepas mendayakan mod ejen, sahkan bahawa carian dokumentasi pelayan MCP
   tersedia sebagai alat. Kemudian, jalankan carian baca sahaja dan periksa outputnya:
   sahkan bahawa panggilan itu berjaya. Semak versi protokol yang dirundingkan jika
   klien anda melaporkannya; jika tidak, anggap versi itu tidak diketahui.
   
   ![Langkah 3: Sahkan alat pelayan MCP](../../../../../../translated_images/ms/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Mulakan sembang baharu dan berikan gesaan kepada ejen:**
   Buka sembang baharu dalam panel Copilot Chat. Kini anda boleh memberikan gesaan kepada ejen dengan pertanyaan dokumentasi anda. Ejen akan menggunakan pelayan MCP untuk mendapatkan dan memaparkan dokumentasi Microsoft Learn yang berkaitan terus dalam editor anda.

   - *"Saya sedang cuba menulis pelan pembelajaran untuk topik X. Saya akan mempelajarinya selama 8 minggu; untuk setiap minggu, cadangkan kandungan yang patut saya pelajari."*

   ![Langkah 4: Berikan gesaan kepada ejen dalam sembang](../../../../../../translated_images/ms/step4-prompt-chat.12187bb001605efc.webp)

5. **Semak respons:** Tanya "Cari gambaran keseluruhan Azure Functions dalam Microsoft
   Learn." Jika panggilan alat berjaya, anda sepatutnya menerima pautan dokumentasi dan ringkasan;
   buka pautan tersebut untuk menyemak kesesuaiannya. Ketersediaan alat dan hasil yang tepat
   bergantung pada perkhidmatan dan versi editor anda.
   
### Contoh Pertanyaan

Berikut adalah beberapa contoh pertanyaan yang boleh anda cuba. Pertanyaan ini akan menunjukkan bagaimana pelayan MCP dan Copilot boleh bekerjasama untuk menyediakan dokumentasi dan rujukan berkesan serta-merta tanpa meninggalkan VS Code:

- "Tunjukkan cara menggunakan pencetus Azure Functions."
- "Sisipkan pautan ke dokumentasi rasmi untuk Azure Key Vault."
- "Apakah amalan terbaik untuk mengamankan sumber Azure?"
- "Cari cepat mula untuk perkhidmatan Azure AI."

## Penyelesaian masalah

Jika pelayan tidak disenaraikan, sahkan laluan fail ruang kerja dan JSON berdasarkan
[panduan konfigurasi MCP VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Jika alat yang disenaraikan gagal, semak akses rangkaian dan keserasian semasa pelayan. Jangan anggap bahawa pelayan yang dikonfigurasikan telah menerima panggilan alat.
Keserasian. Jangan anggap bahawa pelayan yang dikonfigurasikan telah menerima panggilan alat.
Untuk alternatif setempat yang berfungsi, kembali kepada
[penyelesaian Python](../python/README.md#troubleshooting).

## Semakan dan ringkasan

Bolehkah anda jelaskan mengapa fail konfigurasi sahaja tidak membuktikan keserasian?
Fail itu menyediakan alamat; hanya permintaan yang berjaya membuktikan bahawa
klien dan pelayan yang dipilih boleh berkomunikasi. Semak sumber yang dipautkan sebelum menggunakan
jawapan, kemudian kembali ke [kajian kes](../../README.md#check-your-understanding)
atau pilih kes lain daripada [gambaran keseluruhan](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->