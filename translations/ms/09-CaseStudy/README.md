# MCP dalam Tindakan: Kajian Kes Dunia Sebenar

[![MCP dalam Tindakan: Kajian Kes Dunia Sebenar](../../../translated_images/ms/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Klik imej di atas untuk melihat video pelajaran ini)_

Model Context Protocol (MCP) mengubah cara aplikasi AI berinteraksi dengan data, alat dan perkhidmatan. Bahagian ini membentangkan kajian kes dunia sebenar yang menunjukkan aplikasi praktikal MCP dalam pelbagai senario perusahaan.

## Gambaran Keseluruhan

Bahagian ini mengetengahkan contoh konkrit pelaksanaan MCP, dengan menunjukkan cara organisasi memanfaatkan protokol ini untuk menyelesaikan cabaran perniagaan yang kompleks. Dengan meneliti kajian kes ini, anda akan memperoleh pandangan tentang kepelbagaian, kebolehskalaan dan manfaat praktikal MCP dalam senario dunia sebenar.

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Pelayan luaran mungkin menyokong semakan yang berbeza; semak keserasiannya
sebelum menyambung. Contoh dokumentasi setempat menyokong semakan sasaran.

## Laluan anda melalui kajian kes

Selepas [modul 8](../08-BestPractices/README.md), mulakan dengan
[kajian kes dokumentasi](./docs-mcp/README.md): latihan luar taliannya memerlukan Python
tetapi tidak memerlukan akaun awan. Kemudian pilih kajian kes yang menarik minat anda. Kajian kes lain
terutamanya merupakan penyiasatan reka bentuk; aliran kerja langsung pilihan mereka memerlukan
perkhidmatan luaran dan mungkin dikenakan kos.

| Kajian kes | Perkara yang akan anda praktikkan | Tahap dan tempoh |
|---|---|---|
| [Pengambilan dokumentasi](./docs-mcp/README.md) | Jalankan klien setempat dan bandingkan hasil luar talian dengan dokumentasi langsung. | Pertengahan, 45–90 minit |
| [Ejen perjalanan](./travelagentsample.md) | Jejaki permintaan merentas aplikasi dan alat MCP. | Pertengahan, 20–40 minit |
| [Azure DevOps dan YouTube](./UpdateADOItemsFromYT.md) | Reka bentuk kemas kini yang diluluskan dan semakan semakannya. | Pertengahan, 20–40 minit |
| [API Management](./apimsample.md) | Dedahkan operasi REST sebagai alat dan pertimbangkan kawalan akses. | Pertengahan, 20–40 minit |
| [Penerbitan sosial](./publora-social-publishing.md) | Reka langkah perlindungan untuk alat yang mengubah data luaran. | Pertengahan, 20–40 minit |
| [Direktori GitHub MCP](#7-github-mcp-registry--accelerating-agentic-integration) | Nilai penyepaduan sebelum mempercayainya. | Pertengahan, 20–40 minit |

Anggaran tidak termasuk pemasangan, muat turun, persediaan akaun dan
penyediaan awan. Indeks ini untuk navigasi, bukan pelajaran tambahan yang berjangka masa.
Sebelum bermula, lengkapkan latihan pelayan dan klien teras dalam
[modul 3](../03-GettingStarted/README.md) dan semak
[keselamatan](../02-Security/README.md). Sesuatu MCP *hos* ialah aplikasi yang
menggunakan klien MCP untuk berkomunikasi dengan pelayan; *alat* ialah operasi yang
didedahkan oleh pelayan. Lihat [konsep teras](../01-CoreConcepts/README.md) untuk mengulang kaji.

## Objektif Pembelajaran Utama

Dengan meneroka kajian kes ini, anda akan:

- Memahami cara MCP boleh digunakan untuk menyelesaikan masalah perniagaan tertentu
- Mempelajari corak penyepaduan dan pendekatan seni bina yang berbeza
- Mengenal pasti amalan terbaik untuk melaksanakan MCP dalam persekitaran perusahaan
- Mendapatkan pandangan tentang cabaran dan penyelesaian yang ditemui dalam pelaksanaan dunia sebenar
- Mengenal pasti peluang untuk menggunakan corak serupa dalam projek anda sendiri

## Kajian Kes Pilihan

### 1. [Ejen Perjalanan Azure AI – Pelaksanaan Rujukan](./travelagentsample.md)

Jejaki permintaan perjalanan melalui pengatur aplikasi dan alat MCP yang
dihoskan secara berasingan. Pengatur aplikasi menyelaraskan ejen; MCP menyediakan
sempadan alat klien-pelayan.

### 2. [Mengemas Kini Item Azure DevOps daripada Data YouTube](./UpdateADOItemsFromYT.md)

Rancang kemas kini yang diluluskan pada item kerja Azure DevOps menggunakan kiraan
tontonan YouTube. Semak sumber, kiraan, cap masa dan semakan item sebelum sebarang penulisan.

### 3. [Pengambilan Dokumentasi Masa Nyata dengan MCP](./docs-mcp/README.md)

Jalankan klien Python terhadap pelayan dokumentasi setempat yang dipilih. Secara pilihan,
bandingkan hasilnya dengan carian Microsoft Learn langsung menggunakan keserasian
warisan yang dinyatakan secara jelas.

### 4. [Penjana pelan pembelajaran interaktif dengan MCP](./docs-mcp/README.md)

Dalam kajian kes dokumentasi yang sama, masukkan topik dan tempoh untuk membina bahagian mingguan
daripada hasil carian. Output ini bukan jawapan yang dijana oleh LLM atau
silibus pensijilan yang disahkan.

### 5. [Dokumentasi Dalam Editor dengan Pelayan MCP dalam VS Code](./docs-mcp/README.md)

Kajian kes dokumentasi yang sama mempunyai panduan VS Code pilihan. Konfigurasikan
pelayan jauh, minta carian baca sahaja dan semak sumbernya.

### 6. [Penciptaan Pelayan APIM](./apimsample.md)

Pilih operasi API untuk didedahkan sebagai alat dan pertimbangkan kawalan akses.
Panduan pilihan menggunakan Azure API Management (APIM), yang mungkin dikenakan kos.

### 7. [Pendaftaran GitHub MCP — Mempercepat Penyepaduan Agentik](https://github.com/mcp)

Direktori GitHub MCP membantu anda mencari penyepaduan pelayan.

#### Gambaran Keseluruhan
Pelayan menyambungkan aplikasi kepada alat dan data luaran. Direktori boleh membantu
anda mencari pilihan; direktori tidak mengesahkan keselamatan atau keserasiannya.

#### Pernyataan Masalah
Pelayan berbeza dari segi penerbit, kebenaran, kualiti dan versi protokol yang disokong.
Penyepaduan yang tidak dikenali perlu disemak sebelum anda menyambungkannya.

#### Seni Bina Penyelesaian
Periksa penyenaraian serta sumber dan arahan persediaan penerbit. Semak
kebenaran yang diminta dan keserasian dengan klien anda sebelum menyambung.

#### Manfaat yang berpotensi
Penyenaraian boleh memudahkan pencarian butiran konfigurasi. Penyenaraian ialah titik
permulaan untuk penilaian, bukannya pengesyoran.

#### Nilai Strategik
Catat versi dan kebenaran yang anda semak supaya orang lain boleh
mengulangi penilaian tersebut.

#### Cuba: Nilai penyenaraian

Buka [direktori GitHub MCP](https://github.com/mcp), pilih satu penyenaraian,
dan catat penerbit, repositori sumber, kebenaran yang diminta dan
versi protokol yang didokumenkan. Jangan pasangnya untuk latihan ini. Jika mana-mana
butiran tersebut tiada, tandakannya sebagai tidak diketahui dan periksa dokumentasi
penerbit sebelum menyambung. Penyenaraian direktori membantu penemuan, bukannya
bukti bahawa pelayan selamat atau menyokong semakan protokol tertentu.

### 8. [Penerbitan ke Rangkaian Sosial daripada Ejen](./publora-social-publishing.md)

Kajian kes ini meneroka **pelayan MCP jauh yang berkeupayaan menulis** — iaitu pelayan yang alatnya
boleh melakukan tindakan luaran — dengan menggunakan penerbitan sosial sebagai contoh. Kajian ini
mempertimbangkan draf, kelulusan manusia dan penjadualan tanpa memerlukan hantaran sebenar.

Pertimbangkan kebenaran, kelulusan manusia, percubaan semula yang selamat dan ujian terpencil.
Anotasi alat ialah petunjuk, bukannya penguatkuasaan kebenaran.

## Kesimpulan

Kajian kes ini menunjukkan pelbagai kegunaan MCP: membaca dokumentasi, menyambungkan
API sedia ada dan menyelaraskan kerja yang mungkin mengubah data luaran. Gunakan
corak ini sebagai titik permulaan, bukannya pensijilan kesediaan untuk pengeluaran.
Sahkan semakan protokol, SDK, tingkah laku pembekal dan kebenaran yang dipilih
dalam persekitaran tempat anda bercadang untuk menjalankan setiap penyepaduan.

## Sumber Tambahan

- [Repositori GitHub Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Alat MCP Azure DevOps](https://github.com/microsoft/azure-devops-mcp)
- [Alat MCP Playwright](https://github.com/microsoft/playwright-mcp)
- [Pelayan MCP Microsoft Docs](https://github.com/MicrosoftDocs/mcp)
- [Pendaftaran GitHub MCP — Mempercepat Penyepaduan Agentik](https://github.com/mcp)
- [Contoh Komuniti MCP](https://github.com/microsoft/mcp)

## Uji pemahaman anda

Pilih satu kajian kes dan terangkan aplikasi yang menyelaraskan kerja, operasi yang
merupakan alat MCP dan kebenaran yang diperlukan oleh alat tersebut. Contohnya, dalam
kajian kes dokumentasi, klien Python memanggil alat carian baca sahaja;
pelayan tidak menyelaraskan pelan pembelajaran.

## Langkah seterusnya

- Sebelumnya: [Modul 8: Amalan terbaik](../08-BestPractices/README.md)
- Mulakan: [Pengambilan dokumentasi](./docs-mcp/README.md)
- Selepas kajian kes: [Modul 5: Topik lanjutan](../05-AdvancedTopics/README.md)
- Makmal pilihan kemudian: [Modul 10: Aliran kerja AI](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->