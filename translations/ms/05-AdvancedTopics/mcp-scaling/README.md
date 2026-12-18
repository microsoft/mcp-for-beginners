# Skalakan aplikasi MCP tanpa keadaan

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Contoh yang boleh dijalankan menggunakan Python **3.13.17**, `mcp` **2.3.0**, serta
[kebergantungan modul yang dipinkan](../../../../05-AdvancedTopics/requirements.txt).

**Peringkat 5 · Lanjutan · Anggaran 60–120 minit**, tidak termasuk persediaan, muat turun,
dan peruntukan awan. Lengkapkan [Modul 09](../../09-CaseStudy/README.md)
dan sediakan [persekitaran ujian setempat](../README.md#run-and-validate).
Penskalaan meningkatkan kapasiti dengan menambah sumber atau salinan perkhidmatan (replika).
Sebagai contoh, kependaman p95 ialah masa respons yang tidak melebihi nilai tersebut bagi 95% daripada
permintaan yang diukur selesai.
Masa untuk hidup (TTL) ialah tempoh sesuatu hasil cache boleh digunakan semula.
Operasi idempoten boleh diulang tanpa menyebabkan kesan tambahan.
Peristiwa dihantar pelayan (SSE) membawa peristiwa pelayan melalui HTTP. JSON-RPC ialah
format mesej yang digunakan untuk permintaan dan respons.

## Objektif pembelajaran

- Skalakan replika tanpa bergantung pada keadaan sambungan MCP.
- Hadkan CPU, I/O, konkurensi dan kos penyedia.
- Gunakan petunjuk cache tanpa melangkaui sempadan kebenaran.
- Reka bentuk pengendalian kegagalan dan ukur daya pemprosesan serta kependaman ekor.

## Mulakan dengan protokol sebenar

Gunakan [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Ia menyediakan alat aritmetik
menggunakan Streamable HTTP, dan
hanya terikat pada gelung balik dengan semakan Host dan Origin.

Daripada `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

Pelayan mendengar pada `http://127.0.0.1:8000` dan terus berjalan sehingga anda
menekan Ctrl+C. Proses yang sedang berjalan sahaja tidak membuktikan penskalaan. Jika
port sudah digunakan, hentikan perkhidmatan setempat yang lain atau pilih port kosong dalam
salinan contoh sebelum mencuba semula.

Ini ialah data awam **untuk ujian setempat**, bukan penggunaan yang telah diautentikasi.
Untuk beban kerja yang dilindungi, mulakan dengan
[contoh OAuth](../mcp-oauth2-demo/README.md) dan
[keperluan keselamatan](../mcp-security/README.md) sebelum mendedahkan perkhidmatan.

## Penskalaan mendatar dan menegak

Setiap permintaan semasa membawa versi protokol dan keupayaan klien;
tiada jabat tangan pemulaan atau `Mcp-Session-Id`. Replika tanpa keadaan
boleh melayan permintaan secara berasingan. Penemuan bukan penciptaan sesi lekat,
dan senarai katalog tidak berubah mengikut sambungan.

Simpan keadaan aplikasi dalam perkhidmatan kongsi yang dibenarkan, yang dirujuk melalui
pemegang eksplisit yang dikeluarkan oleh pelayan. Data ujian
[konteks](../../../../05-AdvancedTopics/samples/advanced_server.py) sengaja menyimpan pemegangnya yang
berjangka hayat pendek dalam satu proses: ia menunjukkan pemilikan dan tempoh luput,
**bukannya** storan teragih. Memindahkannya ke belakang pengimbang beban tanpa
menggantikan storan itu akan menyebabkan pemegang tidak tersedia pada replika lain.

Untuk penskalaan menegak, gunakan semula sambungan penyedia, jadikan I/O peka terhadap pembatalan,
elakkan penyekatan gelung peristiwa, dan hadkan kerja bagi setiap panggilan. Pelayan carian
menggunakan semula satu klien HTTP; `stream_observations` menerima hanya 1-10 rekod.
Gunakan kumpulan pekerja terhad untuk kerja berat CPU dan bukannya mencipta
tugas tanpa had.

## Penyimpanan cache

Penemuan, senarai dan bacaan sumber merangkumi `ttlMs` serta `cacheScope`.
Patuhi TTL sifar dan perbezaan antara data cache awam dengan data cache peribadi.
Kunci cache bagi kandungan yang dilindungi mesti merangkumi konteks kebenaran dan
parameter yang berkaitan; URI kongsi sahaja tidak mencukupi.

Kembalikan alat dalam susunan yang stabil dan batalkan data cache dengan sengaja.
Jangan sekali-kali cache tamat masa huluan atau kegagalan kebenaran sebagai hasil kosong yang
berjaya. Patuhi kesegaran penyedia dan kekangan pelesenan.

## Kebolehpercayaan dan kebolehcerapan

Tetapkan had masa hujung ke hujung dan had masa setiap penyedia. Hadkan percubaan semula, tambahkan jitter
jika sesuai, dan wajibkan idempoten aplikasi untuk kesan sampingan yang dicuba semula. Respons yang terputus bukan bukti bahawa sesuatu operasi tidak dijalankan.
SSE
ID peristiwa dan `Last-Event-ID` penghantaran semula bukan sebahagian daripada
pengangkutan semasa; keluarkan semula permintaan yang sesuai dengan ID JSON-RPC baharu.

Ukur kadar permintaan, kadar ralat, kedalaman baris gilir, penggunaan sumber dan p50/p95/p99
kependaman. Jangan masukkan token dan data alat peribadi dalam telemetri. Asingkan
kegagalan kemasukan, kegagalan penyedia dan ralat protokol.

## Uji dan kumpulkan bukti

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Ini ialah pemeriksaan fungsi, bukan penanda aras kapasiti. Reka bentuk ujian beban
dengan beban kerja tetap, had konkurensi, kependaman sasaran dan belanjawan kegagalan.
Jalankannya terhadap dua replika yang dilindungi dan storan konteks kongsi. Pemeriksaan
setempat tidak membuktikan beban teragih, penskalaan automatik atau pemulihan kegagalan awan; semua itu
memerlukan penggunaan yang diperuntukkan dan pengukuran.

## Semak dan rumuskan

Bolehkah dua replika berkongsi pemegang konteks data ujian ini dengan selamat seperti sedia ada? Tidak.
Pemegang tersebut disimpan dalam satu proses. Penggunaan berbilang replika memerlukan
storan kongsi yang dibenarkan, semakan bagi setiap penggunaan dan kapasiti yang diukur, bukannya
andaian bahawa ujian fungsi membuktikan sasaran daya pemprosesan.

## Langkah seterusnya

**Sebelumnya:** [panggil model secara langsung](../mcp-sampling/README.md) ·
**Seterusnya:** [keselamatan](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->