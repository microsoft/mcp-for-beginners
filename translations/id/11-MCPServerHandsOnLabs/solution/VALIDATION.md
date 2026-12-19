# Bukti validasi

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tanggal validasi: **2026-12-03 UTC**. Lingkungan: Windows x64, terisolasi
**CPython 3.13.17** lingkungan virtual, dengan **mcp 2.3.0 resmi**.

## Mengulangi pemeriksaan

Dari `11-MCPServerHandsOnLabs/solution`, gunakan:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Lingkungan virtual dibuat menggunakan interpreter CPython 3.13.17
yang dipilih. Dependensi berhasil diinstal dengan pip biasa dan
verifikasi sertifikat setelah jabat tangan TLS pengunduhan paket uv gagal.
Tidak ada paket global atau flag untuk melewati TLS yang digunakan.

## Bukti yang diamati

| Pemeriksaan | Hasil dan batasan |
| --- | --- |
| Pemulihan dependensi | LULUS di lingkungan terisolasi baru menggunakan persyaratan yang dipatok versinya |
| Rangkaian pytest bawaan | LULUS: **39 lulus, 1 dilewati**, dengan peringatan diperlakukan sebagai error (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); tidak ada lagi peringatan penghentian penggunaan SDK |
| Konsistensi dependensi | LULUS: `python -m pip check` melaporkan tidak ada persyaratan yang bermasalah |
| Kompilasi Python | LULUS: kode sumber runtime dan pengujian berhasil dikompilasi |
| Pemeriksaan lint Markdown | LULUS: markdownlint-cli2 0.24.2, 17 file Markdown, tanpa masalah; tabel panjang/baris kode dikecualikan oleh konfigurasi cakupan modul |
| Contoh PowerShell | LULUS: semua blok PowerShell berhasil diurai oleh parser PowerShell native; perintah eksternal tidak dijalankan hanya karena berhasil diurai |
| Perutean alat SDK resmi | LULUS untuk kelima alat, kedua mode pencarian, validasi, penyimpanan yang ditolak, pembatalan, dan kasus error dependensi; penemuan eksplisit pada wire memvalidasi/bahwa respons server diterapkan dan versi yang dipilih ditegaskan |
| JSON-RPC Stdio | LULUS: penemuan, tipe hasil yang diwajibkan, error versi yang tidak didukung `-32022`, error sumber daya yang tidak ada `-32602`, MRTR, pencatatan log operator di stderr, serta tidak ada notifikasi log protokol meskipun `logLevel` disediakan |
| Batas database | LULUS dengan pool yang diinjeksi: konteks tenant lokal transaksi, nilai SQL terikat, rollback/pelepasan saat terjadi error dan pembatalan |
| Batas penyedia | LULUS dengan klien HTTP nyata dan transport yang diinjeksi: deployment, cakupan, isi permintaan, validasi vektor, dan kegagalan yang disamarkan |
| Contoh dokumen | Cuplikan kode sumber Python dan SQL/pemeriksaan bentuk sintaks konfigurasi dijalankan dalam rangkaian pytest bawaan; ini bukan eksekusi layanan eksternal/pemeriksaan bentuk sintaks dijalankan dalam rangkaian pytest bawaan; ini bukan eksekusi layanan eksternal |
| Inspector 2.17.0 | LULUS: modern `tools/list` dan `tools/call` untuk kelima alat terhadap router aplikasi stdio nyata/dengan dependensi eksternal khusus pengujian |

Inspector dibuat dari sumber rilis resmi 2.17.0 di
`2069a1a4d8c777360621f4c90c04017012bd5fae`, menggunakan Node.js **26.14.0**.
Ini adalah **bukti interoperabilitas build dari sumber**, bukan klaim bahwa
artefak npm yang dipublikasikan telah diinstal. Pemanggilan CLI menggunakan interpreter Python aplikasi dan
serta
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, dan
`--connect-timeout 15000`. Setiap alat kemudian dipanggil dengan `--method tools/call`,
dengan `--tool-name`, serta secara eksplisit `--tool-args-json`.

