# Contoh sumbangan CSV setempat

Pelajaran ini menyasarkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pertengahan. **Anggaran masa:** 45–90 minit, tidak termasuk persediaan dan
muat turun kebergantungan.

Pelayan yang ditulis untuk kurikulum ini menggunakan SDK Python rasmi untuk menunjukkan
sumbangan yang berguna tanpa pangkalan data, model, kunci API atau perkhidmatan rangkaian.
Ia menggunakan `mcp==2.3.0` dan CPython `3.13.17`. Versi minimum Python SDK
ialah 3.10; masa jalan lain belum disahkan sepenuhnya untuk sampel ini.

## Perkara yang akan anda lakukan

Jalankan klien yang memulakan pelayan setempat, menemui alatnya dan memintanya
meringkaskan, menapis dan menukar CSV (nilai dipisahkan koma) teks. Kemudian ubah
penapis klien dan ramalkan hasilnya. Anda memerlukan pengetahuan asas tentang Python, JSON,
terminal dan panggilan alat MCP daripada
[pelajaran komuniti](../../README.md).

Anda memerlukan salinan setempat repositori ini, CPython `3.13.17`, terminal,
dan akses rangkaian untuk memasang pakej yang dipinkan. Akaun atau kunci API tidak
diperlukan. Gunakan data sintetik: jangan letakkan data CSV peribadi atau sulit dalam
kod contoh, isu awam atau log.

## Sediakan dan jalankan

Dari akar repositori, masuk ke direktori sampel dan cipta persekitaran Python
yang terasing. Pemasangan pakej memerlukan akses rangkaian; menjalankan
sampel tidak memerlukannya.

