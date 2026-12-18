# Menggunakan pelayan MCP dalam aplikasi GitHub Copilot

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Sebelumnya:** [Gambaran keseluruhan Modul 12](../README.md)

**Tahap:** Pertengahan. **Masa:** 45–90 minit, tidak termasuk pemasangan,
muat turun kebergantungan dan penyediaan awan.

Sambungkan pelayan dokumentasi dan kalkulator tempatan kepada
[aplikasi GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Aplikasi ini ialah **hos**: klien MCP-nya bersambung kepada setiap pelayan dan menjadikan alat yang dipilih
tersedia kepada ejen. Satu **alat** ialah operasi yang ditawarkan oleh pelayan, seperti
menambah dua nombor. Gesaan sahaja tidak membuktikan alat telah dijalankan; periksa
panggilan alat dan hasilnya.

Latihan ini menggunakan dua cara komunikasi, yang dipanggil **pengangkutan**. HTTP bersambung
ke titik akhir rangkaian, atau URL. Dengan **stdio**, aplikasi memulakan proses pelayan setempat
dan bertukar-tukar mesej melalui input dan output piawainya.

## Objektif pembelajaran

- Cari dan urus pelayan MCP dalam aplikasi.
- Sambungkan pelayan dokumentasi yang dihoskan dan semak hasil alatnya.
- Daftarkan pelayan stdio setempat dengan fail boleh laksana dan argumen.
- Bezakan tetapan pengangkutan, pengesahan dan keserasian protokol.

## Sebelum anda bermula

Anda memerlukan [aplikasi GitHub Copilot](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
akaun yang telah log masuk dan dibenarkan menggunakannya, serta kebenaran untuk menambah pelayan MCP.
Latihan Microsoft Learn memerlukan akses internet. Latihan kalkulator
memerlukan sesi setempat, klon repositori ini dan CPython 3.13.17.
Sumber awan dan kunci API tidak diperlukan.

Untuk latihan setempat, cipta persekitaran maya dan pasang
[kebergantungan sampel kalkulator](../../03-GettingStarted/samples/python/README.md).
Aplikasi mungkin tidak mewarisi persekitaran terminal anda yang telah diaktifkan atau
direktori kerja, jadi catat laluan mutlak kepada boleh laksana Python dan kepada
`mcp_calculator_server.py`.

Langkah-langkah ini mengikuti [arahan penyesuaian aplikasi](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Tangkapan skrin menunjukkan susun atur yang lebih lama. Antara muka aplikasi semasa dan sambungannya
ke pelayan ini belum diuji di sini, jadi label dan gesaan mungkin berbeza.
Jika anda dihalang oleh dasar organisasi, minta bantuan pentadbir anda.

## Langkah 1: Cari kawalan MCP

1. Dalam bar sisi aplikasi, pilih **Sesuaikan**, kemudian **MCP**.
2. Semak imbas pelayan yang tersedia atau pilih pilihan untuk menambah pelayan tersuai.
3. Untuk mengurus pelayan yang telah dipasang, buka **Dipasang**.

Pelayan MCP yang dikonfigurasikan melalui repositori dan CLI juga tersedia untuk aplikasi,
menurut arahan rasmi. Semak skop konfigurasi sebelum
mengubahnya: pemasangan peribadi dan pelayan yang ditakrifkan dalam repositori bukan
tetapan yang sama. Jangan salin tetapan VS Code ke dalam aplikasi atau anggap setiap klien
menggunakan skema konfigurasi yang sama.

Semak penerbit, sumber, akses yang diminta dan arahan pelancaran pelayan
sebelum pemasangan. Pelayan tempatan menjalankan kod pada mesin yang melancarkannya.
Hanya dayakan alat yang diperlukan untuk latihan dan semak kebenaran alat sebelum
membenarkan pelaksanaan. Jangan anggap bahawa menambah pelayan memberikan akses tanpa sekatan
atau bahawa setiap versi aplikasi memerlukan dimulakan semula; semak statusnya dan sebarang arahan untuk memuat
semula.

## Langkah 2: Sambungkan Microsoft Learn

Pelayan [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
mencari dokumentasi rasmi dan mendapatkan artikel serta sampel kod. Titik akhir terbitannya
menggunakan HTTP Boleh Strim dan tidak memerlukan pengesahan.
HTTP Boleh Strim boleh memulangkan respons sebagai strim peristiwa. Peristiwa dihantar pelayan
(SSE) ialah format yang digunakan untuk strim sedemikian; pengangkutan SSE yang lebih lama ialah satu
pilihan yang berasingan.

1. Dalam **Sesuaikan** > **MCP**, cari Microsoft Learn. Jika ia disenaraikan, pilih
   dan semak gesaan pemasangan. Jika ia tidak disenaraikan, tambah
   pelayan tersuai menggunakan nilai ini:

   | Tetapan | Nilai |
   | --- | --- |
   | Nama | `Microsoft Learn` |
   | Pengangkutan | HTTP (Streamable HTTP), bukan pengangkutan SSE lama |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Pengesahan | Tiada; jangan tambah kelayakan |

2. Sahkan titik akhir dan lengkapkan pemasangan. Dalam **Dipasang**, periksa
   status sambungan dan sebarang ralat yang dilaporkan.
3. Dalam sembang yang menyediakan pelayan itu, hantar:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Periksa seruan alat, argumennya dan pautan dokumentasi yang dipulangkan
   Jawapan daripada model tanpa hasil alat bukan bukti bahawa
   sambungan ini berfungsi. Jika alat itu tidak tersedia, periksa status pelayan,
   sekatan dasar dan ralat, bukannya menganggap jawapan itu sebagai kejayaan.

Titik akhir telah memulangkan hasil menggunakan semakan legasi `2025-03-26` revisi.
Sokongannya terhadap `2026-07-28` belum dipastikan; carian yang berjaya
tidak membuktikan revisi yang digunakan oleh apl anda.

Membuka titik akhir dalam pelayar bukanlah ujian MCP. Dokumentasi Learn
menyatakan bahawa akses melalui pelayar mungkin memulangkan HTTP 405. Sambungan yang gagal juga bukan
alasan untuk melumpuhkan pengesahan TLS atau menambahkan kelayakan pada titik akhir awam ini.

## Langkah 3: Sambungkan pelayan stdio anda sendiri

Gunakan [kalkulator Python](../../03-GettingStarted/samples/python/README.md).
Ia menyediakan `add`, `subtract`, `multiply`, dan `divide`, dan tidak memerlukan kunci API
atau pangkalan data.

1. Dalam terminal, tukar ke `03-GettingStarted/samples/python` dalam klon anda,
   aktifkan persekitaran maya yang diterangkan dalam README contoh, kemudian jalankan:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Arahan yang sama berfungsi pada macOS dan Linux selepas persekitaran diaktifkan.
   Jangkakan `1 passed`. Ujian ini memulakan kalkulator dengan pilihan Python `-u` untuk output tanpa penimbal
   Ia menguji kalkulator melalui stdio, bukan sambungannya
   ke aplikasi. Selesaikan sebarang kegagalan kebergantungan atau ujian sebelum meneruskan.
2. Dalam **Customize** > **MCP**, tambahkan pelayan tersuai dengan tetapan berikut.
   Nama medan yang tepat bergantung pada versi aplikasi; tangkapan skrin lama di bawah
   menamakan pengangkutan stdio **Setempat**.

   | Tetapan | Nilai |
   | --- | --- |
   | Nama | `Calculator` |
   | Pengangkutan | stdio (Setempat), bukan HTTP atau SSE legasi |
   | Perintah | Laluan mutlak ke boleh laku Python dalam persekitaran maya anda |
   | Argumen | `-u`, kemudian laluan mutlak ke `mcp_calculator_server.py`, sebagai dua argumen |
   | Pemboleh ubah persekitaran | Tiada yang diperlukan oleh contoh ini |

   Contohnya, pada Windows perintahnya mungkin
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   dan argumen skripnya mungkin
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Gantikan kedua-duanya dengan laluan sebenar anda. Jika laluan mengandungi ruang, pastikan
   boleh laku diasingkan daripada argumennya. Masukkan `-u` sebelum laluan skrip,
   dan kekalkan laluan skrip sebagai satu argumen dengan menggunakan peraturan kemasukan argumen borang itu.
   Ini mengkonfigurasikan proses pelayan aplikasi secara berasingan daripada ujian.

   ![Tangkapan skrin borang pelayan tersuai lama yang menunjukkan pengangkutan Setempat, perintah, argumen dan pemboleh ubah persekitaran.](../../../../translated_images/ms/config-stdio.7f605ca4d41a23a1.webp)

   Pemegang tempat pelayan sistem fail dalam tangkapan skrin bukan nilai untuk latihan kalkulator ini.
   Hos memulakan proses stdio; jangan mulakan pendengar HTTP yang berasingan atau masukkan URL.
   Di luar Windows, pilih boleh laku Python persekitaran maya anda
   untuk sistem pengendalian tersebut.

3. Simpan konfigurasi dan periksa status pelayan serta alat yang didedahkan.
4. Dalam sembang yang menyediakan pelayan itu, hantar:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Sahkan bahawa `add` panggilan benar-benar dijalankan dengan argumen tersebut dan
   mengembalikan `8`Jika mahu, ulangi dengan `divide`, menggunakan `a=10` dan `b=0`, untuk
   memeriksa ralat alat dan bukannya mentafsirkannya sebagai hasil yang sah.

Untuk stdio, stdout membawa mesej MCP. Diagnostik pelayan sepatutnya dihantar ke stderr
sebaliknya. Proses yang menunggu input MCP dalam terminal tidak membuktikan kegagalan atau
kejayaan; gunakan klien MCP untuk menyemak penemuan, penyenaraian dan pemanggilan.

Sambungan apl-ke-kalkulator dan paparan ralatnya belum
diuji di sini. Ujian kendiri itu tidak membuktikan versi yang akan digunakan oleh apl yang
dipasang pada peranti anda.

## Langkah 4: Konfigurasikan pengesahan dan pemboleh ubah persekitaran

Bagi pelayan HTTP yang memerlukan pengesahan, ikuti panduan daripada penyedia
perkhidmatannya. Utamakan aliran log masuk OAuth yang disokong oleh hos apabila penyedia
memerlukan OAuth, protokol untuk memberikan akses terhad kepada perkhidmatan. ID klien OAuth
mengenal pasti klien; ia bukan token akses
dan memasukkannya sahaja tidak melengkapkan pemberian kuasa.

Jika penyedia secara jelas memerlukan pengepala kunci API, masukkannya hanya dalam
konfigurasi pelayan yang dimaksudkan dan pastikan cara hos menyimpannya. Jangan tampal
token ke dalam gesaan, tangkapan skrin, kod sumber atau konfigurasi yang dikongsi. Gunakan
HTTPS untuk titik akhir jauh; pastikan sebarang pendengar HTTP pembangunan terikat pada
loopback pada mesin yang menjalankan klien.

![Tangkapan skrin borang pelayan HTTP lama yang memaparkan URL, pengepala dan medan ID klien OAuth pilihan.](../../../../translated_images/ms/config-http.b30537274d2c549a.webp)

Borang lama ini menggambarkan medan khusus pengangkutan, bukan sokongan yang disahkan
untuk aliran OAuth setiap penyedia. Penyimpanan kelayakan, pendaftaran OAuth,
penyegaran token dan sambungan yang diautentikasi belum diuji di sini.

Untuk stdio, berikan pemboleh ubah persekitaran yang diperlukan kepada proses anak dan bukannya meletakkan rahsia dalam argumen perintahnya.
Jangan anggap pemboleh ubah sewenang-wenangnya daripada shell interaktif akan diwarisi.
Kalkulator tidak memerlukan rahsia.
Semak kebenaran pelayan walaupun tiada kelayakan diperlukan.

## Semak keserasian protokol secara berasingan

Ini [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
ialah garis dasar, bukan dakwaan menyeluruh tentang setiap hos dan perkhidmatan luaran.

- [Penerapan Versi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  setiap permintaan moden membawa metadata protokol; tiada `initialize`
  proses jabat tangan. Pelayan melaksanakan `server/discover`, yang boleh digunakan oleh klien untuk
  mengetahui versi dan keupayaan yang disokong.
- [HTTP Boleh Strim](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  permintaan menggunakan POST, pengepala versi dan kaedah, serta metadata permintaan yang sepadan.
  `tools/call` juga memerlukan `Mcp-Name`. Sesi protokol dan strim GET SSE lama
  telah dialih keluar. Respons permintaan masih boleh berupa strim SSE.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  proses anak setempat berkomunikasi melalui stdin dan stdout. Memilih stdio
  tidak dengan sendirinya memilih protokol moden.

Pilihan legasi **SSE** bukanlah pilihan pengangkutan yang sama dengan respons SSE terhadap permintaan
HTTP boleh distrim. Gunakannya hanya apabila sengaja menyambungkan perkhidmatan legasi
dengan klien yang serasi. Catat sebarang sambungan legasi sebagai legasi,
bukan sebagai bukti keserasian moden.

Ujian kendiri kalkulator menyemak penemuan dan panggilan moden; ia tidak
membuktikan revisi yang dipilih oleh aplikasi. Untuk sambungan anda sendiri, catat host
build, versi pelayan, pengangkutan, revisi protokol yang diperhatikan, argumen alat,
serta hasil atau ralat. Versi SDK dan penunjuk sambungan hijau bukan bukti melalui wayar
sebenar.

## Penyelesaian masalah

| Gejala | Perkara yang perlu diperiksa |
| --- | --- |
| Microsoft Learn tidak disenaraikan | Tambahkannya sebagai pelayan HTTP tersuai menggunakan URL di atas; semak dasar organisasi dan akses rangkaian anda. |
| Kalkulator tidak dapat dimulakan | Semak laluan mutlak Python dan skrip, pengangkutan stdio yang dipilih, serta sama ada kebergantungan dipasang dalam persekitaran Python tersebut. Jalankan arahan pytest sekali lagi. |
| Ujian kalkulator tamat masa pada `server/discover` | Semak versi Python dan SDK anda, kemudian ulangi ujian. Ujian itu memulakan pelayan dengan `-u`; jika masih gagal, catat ralat tersebut dan jangan menganggap sambungan berfungsi. |
| Sambungan kalkulator apl tamat masa | Semak bahawa `-u` mendahului laluan skrip dalam argumen pelayan apl. Jika sambungan masih gagal, periksa status dan ralat pelayan. |
| Alat itu tidak tersedia dalam sembang | Semak status pelayan dan alat yang didayakan dalam **Dipasang**, kemudian semak sebarang gesaan kebenaran atau ralat. Pastikan sembang menggunakan persekitaran tempat pelayan tersedia. |
| Respons tidak mengandungi panggilan alat | Minta secara jelas alat yang dinamakan dan periksa panggilannya. Jangan anggap jawapan tanpa bantuan alat sebagai sambungan yang berjaya. |
| Pembahagian dengan sifar mengembalikan ralat | Ini memang dijangka: sampel ini menolak pembahagi sifar. Cuba pembahagi bukan sifar untuk mendapatkan hasil yang berjaya. |

Jangan nyahdayakan pengesahan TLS atau berkongsi kelayakan untuk mengatasi ralat.

## Ringkasan

Anda telah mempelajari cara mengkonfigurasi pelayan HTTP yang dihoskan dan pelayan stdio setempat,
kemudian membezakan pemanggilan alat sebenar daripada jawapan yang belum disahkan. Pastikan
pengesahan, kebenaran alat dan keserasian protokol disemak secara berasingan
apabila menyambungkan perkhidmatan anda sendiri.

Sebagai semakan terakhir, jelaskan sebab `add` keputusan yang berjaya tidak membuktikan bahawa aplikasi
menggunakan `2026-07-28`: sambungan lama yang serasi boleh menghasilkan keputusan yang sama.
Apabila selesai, nyahdayakan atau alih keluar pelayan kalkulator dalam **Sesuaikan** >
**Dipasang** jika anda tidak lagi memerlukannya.

Kembali ke [gambaran keseluruhan modul](../README.md#finish-the-journey) untuk memilih
projek seterusnya atau berkongsi perkara yang telah anda pelajari.

## Sumber tambahan

- [Sesuaikan aplikasi GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Rujukan konfigurasi repositori aplikasi](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Menggunakan `.github/github-app.yml` untuk tetapan repositori aplikasi; jangan anggap ia ialah
  skema konfigurasi pelayan MCP.
- [Pelayan MCP Microsoft Learn](https://learn.microsoft.com/en-us/training/support/mcp)
- [Saluran komunikasi komuniti MCP](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->