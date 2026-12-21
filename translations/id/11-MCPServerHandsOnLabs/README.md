# Lab database dan retrieval MCP

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalur opsional tingkat lanjut ini mengikuti modul 10 dan menerapkan konsep MCP sebelumnya
dalam skenario ritel. Bangun server analitik ritel hanya-baca dengan PostgreSQL,
keamanan tingkat baris (RLS), dan retrieval produk menggunakan Azure OpenAI di Microsoft
Foundry. Gunakan **CPython 3.13.17**, **mcp 2.3.0**, dan, secara opsional,
**MCP Inspector 2.18.0**.
Dependensi [yang versinya telah ditetapkan](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) dan
[solusi yang dapat dijalankan](./solution/README.md) merupakan bagian dari kurikulum ini.
Generasi yang ditingkatkan dengan retrieval (RAG) menggunakan data hasil retrieval sebagai landasan bagi
respons. Permintaan multi-putaran (MRTR) memungkinkan server meminta klien memberikan
input yang belum ada sebelum menyelesaikan operasi.

## Pilih lab berikutnya

Ke-13 lab ini menggunakan satu aplikasi bersama; lab-lab ini bukan server terpisah. Alokasikan
45–90 menit per lab, tidak termasuk penyiapan, unduhan, dan penyediaan layanan cloud.
Lab-lab awal menjelaskan desain; lab berikutnya dibangun berdasarkan penyiapan dan pekerjaan
database. Latihan cloud dan host bersifat opsional dan memerlukan layanan tambahan.
Contoh pengajaran ini bukan sertifikasi produksi.

| Pelajaran | Fokus | Sumber atau latihan |
| --- | --- | --- |
| [00 Pengantar](./00-Introduction/README.md) | Manfaat MCP, kebutuhan ritel, arsitektur, pola perusahaan, teknologi | Kasus bisnis dan batas kepercayaan |
| [01 Arsitektur](./01-Architecture/README.md) | Lapisan, multitenansi, pooling, masa hidup resource, kesalahan, dan kompromi desain | `server.py`, `retail.py`, `schema.sql` |
| [02 Keamanan](./02-Security/README.md) | RLS, identitas Azure, otorisasi, audit, pengujian, dan respons terhadap ancaman | Pemeriksaan principal, konteks lokal transaksi, desain otorisasi HTTP saat ini |
| [03 Penyiapan](./03-Setup/README.md) | Alat, penyediaan Azure, kontainer, konektivitas, pemecahan masalah, alur kerja | Mulai dengan penyiapan luring; layanan yang dikendalikan operator bersifat opsional |
| [04 Database](./04-Database/README.md) | Skema ritel, pgvector, RLS, data sintetis, performa, pencadangan, dan pemulihan | `schema.sql`, `seed.sql`, verifikasi database nyata |
| [05 Server](./05-MCP-Server/README.md) | Server SDK, pooling, introspeksi, eksekusi kueri, konteks, pemeriksaan kesehatan, pengujian lokal | Resmi `MCPServer`, penemuan, komposisi stdio |
| [06 Tool](./06-Tools/README.md) | Validasi, kueri aman, introspeksi, analitik, kesalahan, optimisasi | Lima tool yang dirutekan dan pemilihan toko MRTR |
| [07 Pencarian](./07-Semantic-Search/README.md) | Embedding, pgvector, pencarian semantik/hibrida, optimisasi, rekomendasi | Adaptor penyedia, penyerapan data, pemeringkatan, dan tool rekomendasi |
| [08 Pengujian](./08-Testing/README.md) | Unit/pengujian integrasi, debugging, beban realistis, pemantauan, CI | SDK luring/pengujian wire ditambah pengujian RLS langsung yang dapat dipilih |
| [09 VS Code](./09-VS-Code/README.md) | Pengaturan host, chat, debugging, prompt, ruang kerja, dan beberapa server | Konfigurasi stdio terkini dan argumen permintaan eksplisit |
| [10 Deployment](./10-Deployment/README.md) | Kontainer multi-tahap, Container Apps, jaringan, PostgreSQL HA, CI/CD, penskalaan, pemantauan | Kontainer stdio dan latihan deployment jarak jauh dengan gerbang; pilihan [lab dua replika](./10-Deployment/two-replicas/README.md) |
| [11 Pemantauan](./11-Monitoring/README.md) | Application Insights, log, metrik, peringatan, dasbor, runbook | Telemetri lokal dan latihan observabilitas cloud opsional |
| [12 Praktik terbaik](./12-Best-Practices/README.md) | Performa, penguatan keamanan, penskalaan, operasi, biaya, komunitas | Proyek akhir yang terukur dan gerbang persetujuan produksi |

## Mulai di sini

**Perjalanan sebelumnya:** [modul 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Jika Anda sudah memiliki pengalaman setara dalam menjalankan server dan klien MCP,
lanjutkan ke tahap opsional ini. Pengetahuan tentang Python, terminal, dasar-dasar
SQL, dan variabel lingkungan akan berguna.
Baca [pengantar](./00-Introduction/README.md), lalu ikuti lab
secara berurutan. Mulailah dengan [pengujian luring](./solution/README.md#run-without-external-services)
sebelum menyediakan apa pun. Python dan unduhan dependensi diperlukan;
Azure, PostgreSQL, Docker, dan VS Code tidak diperlukan untuk pengujian luring.

Aplikasi ini menyediakan operasi baca bernama dan berparameter, bukan SQL bebas
yang ditulis model. Pelajaran tentang kueri aman tetap membahas introspeksi dan
analitik tanpa menyiratkan bahwa filter kata kunci SQL merupakan batas keamanan.
Pemilihan toko dilakukan secara eksplisit pada setiap pemanggilan; jika tidak ada pilihan, digunakan permintaan
multi-putaran (MRTR), bukan status koneksi.

## Pilih pemeriksaan yang tepat

Pengujian luring menjalankan **SDK resmi yang sebenarnya**, penemuan, stdio JSON-RPC,
required `resultType`, penolakan versi, kelima tool, MRTR, validasi
argumen, pencatatan operator stderr, serta batas penyedia database/yang diinjeksi.
Pengujian tersebut **tidak** membuktikan RLS PostgreSQL, kualitas pemeringkatan pgvector, identitas Azure,
ketersediaan deployment Foundry, interoperabilitas VS Code, build kontainer,
atau infrastruktur Azure.

Pengujian database langsung hanya berjalan jika `TEST_DATABASE_URL` menunjukkan database lab yang sudah
disediakan, diisi data awal, dan dapat dibuang. Tanpa pengaturan tersebut, pytest
melewati pengujian langsung; gunakan database nyata untuk memeriksa RLS. Perintah pengujian default
tidak men-deploy resource cloud, menjalankan Docker, atau menimbulkan biaya cloud.

## Referensi resmi

- [Log perubahan revisi](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Otorisasi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Praktik terbaik keamanan](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Komunitas MCP](https://modelcontextprotocol.io/community/communication)

Setelah proyek akhir, lanjutkan ke [modul 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->