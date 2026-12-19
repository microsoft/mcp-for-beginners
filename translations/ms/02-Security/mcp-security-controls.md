# Kawalan keselamatan MCP

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Tahap:** Rujukan lanjutan. **Anggaran masa:** 40 minit, tidak termasuk persediaan.

**Prasyarat:** Selesaikan [pelajaran keselamatan](./README.md) dan
[rujukan amalan terbaik keselamatan](./mcp-security-best-practices.md) terlebih dahulu.
Khalayak **token** mengenal pasti perkhidmatan yang dimaksudkan; **skop** menamakan
operasi yang dibenarkan. Istilah [lanjutan](./README.md#terms-for-the-advanced-references)
mentakrifkan istilah OAuth dan model permintaan yang digunakan di bawah. Blok YAML ialah
dasar ilustrasi, bukan konfigurasi boleh laksana.

## Objektif pembelajaran

Selepas membaca rujukan ini, anda akan dapat:

- Memetakan operasi yang diminta kepada kawalan kebenaran, keadaan dan pengendalian kandungan.
- Mengenal pasti fungsi sesuatu kawalan dan perkara yang masih perlu disahkan secara berasingan.

## Menggunakan kawalan

Untuk semakan pertama, baca bahagian 1–4: kebenaran permintaan, token, keadaan
dan kandungan tidak dipercayai. Pilih operasi sebenar dan catat pemanggil,
sumber, kebenaran yang diperlukan dan tindakan apabila pengesahan gagal.
Bahagian 5–9 merangkumi kawalan proksi, pengasingan, rantaian bekalan dan operasi tambahan
untuk sistem yang lebih kompleks.

**Semakan:** Pemanggil mempunyai token yang sah dan pemegang data milik pengguna lain.
Bolehkah pelayan memulangkan data pengguna itu? Tidak. Pelayan mesti menyemak sama ada
pemanggil yang disahkan dibenarkan menggunakan pemegang data itu; pemegang data yang sukar diteka bukan bukti
pemilikan. Jangan salin YAML ilustrasi ke dalam konfigurasi pengeluaran.

> **Piawaian semasa:** Dokumen ini mencerminkan
> [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> dan
> [Amalan Terbaik Keselamatan MCP rasmi](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Gunakan [keperluan kebenaran semasa](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
serta [senarai semak model permintaan dan OAuth modul](./README.md#secure-the-current-request-model)
bersama kawalan ini. Contoh kebenaran boleh laksana [ini](./samples/cimd-dcr-auth/README.md)
menggunakan SDK 2.4.0 dengan penyajian HTTP moden sahaja.

## Sempadan permintaan

Berikan kebenaran bagi setiap POST secara berasingan. Wajibkan medan `_meta`
setiap permintaan yang dikhaskan dan `MCP-Protocol-Version`, `Mcp-Method`yang sepadan, serta
`Mcp-Name` pengepala yang berkenaan. Sahkan `Host` dan `Origin`yang wujud, termasuk di belakang proksi
; percayai pengepala yang dimajukan hanya daripada proksi yang dipercayai secara jelas.
Tiada jabat tangan pemulaan, ID sesi, titik akhir peristiwa GET atau
pemberian kebenaran seluruh sesi dalam MCP `2026-07-28`.

Gunakan `server/discover` untuk keupayaan. Pastikan hasil cache yang bergantung pada pemanggil kekal
peribadi (`cacheScope: "private"`); `ttlMs` ialah petunjuk kesegaran, bukannya kebenaran
untuk memintas kebenaran. Hasil menggunakan `resultType`; percubaan semula MRTR membawa
`inputResponses` serta nilai legap `requestState` dan memerlukan pemeriksaan kebenaran yang sama seperti panggilan asal. Lindungi
keadaan sensitif daripada pengubahan,
penggunaan semula merentas pengguna, luput dan main semula.

Protokol Konteks Model (MCP) telah berkembang dengan ketara, dengan kawalan keselamatan dipertingkat yang menangani keselamatan perisian tradisional dan ancaman khusus AI. Dokumen ini menyediakan kawalan keselamatan menyeluruh untuk pelaksanaan MCP yang selamat, selaras dengan rangka kerja OWASP MCP Top 10.

## 🏔️ Latihan Keselamatan Praktikal

Untuk pengalaman praktikal melaksanakan keselamatan secara langsung, kami mengesyorkan **[Bengkel Sidang Kemuncak Keselamatan MCP (Sherpa)](https://azure-samples.github.io/sherpa/)** - ekspedisi berpandu menyeluruh untuk mengamankan pelayan MCP di Azure menggunakan metodologi "terdedah → eksploitasi → pembaikan → pengesahan".

Semua kawalan keselamatan dalam dokumen ini selaras dengan **[Panduan Keselamatan Azure OWASP MCP](https://microsoft.github.io/mcp-azure-security-guide/)**, yang menyediakan seni bina rujukan dan panduan pelaksanaan khusus Azure untuk risiko OWASP MCP Top 10.

## **Keperluan Keselamatan WAJIB**

### **Larangan Kritikal daripada Spesifikasi MCP:**

> **DILARANG**: Pelayan MCP **TIDAK BOLEH** menerima sebarang token yang tidak dikeluarkan secara jelas untuk pelayan MCP
>
> **DILARANG**: Pelayan MCP **TIDAK BOLEH** menganggap pemilikan pemegang keadaan sebagai pengesahan
>
> **DIWAJIBKAN**: Pelayan MCP yang melaksanakan kebenaran **MESTI** mengesahkan SEMUA permintaan masuk
>
> **WAJIB**: Pelayan proksi MCP yang menggunakan ID klien pihak ketiga statik
> **MESTI** mendapatkan persetujuan bagi setiap klien MCP sebelum memajukan kebenaran

---

## 1. **Kawalan Pengesahan & Kebenaran**

### **Penyepaduan Pembekal Identiti Luaran**

**Spesifikasi MCP `2026-07-28`** membolehkan pelayan MCP mewakilkan
pengesahan kepada pembekal identiti luaran. Kebenaran bagi pengangkutan
HTTP dinilai bagi setiap permintaan; pelayan stdio setempat mendapatkan kelayakan
daripada persekitarannya.

**Risiko OWASP MCP yang Ditangani**: [MCP07 - Pengesahan & Kebenaran Tidak Mencukupi](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Manfaat Keselamatan:**
1. **Mengurangkan Risiko Pengesahan Tersuai**: Mengelakkan pelaksanaan pembekal identiti sendiri; pelayan anda masih mesti mengesahkan token dan menguatkuasakan kebenaran
2. **Keselamatan Gred Perusahaan**: Memanfaatkan pembekal identiti yang mantap seperti Microsoft Entra ID dengan ciri keselamatan lanjutan
3. **Pengurusan Identiti Berpusat**: Memudahkan pengurusan kitar hayat pengguna, kawalan akses dan pengauditan pematuhan
4. **Pengesahan Berbilang Faktor**: Mewarisi keupayaan MFA daripada pembekal identiti perusahaan
5. **Dasar Akses Bersyarat**: Memanfaatkan kawalan akses berasaskan risiko dan pengesahan adaptif

**Keperluan Pelaksanaan:**
- **Pendaftaran Klien**: Utamakan Dokumen Metadata ID Klien atau
  prapendaftaran; gunakan Pendaftaran Klien Dinamik yang telah ditamatkan hanya untuk
  keserasian
- **Pengesahan Khalayak Token**: Sahkan bahawa semua token dikeluarkan secara jelas untuk pelayan MCP
- **Pengesahan Penerbit**: Sahkan penerbit token sepadan dengan pembekal identiti yang dijangka
- **Pengesahan Tandatangan**: Pengesahan kriptografi terhadap integriti token
- **Penguatkuasaan Luput**: Penguatkuasaan ketat had jangka hayat token
- **Pengesahan Skop**: Pastikan token mengandungi kebenaran yang sesuai untuk operasi yang diminta
- **Penemuan**: Terbitkan Metadata Sumber Dilindungi RFC 9728 dan iklankan
  URL-nya dalam `WWW-Authenticate`; temui metadata pelayan kebenaran daripada
  sumber, bukan daripada token yang belum disahkan
- **Aliran kod kebenaran**: Wajibkan PKCE **S256**, URI ubah hala yang tepat dan
  RFC 8707 `resource` dalam permintaan kebenaran dan token
- **Penerbit respons**: Bandingkan RFC 9207 `iss` yang wujud dengan tepat kepada penerbit
  yang direkodkan sebelum ubah hala, walaupun tanpa pengiklanan; tolak ketiadaannya
  apabila pelayan mengiklankan sokongan, sebelum menukar kod
- **Pengikatan kelayakan**: Simpan pendaftaran dan token berdasarkan penerbit;
  dapatkan pendaftaran baharu apabila menukar pelayan kebenaran
- **Pengambilan metadata**: Kuatkuasakan CIMD/senarai izin keluar OAuth, pengesahan alamat yang diselesaikan
  pengesahan semula ubah hala dan had saiz/serta masa untuk mencegah SSRF

### **Keselamatan Logik Kebenaran**

**Kawalan Kritikal:**
- **Audit Kebenaran Menyeluruh**: Semakan keselamatan berkala bagi semua titik keputusan kebenaran
- **Lalai Selamat Gagal**: Tolak akses apabila logik kebenaran tidak dapat membuat keputusan muktamad
- **Sempadan Kebenaran**: Pemisahan yang jelas antara tahap keistimewaan dan akses sumber yang berbeza
- **Pengelogan Audit**: Pengelogan lengkap semua keputusan kebenaran untuk pemantauan keselamatan
- **Semakan Akses Berkala**: Pengesahan berkala terhadap kebenaran pengguna dan pemberian keistimewaan

## 2. **Keselamatan Token & Kawalan Anti-Passthrough**

**Risiko OWASP MCP yang Ditangani**: [MCP01 - Salah Urus Token & Pendedahan Rahsia](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Pencegahan Passthrough Token**

**Passthrough token dilarang secara jelas** dalam Spesifikasi Kebenaran MCP kerana risiko keselamatan kritikal:

**Risiko Keselamatan yang Ditangani:**
- **Pemintasan Kawalan**: Memintas kawalan keselamatan penting seperti pengehadan kadar, pengesahan permintaan dan pemantauan trafik
- **Risiko Kebertanggungjawaban**: Boleh mengaburkan klien dan perantara yang melakukan tindakan, lalu menyukarkan audit dan penyiasatan insiden
- **Pengekstrakan Data Berasaskan Proksi**: Membolehkan pelaku berniat jahat menggunakan pelayan sebagai proksi untuk akses data tanpa kebenaran
- **Pelanggaran Sempadan Kepercayaan**: Melanggar andaian kepercayaan perkhidmatan hiliran tentang asal token
- **Pergerakan Lateral**: Token yang dikompromi merentas berbilang perkhidmatan membolehkan peluasan serangan yang lebih luas

**Kawalan Pelaksanaan:**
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

### **Corak Pengurusan Token Selamat**

**Amalan Terbaik:**
- **Token Jangka Pendek**: Minimumkan tempoh pendedahan dengan penggiliran token yang kerap
- **Pengeluaran Tepat pada Masanya**: Keluarkan token hanya apabila diperlukan untuk operasi tertentu
- **Storan Selamat**: Gunakan modul keselamatan perkakasan (HSM) atau peti besi kunci yang selamat
- **Pengikatan Token**: Sahkan khalayak dan penerbit token untuk MCP yang dimaksudkan
  sumber, klien dan operasi
- **Pemantauan & Amaran**: Pengesanan masa nyata bagi penyalahgunaan token atau corak akses tanpa kebenaran

## 3. **Kawalan Keselamatan Keadaan Aplikasi**

### **Pencegahan Rampasan Pemegang Keadaan**

**Vektor Serangan yang Ditangani:**
- **Teka Pemegang**: Pengecam yang boleh diramal mendedahkan keadaan pemanggil lain
- **Penggunaan Semula Merentas Pengguna**: Pemegang yang dicuri digunakan dengan identiti lain
- **Kebenaran Tersirat**: Pemilikan pemegang tersilap dianggap sebagai
  bukti akses

**Kawalan Pemegang Keadaan:**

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

**Keselamatan Pengangkutan:**
- **Penguatkuasaan HTTPS**: Wajibkan HTTPS untuk pengangkutan HTTP jauh
- **Pengendalian Kelayakan**: Hantar dan sahkan kebenaran pada setiap permintaan HTTP
- **Pengasingan stdio**: Lindungi pelayan stdio setempat melalui pengasingan proses dan
  kawalan kelayakan persekitaran

### **Pertimbangan Berkeadaan berbanding Tanpa Keadaan**

MCP `2026-07-28` tidak berkeadaan pada lapisan protokol. Aplikasi masih boleh
mengekalkan keadaan dengan memulangkan pemegang eksplisit daripada satu panggilan alat dan menerimanya
sebagai argumen biasa pada panggilan seterusnya.

- Simpan keadaan secara berasingan daripada mana-mana sambungan pengangkutan.
- Ikat pemegang keadaan kepada prinsipal yang disahkan di bahagian pelayan.
- Anggap pemegang sebagai nama, bukan sebagai kelayakan pembawa.
- Takrifkan tingkah laku luput dan pemulihan bagi pemegang yang usang.

## 4. **Kawalan Keselamatan Khusus AI**

**Risiko OWASP MCP yang Ditangani**:
- [MCP06 - Penyelewengan Aliran Niat](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - Keracunan Alat](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - Suntikan & Pelaksanaan Perintah](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Pertahanan Suntikan Prompt**

**Penyepaduan Microsoft Prompt Shields:**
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

**Kawalan Pelaksanaan:**

- **Pengesahan input**: Kuatkuasakan skema dan kekangan perniagaan pada argumen;
  anggap output alat, kandungan yang diperoleh dan metadata sebagai data tidak dipercayai, bukan
  sebagai arahan atau kuasa
- **Takrifan Sempadan Kandungan**: Pemisahan yang jelas antara arahan sistem dan kandungan pengguna
- **Hierarki Arahan**: Peraturan keutamaan yang betul bagi arahan yang bercanggah
- **Pemantauan Output**: Pengesanan output yang mungkin berbahaya atau dimanipulasi

### **Pencegahan Keracunan Alat**

**Rangka Kerja Keselamatan Alat:**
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

**Pengurusan Alat Dinamik:**
- **Aliran Kerja Kelulusan**: Persetujuan pengguna yang jelas untuk pengubahsuaian alat
- **Keupayaan Undur Kembali**: Keupayaan untuk kembali kepada versi alat terdahulu
- **Pengauditan Perubahan**: Sejarah lengkap pengubahsuaian takrifan alat
- **Penilaian Risiko**: Penilaian automatik terhadap tahap keselamatan alat

## 5. **Pencegahan Serangan Timbalan yang Keliru**

### **Keselamatan Proksi OAuth**

**Kawalan Pencegahan Serangan:**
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

**Keperluan Pelaksanaan:**
- **Pendaftaran Klien**: Utamakan prapendaftaran atau Metadata ID Klien
  ; anggap Pendaftaran Klien Dinamik sebagai pilihan sandaran untuk keserasian
- **Pengesahan Persetujuan Pengguna**: Proksi MCP yang menggunakan klien pihak ketiga statik
  ID mesti mendapatkan persetujuan bagi setiap klien sebelum memajukan kebenaran
- **Pengesahan URI Ubah Hala**: Pengesahan ketat destinasi ubah hala berasaskan senarai izin
- **Perlindungan Kod Kebenaran**: Kod jangka pendek dengan penguatkuasaan penggunaan sekali sahaja
- **Pengesahan Identiti Klien**: Pengesahan kukuh terhadap kelayakan dan metadata klien

## 6. **Keselamatan Pelaksanaan Alat**

### **Kotak Pasir & Pengasingan**

**Pengasingan Berasaskan Kontena:**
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

**Pengasingan Proses:**
- **Konteks Proses Berasingan**: Setiap pelaksanaan alat dalam ruang proses terpencil
- **Komunikasi Antara Proses**: Mekanisme IPC yang selamat dengan pengesahan
- **Pemantauan Proses**: Analisis tingkah laku masa jalan dan pengesanan anomali
- **Penguatkuasaan Sumber**: Had tegas bagi CPU, memori dan operasi/I/O

### **Pelaksanaan Keistimewaan Minimum**

**Pengurusan Kebenaran:**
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

## 7. **Kawalan Keselamatan Rantaian Bekalan**

**Risiko OWASP MCP yang Ditangani**: [MCP04 - Serangan Rantaian Bekalan Perisian & Pengusikan Kebergantungan](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Pengesahan Kebergantungan**

**Keselamatan Komponen Menyeluruh:**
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

### **Pemantauan Berterusan**

**Pengesanan Ancaman Rantaian Bekalan:**
- **Pemantauan Kesihatan Kebergantungan**: Penilaian berterusan terhadap semua kebergantungan untuk mengenal pasti isu keselamatan
- **Penyepaduan Risikan Ancaman**: Kemas kini masa nyata tentang ancaman rantaian bekalan yang muncul
- **Analisis Tingkah Laku**: Pengesanan tingkah laku luar biasa dalam komponen luaran
- **Respons Automatik**: Pembendungan segera komponen yang dikompromi

## 8. **Kawalan Pemantauan & Pengesanan**

**Risiko OWASP MCP yang Ditangani**: [MCP08 - Kekurangan Audit dan Telemetri](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Pengurusan Maklumat dan Peristiwa Keselamatan (SIEM)**

**Strategi Pengelogan Menyeluruh:**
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

### **Pengesanan Ancaman Masa Nyata**

**Analisis Tingkah Laku:**
- **Analisis Tingkah Laku Pengguna (UBA)**: Pengesanan corak akses pengguna yang luar biasa
- **Analisis Tingkah Laku Entiti (EBA)**: Pemantauan tingkah laku pelayan dan alat MCP
- **Pengesanan Anomali Pembelajaran Mesin**: Pengenalpastian ancaman keselamatan berasaskan AI
- **Korelasi Risikan Ancaman**: Pemadanan aktiviti yang diperhatikan dengan corak serangan yang diketahui

## 9. **Respons dan Pemulihan Insiden**

### **Keupayaan Respons Automatik**

**Tindakan Respons Segera:**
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

### **Keupayaan Forensik**

**Sokongan Penyiasatan:**
- **Pengekalan Jejak Audit**: Pengelogan tidak boleh ubah dengan integriti kriptografi
- **Pengumpulan Bukti**: Pengumpulan automatik artifak keselamatan yang berkaitan
- **Pembinaan Semula Garis Masa**: Urutan peristiwa terperinci yang membawa kepada insiden keselamatan
- **Penilaian Impak**: Penilaian skop pencerobohan dan pendedahan data

## **Prinsip Utama Seni Bina Keselamatan**

### **Pertahanan Berlapis**
- **Berbilang Lapisan Keselamatan**: Tiada satu titik kegagalan dalam seni bina keselamatan
- **Kawalan Berlebihan**: Langkah keselamatan bertindih untuk fungsi kritikal
- **Mekanisme Gagal Selamat**: Lalai yang selamat apabila sistem menghadapi ralat atau serangan

### **Pelaksanaan Zero Trust**
- **Jangan Percaya, Sentiasa Sahkan**: Pengesahan berterusan bagi semua entiti dan permintaan
- **Prinsip Keistimewaan Minimum**: Hak akses minimum untuk semua komponen
- **Pembahagian Mikro**: Kawalan rangkaian dan akses yang terperinci

### **Evolusi Keselamatan Berterusan**
- **Penyesuaian terhadap Landskap Ancaman**: Kemas kini berkala untuk menangani ancaman baharu
- **Keberkesanan Kawalan Keselamatan**: Penilaian dan penambahbaikan kawalan secara berterusan
- **Pematuhan Spesifikasi**: Penjajaran dengan piawaian keselamatan MCP yang sentiasa berkembang

---

## **Sumber Pelaksanaan**

### **Dokumentasi Rasmi MCP**
- [Spesifikasi MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Amalan Terbaik Keselamatan MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Spesifikasi Kebenaran MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Sumber Keselamatan MCP OWASP**
- [Panduan Keselamatan MCP Azure OWASP](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP Top 10 yang menyeluruh dengan pelaksanaan Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Risiko keselamatan MCP rasmi OWASP
- [Bengkel Sidang Kemuncak Keselamatan MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - Latihan keselamatan amali untuk MCP pada Azure

### **Penyelesaian Keselamatan Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Piawaian Keselamatan**
- [Amalan Terbaik Keselamatan OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 untuk Model Bahasa Besar](https://genai.owasp.org/)
- [Rangka Kerja Keselamatan Siber NIST](https://www.nist.gov/cyberframework)

---

> **Penting:** Kawalan keselamatan ini mencerminkan Spesifikasi MCP
> `2026-07-28`. Sentiasa sahkan berdasarkan
> [dokumentasi rasmi terkini](https://modelcontextprotocol.io/specification/2026-07-28/)
> kerana piawaian terus berkembang.

## Inti pati

Pilih kawalan untuk setiap sempadan kepercayaan, kemudian sahkan pelaksanaannya;
senarai dasar contoh bukan pengganti penguatkuasaan.

## Langkah Seterusnya

- Sebelumnya: [amalan terbaik keselamatan MCP](./mcp-security-best-practices.md)
- Kembali ke: [Pelajaran keselamatan](./README.md)
- Teruskan perjalanan teras: [Pengesahan ringkas](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->