SDK menandai fungsi pembantu notifikasi lognya sebagai usang (SEP-2577). Aplikasi
tidak lagi memanggilnya: alat laporan mencatat jumlah baris yang telah disanitasi
melalui `logging` modul Python ke stderr. Sebelum perubahan ini, rangkaian pengujian
mengeluarkan empat `MCPDeprecationWarning` pesan dari pemanggilan fungsi pembantu; dengan
peringatan diperlakukan sebagai error, kini pengujian berhasil dengan bersih. Pengujian wire stdio menegaskan
bahwa tidak ada `notifications/message` yang dikirim meskipun permintaan menyertakan
`io.modelcontextprotocol/logLevel`, baris stderr muncul, dan tidak ada
mutasi tingkat log yang persisten.

### Validasi ulang perubahan pencatatan log pada 2026-12-04

Rangkaian pengujian dijalankan ulang pada 2026-12-04 UTC dengan CPython 3.13.17 dan paket yang dipatok versinya
`mcp 2.3.0`. `httpx2` terselesaikan ke **2.16.2** alih-alih versi yang dipatok
**2.17.0**: indeks paket yang dapat dijangkau hanya menyediakan hingga 2.16.2 dan host file PyPI
gagal melakukan jabat tangan TLS dari mesin tersebut. `mcp 2.3.0` hanya memerlukan
`httpx2>=2.10.0`, tetapi versi tepat **2.17.0 yang dipatok BELUM TERVERIFIKASI** di sini. Tidak ada
flag untuk melewati TLS atau instalasi global yang digunakan. Inspector **tidak** dijalankan ulang untuk
perubahan pencatatan log ini; bukti Inspector di atas berasal dari sebelum perubahan tersebut.

## Regresi penemuan mode tetap

SDK 2.3.0 memuat terlebih dahulu penemuan sintetis untuk `Client(mode="2026-07-28")`;
`session.discover()` dapat mengembalikannya tanpa mengirim permintaan. Contoh dan
pengujian protokol kini memanggil `send_discover("2026-07-28")`, memvalidasi respons mentah
sebagai `DiscoverResult`, menerapkannya, dan memeriksa `session.protocol_version`.

Regresi titik masuk contoh yang baru gagal terhadap klien asli:
regresi tersebut tidak mendeteksi permintaan penemuan. Pengujian berhasil dengan klien yang telah diperbaiki melalui
perutean SDK nyata. Pemeriksaan protokol terfokus, stdio, dan dokumen menghasilkan
**24 lulus** (saat itu dengan empat peringatan dari fungsi pembantu log SDK, yang kini telah dihapus):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Rangkaian lengkap dijalankan ulang dengan hasil di atas. Bukti Inspector sebelumnya
tetap independen; Inspector tidak dijalankan ulang untuk koreksi klien Python ini.

## Belum diverifikasi secara eksplisit

- **PostgreSQL langsung/pgvector/RLS:** tidak ada database pengujian berisi data awal yang dikonfigurasi.
  `test_live_database.py` dilewati secara eksplisit tanpa `TEST_DATABASE_URL`.
  Mock dan parser SQL tidak dianggap sebagai bukti RLS.
- **Foundry:** tidak ada endpoint langsung, deployment, atau kredensial Azure; pemasukan data nyata,
  otorisasi penyedia, kualitas kemiripan, latensi, dan perilaku kuota belum diverifikasi.
- **VS Code:** tidak ada interaksi desktop atau pengujian interoperabilitas build host yang tepat.
- **Kontainer:** tidak ada build Docker/yang dijalankan atau validasi/platform image dasar.
- **Cloud:** tidak ada deployment Azure, pengujian gateway/server otorisasi HTTP,
  failover HA PostgreSQL/, penerimaan Application Insights, atau pengukuran biaya cloud.
- **Beban/cadangan:** tidak ada tolok ukur skala produksi atau pengujian pemulihan/cadangan langsung.

Ini adalah latihan penerimaan eksternal dengan prasyarat yang jelas, bukan alasan
untuk membiarkan aplikasi MCP yang dapat dijalankan menggunakan protokol lama. Peta
[sumber/pelajaran](../README.md) membedakan implementasi dari panduan kerja
operator.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->