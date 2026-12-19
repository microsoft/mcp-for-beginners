# Pelaksanaan Azure Content Safety dengan MCP

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28][mcp-spec].
Gunakan [keperluan keizinan semasa](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
serta [amalan terbaik keselamatan rasmi](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Pelajaran ini menerangkan corak penyepaduan, bukannya pelaksanaan Azure SDK yang boleh dijalankan.
Tiada sumber Azure diperuntukkan oleh sampel keizinan setempat yang disertakan.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Tahap:** Rujukan reka bentuk peringkat pertengahan. **Anggaran masa:** 20 minit,
tidak termasuk persediaan.

**Prasyarat:** Baca [konsep Azure Content Safety](./azure-content-safety.md)
dan lengkapkan [pelajaran keselamatan](./README.md). **Middleware** ialah kod yang
berjalan sebagai sebahagian daripada pemprosesan permintaan; suatu **pengelas** menganalisis kandungan untuk mengesan
risiko yang berpotensi. Hasil pengelas tidak memberikan kebenaran. Lihat
[istilah lanjutan](./README.md#terms-for-the-advanced-references) untuk OAuth
istilah permintaan. Halaman ini menerangkan tempat pemeriksaan perlu dilakukan; ini bukan pelaksanaan Azure SDK yang boleh dijalankan.
Gunakan panduan mula pantas Azure yang dipautkan untuk persediaan perkhidmatan.

## Objektif pembelajaran

Selepas membaca rujukan reka bentuk ini, anda akan dapat:

- Letakkan pemeriksaan kandungan dan kebenaran dalam aliran permintaan.
- Terangkan perkara yang perlu dilakukan apabila pemeriksaan wajib tamat tempoh.

> **Risiko OWASP MCP Ditangani**: [MCP06 - Subversi Aliran Niat](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Untuk mengukuhkan keselamatan MCP daripada suntikan prompt, keracunan alat, dan kerentanan khusus AI yang lain, integrasi Azure Content Safety sangat disyorkan. Panduan pelaksanaan ini sejajar dengan [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Kem 3: Keselamatan I/O.

## Integrasi dengan Pelayan MCP

Untuk mengintegrasikan Azure Content Safety dengan pelayan MCP anda, tambahkan penapis keselamatan kandungan sebagai middleware dalam saluran pemprosesan permintaan anda:

1. Mulakan penapis semasa permulaan pelayan.
2. Sahkan setiap permintaan, sahkan skop dan argumen, serta semak nilai
   `Host`, `Origin`, yang terpelihara `_meta`, dan pengepala HTTP yang dicerminkan.
3. Periksa kandungan yang tidak dipercayai sebelum pelaksanaan alat. Pastikan kebenaran operasi
   berasingan daripada keputusan pengelas kandungan.
4. Periksa kandungan keluar sebelum memulangkannya, termasuk kandungan yang diperoleh
   daripada alat hiliran. Kekalkan `resultType` sampul protokol.
5. Catat peristiwa keselamatan yang telah disunting dan beri amaran tentang pelanggaran dasar tanpa
   merekodkan token, data peribadi atau kandungan sensitif mentah.
6. Jika pemeriksaan gagal, hentikan tindakan yang dilindungi dan pulangkan
   ralat yang jelas. Jangan sekali-kali meneruskan seolah-olah pemeriksaan keselamatan berjaya.

MCP `2026-07-28` tidak mempunyai jabat tangan pemulaan atau sesi protokol. Gunakan
`server/discover` serta argumen eksplisit atau pemegang yang terikat pada prinsipal. Bagi
MRTR, sahkan semula kebenaran dan periksa kandungan pada setiap percubaan semula; sahkan yang dilindungi
`requestState` sebelum menggunakannya. Lihat senarai semak
[model permintaan](./README.md#secure-the-current-request-model).

Pemeriksaan kandungan boleh membantu mengenal pasti teks yang tidak selamat atau bersifat adversarial, tetapi ia tidak dapat
menjamin pengesanan keracunan alat, penyeludupan data atau kandungan berbahaya.
Gunakan pemeriksaan integriti alat, kawalan akses dan pengendalian output sebagai
pertahanan yang berasingan.

## Semak laluan kegagalan

Andaikan perkhidmatan pemeriksaan mengalami tamat masa sebelum alat melakukan tindakan
yang dasar anda menghendaki alat itu periksa. Hentikan tindakan itu dan kembalikan ralat yang
jelas dan bukannya menganggap tamat masa itu sebagai keputusan lulus. Cuba semula hanya
selepas permintaan baharu dibenarkan dan pemeriksaan berjaya.

## Amalan Terbaik untuk Integrasi Azure Content Safety

1. **Senarai Sekat Tersuai**: Cipta senarai sekat tersuai khusus untuk corak suntikan MCP
2. **Pelarasan Tahap Keterukan**: Laraskan ambang tahap keterukan berdasarkan kes penggunaan dan toleransi risiko khusus anda
3. **Liputan Menyeluruh**: Gunakan pemeriksaan keselamatan kandungan pada semua input dan output
4. **Penyimpanan Cache**: Kunci hasil pemeriksaan mengikut kandungan, dasar/versi model dan
   sempadan penyewa. Patuhi `ttlMs`/`cacheScope` untuk hasil MCP; jangan gunakan semula
   kandungan dalam cache atau keputusan kebenaran milik prinsipal lain.
5. **Tingkah Laku Kegagalan**: Gunakan pendekatan gagal-tertutup untuk operasi yang memerlukan pemeriksaan
   apabila perkhidmatan tamat masa atau tidak tersedia; pulangkan ralat yang jelas
6. **Maklum Balas Pengguna**: Berikan maklum balas yang jelas kepada pengguna apabila kandungan disekat atas sebab keselamatan
7. **Penambahbaikan Berterusan**: Kemas kini senarai sekat dan corak secara berkala berdasarkan ancaman yang muncul

Pengelas tidak dapat mencegah setiap suntikan prompt dengan andal. Anggap kandungan yang diterima
sebagai tidak dipercayai, kuatkuasakan keistimewaan minimum, kurung akses sistem fail selepas
menyelesaikan pautan simbolik, dan kekalkan kelulusan manusia untuk tindakan sensitif.

## Sumber Tambahan

### Panduan Keselamatan OWASP MCP
- [Panduan Keselamatan OWASP MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Top 10 OWASP MCP komprehensif dengan pelaksanaan Azure  
- [MCP06 - Suntikan Prompt](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Corak mitigasi suntikan prompt yang terperinci  
- [Bengkel MCP Security Summit](https://azure-samples.github.io/sherpa/) - Kem tangan 3: Keselamatan I/O merangkumi keselamatan kandungan  

### Dokumentasi Azure
- [Gambaran Keselamatan Kandungan Azure](https://learn.microsoft.com/azure/ai-services/content-safety/)  
- [Dokumentasi Perisai Prompt](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)  
- [Permulaan Pantas Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)  

## Inti utama

Periksa kandungan sebagai lapisan berasingan dan hentikan tindakan terlindung apabila pemeriksaan yang diperlukan
gagal. Teruskan membenarkan permintaan dan mengehadkan akses kepada alat.

## Langkah Seterusnya

- Sebelumnya: [Konsep Azure Content Safety](./azure-content-safety.md)
- Kembali ke: [Pelajaran keselamatan](./README.md)
- Teruskan perjalanan utama: [Pengesahan mudah](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->