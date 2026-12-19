# Server praktis Python dan klien

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython `3.13.17`, SDK resmi `mcp` SDK `2.3.0`, dan pytest `9.2.0`.
Ini adalah salah satu opsi dalam [pelajaran implementasi praktis](../../README.md):
alokasikan 60–120 menit untuk pelajaran ini, di luar penyiapan dan unduhan. Anda
sebaiknya terbiasa menjalankan Python dan memahami alat serta resource.
Anda akan menjalankan klien, menelusuri panggilan alat, dan membedakan prompt dari
respons model.
SDK adalah pustaka untuk membangun aplikasi MCP. Templat resource
menjelaskan sekumpulan alamat resource, seperti `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) menyediakan fitur-fitur berikut:

| Jenis | Nama atau URI | Tujuan |
| --- | --- | --- |
| Alat | `completion` | Kembalikan respons simulasi dari `demo-model` |
| Alat | `add` | Tambahkan dua bilangan bulat |
| Resource | `models://` | Jelaskan model demonstrasi lokal |
| Templat resource | `greeting://{name}` | Kembalikan sapaan yang dipersonalisasi |
| Prompt | `review_code` | Susun prompt tinjauan kode |

Tidak ada penyedia model yang dihubungi. Parameter suhu dan token merupakan
masukan ilustratif, bukan bukti adanya pembuatan atau penggunaan oleh model.
Token adalah bagian teks yang digunakan oleh model; suhu biasanya memengaruhi
seberapa bervariasi respons model. Kedua pengaturan ini tidak mengubah simulasi.

## Instal dan jalankan

Dari direktori ini, gunakan interpreter Python yang dituju:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) meluncurkan dan menutup subproses servernya sendiri menggunakan
interpreter Python yang sama. Jangan jalankan server lain di terminal terpisah.
Skrip ini mencetak JSON yang berisi versi yang ditemukan, nama alat, hasil penjumlahan, `12`,
penyelesaian simulasi, deskripsi model, sapaan, dan prompt tinjauan.
Sebagai contoh, temukan `"sum": "12"` dan `"greeting": "Hello, MCP Explorer!"`.

Jika aktivasi terhalang, jalankan
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
lalu `.\.venv\Scripts\python.exe client.py` tanpa mengaktifkan. Gunakan
interpreter yang sama untuk pengujian di bawah. Jika impor gagal, periksa apakah
instalasi berhasil untuk interpreter yang menjalankan klien.

**Batasan Windows:** Penemuan mengalami waktu habis saat pengujian dengan Python
`3.13.14` dan `mcp` `2.3.0`Pengaturan di atas membuat keluaran klien tidak dibuffer, tetapi
SDK tidak meneruskan `PYTHONUNBUFFERED` ke subproses server. Agar keluaran
proses tersebut tidak dibuffer, konfigurasikan secara eksplisit `env={"PYTHONUNBUFFERED": "1"}` di
`StdioServerParameters` atau tambahkan `-u` sebelum skrip server dalam argumen Python-nya.
Tidak satu pun perubahan ini merupakan perbaikan yang terverifikasi untuk waktu habis paginasi.

Agar klien stdio lain dapat meluncurkan server, konfigurasikan `python server.py`.
Menjalankan perintah itu secara langsung akan menunggu pesan MCP melalui standar
masukan/keluaran (stdio). Log server dikirim ke galat standar (stderr), bukan ke
keluaran standar (stdout), yang membawa pesan protokol. Contoh ini tidak memiliki
listener jarak jauh atau OAuth. OAuth adalah kerangka kerja untuk memberikan akses ke
layanan.

## Memahami penemuan protokol saat ini

Penemuan memungkinkan klien mengetahui kemampuan server. Klien memilih
`mode="2026-07-28"` agar tidak diam-diam menggunakan versi yang lebih lama
versi. Di SDK `2.3.0`, pemilihan versi juga mengisi hasil penemuan lokal terlebih dahulu
Memanggil `session.discover()` saja dapat mengembalikan hasil tersimpan tersebut
tanpa meminta informasi dari server. Untuk memeriksa server yang sebenarnya, klien mengirim
`session.send_discover`, memvalidasi respons, memeriksa versi yang ditawarkan,
lalu menggunakan respons tersebut.

Permintaan berikutnya membawa versi protokol dan metadata klien, yaitu
informasi yang mengidentifikasi klien. Tidak ada `initialize` /
`notifications/initialized` pertukaran dalam alur modern ini.

## Jalankan pengujian

```powershell
python -m pytest -q tests
```

Kelima pemeriksaan menjalankan server SDK sungguhan, menguji setiap fitur, menolak
model yang tidak didukung dan argumen yang formatnya salah, menjalankan kedua klien yang didokumentasikan,
serta memverifikasi metadata hasil stdio mentah dan kesalahan versi yang tidak didukung.
Rangkaian pengujian ini juga mencakup
[server dan klien paginasi](../../pagination/README.md), termasuk semua
halaman, kursor usang dan tidak valid, serta resource yang tidak ditemukan.

## Periksa server

Ikuti [penyiapan CLI Inspector](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Biarkan lingkungan virtual tetap aktif agar Inspector meluncurkan interpreter yang sama
beserta SDK yang terinstal.

## Periksa dan lanjutkan

Temukan `add` di [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) dan pemanggilannya di [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Mengapa `review_code` sendiri bukan tinjauan kode? Skrip ini mengembalikan prompt; skrip ini tidak
memanggil model.

Klien menemukan server dan menggunakan alat, resource, serta prompt-nya.
Respons penyelesaian disimulasikan, bukan dihasilkan oleh model. Kembali ke
latihan [pelajaran](../../README.md#exercise) atau coba
[paginasi](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->