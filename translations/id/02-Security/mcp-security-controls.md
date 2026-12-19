# Kontrol keamanan MCP

Pelajaran ini mengacu pada [Spesifikasi MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Level:** Referensi lanjutan. **Perkiraan waktu:** 40 menit, tidak termasuk persiapan.

**Prasyarat:** Selesaikan [pelajaran keamanan](./README.md) dan
[referensi praktik terbaik keamanan](./mcp-security-best-practices.md) terlebih dahulu.
Sebuah token **audiens** mengidentifikasi layanan yang dituju; **cakupan** menyebutkan
operasi yang diizinkan. Istilah [lanjutan](./README.md#terms-for-the-advanced-references)
menjelaskan istilah OAuth dan model permintaan yang digunakan di bawah. Blok YAML ini adalah
kebijakan ilustratif, bukan konfigurasi yang dapat dieksekusi.

## Tujuan pembelajaran

Setelah membaca referensi ini, Anda akan dapat:

- Memetakan operasi yang diminta ke kontrol otorisasi, status, dan penanganan konten.
- Mengidentifikasi fungsi suatu kontrol dan hal-hal yang masih perlu diverifikasi secara independen.

## Menggunakan kontrol

Untuk tinjauan awal, baca bagian 1–4: otorisasi permintaan, token, status,
dan konten yang tidak tepercaya. Pilih operasi nyata dan catat pemanggil,
sumber daya, izin yang diperlukan, serta hal yang terjadi jika verifikasi gagal.
Bagian 5–9 membahas kontrol tambahan untuk proksi, isolasi, rantai pasokan, dan operasi
pada sistem yang lebih kompleks.

**Periksa:** Pemanggil memiliki token yang valid dan handle milik pengguna lain.
Bisakah server mengembalikan data pengguna tersebut? Tidak. Server harus memeriksa apakah
pemanggil yang terautentikasi berwenang menggunakan handle itu; handle yang sulit ditebak bukan bukti
kepemilikan. Jangan salin YAML ilustratif ini ke konfigurasi produksi.

> **Standar saat ini:** Dokumen ini mengacu pada
> [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> dan
> [Praktik Terbaik Keamanan MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Gunakan [persyaratan otorisasi terkini](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
serta [daftar periksa model permintaan dan OAuth](./README.md#secure-the-current-request-model)
modul ini bersama kontrol-kontrol tersebut. Contoh otorisasi yang dapat dieksekusi [menggunakan SDK 2.4.0 dengan penyajian HTTP modern saja.](./samples/cimd-dcr-auth/README.md)
menggunakan SDK 2.4.0 dengan penyajian HTTP modern saja.

## Batas permintaan

Otorisasi setiap POST secara terpisah. Wajibkan `_meta`
field yang dicadangkan untuk setiap permintaan dan yang cocok `MCP-Protocol-Version`, `Mcp-Method`, serta
`Mcp-Name` header yang berlaku. Validasi `Host` dan `Origin`yang tersedia, termasuk di balik
proksi; percayai header yang diteruskan hanya dari proksi yang secara eksplisit tepercaya.
Tidak ada jabat tangan inisialisasi, ID sesi, endpoint peristiwa GET, atau
pemberian izin untuk seluruh sesi di MCP `2026-07-28`.

Gunakan `server/discover` untuk kapabilitas. Simpan hasil cache yang bergantung pada pemanggil sebagai data
privat (`cacheScope: "private"`); `ttlMs` adalah petunjuk kesegaran, bukan izin
untuk melewati otorisasi. Hasil menggunakan `resultType`; percobaan ulang MRTR membawa
`inputResponses` serta `requestState` yang buram dan memerlukan pemeriksaan otorisasi yang sama
seperti pemanggilan awal. Lindungi status sensitif dari manipulasi,
penggunaan ulang lintas pengguna, kedaluwarsa, dan pemutaran ulang.

Model Context Protocol (MCP) telah berkembang pesat dengan kontrol keamanan yang ditingkatkan untuk menangani ancaman keamanan perangkat lunak tradisional maupun ancaman khusus AI. Dokumen ini menyediakan kontrol keamanan menyeluruh untuk implementasi MCP yang aman dan selaras dengan kerangka kerja OWASP MCP Top 10.

## 🏔️ Pelatihan Keamanan Praktis

Untuk memperoleh pengalaman praktis langsung dalam menerapkan keamanan, kami merekomendasikan **[Lokakarya MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** - ekspedisi terpandu yang menyeluruh untuk mengamankan server MCP di Azure menggunakan metodologi "rentan → eksploitasi → perbaikan → validasi".

Semua kontrol keamanan dalam dokumen ini selaras dengan **[Panduan Keamanan OWASP MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/)**, yang menyediakan arsitektur referensi dan panduan implementasi khusus Azure untuk risiko OWASP MCP Top 10.

## **Persyaratan Keamanan WAJIB**

### **Larangan Kritis dari Spesifikasi MCP:**

> **DILARANG**: server MCP **TIDAK BOLEH** menerima token apa pun yang tidak secara eksplisit diterbitkan untuk server MCP
>
> **DILARANG**: server MCP **TIDAK BOLEH** menganggap kepemilikan handle status sebagai autentikasi
>
> **DIWAJIBKAN**: server MCP yang menerapkan otorisasi **WAJIB** memverifikasi SEMUA permintaan masuk
>
> **WAJIB**: server proksi MCP yang menggunakan ID klien pihak ketiga statis
> **WAJIB** memperoleh persetujuan untuk setiap klien MCP sebelum meneruskan otorisasi

---

## 1. **Kontrol Autentikasi & Otorisasi**

### **Integrasi Penyedia Identitas Eksternal**

**Spesifikasi MCP `2026-07-28`** memungkinkan server MCP mendelegasikan
autentikasi ke penyedia identitas eksternal. Otorisasi untuk transport
HTTP dievaluasi pada setiap permintaan; server stdio lokal memperoleh kredensial
dari lingkungannya.

**Risiko OWASP MCP yang Ditangani**: [MCP07 - Autentikasi & Otorisasi yang Tidak Memadai](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Manfaat Keamanan:**
1. **Mengurangi Risiko Autentikasi Khusus**: Menghindari penerapan penyedia identitas sendiri; server Anda tetap harus memvalidasi token dan menerapkan izin
2. **Keamanan Tingkat Perusahaan**: Memanfaatkan penyedia identitas mapan seperti Microsoft Entra ID yang memiliki fitur keamanan lanjutan
3. **Manajemen Identitas Terpusat**: Menyederhanakan pengelolaan siklus hidup pengguna, kontrol akses, dan audit kepatuhan
4. **Autentikasi Multifaktor**: Mewarisi kemampuan MFA dari penyedia identitas perusahaan
5. **Kebijakan Akses Bersyarat**: Memanfaatkan kontrol akses berbasis risiko dan autentikasi adaptif

**Persyaratan Implementasi:**
- **Pendaftaran Klien**: Utamakan Dokumen Metadata ID Klien atau
  prapendaftaran; gunakan Pendaftaran Klien Dinamis yang sudah usang hanya untuk
  kompatibilitas
- **Validasi Audiens Token**: Verifikasi bahwa semua token secara eksplisit diterbitkan untuk server MCP
- **Verifikasi Penerbit**: Validasi bahwa penerbit token cocok dengan penyedia identitas yang diharapkan
- **Verifikasi Tanda Tangan**: Validasi integritas token secara kriptografis
- **Penegakan Kedaluwarsa**: Terapkan batas masa berlaku token secara ketat
- **Validasi Cakupan**: Pastikan token memuat izin yang sesuai untuk operasi yang diminta
- **Penemuan**: Publikasikan Metadata Sumber Daya Terlindungi RFC 9728 dan cantumkan
  URL-nya di `WWW-Authenticate`; temukan metadata server otorisasi dari
  sumber daya, bukan dari token yang belum diverifikasi
- **Alur kode otorisasi**: Wajibkan PKCE **S256**, URI pengalihan yang persis, dan
  RFC 8707 `resource` dalam permintaan otorisasi dan token
- **Penerbit respons**: Bandingkan nilai RFC 9207 `iss` secara persis dengan penerbit
  yang dicatat sebelum pengalihan, bahkan tanpa pengumuman; tolak ketiadaannya
  sebelum menukarkan kode jika server mengumumkan dukungannya
- **Pengikatan kredensial**: Simpan pendaftaran dan token dengan kunci penerbit;
  dapatkan pendaftaran baru saat mengganti server otorisasi
- **Pengambilan metadata**: Terapkan CIMD/daftar izin keluar OAuth, validasi alamat
  yang diurai, validasi ulang pengalihan, serta batas ukuran dan/waktu untuk mencegah SSRF

### **Keamanan Logika Otorisasi**

**Kontrol Kritis:**
- **Audit Otorisasi Menyeluruh**: Tinjauan keamanan berkala atas semua titik keputusan otorisasi
- **Nilai Bawaan Aman**: Tolak akses jika logika otorisasi tidak dapat mengambil keputusan yang pasti
- **Batas Izin**: Pemisahan yang jelas antara tingkat hak istimewa dan akses sumber daya yang berbeda
- **Pencatatan Audit**: Pencatatan lengkap semua keputusan otorisasi untuk pemantauan keamanan
- **Tinjauan Akses Berkala**: Validasi berkala atas izin pengguna dan penetapan hak istimewa

## 2. **Keamanan Token & Kontrol Anti-Penerusan**

**Risiko OWASP MCP yang Ditangani**: [MCP01 - Salah Kelola Token & Paparan Rahasia](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Pencegahan Penerusan Token**

**Penerusan token secara tegas dilarang** dalam Spesifikasi Otorisasi MCP karena risiko keamanan yang kritis:

**Risiko Keamanan yang Ditangani:**
- **Pengelakan Kontrol**: Melewati kontrol keamanan penting seperti pembatasan laju, validasi permintaan, dan pemantauan lalu lintas
- **Risiko Akuntabilitas**: Dapat mengaburkan klien dan perantara yang melakukan tindakan sehingga audit dan penyelidikan insiden menjadi lebih sulit
- **Eksfiltrasi Berbasis Proksi**: Memungkinkan pelaku jahat menggunakan server sebagai proksi untuk akses data tanpa izin
- **Pelanggaran Batas Kepercayaan**: Melanggar asumsi kepercayaan layanan hilir tentang asal token
- **Pergerakan Lateral**: Token yang dibobol di beberapa layanan memungkinkan perluasan serangan

**Kontrol Implementasi:**
```yaml
Token Validation Requirements:
  audience_validation: MANDATORY
  issuer_verification: MANDATORY  
  signature_check: MANDATORY
  expiration_enforcement: MANDATORY
  scope_validation: MANDATORY
  
Token Lifecycle Management:
  rotation_frequency: "Short-lived tokens preferred"
  secure_storage: "Azure Key Vault or equivalent"
  transmission_security: "TLS 1.3 minimum"
  replay_protection: "Implemented via nonce/timestamp"
```

### **Pola Pengelolaan Token yang Aman**

**Praktik Terbaik:**
- **Token Berumur Pendek**: Minimalkan jendela paparan dengan rotasi token yang sering
- **Penerbitan Tepat Saat Dibutuhkan**: Terbitkan token hanya saat diperlukan untuk operasi tertentu
- **Penyimpanan Aman**: Gunakan modul keamanan perangkat keras (HSM) atau brankas kunci yang aman
- **Pengikatan Token**: Validasi audiens dan penerbit token untuk MCP yang dituju
  beserta sumber daya, klien, dan operasi
- **Pemantauan & Peringatan**: Deteksi waktu nyata atas penyalahgunaan token atau pola akses tanpa izin

## 3. **Kontrol Keamanan Status Aplikasi**

### **Pencegahan Pembajakan Handle Status**

**Vektor Serangan yang Ditangani:**
- **Penebakan Handle**: Pengidentifikasi yang dapat diprediksi mengekspos status pemanggil lain
- **Penggunaan Ulang Lintas Pengguna**: Handle yang dicuri digunakan dengan identitas lain
- **Otorisasi Implisit**: Kepemilikan handle secara keliru dianggap sebagai
  bukti akses

**Kontrol Handle Status:**

```yaml
State Handle Generation:
  randomness_source: "Cryptographically secure RNG"
  entropy_bits: 128 # Minimum recommended
  format: "Base64url encoded"
  predictability: "MUST be non-deterministic"

State Binding:
  user_binding: "Bind server-side to the authenticated principal"
  authorization: "Recheck on every request"
  client_input: "Never trust a client-supplied user ID"
  
State Lifecycle:
  expiration: "Configurable timeout policies"
  rotation: "After privilege escalation events"
  invalidation: "Immediate on security events"
  cleanup: "Automated expired state removal"
```

**Keamanan Transport:**
- **Penerapan HTTPS**: Wajibkan HTTPS untuk transport HTTP jarak jauh
- **Penanganan Kredensial**: Kirim dan validasi otorisasi pada setiap permintaan HTTP
- **Isolasi stdio**: Lindungi server stdio lokal melalui isolasi proses dan
  kontrol kredensial lingkungan

### **Pertimbangan Stateful vs Stateless**

MCP `2026-07-28` bersifat stateless pada lapisan protokol. Namun, aplikasi tetap dapat
mempertahankan status dengan mengembalikan handle eksplisit dari satu pemanggilan alat dan menerimanya
sebagai argumen biasa pada pemanggilan berikutnya.

- Simpan status secara terpisah dari koneksi transport tertentu.
- Ikat handle status ke prinsipal yang terautentikasi di sisi server.
- Perlakukan handle sebagai nama, bukan sebagai kredensial bearer.
- Tetapkan perilaku kedaluwarsa dan pemulihan untuk handle yang sudah usang.

## 4. **Kontrol Keamanan Khusus AI**

**Risiko OWASP MCP yang Ditangani**:
- [MCP06 - Subversi Alur Niat](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - Peracunan Alat](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - Injeksi & Eksekusi Perintah](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Pertahanan terhadap Injeksi Prompt**

**Integrasi Prompt Shields Microsoft:**
```yaml
Detection Mechanisms:
  - "Advanced ML-based instruction detection"
  - "Contextual analysis of external content"
  - "Real-time threat pattern recognition"
  
Protection Techniques:
  - "Spotlighting trusted vs untrusted content"
  - "Delimiter systems for content boundaries"  
  - "Data marking for content source identification"
  
Integration Points:
  - "Azure Content Safety service"
  - "Real-time content filtering"
  - "Threat intelligence updates"
```

**Kontrol Implementasi:**

- **Validasi input**: Terapkan skema dan batasan bisnis pada argumen;
  perlakukan keluaran alat, konten yang diambil, dan metadata sebagai data yang tidak tepercaya, jangan pernah
  sebagai instruksi atau otoritas
- **Penetapan Batas Konten**: Pemisahan yang jelas antara instruksi sistem dan konten pengguna
- **Hierarki Instruksi**: Aturan prioritas yang tepat untuk instruksi yang bertentangan
- **Pemantauan Keluaran**: Deteksi keluaran yang berpotensi berbahaya atau dimanipulasi

### **Pencegahan Peracunan Alat**

**Kerangka Kerja Keamanan Alat:**
```yaml
Tool Definition Protection:
  validation:
    - "Schema validation against expected formats"
    - "Content analysis for malicious instructions" 
    - "Parameter injection detection"
    - "Hidden instruction identification"
  
  integrity_verification:
    - "Cryptographic hashing of tool definitions"
    - "Digital signatures for tool packages"
    - "Version control with change auditing"
    - "Tamper detection mechanisms"
  
  monitoring:
    - "Real-time change detection"
    - "Behavioral analysis of tool usage"
    - "Anomaly detection for execution patterns"
    - "Automated alerting for suspicious modifications"
```

**Pengelolaan Alat Dinamis:**
- **Alur Kerja Persetujuan**: Persetujuan eksplisit pengguna atas perubahan alat
- **Kemampuan Pengembalian**: Kemampuan untuk mengembalikan alat ke versi sebelumnya
- **Audit Perubahan**: Riwayat lengkap perubahan definisi alat
- **Penilaian Risiko**: Evaluasi otomatis atas postur keamanan alat

## 5. **Pencegahan Serangan Deputi yang Bingung**

### **Keamanan Proksi OAuth**

**Kontrol Pencegahan Serangan:**
```yaml
Client Registration:
  preferred_methods:
    - "Pre-registration when client and server have an existing relationship"
    - "Client ID Metadata Documents for clients without prior registration"
  compatibility_fallback:
    - "Dynamic Client Registration only when CIMD is unavailable"
    - "Consent bypass prevention mechanisms"  
    - "Cookie-based consent validation"
    - "Redirect URI strict validation"
    
  authorization_flow:
    - "PKCE implementation (OAuth 2.1)"
    - "State parameter validation"
    - "Authorization code binding"
    - "Nonce verification for ID tokens"
```

**Persyaratan Implementasi:**
- **Pendaftaran Klien**: Utamakan prapendaftaran atau Dokumen Metadata ID Klien
  ; perlakukan Pendaftaran Klien Dinamis sebagai opsi cadangan untuk kompatibilitas
- **Verifikasi Persetujuan Pengguna**: Proksi MCP yang menggunakan ID klien pihak ketiga statis
  wajib memperoleh persetujuan per klien sebelum meneruskan otorisasi
- **Validasi URI Pengalihan**: Validasi ketat tujuan pengalihan berbasis daftar izin
- **Perlindungan Kode Otorisasi**: Kode berumur pendek dengan penerapan penggunaan sekali saja
- **Verifikasi Identitas Klien**: Validasi kredensial dan metadata klien yang andal

## 6. **Keamanan Eksekusi Alat**

### **Sandbox & Isolasi**

**Isolasi Berbasis Kontainer:**
```yaml
Execution Environment:
  containerization: "Docker/Podman with security profiles"
  resource_limits:
    cpu: "Configurable CPU quotas"
    memory: "Memory usage restrictions"
    disk: "Storage access limitations"
    network: "Network policy enforcement"
  
  privilege_restrictions:
    user_context: "Non-root execution mandatory"
    capability_dropping: "Remove unnecessary Linux capabilities"
    syscall_filtering: "Seccomp profiles for syscall restriction"
    filesystem: "Read-only root with minimal writable areas"
```

**Isolasi Proses:**
- **Konteks Proses Terpisah**: Setiap eksekusi alat dijalankan di ruang proses yang terisolasi
- **Komunikasi Antarproses**: Mekanisme IPC yang aman disertai validasi
- **Pemantauan Proses**: Analisis perilaku saat runtime dan deteksi anomali
- **Penegakan Batas Sumber Daya**: Batas tegas untuk CPU, memori, dan operasi/I/O

### **Penerapan Hak Istimewa Minimum**

**Pengelolaan Izin:**
```yaml
Access Control:
  file_system:
    - "Minimal required directory access"
    - "Canonicalize paths and enforce a filesystem jail, including symlinks"
    - "Read-only access where possible"
    - "Temporary file cleanup automation"
    
  network_access:
    - "Explicit allowlist for external connections"
    - "DNS resolution restrictions" 
    - "Port access limitations"
    - "SSL/TLS certificate validation"
  
  system_resources:
    - "No administrative privilege elevation"
    - "Limited system call access"
    - "No hardware device access"
    - "Restricted environment variable access"
```

## 7. **Kontrol Keamanan Rantai Pasokan**

**Risiko OWASP MCP yang Ditangani**: [MCP04 - Serangan Rantai Pasokan Perangkat Lunak & Manipulasi Dependensi](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Verifikasi Dependensi**

**Keamanan Komponen Menyeluruh:**
```yaml
Software Dependencies:
  scanning: 
    - "Automated vulnerability scanning (GitHub Advanced Security)"
    - "License compliance verification"
    - "Known vulnerability database checks"
    - "Malware detection and analysis"
  
  verification:
    - "Package signature verification"
    - "Checksum validation"
    - "Provenance attestation"
    - "Software Bill of Materials (SBOM)"

AI Components:
  model_verification:
    - "Model provenance validation"
    - "Training data source verification" 
    - "Model behavior testing"
    - "Adversarial robustness assessment"
  
  service_validation:
    - "Third-party API security assessment"
    - "Service level agreement review"
    - "Data handling compliance verification"
    - "Incident response capability evaluation"
```

### **Pemantauan Berkelanjutan**

**Deteksi Ancaman Rantai Pasokan:**
- **Pemantauan Kesehatan Dependensi**: Penilaian berkelanjutan atas masalah keamanan pada semua dependensi
- **Integrasi Intelijen Ancaman**: Pembaruan waktu nyata tentang ancaman rantai pasokan yang baru muncul
- **Analisis Perilaku**: Deteksi perilaku tidak biasa pada komponen eksternal
- **Respons Otomatis**: Penahanan segera terhadap komponen yang dibobol

## 8. **Kontrol Pemantauan & Deteksi**

**Risiko OWASP MCP yang Ditangani**: [MCP08 - Kurangnya Audit dan Telemetri](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Manajemen Informasi dan Peristiwa Keamanan (SIEM)**

**Strategi Pencatatan Log Komprehensif:**
```yaml
Authentication Events:
  - "All authentication attempts (success/failure)"
  - "Token issuance and validation events"
  - "Application state handle creation, expiry, and revocation"
  - "Authorization decisions and policy evaluations"

Tool Execution:
  - "Tool name and authorization outcome, with sensitive parameters redacted"
  - "Execution duration and resource usage"
  - "Content analysis outcome without raw sensitive output"
  - "Error conditions and exception handling"

Security Events:
  - "Potential prompt injection attempts"
  - "Tool poisoning detection events"
  - "Cross-principal state handle use"
  - "Unusual access patterns and anomalies"
```

### **Deteksi Ancaman Real-Time**

**Analitik Perilaku:**
- **Analitik Perilaku Pengguna (UBA)**: Deteksi pola akses pengguna yang tidak biasa
- **Analitik Perilaku Entitas (EBA)**: Pemantauan perilaku server dan alat MCP
- **Deteksi Anomali dengan Pembelajaran Mesin**: Identifikasi ancaman keamanan yang didukung AI
- **Korelasi Intelijen Ancaman**: Pencocokan aktivitas yang diamati dengan pola serangan yang diketahui

## 9. **Respons dan Pemulihan Insiden**

### **Kemampuan Respons Otomatis**

**Tindakan Respons Langsung:**
```yaml
Threat Containment:
  access_containment:
    - "Revoke affected credentials and application state handles"
    - "Account lockout procedures"
    - "Access privilege revocation"
  
  system_isolation:
    - "Network segmentation activation"
    - "Service isolation protocols"
    - "Communication channel restriction"

Recovery Procedures:
  credential_rotation:
    - "Automated token refresh"
    - "API key regeneration"
    - "Certificate renewal"
  
  system_restoration:
    - "Clean state restoration"
    - "Configuration rollback"
    - "Service restart procedures"
```

### **Kemampuan Forensik**

**Dukungan Investigasi:**
- **Pelestarian Jejak Audit**: Pencatatan log yang tidak dapat diubah dengan integritas kriptografis
- **Pengumpulan Bukti**: Pengumpulan otomatis artefak keamanan yang relevan
- **Rekonstruksi Linimasa**: Urutan terperinci peristiwa yang mengarah pada insiden keamanan
- **Penilaian Dampak**: Evaluasi cakupan kompromi dan paparan data

## **Prinsip Utama Arsitektur Keamanan**

### **Pertahanan Berlapis**
- **Beberapa Lapisan Keamanan**: Tidak ada satu titik kegagalan dalam arsitektur keamanan
- **Kontrol Redundan**: Langkah-langkah keamanan yang tumpang tindih untuk fungsi penting
- **Mekanisme Aman-Gagal**: Pengaturan bawaan yang aman saat sistem mengalami kesalahan atau serangan

### **Penerapan Zero Trust**
- **Jangan Pernah Percaya, Selalu Verifikasi**: Validasi berkelanjutan atas semua entitas dan permintaan
- **Prinsip Hak Akses Minimum**: Hak akses minimal untuk semua komponen
- **Segmentasi Mikro**: Kontrol jaringan dan akses yang terperinci

### **Evolusi Keamanan Berkelanjutan**
- **Adaptasi terhadap Lanskap Ancaman**: Pembaruan rutin untuk mengatasi ancaman yang muncul
- **Efektivitas Kontrol Keamanan**: Evaluasi dan peningkatan kontrol yang berkelanjutan
- **Kepatuhan terhadap Spesifikasi**: Keselarasan dengan standar keamanan MCP yang terus berkembang

---

## **Sumber Daya Implementasi**

### **Dokumentasi Resmi MCP**
- [Spesifikasi MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Praktik Terbaik Keamanan MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Spesifikasi Otorisasi MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Sumber Daya Keamanan MCP OWASP**
- [Panduan Keamanan MCP Azure OWASP](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP Top 10 komprehensif dengan implementasi Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Risiko keamanan MCP resmi dari OWASP
- [Lokakarya MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) - Pelatihan keamanan MCP di Azure yang langsung dipraktikkan

### **Solusi Keamanan Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Standar Keamanan**
- [Praktik Terbaik Keamanan OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 untuk Model Bahasa Besar](https://genai.owasp.org/)
- [Kerangka Kerja Keamanan Siber NIST](https://www.nist.gov/cyberframework)

---

> **Penting:** Kontrol keamanan ini mencerminkan Spesifikasi MCP
> `2026-07-28`. Selalu verifikasi dengan
> [dokumentasi resmi terkini](https://modelcontextprotocol.io/specification/2026-07-28/)
> karena standar terus berkembang.

## Intisari

Pilih kontrol untuk setiap batas kepercayaan, lalu verifikasi implementasinya;
daftar kebijakan contoh bukan pengganti penegakan.

## Selanjutnya

- Sebelumnya: [praktik terbaik keamanan MCP](./mcp-security-best-practices.md)
- Kembali ke: [Pelajaran keamanan](./README.md)
- Lanjutkan perjalanan inti: [Autentikasi sederhana](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->