# Amalan terbaik keselamatan MCP

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Tahap:** Rujukan peringkat pertengahan hingga lanjutan. **Anggaran masa:** 30 minit,
tidak termasuk persediaan.

**Prasyarat:** Selesaikan [pelajaran keselamatan](./README.md) terlebih dahulu. A
**JWT** ialah format token yang membawa tuntutan; audiensnya menamakan
perkhidmatan yang dimaksudkan dan skopnya menamakan operasi yang dibenarkan. Istilah
[lanjutan](./README.md#terms-for-the-advanced-references) menerangkan MRTR,
PKCE dan pendaftaran klien.

## Objektif pembelajaran

Selepas membaca rujukan ini, anda akan dapat:

- Membezakan pengesahan token, pemilikan keadaan dan pemeriksaan kandungan alat.
- Memilih bahagian senarai semak keselamatan yang terpakai untuk semakan pelayan.

## Pilih laluan semakan

Mulakan dengan keselamatan token, pemegang keadaan, ancaman khusus AI dan kebenaran
(bahagian 1–4). Bahagian 5–12 merangkumi amalan operasi dan perusahaan pilihan
yang lain. Bagi setiap kawalan, kenal pasti komponen yang menguatkuasakannya dan
bukti yang akan anda periksa; senarai semak sahaja tidak menjamin keselamatan pelayan.

**Semakan:** Jika pemanggil mengemukakan token sah untuk pelayan yang berbeza, patutkah
pelayan ini menerimanya? Tidak. Token mesti dikeluarkan untuk pelayan ini dan memenuhi keperluan
keizinannya, termasuk apa-apa skop yang diwajibkan.

> **Penting:** Dokumen ini mencerminkan
> [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> dan
> [Amalan Terbaik Keselamatan MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Ikuti [spesifikasi keizinan](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
dan [senarai semak model permintaan semasa](./README.md#secure-the-current-request-model).
Gunakan [contoh keizinan yang boleh dijalankan](./samples/cimd-dcr-auth/README.md) untuk
berlatih mengesahkan JWT bagi setiap permintaan dan menggunakan skop khusus operasi.

## Sempadan protokol semasa

MCP `2026-07-28` tidak mengekalkan keadaan: tiada `initialize`, pengepala sesi protokol atau
strim GET kendiri. Temui keupayaan dengan `server/discover` dan hantar
medan terpelihara `_meta` bersama setiap permintaan. Pada HTTP, cerminkan versi,
kaedah dan operasi bernama dalam `MCP-Protocol-Version`, `Mcp-Method`, serta
`Mcp-Name`. Sahkan `Host` dan jika ada `Origin`.

Hasil membawa `resultType`; simpan petunjuk cache yang bergantung pada pemanggil secara peribadi dan
sahkan semula bacaan yang dicache. Input tambahan menggunakan MRTR, bukannya permintaan bebas yang
dimulakan pelayan. Ikat `requestState` yang dilindungi integriti kepada
pemanggil, operasi asal dan masa luput; sahkan semula percubaan semula dan kuatkuasakan
penggunaan sekali sahaja apabila diperlukan.

## 🏔️ Latihan Keselamatan Amali

Untuk pengalaman pelaksanaan praktikal, kami mengesyorkan **[Bengkel Sidang Kemuncak Keselamatan MCP (Sherpa)](https://azure-samples.github.io/sherpa/)** - ekspedisi berpandu menyeluruh untuk melindungi pelayan MCP di Azure. Bengkel ini merangkumi semua risiko OWASP MCP Top 10 melalui metodologi "terdedah → eksploit → baiki → sahkan".

Semua amalan dalam dokumen ini sejajar dengan **[Panduan Keselamatan OWASP MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/)** untuk panduan pelaksanaan khusus Azure.

## Amalan Keselamatan Penting untuk Pelaksanaan MCP

Model Context Protocol memperkenalkan cabaran keselamatan unik yang melangkaui
keselamatan perisian tradisional. Amalan ini menangani keperluan asas dan
ancaman khusus MCP termasuk suntikan prompt,
keracunan alat, rampasan pemegang keadaan, masalah timbalan yang keliru dan
kelemahan penerusan token.

### **Keperluan Keselamatan WAJIB** 

**Keperluan Kritikal daripada Spesifikasi MCP:**

> **TIDAK BOLEH**: pelayan MCP **TIDAK BOLEH** menerima sebarang token yang tidak dikeluarkan secara jelas untuk pelayan MCP
> 
> **MESTI**: pelayan MCP yang melaksanakan keizinan **MESTI** mengesahkan SEMUA permintaan masuk
>  
> **TIDAK BOLEH**: pelayan MCP **TIDAK BOLEH** menganggap pemilikan pemegang keadaan sebagai pengesahan
>
> **MESTI**: pelayan proksi MCP yang menggunakan ID klien pihak ketiga statik **MESTI**
> mendapatkan persetujuan bagi setiap klien MCP sebelum meneruskan keizinan

---

## 1. **Keselamatan Token & Pengesahan**

**Kawalan Pengesahan & Keizinan:**
   - **Semakan Keizinan yang Teliti**: Jalankan audit menyeluruh terhadap logik keizinan pelayan MCP bagi memastikan hanya pengguna dan klien yang dimaksudkan boleh mengakses sumber
   - **Penyepaduan Pembekal Identiti Luaran**: Gunakan pembekal identiti yang mantap seperti Microsoft Entra ID dan bukannya melaksanakan pengesahan tersuai
   - **Pengesahan Audiens Token**: Sentiasa sahkan bahawa token dikeluarkan secara jelas untuk pelayan MCP anda - jangan sekali-kali menerima token huluan
   - **Pengurusan Kitar Hayat Token yang Betul**: Laksanakan penggiliran token yang selamat, dasar tamat tempoh dan cegah serangan main semula token
   - **Penemuan sumber**: Terbitkan metadata RFC 9728 dan `resource_metadata`
     cabaran; sertakan RFC 8707 `resource` dalam permintaan keizinan dan token
   - **Pengikatan penerbit**: Simpan pendaftaran dan token berdasarkan penerbit dan
     daftar semula dengan pelayan keizinan yang baru dipilih

**Penyimpanan Token yang Dilindungi:**
   - Gunakan Azure Key Vault atau stor kelayakan selamat yang serupa untuk semua rahsia
   - Laksanakan penyulitan untuk token semasa disimpan dan semasa penghantaran
   - Penggiliran kelayakan berkala dan pemantauan bagi akses tanpa kebenaran

## 2. **Keselamatan Pemegang Keadaan & Pengangkutan**

**Amalan Keadaan Aplikasi yang Selamat:**

- **Pemegang Keadaan Legap**: Gunakan pemegang yang selamat dan tidak deterministik untuk
   keadaan aplikasi yang merentasi permintaan
- **Pengikatan Khusus Pengguna**: Ikat pemegang di pihak pelayan kepada prinsipal yang
   disahkan dan tolak penggunaan semula merentas pengguna
- **Pengurusan Kitar Hayat**: Luputkan dan batalkan pemegang untuk mengehadkan
   tempoh kerentanan
- **Keizinan bagi setiap permintaan**: Jangan sekali-kali menganggap pemegang keadaan sebagai pengesahan;
   benarkan setiap permintaan yang mengemukakannya

**Keselamatan Lapisan Pengangkutan:**

- Wajibkan HTTPS untuk pengangkutan HTTP jauh dalam persekitaran produksi
- Gunakan pengasingan proses dan kelayakan persekitaran untuk pelayan stdio setempat
- Konfigurasikan TLS moden dengan penggiliran dan pengesahan sijil yang betul

## 3. **Perlindungan Ancaman Khusus AI** 🤖

**Pertahanan daripada Suntikan Prompt:**
   - **Microsoft Prompt Shields**: Gunakan AI Prompt Shields untuk pengesanan dan penapisan lanjutan terhadap arahan berniat jahat
   - **Pengesahan input**: Sahkan argumen dan kuatkuasakan keizinan; pengesahan input sahaja tidak mencegah setiap suntikan prompt atau serangan timbalan yang keliru
   - **Sempadan kandungan**: Anggap output alat, teks sumber dan metadata sebagai
     data yang tidak dipercayai. Pembatas dan pengelas bukan kawalan keizinan

**Pencegahan Keracunan Alat:**
   - **Pengesahan Metadata Alat**: Laksanakan semakan integriti untuk takrif alat dan pantau perubahan yang tidak dijangka
   - **Pemantauan Alat Dinamik**: Pantau tingkah laku masa jalan dan sediakan amaran untuk corak pelaksanaan yang tidak dijangka
   - **Aliran Kerja Kelulusan**: Wajibkan kelulusan pengguna yang jelas untuk pengubahsuaian alat dan perubahan keupayaan

## 4. **Kawalan Akses & Kebenaran**

**Prinsip Keistimewaan Minimum:**
   - Berikan pelayan MCP hanya kebenaran minimum yang diperlukan untuk fungsi yang dimaksudkan
   - Laksanakan kawalan akses berasaskan peranan (RBAC) dengan kebenaran terperinci
   - Semakan kebenaran berkala dan pemantauan berterusan untuk peningkatan keistimewaan

**Kawalan Kebenaran Masa Jalan:**
   - Gunakan had sumber untuk mencegah serangan kehabisan sumber
   - Gunakan pengasingan kontena untuk persekitaran pelaksanaan alat  
   - Kunci akses sistem fail selepas penormalan kanonik dan penyelesaian pautan simbolik;
     argumen laluan yang jelas dan URI sumber tidak memberikan kebenaran
   - Laksanakan akses tepat pada masanya untuk fungsi pentadbiran

## 5. **Keselamatan Kandungan & Pemantauan**

**Pelaksanaan Keselamatan Kandungan:**
   - **Penyepaduan Azure Content Safety**: Gunakan Azure Content Safety untuk mengesan kandungan berbahaya, percubaan jailbreak dan pelanggaran dasar
   - **Analisis Tingkah Laku**: Laksanakan pemantauan tingkah laku masa jalan untuk mengesan anomali dalam pelaksanaan pelayan dan alat MCP
   - **Pengelogan Menyeluruh**: Log semua percubaan pengesahan, penggunaan alat dan peristiwa keselamatan dengan storan selamat yang kalis gangguan

**Pemantauan Berterusan:**
   - Amaran masa nyata untuk corak mencurigakan dan percubaan akses tanpa kebenaran  
   - Penyepaduan dengan sistem SIEM untuk pengurusan peristiwa keselamatan berpusat
   - Audit keselamatan berkala dan ujian penembusan bagi pelaksanaan MCP

## 6. **Keselamatan Rantaian Bekalan**

**Pengesahan Komponen:**
   - **Pengimbasan Kebergantungan**: Gunakan pengimbasan kerentanan automatik untuk semua kebergantungan perisian dan komponen AI
   - **Pengesahan Asal Usul**: Sahkan asal, pelesenan dan integriti model, sumber data dan perkhidmatan luaran
   - **Pakej Bertandatangan**: Gunakan pakej yang ditandatangani secara kriptografi dan sahkan tandatangan sebelum penggunaan

**Saluran Paip Pembangunan Selamat:**
   - **GitHub Advanced Security**: Laksanakan pengimbasan rahsia, analisis kebergantungan dan analisis statik CodeQL
   - **CI/Keselamatan CD**: Sepadukan pengesahan keselamatan sepanjang saluran paip penggunaan automatik
   - **Integriti Artifak**: Laksanakan pengesahan kriptografi untuk artifak dan konfigurasi yang digunakan

## 7. **Keselamatan OAuth & Pencegahan Timbalan yang Keliru**

**Pelaksanaan OAuth 2.1:**

- **PKCE**: Gunakan aliran kod kebenaran dengan **S256**
- **Pendaftaran klien**: Utamakan Dokumen Metadata ID Klien atau
  prapendaftaran; gunakan Pendaftaran Klien Dinamik yang telah ditamatkan hanya sebagai
  pilihan sandaran keserasian
- **Persetujuan jelas**: Proksi MCP yang menggunakan ID klien pihak ketiga statik mesti
  mendapatkan persetujuan bagi setiap klien MCP sebelum meneruskan keizinan
- **Pengesahan URI ubah hala**: Wajibkan semakan URI ubah hala dan ID klien yang tepat
- **Penerbit respons**: Bandingkan RFC 9207 yang hadir `iss` dengan tepat terhadap
  penerbit yang disahkan dan direkodkan sebelum ubah hala, walaupun tidak diiklankan.
  Tolak `iss` yang tiada apabila sokongan telah diiklankan, sebelum pertukaran kod
- **CIMD dan SSRF penemuan**: Sahkan identiti metadata dan URI ubah hala.
  Hadkan trafik keluar, IP yang diselesaikan, ubah hala, perubahan DNS, saiz respons dan
  had masa; jangan anggap URL HTTPS selamat untuk diambil

### Nota legasi

[Roots, Sampling, Logging dan DCR telah ditamatkan](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
tetapi tidak dibuang daripada semakan ini. Utamakan argumen laluan yang jelas dengan sekatan akses,
API pembekal langsung, stderr/OpenTelemetry, serta CIMD atau prapendaftaran.
Jika pengelogan protokol dikekalkan, tetapkan `io.modelcontextprotocol/logLevel` dalam
setiap permintaan `_meta`; jangan gunakan tetapan tahap pengelogan berterusan.

**Keselamatan Proksi:**

- Cegah pemintasan keizinan melalui eksploitasi ID klien statik
- Laksanakan aliran kerja persetujuan yang betul untuk akses API pihak ketiga
- Pantau kecurian kod keizinan dan akses API tanpa kebenaran

## 8. **Respons Insiden & Pemulihan**

**Keupayaan Respons Pantas:**
   - **Respons Automatik**: Laksanakan sistem automatik untuk penggiliran kelayakan dan pembendungan ancaman
   - **Prosedur Pengembalian**: Keupayaan untuk kembali dengan cepat kepada konfigurasi dan komponen yang diketahui baik
   - **Keupayaan Forensik**: Jejak audit dan pengelogan terperinci untuk penyiasatan insiden

**Komunikasi & Penyelarasan:**
   - Prosedur peningkatan yang jelas untuk insiden keselamatan
   - Penyepaduan dengan pasukan respons insiden organisasi
   - Simulasi insiden keselamatan dan latihan meja berkala

## 9. **Pematuhan & Tadbir Urus**

**Pematuhan Peraturan:**
   - Pastikan pelaksanaan MCP memenuhi keperluan khusus industri (GDPR, HIPAA, SOC 2)
   - Laksanakan pengelasan data dan kawalan privasi untuk pemprosesan data AI
   - Simpan dokumentasi menyeluruh untuk audit pematuhan

**Pengurusan Perubahan:**
   - Proses semakan keselamatan rasmi bagi semua pengubahsuaian sistem MCP
   - Kawalan versi dan aliran kerja kelulusan untuk perubahan konfigurasi
   - Penilaian pematuhan dan analisis jurang secara berkala

## 10. **Kawalan Keselamatan Lanjutan**

**Seni Bina Zero Trust:**
   - **Jangan Percaya, Sentiasa Sahkan**: Pengesahan berterusan terhadap pengguna, peranti dan sambungan
   - **Pembahagian Mikro**: Kawalan rangkaian terperinci yang mengasingkan komponen MCP individu
   - **Akses Bersyarat**: Kawalan akses berasaskan risiko yang menyesuaikan diri dengan konteks dan tingkah laku semasa

**Perlindungan Aplikasi Masa Jalan:**
   - **Perlindungan Kendiri Aplikasi Masa Jalan (RASP)**: Gunakan teknik RASP untuk pengesanan ancaman masa nyata
   - **Pemantauan Prestasi Aplikasi**: Pantau anomali prestasi yang mungkin menunjukkan serangan
   - **Dasar Keselamatan Dinamik**: Laksanakan dasar keselamatan yang menyesuaikan diri berdasarkan landskap ancaman semasa

## 11. **Penyepaduan Ekosistem Keselamatan Microsoft**

**Keselamatan Microsoft Menyeluruh:**
   - **Microsoft Defender for Cloud**: Pengurusan postur keselamatan awan untuk beban kerja MCP
   - **Azure Sentinel**: Keupayaan SIEM dan SOAR natif awan untuk pengesanan ancaman lanjutan
   - **Microsoft Purview**: Tadbir urus data dan pematuhan untuk aliran kerja AI dan sumber data

**Pengurusan Identiti & Akses:**
   - **Microsoft Entra ID**: Pengurusan identiti perusahaan dengan dasar akses bersyarat
   - **Pengurusan Identiti Berkeistimewaan (PIM)**: Akses tepat pada masanya dan aliran kerja kelulusan untuk fungsi pentadbiran
   - **Perlindungan Identiti**: Akses bersyarat berasaskan risiko dan respons ancaman automatik

## 12. **Evolusi Keselamatan Berterusan**

**Sentiasa Terkini:**
   - **Pemantauan Spesifikasi**: Semakan berkala terhadap kemas kini spesifikasi MCP dan perubahan panduan keselamatan
   - **Perisikan Ancaman**: Penyepaduan suapan ancaman khusus AI dan petunjuk pencerobohan
   - **Penglibatan Komuniti Keselamatan**: Penyertaan aktif dalam komuniti keselamatan MCP dan program pendedahan kerentanan

**Keselamatan Adaptif:**
   - **Keselamatan Pembelajaran Mesin**: Gunakan pengesanan anomali berasaskan ML untuk mengenal pasti corak serangan baharu
   - **Analitik Keselamatan Ramalan**: Laksanakan model ramalan untuk mengenal pasti ancaman secara proaktif
   - **Automasi Keselamatan**: Kemas kini dasar keselamatan automatik berdasarkan perisikan ancaman dan perubahan spesifikasi

---

## **Sumber Keselamatan Kritikal**

### **Dokumentasi Rasmi MCP**
- [Spesifikasi MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Amalan Terbaik Keselamatan MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Spesifikasi Keizinan MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Sumber Keselamatan MCP OWASP**
- [Panduan Keselamatan MCP Azure OWASP](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP Top 10 yang komprehensif dengan pelaksanaan Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Risiko keselamatan MCP rasmi
- [Bengkel Sidang Kemuncak Keselamatan MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - Latihan keselamatan MCP di Azure secara praktikal

### **Penyelesaian Keselamatan Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Keselamatan Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Piawaian Keselamatan**
- [Amalan Terbaik Keselamatan OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 untuk Model Bahasa Besar](https://genai.owasp.org/)
- [Rangka Kerja Pengurusan Risiko AI NIST](https://www.nist.gov/itl/ai-risk-management-framework)

### **Panduan Pelaksanaan**
- [Gerbang Pengesahan MCP Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID dengan Pelayan MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Notis keselamatan:** Amalan keselamatan MCP berkembang dengan pesat. Sentiasa semak
> versi terkini bagi [Spesifikasi MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
> dan [dokumentasi keselamatan rasmi](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> sebelum pelaksanaan.

## Kesimpulan utama

Pengesahan token, keputusan akses, pemeriksaan pemilikan keadaan dan pemeriksaan kandungan melindungi sempadan yang berbeza.
Tiada satu pun menggantikan yang lain.

## Seterusnya

- Sebelumnya: [Rujukan pantas keselamatan](./mcp-best-practices.md)
- Pilihan seterusnya: [Kawalan Keselamatan MCP](./mcp-security-controls.md)
- Kembali ke: [Gambaran Keseluruhan Modul Keselamatan](./README.md)
- Teruskan perjalanan utama: [Pengesahan mudah](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->