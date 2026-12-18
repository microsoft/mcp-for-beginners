# Praktik terbaik keamanan MCP

Pelajaran ini ditujukan untuk [Spesifikasi MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Tingkat:** Referensi tingkat menengah hingga lanjut. **Perkiraan waktu:** 30 menit,
tidak termasuk penyiapan.

**Prasyarat:** Selesaikan [pelajaran keamanan](./README.md) terlebih dahulu. Sebuah
**JWT** adalah format token yang membawa klaim; audiensnya menyebutkan
layanan yang dituju dan cakupannya menyebutkan operasi yang diizinkan. Istilah
[tingkat lanjut](./README.md#terms-for-the-advanced-references) menjelaskan MRTR,
PKCE, dan pendaftaran klien.

## Tujuan pembelajaran

Setelah membaca referensi ini, Anda akan mampu:

- Membedakan validasi token, kepemilikan status, dan pemeriksaan konten alat.
- Memilih bagian daftar periksa keamanan yang relevan untuk peninjauan server.

## Memilih jalur peninjauan

Mulailah dengan keamanan token, penanda status, ancaman khusus AI, dan izin
(bagian 1–4). Bagian 5–12 mencakup praktik operasional dan perusahaan
opsional. Untuk setiap kontrol, identifikasi komponen yang menerapkannya dan
bukti yang akan Anda periksa; daftar periksa saja tidak mengamankan server.

**Pemeriksaan:** Jika pemanggil memberikan token valid untuk server lain, haruskah
server ini menerimanya? Tidak. Token harus diterbitkan untuk server ini dan memenuhi persyaratan
otorisasinya, termasuk cakupan apa pun yang diwajibkan.

> **Penting:** Dokumen ini mencerminkan
> [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> dan dokumen resmi
> [Praktik Terbaik Keamanan MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Ikuti [spesifikasi otorisasi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
dan [daftar periksa model permintaan terkini](./README.md#secure-the-current-request-model).
Gunakan [contoh otorisasi yang dapat dijalankan](./samples/cimd-dcr-auth/README.md) untuk
berlatih memvalidasi JWT pada setiap permintaan dan menggunakan cakupan khusus operasi.

## Batas protokol saat ini

MCP `2026-07-28` bersifat tanpa status: tidak ada `initialize`, header sesi protokol, atau
aliran GET mandiri. Temukan kapabilitas menggunakan `server/discover` dan kirimkan
bidang yang dicadangkan `_meta` pada setiap permintaan. Pada HTTP, cocokkan versi,
metode, dan operasi bernama dalam `MCP-Protocol-Version`, `Mcp-Method`, serta
`Mcp-Name`. Validasi `Host` dan yang tersedia `Origin`.

Hasil membawa `resultType`; jaga agar petunjuk cache yang bergantung pada pemanggil tetap privat dan
otorisasi ulang pembacaan yang tersimpan dalam cache. Input tambahan menggunakan MRTR, bukan permintaan mandiri yang dimulai server. Ikat
yang dilindungi integritas ke `requestState` pemanggil, operasi awal, dan waktu kedaluwarsa; otorisasi ulang percobaan ulang dan terapkan
penggunaan satu kali jika diwajibkan.
Tambahan input menggunakan MRTR, bukan permintaan mandiri yang dimulai server.

## 🏔️ Pelatihan Keamanan Praktis

Untuk pengalaman implementasi praktis, kami merekomendasikan **[Lokakarya MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** — ekspedisi terpandu yang komprehensif untuk mengamankan server MCP di Azure. Lokakarya ini membahas semua risiko OWASP MCP Top 10 melalui metodologi "rentan → eksploitasi → perbaikan → validasi".

Semua praktik dalam dokumen ini selaras dengan **[Panduan Keamanan OWASP MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/)** untuk panduan implementasi khusus Azure.

## Praktik Keamanan Esensial untuk Implementasi MCP

Model Context Protocol menghadirkan tantangan keamanan unik yang melampaui
keamanan perangkat lunak tradisional. Praktik ini menangani persyaratan dasar
serta ancaman khusus MCP, termasuk injeksi prompt, peracunan alat,
pembajakan penanda status, masalah confused deputy, dan kerentanan
penerusan token.

### **Persyaratan Keamanan WAJIB** 

**Persyaratan Kritis dari Spesifikasi MCP:**

> **TIDAK BOLEH**: Server MCP **TIDAK BOLEH** menerima token apa pun yang tidak secara eksplisit diterbitkan untuk server MCP
> 
> **WAJIB**: Server MCP yang menerapkan otorisasi **WAJIB** memverifikasi SEMUA permintaan masuk
>  
> **TIDAK BOLEH**: Server MCP **TIDAK BOLEH** menganggap kepemilikan penanda status sebagai autentikasi
>
> **WAJIB**: Server proksi MCP yang menggunakan ID klien pihak ketiga statis **WAJIB**
> memperoleh persetujuan untuk setiap klien MCP sebelum meneruskan otorisasi

---

## 1. **Keamanan Token & Autentikasi**

**Kontrol Autentikasi & Otorisasi:**
   - **Peninjauan Otorisasi yang Ketat**: Lakukan audit menyeluruh terhadap logika otorisasi server MCP untuk memastikan hanya pengguna dan klien yang dituju yang dapat mengakses sumber daya
   - **Integrasi Penyedia Identitas Eksternal**: Gunakan penyedia identitas mapan seperti Microsoft Entra ID alih-alih menerapkan autentikasi khusus
   - **Validasi Audiens Token**: Selalu validasi bahwa token secara eksplisit diterbitkan untuk server MCP Anda—jangan pernah menerima token hulu
   - **Siklus Hidup Token yang Tepat**: Terapkan rotasi token yang aman, kebijakan kedaluwarsa, dan pencegahan serangan pemutaran ulang token
   - **Penemuan sumber daya**: Publikasikan metadata RFC 9728 dan `resource_metadata`
     tantangan; sertakan RFC 8707 `resource` dalam permintaan otorisasi dan token
   - **Pengikatan penerbit**: Simpan pendaftaran dan token berdasarkan penerbit dan
     lakukan pendaftaran ulang dengan server otorisasi yang baru dipilih

**Penyimpanan Token yang Terlindungi:**
   - Gunakan Azure Key Vault atau penyimpanan kredensial aman serupa untuk semua rahasia
   - Terapkan enkripsi untuk token saat disimpan maupun saat dikirim
   - Rotasi kredensial secara berkala dan pantau akses tanpa izin

## 2. **Keamanan Penanda Status & Transportasi**

**Praktik Status Aplikasi yang Aman:**

- **Penanda Status Samar**: Gunakan penanda yang aman dan nondeterministik untuk
   status aplikasi yang bertahan lintas permintaan
- **Pengikatan Khusus Pengguna**: Ikat penanda di sisi server ke
   prinsipal terautentikasi dan tolak penggunaan ulang lintas pengguna
- **Manajemen Siklus Hidup**: Kedaluwarsakan dan cabut penanda untuk membatasi periode
   kerentanan
- **Otorisasi per Permintaan**: Jangan pernah menganggap penanda status sebagai autentikasi;
   otorisasi setiap permintaan yang menyertakannya

**Keamanan Lapisan Transportasi:**

- Wajibkan HTTPS untuk transportasi HTTP jarak jauh di lingkungan produksi
- Gunakan isolasi proses dan kredensial lingkungan untuk server stdio lokal
- Konfigurasikan TLS modern dengan rotasi dan validasi sertifikat yang tepat

## 3. **Perlindungan Ancaman Khusus AI** 🤖

**Pertahanan terhadap Injeksi Prompt:**
   - **Microsoft Prompt Shields**: Terapkan AI Prompt Shields untuk mendeteksi dan menyaring instruksi berbahaya secara canggih
   - **Validasi input**: Validasi argumen dan terapkan otorisasi; validasi input saja tidak mencegah setiap serangan injeksi prompt atau confused deputy
   - **Batas konten**: Perlakukan output alat, teks sumber daya, dan metadata sebagai
     data tak tepercaya. Pembatas dan pengklasifikasi bukan kontrol otorisasi

**Pencegahan Peracunan Alat:**
   - **Validasi Metadata Alat**: Terapkan pemeriksaan integritas untuk definisi alat dan pantau perubahan yang tidak terduga
   - **Pemantauan Alat Dinamis**: Pantau perilaku saat runtime dan siapkan pemberitahuan untuk pola eksekusi yang tidak terduga
   - **Alur Kerja Persetujuan**: Wajibkan persetujuan pengguna secara eksplisit untuk perubahan alat dan kapabilitas

## 4. **Kontrol Akses & Izin**

**Prinsip Hak Istimewa Minimum:**
   - Berikan hanya izin minimum yang diperlukan server MCP untuk fungsionalitas yang dituju
   - Terapkan kontrol akses berbasis peran (RBAC) dengan izin terperinci
   - Tinjau izin secara berkala dan pantau peningkatan hak istimewa secara berkelanjutan

**Kontrol Izin Saat Runtime:**
   - Terapkan batas sumber daya untuk mencegah serangan penghabisan sumber daya
   - Gunakan isolasi kontainer untuk lingkungan eksekusi alat  
   - Batasi akses sistem berkas setelah kanonisasi dan resolusi symlink;
     argumen jalur eksplisit dan URI sumber daya tidak memberikan izin
   - Terapkan akses just-in-time untuk fungsi administratif

## 5. **Keamanan Konten & Pemantauan**

**Penerapan Keamanan Konten:**
   - **Integrasi Azure Content Safety**: Gunakan Azure Content Safety untuk mendeteksi konten berbahaya, upaya jailbreak, dan pelanggaran kebijakan
   - **Analisis Perilaku**: Terapkan pemantauan perilaku saat runtime untuk mendeteksi anomali pada eksekusi server MCP dan alat
   - **Pencatatan Komprehensif**: Catat semua upaya autentikasi, pemanggilan alat, dan peristiwa keamanan dalam penyimpanan aman yang tahan manipulasi

**Pemantauan Berkelanjutan:**
   - Pemberitahuan waktu nyata untuk pola mencurigakan dan upaya akses tanpa izin  
   - Integrasi dengan sistem SIEM untuk manajemen terpusat peristiwa keamanan
   - Audit keamanan dan uji penetrasi implementasi MCP secara berkala

## 6. **Keamanan Rantai Pasokan**

**Verifikasi Komponen:**
   - **Pemindaian Dependensi**: Gunakan pemindaian kerentanan otomatis untuk semua dependensi perangkat lunak dan komponen AI
   - **Validasi Provenans**: Verifikasi asal, lisensi, dan integritas model, sumber data, serta layanan eksternal
   - **Paket Bertanda Tangan**: Gunakan paket yang ditandatangani secara kriptografis dan verifikasi tanda tangan sebelum penerapan

**Pipeline Pengembangan Aman:**
   - **GitHub Advanced Security**: Terapkan pemindaian rahasia, analisis dependensi, dan analisis statis CodeQL
   - **CI/Keamanan CD**: Integrasikan validasi keamanan di seluruh pipeline penerapan otomatis
   - **Integritas Artefak**: Terapkan verifikasi kriptografis untuk artefak dan konfigurasi yang diterapkan

## 7. **Keamanan OAuth & Pencegahan Confused Deputy**

**Implementasi OAuth 2.1:**

- **PKCE**: Gunakan alur kode otorisasi dengan **S256**
- **Pendaftaran klien**: Utamakan Dokumen Metadata ID Klien atau
  prapendaftaran; gunakan Dynamic Client Registration yang sudah usang hanya sebagai
  opsi cadangan untuk kompatibilitas
- **Persetujuan eksplisit**: Proksi MCP yang menggunakan ID klien pihak ketiga statis wajib
  memperoleh persetujuan untuk setiap klien MCP sebelum meneruskan otorisasi
- **Validasi URI Pengalihan**: Wajibkan pemeriksaan URI pengalihan dan ID klien yang persis
- **Penerbit respons**: Bandingkan RFC 9207 yang tersedia `iss` secara persis dengan
  penerbit tervalidasi yang dicatat sebelum pengalihan, meskipun tidak diiklankan.
  Tolak nilai yang tidak ada `iss` jika dukungannya diiklankan, sebelum pertukaran kode
- **CIMD dan SSRF penemuan**: Validasi identitas metadata dan URI pengalihan.
  Batasi egress, IP yang diresolusi, pengalihan, perubahan DNS, ukuran respons, dan
  batas waktu; jangan menganggap URL HTTPS aman untuk diambil

### Catatan lama

[Roots, Sampling, Logging, dan DCR sudah usang](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
tetapi tidak dihapus dari revisi ini. Utamakan argumen jalur eksplisit dengan pembatas,
API penyedia langsung, stderr/OpenTelemetry, serta CIMD atau prapendaftaran.
Jika pencatatan protokol tetap digunakan, tetapkan `io.modelcontextprotocol/logLevel` di
setiap permintaan `_meta`; jangan gunakan setelan tingkat pencatatan persisten.

**Keamanan Proksi:**

- Cegah pengelakan otorisasi melalui eksploitasi ID klien statis
- Terapkan alur kerja persetujuan yang tepat untuk akses API pihak ketiga
- Pantau pencurian kode otorisasi dan akses API tanpa izin

## 8. **Respons & Pemulihan Insiden**

**Kemampuan Respons Cepat:**
   - **Respons Otomatis**: Terapkan sistem otomatis untuk rotasi kredensial dan pembatasan ancaman
   - **Prosedur Pemulihan**: Kemampuan untuk segera kembali ke konfigurasi dan komponen yang diketahui baik
   - **Kemampuan Forensik**: Jejak audit dan pencatatan terperinci untuk penyelidikan insiden

**Komunikasi & Koordinasi:**
   - Prosedur eskalasi yang jelas untuk insiden keamanan
   - Integrasi dengan tim respons insiden organisasi
   - Simulasi insiden keamanan dan latihan di meja secara berkala

## 9. **Kepatuhan & Tata Kelola**

**Kepatuhan terhadap Regulasi:**
   - Pastikan implementasi MCP memenuhi persyaratan khusus industri (GDPR, HIPAA, SOC 2)
   - Terapkan klasifikasi data dan kontrol privasi untuk pemrosesan data AI
   - Simpan dokumentasi komprehensif untuk audit kepatuhan

**Manajemen Perubahan:**
   - Proses peninjauan keamanan formal untuk semua modifikasi sistem MCP
   - Kontrol versi dan alur kerja persetujuan untuk perubahan konfigurasi
   - Penilaian kepatuhan dan analisis kesenjangan secara berkala

## 10. **Kontrol Keamanan Lanjutan**

**Arsitektur Zero Trust:**
   - **Jangan Pernah Percaya, Selalu Verifikasi**: Verifikasi berkelanjutan terhadap pengguna, perangkat, dan koneksi
   - **Segmentasi Mikro**: Kontrol jaringan terperinci yang mengisolasi setiap komponen MCP
   - **Akses Bersyarat**: Kontrol akses berbasis risiko yang menyesuaikan diri dengan konteks dan perilaku saat ini

**Perlindungan Aplikasi Saat Runtime:**
   - **Perlindungan Aplikasi Mandiri Saat Runtime (RASP)**: Terapkan teknik RASP untuk mendeteksi ancaman secara waktu nyata
   - **Pemantauan Performa Aplikasi**: Pantau anomali performa yang mungkin mengindikasikan serangan
   - **Kebijakan Keamanan Dinamis**: Terapkan kebijakan keamanan yang menyesuaikan diri berdasarkan lanskap ancaman saat ini

## 11. **Integrasi Ekosistem Keamanan Microsoft**

**Keamanan Microsoft yang Komprehensif:**
   - **Microsoft Defender for Cloud**: Manajemen postur keamanan cloud untuk beban kerja MCP
   - **Azure Sentinel**: Kapabilitas SIEM dan SOAR berbasis cloud untuk deteksi ancaman tingkat lanjut
   - **Microsoft Purview**: Tata kelola data dan kepatuhan untuk alur kerja AI dan sumber data

**Manajemen Identitas & Akses:**
   - **Microsoft Entra ID**: Manajemen identitas perusahaan dengan kebijakan akses bersyarat
   - **Privileged Identity Management (PIM)**: Akses just-in-time dan alur kerja persetujuan untuk fungsi administratif
   - **Perlindungan Identitas**: Akses bersyarat berbasis risiko dan respons ancaman otomatis

## 12. **Evolusi Keamanan Berkelanjutan**

**Terus Mengikuti Perkembangan:**
   - **Pemantauan Spesifikasi**: Tinjau pembaruan spesifikasi MCP dan perubahan panduan keamanan secara berkala
   - **Intelijen Ancaman**: Integrasi umpan ancaman khusus AI dan indikator kompromi
   - **Keterlibatan Komunitas Keamanan**: Partisipasi aktif dalam komunitas keamanan MCP dan program pengungkapan kerentanan

**Keamanan Adaptif:**
   - **Keamanan Pembelajaran Mesin**: Gunakan deteksi anomali berbasis ML untuk mengidentifikasi pola serangan baru
   - **Analitik Keamanan Prediktif**: Terapkan model prediktif untuk identifikasi ancaman secara proaktif
   - **Otomatisasi Keamanan**: Pembaruan kebijakan keamanan otomatis berdasarkan intelijen ancaman dan perubahan spesifikasi

---

## **Sumber Daya Keamanan Kritis**

### **Dokumentasi Resmi MCP**
- [Spesifikasi MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Praktik Terbaik Keamanan MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Spesifikasi Otorisasi MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Sumber Daya Keamanan MCP OWASP**
- [Panduan Keamanan MCP Azure OWASP](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP Top 10 yang komprehensif dengan penerapan di Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Risiko keamanan MCP resmi dari OWASP
- [Lokakarya MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) - Pelatihan keamanan MCP di Azure secara langsung

### **Solusi Keamanan Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Keamanan Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Standar Keamanan**
- [Praktik Terbaik Keamanan OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 untuk Model Bahasa Besar](https://genai.owasp.org/)
- [Kerangka Kerja Manajemen Risiko AI NIST](https://www.nist.gov/itl/ai-risk-management-framework)

### **Panduan Implementasi**
- [Gateway Autentikasi MCP Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID dengan Server MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Pemberitahuan keamanan:** Praktik keamanan MCP berkembang pesat. Selalu verifikasi
> berdasarkan [spesifikasi MCP terkini](https://modelcontextprotocol.io/specification/2026-07-28/)
> dan [dokumentasi keamanan resmi](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> sebelum penerapan.

## Intinya

Validasi token, keputusan akses, pemeriksaan kepemilikan status, dan pemeriksaan
konten melindungi batas keamanan yang berbeda. Tidak ada satu pun yang dapat menggantikan yang lain.

## Selanjutnya

- Sebelumnya: [Referensi singkat keamanan](./mcp-best-practices.md)
- Opsional, selanjutnya: [Kontrol Keamanan MCP](./mcp-security-controls.md)
- Kembali ke: [Ikhtisar Modul Keamanan](./README.md)
- Lanjutkan perjalanan inti: [Autentikasi sederhana](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->