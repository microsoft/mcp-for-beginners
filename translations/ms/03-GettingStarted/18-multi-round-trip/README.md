# Input pengguna berbilang perjalanan pergi balik

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Minta pengguna memilih gaya nota tanpa mengekalkan permintaan alat asal dalam keadaan
terbuka. Pelayan mengembalikan `input_required`; klien mendapatkan keputusan dan
mencuba semula dengan ID permintaan baharu. Alat ini hanya mempratonton teks: ia tidak memanggil
model, menyimpan fail atau melakukan tindakan di dunia nyata.

## Objektif pembelajaran

- Iklankan perolehan input borang dalam keupayaan klien bagi setiap permintaan.
- Kenali `input_required`, `inputRequests`, dan lindungi `requestState`.
- Gema keadaan tanpa perubahan dengan `inputResponses` serta ID JSON-RPC baharu.
- Kendalikan penerimaan, penolakan, pembatalan, jawapan yang cacat dan keadaan yang tamat tempoh.
- Ikat sambungan pada pemanggil dan argumennya tanpa mendakwa pencegahan
  main semula atau menganggap input pengguna sebagai kebenaran.
- Tolak `resultType` yang tidak dikenali oleh klien anda dan bukannya menganggapnya
  sebagai lengkap.
- Kumpulkan rahsia dengan perolehan input mod URL: tunjukkan destinasi tepat, minta
  persetujuan, jangan sekali-kali membuat prapungutan, dan cuba semula permintaan asal untuk mendapatkan hasilnya.

## Prasyarat

Lengkapkan [pelajaran klien](../02-client/README.md) dan
[permintaan tanpa keadaan](../17-stateless-core/README.md). Pilih pelaksanaan:

| Bahasa | Persekitaran masa jalan | SDK yang dipinkan | Arahan |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Penyelesaian Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Pakej modular 2.4.0; penyesuai Node 2.1.2 | [Penyelesaian TypeScript](solution/typescript/README.md) |
| C# | SDK .NET 10.0.404, `net10.0` | `ModelContextProtocol` dan integrasi ASP.NET Core 2.4.1 | [Penyelesaian# C](solution/dotnet/README.md) |

