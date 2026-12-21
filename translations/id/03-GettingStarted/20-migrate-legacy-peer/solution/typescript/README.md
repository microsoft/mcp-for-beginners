# Latihan peer lama di TypeScript

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ini adalah versi TypeScript dari latihan peer lama/dan peer modern dalam pelajaran ini.
Anda menghubungkan klien resmi TypeScript ke peer beku yang sama dengan yang
[solusi Python](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) gunakan, lalu membuktikan dari wire revisi protokol mana yang
berjalan. Pengujian menunjukkan kapan SDK 2.4.0 kembali ke 2025-11-25, kapan
SDK menolak, dan cara membuat downgrade diam-diam gagal.

Baca [pelajaran](../../README.md) dan
[kartu migrasi TypeScript](../../cards/typescript.md) terlebih dahulu. Keduanya menjelaskan
aturan yang diperiksa oleh rangkaian pengujian ini.

## Yang Anda perlukan

- Node.js 26.14.0.
- Python 3.10 atau yang lebih baru di `PATH` seperti `python`. Peer hanya menggunakan
  pustaka standar Python, jadi Anda tidak perlu memasang apa pun untuk peer tersebut. Jika
  interpreter Anda bernama `python3`, tetapkan `PYTHON=python3` sebelum menjalankan
  pengujian.

Klien `@modelcontextprotocol/client` dipatok ke 2.4.0. TypeScript
dipatok ke 6.0.3 dan `@types/node` ke 26.0.0. Override `cross-spawn` mematok
commit rilis upstream 7.1.1 `f408280b07671b1c24d22c7282259016da80403a`,
mengikuti konvensi repositori yang sama dengan yang digunakan oleh [solusi inti stateless](../../../17-stateless-core/solution/typescript/README.md)
. npm memeriksa integritas arsip dalam lockfile.

## Jalankan pengujian

Dari folder ini:

```powershell
npm ci
npm run build
npm test
```

Perkirakan `tests 30`, `pass 30` dan `fail 0` selesai dalam waktu kurang dari 15 detik. Setiap pengujian
menjalankan proses peer-nya sendiri dan menghentikannya saat pengujian berakhir.

## Cara kerja rangkaian pengujian

Pengujian tidak menyertakan server MCP. Pengujian menjalankan peer Python dari
`../python` dengan `python <peer>.py`:

| Peer | Fungsinya |
| --- | --- |
| `auth_error_peer.py` | Server stdio ketat 2026-07-28. `get_forecast` memerlukan `WEATHER_TOKEN=let-me-in`, jika tidak, server mengembalikan `-32010`. Server menjawab `initialize` dengan `-32022`. |
| `legacy_peer.py` | Server stdio beku 2025-11-25. `--discover-error` menentukan cara server menjawab `server/discover`. |
| `broken_peer.py` | Peer mati yang diam atau mengirim data sampah. |
| `http_peer.py` | Server Streamable HTTP beku 2025-11-25 yang menjawab `server/discover` dengan 400, 401, atau 403. |

Helper di `src` menjalankan pekerjaan lab:

- `trace.ts` mencatat setiap pesan JSON-RPC, melalui stdio (`recordTransport`) atau
  HTTP (`recordingFetch`). `proveRevision()` menentukan hanya dari trace
  revisi mana yang berjalan. `requireModern()` melempar `SilentDowngradeError` kecuali jika
  trace menunjukkan `server/discover` yang berhasil dan setiap permintaan berikutnya
  membawa `2026-07-28` di `_meta`. Gunakan ini sebagai penjaga CI.
- `peers.ts` menjalankan peer. `InPlaceStdioClientTransport` adalah subclass kosong dari
  adalah subclass kosong dari `StdioClientTransport`. SDK 2.4.0 menjalankan probe stdio pada
  proses saudara berumur singkat hanya untuk kelas dasar, jadi subclass
  menjaga probe tetap pada proses sesi, tempat trace dapat melihatnya.
- `outcomes.ts` melaporkan `unsupported` jika peer tidak mengiklankan
  kapabilitas atau mencantumkan alat, tanpa mengirim permintaan. Helper melaporkan
  `failed` jika permintaan telah dikirim dan gagal.
