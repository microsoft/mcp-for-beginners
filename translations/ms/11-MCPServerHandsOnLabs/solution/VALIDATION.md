# Bukti pengesahan

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tarikh pengesahan: **2026-12-03 UTC**. Persekitaran: Windows x64, terpencil
**CPython 3.13.17** persekitaran maya, rasmi **mcp 2.3.0**.

## Ulang semula pemeriksaan

Daripada `11-MCPServerHandsOnLabs/solution`, gunakan:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Persekitaran maya dicipta menggunakan jurubahasa CPython 3.13.17 yang dipilih.
Kebergantungan berjaya dipasang menggunakan pip biasa dan
pengesahan sijil selepas jabat tangan TLS muat turun pakej uv gagal.
Tiada pakej global atau bendera pintasan TLS digunakan.

## Bukti yang diperhatikan

| Pemeriksaan | Keputusan dan batasan |
| --- | --- |
| Pemulihan kebergantungan | LULUS dalam persekitaran terpencil baharu menggunakan keperluan yang dipinkan |
| Suite pytest lalai | LULUS: **39 lulus, 1 dilangkau**, dengan amaran dianggap sebagai ralat (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); tiada lagi amaran penamatan SDK |
| Konsistensi kebergantungan | LULUS: `python -m pip check` melaporkan bahawa tiada keperluan yang rosak |
| Penyusunan Python | LULUS: sumber masa jalan dan ujian berjaya disusun |
| Lint Markdown | LULUS: markdownlint-cli2 0.24.2, 17 fail Markdown, sifar isu; baris jadual yang panjang/kod dikecualikan oleh konfigurasi skop modul |
| Contoh PowerShell | LULUS: semua blok kod PowerShell dihuraikan dengan penghurai PowerShell asli; arahan luaran tidak dilaksanakan semata-mata kerana ia berjaya dihuraikan |
| Penghalaan alat SDK rasmi | LULUS untuk kesemua lima alat, kedua-dua mod carian, pengesahan, stor yang ditolak, pembatalan dan kes ralat kebergantungan; penemuan wayar eksplisit mengesahkan/respons pelayan diterima pakai dan versi yang dipilih ditegaskan |
| JSON-RPC Stdio | LULUS: penemuan, jenis hasil yang diperlukan, ralat versi tidak disokong `-32022`, ralat sumber tiada `-32602`, MRTR, log operator pada stderr, dan tiada pemberitahuan log protokol walaupun `logLevel` dibekalkan |
| Batasan pangkalan data | LULUS dengan kumpulan sambungan yang disuntik: konteks penyewa setempat transaksi, nilai SQL terikat, pengembalian/pelepasan apabila berlaku ralat dan pembatalan |
| Batasan penyedia | LULUS dengan klien HTTP sebenar dan pengangkutan yang disuntik: pelaksanaan, skop, badan permintaan, pengesahan vektor dan kegagalan yang dinyahdedahkan |
| Contoh dokumen | Petikan sumber Python dan SQL/semakan bentuk sintaks konfigurasi dijalankan dalam suite pytest lalai; ini bukan pelaksanaan perkhidmatan luaran/Pemeriksa 2.17.0 |
| LULUS: versi moden | dan `tools/list` untuk kesemua lima alat terhadap aplikasi stdio sebenar `tools/call` penghala dengan kebergantungan luaran untuk ujian sahaja/Pemeriksa dibina daripada sumber keluaran rasmi 2.17.0 di |

