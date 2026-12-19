# Klien elisitasi mod URL dalam Java

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ini ialah port Java bagi `url_client.py`, klien daripada pelajaran
[makmal mod URL](../../README.md#run-the-url-mode-lab). Ia hanya menggunakan
API (`io.modelcontextprotocol.modern`) rasmi
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
dan berkomunikasi dengan `url_server.py`. Tiada pelayan Java untuk makmal ini.

Klien memaparkan nama pelayan, URL penuh dan hos destinasi, kemudian
meminta kebenaran sebelum membuka apa-apa. Ia tidak pernah menghantar permintaan kepada URL itu sendiri, dan
ia hanya mengetahui hasilnya dengan mencuba semula `tools/call`.

## Prasyarat

- Temurin JDK 25 (disemak dengan 25.0.5.1+2) dan Maven 3.9.x.
- Persekitaran [penyelesaian Python](../python/README.md) yang menjalankan
  `url_server.py` serta semakan kesetaraan.

## Bina dan uji

Dalam `solution/java`:

```powershell
mvn -B -ntp verify
```

Jangkakan `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` dan
`BUILD SUCCESS`. Binaan menulis `target/url-client.jar`.

## Jalankan

Melalui STDIO, klien memulakan `../python/url_server.py` dengan `python` daripada
anda `PATH`. Aktifkan persekitaran Python, kemudian dalam `solution/java`:

```powershell
java -jar target/url-client.jar
```

Tambahkan `--python <path>` untuk menggunakan pentafsir lain, `--no-browser` untuk mencetak
URL dan bukannya membuka pelayar, atau `--city` untuk menukar bandar.

Taip `open`. Pelayar lalai anda akan membuka halaman itu. Log masuk sebagai `local-process`,
masukkan kunci rekaan seperti `demo-key-12345`, dan pilih **Sambungkan**. Kembali ke
terminal dan tekan Enter.

Untuk HTTP, mulakan pelayan dalam `solution/python` dengan persekitarannya diaktifkan:

```powershell
python -W error url_server.py --http
```

Kemudian, dalam terminal lain di `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Klien menghantar `Bearer local-alice`, jadi log masuk ke halaman itu sebagai `local-alice`.
Larian ini menggunakan `--no-browser`, dan Enter ditekan sekali sebelum langkah pelayar
selesai. Port dan ID pautan berbeza setiap kali dijalankan:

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

Mulakan semula pelayan, jalankan klien sekali lagi dan taip `decline` untuk melihat hasil yang jelas
bukan kejayaan:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Sahkan kesetaraan dengan klien Python

Dengan persekitaran Python diaktifkan, dalam `solution/java`, selepas binaan:

```powershell
python -W error parity_check.py
```

Jangkakan `Ran 6 tests` dan `OK`. Setiap senario memulakan `url_server.py`,
baharu kerana pelayan mengingati kunci yang telah disambungkan. Skrip menaip
jawapan pengguna dan bertindak sebagai pelayar: ia memuatkan halaman, kemudian menghantar borang dengan
halaman itu sendiri `Origin`. Tiada pelayar sebenar dibuka. Ujian membuktikan:

- `test_http_open_connect_and_retry`: selepas port dan ID pautan disamarkan, transkrip
  Java dan Python adalah serupa. Kedua-duanya menunjukkan persetujuan, percubaan semula awal,
  langkah pelayar, kemudian `complete:`.
- `test_http_decline`: transkrip yang serupa dan berakhir dengan `error: decline:`.
- `test_http_unrecognized_answer_cancels`: transkrip yang serupa; jawapan yang tidak
  dikenali membatalkan proses dan tidak membuka pelayar.
- `test_stdio_open_connect_and_retry`: transkrip yang serupa melalui STDIO, dengan
  proses `local-process` log masuk.
- `test_unknown_result_type_is_invalid_not_complete`: proksi mengubah
  akhir `resultType` kepada `mystery`, lalu klien Java gagal dan bukannya
  mencetak hasil.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: proksi mengalih keluar
  akhir `resultType`, lalu klien Java menerima hasil itu sebagai lengkap.
  Lihat [Perkara yang dilakukan dan tidak dilakukan oleh Java SDK di sini](#what-the-java-sdk-does-and-doesnt-do-here).

Ujian JUnit dalam `UrlClientTest` meliputi pemeriksaan URL, pelolosan aksara kawalan
dan aksara yang kelihatan serupa, persetujuan serta pencegahan pautan daripada dibuka dua kali.

## Langkah latihan dan bukti

Inilah enam langkah latihan kesetaraan Java dalam pelajaran ini.

1. **Iklankan `elicitation.url` pada setiap permintaan.** Klien hanya mendaftarkan
   pengendali URL dengan `ToolSpec.urlElicitation`, dan SDK membina keupayaan klien bagi setiap
   permintaan daripada pengendali yang didaftarkan. `url_server.py`
   menolak permintaan tanpa `elicitation.url` dengan `-32021` sebelum ia mencipta
   pautan, jadi panggilan pertama dan percubaan semula awal kedua-duanya membuktikannya.
2. **Paparkan pelayan, URL penuh dan hos, kemudian minta.** Lihat
   `UrlModeUser.consent`; transkripnya sepadan dengan transkrip klien Python.
3. **Buka hanya selepas `open`.** Hanya `open` memanggil `java.awt.Desktop.browse` (atau
   mencetak URL dengan `--no-browser`). Klien tidak mempunyai laluan kod yang menghantar
   permintaan kepada URL itu. `onlyOpenStartsTheBrowser` menyemak peraturan persetujuan.
4. **Cuba semula panggilan asal.** Setiap `callOnce()` menghantar permintaan JSON-RPC baharu
   dengan ID baharu. Percubaan semula mengekalkan argumen yang sama, tepat `requestState`,
   dan `inputResponses.connect`. Pelayan menerima keadaan yang dimeterai, yang
   diikatnya kepada pemanggil dan argumen, lalu menyelesaikan permintaan.
5. **Tolak `resultType`.** SDK melakukan perkara ini, seperti yang
   `test_unknown_result_type_is_invalid_not_complete` ditunjukkan. Nilai
   `resultType` yang tiada ialah jurang yang diketahui, seperti diterangkan seterusnya.
6. **Cetak baris yang sama seperti klien Python.** Empat ujian transkrip
   membandingkan keseluruhan output, termasuk baris `complete:` dan `error: decline:` .

## Perkara yang dilakukan dan tidak dilakukan oleh Java SDK di sini

- **Melakukannya:** `ToolSpec.callOnce()` mengembalikan sama ada `CallToolResult` atau
  `InputRequiredResult`, jadi klien menjalankan pusingan itu sendiri dan mencetak setiap
  `input_required` baris, seperti klien Python. `call()` akan menjalankan pusingan itu
  untuk anda melalui pengendali yang didaftarkan; lihat
  [Menjalankan Pusingan Sendiri](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Melakukannya:** Setiap permintaan hanya mengisytiharkan mod elisitasi yang mempunyai
  pengendali. Klien ini hanya mengisytiharkan mod URL. Klien Python mengisytiharkan mod borang
  dan URL serentak, kerana SDK-nya mengiklankan kedua-duanya untuk satu panggil balik.
- **Tidak:** Menolak `resultType`yang tiada. Mulai 2026-07-28, hasil
  merangkumi `resultType`, dan klien menganggap nilai yang tiada sebagai `complete` hanya
  untuk pelayan pada semakan terdahulu. Java SDK 2.2.0 menyahkod nilai yang tiada sebagai
  `complete` untuk semua pelayan, dan rekod yang dinyahkod tidak menyatakan sama ada nilai itu
  tiada, jadi klien ini tidak dapat menambah semakan tersebut. `url_client.py` menolaknya.
- **Berbeza mengikut reka bentuk:** Input terminal yang tamat dianggap sebagai `cancel`.
  Klien Python berhenti dengan `EOFError`.
- **Berbeza mengikut reka bentuk:** Klien menghuraikan URL dengan `java.net.URI`, yang
  lebih ketat berbanding `urlsplit`Python. Ia membatalkan URL yang `URI` tidak dapat dihuraikan.
  Ia membaca hos daripada autoriti mentah, jadi hos bukan ASCII tetap menerima amaran
  Punycode.
- **BELUM DISAHKAN:** Membuka pelayar sebenar dengan `Desktop.browse`. Semakan automatik
  menggunakan `--no-browser`, jadi tiada pelayar dimulakan.
- **Tidak diliputi:** Pelayan mod URL Java, mod borang, Tasks dan sambungan
  lain.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->