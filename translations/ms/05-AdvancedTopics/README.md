# Topik lanjutan tentang MCP

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Contoh Python menggunakan **3.13.17** serta yang rasmi `mcp` SDK **2.3.0**.
Sampel OAuth menggunakan Java **25.0.5.1+2**, Spring AI **2.1.0**, dan MCP Java
SDK **2.2.0**. Lihat [sampel yang boleh dijalankan](./samples/README.md) untuk semua versi penyedia yang ditetapkan
dan [persediaan OAuth](./mcp-oauth2-demo/README.md) untuk versi Maven dan Spring Boot.

[![MCP Lanjutan: Ejen AI Selamat, Boleh Skala, dan Multi-modal](../../../translated_images/ms/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Pilih imej untuk menonton video pelajaran.

Terokai penyepaduan multimodal, kebolehskalaan, keselamatan dan perusahaan
penyepaduan dalam Protokol Konteks Model (MCP) aplikasi

## Di Mana Modul Ini Sesuai

Nombor modul tidak menunjukkan urutan untuk membaca setiap pelajaran. Kembali ke indeks ini
indeks pada dua titik dalam perjalanan berpandu:

1. **Peringkat 3: keizinan.** Selesaikan [Modul 02 keselamatan](../02-Security/README.md)
   dan [pengesahan ringkas](../03-GettingStarted/11-simple-auth/README.md).
   Kemudian ikuti [OAuth](./mcp-oauth2-demo/README.md) dan
   [Microsoft Entra ID](./mcp-security-entra/README.md), mengikut urutan itu. Kembali
   ke [pengujian](../03-GettingStarted/08-testing/README.md) dan pelaksanaan.
2. **Peringkat 5: topik lanjutan.** Selepas [Module 09](../09-CaseStudy/README.md),
   kembali ke sini dan pilih pelajaran lain mengikut matlamat anda. Mulakan dengan
   [penyepaduan](./mcp-integration/README.md), atau pilih topik daripada jadual.

Pelajaran OAuth dan Entra adalah pada peringkat pertengahan; pelajaran lain adalah lanjutan.
Sediakan anggaran **60–120 minit bagi setiap pelajaran**, tidak termasuk persediaan, muat turun,
dan penyediaan sumber awan. Indeks ini untuk navigasi, bukan pelajaran berjadual.

## Gambaran Keseluruhan

Gunakan contoh tempatan untuk mempelajari tingkah laku protokol, kemudian nilai identiti,
ketersediaan perkhidmatan dan kapasiti secara berasingan sebelum pelancaran.

Pelajaran yang boleh dijalankan menggunakan penemuan moden dan metadata bagi setiap permintaan tanpa memerlukan
jabat tangan permulaan atau sesi protokol. Contoh Roots dan Sampling yang telah ditamatkan
telah digantikan dengan konteks yang dinyatakan secara jelas dan panggilan penyedia secara langsung.
Tugas ialah sambungan pilihan, bukan ciri teras yang bersifat eksperimen.
Permintaan berbilang pusingan (MRTR) membolehkan pelayan meminta input tambahan dan
klien mencuba semula operasi dengan respons tersebut.

## Objektif pembelajaran

Menjelang akhir pelajaran ini, anda akan dapat:

- Melaksanakan keupayaan multi-modal dalam rangka kerja MCP
- Merekabentuk seni bina MCP yang boleh diskala untuk senario permintaan tinggi
- Mengaplikasi amalan keselamatan terbaik yang selaras dengan prinsip keselamatan MCP
- Mengintegrasikan MCP dengan sistem dan rangka kerja AI perusahaan
- Mengoptimumkan prestasi dan kebolehpercayaan dalam persekitaran produksi

## Pelajaran dan projek contoh

| Pautan | Tajuk | Perihalan |
| ------ | ------- | ------------- |
| [5.1 Integrasi dengan Azure](./mcp-integration/README.md) | Integrasi dengan Azure | Ketahui cara mengintegrasikan MCP Server anda pada Azure |
| [5.2 Sampel multimodal](./mcp-multi-modality/README.md) | Sampel MCP multimodal | Sampel untuk audio, imej dan respons multimodal |
| [5.3 Sampel MCP OAuth2](./mcp-oauth2-demo/README.md) | Demo OAuth2 | Keizinan terikat sumber setempat dan alat MCP sebenar; penggunaan Azure memerlukan konfigurasi dan pengesahan yang berasingan. |
| [5.4 Konteks eksplisit](./mcp-root-contexts/README.md) | Konteks eksplisit | Hantar konteks melalui argumen, URI sumber dan pemegang yang dikeluarkan oleh pelayan yang dibenarkan |
| [5.5 Penghalaan](./mcp-routing/README.md) | Penghalaan | Ketahui pelbagai jenis penghalaan |
| [5.6 Panggil model secara langsung](./mcp-sampling/README.md) | Panggil model secara langsung | Gantikan Sampling yang sudah lapuk dengan panggilan penyedia yang dihadkan dan dikonfigurasikan secara eksplisit |
| [5.7 Penskalaan](./mcp-scaling/README.md) | Penskalaan | Ketahui tentang penskalaan |
| [5.8 Keselamatan](./mcp-security/README.md) | Keselamatan | Lindungi MCP Server anda |
| [5.9 Sampel Carian Web](./web-search-mcp/README.md) | MCP Carian Web | Pelayan dan klien MCP Python yang berintegrasi dengan SerpAPI untuk carian web, berita dan produk masa nyata, serta soal jawab. Menunjukkan orkestrasi berbilang alat, integrasi API luaran dan pengendalian ralat yang teguh. |
| [5.10 Penstriman Masa Nyata](./mcp-realtimestreaming/README.md) | Penstriman | Penstriman data masa nyata telah menjadi penting dalam dunia masa kini yang dipacu data, apabila perniagaan dan aplikasi memerlukan akses segera kepada maklumat untuk membuat keputusan tepat pada masanya. |
| [5.11 Carian Web Masa Nyata](./mcp-realtimesearch/README.md) | Carian Web | Carian web masa nyata: cara MCP mengubah carian web masa nyata dengan menyediakan pendekatan piawai untuk pengurusan konteks merentas model AI, enjin carian dan aplikasi. |
| [5.12 Pengesahan Entra ID untuk Pelayan Model Context Protocol](./mcp-security-entra/README.md) | Pengesahan Entra ID | Microsoft Entra ID menyediakan penyelesaian pengurusan identiti dan akses berasaskan awan yang teguh, sekali gus membantu memastikan hanya pengguna dan aplikasi yang dibenarkan dapat berinteraksi dengan pelayan MCP anda. |
| [5.13 Integrasi Ejen Microsoft Foundry](./mcp-foundry-agent-integration/README.md) | Integrasi Microsoft Foundry | Ketahui cara mengintegrasikan pelayan Model Context Protocol dengan ejen Microsoft Foundry, membolehkan orkestrasi alat yang hebat dan keupayaan AI perusahaan dengan sambungan sumber data luaran yang piawai. |
| [5.14 Kejuruteraan Konteks](./mcp-contextengineering/README.md) | Kejuruteraan Konteks | Peluang masa depan teknik kejuruteraan konteks untuk pelayan MCP, termasuk pengoptimuman konteks, pengurusan konteks dinamik dan strategi kejuruteraan gesaan yang berkesan dalam rangka kerja MCP. |
| [5.15 Pengangkutan Tersuai MCP](./mcp-transport/README.md) | Pengangkutan Tersuai | Ketahui cara melaksanakan mekanisme pengangkutan tersuai untuk senario komunikasi MCP khusus. |
| [5.16 Sorotan Mendalam Ciri Protokol](./mcp-protocol-features/README.md) | Ciri Protokol | Kuasai ciri protokol lanjutan termasuk pemberitahuan kemajuan, pembatalan permintaan, templat sumber dan corak pengendalian ralat. |
| [5.17 Penaakulan Berbilang Ejen Adversarial](./mcp-adversarial-agents/README.md) | Ejen Adversarial | Gunakan dua ejen dengan pendirian yang bertentangan, berkongsi satu set alat MCP, untuk mengesan halusinasi, mengetengahkan kes pinggir dan menghasilkan output yang lebih terkalibrasi melalui perdebatan berstruktur. |
| [5.18 Ejen Dihoskan dengan Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Pilihan – memerlukan awan.** Bina ejen dihoskan Python atau .NET yang mendapatkan alatnya daripada Foundry toolbox Microsoft, tanya pengguna sebelum menggunakan alat yang memerlukan kelulusan, tetapkan versi toolbox dan gunakan carian alat. Memerlukan sumber Azure (berbayar). |
| [5.19 Sambungan Beta](./mcp-beta-extensions/README.md) | Sambungan | **Pilihan.** Bandingkan Skills, Server Cards dan Events mengikut peringkat kitar hayat dan tarikh, kemudian jalankan lekapan Events mod tinjauan setempat. Semua ini bukan ciri teras yang wajib. |
| [5.20 Sambungan Tasks: pulangkan tugasan, bukan janji](./mcp-tasks/README.md) | Sambungan | Rundingkan sambungan Beta Tasks, pulangkan pemegang tugasan yang tahan lama untuk panggilan alat yang panjang, kemudian tinjau, berikan input dengan `tasks/update`, batalkan dan sambung semula selepas dimulakan semula. Tasks kekal tidak digunakan tanpa persetujuan nyata. |
| [5.21 Dasar gerbang: benarkan permintaan yang benar-benar diteruskan oleh gerbang](./mcp-gateway-policy/README.md) | Gerbang | Semak penghalaan dan `Mcp-Param-*` pengepala berdasarkan isi kandungan, berikan kebenaran berdasarkan token, tingkatkan skop, sebarkan konteks surihan W3C dan cuba semula penulisan yang hilang dengan selamat. Python dan TypeScript, dengan dasar APIM sebagai pilihan. |
| [5.22 Pengesahan perusahaan: siapa yang mengeluarkan token ini, dan untuk siapa?](./mcp-enterprise-auth/README.md) | Keizinan perusahaan (pilihan) | Bandingkan delegasi pengguna, kelayakan klien dan pertukaran Enterprise-Managed Authorization ID-JAG berdasarkan penerbit dan khalayak, dengan menggunakan penerbit setempat sahaja. Python, TypeScript. |
## Jalankan dan sahkan

Untuk contoh Python setempat, buka PowerShell di `05-AdvancedTopics` dan
cipta dan aktifkan persekitaran maya:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

Klien mencetak protokol yang dipilih, alat, sumber serta batasan pada
hasil pemerhatian. Perintah ujian melaporkan ringkasan lulus/gagal. Jika suatu
dasar PowerShell menghalang pengaktifan, gunakan `.\.venv\Scripts\python.exe`
sebagai ganti `python` dalam setiap arahan. Jika kebergantungan tidak dapat dipasang,
semak versi Python anda dan ralat pakej sebelum menjalankan semula.

Pada Windows dengan Python 3.13.14, klien stdio dan notebook luar talian mengalami tamat masa
semasa proses penemuan tanpa `PYTHONUNBUFFERED=1`; menetapkannya seperti yang ditunjukkan membolehkan
kedua-duanya berjalan. Punca asasnya tidak diketahui, dan penyelesaian sementara ini mungkin berkelakuan
secara berbeza dengan Python 3.13.17. Jika proses penemuan masih tamat masa, gunakan
latihan baris gilir dalam proses dan laporkan kegagalan itu dan bukannya menganggapnya sebagai
pelaksanaan yang berjaya.

Sebuah [indeks sampel](./samples/README.md) memetakan setiap pelajaran kepada kod sumber yang boleh dilaksanakan.
Ujian menggunakan klien MCP rasmi sebenar dengan sempadan awan/penyedia yang disimulasikan.
Sebuah [buku nota luar talian](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
tidak memerlukan kelayakan awan. Untuk penyepaduan ejen, gunakan jambatan Python
dan latihan protokol luar talian.

**BELUM DISAHKAN:** Azure Langsung/Foundry, penyedia identiti luaran, SerpAPI,
dan penggunaan broker belum diuji di sini kerana sumber yang diperlukan
dan kelayakan tidak tersedia. Ciri beban belum diukur;
ukur ciri tersebut pada penggunaan anda.
Data setempat sintetik dilabelkan dengan jelas dan
tidak sekali-kali menjadi pilihan sandaran untuk produksi. Contoh HTTP aritmetik setempat bukan penggunaan yang dilindungi;
gunakan sampel OAuth untuk pengangkutan yang dilindungi dan semak keperluan semasa
[kebenaran](./mcp-security/README.md) yang diperlukan.

## Rujukan tambahan

Untuk maklumat terkini mengenai topik MCP lanjutan, rujuk:

- [Dokumentasi MCP](https://modelcontextprotocol.io/)
- [Spesifikasi MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Repositori GitHub](https://github.com/modelcontextprotocol)
- [Open Worldwide Application Security Project (OWASP) risiko][owasp] -
  Risiko keselamatan dan langkah mitigasi
- [Bengkel keselamatan Sherpa](https://azure-samples.github.io/sherpa/) -
  Latihan keselamatan amali

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Perkara utama

- Pelaksanaan MCP berbilang mod memperluas keupayaan AI melangkaui pemprosesan teks
- Skalakan pelaksanaan perusahaan secara mendatar dan menegak dengan ukuran yang teliti
- Langkah keselamatan yang menyeluruh melindungi data dan memastikan kawalan akses yang sewajarnya
- Sepadukan Azure OpenAI dan Microsoft Foundry melalui sempadan yang jelas
- Optimumkan seni bina dan urus sumber secara terancang

## Latihan

Reka bentuk pelaksanaan MCP gred perusahaan untuk kes penggunaan tertentu:

1. Kenal pasti keperluan multi-modal untuk kes penggunaan anda
2. Gariskan kawalan keselamatan yang diperlukan untuk melindungi data sensitif
3. Reka seni bina boleh skala yang boleh mengendalikan beban yang berubah-ubah
4. Rancang titik integrasi dengan sistem AI perusahaan
5. Dokumentasikan potensi kekangan prestasi dan strategi mitigasi

## Sumber tambahan

- [Dokumentasi Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Dokumentasi Microsoft Foundry](https://learn.microsoft.com/azure/foundry/)

---

## Apa seterusnya

Dalam Peringkat 3, mulakan dengan [OAuth](./mcp-oauth2-demo/README.md). Dalam Peringkat 5,
mulakan dengan [integrasi](./mcp-integration/README.md) atau gunakan jadual pelajaran
untuk memilih topik lanjutan. Selepas menyelesaikan topik yang anda pilih, teruskan kepada
[sumbangan komuniti](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->