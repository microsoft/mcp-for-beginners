# Makmal 2: Sambungkan ejen pelayar kepada alat MCP moden

Bina ejen automasi pelayar yang menemui alat, menavigasi halaman dengan
Playwright, dan secara pilihan menghantar hasil alat kepada model Microsoft Foundry.
Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Tahap:** Pertengahan. **Masa:** 45–90 minit, tidak termasuk persediaan, muat turun,
dan penyediaan awan.

## Objektif pembelajaran

- Bezakan hos ejen, klien MCP, pelayan dan API penyedia model.
- Temui keupayaan pelayan tanpa jabat tangan pemulaan legasi.
- Navigasi halaman dan ekstrak kandungan yang kelihatan menggunakan pelayar tanpa kepala sebenar.
- Tukar skema dan hasil alat MCP bertip kepada mesej penyedia model.
- Hadkan keizinan, kos dan gelung panggilan alat.

## Prasyarat

Lengkapkan [Makmal 1](../lab1/README.md), kemudian pasang CPython **3.13.17**.
Contoh ini menetapkan versi MCP SDK **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
dan debugpy pilihan **1.8.22**. Arahan pemasangan, kedua-dua pengangkutan dan ujian
terdapat dalam [sampel boleh dijalankan](code/README.md).

## Cara alat pelayar berfungsi

Pelayan [pelayar](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) menggunakan SDK Python dan membalut
API Chromium Playwright. Playwright mengawal pelayar daripada Python. Satu-satunya
alat pelayan, `inspect_lesson_page`, memuatkan halaman yang disertakan
melalui pemintasan permintaan Playwright; semua permintaan pelayar lain
dibatalkan. Tiada akaun, pengikisan laman web, muat naik fail atau pengubahan tapak sebenar
diperlukan. Ini ialah penyesuai pelayar yang sengaja dihadkan, bukannya pengganti
untuk setiap alat dalam projek Playwright MCP luaran.

## Jalankan dan periksa ejen

1. Ikuti [persediaan sampel](code/README.md#install-and-run) dan jalankan `agent.py`
   tanpa `--model`.
2. Cari `MCP 2026-07-28` dan `"resultType": "complete"` dalam output.
   Hasil berstruktur itu mempunyai tajuk `MCP browser lesson` dan tiga
   tajuk: `Browser automation with MCP`, `Discover`, dan `Inspect`.
3. Bandingkan teks yang dikembalikan dengan [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Tukar
   teks dalam salinan setempat anda, jalankan semula ejen dan perhatikan output yang berubah.
   Pulihkan teks asal selepas itu.

Buka [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Sambungan menetapkan
`mode="2026-07-28"` dan menghantar `client.session.send_discover("2026-07-28")`
secara jelas, kemudian mengesahkan dan menerima pakai respons. Hasil penemuan yang dicache atau sintetik
bukan bukti mencukupi bagi respons pelayan.
SDK menandakan setiap permintaan dengan versi protokol dan keupayaan klien;
tiada jabat tangan pemulaan atau sesi protokol tersirat.

Integrasi model menyenaraikan alat, menghantar setiap `input_schema` kepada penyedia,
merekodkan ID panggilan alat pembantu, memanggil alat yang dipilih, kemudian mengembalikan
hasil berstruktur yang lengkap dalam mesej alat yang sepadan. Alat yang tidak diketahui dan
argumen yang cacat format gagal secara jelas. Lapan pusingan model mengehadkan gelung.

## Sambungkan model atau hos visual

Laluan model [pilihan](code/README.md#optional-microsoft-foundry-inference)
menggunakan Azure OpenAI dalam Microsoft Foundry Models `/openai/v1/` API. Berikan
nama deployment anda sendiri melalui `AZURE_OPENAI_DEPLOYMENT`. Menjalankan dengan `--model`
membenarkan kos inferens; larian lalai tidak.

Untuk hos visual desktop, mulakan `browser_server.py http` dan tambah pelayan tersuai
Streamable HTTP di `http://127.0.0.1:3001/mcp`. Gunakan
[Inspector 2.18.0](../inspector/README.md) atau versi Toolkit yang menyokong
protokol semasa. Jangan pilih setiap alat daripada katalog luaran semata-mata
untuk memastikan sambungan berfungsi. Sahkan penemuan dan dayakan hanya alat yang diperlukan
untuk latihan ini.

Jika hos masih menghantar `initialize`, itu tidak membuktikan laluan protokol semasa makmal ini.
Gunakan klien Python yang dipinkan dan bukannya menurunkan versi secara senyap.
Ejen yang dihoskan Foundry dari jauh tidak dapat mengakses titik akhir gelung balik ini.

## Uji dan renungkan

Dari direktori modul, gunakan [arahan ujian lengkap](../README.md#install-and-test-the-complete-module).
Ujian pelayar menjalankan Chromium sebenar pada fixture yang disertakan; ujian penyedia
menggunakan OpenAI SDK sebenar dengan respons HTTP bertip dan penghalaan alat MCP sebenar.
Tiada kelayakan awan digunakan.

Terangkan sempadan yang menghalang kandungan halaman daripada menjadi arahan,
sebab alat ini tidak mempunyai parameter URL sewenang-wenangnya, dan bagaimana
`resultType`/`structuredContent` medan berbeza daripada mesej sembang penyedia.

**Semak:** Model menerima teks halaman sebagai data alat yang tidak dipercayai, manakala
pelayan mengehadkan navigasi kepada halaman yang disertakan. Hasil MCP menerangkan
panggilan alat; mesej penyedia membawa perbualan dan respons alat.
Arahan model sahaja bukan sempadan penguatkuasaan.

Jika Chromium tiada, jalankan semula arahan pemasangan pelayar dalam persekitaran
sampel. Untuk ralat sambungan atau penyedia, lihat
[penyelesaian masalah sampel](code/README.md#troubleshooting).

Anda telah menemui pelayan dan memeriksa halaman yang dihadkan. Kembali ke
pelajaran [sebelumnya: Makmal 1](../lab1/README.md), atau teruskan ke
[Makmal 3: Bina dan nyahpepijat pelayan cuaca](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->