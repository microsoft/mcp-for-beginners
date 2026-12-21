# Pelayan dan klien praktikal Python

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython `3.13.17`, SDK rasmi `mcp` SDK `2.3.0`, dan pytest `9.2.0`.
Ini ialah satu pilihan dalam [pelajaran pelaksanaan praktikal](../../README.md):
Benarkan 60–120 minit untuk pelajaran ini, tidak termasuk persediaan dan muat turun. Anda
sepatutnya selesa menjalankan Python dan memahami alat serta sumber.
Anda akan menjalankan klien, menjejak panggilan alat dan membezakan gesaan daripada
respons model.
SDK ialah pustaka untuk membina aplikasi MCP. Templat sumber
menerangkan sekumpulan alamat sumber, seperti `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) mendedahkan ciri-ciri ini:

| Jenis | Nama atau URI | Tujuan |
| --- | --- | --- |
| Alat | `completion` | Pulangkan respons simulasi daripada `demo-model` |
| Alat | `add` | Tambahkan dua integer |
| Sumber | `models://` | Huraikan model demonstrasi setempat |
| Templat sumber | `greeting://{name}` | Pulangkan ucapan diperibadikan |
| Gesaan | `review_code` | Bina gesaan semakan kod |

Tiada pembekal model dihubungi. Parameter suhu dan token ialah
input ilustrasi, bukan bukti penjanaan atau penggunaan model sebenar.
Token ialah cebisan teks yang digunakan oleh model; suhu biasanya mempengaruhi
kepelbagaian respons model. Kedua-dua tetapan tidak mengubah simulasi ini.

## Pasang dan jalankan

Dari direktori ini, menggunakan penterjemah Python sasaran:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) melancarkan dan menutup subproses pelayannya sendiri menggunakan
penterjemah Python yang sama. Jangan mulakan pelayan lain dalam terminal berasingan.
Ia mencetak JSON yang mengandungi versi yang ditemui, nama alat, jumlah `12`,
pelengkapan simulasi, perihalan model, ucapan dan gesaan semakan.
Sebagai contoh, cari `"sum": "12"` dan `"greeting": "Hello, MCP Explorer!"`.

Jika pengaktifan disekat, jalankan
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
kemudian `.\.venv\Scripts\python.exe client.py` tanpa mengaktifkan. Gunakan
penterjemah yang sama untuk ujian di bawah. Jika import gagal, periksa sama ada
pemasangan berjaya untuk penterjemah yang menjalankan klien.

**Had Windows:** Penemuan tamat masa semasa ujian dengan Python
`3.13.14` dan `mcp` `2.3.0`. Tetapan di atas membuang penimbalan pada klien, tetapi
SDK tidak memajukan `PYTHONUNBUFFERED` kepada subproses pelayan. Untuk membuang penimbalan pada
proses itu, konfigurasikan secara eksplisit `env={"PYTHONUNBUFFERED": "1"}` dalam
`StdioServerParameters` atau tambahkan `-u` sebelum skrip pelayan dalam hujah Python
nya. Kedua-dua perubahan itu bukan pembaikan yang disahkan untuk tamat masa penomboran.

Untuk membolehkan klien stdio lain melancarkan pelayan, konfigurasikan `python server.py`.
Memulakan arahan itu secara langsung akan menunggu mesej MCP melalui input standard
input/output (stdio). Log pelayan pergi ke ralat standard (stderr), bukan
output standard (stdout), yang membawa mesej protokol. Tiada pendengar jauh
atau OAuth dalam contoh ini. OAuth ialah rangka kerja untuk memberikan akses kepada
perkhidmatan.

## Fahami penemuan protokol semasa

Penemuan membolehkan klien mengetahui perkara yang disokong pelayan. Klien memilih
`mode="2026-07-28"` supaya ia tidak boleh menggunakan versi lebih lama secara senyap
versi. Dalam SDK `2.3.0`, memilih versi juga mengisi awal hasil penemuan setempat
Memanggil `session.discover()` sahaja boleh memulangkan hasil tersimpan itu
tanpa bertanya kepada pelayan. Untuk menyemak pelayan sebenar, klien menghantar
`session.send_discover`, mengesahkan respons, menyemak versi yang ditawarkan,
dan kemudian menggunakan respons itu.

Permintaan seterusnya membawa versi protokol dan metadata klien,
maklumat yang mengenal pasti klien. Tiada `initialize` /
`notifications/initialized` pertukaran dalam aliran moden ini.

## Jalankan ujian

```powershell
python -m pytest -q tests
```

Lima semakan melancarkan pelayan SDK sebenar, menguji setiap ciri, menolak
model tidak disokong dan argumen cacat, melaksanakan kedua-dua klien yang didokumenkan,
dan mengesahkan metadata hasil stdio mentah serta ralat versi tidak disokong.
Suite ini juga meliputi
[pelayan dan klien penomboran](../../pagination/README.md), termasuk semua
halaman, kursor lapuk dan tidak sah, serta sumber yang tiada.

## Periksa pelayan

Ikuti [persediaan CLI Inspector](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Pastikan persekitaran maya aktif supaya Inspector melancarkan penterjemah yang sama
dan SDK yang dipasang.

## Semak dan teruskan

Cari `add` dalam [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) dan panggilannya dalam [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Mengapa `review_code` itu sendiri bukan semakan kod? Ia memulangkan gesaan; ia tidak
memanggil model.

Klien menemui pelayan dan menggunakan alat, sumber dan gesaannya.
Respons pelengkapan disimulasikan, bukan dijana oleh model. Kembali ke
latihan [latihan pelajaran](../../README.md#exercise) atau cuba
[penomboran](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->