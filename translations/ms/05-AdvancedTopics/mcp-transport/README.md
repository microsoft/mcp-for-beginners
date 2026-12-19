# Sesuaikan pengangkutan tanpa mengubah MCP

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Python **3.13.17** dan `mcp` SDK rasmi **2.3.0**, yang dipinkan dalam
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Peringkat 5 · Lanjutan · Anggaran 60–120 minit**, tidak termasuk persediaan, muat turun,
dan penyediaan awan. Lengkapkan [Modul 09](../../09-CaseStudy/README.md)
dan sediakan [persekitaran ujian setempat](../README.md#run-and-validate).
Pengangkutan membawa mesej MCP antara klien dengan pelayan.
Mesej beracun berulang kali gagal diproses dan memerlukan dasar
pengendalian yang disengajakan, bukannya gelung cuba semula tanpa henti.
Operasi idempoten boleh diulang tanpa menimbulkan kesan tambahan.
Peristiwa dihantar oleh pelayan (SSE) ialah cara pelayan menghantar peristiwa melalui HTTP.
JSON-RPC ialah format mesej yang digunakan untuk permintaan dan respons.
Permintaan berbilang perjalanan pergi balik (MRTR) membolehkan pelayan meminta input sebelum klien
mencuba semula operasi dengan respons.

## Objektif pembelajaran

- Asingkan JSON-RPC/daripada semantik MCP dan mekanisme penghantaran sesuatu pengangkutan.
- Laksanakan baris gilir terhad, pemadanan respons dan pembersihan pembatalan.
- Kekalkan metadata bagi setiap permintaan serta tingkah laku penemuan semasa.
- Nilai reka bentuk Event Grid/dan Event Hubs tanpa mereka-reka antara muka SDK.
- Utamakan pengangkutan standard apabila klien yang boleh saling kendali perlu disambungkan.

## Jalankan contoh

Pengangkutan [baris gilir](../../../../05-AdvancedTopics/samples/queue_transport.py) menunjukkan
sempadan penyesuai. Ia menggunakan `Server` panggilan balik aras rendah awam,
strim memori SDK rasmi dan `ClientSession`.

Daripada `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

Contoh baris gilir menyenaraikan `echo` alat dan mencetak `Bounded queue transport`.
Ujian memaparkan ringkasan lulus/atau gagal. Jika `mcp` tidak dapat diimport, aktifkan
persekitaran daripada persediaan [modul](../README.md#run-and-validate).

Dua baris gilir terhad yang masing-masing membawa satu mesej menghantar `SessionMessage` objek antara
klien dengan pelayan. SDK mengendalikan ID permintaan, penemuan, metadata versi,
skema dan sampul respons. Penyesuai memulakan pelayan dalam kumpulan
tugas lalu membatalkan dan/menyertainya apabila sambungan ditutup. Pengesahan muatan
mengehadkan input gema kepada 1,000 aksara.

Ini ialah **pengangkutan pengajaran dalam proses**, bukannya format wayar broker,
baris gilir tahan lama atau mekanisme kebenaran teragih. Ia tidak mendakwa
kesalinghubungan dengan Event Grid, Event Hubs, Kafka atau Pulsar. Penyesuai rangkaian sebenar
mesti mensirikan dan mengesahkan bingkai serta mengesahkan identiti rakan komunikasinya secara berasingan.

## Kekalkan kontrak semasa

Setiap permintaan berdikari; penemuan tidak mewujudkan sesi.
Gunakan `server/discover`, versi bagi setiap permintaan dan keupayaan klien, serta
`resultType` pada hasil. Senarai stabil menyertakan petunjuk cache semasa. Kekalkan
identiti mesej pengangkutan berbeza daripada ID permintaan JSON-RPC.

Hantar pemberitahuan kemajuan dan diagnostik mengikut skop permintaan bersama
operasi asal. Pulangkan hasil `input_required` MRTR dan proses percubaan semula
oleh klien, bukannya membuat panggilan RPC songsang tanpa diminta. Sahkan sebarang
keadaan sambungan dan jangan membuat kesimpulan tentang kebenaran daripada sekatan baris gilir.

Penghantaran sekurang-kurangnya sekali oleh broker tahan lama tidak menjadikan alat yang mempunyai kesan sampingan
tepat sekali. Tetapkan idempoten aplikasi, penindasan pendua, tempoh
pengekalan terhad, tarikh akhir, pembatalan dan pengendalian mesej beracun. Penghantaran semula
selepas hasil yang tidak pasti tidak boleh menyebabkan operasi berbayar dilaksanakan dua kali secara senyap.

## Alternatif HTTP standard

Contoh [HTTP](../../../../05-AdvancedTopics/samples/http_server.py) menggunakan pengangkutan Streamable HTTP rasmi dan semakan
Host serta Origin gelung balik/. Jalankannya dari direktori modul:

```powershell
python samples\http_server.py
```

Permintaan POST semasa membawa `Mcp-Method` dan `Mcp-Name` apabila diperlukan.
`MCP-Protocol-Version` dan metadata isi mesti sepadan. Strim GET, ID peristiwa SSE,
penghantaran semula `Last-Event-ID` dan pengepala sesi protokol bukan sebahagian daripada
pengangkutan semasa. Pemberitahuan perubahan yang berterusan menggunakan strim POST
`subscriptions/listen` yang dipilih secara pilihan.

Pelayan aritmetik setempat sengaja tidak disahkan dan tidak mengandungi data
yang dilindungi. Gunakan contoh [OAuth](../mcp-oauth2-demo/README.md) sebelum
mereka bentuk penggunaan jauh yang dilindungi.

## Latihan reka bentuk Event Grid dan Event Hubs

Kekalkan titik akhir MCP standard di pinggir dan gunakan broker di sebalik alat,
melainkan klien dan pelayan kedua-duanya sengaja melaksanakan pengangkutan tersuai yang sama.
Ini mengekalkan kesalingkendalian klien dan mengasingkan semantik penghantaran broker
daripada tingkah laku protokol.

Bagi Event Grid, tentukan cara webhook mengakui penerimaan secara berasingan daripada
penyempurnaan alat, cara mengesan peristiwa pendua dan tempat balasan boleh
diambil semula. Bagi Event Hubs, tentukan kunci sekatan, titik semak pengguna,
tertib dan pengekalan. Dalam kedua-dua reka bentuk, gunakan kelayakan terurus, keistimewaan minimum,
penyulitan, telemetri selamat dan kebenaran bagi setiap operasi.

Uji penghantaran tidak mengikut tertib, penghantaran pendua, mesej terlalu besar,
pembatalan, permintaan yang tamat tempoh dan balasan yang hilang. Ukur kependaman dan kedalaman baris gilir
di bawah beban kerja terhad. Ujian contoh baris gilir tidak membuktikan penghantaran broker Azure secara langsung,
penggunaan atau prestasi; semua itu memerlukan sumber yang disediakan
serta ujian berasingan.

## Semak dan imbas kembali

Adakah contoh baris gilir dalam proses menyediakan penghantaran tahan lama? Tidak. Baris gilir terhadnya
menunjukkan pertukaran mesej dan pembersihan dalam satu proses. Penyesuai teragih
memerlukan pengesahan berasingan bagi pengesahan identiti, penghantaran dan tingkah laku
main semula, sambil mengekalkan kontrak permintaan dan respons MCP.

## Rujukan

- [Keperluan pengangkutan](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Langkah seterusnya

**Sebelumnya:** [kejuruteraan konteks](../mcp-contextengineering/README.md) ·
**Seterusnya:** [ciri protokol](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->