Dalam Windows PowerShell, dengan CPython yang dipilih pada `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

Pada macOS atau Linux:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Semak output versi sebelum meneruskan. Ujian dan klien telah dijalankan pada
Linux dengan CPython `3.13.17`. Langkah tepat untuk mencipta persekitaran maya baharu dan
CPython `3.13.17` pada macOS dan Windows adalah **BELUM DISAHKAN** kerana ia belum
dijalankan. Pada Windows dengan CPython `3.13.14`, masalah tamat masa penemuan dan
penutupan berlaku sekali-sekala; ini tidak semestinya menunjukkan kesilapan persediaan.
Untuk penggunaan masa jalan sahaja, pasang `requirements.txt` sebaliknya; arahan ujian
memerlukan `requirements-test.txt`.

Klien melancarkan `csv_server.py` dengan pentafsir yang sama, menghantar
`server/discover`sebenar, menyemak dan menggunakan hasilnya, menyenaraikan alat itu serta memanggil ketiga-tiga
operasi. Ia meminkan semakan moden; ia tidak berundur kepada jabat tangan pemulaan
legasi. Kegagalan diteruskan dan bukannya dipaparkan
seolah-olah hasil berjaya. Pelayan hanya menulis mesej protokol ke stdout;
diagnostik SDK dihantar ke stderr.

Output JSON merangkumi `protocol: "2026-07-28"`, alat bernama
`csv_processor`, ringkasan dengan `rowCount: 2`, penapis yang memulangkan Grace di
New York, dan dua rekod yang ditukar. `supported_versions` ialah senarai sebenar yang diiklankan oleh
pelayan, bukannya jangkaan tetap bahawa ia hanya menyokong
satu semakan.

## Cuba penapis lain

1. Buka `client.py` dalam penyunting teks. Cari `filter_value="York"` dan ubah
   `York` kepada `London`. Simpan fail.
2. Dari direktori sampel, jalankan semula klien menggunakan pentafsir yang sama:
   `.\.venv\Scripts\python.exe client.py` dalam PowerShell, atau
   `.venv/bin/python client.py` pada macOS/dan Linux.
3. Dalam `results.filter`, jangkakan `filteredRowCount` menjadi `1` dan `data` menjadi
   mengandungi Ada di London dan bukannya Grace di New York. Ringkasan dan
   penukaran masih mengandungi kedua-dua rekod.
4. Tukar `London` kembali kepada `York` dan simpan. Jalankan semula klien dan ujian untuk
   memulihkan dan mengesahkan contoh asal.

Mengapakah penapis sepadan dengan London? Ia menyemak sama ada nilai penapis muncul
sebagai subrentetan literal yang peka huruf besar-kecil dalam medan `city` .

## Penyelesaian masalah

- **Versi Python berbeza atau arahan tidak ditemui:** pasang CPython
  `3.13.17` dan pastikan pentafsir berversi itu berada dalam laluan terminal anda.
  Cipta semula persekitaran maya menggunakan pentafsir tersebut.
- **Pemasangan pakej gagal:** semak akses rangkaian dan jalankan semula arahan pemasangan
  dari direktori ini. Keperluan ujian turut memasang SDK.
- **`No module named mcp` atau `pytest`:** gunakan Python persekitaran maya
  yang ditunjukkan di atas dan pasang `requirements-test.txt` ke dalam persekitaran itu.
- **`server/discover` tamat masa:** pastikan persekitaran maya menggunakan
  versi dan kebergantungan Python yang didokumenkan, kemudian cuba lagi. Klien menunggu
  sepuluh saat untuk respons; permulaan pelayan yang lambat boleh melebihi had itu.
- **Ralat tentang pengepala CSV atau lebar baris:** sediakan pengepala yang tidak kosong dan unik
  serta bilangan medan yang sama dalam setiap baris. Lihat had di bawah.
- **Klien atau ujian gagal selepas percubaan penapis:** pulihkan `York` dalam
  `client.py`; ujian klien yang didokumenkan menjangkakan contoh asal.

## Kontrak alat

Semua panggilan memerlukan `csv_data` (teks CSV) dan `operation`.

| Operasi | Argumen tambahan | Hasil berstruktur |
| --- | --- | --- |
| `summary` | Tiada | Lajur, bilangan, lima baris sampel pertama |
| `filter` | `filter_column`, `filter_value` | Bilangan dan rekod yang sepadan |
| `convert` | Tiada | `columns`, `rowCount`, semua baris dalam `data` |

Medan ringkasan ialah `columns`, `columnCount`, `rowCount`, dan `sampleRows`.
Medan penapis ialah `originalRowCount`, `filteredRowCount`, dan `data`.

Penapisan ialah padanan **subrentetan literal** yang peka huruf besar-kecil, bukannya ungkapan
nalar. Nilai penapis kosong sepadan dengan setiap baris. Argumen penapis pada
operasi lain dianggap ralat. Penukaran mengekalkan nilai sebagai rentetan,
termasuk pengecam seperti `"001"`. CSV yang hanya mengandungi pengepala adalah sah dan memulangkan
tiada baris data.

Pelayan menerima maksimum 16,384 bait UTF-8, 100 baris data dan 32 lajur.
Pengepala mestilah tidak kosong dan unik, dan setiap rekod mesti sepadan dengan lebar pengepala
. Koma dan baris baharu dalam petikan disokong. Rekod kosong tanpa medan
ditolak sebagai ketidakpadanan lebar. Input yang tiada, operasi yang tidak disokong,
CSV yang cacat dan had yang dilepasi menghasilkan keputusan alat ralat yang jelas.

Pelayan tidak menerima URL, membuka fail, menilai formula atau membuat inferens
tentang jenis data berangka. Penukaran memulangkan rekod yang serasi dengan JSON; ia tidak
mengeksport hamparan. Ini ialah had pada peringkat aplikasi, bukannya had saiz mesej atau kadar pada
peringkat pengangkutan. Hos masih perlu mengehadkan mesej masuk,
keserentakan dan jumlah sumber proses. Latihan setempat ini tidak
menunjukkan penggunaan HTTP jauh, pengesahan, penerbitan ke pendaftaran
atau penyepaduan UI hos.

## Ujian

`python -m pytest -q` menguji SDK rasmi yang dipasang menggunakan subprocess
stdio sebenar, bukannya pengangkutan olok-olok. Ujian ini merangkumi penemuan, skema input yang dijana,
ketiga-tiga operasi, penapisan literal, medan berpetikan, nilai rentetan yang dikekalkan,
hasil kosong, input cacat, had tepat dan pelanggaran had, serta klien yang didokumenkan. Ujian wayar mentah mengesahkan
metadata moden, sampul hasil yang lengkap dan penolakan versi yang tidak disokong
tanpa menghantar
ada `initialize`.

Tiada langkah kompilasi/atau binaan untuk fail sumber Python ini. Pemasangan,
import, ujian dan pelaksanaan klien hujung ke hujung ialah semakan boleh laksana yang berkaitan; ini bukan binaan pengedaran berpakej.
semakan

## Rujukan

Tingkah laku CSV ialah kod kurikulum, bukannya pustaka standard MCP terbina dalam.
Untuk meneroka API SDK yang digunakan di sini, lihat:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, skema yang diterbitkan daripada jenis dan nama pakej rasmi.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  pendaftaran alat dan penyajian stdio.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` untuk kegagalan aplikasi yang jelas.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  mod klien yang dipinkan dan penemuan bertip/senarai/hasil panggilan.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` dan `adopt`.

Rujukan protokol:
[pemversian dan keserasian MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Perkara utama

Klien menemui alat setempat dan memanggilnya dengan teks CSV. Pelayan
memulangkan hasil berstruktur, mengekalkan rentetan dan menolak input tidak sah.

## Langkah seterusnya

Kembali ke [pelajaran komuniti](../../README.md), atau teruskan ke
[Pengajaran daripada penggunaan awal](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->