# Studi kasus: Agen Perjalanan Azure AI

## Ikhtisar

[Agen Perjalanan Azure AI](https://github.com/Azure-Samples/azure-ai-travel-agents)
adalah aplikasi referensi multi-agen. Orkestratornya menafsirkan sebuah perjalanan
permintaan dan memanggil alat khusus melalui klien MCP. MCP menstandarkan interaksi alat tersebut; MCP
tidak dengan sendirinya mengorkestrasi agen atau menyimpan percakapan.

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Menengah. **Waktu:** 20–40 menit, tidak termasuk penyiapan, unduhan,
dan penyediaan cloud. Selesaikan [kasus dokumentasi](./docs-mcp/README.md)
terlebih dahulu. Investigasi ini memerlukan browser dan sumber tertaut; menjalankan
aplikasi bersifat opsional.

Sebuah *orkestrator* adalah kode aplikasi yang mengoordinasikan langkah-langkah. Klien MCP
menghubungkan aplikasi tersebut ke server, yang menyediakan operasi yang disebut alat.

Deskripsi ini mengikuti
[README upstream pada revisi c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
yang ditinjau pada 3 Desember 2026. Kompatibilitas aplikasi eksternal dengan
MCP 2026-07-28 belum diverifikasi di sini. Deskripsi arsitektur bukan bukti
dukungan protokol atau kesiapan produksi.

## Tujuan pembelajaran

- Bedakan orkestrasi aplikasi dari akses alat MCP.
- Ikuti permintaan pengguna melalui layanan khusus hingga kembali ke UI.
- Bandingkan kerangka kerja orkestrasi dengan tetap menjaga batas alat tetap konsisten.
- Identifikasi letak deployment, identitas, inferensi model, dan observabilitas.

## Arsitektur

![Antarmuka aplikasi perjalanan, orkestrator, dan server alat MCP yang dihosting secara independen](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

Aplikasi upstream mendokumentasikan tiga opsi orkestrasi mandiri:
**LangChain.js**, **LlamaIndex.TS**, dan **Microsoft Agent Framework**. Masing-masing
orkestrator mengoordinasikan agen dan klien MCP. Server MCP diimplementasikan
secara independen di Python, Node.js, Java, dan .NET.

Tanggung jawab agen yang didokumentasikan adalah:

| Komponen | Tanggung jawab |
|---|---|
| Pemahaman kueri pelanggan | Ekstrak preferensi perjalanan dari permintaan pengguna. |
| Rekomendasi destinasi | Sarankan destinasi berdasarkan preferensi tersebut. |
| Perencanaan rencana perjalanan | Susun rencana perjalanan dan perjalanan. |
| Echo Ping | Berikan contoh server MCP kecil untuk pemeriksaan konektivitas. |

Kontainer mendukung penerapan ke Azure Container Apps. README upstream
juga menjelaskan instrumentasi OpenTelemetry dan Aspire Dashboard. Orkestrator,
penyedia model, dan server MCP adalah hal yang terpisah: mengubah suatu
endpoint model tidak perlu mengubah skema input alat.

Jangan berasumsi bahwa setiap deployment menyertakan Azure AI Search, bahwa sebuah MCP
server mengelola percakapan, atau bahwa kontrol identitas diaktifkan hanya
karena aplikasi berjalan di Azure. Periksa varian upstream yang dipilih
dan konfigurasi deployment untuk properti tersebut.

## Ikuti permintaan perjalanan

Pertimbangkan permintaan: "Rencanakan kunjungan tiga hari ke Paris dengan museum dan layanan yang ditujukan bagi masyarakat sebagai
transportasi."

1. UI mengirim permintaan ke orkestrator aplikasi yang dipilih.
2. Komponen pemahaman kueri mengekstrak tujuan, durasi, dan
   preferensi. Host mempertahankan status percakapan yang diperlukan.
3. Orkestrator menggunakan klien MCP untuk memanggil alat tujuan dan
   rencana perjalanan yang sesuai. Setiap server memvalidasi argumen alatnya secara independen.
4. Orkestrator menggabungkan hasil alat dengan keluaran model dan mengembalikan rencana
   ke UI.
5. Observabilitas mencatat setiap pemanggilan sehingga kegagalan dapat
   dibedakan dari rekomendasi yang tidak lengkap atau tidak didukung.

Ini adalah jejak konseptual komponen yang didokumentasikan, bukan rekaman dari sebuah
eksekusi. Rekomendasi perjalanan bukanlah pemesanan yang telah dikonfirmasi. Setiap ekstensi
yang melakukan pemesanan atau pembayaran memerlukan persetujuan eksplisit dan otorisasi sisi server;
anotasi alat adalah petunjuk, bukan mekanisme penegakan izin.

## Investigasi langsung

Gunakan proyek upstream
[petunjuk penyiapan dan arsitektur](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
untuk revisi yang dipilih, alih-alih menyalin skrip deployment lama.

1. Di README yang ditautkan, temukan diagram arsitektur dan pilih satu
   orkestrator. Identifikasi UI, orkestrator, dan server alat pada diagram.
2. Catat jalur permintaan Paris dari pengguna ke layanan rencana perjalanan
   dan kembali. Bandingkan dengan [jejak konseptual di atas](#follow-a-travel-request).
3. Opsional: periksa implementasi yang dipilih untuk menelusuri skema dan
   implementasi suatu alat. Catat input, output, sumber data, dan kegagalannya.
4. Jika menjalankannya di lingkungan Anda sendiri, periksa revisi protokol yang sebenarnya.
   Untuk MCP 2026-07-28, kirim permintaan dengan `2026-07-28` versi di
   `_meta` (misalnya `server/discover`, lalu periksa `supportedVersions`),
   kemudian daftarkan dan panggil alat hanya-baca. Yang berfungsi `initialize` handshake membuktikan
   hanya interoperabilitas lama, bukan dukungan protokol terkini.
5. Bandingkan batas alat yang sama dalam varian orkestrasi lain. Pisahkan
   state khusus kerangka kerja dari pesan protokol dan logika bisnis.

Pratinjau lokal upstream menggunakan Docker Model Runner dan model besar; ini
bukan bagian dari rangkaian pengujian Python offline modul ini. Deployment Azure dapat membuat
sumber daya yang dikenai biaya. Tinjau prasyarat, perkiraan biaya, pengaturan identitas,
dan petunjuk pembersihan sebelum menjalankannya.

Jika jalur sumber berubah, gunakan README yang dipatok di atas alih-alih berasumsi
bahwa cabang terbaru identik. Jika model lokal atau kontainer gagal dijalankan,
periksa prasyarat upstream dan log; latihan diagram tidak
memerlukan deployment.

## Uji pemahaman Anda

Komponen apa yang mengoordinasikan agen? Orkestrator yang melakukannya; MCP membawa
permintaan alat klien-server. Rekomendasi bukan pemesanan yang terkonfirmasi.
Untuk alat pemesanan, wajibkan persetujuan eksplisit dan tegakkan otorisasi di
server, bukan hanya di prompt.

## Pola yang dapat dialihkan

Pertahankan orkestrasi di aplikasi, sediakan antarmuka alat yang spesifik, dan
validasi data di batas server. Gunakan identitas dan otorisasi per permintaan
untuk alat HTTP yang dilindungi, alih-alih mengandalkan koneksi sebelumnya atau sebuah
ID sesi. Utamakan alur
[otorisasi MCP saat ini](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
untuk server jarak jauh yang dilindungi; ambil kredensial stdio dari lingkungan.

Ini adalah rekomendasi desain untuk implementasi Anda, bukan pernyataan bahwa
setiap varian upstream telah mengimplementasikannya.

## Referensi

- [Sumber Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Pembuatan versi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Klien dokumentasi MCP modern lokal](./docs-mcp/solution/python/README.md)

## Apa Selanjutnya

- Sebelumnya: [Pengambilan dokumentasi](./docs-mcp/README.md)
- Kasus berikutnya (opsional): [Memperbarui item Azure DevOps dari YouTube](./UpdateADOItemsFromYT.md)
- Kembali ke: [Ikhtisar studi kasus](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->