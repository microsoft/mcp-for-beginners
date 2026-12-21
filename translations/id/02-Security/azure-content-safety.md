# Keamanan MCP Tingkat Lanjut dengan Azure Content Safety

Pelajaran ini ditujukan untuk [MCP specification 2026-07-28][mcp-spec].
Terapkan persyaratan [otorisasi yang berlaku](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
dan [praktik terbaik keamanan](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
sebelum menambahkan pemeriksaan konten. Pemfilteran konten adalah salah satu lapisan pertahanan,
bukan bukti bahwa suatu operasi diotorisasi atau bahwa keluaran alat aman.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Tingkat:** Konsep tingkat pemula hingga menengah. **Perkiraan waktu:** 20 menit,
tidak termasuk penyiapan.

**Prasyarat:** Selesaikan [pelajaran keamanan](./README.md) terlebih dahulu. Sebuah
**percobaan jailbreak** mencoba membuat sistem AI mengabaikan perlindungan yang dimilikinya.
Pemeriksaan konten memeriksa teks untuk menemukan risiko; pemeriksaan ini tidak menentukan apakah pemanggil
memiliki izin. Konsep ini tidak memerlukan akun Azure atau penerapan.

## Tujuan pembelajaran

Setelah membaca konsep ini, Anda akan mampu:

- Jelaskan bagaimana pemeriksaan konten dapat membantu mengidentifikasi teks berisiko.
- Jelaskan mengapa hasil pemeriksaan yang lolos tidak menggantikan otorisasi.

Untuk JWT dan MRTR, lihat [istilah lanjutan](./README.md#terms-for-the-advanced-references).

> **Risiko OWASP MCP yang Ditangani**: [MCP06 - Intent Flow Subversion](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety menyediakan beberapa alat kuat yang dapat meningkatkan keamanan implementasi MCP Anda. Untuk pengalaman implementasi langsung, lihat [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: Keamanan I/O.

## Perisai Prompt

AI Prompt Shields dari Microsoft membantu mendeteksi injeksi prompt langsung dan tidak langsung
melalui upaya:

1. **Deteksi Lanjutan**: Menggunakan pembelajaran mesin untuk mengidentifikasi instruksi berbahaya yang tertanam dalam konten.
2. **Spotlighting**: Mengubah teks input untuk membantu sistem AI membedakan antara instruksi yang valid dan input eksternal.
3. **Pembatas dan Penandaan Data**: Menandai batas antara data yang dipercaya dan tidak dipercaya.
4. **Integrasi Content Safety**: Bekerja dengan Azure AI Content Safety untuk mendeteksi upaya jailbreak dan konten berbahaya.
5. **Pembaruan Berkelanjutan**: Microsoft secara rutin memperbarui mekanisme perlindungan terhadap ancaman yang muncul.

## Mengimplementasikan Azure Content Safety dengan MCP

Sebuah aplikasi dapat menggabungkan beberapa kontrol:
- Memindai input sebelum diproses
- Memvalidasi output sebelum dikembalikan
- Menggunakan daftar blokir untuk pola berbahaya yang diketahui
- Memanfaatkan model content safety Azure yang diperbarui secara terus menerus

## Pertahankan batas permintaan dan kepercayaan

Otorisasikan setiap permintaan secara terpisah. Validasi kolom yang diwajibkan `_meta` field
dan HTTP `MCP-Protocol-Version`, `Mcp-Method`, serta yang berlaku `Mcp-Name`
header sebelum pengiriman. Tidak ada handshake MCP atau sesi protokol.
Gunakan `server/discover`, argumen tool yang eksplisit, dan state yang terikat pada principal
handle sebagaimana dijelaskan dalam [daftar periksa modul](./README.md#secure-the-current-request-model).

Perlakukan dokumen yang diambil dan keluaran alat sebagai data yang tidak tepercaya bahkan setelah sebuah
pengklasifikasi menerimanya. Batasi izin alat, isolasi akses sistem berkas,
dan wajibkan persetujuan untuk tindakan sensitif. Detektor dapat melewatkan injeksi;
hal itu tidak boleh memberikan izin baru atau menggantikan JWT/validasi cakupan.
Percobaan ulang MRTR memerlukan otorisasi baru dan pemeriksaan konten.

## Periksa pemahaman Anda

Pemanggil yang berwenang meminta ringkasan dari dokumen yang diambil. Sebuah konten
layanan inspeksi tidak menandai dokumen tersebut, tetapi dokumen itu berisi instruksi
untuk mengirim berkas lain ke tempat lain. Haruskah asisten mengirimkannya?

**Jawaban:** Tidak. Detektor dapat melewatkan serangan, dan hasil yang lolos tidak
memberikan izin untuk mengirim file. Perlakukan dokumen sebagai tidak tepercaya dan secara terpisah
berikan otorisasi dan, jika sesuai, mintalah persetujuan atas tindakan yang diusulkan.

## Sumber Daya Azure Content Safety

Untuk mempelajari lebih lanjut tentang mengimplementasikan Azure Content Safety dengan server MCP Anda, konsultasikan sumber resmi berikut:

1. [Dokumentasi Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Dokumentasi resmi untuk Azure Content Safety.
2. [Dokumentasi Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Pelajari cara mencegah serangan injeksi prompt.
3. [Referensi API Content Safety](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Referensi API terperinci untuk mengimplementasikan Content Safety.
4. [Panduan cepat: Azure Content Safety dengan C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Panduan implementasi cepat menggunakan C#.
5. [Pustaka Klien Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Pustaka klien untuk berbagai bahasa pemrograman.
6. [Mendeteksi Upaya Jailbreak](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Panduan khusus untuk mendeteksi dan mencegah upaya jailbreak.
7. [Praktik terbaik keamanan Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Panduan pertahanan berlapis, termasuk pemfilteran konten dan Prompt Shields.

Untuk implementasi yang lebih mendalam, lihat [Panduan Implementasi Azure Content Safety](./azure-content-safety-implementation.md).

## Kesimpulan

Pemeriksaan konten membantu mengidentifikasi teks berisiko, tetapi tidak mengubah konten yang tidak tepercaya
menjadi instruksi yang terotorisasi.

## Apa Selanjutnya

- Sebelumnya: [Pelajaran keamanan](./README.md)
- Langkah opsional berikutnya: [Pola implementasi Azure Content Safety](./azure-content-safety-implementation.md)
- Kembali ke: [Ikhtisar Modul Keamanan](./README.md)
- Lanjutkan perjalanan inti: [Autentikasi sederhana](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->