# Makmal pangkalan data dan pengambilan MCP

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Laluan pilihan lanjutan ini mengikuti modul 10 dan menerapkan konsep MCP terdahulu
pada senario runcit. Bina pelayan analitik runcit baca sahaja dengan PostgreSQL,
keselamatan peringkat baris (RLS), dan pengambilan produk menggunakan Azure OpenAI dalam Microsoft
Foundry. Gunakan **CPython 3.13.17**, **mcp 2.3.0**, dan, secara pilihan,
**MCP Inspector 2.18.0**.
Kebergantungan [yang dikunci versinya](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) dan
[penyelesaian yang boleh dijalankan](./solution/README.md) termasuk dalam kurikulum ini.
Penjanaan dipertingkat pengambilan (RAG) menggunakan data yang diperoleh untuk mendasari
Respons berbilang pusingan perjalanan pergi balik (MRTR) membolehkan pelayan meminta klien memberikan
input yang tiada sebelum melengkapkan operasi.

## Pilih makmal seterusnya

13 makmal ini menggunakan satu aplikasi yang dikongsi; makmal ini bukan pelayan yang berasingan. Rancang
45–90 minit bagi setiap makmal, tidak termasuk persediaan, muat turun dan penyediaan sumber awan.
Makmal awal menerangkan reka bentuk; makmal seterusnya dibina berdasarkan persediaan dan kerja pangkalan data
. Latihan awan dan hos adalah pilihan serta memerlukan perkhidmatan tambahan.
Sampel pengajaran ini bukan pensijilan produksi.

| Pelajaran | Fokus | Sumber atau latihan |
| --- | --- | --- |
| [00 Pengenalan](./00-Introduction/README.md) | Manfaat MCP, keperluan runcit, seni bina, corak perusahaan, teknologi | Kes perniagaan dan sempadan kepercayaan |
| [01 Seni bina](./01-Architecture/README.md) | Lapisan, berbilang penyewa, pengumpulan, jangka hayat sumber, ralat dan pertukaran | `server.py`, `retail.py`, `schema.sql` |
| [02 Keselamatan](./02-Security/README.md) | RLS, identiti Azure, kebenaran, audit, pengujian dan tindak balas ancaman | Semakan prinsipal, konteks setempat transaksi, reka bentuk kebenaran HTTP semasa |
| [03 Persediaan](./03-Setup/README.md) | Alat, penyediaan Azure, bekas, kesalinghubungan, penyelesaian masalah, aliran kerja | Persediaan luar talian dahulu; perkhidmatan pilihan yang dikawal pengendali |
| [04 Pangkalan data](./04-Database/README.md) | Skema runcit, pgvector, RLS, data sintetik, prestasi, sandaran dan pemulihan | `schema.sql`, `seed.sql`, pengesahan pangkalan data sebenar |
| [05 Pelayan](./05-MCP-Server/README.md) | Pelayan SDK, pengumpulan, introspeksi, pelaksanaan pertanyaan, konteks, kesihatan, pengujian setempat | Rasmi `MCPServer`, penemuan, penggubahan stdio |
| [06 Alat](./06-Tools/README.md) | Pengesahan, pertanyaan selamat, introspeksi, analitik, ralat, pengoptimuman | Lima alat terhala dan pemilihan stor MRTR |
| [07 Carian](./07-Semantic-Search/README.md) | Benaman, pgvector, semantik/carian hibrid, pengoptimuman, pengesyoran | Penyesuai penyedia, pengingesan, pemeringkatan dan alat pengesyoran |
| [08 Pengujian](./08-Testing/README.md) | Ujian unit/ujian integrasi, penyahpepijatan, beban realistik, pemantauan, CI | SDK luar talian/ujian wayar serta ujian RLS langsung yang dipilih secara ikut serta |
| [09 VS Code](./09-VS-Code/README.md) | Tetapan hos, sembang, penyahpepijatan, gesaan, ruang kerja dan berbilang pelayan | Konfigurasi stdio semasa dan argumen permintaan yang dinyatakan dengan jelas |
| [10 Pelaksanaan](./10-Deployment/README.md) | Bekas berbilang peringkat, Container Apps, rangkaian, PostgreSQL HA, CI/CD, penskalaan, pemantauan | Bekas stdio dan latihan pelaksanaan jauh berpagar; elektif [makmal dua replika](./10-Deployment/two-replicas/README.md) |
| [11 Pemantauan](./11-Monitoring/README.md) | Application Insights, log, metrik, amaran, papan pemuka, buku panduan operasi | Telemetri setempat dan latihan pemerhatian awan pilihan |
| [12 Amalan terbaik](./12-Best-Practices/README.md) | Prestasi, pengukuhan keselamatan, penskalaan, operasi, kos, komuniti | Projek kemuncak yang boleh diukur dan kriteria penerimaan produksi |

## Mulakan di sini

**Perjalanan terdahulu:** [modul 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Jika anda sudah mempunyai pengalaman setara menjalankan pelayan dan klien MCP,
teruskan dengan peringkat pilihan ini. Pengetahuan tentang Python, terminal, asas
SQL dan pemboleh ubah persekitaran amat berguna.
Baca [pengenalan](./00-Introduction/README.md), kemudian ikuti makmal
mengikut turutan. Mulakan dengan [ujian luar talian](./solution/README.md#run-without-external-services)
sebelum menyediakan apa-apa. Python dan muat turun kebergantungan diperlukan;
Azure, PostgreSQL, Docker dan VS Code tidak diperlukan untuk ujian luar talian.

Aplikasi ini mendedahkan operasi baca bernama dengan parameter, bukannya
SQL tanpa sekatan yang ditulis oleh model. Pelajaran tentang pertanyaan selamat turut merangkumi introspeksi dan
analitik tanpa mencadangkan bahawa penapis kata kunci SQL ialah sempadan keselamatan.
Pemilihan stor dinyatakan secara jelas pada setiap panggilan; jika tiada pilihan, permintaan
berbilang pusingan perjalanan pergi balik (MRTR)digunakan, bukan keadaan sambungan.

## Pilih semakan yang sesuai

Ujian luar talian menguji **SDK rasmi sebenar**, penemuan, stdio JSON-RPC,
yang diperlukan `resultType`, penolakan versi, kesemua lima alat, MRTR, pengesahan argumen,
pengelogan operator pada stderr dan sempadan penyedia pangkalan data/yang disuntik.
Ujian tersebut **tidak** membuktikan RLS PostgreSQL, kualiti pemeringkatan pgvector, identiti Azure,
ketersediaan pelaksanaan Foundry, kesalingoperasian VS Code, pembinaan bekas,
atau infrastruktur Azure.

Ujian pangkalan data langsung hanya dijalankan apabila `TEST_DATABASE_URL` menunjukkan pangkalan data makmal yang sudah
disediakan, diisi dengan data dan boleh dilupuskan. Tanpa tetapan itu, pytest
melangkau ujian langsung; gunakan pangkalan data sebenar untuk menyemak RLS. Perintah ujian lalai
tidak melaksanakan sumber awan, memulakan Docker atau mengenakan caj awan.

## Rujukan rasmi

- [Log perubahan semakan](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Kebenaran](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Amalan terbaik keselamatan](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Komuniti MCP](https://modelcontextprotocol.io/community/communication)

Selepas projek kemuncak, teruskan ke [modul 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->