- `policy.ts` memuat aturan izin lab, yang dijelaskan dalam
  [Perilaku SDK yang diamati](#observed-sdk-behavior).

## Yang dibuktikan oleh setiap pengujian

Nama pengujian ditampilkan sebagai `suite > test`.

| Pengujian | Yang dibuktikan | Aturan |
| --- | --- | --- |
| peer 2026-07-28 dalam mode otomatis > menemukan 2026-07-28, tidak pernah mengirim initialize, dan memperoleh konten terstruktur yang valid menurut skema | `mode: 'auto'` memberikan `getProtocolEra() === 'modern'` dan `2026-07-28`. Trace `server/discover`, `tools/list`, `tools/call`, setiap permintaan membawa `2026-07-28` di `_meta`, dan `requireModern()` berhasil. | stdio: klien dua era "**SEBAIKNYA** melakukan probe dengan `server/discover` sebelum mengirim permintaan lain" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| peer 2026-07-28 dalam mode otomatis > melakukan probe pada proses saudara dengan StdioClientTransport dasar, sehingga trace sesi tidak dapat membuktikan eranya | Dengan `StdioClientTransport`dasar, trace sesi dimulai dari `tools/list`, jadi `proveRevision()` menyatakan `unproven` dan `requireModern()` melempar, meskipun `getProtocolEra()` menyatakan `modern`. | Latihan: buktikan era dari wire yang Anda rekam |
| peer 2025-11-25 dalam mode otomatis > kembali ke initialize ketika server/discover menghasilkan method-not-found, invalid-params, hasil yang ditentukan implementasi, atau hasil kosong (4 pengujian) | `-32601`, `-32602`, `-32000` dan hasil kosong semuanya kembali ke `initialize` pada `2025-11-25`. Pemanggilan tetap berhasil, dan `requireModern()` melempar. | stdio: "Fallback **TIDAK BOLEH** bergantung pada satu kode kesalahan tertentu" |
| peer 2025-11-25 dalam mode otomatis > menampilkan initialize tetapi tidak menampilkan probe ketika StdioClientTransport dasar melakukan probe pada proses saudara | Dengan probe pada proses saudara, trace sesi menampilkan `initialize` dan `notifications/initialized` tanpa `server/discover`. | Latihan, seperti di atas |
| downgrade diam-diam gagal > mode pin menolak peer 2025-11-25 sebelum initialize | `{ pin: '2026-07-28' }` menolak dengan kode `SdkError` kode `EraNegotiationFailed`. Hanya `server/discover` yang dikirim. | [Pembuatan versi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): klien modern terhadap server lama: "Pada stdio, klien **SEBAIKNYA** mengirim `server/discover` terlebih dahulu agar gagal secara deterministik" |
| downgrade diam-diam gagal > mode pin dengan probe pada proses saudara tidak pernah memulai proses milik sesi | Dengan probe pada proses saudara, mode pin gagal sebelum proses sesi mengirim apa pun. | Pembuatan versi, seperti di atas |
| downgrade diam-diam gagal > mode default menggunakan 2025-11-25 tanpa probe, dan penjaga trace menangkapnya | Mode default (`'legacy'`) mengirim `initialize` terlebih dahulu, terhubung pada `2025-11-25`, dan pemanggilan berhasil. Hanya `requireModern()` yang menyadarinya. | Latihan: penjaga trace lab |
| downgrade diam-diam gagal > mode default gagal dengan jelas terhadap peer yang hanya mendukung 2026-07-28 | Peer ketat menolak `initialize` dengan `UnsupportedProtocolVersionError` (`-32022`) dan `supported: ['2026-07-28']`, sehingga `connect()` menolak. | [Pembuatan versi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): klien lama terhadap server modern gagal, dan kode kesalahannya ditentukan oleh implementasi. Server yang hanya mendukung versi modern "**SEBAIKNYA** menyebutkan versi protokol yang didukungnya dalam setiap kesalahan yang dikembalikannya untuk permintaan `initialize` " |
| peer yang tidak pernah menjawab probe > dianggap sebagai peer lama pada stdio setelah batas waktu probe 500 ms dalam mode otomatis | Tanpa balasan dalam `probe.timeoutMs` kembali ke `initialize`. | stdio: "tidak merespons dalam batas waktu yang wajar: server ini lama" |
| peer yang tidak pernah menjawab probe > gagal dalam mode pin, bukan kembali ke versi lama | Keheningan yang sama ditolak dengan kode `EraNegotiationFailed` dalam mode pin. | Pembuatan versi, seperti di atas: gagal secara deterministik |
| peer yang tidak pernah menjawab probe > gagal dalam batas waktu jika peer mati (diam atau mengirim data sampah) | Peer mati ditolak dengan kode `SdkError` kode `RequestTimeout` dalam batas waktu probe dan permintaan. Trace tetap `unproven`. | Latihan: tetapkan batas waktu untuk setiap penantian |
| autentikasi tidak pernah menentukan era melalui Streamable HTTP > status 401 pada probe menolak koneksi() dan tidak pernah mengirim initialize | Status 401 ditolak dengan kode `SdkHttpError` kode `ClientHttpAuthentication`, status 401. Satu-satunya pertukaran HTTP adalah probe. | Latihan: 401 dan 403 berasal dari [otorisasi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), bukan pembuatan versi |
| autentikasi tidak pernah menentukan era melalui Streamable HTTP > status 403 dengan insufficient_scope diteruskan sebagai InsufficientScopeError dan tidak pernah mengirim initialize | Status 403 dengan `WWW-Authenticate: Bearer error="insufficient_scope"` ditolak dengan `InsufficientScopeError`, yang bukan merupakan `SdkError`. Tidak ada `initialize`. | Sama seperti di atas |
| autentikasi tidak pernah menentukan era melalui Streamable HTTP > status 403 tanpa isi pada probe ditolak dengan ClientHttpForbidden | Status 403 tanpa header tersebut ditolak dengan kode `SdkHttpError` kode `ClientHttpForbidden`. Pengujian menjawab probe menggunakan `fetch` stub lokal. | Sama seperti di atas |
| gangguan bukan bukti era melalui Streamable HTTP > status 500 pada probe ditolak dengan EraNegotiationFailed | Status 500 ditolak dengan kode `SdkHttpError` kode `EraNegotiationFailed`, status 500. Menggunakan stub. | Latihan: gangguan bukan bukti era |
| gangguan bukan bukti era melalui Streamable HTTP > tidak ada jawaban dalam batas waktu probe, sehingga ditolak dengan RequestTimeout | Probe yang macet ditolak dengan kode `SdkError` kode `RequestTimeout` melalui HTTP. Tidak ada fallback. Menggunakan stub. | Sama seperti di atas |
| status 400 kosong pada probe > kembali ke 2025-11-25 dalam mode otomatis | Status 400 kosong kembali ke `initialize`, lalu `tools/list` dan `tools/call` berhasil. | Streamable HTTP: untuk status 400, klien "**SEBAIKNYA** memeriksa isi respons"; isi kosong berarti "kembali ke `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| status 400 kosong pada probe > gagal dalam mode pin, bukan kembali ke versi lama | Status 400 yang sama ditolak dengan `EraNegotiationFailed` dalam mode pin. | Sama seperti di atas |
| tidak didukung bukan berarti gagal > melaporkan kapabilitas yang tidak tersedia dan alat yang tidak tersedia sebagai tidak didukung tanpa mengirimkannya | `resources` dan `get_alerts` berstatus `unsupported`. Keduanya tidak `resources/list` maupun `tools/call` dikirim. | Latihan: masalah yang tidak didukung dan yang gagal memerlukan perbaikan berbeda |
| kesalahan izin adalah kegagalan, bukan alasan untuk downgrade > pemanggilan tools yang ditolak/berstatus gagal, dan sesi tetap menggunakan 2026-07-28 | `-32010` pada `tools/call` berstatus `failed`, era tetap `modern`, dan tidak ada `initialize` yang dikirim. Dengan token tersebut, pemanggilan berstatus `ok`. | Latihan: perbaiki kredensial, jangan downgrade |
| kesalahan izin adalah kegagalan, bukan alasan untuk downgrade > mode otomatis SDK 2.4.0 membaca probe stdio yang ditolak sebagai peer lama dan mengirim initialize | Dengan `--guard-discover`, probe mendapat `-32010`, lalu `'auto'` tetap mengirim `initialize` . Mencatat perilaku SDK. | stdio, sesuai bunyi spesifikasi: "kesalahan lain apa pun ... server ini lama" |
| kesalahan izin adalah kegagalan, bukan alasan untuk downgrade > penjaga lab menghentikan probe stdio yang ditolak sebelum initialize | `refusePermissionFallback()` menolak `connect()` dengan `PermissionDeniedError` sebelum `initialize` dikirim. | Latihan: penyimpangan yang disengaja oleh lab dari bunyi spesifikasi |
| kesalahan izin adalah kegagalan, bukan alasan untuk downgrade > mode pin juga menghentikan probe stdio yang ditolak sebelum initialize | Mode pin menolak dengan `EraNegotiationFailed`, dan hanya `server/discover` yang dikirim. | Pembuatan versi, seperti di atas: gagal secara deterministik |
| konten terstruktur yang tidak sesuai dengan skema keluaran > ditolak oleh klien dan dilaporkan sebagai gagal (modern, lama) | Dengan `--bad-output`, `callTool()` menghasilkan kesalahan `ProtocolError` `-32602` "Konten terstruktur tidak sesuai dengan skema keluaran alat", pada kedua era. Konten yang tidak valid tersebut ada di kabel, jadi alat memang dijalankan. | [Alat](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): "Server **WAJIB** menyediakan hasil terstruktur yang sesuai dengan skema ini" dan "Klien **SEBAIKNYA** memvalidasi hasil terstruktur berdasarkan skema ini" |
| konten terstruktur yang tidak sesuai dengan skema keluaran > tidak diperiksa oleh SDK 2.4.0 ketika callTool() dijalankan sebelum listTools() | Tanpa `listTools()`, `callTool()` pemanggilan sebelumnya, konten yang tidak valid dikembalikan tanpa kesalahan. Catat perilaku SDK. | Sama seperti di atas |

## Perilaku SDK yang diamati

Data ini berasal dari pengujian yang dijalankan pada 2026-12-05 dengan SDK 2.4.0, Node.js 26.14.0
dan Python 3.13.14 di Windows.

- **Probe stdio dijalankan dalam proses saudara.** Probe dasar
  `StdioClientTransport` menjalankan probe pada proses kedua yang berumur singkat, sehingga
  jejak sesi Anda tidak pernah menampilkan `server/discover`. Gunakan subkelas, seperti
  `InPlaceStdioClientTransport`, jika Anda memerlukan probe dalam jejak yang sama.
- **Autentikasi melalui HTTP tidak pernah menentukan era.** Respons 401 menghasilkan
  `SdkHttpError(ClientHttpAuthentication)` dan respons 403 tanpa isi menghasilkan
  `SdkHttpError(ClientHttpForbidden)`. Respons 403 dengan
  `error="insufficient_scope"` menghasilkan `InsufficientScopeError` sebagai gantinya:
  alur peningkatan cakupan pada transport melemparkannya jika Anda belum mengonfigurasi penyedia
  OAuth, dan kesalahan itu diteruskan ke `connect()` tanpa perubahan. Tangani keduanya jika
  Anda menangani 403. SDK Python 2.3.0 menggunakan fallback untuk 401 tanpa isi; SDK TypeScript
  2.4.0 tidak melakukannya.
- **Kesalahan izin pada probe stdio memang menentukan era.** `'auto'`
  memperlakukan `-32010` seperti kesalahan lain yang tidak dikenali dan mengirim `initialize`.
  Hal itu mengikuti aturan stdio secara harfiah, tetapi menyembunyikan masalah sebenarnya.
  Gunakan mode pin, atau pemeriksaan pengaman seperti `refusePermissionFallback()`.
- **Validasi keluaran memerlukan cache yang sudah terisi.** `callTool()` memeriksa
  `structuredContent` berdasarkan `outputSchema` yang di-cache oleh pemanggilan
  `listTools()`sebelumnya, pada kedua era. Tanpa pemanggilan itu, validasi tidak dilakukan. Itulah
  alasan `tryTool()` mencantumkan alat terlebih dahulu.
- **Peer stdio yang mati menyebabkan `initialize`.** Tidak adanya respons pada probe stdio
  berarti era lama, jadi `'auto'` mengirim `initialize` lalu mengalami waktu habis dengan
  `RequestTimeout`Teruskan `{ timeout }` ke `connect()` untuk membatasi waktu tunggu itu.

## Tidak tercakup

**BELUM DIVERIFIKASI:**

- **Linux dan macOS.** Suite hanya dijalankan di Windows. Contoh CI menjalankannya di
  Linux, dan belum ada eksekusi oleh CI.
- **Uji `-32022` percobaan ulang korektif.** Suite Python memeriksa apakah klien
  mencoba ulang satu kali menggunakan versi yang sama-sama didukung setelah `-32022`. Port ini tidak melakukannya, karena
  port ini memerlukan klien yang terlebih dahulu menawarkan versi yang tidak dikenal. Opsi
  `supportedProtocolVersions` SDK mungkin memungkinkannya, tetapi hal itu belum diuji.
- **`-32020` dan `-32021` pada probe.** Tidak ada peer yang dibekukan yang mengirimkannya, jadi
  penanganan SDK terhadap hal-hal tersebut tidak dijalankan.
- **Publik `npm ci`.** lockfile mencatat proxy npm internal yang digunakan oleh
  lockfile lain yang di-commit. `npm ci` dari registry publik tidak
  dijalankan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->