, menggunakan Node.js
`2069a1a4d8c777360621f4c90c04017012bd5fae`Ini ialah **26.14.0**.
bukti saling kendali binaan sumber **bukan dakwaan bahawa artifak npm**, yang diterbitkan telah dipasang. Seruan CLI menggunakan jurubahasa Python aplikasi dan
, dan
. Setiap alat kemudian dipanggil dengan
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`nya
`--connect-timeout 15000`, serta `--method tools/call`,
nya `--tool-name`yang eksplisit `--tool-args-json`.

SDK menandakan pembantu pemberitahuan lognya sebagai usang (SEP-2577).
Aplikasi tidak lagi memanggilnya: alat laporan merekodkan bilangan baris yang telah disanitasi
melalui modul `logging` Python ke stderr. Sebelum perubahan ini, suite
mengeluarkan empat `MCPDeprecationWarning` mesej daripada panggilan pembantu; dengan
amaran dianggap sebagai ralat, kini ia lulus dengan bersih. Ujian wayar stdio menegaskan
bahawa tiada `notifications/message` dihantar walaupun permintaan membekalkan
`io.modelcontextprotocol/logLevel`, bahawa baris stderr muncul, dan tiada
mutasi tahap log berterusan wujud.

### Pengesahan semula perubahan log pada 2026-12-04

Suite dijalankan semula pada 2026-12-04 UTC dengan CPython 3.13.17 dan versi yang dipinkan
`mcp 2.3.0`. `httpx2` diselesaikan kepada **2.16.2** dan bukannya versi yang dipinkan
**2.17.0**: indeks pakej yang boleh dicapai berhenti pada 2.16.2 dan hos fail PyPI
gagal melakukan jabat tangan TLS dari mesin itu. `mcp 2.3.0` hanya memerlukan
`httpx2>=2.10.0`, tetapi versi tepat **pin 2.17.0 TIDAK DISAHKAN** di sini. Tiada
bendera pintasan TLS atau pemasangan global digunakan. Pemeriksa **tidak** dijalankan semula untuk
perubahan log ini; bukti Pemeriksa di atas mendahuluinya.

## Regresi penemuan mod tetap

SDK 2.3.0 memuatkan awal penemuan sintetik untuk `Client(mode="2026-07-28")`;
`session.discover()` boleh mengembalikannya tanpa menghantar permintaan. Sampel dan
ujian protokol kini memanggil `send_discover("2026-07-28")`, mengesahkan respons mentah
sebagai `DiscoverResult`, menerimanya pakai, dan menyemak `session.protocol_version`.

Regresi titik masuk sampel baharu gagal dengan klien asal:
ia tidak mengesan sebarang permintaan penemuan. Ia lulus dengan klien yang diperbetulkan melalui
penghalaan SDK sebenar. Pemeriksaan protokol, stdio dan dokumen yang disasarkan menghasilkan
**24 lulus** (pada masa itu dengan empat amaran pembantu log SDK, yang kini telah dibuang):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Suite penuh dijalankan semula dengan hasil di atas. Bukti Pemeriksa terdahulu
kekal berasingan; Pemeriksa tidak dijalankan semula untuk pembetulan klien Python ini.

## Tidak disahkan secara jelas

- **PostgreSQL langsung/pgvector/RLS:** tiada pangkalan data ujian berbenih yang dikonfigurasikan.
  `test_live_database.py` dilangkau secara jelas tanpa `TEST_DATABASE_URL`.
  Mock dan penghurai SQL tidak dikira sebagai bukti RLS.
- **Foundry:** tiada titik akhir langsung, pelaksanaan atau bukti kelayakan Azure; pengingesan sebenar,
  kebenaran penyedia, kualiti keserupaan, kependaman dan tingkah laku kuota belum disahkan.
- **VS Code:** tiada interaksi desktop atau ujian saling kendali binaan hos yang tepat.
- **Bekas:** tiada binaan Docker/dijalankan atau pengesahan platform/imej asas.
- **Awan:** tiada pelaksanaan Azure atau ujian get laluan pelayan kebenaran HTTP/,
  failover HA PostgreSQL/, penerimaan Application Insights atau pengukuran kos awan.
- **Beban/sandaran:** tiada penanda aras skala pengeluaran atau ujian/pemulihan sandaran langsung.

Ini ialah latihan penerimaan luaran dengan prasyarat yang jelas, bukannya sebab
untuk membiarkan aplikasi MCP yang boleh dijalankan menggunakan protokol yang lebih lama. Peta sumber
[pelajaran/membezakan](../README.md) pelaksanaan daripada kerja berpandu
operator.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->