# Implementasi Azure Content Safety dengan MCP

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28][mcp-spec].
Terapkan persyaratan [otorisasi terkini](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
dan [praktik terbaik keamanan resmi](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Materi ini menjelaskan pola integrasi, bukan implementasi Azure SDK yang dapat dijalankan.
Tidak ada sumber daya Azure yang disebarkan oleh sampel otorisasi lokal yang menyertainya.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Tingkat:** Referensi desain tingkat menengah. **Perkiraan waktu:** 20 menit,
tidak termasuk penyiapan.

**Prasyarat:** Baca [konsep Azure Content Safety](./azure-content-safety.md)
dan selesaikan [pelajaran keamanan](./README.md). **Middleware** adalah kode yang
berjalan sebagai bagian dari pemrosesan permintaan; sebuah **pengklasifikasi** menganalisis konten untuk menemukan
risiko potensial. Hasil pengklasifikasi tidak memberikan otorisasi. Lihat
[istilah lanjutan](./README.md#terms-for-the-advanced-references) untuk OAuth
istilah permintaan. Halaman ini menjelaskan di mana pemeriksaan seharusnya dilakukan; ini bukan implementasi
Azure SDK yang dapat dijalankan. Gunakan panduan mulai cepat Azure yang ditautkan untuk menyiapkan layanan.

## Tujuan pembelajaran

Setelah membaca referensi desain ini, Anda akan mampu:

- Tempatkan pemeriksaan konten dan otorisasi dalam alur permintaan.
- Jelaskan apa yang harus dilakukan ketika pemeriksaan inspeksi wajib mengalami batas waktu.

> **OWASP MCP Risiko yang Ditangani**: [MCP06 - Intent Flow Subversion](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Untuk memperkuat keamanan MCP terhadap prompt injection, tool poisoning, dan kerentanan khusus AI lainnya, sangat disarankan untuk mengintegrasikan Azure Content Safety. Panduan implementasi ini selaras dengan [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: Keamanan I/O.

## Integrasi dengan Server MCP

Untuk mengintegrasikan Azure Content Safety dengan server MCP Anda, tambahkan filter content safety sebagai middleware dalam pipeline pemrosesan permintaan Anda:

1. Inisialisasi filter selama startup server.
2. Autentikasi setiap permintaan, validasi cakupan dan argumen, serta periksa
   `Host`, `Origin`, yang dicadangkan `_meta`, dan header HTTP yang dicerminkan.
3. Periksa konten yang tidak tepercaya sebelum menjalankan alat. Pertahankan izin operasi
   terpisah dari keputusan pengklasifikasi konten.
4. Periksa konten keluar sebelum mengembalikannya, termasuk konten yang diperoleh
   dari alat hilir. Pertahankan `resultType` amplop protokol.
5. Catat peristiwa keselamatan yang telah disamarkan dan beri peringatan atas pelanggaran kebijakan tanpa
   mencatat token, data pribadi, atau konten sensitif mentah.
6. Jika pemeriksaan gagal, hentikan tindakan yang dilindungi dan kembalikan pesan kesalahan yang eksplisit
   sebagai kesalahan. Jangan pernah melanjutkan seolah-olah pemeriksaan keselamatan berhasil.

MCP `2026-07-28` tidak memiliki jabat tangan inisialisasi atau sesi protokol. Gunakan
`server/discover` dan argumen eksplisit atau handle yang terikat pada principal. Untuk
MRTR, lakukan otorisasi ulang dan periksa konten pada setiap percobaan ulang; verifikasi yang dilindungi
`requestState` sebelum menggunakannya. Lihat
[daftar periksa model permintaan](./README.md#secure-the-current-request-model).

Pemeriksaan konten dapat membantu mengidentifikasi teks yang tidak aman atau bersifat adversarial, tetapi tidak dapat
menjamin deteksi peracunan alat, eksfiltrasi data, atau konten berbahaya.
Gunakan pemeriksaan integritas alat, kontrol akses, dan penanganan keluaran sebagai pertahanan
terpisah.

## Periksa jalur kegagalan

Misalkan layanan inspeksi mengalami batas waktu sebelum alat melakukan tindakan
yang menurut kebijakan Anda wajib diperiksa. Hentikan tindakan tersebut dan kembalikan
kesalahan eksplisit alih-alih menganggap batas waktu sebagai hasil yang lolos. Coba lagi hanya
setelah permintaan baru diotorisasi dan inspeksi berhasil.

## Praktik Terbaik untuk Integrasi Azure Content Safety

1. **Daftar blokir khusus**: Buat daftar blokir khusus untuk pola injeksi MCP
2. **Penyesuaian tingkat keparahan**: Sesuaikan ambang batas tingkat keparahan berdasarkan kasus penggunaan dan toleransi risiko spesifik Anda
3. **Cakupan menyeluruh**: Terapkan pemeriksaan keamanan konten pada semua masukan dan keluaran
4. **Penyimpanan cache**: Beri kunci pada hasil pemeriksaan berdasarkan konten, kebijakan/versi model, dan
   batas tenant. Patuhi `ttlMs`/`cacheScope` untuk hasil MCP; jangan gunakan kembali
   konten atau keputusan otorisasi yang tersimpan dalam cache milik prinsipal lain.
5. **Perilaku saat gagal**: Terapkan perilaku fail-closed untuk operasi yang memerlukan pemeriksaan
   jika layanan mengalami timeout atau tidak tersedia; kembalikan kesalahan yang eksplisit
6. **Umpan balik pengguna**: Berikan umpan balik yang jelas kepada pengguna ketika konten diblokir karena masalah keamanan
7. **Peningkatan berkelanjutan**: Perbarui daftar blokir dan pola secara berkala berdasarkan ancaman yang muncul

Pengklasifikasi tidak selalu dapat mencegah setiap injeksi prompt. Perlakukan konten yang diterima
sebagai tidak tepercaya, terapkan prinsip hak akses minimum, batasi akses ke sistem berkas setelah
menyelesaikan resolusi tautan simbolis, dan tetap minta persetujuan manusia untuk tindakan sensitif.

## Sumber Daya Tambahan

### Panduan Keamanan OWASP MCP
- [Panduan Keamanan OWASP MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Daftar Top 10 OWASP MCP komprehensif dengan implementasi Azure
- [MCP06 - Prompt Injection](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Pola mitigasi prompt injection secara detail
- [MCP Security Summit Workshop](https://azure-samples.github.io/sherpa/) - Camp 3: Keamanan I/O yang bersifat praktik langsung membahas content safety

### Dokumentasi Azure
- [Gambaran Umum Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Dokumentasi Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Awal Cepat Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## Kesimpulan

Periksa konten sebagai lapisan terpisah dan hentikan tindakan yang dilindungi ketika diwajibkan untuk melakukan
pemeriksaan dan pemeriksaan itu gagal. Lanjutkan mengotorisasi permintaan dan membatasi akses alat.

## Selanjutnya

- Sebelumnya: [Konsep Azure Content Safety](./azure-content-safety.md)
- Kembali ke: [Pelajaran keamanan](./README.md)
- Lanjutkan perjalanan inti: [Autentikasi sederhana](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->