# Carian dokumentasi dan pelan kajian dengan MCP

Gunakan SDK Python MCP rasmi untuk mencari dokumentasi dan membina
pelan pembelajaran minggu demi minggu. Kedua-dua senario baris perintah dijalankan terhadap pelayan
MCP setempat yang sebenar secara lalai, tanpa kelayakan atau akses rangkaian selepas pemasangan.
Klien yang sama menyokong titik akhir Streamable HTTP jauh.

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Penyelesaian ini menyokong kes [dokumentasi](../../README.md), iaitu satu
latihan peringkat pertengahan yang dianggarkan mengambil masa 45–90 minit tidak termasuk persediaan. Selesaikan
pengenalan [klien](../../../../03-GettingStarted/02-client/README.md)
dahulu. Klien meminta carian; pelayan setempat menyediakan sejumlah kecil,
set rujukan terpilih. Panduan di bawah menyambung ke pelayan setempat
melalui Streamable HTTP menggunakan `--server`. Tanpa `--server` (atau dengan
`--server demo`), klien memulakan pelayan setempat dan berkomunikasi melalui
input dan output standard (stdio) sebaliknya.

## Prasyarat dan pemasangan

Gunakan Python 3.10 atau lebih baharu. Sampel ini diuji dengan Python 3.13.17 dan
`mcp==2.3.0`. Dari direktori ini:

```shell
python -m venv .venv
```

Aktifkan persekitaran:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Tiada model Azure OpenAI, kelayakan Azure atau penggunaan berbayar diperlukan.

## Mulakan pelayan luar talian

Dari direktori ini, mulakan demo pada loopback dalam terminal yang telah diaktifkan:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Biarkan ia berjalan semasa latihan, dan jalankan arahan klien di bawah dalam satu
terminal kedua yang telah diaktifkan dalam direktori yang sama. Hentikan pelayan dengan Ctrl+C
apabila selesai. Loopback hanya menerima sambungan daripada mesin anda; demo ini
tidak mempunyai pengesahan dan bukan penerapan produksi.

## Senario 1: Cari dokumentasi

Jalankan carian interaktif:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Masukkan `Azure Functions`, `Key Vault`, atau `MCP`; masukkan `exit` atau `quit` untuk berhenti.
Untuk satu pertanyaan tunggal yang boleh dihasilkan semula:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Pelayan `demo_server.py` menyediakan alat `microsoft_docs_search` menggunakan
`MCPServer`. Ia mencari set rujukan terpilih yang kecil dan melabelkan
setiap respons `OFFLINE DEMO`; ia tidak mendakwa mendapatkan kandungan Learn secara langsung.
Topik yang tiada padanan menghasilkan mesej eksplisit "Tiada rujukan setempat yang sepadan".
Bagi perintah pertanyaan tunggal, jangkakan `MCP 2026-07-28: server discovery verified.`
serta satu `OFFLINE DEMO` hasil yang mengandungi URL gambaran keseluruhan Azure Functions.

## Senario 2: Jana pelan pembelajaran

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Abaikan argumen untuk memasukkan topik dan tempoh secara interaktif. Tempoh tersebut ialah
terhad kepada 1–12 minggu untuk mengehadkan permintaan ke pelayan jauh. Klien mencari
asas pada minggu 1, tutorial pada minggu-minggu pertengahan, dan sebuah projek/ulasan pada
minggu terakhir. Pelan satu minggu bermula dengan asas.

Output merangkumi satu bahagian bagi setiap minggu serta kandungan dokumentasi alat,
termasuk sebarang URL sumber. Ini ialah pelan berasaskan carian yang deterministik, **bukan**
jawapan yang dijana LLM atau sukatan pensijilan yang disahkan. Hasil mungkin bertindih
antara minggu; demo luar talian sengaja hanya mempunyai beberapa rujukan. Semak
sumber dan sesuaikan latihan dengan matlamat pembelajaran anda.
Bagi arahan di atas, semak `# Study plan: Azure Functions` dan bahagian
`## Week 1` hingga `## Week 4`. Nilai sifar minggu ditolak sebelum membuat sambungan.

## Penyelesaian masalah

- **`No module named mcp`:** Aktifkan persekitaran maya dan jalankan semula arahan
  pemasangan di atas menggunakan `python` boleh laku yang sama.
- **Pengaktifan disekat dalam PowerShell:** Jalankan
  interpreter persekitaran maya secara langsung dengan `-m pip` untuk pemasangan dan untuk kedua-dua arahan pelayan
  dan klien di atas, dengan menggantikan `python` dengan `.\.venv\Scripts\python.exe`.
- **Tiada rujukan setempat yang sepadan:** Cuba `Azure Functions`, `Key Vault`, atau `MCP`.
  Demo luar talian tidak mencari topik secara sewenang-wenangnya.
- **Penemuan jauh gagal:** Semak URL dan revisi yang disokong oleh penyedia.
  Hanya gunakan `--legacy-server` dengan sengaja untuk titik akhir yang lebih lama; ia tidak
  membuktikan sokongan protokol semasa.
- **Alat carian tiada:** Sahkan bahawa pelayan yang dipilih menyediakan
  `microsoft_docs_search`; bukan semua pelayan MCP menyediakan alat itu.