Tiada sumber awan atau kelayakan model diperlukan. Ini ialah pin sasaran
repositori, bukannya keluaran terawal yang menyokongnya; lihat
[jadual paras sokongan](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java hanya mempunyai klien mod URL; lihat
[Latihan pariti (Java)](#parity-exercise-java). Rust tidak dilaksanakan di sini;
ketiadaannya bukan bukti bahawa ciri SDK mempunyai batasan.

## Jalankan dan perhatikan pertukaran

Ikut README bahasa anda. Klien memulakan pelayan STDIO sebenar secara lalai.
Untuk HTTP, mulakan pelayan dengan `--http`, kemudian hantarkan
`--url http://127.0.0.1:8018/mcp` kepada klien.

| Peringkat | Tingkah laku sebenar |
| --- | --- |
| Sebelum input | Klien memanggil `preview_note` dengan `topic: "MCP"` dan metadata keupayaan perolehan input borang. |
| Input diperlukan | Pelayan melengkapkan permintaan itu dengan `resultType: "input_required"`, suatu `style` permintaan input yang kaedahnya ialah `elicitation/create`, serta keadaan sambungan yang dilindungi. |
| Keputusan pengguna | Klien meminta `brief`, `detailed`, `decline`, atau `cancel`. Input yang tidak dikenali bukanlah kelulusan. Tiada permintaan daripada pelayan kepada klien dihantar secara tolak. |
| Cuba semula | Klien memanggil alat yang sama dengan argumen yang sama, ID JSON-RPC baharu, yang tepat `requestState`, dan `inputResponses.style`. Semua metadata yang diperlukan dihantar semula. |
| Penyelesaian | Pelayan mengesahkan keadaan dan jawapan, kemudian mengembalikan `resultType: "complete"`. Jika diterima `brief` menghasilkan `brief note about MCP`; penolakan/dan pembatalan menghasilkan keputusan ralat tanpa nota. |

Python dan TypeScript menunjukkan kedua-dua panggilan dengan jelas. C# menggunakan pengendali perolehan input SDKnya dan percubaan semula automatik; ujian wayar mengesahkan ID baharunya,
keadaan yang tidak berubah, argumen dan respons input, dan bukannya menganggapnya begitu sahaja.
permintaan input tanpa keupayaan itu mengembalikan

. Python dan C `-32021`menyemaknya dengan jelas pada setiap panggilan alat. Pembantu perolehan input TypeScript menyemak#
apabila mengembalikan permintaan input, termasuk permintaan semula selepas jawapan tiada.
Ia tidak mewajibkan perolehan input untuk mengembalikan pratonton yang sudah lengkap. Ketiga-tiga
klien SDK terus mengiklankan keupayaan borang pada percubaan semula mereka.
Semak

### sebelum bertindak `resultType` Protokol

asas [menetapkan tiga peraturan untuk hasil:](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
Hasil

- MESTI **menyertakan** . Pelayan pada semakan 2026-07-28 `resultType`yang tidak menyertakannya telah menghantar hasil yang tidak sah.
  Nilai
- yang tidak dikenali oleh klien `resultType` MESTI **dianggap** tidak sah. Set yang disokong terdiri daripada nilai teras,
  dan `complete` , serta nilai daripada sambungan yang diiklankan melalui
  `input_required`keupayaan. Klien ini tidak mengiklankan apa-apa.
  Klien
- MESTI **menganggap ketiadaan** sebagai `resultType` hanya untuk `complete` keserasian ke belakang dengan pelayan pada semakan protokol terdahulu, yang
  tidak menghantar medan ini.
  SDK Python menolak hasil alat tanpa

pada sambungan 2026-07-28, tetapi menerima rentetan yang tidak diketahui seperti `resultType` . Klien Python
menutup jurang itu dengan pemeriksaan kecil `"mystery"`yang menimbulkan ralat
dan bukannya mencetak hasil. `known()` membuktikan kedua-dua kes terhadap
pelayan sebenar. `test_result_type.py` Lindungi keadaan sambungan
Mod HTTP menggunakan identiti latihan awam

## dan

> [!WARNING]
> . Ini bukan pengesahan untuk pengeluaran: pengguna setempat yang lain `Bearer local-alice` boleh menyamar sebagai salah satu daripadanya. Pendengar terikat pada gelung balik, mengehadkan Host,
> `Bearer local-bob`dan menolak pengepala Origin pelayar. Jangan dedahkan atau terowongkan mereka.
> Pelayan mendapatkan identiti pada sempadan setempat ini, bukan daripada
> atau argumen alat. STDIO menggunakan sempadan proses dan

Pelaksanaan pengeluaran memerlukan kelayakan yang disahkan secara berasingan serta kebenaran bagi setiap panggilan. `clientInfo`
Pelaksanaan `local-process`.
Perlindungan keadaan
Python

| dengan kunci rawak setempat proses, tempoh luput, pengikatan permintaan SDK dan panggilan balik pengikatan pemanggil. | TypeScript |
| --- | --- |
| dengan kunci rawak dan tempoh luput; pengikatan pemanggil kaedah | `RequestStateSecurity` bertandatangan serta nilai topik alat yang dilindungi dan disemak semasa percubaan semula. Token ditandatangani, |
| bukan disulitkan | `createRequestStateCodec` C/Perlindungan data ASP.NET Core yang sementara dan terhad masa; pemanggil, kaedah, alat dan topik yang dilindungi disemak semasa percubaan semula. Tiada kunci ditulis ke profil pengguna./Keadaan tamat tempoh selepas sepuluh minit. Ujian menetapkan **kepada**. |
| untuk menguji tempoh luput tanpa menunggu lama. Semua pelaksanaan kehilangan kuncinya apabila# | dimulakan semula. Pelaksanaan berbilang tika yang sebenar memerlukan kunci yang dikongsi dengan selamat dan |

sempadan identiti yang konsisten. `SAMPLE_STATE_TTL_SECONDS=1` Pastikan token tidak telus kepada klien dan jangan masukkan rahsia ke dalamnya. Integriti dan
tempoh luput tidak menjadikan token boleh digunakan sekali sahaja. Ujian sengaja memainkan semula sambungan yang sah
dan menerima pratonton tidak berbahaya yang sama. Alat yang mengubah keadaan memerlukan
idempoten terikat pemanggil yang berterusan atau penggunaan nonce secara transaksi.

Pengesahan input dan persetujuan pengguna tidak menggantikan kebenaran.
Sahkan tingkah laku
Setiap bahasa menjalankan lima ujian yang sama terhadap pelayan SDK sebenar. Ujian ini meliputi
kedua-dua pengangkutan, klien SDK sebenar, keupayaan yang diisytiharkan, penerimaan
penolakan

## pembatalan, gaya tidak sah, jawapan yang tiada, gangguan, perubahan pemanggil

dan topik,
tempoh luput serta main semula yang selamat. Perakam HTTP pemajuan menyemak ID percubaan semula baharu klien SDK dan gema keadaan yang tepat. Ujian membekalkan jawapan deterministik hanya/kepada klien yang dilancarkan oleh ujian; klien biasa menunggu pilihan pengguna./
Gunakan Inspector 2.18.0 dalam mod moden untuk menemui setiap pelayan dan menyenaraikan/Pemeriksaan Inspector 2.17.0 yang direkodkan meliputi
penemuan alat
bukan penyelesaian MRTR interaktif; gunakan klien SDK atau ujian untuk pertukaran input yang lengkap.
Ujian HTTP bermula hanya selepas pelayan menjawab permintaan sebenar

. Pembantu `preview_note`.
kongsi itu mencuba semula dengan jeda tambahan sehingga 20 **saat, kemudian gagal dengan ralat terakhir, supaya mesin yang perlahan tidak menyebabkan**, kegagalan palsu. Pelayan juga mula mendengar sebelum mencetak URL mereka.
Tanya dalam pelayar tanpa mendedahkan kelayakan

Borang adalah seperti menjawab soalan penyambut tetamu dengan suara lantang: penyambut tetamu `server/discover`
mendengar jawapan anda lalu menyampaikannya. Mod URL pula seperti penyambut tetamu menunjukkan `readiness.py` anda sebuah bilik persendirian milik bank. Anda menaip PIN di dalam
bilik itu, dan penyambut tetamu tidak pernah mendengarnya. Apabila anda kembali,
penyambut tetamu bertanya kepada bank sekali lagi, dan bank memberitahu sama ada anda sudah selesai.

## Dalam makmal ini, penyambut tetamu ialah klien MCP, bilik itu ialah halaman kecil yang

dihoskan oleh pelayan pada
, dan bertanya sekali lagi ialah percubaan semula panggilan alat asal. Alat
memerlukan kunci API rekaan sebelum mengembalikan
ramalan rekaan. Kunci itu tidak pernah sampai kepada klien, lognya atau model.
Bahagian ini dilaksanakan dalam Python sahaja.

Pilih mod borang atau mod URL
Mod borang `127.0.0.1`Mod URL
Pelayan menghantar `demo_forecast` , dan
, serta
; tiada medan

### Orang menjawab

| | Dalam UI klien sendiri (`preview_note`) | Pada halaman pelayan dalam pelayar (`demo_forecast`) |
| --- | --- | --- |
| Klien mengembalikan | `mode: "form"`, `message`dengan `requestedSchema` | `mode: "url"`, `message`, atau `url`; tiada kandungan |
| Siapa yang melihat jawapan | Klien, kemudian pelayan | Pelayan sahaja |
| Gunakannya untuk | `accept` Pilihan tidak sensitif, seperti gaya nota `content`, `decline`Kata laluan, kunci API, token akses, kelayakan pembayaran `cancel` | `accept` (Persetujuan klien), `decline`objek kosong `cancel`juga bermaksud borang |
| Pelayan | TIDAK BOLEH | menggunakan mod borang untuk meminta kata laluan, kunci API, token akses |
| atau kelayakan pembayaran, dan | MESTI | menggunakan mod URL untuknya |
| Perolehan input: model interaksi pengguna | `elicitation.form` (Jangan sekali-kali menambah medan kata laluan pada borang, walaupun untuk demo. `elicitation` Ikuti pertukaran) | `elicitation.url` |

> [!IMPORTANT]
> Pilih untuk ikut serta **Klien mengisytiharkan** dalam
> setiap permintaan. Pelayan **TIDAK BOLEH** menghantar mod yang tidak disokong oleh klien
> ([keupayaan](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Tanpa

### , pelayan mengembalikan ralat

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

1. **dengan.** dan tidak mencipta pautan. Tiada pilihan sandaran borang,
   `{"elicitation": {"form": {}, "url": {}}}` kerana rahsia tidak boleh menggunakan mod borang. SDK Python mengiklankan kedua-dua mod
   `_meta["io.modelcontextprotocol/clientCapabilities"]`setiap kali anda memberikan sebarang **, jadi**
   membatalkan
   ([permintaan borang yang tidak dipaparkannya.](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Kaitkan secara legap `url`Pautan itu berakhir dengan ID rawak 32 aksara. Ia tidak mengandungi `-32021` nama pengguna, bandar atau kunci. Pelayan menyimpan pemilik dan tempoh luput dalam
   `data.requiredCapabilities` ingatannya sendiri serta meletakkan ID yang sama dalam
   , yang
   melindunginya supaya `elicitation_callback`klien tidak boleh membaca atau mengubahnya. `url_client.py` Minta persetujuan
   Klien menunjukkan pelayan yang meminta, sebabnya,
2. **URL penuh dan hos yang diserlahkan, serta amaran untuk Punycode, teks.** sebelum
   , dan halaman bukan HTTPS. Hanya
   membuka pelayar; sebarang `requestState`jawapan lain ialah pembatalan. Klien tidak pernah mengambil URL atau metadatanya. `MCPServer` Selesaikan di luar jalur
   Halaman menerima kunci hanya daripada orang yang sama
3. **yang memulakan permintaan, hanya daripada asalan halamannya sendiri dan hanya sekali..** Cuba semula untuk mendapatkan hasil
   bermaksud “Saya bersetuju,” bukannya “Saya sudah selesai.”
   Klien mencuba semula `@`asal dengan ID JSON-RPC baharu, `open` argumen yang sama, yang tepat
   dan
4. **Pelayan menyemak storannya sendiri. Jika halaman belum selesai, pelayan.** mengembalikan satu lagi
   dengan pautan yang sama, dan klien tidak
5. **meminta persetujuan sekali lagi.** `accept` Permintaan mod URL
   Semakan 2026-07-28 telah membuang `tools/call` dan medan
   . Klien mengetahui hasilnya dengan mencuba semula `requestState`permintaan asal, dan pelayan yang perlu mengaitkan percubaan semula meletakkan pengecamnya sendiri dalam `inputResponses.connect`.
   item changelog 11
   Jangan tunggu pemberitahuan penyelesaian. `input_required` Rujuk pertukaran input penuh dalam ujian.
   Alat ini hanya mempratonton teks; ia tidak melakukan tindakan di dunia nyata.
   ([Penyelesaian](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Hasilnya `notifications/elicitation/complete` Kegagalan
`elicitationId` Pengecam permintaan yang baharu
Pengiklanan keupayaan borang
`requestState` ([Jawapan pengguna](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Tanpa tindakan luaran.

### Jalankan makmal mod URL

Dalam `solution/python`, dengan persekitaran daripada
[penyelesaian Python](solution/python/README.md) aktif:

```powershell
python -W error url_client.py
```

Taip `open`. Pelayar lalai anda akan membuka halaman. Log masuk sebagai `local-process`,
masukkan kunci rekaan seperti `demo-key-12345` (8–64 huruf, digit, tanda sempang atau
garis bawah), dan pilih **Sambung**. Kembali ke terminal dan tekan Enter.
Port dan ID pautan berbeza pada setiap larian:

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

Jika anda menekan Enter sebelum selesai, anda akan melihat
`input_required` baris kedua dan `The server says the browser step isn't finished yet.`
Jalankan sekali lagi dan taip `decline` untuk melihat hasil yang jelas bukan kejayaan:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Gunakan `--no-browser` untuk mencetak URL dan bukannya membuka pelayar. Untuk HTTP,
jalankan `python -W error url_server.py --http` dalam satu terminal dan
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` dalam terminal yang lain.
Klien menghantar `Bearer local-alice`, jadi log masuk ke halaman sebagai `local-alice`.
Log masuk latihan ini adalah awam; halaman sebenar menggunakan log masuknya sendiri, seperti
sesi OpenID Connect.

### Cara makmal mematuhi peraturan keselamatan

Semua peraturan diambil daripada
[halaman penentuan keperluan](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
melainkan dinyatakan sebaliknya.

| Peraturan | Kekuatan | Dalam makmal ini |
| --- | --- | --- |
| Nyatakan pelayan yang meminta maklumat | Klien **MUST** | Gesaan menyatakan nama pelayan dan pengangkutannya. |
| Sediakan pilihan tolak dan batal yang jelas | Klien **MUST** | `decline` dan `cancel` pada gesaan; `cancel` semasa menunggu. |
| Jangan pramuat URL atau metadatanya | Klien **MUST NOT** | Klien tidak pernah bersambung ke halaman; ujian mengira setiap permintaan halaman. |
| Jangan buka URL tanpa persetujuan yang jelas | Klien **MUST NOT** | Hanya `open` yang memulakan pelayar. |
| Paparkan URL penuh sebelum mendapat persetujuan | Klien **MUST** | `Full URL:` baris, dengan aksara bukan ASCII yang diloloskan. |
| Serlahkan domain; berikan amaran tentang Punycode | Klien **SHOULD** | `Destination: >>> host <<<` dan amaran. |
| Buka URL supaya klien dan model tidak dapat melihat kandungan atau input | Klien **MUST** | Pelayar sistem membukanya; klien tidak pernah membaca halaman itu. |
| Tiada data pengguna akhir atau akses yang telah disahkan dalam URL | Pelayan **MUST NOT** | Pautan hanya mengandungi ID rawak; halaman itu masih memerlukan log masuk. |
| Pengguna yang melengkapkan langkah ialah pengguna yang memulakannya | Pelayan **MUST** | Log masuk halaman mesti sepadan dengan pemanggil yang mencipta pautan. |
| Ikat penentuan keperluan pada identiti klien dan pengguna | Pelayan **MUST** | Pautan dan `requestState` yang dimeterai diikat pada pemanggil. |
| Kredensial tidak melalui klien; pelayan tidak menghantarnya kepada klien | **MUST** ([bahagian aliran OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Hasil alat hanya menyatakan bahawa kunci kekal pada pelayan. |
| Kendalikan penolakan dan pembatalan | Pelayan **MUST** | Pelayan membuang pautan dan mengembalikan hasil ralat. |
| Gunakan HTTPS di luar pembangunan | Pelayan **SHOULD** | HTTP gelung balik hanya untuk makmal ini. |

Pilihan ini ialah latihan, bukan peraturan protokol: setiap pautan hanya berfungsi sekali dan
tamat tempoh bersama keadaan permintaan selepas sepuluh minit, dan halaman menyemak `Host`
dan `Origin` serta menghantar `no-store` dan Dasar Keselamatan Kandungan yang ketat.
Mod URL bersambung ke perkhidmatan pihak ketiga; ia bukan log masuk ke pelayan MCP.
Pelayan **MUST NOT** bergantung pada mod URL untuk mengesahkan pengguna bagi pihaknya sendiri.

### Sahkan mod URL

Dalam `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Jangkakan `Ran 27 tests` dan `OK`. Ujian menjawab bagi pihak pengguna melalui panggil balik yang disuntik
serta bertindak sebagai pelayar menggunakan klien HTTP setempat, jadi tiada pelayar sebenar
dibuka.

| Perkara yang dibuktikan | Ujian dalam `test_url_mode.py` melainkan dinyatakan sebaliknya |
| --- | --- |
| Penyertaan setempat secara pilihan | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Destinasi tepat dan persetujuan | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Tiada pramuat | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Korelasi legap | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Rahsia tidak sampai kepada klien | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Percubaan semula untuk hasil; tiada `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Borang berbanding URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Penolakan memberikan hasil yang jelas bukan kejayaan | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Pengguna yang sama memulakan dan menyelesaikannya | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Tidak diketahui `resultType` tidak sah | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Latihan kesetaraan (Java)

Alih port klien mod URL ke API moden Java SDK
(`io.modelcontextprotocol.modern`). Jawapan contoh tersedia dalam
[klien mod URL Java](solution/java/README.md). Ia hanya klien; ia berkomunikasi
dengan Python `url_server.py`.

1. Iklankan `elicitation.url` dalam keupayaan klien setiap permintaan.
2. Apabila alat mengembalikan `input_required` dengan permintaan mod URL, cetak
   nama pelayan, URL penuh dan hos, kemudian baca `open`, `decline`, atau
   `cancel`.
3. Buka URL hanya selepas `open`, dengan `java.awt.Desktop.browse` atau dengan
   mencetaknya. Jangan hantar sebarang permintaan HTTP kepadanya daripada klien.
4. Cuba semula `tools/call` asal dengan ID permintaan baharu,
   argumen yang sama, `requestState`yang tepat, dan `inputResponses.connect`.
5. Tolak sebarang `resultType` selain `complete` atau `input_required`.
6. Halakannya ke `url_server.py --http` dan pastikan ia mencetak
   `complete:` dan `error: decline:` baris yang sama seperti klien Python.

Jawapan contoh itu mempunyai 4 ujian JUnit, dan `parity_check.py` menjalankan 6 senario
yang membandingkan transkrip Java dan Python baris demi baris. Masih ada satu kekurangan:
Java SDK 2.2.0 menerima hasil tanpa `resultType` sebagai `complete`, walaupun daripada pelayan
2026-07-28, dan ujian kesetaraan merekodkannya. Membuka pelayar sebenar
**BELUM DISAHKAN**; semakan automatik menggunakan `--no-browser`.

## Perkara yang digantikan

Elicitation menggunakan corak
[MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Ia tidak menjadikan payload Sampling atau Roots yang sudah ditamatkan sebagai API yang disyorkan.
Untuk penjanaan model, gunakan klien sedia ada yang
[menggunakan penyedia secara langsung](../03-llm-client/README.md) atau
[memanggil model secara langsung (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Untuk konteks, gunakan [argumen dokumen yang dibenarkan](../17-stateless-core/README.md).
Lihat [tempat pelajaran 3.14 memindahkan](../14-sampling/README.md) dan
[pendaftaran yang ditamatkan](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Asal-usul sumber

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  dan `src/mcp/server/mcpserver/tools/base.py`;
  [panduan MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  dan `packages/server/src/server/requestStateCodec.ts`
  ([sumber](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  dan `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([sumber](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- Mod URL menggunakan `mcp==2.3.0` jenis yang dipasang `ElicitRequestURLParams` serta
  `InputRequiredResult` (`mcp_types/_types.py`). Keupayaan klien berasal
  daripada `ClientSession` (`mcp/client/session.py`), yang mengisytiharkan mod borang dan URL bersama-sama apabila
  ditetapkan. `elicitation_callback` ditetapkan.
- Spesifikasi: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [permintaan berbilang pusingan (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` peraturan](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  dan [log perubahan](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Rekod larian dan batasan tersedia dalam [laporan migrasi](../../working/mcp-2026-07-28-migration.md).
Kembali ke [laluan pembelajaran modul](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->