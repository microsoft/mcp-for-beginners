# Masukan pengguna multi-putaran

Pelajaran ini membahas [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Minta pengguna memilih gaya catatan tanpa mempertahankan permintaan alat asli yang
masih `input_required`; klien memperoleh keputusan dan
mencoba lagi dengan ID permintaan baru. Alat ini hanya menampilkan pratinjau teks: alat ini tidak memanggil
model, menyimpan file, atau melakukan tindakan di dunia nyata.

## Tujuan pembelajaran

- Iklankan elicitation formulir dalam kemampuan klien di setiap permintaan.
- Kenali `input_required`, `inputRequests`, dan lindungi `requestState`.
- Gema status tanpa perubahan menggunakan `inputResponses` dan ID JSON-RPC baru.
- Tangani penerimaan, penolakan, pembatalan, jawaban yang salah format, dan status yang kedaluwarsa.
- Ikat kelanjutan ke pemanggil dan argumennya tanpa mengklaim adanya pencegahan
  pemutaran ulang atau memperlakukan masukan pengguna sebagai otorisasi.
- Tolak `resultType` yang tidak dikenali klien Anda alih-alih menganggapnya
  selesai.
- Kumpulkan rahasia dengan elicitation mode URL: tampilkan tujuan persisnya, minta
  persetujuan, jangan pernah melakukan prefetch, dan ulangi permintaan asli untuk mengetahui hasilnya.

## Prasyarat

Selesaikan [pelajaran klien](../02-client/README.md) dan
[permintaan tanpa status](../17-stateless-core/README.md). Pilih implementasi:

| Bahasa | Runtime | SDK yang dipatok versinya | Petunjuk |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solusi Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Paket modular 2.4.0; adaptor Node 2.1.2 | [Solusi TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` dan integrasi ASP.NET Core 2.4.1 | [Solusi# C](solution/dotnet/README.md) |

Tidak diperlukan sumber daya cloud atau kredensial model. Ini adalah pin target repositori,
bukan rilis paling awal yang mendukungnya; lihat
[tabel versi minimum yang didukung](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java hanya memiliki klien mode URL; lihat
[latihan kesetaraan (Java)](#parity-exercise-java). Rust belum diimplementasikan di sini;
ketiadaan Rust bukan bukti keterbatasan fitur SDK.

## Jalankan dan amati pertukaran

Ikuti README bahasa Anda. Secara default, klien memulai server STDIO sungguhan.
Untuk HTTP, mulai server dengan `--http`, lalu teruskan
`--url http://127.0.0.1:8018/mcp` ke klien.

| Tahap | Perilaku sebenarnya |
| --- | --- |
| Sebelum masukan | Klien memanggil `preview_note` dengan `topic: "MCP"` dan metadata kemampuan elicitation formulir. |
| Masukan diperlukan | Server menyelesaikan permintaan tersebut dengan `resultType: "input_required"`, sebuah `style` permintaan masukan yang metodenya adalah `elicitation/create`, dan status kelanjutan yang dilindungi. |
| Keputusan pengguna | Klien meminta `brief`, `detailed`, `decline`, atau `cancel`. Masukan yang tidak dikenali bukan persetujuan. Tidak ada permintaan dari server ke klien yang dikirim. |
| Coba lagi | Klien memanggil alat yang sama dengan argumen yang sama, ID JSON-RPC baru, `requestState`yang persis sama, dan `inputResponses.style`. Semua metadata yang diperlukan dikirim lagi. |
| Penyelesaian | Server memvalidasi status dan jawaban, lalu mengembalikan `resultType: "complete"`. Persetujuan `brief` menghasilkan `brief note about MCP`; penolakan/dan pembatalan menghasilkan hasil berupa kesalahan tanpa catatan. |

Python dan TypeScript menampilkan dua pemanggilan secara eksplisit. C# menggunakan
penangan elicitation dan percobaan ulang otomatis dari SDK-nya; pengujian wire memverifikasi ID baru,
status yang tidak berubah, argumen, dan respons masukan, alih-alih mengasumsikannya.

Meminta masukan formulir tanpa kemampuan tersebut akan mengembalikan `-32021`. Python dan C#
memeriksanya secara eksplisit pada setiap pemanggilan alat. Helper elicitation TypeScript memeriksa
saat mengembalikan permintaan masukan, termasuk permintaan ulang setelah jawaban tidak diberikan.
Helper itu tidak mewajibkan elicitation untuk mengembalikan pratinjau yang sudah selesai. Ketiga
klien SDK tetap mengiklankan kemampuan formulir saat mencoba lagi.

### Periksa `resultType` sebelum bertindak

Protokol [dasar](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
menetapkan tiga aturan untuk hasil:

- Hasil **HARUS** menyertakan `resultType`. Server pada revisi 2026-07-28
  yang tidak menyertakannya telah mengirim hasil yang tidak valid.
- Nilai `resultType` yang tidak dikenali klien **HARUS** dianggap
  tidak valid. Himpunan yang didukung mencakup nilai inti, `complete` dan
  `input_required`, serta nilai dari ekstensi yang diiklankan melalui
  kemampuan. Klien ini tidak mengiklankan ekstensi apa pun.
- Klien **HARUS** memperlakukan `resultType` yang tidak ada `complete` sebagai
  kompatibilitas mundur dengan server pada revisi protokol sebelumnya, yang
  tidak mengirimkan kolom tersebut.

SDK Python menolak hasil alat tanpa `resultType` pada koneksi 2026-07-28
, tetapi menerima string tak dikenal seperti `"mystery"`. Klien Python
menutup celah itu dengan pemeriksaan `known()` sederhana yang memunculkan kesalahan
alih-alih mencetak hasil. `test_result_type.py` menguji kedua kasus tersebut terhadap
server sungguhan.

## Lindungi status kelanjutan

> [!WARNING]
> Mode HTTP menggunakan identitas contoh yang bersifat publik `Bearer local-alice` dan
> `Bearer local-bob`. Keduanya bukan autentikasi produksi: pengguna lokal lain
> dapat menyamar sebagai salah satunya. Listener terikat ke loopback, membatasi Host,
> dan menolak header Origin browser. Jangan mengekspos atau meneruskannya melalui tunnel.

Server menetapkan identitas pada batas lokal ini, tidak pernah dari `clientInfo`
atau argumen alat. STDIO menggunakan batas proses dan `local-process`.
Deployment produksi memerlukan kredensial yang divalidasi secara terpisah serta otorisasi
per pemanggilan.

| Implementasi | Perlindungan status |
| --- | --- |
| Python | `RequestStateSecurity` dengan kunci acak yang hanya berlaku dalam proses, masa berlaku, pengikatan permintaan SDK, dan callback pengikatan pemanggil. |
| TypeScript | `createRequestStateCodec` dengan kunci acak dan masa berlaku; penandatanganan metode/pengikatan pemanggil ditambah nilai topik alat yang dilindungi/dan diperiksa saat mencoba lagi. Token ditandatangani, **bukan dienkripsi**. |
| C# | perlindungan data ASP.NET Core yang bersifat sementara dan dibatasi waktu; pemanggil, metode, alat, serta topik dilindungi dan diperiksa saat mencoba lagi. Tidak ada kunci yang ditulis ke profil pengguna. |

Status kedaluwarsa setelah sepuluh menit. Pengujian mengatur `SAMPLE_STATE_TTL_SECONDS=1` menjadi
untuk menguji kedaluwarsa tanpa menunggu lama. Semua implementasi kehilangan kuncinya saat
dimulai ulang. Deployment multi-instance sungguhan memerlukan kunci yang dibagikan secara aman dan
batas identitas yang konsisten.

Jadikan token tidak transparan bagi klien dan jangan masukkan rahasia ke dalamnya. Integritas dan
masa berlaku tidak menjadikan token hanya dapat digunakan sekali. Pengujian dengan sengaja memutar ulang kelanjutan yang valid
dan menerima pratinjau yang sama, yang tidak berbahaya. Alat yang mengubah data akan
memerlukan idempotensi terikat pemanggil yang persisten atau konsumsi nonce transaksional.
Validasi masukan dan persetujuan pengguna tidak menggantikan otorisasi.

## Verifikasi perilakunya

Setiap bahasa menjalankan lima pengujian yang sama terhadap server SDK sebenarnya. Pengujian ini mencakup
kedua transport, klien SDK aktual, kemampuan yang dinyatakan, persetujuan/penolakan/
pembatalan, gaya tidak valid, jawaban yang tidak ada, perubahan akibat manipulasi, perubahan/topik pemanggil,
kedaluwarsa, dan pemutaran ulang yang aman. Perekam HTTP penerus memeriksa ID percobaan ulang baru dari
klien SDK dan gema status yang persis sama. Pengujian memberikan jawaban deterministik hanya
kepada klien yang dijalankan untuk pengujian; klien biasa menunggu pilihan pengguna.

Gunakan Inspector 2.18.0 dalam mode modern untuk menemukan setiap server dan mencantumkan `preview_note`.
Pemeriksaan Inspector 2.17.0 yang direkam mencakup **penemuan alat,**, bukan penyelesaian MRTR interaktif; gunakan klien SDK atau pengujian untuk seluruh pertukaran masukan.
untuk pertukaran masukan secara lengkap.

Pengujian HTTP hanya dimulai setelah server menjawab `server/discover`
permintaan sungguhan. Helper `readiness.py` bersama mencoba lagi dengan jeda bertambah hingga 20
detik, lalu gagal dengan kesalahan terakhir, sehingga komputer yang lambat tidak menyebabkan
kegagalan palsu. Server juga mulai menerima koneksi sebelum mencetak URL-nya.

## Minta masukan di browser tanpa memaparkan kredensial

Formulir seperti menjawab pertanyaan resepsionis dengan suara keras: resepsionis
mendengar jawaban Anda lalu meneruskannya. Mode URL seperti resepsionis yang mengarahkan
Anda ke bilik privat milik bank. Anda mengetik PIN di
bilik itu dan resepsionis tidak pernah mendengarnya. Saat Anda kembali,
resepsionis bertanya lagi kepada bank, lalu bank memberi tahu apakah Anda sudah selesai.

Dalam lab ini, resepsionis adalah klien MCP, bilik adalah halaman kecil yang
dihosting server di `127.0.0.1`, dan bertanya lagi berarti mencoba ulang pemanggilan alat
asli. Alat `demo_forecast` memerlukan kunci API fiktif sebelum mengembalikan prakiraan
fiktif. Kunci tersebut tidak pernah sampai ke klien, log-nya, atau model.
Bagian ini hanya diimplementasikan dalam Python.

### Pilih mode formulir atau mode URL

| | Mode formulir (`preview_note`) | Mode URL (`demo_forecast`) |
| --- | --- | --- |
| Server mengirim | `mode: "form"`, `message`, dan `requestedSchema` | `mode: "url"`, `message`, dan `url`; tanpa kolom |
| Orang menjawab | Di UI milik klien sendiri | Di halaman server, dalam browser |
| Klien mengembalikan | `accept` dengan `content`, `decline`, atau `cancel` | `accept` (hanya persetujuan), `decline`, atau `cancel`; tanpa konten |
| Siapa yang melihat jawaban | Klien, lalu server | Server saja |
| Gunakan untuk | Pilihan yang tidak sensitif, seperti gaya catatan | Kata sandi, kunci API, token akses, kredensial pembayaran |
| Keikutsertaan klien | `elicitation.form` (objek kosong `elicitation` juga berarti formulir) | `elicitation.url` |

> [!IMPORTANT]
> Server **TIDAK BOLEH** menggunakan mode formulir untuk meminta kata sandi, kunci API, token akses,
> atau kredensial pembayaran, dan **HARUS** menggunakan mode URL untuk itu
> ([Elicitation: model interaksi pengguna](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Jangan pernah menambahkan kolom kata sandi ke formulir, bahkan untuk demo.

### Ikuti pertukaran

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **Nyatakan dukungan.** Klien menyatakan
   `{"elicitation": {"form": {}, "url": {}}}` dalam kemampuan setiap permintaan
   `_meta["io.modelcontextprotocol/clientCapabilities"]`. Server **TIDAK BOLEH**
   mengirim mode yang tidak didukung klien
   ([kemampuan](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Tanpa `url`, server mengembalikan kesalahan `-32021` dengan
   `data.requiredCapabilities` dan tidak membuat tautan. Tidak ada pengganti berupa formulir,
   karena rahasia tidak boleh menggunakan mode formulir. SDK Python mengiklankan kedua mode
   setiap kali Anda meneruskan `elicitation_callback`, jadi `url_client.py` membatalkan
   permintaan formulir yang tidak ditampilkannya.
2. **Korelasikan secara tidak transparan.** Tautan diakhiri dengan ID acak 32 karakter. ID ini tidak memuat
   nama pengguna, kota, atau kunci. Server menyimpan pemilik dan masa berlaku dalam
   memorinya sendiri, lalu menyertakan ID yang sama di `requestState`, yang `MCPServer` menyegel agar
   klien tidak dapat membaca atau mengubahnya.
3. **Minta persetujuan.** Klien menampilkan server yang meminta, alasannya,
   URL lengkap, dan host yang disorot, serta peringatan untuk Punycode, teks
   sebelum `@`, dan halaman non-HTTPS. Hanya `open` yang membuka browser; jawaban lainnya
   membatalkan. Klien tidak pernah mengambil URL atau metadatanya.
4. **Selesaikan di luar jalur.** Halaman hanya menerima kunci dari orang yang sama
   yang memulai permintaan, hanya dari origin-nya sendiri, dan hanya sekali.
5. **Coba lagi untuk mengetahui hasilnya.** `accept` berarti "Saya menyetujui," bukan "Saya sudah selesai."
   Klien mencoba lagi `tools/call` yang asli dengan ID JSON-RPC baru,
   argumen yang sama, `requestState`yang persis sama, dan `inputResponses.connect`.
   Server memeriksa penyimpanannya sendiri. Jika halaman belum selesai, server
   mengembalikan `input_required` lain dengan tautan yang sama, dan klien tidak
   meminta persetujuan lagi
   ([permintaan mode URL](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Revisi 2026-07-28 menghapus `notifications/elicitation/complete` dan kolom
`elicitationId` . Klien mengetahui hasilnya dengan mencoba lagi
permintaan asli, dan server yang perlu mengorelasikan percobaan ulang menaruh
`requestState` ([pengenal mereka sendiri dalam item changelog 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Jangan menunggu notifikasi penyelesaian.

### Jalankan lab mode URL

Di `solution/python`, dengan lingkungan dari
[solusi Python](solution/python/README.md) aktif:

```powershell
python -W error url_client.py
```

Ketik `open`. Browser default Anda akan membuka halaman. Masuk sebagai `local-process`,
masukkan kunci rekaan seperti `demo-key-12345` (8–64 huruf, angka, tanda hubung, atau
garis bawah), lalu pilih **Hubungkan**. Kembali ke terminal dan tekan Enter.
Port dan ID tautan berbeda setiap kali dijalankan:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

Jika Anda menekan Enter sebelum selesai, Anda akan melihat baris kedua
`input_required` baris dan `The server says the browser step isn't finished yet.`
Jalankan lagi dan ketik `decline` untuk melihat hasil yang jelas bukan keberhasilan:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Gunakan `--no-browser` untuk mencetak URL alih-alih membuka browser. Untuk HTTP,
jalankan `python -W error url_server.py --http` di satu terminal dan
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` di terminal lain.
Klien mengirim `Bearer local-alice`, jadi masuklah ke halaman sebagai `local-alice`.
Login untuk latihan ini bersifat publik; halaman sungguhan menggunakan login tersendiri, seperti
sesi OpenID Connect.

### Cara lab ini memenuhi aturan keamanan

Semua aturan berasal dari
[halaman elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
kecuali dinyatakan lain.

| Aturan | Kekuatan | Dalam lab ini |
| --- | --- | --- |
| Tunjukkan server yang meminta informasi | Klien **MUST** | Prompt menyebutkan nama server dan transportnya. |
| Sediakan opsi menolak dan membatalkan yang jelas | Klien **MUST** | `decline` dan `cancel` di prompt; `cancel` selagi menunggu. |
| Jangan mengambil URL atau metadatanya terlebih dahulu | Klien **MUST NOT** | Klien tidak pernah terhubung ke halaman; pengujian menghitung setiap permintaan halaman. |
| Jangan buka URL tanpa persetujuan eksplisit | Klien **MUST NOT** | Hanya `open` yang membuka browser. |
| Tampilkan URL lengkap sebelum meminta persetujuan | Klien **MUST** | `Full URL:` baris, dengan karakter non-ASCII di-escape. |
| Sorot domain; beri peringatan tentang Punycode | Klien **SHOULD** | `Destination: >>> host <<<` dan peringatan. |
| Buka URL agar klien dan model tidak dapat melihat konten atau input | Klien **MUST** | Browser sistem yang membukanya; klien tidak pernah membaca halaman. |
| Jangan sertakan data pengguna akhir atau akses yang telah diautentikasi di URL | Server **MUST NOT** | Tautan hanya memuat ID acak; halaman tetap mengharuskan pengguna masuk. |
| Pengguna yang menyelesaikan langkah adalah pengguna yang memulainya | Server **MUST** | Login di halaman harus cocok dengan pemanggil yang membuat tautan. |
| Ikat elicitation dengan identitas klien dan pengguna | Server **MUST** | Tautan dan `requestState` yang disegel terikat dengan pemanggil. |
| Kredensial tidak melewati klien; server tidak mengirimkannya kepada klien | **MUST** ([bagian alur OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Hasil alat hanya menyatakan bahwa kunci tetap berada di server. |
| Tangani penolakan dan pembatalan | Server **MUST** | Server membuang tautan dan mengembalikan hasil berupa kesalahan. |
| Gunakan HTTPS di luar lingkungan pengembangan | Server **SHOULD** | HTTP loopback hanya untuk lab ini. |

Pilihan ini untuk latihan, bukan aturan protokol: setiap tautan hanya dapat digunakan sekali dan
kedaluwarsa bersama status permintaan setelah sepuluh menit; halaman memeriksa `Host`
dan `Origin` serta mengirim `no-store` dan kebijakan keamanan konten yang ketat.
Mode URL terhubung ke layanan pihak ketiga; ini bukan cara masuk ke server MCP.
Server **MUST NOT** mengandalkan mode URL untuk mengotorisasi penggunanya sendiri.

### Verifikasi mode URL

Di `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Harapkan `Ran 27 tests` dan `OK`. Pengujian menjawab atas nama pengguna melalui callback yang disisipkan
dan bertindak sebagai browser menggunakan klien HTTP lokal, sehingga tidak ada browser sungguhan yang
dibuka.

| Yang terbukti | Pengujian di `test_url_mode.py` kecuali dinyatakan lain |
| --- | --- |
| Persetujuan lokal | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Tujuan dan persetujuan yang tepat | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Tanpa pengambilan awal | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Korelasi opak | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Rahasia tidak diberikan kepada klien | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Coba lagi untuk hasilnya; tanpa `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Formulir versus URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Penolakan menghasilkan status bukan keberhasilan yang jelas | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Pengguna yang sama memulai dan menyelesaikan | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Tidak diketahui `resultType` tidak valid | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Latihan kesetaraan (Java)

Portasikan klien mode URL ke API modern SDK Java
(`io.modelcontextprotocol.modern`). Contoh jawaban tersedia di
[klien mode URL Java](solution/java/README.md). Ini hanya klien; klien ini berkomunikasi
dengan Python `url_server.py`.

1. Iklankan `elicitation.url` di kapabilitas klien untuk setiap permintaan.
2. Saat alat mengembalikan `input_required` dengan permintaan mode URL, cetak
   nama server, URL lengkap, dan host, lalu baca `open`, `decline`, atau
   `cancel`.
3. Buka URL hanya setelah `open`, dengan `java.awt.Desktop.browse` atau dengan
   mencetaknya. Jangan kirim permintaan HTTP apa pun ke URL tersebut dari klien.
4. Ulangi permintaan awal `tools/call` dengan ID permintaan baru,
   argumen yang sama, dan `requestState`yang persis sama, lalu `inputResponses.connect`.
5. Tolak nilai `resultType` selain `complete` atau `input_required`.
6. Arahkan ke `url_server.py --http` dan periksa apakah baris
   `complete:` dan `error: decline:` yang dicetak sama dengan milik klien Python.

Contoh jawaban memiliki 4 pengujian JUnit, dan `parity_check.py` menjalankan 6 skenario
yang membandingkan transkrip Java dan Python baris demi baris. Masih ada satu celah:
Java SDK 2.2.0 menerima hasil tanpa `resultType` sebagai `complete`, bahkan dari server
2026-07-28, dan pengujian kesetaraan mencatat hal itu. Membuka browser sungguhan
**BELUM DIVERIFIKASI**; pemeriksaan otomatis menggunakan `--no-browser`.

## Pengganti dari pendekatan ini

Elicitation menggunakan pola
[MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Ini tidak mengubah payload Sampling atau Roots yang sudah usang menjadi API yang direkomendasikan.
Untuk pembuatan model, gunakan klien
[penyedia langsung](../03-llm-client/README.md) atau
[panggil model secara langsung (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Untuk konteks, gunakan [argumen dokumen yang diizinkan](../17-stateless-core/README.md).
Lihat [tempat pelajaran 3.14 memindahkan](../14-sampling/README.md) dan
[registri yang sudah usang](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Asal sumber

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  dan `src/mcp/server/mcpserver/tools/base.py`;
  [panduan MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  dan `packages/server/src/server/requestStateCodec.ts`
  ([sumber](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  dan `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([sumber](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- Mode URL menggunakan `mcp==2.3.0` tipe `ElicitRequestURLParams` yang terpasang dan
  `InputRequiredResult` (`mcp_types/_types.py`). Kapabilitas klien berasal
  dari `ClientSession` (`mcp/client/session.py`), yang menyatakan mode formulir dan URL secara bersamaan setiap kali sebuah
  ditetapkan. `elicitation_callback` Spesifikasi:
- Spesifikasi: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [permintaan multi-putaran (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` aturan](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  dan [catatan perubahan](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Catatan proses yang direkam dan batasannya tersedia di [laporan migrasi](../../working/mcp-2026-07-28-migration.md).
Kembali ke [jalur pembelajaran modul](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->