- **Penemuan stdio setempat tamat masa:** Pada Windows dengan Python 3.13.14 dan
  `mcp==2.3.0`, demo lalai tamat masa semasa `server/discover` dalam satu
  persekitaran. Menetapkan `$env:PYTHONUNBUFFERED = "1"` dalam PowerShell membolehkan
  beberapa panggilan stdio berjaya dalam persekitaran itu, tetapi tidak menghapuskan setiap
  tamat masa. Gunakan [pelayan HTTP gelung balik](#start-the-offline-server) sebaliknya
  jika panggilan masih gagal. Hasil mungkin berbeza mengikut konfigurasi lain.

## Pelayan jauh moden

Pilih titik akhir moden anda sendiri dengan `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Pelayan [luar talian](#start-the-offline-server) di atas ialah satu contoh. Pastikan ia
terikat pada gelung balik; ia tidak mempunyai pengesahan.

Klien menggunakan **MCP 2026-07-28** secara eksplisit. Ia menghantar `server/discover`,
mengesahkan milik pelayan `supportedVersions`, menggunakan hasil itu, menyenaraikan alat, dan
kemudian memanggil `microsoft_docs_search`. Mod tarikh SDK sahaja boleh memulakan penemuan
secara setempat, jadi yang eksplisit `send_discover` penting apabila menyemak pelayan.
Tiada jabat tangan `initialize` . SDK membekalkan metadata bagi setiap permintaan
serta pengepala penghalaan HTTP, termasuk `Mcp-Method` dan `Mcp-Name` untuk panggilan alat.

Penemuan yang ditolak gagal dengan kod keluar proses bukan sifar. Klien tidak pernah
beralih secara automatik kepada versi lebih rendah. Kandungan teks tidak dianggap sebagai JSON; hasil yang hanya berstruktur
disiri, dan ralat alat, hasil kosong serta kandungan bukan teks yang tidak disokong
gagal secara jelas dan bukannya menjadi pelan kajian yang berjaya.

## Microsoft Learn: Kebolehoperasian legasi eksplisit

Pada **3 Disember 2026**, permintaan SDK sebenar kepada
`https://learn.microsoft.com/api/mcp` menghasilkan
`Method 'server/discover' is not available.` Carian langsung dan pelan dua minggu
hanya berjaya dengan kebolehoperasian legasi yang dinyatakan secara jelas, merundingkan **2025-06-18**.
Itu bukan bukti bahawa perkhidmatan luaran menyokong MCP 2026-07-28.

Semua [pemerhatian wayar pada 5 Disember](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
mengekalkan ralat penemuan moden dan jabat tangan legasi yang berasingan/katalog
penyenaraian. Mereka sekali lagi memerhatikan 2025-06-18 tanpa menggunakan sebarang alat. Rakaman ini, yang bertarikh
melengkapi, bukannya menggantikan pemerhatian 3 Disember.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Ini ialah panggilan rangkaian baca sahaja. `--legacy-server` mencetak
revisi sebenar yang dirundingkan ke stderr dan memerlukan titik akhir dipilih secara eksplisit. Gunakannya hanya apabila
anda berniat menguji pelayan luaran yang lebih lama, bukan untuk mengesahkan sokongan moden.
Apabila penyedia menaik taraf, buang bendera itu dan jalankan semula pemeriksaan penemuan ketat.
Tiada kunci API atau akaun Azure diperlukan untuk pertanyaan Learn ini.

## Pengesahan luar talian yang boleh diulang semula

Dari direktori akar repositori, selepas memasang keperluan untuk sampel ini:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Ujian memulakan `MCPServer` instance sebenar, menggunakan yang dipasang `Client`, dan
Ujian HTTP memeriksa permintaan yang benar-benar
dihantar melalui gelung balik: penemuan, penyenaraian alat/panggilan, metadata versi,
`Mcp-Method`, `Mcp-Name`, dan ketiadaan jabat tangan pemulaan atau pengepala sesi
Mereka juga menguji subproses CLI, lalai stdio, mingguan
kandungan, had input dan penyebaran ralat. Mereka tidak menghubungi perkhidmatan awan.

Ujian luar talian tidak membuktikan bahawa VS Code, penyedia yang diautentikasi atau
pengerahan awan pihak ketiga menyokong semakan sasaran.

## Senario 3: Dokumentasi dalam editor

Untuk persediaan Copilot natif, lihat `mcpServers` contoh dalam
[panduan dalam editor](../scenario3/README.md). Fail
[konfigurasi yang disertakan](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) menggunakan format yang diurus editor `servers`
untuk keserasian Local harness sedia ada sahaja; jangan gunakannya sebagai
workspace-root `.mcp.json`. VS Code mengendalikan keserasian protokolnya sendiri, jadi
konfigurasi itu sahaja tidak mengesahkan sokongan untuk revisi sasaran.

## Sumber

- [SDK rasmi Python pada v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Pelaksanaan klien](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Pelaksanaan penemuan sesi](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [Pemversian MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Pelayan MCP Microsoft Learn](https://github.com/MicrosoftDocs/mcp)

## Apa seterusnya

Kembali ke [kajian kes](../../README.md#check-your-understanding) untuk membandingkan
carian setempat dan jauh, atau cuba secara pilihan [cabang VS Code](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->