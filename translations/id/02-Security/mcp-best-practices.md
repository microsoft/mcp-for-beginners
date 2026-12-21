# Referensi cepat keamanan MCP

Pelajaran ini ditujukan pada [spesifikasi MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Tingkat:** Referensi tingkat menengah. **Estimasi waktu:** 30 menit, tidak termasuk
penyiapan.

**Prasyarat:** Selesaikan pelajaran [keamanan](./README.md) terlebih dahulu. Sebuah
Token **audiens** menunjukkan layanan yang ditujukan untuknya; **cakupannya**
menyebutkan operasi yang diizinkan. Lihat [istilah tingkat lanjut](./README.md#terms-for-the-advanced-references)
untuk terminologi OAuth dan permintaan.

## Tujuan pembelajaran

Setelah membaca referensi ini, Anda akan dapat:

- Identifikasi pemeriksaan autentikasi, otorisasi, dan penanganan input untuk suatu alat.
- Jelaskan mengapa handle status atau filter konten tidak memberikan izin.

## Cara menggunakan referensi ini

Untuk tinjauan awal, fokuslah pada kontrol wajib, validasi input,
autentikasi, dan status aplikasi. Bagian lainnya merupakan ide opsional
untuk deployment yang lebih kompleks, bukan daftar produk yang harus Anda instal.
Misalnya, jika suatu alat membaca file, periksa apakah pemanggil diizinkan membaca file tersebut
dan apakah jalur hasil resolusi tetap berada di dalam direktori yang diizinkan.

**Periksa:** Apakah handle file yang tidak dapat diprediksi cukup untuk mengotorisasi pembacaan?
Tidak. Verifikasi pemanggil dan aksesnya ke file tertentu tersebut pada setiap permintaan.
Gunakan [referensi kontrol](./mcp-security-controls.md) untuk peninjauan yang lebih mendalam.

Panduan komprehensif ini menguraikan praktik terbaik keamanan penting untuk
mengimplementasikan sistem Model Context Protocol (MCP) berdasarkan
**Spesifikasi MCP 2026-07-28** dan standar industri saat ini. Praktik-praktik ini
mengatasi baik kekhawatiran keamanan tradisional maupun ancaman
khusus AI yang unik untuk implementasi MCP.

Gunakan [MCP `2026-07-28` spesifikasi](https://modelcontextprotocol.io/specification/2026-07-28/),
[persyaratan otorisasi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
dan [panduan keamanan resmi](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
sebagai sumber persyaratan protokol.

## Model permintaan saat ini

Sertakan versi protokol yang dicadangkan, identitas klien, dan kapabilitas dalam
`_meta` pada setiap permintaan. HTTP juga mewajibkan `MCP-Protocol-Version`,
`Mcp-Method`, serta `Mcp-Name` untuk operasi bernama. Gunakan `server/discover`;
tidak ada handshake atau sesi protokol. Validasi Host dan Origin sebelum
melakukan dispatch. Gunakan `resultType` serta petunjuk cache privat untuk data yang bergantung pada pemanggil.

Gunakan MRTR untuk input tambahan, lakukan otorisasi ulang pada setiap percobaan ulang, dan kaitkan objek terlindungi
`requestState` ke prinsipal, operasi, dan masa kedaluwarsanya. Perlakukan keluaran alat dan
teks sumber daya sebagai data yang tidak tepercaya. Gunakan argumen eksplisit dan
handle yang terikat pada prinsipal, bukan koneksi, untuk status aplikasi. Lihat
[daftar periksa model permintaan lengkap](./README.md#secure-the-current-request-model)
serta [contoh otorisasi](./samples/cimd-dcr-auth/README.md).

## Persyaratan Keamanan Kritis

### Kontrol Keamanan Wajib (Persyaratan HARUS)

1. **Validasi Token**: server MCP **TIDAK BOLEH** menerima token apa pun yang tidak secara eksplisit diterbitkan untuk server MCP itu sendiri
2. **Verifikasi Otorisasi**: server MCP yang mengimplementasikan otorisasi **WAJIB** memverifikasi SEMUA permintaan masuk
3. **Persetujuan Pengguna**: server proxy MCP yang menggunakan ID klien pihak ketiga statis **WAJIB** memperoleh persetujuan eksplisit untuk setiap klien MCP sebelum meneruskan alur otorisasi
4. **Keamanan Handle Status**: server MCP **TIDAK BOLEH** memperlakukan kepemilikan sebuah
	handle status aplikasi sebagai autentikasi dan **WAJIB** mengotorisasi setiap
	permintaan yang menggunakannya

## Praktik Keamanan Inti

### 1. Validasi & Sanitasi Masukan
- **Validasi Input**: Validasi argumen alat terhadap skema dan aturan bisnis. Perlakukan konten yang diambil sebagai tidak tepercaya; validasi saja tidak dapat mencegah setiap injeksi prompt.
- **Penegakan Skema Parameter**: Terapkan validasi skema JSON yang ketat untuk semua parameter alat dan input API
- **Pemfilteran Konten**: Gunakan alat deteksi seperti Microsoft Prompt Shields dan Azure Content Safety jika sesuai; hasil yang lolos tidak menjamin konten aman
- **Sanitasi Output**: Validasi dan sanitasi semua output model sebelum menyajikannya kepada pengguna atau sistem hilir

### 2. Keunggulan Autentikasi & Otorisasi  
- **Penyedia Identitas Eksternal**: Delegasikan autentikasi kepada penyedia identitas tepercaya (Microsoft Entra ID, penyedia OAuth 2.1) alih-alih menerapkan autentikasi khusus
- **Pendaftaran Klien**: Utamakan Dokumen Metadata ID Klien atau pendaftaran sebelumnya; gunakan Pendaftaran Klien Dinamis yang sudah usang hanya demi kompatibilitas
- **Penemuan OAuth**: Publikasikan metadata sumber daya RFC 9728 dan sebuah
  `resource_metadata` tantangan. Sertakan RFC 8707 `resource` dalam kedua
  permintaan otorisasi dan token
- **PKCE dan Validasi Respons**: Gunakan S256. Validasi RFC 9207 yang tersedia `iss`
  dengan pencocokan persis sebelum pertukaran token, bahkan tanpa pengumuman;
  tolak jika tidak ada `iss` ketika dukungan telah diumumkan
- **Kredensial yang Dikunci pada Penerbit**: Ikat pendaftaran dan token ke penerbit;
  daftar ulang saat mengganti server otorisasi
- **Pengambilan Metadata**: Terapkan identitas CIMD/validasi pengalihan dan SSRF
  terapkan kontrol untuk alamat yang diresolusikan, pengalihan, perubahan DNS, ukuran, dan batas waktu
- **Izin Terperinci**: Terapkan izin terperinci yang spesifik untuk tiap alat dengan mengikuti prinsip hak akses minimum
- **Pengelolaan Siklus Hidup Token**: Gunakan token akses berumur pendek dengan rotasi aman dan validasi audiens yang tepat
- **Autentikasi multifaktor**: Wajibkan MFA untuk akses administratif manusia; gunakan kredensial noninteraktif yang sesuai untuk beban kerja layanan

### 3. Protokol Komunikasi Aman
- **Transport Layer Security**: Gunakan HTTPS dengan validasi sertifikat yang tepat
	untuk komunikasi HTTP MCP jarak jauh; gunakan isolasi proses dan kredensial lingkungan
	untuk server stdio lokal
- **Enkripsi End-to-End**: Terapkan lapisan enkripsi tambahan untuk data yang sangat sensitif dalam transit dan saat disimpan
- **Manajemen Sertifikat**: Pertahankan manajemen siklus hidup sertifikat yang tepat dengan proses perpanjangan otomatis
- **Penegakan Versi Protokol**: Gunakan MCP `2026-07-28`, sertakan metadata versi yang diperlukan
	pada setiap permintaan, dan tolak versi yang tidak didukung

### 4. Pembatasan Laju & Perlindungan Sumber Daya Lanjutan
- **Pembatasan Laju Multi-lapis**: Terapkan pembatasan laju berdasarkan pengguna, kredensial,
  operasi, alat, dan sumber daya untuk mencegah penyalahgunaan
- **Pembatasan Laju Adaptif**: Gunakan pembatasan laju berbasis pembelajaran mesin yang beradaptasi dengan pola penggunaan dan indikator ancaman
- **Manajemen Kuota Sumber Daya**: Tetapkan batas yang sesuai untuk sumber daya komputasi, penggunaan memori, dan waktu eksekusi
- **Perlindungan DDoS**: Terapkan sistem perlindungan DDoS dan analisis lalu lintas yang komprehensif

### 5. Logging & Pemantauan Komprehensif
- **Logging Audit Terstruktur**: Terapkan log terperinci yang dapat dicari untuk semua operasi MCP, eksekusi alat, dan kejadian keamanan
- **Pemantauan Keamanan Waktu Nyata**: Terapkan sistem SIEM dengan deteksi anomali bertenaga AI untuk beban kerja MCP
- **Logging Sesuai Privasi**: Catat kejadian keamanan sambil menghormati persyaratan dan regulasi privasi data
- **Integrasi Respons Insiden**: Hubungkan sistem logging ke alur kerja respons insiden otomatis

### 6. Praktik Penyimpanan Aman yang Ditingkatkan
- **Hardware Security Modules**: Gunakan penyimpanan kunci berbasis HSM (Azure Key Vault, AWS CloudHSM) untuk operasi kriptografi penting
- **Manajemen Kunci Enkripsi**: Terapkan rotasi kunci, segregasi, dan kontrol akses yang tepat untuk kunci enkripsi
- **Manajemen Rahasia**: Simpan semua API key, token, dan kredensial dalam sistem manajemen rahasia khusus
- **Klasifikasi Data**: Klasifikasikan data berdasarkan tingkat sensitivitas dan terapkan langkah perlindungan yang sesuai

### 7. Manajemen Token Lanjutan
- **Pencegahan Token Passthrough**: Larang secara tegas pola token passthrough yang melewati kontrol keamanan
- **Validasi Audiens**: Selalu verifikasi klaim audiens token cocok dengan identitas server MCP yang dituju
- **Otorisasi Berbasis Klaim**: Terapkan otorisasi terperinci berdasarkan klaim token dan atribut pengguna
- **Token Binding**: Validasi bahwa token menargetkan sumber daya MCP yang dimaksud dan
	ikat handle status aplikasi di sisi server ke prinsipal yang terautentikasi

### 8. Status Aplikasi yang Aman

- **Handle Status Kriptografi**: Hasilkan handle buram, non-deterministik
	untuk status yang melintasi permintaan
- **Binding Spesifik Pengguna**: Ikat setiap handle di sisi server ke
	prinsipal yang terautentikasi; jangan percaya ID pengguna yang diberikan oleh klien
- **Kontrol Siklus Hidup**: Kedaluwarsakan dan cabut handle, serta definisikan bagaimana pemanggil
	memulihkan dari status usang
- **Otorisasi Per Permintaan**: Periksa ulang otorisasi kapan pun sebuah handle
	disajikan; handle adalah nama, bukan kredensial

### 9. Kontrol Keamanan Khusus AI
- **Pertahanan Injeksi Prompt**: Terapkan Microsoft Prompt Shields dengan teknik sorotan, pembatas, dan datamarking
- **Pencegahan Keracunan Alat**: Validasi metadata alat, pantau perubahan dinamis, dan verifikasi integritas alat
- **Validasi Keluaran Model**: Pindai keluaran model untuk potensi kebocoran data, konten berbahaya, atau pelanggaran kebijakan keamanan
- **Perlindungan Jendela Konteks**: Terapkan kontrol untuk mencegah keracunan jendela konteks dan serangan manipulasi

### 10. Keamanan Eksekusi Alat
- **Sandboxing Eksekusi**: Jalankan eksekusi alat dalam lingkungan terisolasi berbasis kontainer dengan batas sumber daya
- **Isolasi Sistem Berkas**: Kanonisasi jalur dan selesaikan symlink sebelum menerapkan
  direktori yang diizinkan; parameter jalur atau URI sumber daya bukanlah otorisasi
- **Pemisahan Hak Istimewa**: Jalankan alat dengan hak istimewa minimum yang diperlukan dan akun layanan terpisah
- **Isolasi Jaringan**: Terapkan segmentasi jaringan untuk lingkungan eksekusi alat
- **Pemantauan Eksekusi**: Pantau eksekusi alat untuk mendeteksi perilaku anomali, penggunaan sumber daya, dan pelanggaran keamanan

### 11. Validasi Keamanan Berkelanjutan
- **Pengujian Keamanan Otomatis**: Integrasikan pengujian keamanan ke dalam pipeline CI/CD dengan alat seperti GitHub Advanced Security
- **Manajemen Kerentanan**: Pindai secara rutin semua dependensi, termasuk model AI dan layanan eksternal
- **Pengujian Penetrasi**: Lakukan penilaian keamanan rutin yang secara khusus menargetkan implementasi MCP
- **Review Kode Keamanan**: Terapkan review keamanan wajib untuk semua perubahan kode terkait MCP

### 12. Keamanan Rantai Pasokan untuk AI
- **Verifikasi Komponen**: Verifikasi asal-usul, integritas, dan keamanan semua komponen AI (model, embedding, API)
- **Manajemen Dependensi**: Pertahankan inventaris terkini dari semua dependensi perangkat lunak dan AI dengan pelacakan kerentanan
- **Repositori Terpercaya**: Gunakan sumber yang terverifikasi dan terpercaya untuk semua model AI, pustaka, dan alat
- **Pemantauan Rantai Pasokan**: Pantau secara terus menerus kompromi pada penyedia layanan AI dan repositori model

## Pola Keamanan Lanjutan

### Catatan lama

[Roots, Sampling, Logging, dan DCR sudah deprecated, bukan dihapus](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Utamakan argumen eksplisit, API penyedia LLM langsung, stderr/OpenTelemetry,
dan CIMD atau praregistrasi. Pencatatan protokol yang dipertahankan menggunakan per permintaan
`_meta["io.modelcontextprotocol/logLevel"]`, bukan `logging/setLevel`.

### Arsitektur Zero Trust untuk MCP
- **Jangan Pernah Percaya, Selalu Verifikasi**: Terapkan verifikasi berkelanjutan untuk semua peserta MCP
- **Mikro-segmentasi**: Isolasi komponen MCP dengan kendali jaringan dan identitas yang terperinci
- **Akses Bersyarat**: Terapkan kontrol akses berbasis risiko yang beradaptasi dengan konteks dan perilaku
- **Penilaian Risiko Berkelanjutan**: Evaluasi secara dinamis postur keamanan berdasarkan indikator ancaman saat ini

### Implementasi AI yang Melindungi Privasi
- **Minimisasi Data**: Hanya paparkan data yang paling diperlukan untuk setiap operasi MCP
- **Privasi Diferensial**: Terapkan teknik pelestarian privasi untuk pemrosesan data sensitif
- **Enkripsi Homomorfik**: Gunakan teknik enkripsi canggih untuk perhitungan aman pada data terenkripsi
- **Pembelajaran Federasi**: Terapkan pendekatan pembelajaran terdistribusi yang menjaga lokasi data dan privasi

### Tanggapan Insiden untuk Sistem AI
- **Prosedur Insiden Khusus AI**: Kembangkan prosedur tanggapan insiden yang disesuaikan untuk ancaman spesifik AI dan MCP
- **Tanggapan Otomatis**: Terapkan penahanan dan perbaikan otomatis untuk insiden keamanan AI yang umum  
- **Kemampuan Forensik**: Pertahankan kesiapan forensik untuk kompromi sistem AI dan kebocoran data
- **Prosedur Pemulihan**: Tetapkan prosedur untuk pemulihan dari keracunan model AI, serangan injeksi prompt, dan kompromi layanan

## Sumber Daya & Standar Implementasi

### 🏔️ Pelatihan Keamanan Praktis
- **[Lokakarya MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** - Lokakarya praktis komprehensif untuk mengamankan server MCP di Azure
- **[Panduan Keamanan OWASP MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/)** - Arsitektur referensi dan panduan implementasi OWASP MCP Top 10

### Dokumentasi Resmi MCP
- [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Spesifikasi protokol MCP saat ini
- [Praktik Terbaik Keamanan MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Panduan keamanan resmi
- [Spesifikasi Otorisasi MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - Pola otorisasi HTTP
- [Transport MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Persyaratan transportasi

### Solusi Keamanan Microsoft
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Perlindungan injeksi prompt tingkat lanjut
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Penyaringan konten AI secara komprehensif
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Manajemen identitas dan akses perusahaan
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Manajemen rahasia dan kredensial yang aman
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Pemindaian keamanan rantai pasokan dan kode

### Standar & Kerangka Keamanan
- [Praktik Terbaik Keamanan OAuth 2.1](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Panduan keamanan OAuth saat ini
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Risiko keamanan aplikasi web
- [OWASP Top 10 untuk LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) - Risiko keamanan spesifik AI
- [Kerangka Manajemen Risiko AI NIST](https://www.nist.gov/itl/ai-risk-management-framework) - Manajemen risiko AI secara komprehensif
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Sistem manajemen keamanan informasi

### Panduan & Tutorial Implementasi
- [Azure API Management sebagai Gateway Autentikasi MCP](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Pola autentikasi perusahaan
- [Microsoft Entra ID dengan Server MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Integrasi penyedia identitas
- [Implementasi Penyimpanan Token yang Aman](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Praktik terbaik manajemen token
- [AI Rahasia](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Lindungi data dan model selama digunakan dengan komputasi rahasia

### Sumber Daya Keamanan Lanjutan
- [Siklus Hidup Pengembangan Keamanan Microsoft](https://www.microsoft.com/sdl) - Praktik pengembangan yang aman
- [Panduan Red Team AI](https://learn.microsoft.com/security/ai-red-team/) - Pengujian keamanan khusus AI
- [Pemodelan Ancaman untuk Sistem AI](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Metodologi pemodelan ancaman AI
- [Rekayasa Privasi untuk AI](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Teknik AI yang menjaga privasi

### Kepatuhan & Tata Kelola
- [Kepatuhan GDPR untuk AI](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Kepatuhan privasi dalam sistem AI
- [Kerangka Tata Kelola AI](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Penerapan AI yang bertanggung jawab
- [SOC 2 untuk Layanan AI](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Kontrol keamanan untuk penyedia layanan AI
- [Kepatuhan HIPAA untuk AI](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Persyaratan kepatuhan AI di bidang kesehatan

### DevSecOps & Otomatisasi
- [Pipeline DevSecOps untuk AI](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Pipeline pengembangan AI yang aman
- [Pengujian Keamanan Otomatis](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Validasi keamanan berkelanjutan
- [Keamanan Infrastruktur sebagai Kode](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Penerapan infrastruktur yang aman
- [Keamanan Kontainer untuk AI](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Keamanan kontainerisasi beban kerja AI

### Pemantauan & Tanggapan Insiden  
- [Azure Monitor untuk Beban Kerja AI](https://learn.microsoft.com/azure/azure-monitor/overview) - Solusi pemantauan komprehensif
- [Respons Insiden Keamanan AI](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Prosedur insiden khusus AI
- [SIEM untuk Sistem AI](https://learn.microsoft.com/azure/sentinel/overview) - Manajemen informasi dan peristiwa keamanan
- [Intelijen ancaman Microsoft Sentinel](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Integrasikan umpan intelijen ancaman ke dalam pemantauan keamanan

## 🔄 Peningkatan Berkelanjutan

### Tetap Terkini dengan Standar yang Berkembang
- **Pembaruan Spesifikasi MCP**: Pantau perubahan spesifikasi MCP resmi dan advis keamanan
- **Intelijen Ancaman**: Berlangganan feed ancaman keamanan AI dan basis data kerentanan  
- **Keterlibatan Komunitas**: Ikut serta dalam diskusi komunitas keamanan MCP dan kelompok kerja
- **Penilaian Rutin**: Lakukan penilaian postur keamanan triwulanan dan perbarui praktik sesuai kebutuhan

### Berkontribusi pada Keamanan MCP
- **Riset Keamanan**: Berkontribusi pada riset keamanan MCP dan program pengungkapan kerentanan
- **Berbagi Praktik Terbaik**: Bagikan penerapan keamanan dan pelajaran yang didapat dengan komunitas
- **Pengembangan Standar**: Ikut serta dalam pengembangan spesifikasi MCP dan pembuatan standar keamanan
- **Pengembangan Alat**: Kembangkan dan bagikan alat serta pustaka keamanan untuk ekosistem MCP

---

*Dokumen ini mencerminkan praktik terbaik keamanan MCP per 9 September 2026,
berdasarkan Spesifikasi MCP `2026-07-28`. Praktik keamanan harus secara rutin
ditinjau seiring evolusi protokol dan lanskap ancaman.*

## Intisari

Otorisasi setiap operasi secara independen, perlakukan konten eksternal sebagai tidak tepercaya,
dan lindungi state tanpa bergantung pada kepemilikan handle.

## Selanjutnya

- Sebelumnya: [Pelajaran keamanan](./README.md)
- Berikutnya (opsional): [Praktik Terbaik Keamanan MCP](./mcp-security-best-practices.md)
- Kembali ke: [Ikhtisar Modul Keamanan](./README.md)
- Lanjutkan perjalanan inti: [Autentikasi sederhana](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->