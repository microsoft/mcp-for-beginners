# Input berbilang perjalanan pergi balik dalam Python

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pelajari cara memulangkan `input_required`, melindungi keadaan, mendapatkan keputusan pengguna dan
mencuba semula dengan gema keadaan yang tepat. Baca
[identiti pelajaran dan sempadan main semula](../../README.md#protect-continuation-state).

## Prasyarat dan persediaan

Gunakan Python 3.13.17. Dalam direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pada macOS/Linux, aktifkan dengan `source .venv/bin/activate` sebaliknya.
Versi yang dipinkan ialah MCP SDK 2.3.0, Uvicorn 0.54.0 dan httpx2 2.17.0.
Versi minimum sokongan SDK ialah 2.0.0; sampel ini menggunakan sasaran repositori yang lebih baharu.

## Jalankan

```powershell
python -W error client.py
```

Jangkakan `input_required: original request has ended`. Taip `brief` apabila
diminta, kemudian jangkakan `complete: brief note about MCP`. Ulang dengan `decline`
atau `cancel`; jangan jangkakan nota. Klien tidak pernah memberikan persetujuan secara automatik.

Untuk HTTP, biarkan pelayan ini berjalan:

```powershell
python -W error server.py --http
```

Dalam terminal lain dengan persekitaran yang sama:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Interaksinya sama. Hentikan pelayan dengan Ctrl+C.

## Jalankan makmal mod URL

`url_server.py` mendedahkan `demo_forecast`, yang mengumpulkan kunci API rekaan pada
halaman gelung baliknya sendiri. `url_client.py` memaparkan URL yang tepat, meminta kebenaran sebelum
membuka pelayar, tidak pernah mengambil URL itu sendiri dan mencuba semula panggilan asal
untuk mendapatkan hasilnya. Baca
[panduan pelajaran](../../README.md#ask-in-the-browser-without-exposing-credentials)
dahulu.

```powershell
python -W error url_client.py
```

Taip `open`, log masuk ke halaman sebagai `local-process`, masukkan kunci seperti
`demo-key-12345`, kemudian tekan Enter di terminal. Jangkakan
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Taip `decline` sebaliknya untuk melihat
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Tambah `--no-browser` untuk mencetak URL dan bukannya membuka pelayar.

Untuk HTTP, biarkan `python -W error url_server.py --http` berjalan, kemudian jalankan:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Log masuk ke halaman sebagai `local-alice`, iaitu identiti yang dihantar oleh klien ini.

Kedua-dua klien menolak `resultType` yang tidak dikenali dan bukannya menganggapnya
selesai; lihat
[Semak resultType sebelum bertindak](../../README.md#check-resulttype-before-you-act).

## Sahkan

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Jangkakan lima ujian protokol lulus, `Ran 27 tests` dengan `OK` untuk mod URL
dan `resultType` ujian, serta `preview_note` alat. Ujian memulakan dan menghentikan
pelayan masing-masing dan menunggu setiap pelayan HTTP memberikan respons sebelum ujian bermula.
Inspector menyemak penemuan; ujian klien SDK menguji keseluruhan perjalanan pergi balik.
Lihat [sumber API dan bukti](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->