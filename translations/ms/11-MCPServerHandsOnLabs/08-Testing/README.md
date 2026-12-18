# Pengujian dan penyahpepijatan

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector pilihan **2.18.0**.
Direktori [ujian](../../../../11-MCPServerHandsOnLabs/solution/tests) ialah sumber boleh laksana, bukannya pseudokod.
Peruntukkan 45–90 minit, tidak termasuk persediaan. Lengkapkan
[pembangunan alat](../06-Tools/README.md) dan
[persediaan luar talian](../solution/README.md#run-without-external-services).
Pemeriksaan pangkalan data langsung dan penyedia memerlukan perkhidmatan pilihan dalam makmal 04
dan 07; anda masih boleh melengkapkan laluan luar talian tanpanya.

## Objektif pembelajaran

- Laksanakan suite ujian unit dan integrasi.
- Pilih sempadan ujian alat//pangkalan data yang sesuai.
- Nyahpepijat kegagalan protokol, aplikasi, pangkalan data dan penyedia.
- Sahkan prestasi di bawah beban yang realistik.
- Pantau hasil dengan telemetri yang boleh diambil tindakan.
- Automatikkan pemeriksaan deterministik dalam CI.

## Jalankan suite luar talian

Daripada `solution`, selepas memasang `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Fail ujian | Bukti | Tidak membuktikan |
| --- | --- | --- |
| `test_protocol.py` | penghalaan pelayan/klien rasmi sebenar, semua alat, susunan senarai yang deterministik, MRTR, pengesahan, gedung yang dinafikan, ralat kebergantungan | Pelaksanaan dasar pangkalan data |
| `test_stdio.py` | Pengangkutan subproses JSON-RPC sebenar, penemuan, `resultType`, ralat versi, ralat sumber tiada, MRTR, pengelogan stderr tanpa pemberitahuan log protokol | Kebenaran HTTP atau saling kendali hos |
| `test_database.py` | Tetapan setempat transaksi, pengikatan parameter, rollback/kontrak keluaran | Penguatkuasaan RLS oleh PostgreSQL |
| `test_embeddings.py` | Klien HTTP sebenar dengan pengangkutan yang disuntik, penggunaan/badan/kontrak khalayak, ralat penyedia | Permintaan Foundry langsung |
| `test_documents.py` | Pernyataan sasaran semasa, sintaks Python/SQL, bentuk JSON, petikan sumber, pautan setempat | Awan/tingkah laku masa jalan konfigurasi |
| `test_live_database.py` | RLS peranan terhad sebenar dan penggunaan semula pool apabila dikonfigurasi | HA awan atau skala pengeluaran |

Stub ujian melaksanakan antara muka repositori/penyedia luaran. Aplikasi ini
tidak mengandungi mod mock atau bendera pintasan. Abah-abah wayar menjalankan
akar komposisi khusus ujian dengan pendaftaran alat yang sama dan SDK sebenar.

## Periksa tingkah laku berbilang perjalanan pergi balik

Ujian MRTR manual memeriksa `InputRequiredResult`perantaraan, mengesahkan
bentuk skema kaedah/dan mencuba semula dengan `ElicitResult`. Ujian ini juga mencuba respons gedung
tanpa kebenaran serta hasil penolakan/dan pembatalan. Ujian JSON-RPC
memerhatikan aliran yang sama melalui paip stdio sebenar.

Klien ujian menggunakan mod semasa dan menghantar secara jelas `server/discover`,
mengesahkan serta menggunakan respons, dan menyemak versi protokol yang dipilih.
Ujian regresi menjalankan titik masuk klien sampel melalui penghalaan SDK sebenar
dan mewajibkan permintaan penemuan walaupun cache penemuan sintetik mod tetap digunakan.
Ia tidak memulakan sesi legasi atau membuat kesimpulan tentang sokongan protokol berdasarkan
versi pakej semata-mata.
`input_required` ialah hasil perantaraan, bukannya laporan lengkap yang berjaya.

## Sahkan PostgreSQL sebenar secara berasingan

Sediakan dan isikan pangkalan data khusus seperti yang diterangkan dalam
[makmal 04](../04-Database/README.md). Tetapkan `TEST_DATABASE_URL` kepada pengguna log masuk masa jalan
yang terhad, kemudian jalankan:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Ujian ini tidak pernah mencipta atau memadam pangkalan data. Ia tidak menganggap pengguna super atau
`BYPASSRLS` kelayakan sebagai bukti yang sah. Ujian ini menggunakan pool satu sambungan untuk
menguji penggunaan semula konteks, mengesahkan jumlah Seattle dan/Redmond yang diketahui, menyemak penolakan tanpa konteks
memaksa rollback, dan mencuba penulisan yang dilarang.

Tanpa DSN itu, pytest melangkau pemeriksaan langsung. Suite selebihnya tidak
membuktikan bahawa PostgreSQL menguatkuasakan RLS. Gunakan pangkalan data sementara yang telah diisi, bukannya
kelayakan pengeluaran.

## Nyahpepijat mengikut sempadan

Mulakan dengan `test_protocol.py` untuk tingkah laku perniagaan, kemudian `test_stdio.py` untuk
pembingkaian/bersiri. Bagi kegagalan langsung, semak sambungan pangkalan data menggunakan
log masuk terhad sebelum melancarkan hos MCP. Sahkan konfigurasi penyedia
secara berasingan menggunakan alat yang diluluskan dan log yang dinyahkenal pasti.

Gunakan titik henti dalam `operation`, transaksi repositori dan penyesuai
penyedia. Log nama alat, hasil dan tempoh, bukan nilai input atau token akses.
Pastikan stderr kelihatan kepada operator; jangan sekali-kali tambah panggilan diagnostik `print` pada
stdout pelayan stdio.

Pelayan mencatat log melalui modul Python `logging` ke stderr. Pengelogan protokol MCP
tidak digunakan lagi pada 2026-07-28, jadi sampel ini tidak memanggil pembantu
pemberitahuan log SDK. Ujian wayar menyemak bahawa permintaan yang membekalkan
kunci `io.modelcontextprotocol/logLevel` masih tidak menerima
`notifications/message`pemberitahuan log, bahawa baris log operator muncul pada stderr, dan
bahawa stdout kekal sebagai JSON-RPC tulen. Ujian ini tidak memanggil kaedah
aras log kekal yang telah dibuang. Jalankan suite dengan amaran dianggap sebagai ralat untuk membuktikan aplikasi tidak menggunakan
sebarang pembantu SDK yang tidak digunakan lagi:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Reka bentuk ujian beban yang bermakna

Kependaman ialah tempoh masa yang diambil oleh permintaan. Kependaman p95 ialah nilai yang tidak melebihi
95% kependaman permintaan yang diperhatikan. Tugas integrasi berterusan (CI)
menjalankan pemeriksaan secara automatik apabila terdapat perubahan.

Gunakan data sintetik dan identiti beban yang berasingan. Tingkatkan keserentakan secara berperingkat,
sambil mengekalkan korpus pertanyaan/tetap. Ukur kependaman p50/p95/p99, kadar tamat masa
menunggu pool, CPU pangkalan data/I/O, pendikitan penyedia dan
ketepatan merentas gedung. Sertakan pembatalan, ralat penyedia 429/dan 5xx, cache sejuk, serta satu pertanyaan perlahan
ketika gedung lain sedang aktif.

Nyatakan saiz set data, had pool, konfigurasi indeks, perkakasan/dan aras perkhidmatan,
campuran permintaan dan tempoh yang diperhatikan. Gelung alat mock yang pantas ialah penanda aras mikro penghalaan,
bukannya hasil daya pemprosesan pengeluaran atau pengasingan penyewa.

## Kontrak CI

CI patut menggunakan CPython 3.13.17, memasang `solution/requirements-test.txt`, dan menjalankan
`python -m pytest -q` daripada `solution`. Gagalkan tugas jika kod keluar bukan sifar.
Tiada kelayakan langsung diperlukan untuk pemeriksaan lalai. Hadkan kelayakan integrasi
kepada tugas terlindung yang dipilih secara pilihan; jangan dedahkannya kepada kod yang tidak dipercayai.

Binaan bekas, penggunaan awan dan interaksi UI ialah pemeriksaan berasingan
dan bukan andaian yang terikat pada ujian unit yang lulus.

## Uji

Masukkan gedung yang salah ke dalam permintaan khusus ujian dan respons penyedia yang cacat
ke dalam pengangkutan mock. Pastikan setiap satu gagal pada sempadan yang dijangkakan.
Kemudian buang perubahan itu dan jalankan semula. Catatkan bukti yang diperlukan
untuk menyemak setiap kebergantungan luaran dalam persekitaran sebenar.

Semak pemahaman anda: lulus `test_database.py` menunjukkan kontrak transaksi
mock, bukannya penguatkuasaan RLS sebenar. Ujian pangkalan data langsung yang dikonfigurasikan
diperlukan untuk menyemak dasar itu sendiri.

## Perkara yang dipelajari

Ujian hanya membuktikan sifat pada sempadan yang dilaksanakannya.
[Sebelumnya: carian semantik](../07-Semantic-Search/README.md) |
[Seterusnya: integrasi VS Code](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->