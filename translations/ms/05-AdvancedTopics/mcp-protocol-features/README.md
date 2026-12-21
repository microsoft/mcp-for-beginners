# Ciri protokol dalam aplikasi MCP tanpa keadaan

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Semua contoh Python boleh laksana menggunakan **3.13.17** dan yang rasmi `mcp` SDK
**2.3.0**. Pasang [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) untuk
`pytest` **9.2.0** dan set kebergantungan yang dikunci.

**Peringkat 5 · Lanjutan · Anggaran 60–120 minit**, tidak termasuk persediaan, muat turun,
dan penyediaan awan. Lengkapkan [Modul 09](../../09-CaseStudy/README.md),
kemudian sediakan [persekitaran ujian setempat](../README.md#run-and-validate).
Masa untuk hidup (TTL) menunjukkan tempoh hasil cache boleh digunakan semula.
JSON-RPC ialah format mesej yang digunakan untuk permintaan, respons dan ralat.
Peristiwa dihantar oleh pelayan (SSE) membawa peristiwa pelayan melalui HTTP.

## Objektif pembelajaran

- Temui keupayaan pelayan tanpa jabat tangan pemulaan.
- Gunakan alat, sumber, templat sumber dan gesaan.
- Laporkan kemajuan khusus permintaan dan bersihkan kerja yang dibatalkan.
- Lengkapkan permintaan berbilang perjalanan pergi balik (MRTR).
- Bezakan ralat protokol daripada kegagalan pelaksanaan alat.
- Gunakan petunjuk cache semasa, peraturan pengelogan dan sempadan sambungan.

## Jalankan contoh sebenar

Daripada `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Pelayan [pelayan](../../../../05-AdvancedTopics/samples/advanced_server.py) dan
[klien](../../../../05-AdvancedTopics/samples/advanced_client.py) ialah kod sumber boleh laksana untuk
pelajaran ini. Klien melancarkan subproses stdio sebenar dengan `sys.executable`,
menggunakan `Client(..., mode="2026-07-28")`, dan memanggil penemuan, penyenaraian alat,
pembacaan sumber, pengambilan gesaan dan alat yang meminta input. Ia tidak memanggil
`initialize()` atau mengiklankan Roots, Sampling atau Logging.

Klien mencetak `Protocol: 2026-07-28 complete`, senarai alat, sumber,
dan hasil daripada alat ringkasan dan pemerhatian. Perintah ujian melaporkan ringkasan
lulus/gagal. Jika `mcp` import gagal, aktifkan persekitaran daripada
persediaan [modul](../README.md#run-and-validate) dan jalankan perintah itu sekali lagi.

## Penemuan dan metadata permintaan

`server/discover` mengiklankan versi, keupayaan dan identiti pelayan yang disokong
. Setiap permintaan membawa versi dan keupayaan kliennya secara berasingan
dalam `_meta`; pengenalpastian klien disyorkan. SDK
mengisi medan ini secara automatik. Penemuan bukan sesi yang disahkan atau pemberian kebenaran.
Jangan percayai metadata identiti klien sebagai bukti pemanggil.

Klien memanggil `client.session.send_discover("2026-07-28")`,
secara jelas, mengesahkan hasil yang dikembalikan `DiscoverResult`, lalu menggunakannya. Dalam SDK 2.3.0, memaksa
moden boleh mengisi penemuan sintetik terlebih dahulu; sekadar memanggil
`session.discover()` selepas itu tidak membuktikan bahawa prob pada wayar telah berlaku.
Penggunaan hasil sebenar mengemas kini metadata setempat tanpa mewujudkan sesi
protokol.

Hasil biasa yang berjaya membawa `resultType: "complete"`. Penemuan,
penyenaraian, pembacaan sumber dan penyenaraian templat sumber turut membawa `ttlMs`
dan `cacheScope`. TTL sifar bermaksud tiada penggunaan semula kesegaran. Data cache peribadi
mesti kekal terhad kepada pemanggil yang dibenarkan, walaupun URI sumber sepadan.
Kembalikan susunan alat yang deterministik; susunannya tidak semestinya mengikut abjad.

## MRTR

Alat `prepare_brief` memerlukan pilihan khalayak yang tidak sensitif:

1. Klien memanggil alat dengan topik.
2. Pelayan menyemak keupayaan permintaan input klien lalu mengembalikan
   `InputRequiredResult` dengan `elicitation/create` permintaan dan skema objek.
3. Klien mendapatkan khalayak lalu mencuba semula alat yang sama dengan
   `inputResponses`, menggunakan ID permintaan JSON-RPC yang baharu.
4. Pelayan membaca `ctx.input_responses`, mengesahkan jawapan dan mengembalikan
   ringkasan yang lengkap.

Peringkat tinggi `Client` mengendalikan percubaan semula melalui panggil baliknya. Ujian ini turut
menggunakan `client.session.call_tool(..., allow_input_required=True)` untuk memeriksa
hasil perantaraan dan membekalkan respons secara jelas. Pembantu saluran balik legasi SDK 2.3.0
`ctx.elicit()` sengaja tidak **digunakan** oleh pelayan
moden. Tiada kerja yang mempunyai kesan sampingan dilakukan sebelum jawapan disahkan.

Legap `requestState`, jika ada, mesti dikembalikan tanpa perubahan. Lindungi
keadaan pelayan yang mempengaruhi akses atau logik perniagaan dengan pengikatan integriti, prinsipal,
parameter permintaan dan tamat tempoh. Tindakan sekali guna juga memerlukan
perlindungan main semula pada bahagian pelayan. Contoh khalayak baca sahaja ini tidak memerlukan keadaan
sambungan dan tidak menganggap permintaan input sebagai pengesahan atau kelulusan tindakan.

## Kemajuan dan pembatalan

`stream_observations` memproses kelompok sintetik yang terhad. Setiap
rekod yang selesai menghasilkan `ctx.report_progress(...)`; hasil hanya dikembalikan apabila
kelompok selesai. Klien membekalkan panggil balik kemajuan untuk menerima pemberitahuan
khusus permintaan ini.

Gunakan penantian yang peka pembatalan, kelompok terhad, had masa dan `finally`
pembersihan. Jangan tangkap `BaseException` atau sekat pembatalan. Pembatalan
permintaan MCP tidak membalikkan penulisan hiliran. Sebelum mencuba semula
permintaan yang gagal, tentukan sama ada aplikasi memerlukan kunci idempotensi.

Pemberitahuan perubahan jangka panjang tergolong dalam `subscriptions/listen`, iaitu strim respons POST yang dipilih secara
sukarela, bukannya GET tersendiri atau saluran SSE seluruh sesi.
Kemajuan bagi satu operasi kekal pada strim respons operasi itu.

## Sumber, gesaan dan ralat

Pelayan menyediakan `lesson://catalog`, templat
`lesson://documents/{document}`dan `review_evidence`. Parameter dokumen
disenarai benarkan dan bukannya ditafsir sebagai laluan sistem fail. Gesaan
mewujudkan input model yang dicadangkan; ia bukan dasar kebenaran boleh laksana.

| Kegagalan | Pengendalian semasa |
| --- | --- |
| Versi tidak disokong | JSON-RPC `-32022`, dengan versi yang disokong |
| Pengepalaan HTTP/ketidakpadanan pengepala | JSON-RPC `-32020` |
| Keupayaan wajib tiada | JSON-RPC `-32021` |
| Sumber tiada atau parameter tidak sah | JSON-RPC `-32602` |
| Kaedah tidak diketahui | JSON-RPC `-32601` |
| Pengesahan alat/kegagalan penyedia | Hasil alat dengan `isError: true` |

Melalui Streamable HTTP, kod status membawa sebahagian daripada jawapannya:

- Kaedah yang tidak disokong, seperti `ping`yang telah dibuang, mengembalikan HTTP `404` dengan
  `-32601`. Ini berbeza daripada `404` kosong daripada titik akhir yang langsung tidak menuturkan
  MCP.
- POST pemberitahuan yang diterima mengembalikan `202 Accepted` tanpa isi. Teras Julai
  tidak mentakrifkan sebarang pemberitahuan klien yang perlu dihantar oleh klien HTTP; untuk membatalkan
  permintaan HTTP, tutup responsnya.
- Apabila panggilan mengeluarkan kemajuan sebelum selesai, pelayan melakukan komit terhadap
  `text/event-stream` respons. Pelayan SEPATUTNYA menghantar `X-Accel-Buffering: no` supaya
  proksi tidak menimbal respons, dan komen SSE berkala memastikan sambungan terus hidup. Panggilan yang
  tidak mengeluarkan apa-apa mengembalikan JSON biasa.

`test_http_request_contract_and_boundary` dan
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
dalam [tests/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) menyemak setiap kes.

Naikkan `ToolError` SDK untuk kegagalan alat yang dijangka; jangan kembalikan rentetan yang kelihatan berjaya
tetapi bermula dengan "Error". Jangan dedahkan URL penyedia
yang mengandungi kunci, token atau muatan pengecualian mentah.

## Pengelogan dan sambungan

Tulis log operasi ke stderr untuk stdio, bukan stdout. Utamakan
OpenTelemetry untuk telemetri yang digunakan. Pengelogan Protokol telah ditamatkan; jika
mengekalkannya, tetapkan `io.modelcontextprotocol/logLevel` pada **setiap** permintaan
panggilan dan jangan keluarkan mesej protokol bagi panggilan yang tidak memintanya. `logging/setLevel`
dan `ping` telah dibuang.

Tugas jangka panjang telah dipindahkan keluar daripada teras ke dalam
[sambungan Tasks](https://modelcontextprotocol.io/extensions/tasks).
Rundingkan sokongan sambungan secara jelas. Jangan salin bekas contoh
`tasks/result` atau `tasks/list` eksperimen ke dalam pelaksanaan semasa. Contoh teras yang
terhad ini tidak mengiklankan Tasks.

## Uji

Periksa hasil MRTR mentah dalam ujian. Tolak permintaan input dan sahkan
bahawa tiada ringkasan dikembalikan. Tambahkan ujian pembatalan di sekitar operasi penyedia
yang anda kawal, termasuk pembersihan sumbernya, dan bukannya menganggap pembatalan
akan membatalkan tindakan luaran.

## Semak dan imbas kembali

Adakah hasil `input_required` membenarkan kesan sampingan? Tidak. Ia meminta
input tambahan; kebenaran dan sebarang kelulusan yang diperlukan kekal berasingan.
Penemuan menerangkan keupayaan, dan setiap permintaan semasa membawa metadatanya
sendiri dan bukannya bergantung pada sesi protokol.

## Rujukan

- [Log perubahan semakan](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Kod sumber Python SDK pada v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Langkah seterusnya

**Sebelumnya:** [pengangkutan tersuai](../mcp-transport/README.md) ·
**Seterusnya:** [penaakulan berbilang ejen yang adversarial](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->