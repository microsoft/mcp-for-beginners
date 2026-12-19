# Rujukan pantas keselamatan MCP

Pelajaran ini ditujukan kepada [Spesifikasi MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Tahap:** Rujukan peringkat pertengahan. **Anggaran masa:** 30 minit, tidak termasuk
persediaan.

**Prasyarat:** Selesaikan [pelajaran keselamatan](./README.md) terlebih dahulu. Medan
token **audience** mengenal pasti perkhidmatan yang ditujukan kepadanya; **skop**
menamakan operasi yang dibenarkan. Lihat [istilah lanjutan](./README.md#terms-for-the-advanced-references)
untuk terminologi OAuth dan permintaan.

## Objektif pembelajaran

Selepas membaca rujukan ini, anda akan dapat:

- Kenal pasti semakan pengesahan, pemberian kuasa dan pengendalian input untuk alat.
- Terangkan sebab pemegang keadaan atau penapis kandungan tidak memberikan kebenaran.

## Cara menggunakan rujukan ini

Untuk semakan awal, tumpukan pada kawalan wajib, pengesahan input,
pengesahan identiti dan keadaan aplikasi. Bahagian selebihnya ialah pilihan
idea untuk penggunaan yang lebih kompleks, bukannya senarai produk yang mesti anda pasang.
Sebagai contoh, jika alat membaca fail, semak bahawa pemanggil dibenarkan membaca fail itu
dan bahawa laluan yang diselesaikan kekal dalam direktori yang dibenarkan.

**Semakan:** Adakah pemegang fail yang tidak dapat diramal mencukupi untuk membenarkan pembacaan?
Tidak. Sahkan pemanggil dan akses mereka kepada fail tertentu itu pada setiap permintaan.
Gunakan [rujukan kawalan](./mcp-security-controls.md) untuk semakan yang lebih mendalam.

Panduan komprehensif ini menggariskan amalan terbaik keselamatan penting untuk
melaksanakan sistem Protokol Konteks Model (MCP) berdasarkan
**Spesifikasi MCP 2026-07-28** dan piawaian industri semasa. Amalan ini
menangani kedua-dua keprihatinan keselamatan tradisional dan ancaman khusus AI
yang unik kepada pelaksanaan MCP.

Gunakan [MCP `2026-07-28` spesifikasi](https://modelcontextprotocol.io/specification/2026-07-28/),
[keperluan kebenaran](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
dan [panduan keselamatan rasmi](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
sebagai sumber keperluan protokol.

## Model permintaan semasa

Hantar versi protokol yang dikhaskan, identiti klien dan keupayaan dalam
`_meta` pada setiap permintaan. HTTP juga memerlukan `MCP-Protocol-Version`,
`Mcp-Method`, dan `Mcp-Name` untuk operasi bernama. Gunakan `server/discover`;
tiada jabat tangan atau sesi protokol. Sahkan Host dan Origin sebelum
penghantaran. Gunakan `resultType` dan petunjuk cache peribadi untuk data yang bergantung pada pemanggil.

Gunakan MRTR untuk input tambahan, beri kebenaran semula bagi setiap percubaan semula, dan ikat yang dilindungi
`requestState` kepada prinsipal, operasi dan tempoh luputnya. Anggap output alat dan
teks sumber sebagai data yang tidak dipercayai. Gunakan argumen eksplisit dan pemegang
yang terikat pada prinsipal, bukan sambungan, untuk keadaan aplikasi. Lihat
[senarai semak model permintaan lengkap](./README.md#secure-the-current-request-model)
dan [contoh kebenaran](./samples/cimd-dcr-auth/README.md).

## Keperluan Keselamatan Kritikal

### Kawalan Keselamatan Wajib (Keperluan MESTI)

1. **Pengesahan Token**: pelayan MCP **TIDAK BOLEH** menerima sebarang token yang tidak dikeluarkan secara jelas khusus untuk pelayan MCP itu sendiri
2. **Pengesahan Kebenaran**: pelayan MCP yang melaksanakan kebenaran **MESTI** mengesahkan SEMUA permintaan masuk
3. **Persetujuan Pengguna**: pelayan proksi MCP yang menggunakan ID klien pihak ketiga statik **MESTI** mendapatkan persetujuan yang jelas bagi setiap klien MCP sebelum memajukan aliran kebenaran
4. **Keselamatan Pengendali Keadaan**: pelayan MCP **TIDAK BOLEH** menganggap pemilikan suatu
	pengendali keadaan aplikasi sebagai pengesahan dan **MESTI** mengesahkan setiap
	permintaan yang menggunakannya

## Amalan Keselamatan Teras

### 1. Pengesahan & Penyucian Input
- **Pengesahan Input**: Sahkan argumen alat berdasarkan skema dan peraturan perniagaan. Anggap kandungan yang diperoleh sebagai tidak dipercayai; pengesahan sahaja tidak dapat mencegah setiap suntikan prompt.
- **Penguatkuasaan Skema Parameter**: Laksanakan pengesahan skema JSON yang ketat untuk semua parameter alat dan input API
- **Penapisan Kandungan**: Gunakan alat pengesanan seperti Microsoft Prompt Shields dan Azure Content Safety apabila sesuai; keputusan lulus tidak menjamin kandungan selamat
- **Pembersihan Output**: Sahkan dan bersihkan semua output model sebelum menyampaikannya kepada pengguna atau sistem hiliran

### 2. Kecemerlangan Pengesahan & Kebenaran  
- **Penyedia Identiti Luaran**: Serahkan pengesahan kepada penyedia identiti yang mantap (Microsoft Entra ID, penyedia OAuth 2.1) dan bukannya melaksanakan pengesahan tersuai
- **Pendaftaran Klien**: Utamakan Dokumen Metadata ID Klien atau prapendaftaran; gunakan Pendaftaran Klien Dinamik yang telah ditamatkan hanya untuk keserasian
- **Penemuan OAuth**: Terbitkan metadata sumber RFC 9728 dan satu
  `resource_metadata` cabaran. Sertakan RFC 8707 `resource` dalam kedua-dua
  permintaan kebenaran dan token
- **PKCE dan pengesahan respons**: Gunakan S256. Sahkan RFC 9207 yang hadir `iss`
  melalui perbandingan tepat sebelum pertukaran token, walaupun tanpa pengiklanan;
  tolak nilai yang tiada `iss` apabila sokongan telah diiklankan
- **Kredensial berkunci penerbit**: Ikat pendaftaran dan token pada penerbit;
  daftar semula apabila menukar pelayan kebenaran
- **Pengambilan metadata**: Gunakan identiti CIMD/pengesahan ubah hala dan SSRF
  kawalan untuk alamat yang diselesaikan, ubah hala, perubahan DNS, saiz dan tamat masa
- **Kebenaran Terperinci**: Laksanakan kebenaran terperinci yang khusus bagi setiap alat mengikut prinsip keistimewaan minimum
- **Pengurusan Kitar Hayat Token**: Gunakan token akses berjangka pendek dengan penggiliran selamat dan pengesahan khalayak yang betul
- **Pengesahan berbilang faktor**: Wajibkan MFA untuk akses pentadbiran manusia; gunakan kredensial bukan interaktif yang sesuai untuk beban kerja perkhidmatan

### 3. Protokol Komunikasi Selamat
- **Keselamatan Lapisan Pengangkutan**: Gunakan HTTPS dengan pengesahan sijil yang betul
	untuk komunikasi HTTP jauh MCP; gunakan pengasingan proses dan perakuan persekitaran
	untuk pelayan stdio tempatan
- **Penyulitan Hujung-ke-Hujung**: Laksanakan lapisan penyulitan tambahan untuk data sangat sensitif dalam transit dan semasa disimpan
- **Pengurusan Sijil**: Kekalkan pengurusan kitaran hayat sijil yang betul dengan proses pembaharuan automatik
- **Penguatkuasaan Versi Protokol**: Gunakan MCP `2026-07-28`, sertakan metadata versi yang diperlukan pada setiap permintaan, dan tolak versi yang tidak disokong

### 4. Hadkan Kadar & Perlindungan Sumber Lanjutan
- **Hadkan Kadar Berbilang Lapisan**: Laksanakan had kadar mengikut pengguna, perakuan,
  operasi, alat, dan sumber untuk mengelakkan penyalahgunaan
- **Hadkan Kadar Adaptif**: Gunakan had kadar berasaskan pembelajaran mesin yang menyesuaikan dengan corak penggunaan dan petunjuk ancaman
- **Pengurusan Kuota Sumber**: Tetapkan had sesuai untuk sumber pengiraan, penggunaan memori, dan masa pelaksanaan
- **Perlindungan DDoS**: Laksanakan perlindungan DDoS menyeluruh dan sistem analisis trafik

### 5. Pencatatan & Pemantauan Komprehensif
- **Pencatatan Audit Berstruktur**: Laksanakan log terperinci yang boleh dicari untuk semua operasi MCP, pelaksanaan alat, dan acara keselamatan
- **Pemantauan Keselamatan Masa Nyata**: Pasang sistem SIEM dengan pengesanan anomali berkuasa AI untuk beban kerja MCP
- **Pencatatan Mematuhi Privasi**: Catatkan acara keselamatan sambil menghormati keperluan privasi data dan peraturan
- **Integrasi Respons Insiden**: Sambungkan sistem pencatatan kepada aliran kerja respons insiden automatik

### 6. Amalan Penyimpanan Selamat Dipertingkat
- **Modul Keselamatan Perkakasan**: Gunakan storan kunci disokong HSM (Azure Key Vault, AWS CloudHSM) untuk operasi kriptografi kritikal
- **Pengurusan Kunci Penyulitan**: Laksanakan putaran kunci, pengasingan, dan kawalan akses yang betul untuk kunci penyulitan
- **Pengurusan Rahsia**: Simpan semua kunci API, token, dan perakuan dalam sistem pengurusan rahsia khusus
- **Pengelasan Data**: Klasifikasikan data berdasarkan tahap sensitiviti dan gunakan langkah-langkah perlindungan sesuai

### 7. Pengurusan Token Lanjutan
- **Pencegahan Penyaluran Token**: Secara jelas mengharamkan corak penyaluran token yang memintas kawalan keselamatan
- **Pengesahan Audien**: Sentiasa sahkan tuntutan audien token sepadan dengan identiti pelayan MCP yang dimaksudkan
- **Kebenaran Berasaskan Tuntutan**: Laksanakan kebenaran terperinci berdasarkan tuntutan token dan atribut pengguna
- **Pengikatan Token**: Sahkan bahawa token menyasarkan sumber MCP yang dimaksudkan dan
	mengikat pemegang negara aplikasi di pihak pelayan kepada prinsipal yang disahkan

### 8. Negara Aplikasi Selamat

- **Pemegang Negara Kriptografi**: Hasilkan pemegang yang kabur, tidak deterministik
	untuk negara yang merangkumi permintaan
- **Pengikatan Khusus Pengguna**: Ikat setiap pemegang di pihak pelayan kepada
	prinsipal yang disahkan; jangan percayai ID pengguna yang dibekalkan oleh klien
- **Kawalan Kitaran Hayat**: Tamatkan tempoh dan batalkan pemegang, dan takrifkan bagaimana pemanggil
	memulihkan dari negara lapuk
- **Kebenaran Per Permintaan**: Semak semula kebenaran setiap kali pemegang
	disebut; pemegang ialah nama, bukan kelayakan

### 9. Kawalan Keselamatan Khusus AI
- **Pertahanan Suntikan Prompt**: Gunakan Microsoft Prompt Shields dengan spotlighting, delimiter, dan teknik penandaan data
- **Pencegahan Peracunan Alat**: Sahkan metadata alat, pantau perubahan dinamik, dan sahkan integriti alat
- **Pengesahan Output Model**: Imbas output model untuk potensi kebocoran data, kandungan berbahaya, atau pelanggaran polisi keselamatan
- **Perlindungan Tetingkap Konteks**: Laksanakan kawalan untuk mengelakkan peracunan tetingkap konteks dan serangan manipulasi

### 10. Keselamatan Pelaksanaan Alat
- **Pengasingan pelaksanaan dalam kotak pasir**: Jalankan pelaksanaan alat dalam persekitaran terpencil berasaskan kontena dengan had sumber
- **Kurungan sistem fail**: Seragamkan laluan dan selesaikan pautan simbolik sebelum menguatkuasakan
  direktori yang dibenarkan; parameter laluan atau URI sumber bukan kebenaran
- **Pengasingan keistimewaan**: Jalankan alat dengan keistimewaan minimum yang diperlukan dan akaun perkhidmatan yang berasingan
- **Pengasingan rangkaian**: Laksanakan segmentasi rangkaian untuk persekitaran pelaksanaan alat
- **Pemantauan pelaksanaan**: Pantau pelaksanaan alat untuk mengesan tingkah laku luar biasa, penggunaan sumber dan pelanggaran keselamatan

### 11. Pengesahan Keselamatan Berterusan
- **Ujian Keselamatan Automatik**: Integrasikan ujian keselamatan ke dalam saluran CI/CD dengan alat seperti GitHub Advanced Security
- **Pengurusan Kerentanan**: Imbas secara berkala semua pergantungan, termasuk model AI dan perkhidmatan luaran
- **Ujian Penembusan**: Lakukan penilaian keselamatan berkala yang secara khusus mensasarkan pelaksanaan MCP
- **Ulasan Kod Keselamatan**: Laksanakan ulasan keselamatan wajib untuk semua perubahan kod berkaitan MCP

### 12. Keselamatan Rantaian Bekalan untuk AI
- **Verifikasi Komponen**: Sahkan asal-usul, integriti, dan keselamatan semua komponen AI (model, embedding, API)
- **Pengurusan Pergantungan**: Kekalkan inventori terkini semua pergantungan perisian dan AI dengan pengesanan kerentanan
- **Repositori Dipercayai**: Gunakan sumber yang disahkan dan dipercayai untuk semua model AI, perpustakaan, dan alat
- **Pemantauan Rantaian Bekalan**: Pantau secara berterusan untuk kompromi dalam penyedia perkhidmatan AI dan repositori model

## Corak Keselamatan Lanjutan

### Nota warisan

[Roots, Sampling, Logging dan DCR telah ditandai sebagai usang, bukan dibuang](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Utamakan argumen eksplisit, API penyedia LLM secara langsung, stderr/OpenTelemetry,
dan CIMD atau prapendaftaran. Pengelogan protokol yang dikekalkan menggunakan kaedah mengikut permintaan
`_meta["io.modelcontextprotocol/logLevel"]`, bukan `logging/setLevel`.

### Seni Bina Zero Trust untuk MCP
- **Jangan Percaya, Sentiasa Sahkan**: Laksanakan pengesahan berterusan untuk semua peserta MCP
- **Mikro-segmentasi**: Mengasingkan komponen MCP dengan kawalan rangkaian dan identiti yang terperinci
- **Akses Bersyarat**: Laksanakan kawalan akses berasaskan risiko yang menyesuaikan dengan konteks dan tingkah laku
- **Penilaian Risiko Berterusan**: Menilai secara dinamik kedudukan keselamatan berdasarkan indikator ancaman semasa

### Pelaksanaan AI Memelihara Privasi
- **Pemimimuman Data**: Hanya dedahkan data minimum yang perlu untuk setiap operasi MCP
- **Privasi Diferensial**: Laksanakan teknik pemeliharaan privasi untuk pemprosesan data sensitif
- **Penyulitan Homomorfik**: Gunakan teknik penyulitan lanjutan untuk pengiraan selamat ke atas data yang disulitkan
- **Pembelajaran Persekutuan**: Laksanakan pendekatan pembelajaran diedarkan yang memelihara lokaliti dan privasi data

### Respons Insiden untuk Sistem AI
- **Prosedur Insiden Khusus AI**: Bangunkan prosedur respons insiden yang disesuaikan untuk ancaman AI dan MCP
- **Respons Automatik**: Laksanakan pengandungan dan pembaikan automatik untuk insiden keselamatan AI biasa  
- **Keupayaan Perundangan**: Menyediakan kesiapsiagaan perundangan bagi kompromi sistem AI dan kebocoran data
- **Prosedur Pemulihan**: Menetapkan prosedur untuk pemulihan daripada pencemaran model AI, serangan suntikan prompt, dan kompromi perkhidmatan

## Sumber & Piawaian Pelaksanaan

### 🏔️ Latihan Keselamatan Praktikal
- **[Bengkel Sidang Kemuncak Keselamatan MCP (Sherpa)](https://azure-samples.github.io/sherpa/)** - Bengkel praktikal menyeluruh untuk mengamankan pelayan MCP di Azure
- **[Panduan Keselamatan OWASP MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/)** - Seni bina rujukan dan panduan pelaksanaan OWASP MCP Top 10

### Dokumentasi Rasmi MCP
- [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Spesifikasi protokol MCP semasa
- [Amalan Terbaik Keselamatan MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Panduan keselamatan rasmi
- [Spesifikasi Kebenaran MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - Corak kebenaran HTTP
- [Pengangkutan MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Keperluan pengangkutan

### Penyelesaian Keselamatan Microsoft
- [Perisai Prompt Microsoft](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Perlindungan suntikan prompt lanjutan
- [Keselamatan Kandungan Azure](https://learn.microsoft.com/azure/ai-services/content-safety/) - Penapisan kandungan AI menyeluruh
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Pengurusan identiti dan akses perusahaan
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Pengurusan rahsia dan kelayakan selamat
- [Keselamatan Lanjutan GitHub](https://github.com/security/advanced-security) - Pengimbasan keselamatan rantaian bekalan dan kod

### Piawaian & Kerangka Kerja Keselamatan
- [Amalan Terbaik Keselamatan OAuth 2.1](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Panduan keselamatan OAuth semasa
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Risiko keselamatan aplikasi web
- [OWASP Top 10 untuk LLM](https://genai.owasp.org/download/43299/?tmstv=1731900559) - Risiko keselamatan khusus AI
- [Kerangka Pengurusan Risiko AI NIST](https://www.nist.gov/itl/ai-risk-management-framework) - Pengurusan risiko AI menyeluruh
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Sistem pengurusan keselamatan maklumat

### Panduan & Tutorial Pelaksanaan
- [Azure API Management sebagai Gerbang Pengesahan MCP](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Corak pengesahan perusahaan
- [Microsoft Entra ID dengan Pelayan MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Integrasi penyedia identiti
- [Pelaksanaan Penyimpanan Token Selamat](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Amalan terbaik pengurusan token
- [AI Sulit](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Lindungi data dan model semasa digunakan dengan pengkomputeran sulit

### Sumber Keselamatan Lanjutan
- [Kitar Hayat Pembangunan Keselamatan Microsoft](https://www.microsoft.com/sdl) - Amalan pembangunan yang selamat
- [Panduan Pasukan Merah AI](https://learn.microsoft.com/security/ai-red-team/) - Pengujian keselamatan khusus AI
- [Pemodelan Ancaman untuk Sistem AI](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Metodologi pemodelan ancaman AI
- [Kejuruteraan Privasi untuk AI](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Teknik AI yang memelihara privasi

### Pematuhan & Tadbir Urus
- [Pematuhan GDPR untuk AI](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Pematuhan privasi dalam sistem AI
- [Rangka Kerja Tadbir Urus AI](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Pelaksanaan AI yang bertanggungjawab
- [SOC 2 untuk Perkhidmatan AI](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Kawalan keselamatan untuk penyedia perkhidmatan AI
- [Pematuhan HIPAA untuk AI](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Keperluan pematuhan AI dalam penjagaan kesihatan

### DevSecOps & Automasi
- [Saluran Paip DevSecOps untuk AI](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Saluran paip pembangunan AI yang selamat
- [Pengujian Keselamatan Automatik](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Pengesahan keselamatan berterusan
- [Keselamatan Infrastruktur sebagai Kod](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Penggunaan infrastruktur yang selamat
- [Keselamatan Kontena untuk AI](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Keselamatan pengkontenaan beban kerja AI

### Pemantauan & Respons Insiden  
- [Azure Monitor untuk Beban Kerja AI](https://learn.microsoft.com/azure/azure-monitor/overview) - Penyelesaian pemantauan menyeluruh
- [Respons Insiden Keselamatan AI](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Prosedur insiden khusus AI
- [SIEM untuk Sistem AI](https://learn.microsoft.com/azure/sentinel/overview) - Pengurusan maklumat dan peristiwa keselamatan
- [Perisikan ancaman Microsoft Sentinel](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Integrasikan suapan perisikan ancaman ke dalam pemantauan keselamatan

## 🔄 Penambahbaikan Berterusan

### Kekal Terkini dengan Piawaian Berkembang
- **Kemaskini Spesifikasi MCP**: Pantau perubahan spesifikasi MCP rasmi dan nasihat keselamatan
- **Intelijen Ancaman**: Langgani suapan ancaman keselamatan AI dan pangkalan data kerentanan  
- **Penglibatan Komuniti**: Sertai perbincangan komuniti keselamatan MCP dan kumpulan kerja
- **Penilaian Berkala**: Jalankan penilaian kedudukan keselamatan suku tahunan dan kemaskini amalan sepadan

### Menyumbang kepada Keselamatan MCP
- **Penyelidikan Keselamatan**: Sumbang kepada penyelidikan keselamatan MCP dan program pendedahan kerentanan
- **Perkongsian Amalan Terbaik**: Kongsi pelaksanaan keselamatan dan pengajaran dengan komuniti
- **Pembangunan Piawaian**: Sertai pembangunan spesifikasi MCP dan penciptaan piawaian keselamatan
- **Pembangunan Alat**: Bangunkan dan kongsi alat dan perpustakaan keselamatan untuk ekosistem MCP

---

*Dokumen ini mencerminkan amalan terbaik keselamatan MCP setakat 9 September 2026,
berdasarkan Spesifikasi MCP `2026-07-28`. Amalan keselamatan harus disemak secara berkala
selaras dengan perkembangan protokol dan landskap ancaman.*

## Rumusan

Benarkan setiap operasi secara berasingan, anggap kandungan luaran sebagai tidak dipercayai,
dan lindungi keadaan tanpa bergantung pada pemilikan handle.

## Apa Seterusnya

- Sebelumnya: [Pelajaran keselamatan](./README.md)
- Pilihan seterusnya: [Amalan Terbaik Keselamatan MCP](./mcp-security-best-practices.md)
- Kembali ke: [Gambaran Keseluruhan Modul Keselamatan](./README.md)
- Teruskan perjalanan teras: [Pengesahan ringkas](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->