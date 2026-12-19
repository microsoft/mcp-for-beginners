# Input multi-putaran di Python

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pelajari cara mengembalikan `input_required`, melindungi state, memperoleh keputusan pengguna, dan
mencoba kembali dengan pantulan state yang persis. Baca
[identitas dan batas replay pelajaran](../../README.md#protect-continuation-state).

## Prasyarat dan penyiapan

Gunakan Python 3.13.17. Di direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Di macOS/Linux, aktifkan dengan `source .venv/bin/activate` sebagai gantinya.
Versi yang dipatok adalah MCP SDK 2.3.0, Uvicorn 0.54.0, dan httpx2 2.17.0.
Batas minimum dukungan SDK adalah 2.0.0; contoh ini menggunakan target repositori yang lebih baru.

## Jalankan

```powershell
python -W error client.py
```

Harapkan `input_required: original request has ended`Ketik `brief` ketika
diminta, lalu harapkan `complete: brief note about MCP`Ulangi dengan `decline`
atau `cancel`; jangan harapkan catatan apa pun. Klien tidak pernah secara otomatis memberikan persetujuan.

Untuk HTTP, biarkan server ini tetap berjalan:

```powershell
python -W error server.py --http
```

Di terminal lain dengan lingkungan yang sama:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Interaksinya sama. Hentikan server dengan Ctrl+C.

## Jalankan lab mode URL

`url_server.py` menyediakan `demo_forecast`, yang mengumpulkan kunci API fiktif di
halaman loopback tersendiri. `url_client.py` menampilkan URL persisnya, meminta izin sebelum
membuka browser, tidak pernah mengambil URL itu sendiri, dan mencoba kembali panggilan asli
untuk mendapatkan hasilnya. Baca
[panduan pelajaran](../../README.md#ask-in-the-browser-without-exposing-credentials)
terlebih dahulu.

```powershell
python -W error url_client.py
```

Ketik `open`, masuk ke halaman sebagai `local-process`, masukkan kunci seperti
`demo-key-12345`, lalu tekan Enter di terminal. Harapkan
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Ketik `decline` sebagai gantinya untuk melihat
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Tambahkan `--no-browser` untuk mencetak URL alih-alih membuka browser.

Untuk HTTP, biarkan `python -W error url_server.py --http` tetap berjalan, lalu jalankan:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Masuk ke halaman sebagai `local-alice`, identitas yang dikirim klien ini.

Kedua klien menolak `resultType` yang tidak mereka kenali alih-alih menganggapnya
selesai; lihat
[Periksa resultType sebelum bertindak](../../README.md#check-resulttype-before-you-act).

## Verifikasi

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Harapkan lima pengujian protokol lulus, `Ran 27 tests` dengan `OK` untuk pengujian mode URL
serta `resultType` pengujian, dan `preview_note` alat.
Pengujian menjalankan dan menghentikan server mereka sendiri serta menunggu setiap server HTTP merespons sebelum dimulai.
Inspector memeriksa discovery; pengujian klien SDK menguji seluruh round trip.
Lihat [sumber API dan bukti](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->