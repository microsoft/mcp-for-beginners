# Klien elicitation mode URL di Java

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ini adalah port Java dari `url_client.py`, klien dari pelajaran
[lab mode URL](../../README.md#run-the-url-mode-lab). Klien ini hanya menggunakan
API (`io.modelcontextprotocol.modern`) modern dari
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
dan berkomunikasi dengan Python `url_server.py`. Tidak ada server Java untuk lab ini.

Klien menampilkan nama server, URL lengkap, dan host tujuan, lalu
meminta persetujuan sebelum membuka apa pun. Klien tidak pernah mengirim permintaan ke URL itu sendiri, dan
klien hanya mengetahui hasilnya dengan mencoba ulang `tools/call`.

## Prasyarat

- Temurin JDK 25 (diuji dengan 25.0.5.1+2) dan Maven 3.9.x.
- Lingkungan [solusi Python](../python/README.md) yang menjalankan
  `url_server.py` serta pemeriksaan kesetaraan.

## Bangun dan uji

Di `solution/java`:

```powershell
mvn -B -ntp verify
```

Harapkan `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` dan
`BUILD SUCCESS`. Build menulis `target/url-client.jar`.

## Jalankan

Melalui STDIO, klien memulai `../python/url_server.py` dengan `python` dari
Anda `PATH`. Aktifkan lingkungan Python, lalu di `solution/java`:

```powershell
java -jar target/url-client.jar
```

Tambahkan `--python <path>` untuk menggunakan interpreter lain, `--no-browser` untuk mencetak
URL alih-alih membuka browser, atau `--city` untuk mengubah kota.

Ketik `open`. Browser default Anda akan membuka halaman. Masuk sebagai `local-process`,
masukkan kunci rekaan seperti `demo-key-12345`lalu pilih **Hubungkan**. Kembali ke
terminal dan tekan Enter.

Untuk HTTP, jalankan server di `solution/python` dengan lingkungannya aktif:

```powershell
python -W error url_server.py --http
```

Lalu, di terminal lain di `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Klien mengirim `Bearer local-alice`, jadi masuklah ke halaman sebagai `local-alice`.
Proses ini menggunakan `--no-browser`, dan Enter ditekan sekali sebelum langkah
browser selesai. Port dan ID tautan berbeda pada setiap proses:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

Mulai ulang server, jalankan klien lagi, lalu ketik `decline` untuk melihat hasil
yang jelas bukan keberhasilan:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Verifikasi kesetaraan dengan klien Python

Dengan lingkungan Python aktif, di `solution/java`, setelah build:

```powershell
python -W error parity_check.py
```

Harapkan `Ran 6 tests` dan `OK`. Setiap skenario memulai `url_server.py`,
baru karena server mengingat kunci yang telah terhubung. Skrip mengetik
jawaban orang tersebut dan bertindak sebagai browser: skrip memuat halaman, lalu mengirim formulir dengan
milik halaman itu sendiri `Origin`. Browser sungguhan tidak dibuka. Pengujian membuktikan:

- `test_http_open_connect_and_retry`: setelah port dan ID tautan disamarkan, transkrip
  Java dan Python identik. Keduanya menampilkan persetujuan, percobaan ulang dini, langkah browser, lalu
  : transkrip identik yang diakhiri dengan `complete:`.
- `test_http_decline`: transkrip identik yang diakhiri dengan `error: decline:`.
- `test_http_unrecognized_answer_cancels`: transkrip identik; jawaban yang
  tidak dikenali membatalkan proses dan tidak pernah membuka browser.
- `test_stdio_open_connect_and_retry`: transkrip identik melalui STDIO, dengan
  proses `local-process` masuk.
- `test_unknown_result_type_is_invalid_not_complete`: sebuah proxy mengubah
  terakhir `resultType` menjadi `mystery`, dan klien Java gagal alih-alih
  mencetak hasil.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: sebuah proxy menghapus
  yang terakhir `resultType`, dan klien Java menerima hasil sebagai selesai.
  Lihat [Yang dilakukan dan tidak dilakukan Java SDK di sini](#what-the-java-sdk-does-and-doesnt-do-here).

Pengujian JUnit di `UrlClientTest` mencakup pemeriksaan URL, peng-escape-an karakter kontrol
dan karakter yang mirip, persetujuan, serta pencegahan membuka tautan dua kali.

## Langkah latihan dan bukti

Berikut enam langkah latihan kesetaraan Java dalam pelajaran ini.

1. **Iklankan `elicitation.url` pada setiap permintaan.** Klien hanya mendaftarkan
   penangan URL dengan `ToolSpec.urlElicitation`, dan SDK membangun kapabilitas klien untuk setiap
   permintaan dari penangan yang terdaftar. `url_server.py`
   menolak permintaan tanpa `elicitation.url` dengan `-32021` sebelum membuat
   tautan, sehingga panggilan pertama dan percobaan ulang dini sama-sama membuktikannya.
2. **Tampilkan server, URL lengkap, dan host, lalu minta persetujuan.** Lihat
   `UrlModeUser.consent`; transkripnya cocok dengan transkrip klien Python.
3. **Buka hanya setelah `open`.** Hanya `open` memanggil `java.awt.Desktop.browse` (atau
   mencetak URL dengan `--no-browser`). Klien tidak memiliki jalur kode yang mengirim
   permintaan ke URL tersebut. `onlyOpenStartsTheBrowser` memeriksa aturan persetujuan.
4. **Coba ulang panggilan awal.** Setiap `callOnce()` mengirim permintaan JSON-RPC baru
   dengan ID baru. Percobaan ulang mempertahankan argumen yang sama, persis `requestState`,
   dan `inputResponses.connect`. Server menerima status tersegel, yang
   mengikat status tersebut ke pemanggil dan argumen, lalu menyelesaikannya.
5. **Tolak nilai `resultType`.** SDK melakukannya, seperti yang
   `test_unknown_result_type_is_invalid_not_complete` ditunjukkan. Nilai yang tidak ada
   `resultType` merupakan celah yang diketahui, dijelaskan berikutnya.
6. **Cetak baris yang sama seperti klien Python.** Keempat pengujian transkrip
   membandingkan seluruh keluaran, termasuk baris `complete:` dan `error: decline:` .

## Yang dilakukan dan tidak dilakukan Java SDK di sini

- **Apakah:** `ToolSpec.callOnce()` menghasilkan `CallToolResult` atau
  `InputRequiredResult`, jadi klien menjalankan sendiri setiap putaran dan mencetak setiap
  `input_required` baris, seperti klien Python. `call()` akan menjalankan putaran
  untuk Anda melalui penangan yang terdaftar; lihat
  [Menjalankan Putaran Sendiri](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Apakah:** Setiap permintaan hanya mendeklarasikan mode elicitation yang memiliki
  penangan. Klien ini hanya mendeklarasikan mode URL. Klien Python mendeklarasikan mode formulir
  dan URL sekaligus, karena SDK-nya mengiklankan keduanya untuk satu callback.
- **Tidak:** menolak nilai `resultType`. Sejak 2026-07-28, hasil
  menyertakan `resultType`, dan klien memperlakukan nilai yang tidak ada sebagai `complete` hanya
  untuk server pada revisi sebelumnya. Java SDK 2.2.0 mendekode nilai yang tidak ada sebagai
  `complete` untuk setiap server, dan rekaman hasil dekode tidak menunjukkan apakah nilai itu
  tidak ada, sehingga klien ini tidak dapat menambahkan pemeriksaan tersebut. `url_client.py` menolaknya.
- **Berbeda secara sengaja:** Akhir masukan di terminal dianggap sebagai `cancel`.
  Klien Python berhenti dengan `EOFError`.
- **Berbeda secara sengaja:** Klien mengurai URL dengan `java.net.URI`, yang
  lebih ketat daripada `urlsplit`Python. Klien membatalkan URL yang `URI` tidak dapat diurai.
  Klien membaca host dari otoritas mentah, sehingga host non-ASCII tetap mendapatkan peringatan
  Punycode.
- **BELUM TERVERIFIKASI:** Membuka browser sungguhan dengan `Desktop.browse`. Pengujian otomatis
  menggunakan `--no-browser`, jadi tidak ada browser yang dimulai.
- **Tidak dicakup:** Server mode URL Java, mode formulir, Tasks, dan ekstensi
  lainnya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->