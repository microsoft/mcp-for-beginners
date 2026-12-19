# Kajian kes: Ejen Perjalanan Azure AI

## Gambaran Keseluruhan

[Ejen Perjalanan Azure AI](https://github.com/Azure-Samples/azure-ai-travel-agents)
ialah aplikasi rujukan berbilang ejen. Orkestratornya mentafsir permintaan perjalanan
dan memanggil alat khusus melalui klien MCP. MCP menyeragamkan interaksi alat tersebut;
MCP tidak mengorkestrakan ejen atau menyimpan perbualan.

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pertengahan. **Masa:** 20–40 minit, tidak termasuk persediaan, muat turun,
dan penyediaan awan. Selesaikan [kes dokumentasi](./docs-mcp/README.md)
terlebih dahulu. Penyiasatan ini memerlukan pelayar dan sumber yang dipautkan; menjalankan
aplikasi adalah pilihan.

Sebuah *orkestrator* ialah kod aplikasi yang menyelaraskan langkah. Klien MCP
menyambungkan aplikasi itu kepada pelayan, yang mendedahkan operasi yang dipanggil alat.

Penerangan ini mengikuti
[README hulu pada revisi c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
yang disemak pada 3 Disember 2026. Keserasian aplikasi luaran dengan
MCP 2026-07-28 belum disahkan di sini. Penerangan seni bina bukan bukti
sokongan protokol atau kesediaan untuk produksi.

## Objektif pembelajaran

- Bezakan orkestrasi aplikasi daripada akses alat MCP.
- Ikuti permintaan pengguna melalui perkhidmatan khusus dan kembali ke UI.
- Bandingkan rangka kerja orkestrasi sambil mengekalkan sempadan alat yang konsisten.
- Kenal pasti tempat pelaksanaan, identiti, inferens model dan kebolehcerapan sepatutnya berada.

## Seni Bina

![UI aplikasi perjalanan, pengorkestra dan pelayan alat MCP yang dihoskan secara berasingan](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

Aplikasi huluan mendokumentasikan tiga pilihan orkestrasi kendiri:
**LangChain.js**, **LlamaIndex.TS**, dan **Microsoft Agent Framework**. Setiap
penyelaras mengatur ejen dan klien MCP. Pelayan MCP dilaksanakan
secara berasingan dalam Python, Node.js, Java dan .NET.

Tanggungjawab ejen yang didokumenkan ialah:

| Komponen | Tanggungjawab |
|---|---|
| Pemahaman pertanyaan pelanggan | Ekstrak pilihan perjalanan daripada permintaan pengguna. |
| Cadangan destinasi | Cadangkan destinasi berdasarkan pilihan tersebut. |
| Perancangan jadual perjalanan | Susun jadual perjalanan dan rancangan perjalanan. |
| Echo Ping | Berikan contoh pelayan MCP kecil untuk pemeriksaan ketersambungan. |

Kontena menyokong penggunaan pada Azure Container Apps. README huluan
juga menerangkan instrumentasi OpenTelemetry dan Aspire Dashboard. Orkestrator,
penyedia model dan pelayan MCP ialah perkara yang berasingan: menukar
titik akhir model tidak semestinya mengubah skema input alat.

Jangan menganggap bahawa setiap pelaksanaan merangkumi Azure AI Search, bahawa pelayan MCP
mengurus perbualan, atau bahawa kawalan identiti didayakan semata-mata
kerana aplikasi berjalan dalam Azure. Periksa varian huluan yang dipilih
dan konfigurasi pelaksanaan untuk sifat-sifat tersebut.

## Ikuti permohonan perjalanan

Pertimbangkan permintaan: "Rancang lawatan tiga hari ke Paris dengan muzium dan awam
pengangkutan."

1. UI menghantar permintaan kepada pengorkestra aplikasi yang dipilih.
2. Komponen pemahaman pertanyaan mengekstrak destinasi, tempoh dan
   keutamaan. Hos mengekalkan sebarang keadaan perbualan yang diperlukan.
3. Pengorkestra menggunakan klien MCP untuk memanggil destinasi dan
   alat jadual perjalanan yang sesuai. Setiap pelayan mengesahkan argumen alatnya secara berasingan.
4. Pengorkestra menggabungkan hasil alat dengan output model lalu memulangkan pelan
   kepada UI.
5. Kebolehcerapan merekodkan panggilan individu supaya kegagalan dapat
   dibezakan daripada saranan yang tidak lengkap atau tidak disokong.

Ini ialah jejak konseptual bagi komponen yang didokumenkan, bukan satu
pelaksanaan yang dirakam. Syor perjalanan bukan tempahan yang disahkan. Sebarang sambungan
yang membuat tempahan atau pembayaran memerlukan kelulusan nyata dan kebenaran di pihak pelayan;
anotasi alat ialah petunjuk, bukan penguatkuasaan kebenaran.

## Penyiasatan secara langsung

Gunakan panduan daripada sumber huluan, iaitu
[arahan persediaan dan seni bina](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
bagi semakan yang dipilih dan bukannya menyalin skrip penggunaan lama.

1. Dalam README yang dipautkan, cari rajah seni bina dan pilih satu
   orkestrator. Kenal pasti UI, orkestrator dan pelayan alat dalam rajah itu.
2. Catat laluan permintaan Paris daripada pengguna ke perkhidmatan jadual perjalanan
   dan kembali. Bandingkannya dengan [jejak konseptual di atas](#follow-a-travel-request).
3. Pilihan: periksa pelaksanaan yang dipilih untuk menjejaki skema dan
   pelaksanaan sesuatu alat. Catat input, output, sumber data dan kegagalannya.
4. Jika menjalankannya dalam persekitaran anda sendiri, periksa semakan protokol sebenar.
   Untuk MCP 2026-07-28, hantar permintaan dengan `2026-07-28` versi dalam
   `_meta` (contohnya `server/discover`, kemudian periksa `supportedVersions`),
   kemudian senaraikan dan panggil alat baca sahaja. Jabat tangan yang berfungsi `initialize` membuktikan
   kebolehoperasian warisan sahaja, bukannya sokongan protokol semasa.
5. Bandingkan sempadan alat yang sama dalam varian orkestrasi lain. Asingkan
   keadaan khusus rangka kerja daripada mesej protokol dan logik perniagaan.

Pratonton setempat huluan menggunakan Docker Model Runner dan model besar; ia
bukan sebahagian daripada suite ujian Python luar talian modul ini. Penggunaan Azure boleh mewujudkan
sumber yang dikenakan bayaran. Semak prasyarat, anggaran kos, tetapan identiti,
dan arahan pembersihan sebelum menjalankannya.

Jika laluan sumber telah berubah, gunakan README yang dipinkan di atas dan bukannya menganggap
cabang terkini adalah serupa. Jika model tempatan atau bekas gagal dimulakan,
semak prasyarat huluan dan log; latihan rajah itu tidak
memerlukan penerapan.

## Semak pemahaman anda

Komponen manakah yang menyelaraskan ejen? Orkestrator yang melakukannya; MCP membawa
permintaan alat antara klien dengan pelayan. Cadangan bukan tempahan yang disahkan.
Untuk alat tempahan, perlukan kelulusan yang jelas dan kuatkuasakan kebenaran pada
pelayan, bukan sekadar dalam prompt.

## Corak yang boleh dipindahkan

Kekalkan orkestrasi dalam aplikasi, dedahkan antara muka alat yang khusus, dan
sahkan data di sempadan pelayan. Gunakan identiti dan keizinan bagi setiap permintaan
untuk alat HTTP yang dilindungi, bukannya bergantung pada sambungan terdahulu atau
pengecam sesi. Utamakan
[aliran kebenaran MCP semasa](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
untuk pelayan jauh yang dilindungi; dapatkan kelayakan stdio daripada persekitaran.

Ini ialah cadangan reka bentuk untuk pelaksanaan anda, bukannya dakwaan bahawa
setiap varian huluan sudah pun melaksanakannya.

## Rujukan

- [Sumber Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Penversionan MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Klien dokumentasi MCP moden setempat](./docs-mcp/solution/python/README.md)

## Apa seterusnya

- Sebelumnya: [Pengambilan dokumentasi](./docs-mcp/README.md)
- Kes seterusnya (pilihan): [Mengemas kini item Azure DevOps daripada YouTube](./UpdateADOItemsFromYT.md)
- Kembali ke: [Gambaran keseluruhan kajian kes](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->