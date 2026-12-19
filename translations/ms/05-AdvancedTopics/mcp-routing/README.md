# Halakan permintaan alat MCP

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Python **3.13.17** dan `mcp` **2.3.0** daripada modul
[keperluan](../../../../05-AdvancedTopics/requirements.txt).

**Peringkat 5 · Lanjutan · Anggaran 60–120 minit**, tidak termasuk persediaan, muat turun,
dan penyediaan awan. Lengkapkan [Modul 09](../../09-CaseStudy/README.md)
dan sediakan [persekitaran ujian setempat](../README.md#run-and-validate).
Penghalaan memilih destinasi yang mengendalikan permintaan.
Kawalan tekanan balik memperlahankan atau menolak kerja baharu apabila perkhidmatan mencapai kapasitinya.
Operasi idempoten boleh diulang tanpa menyebabkan kesan tambahan.

## Objektif pembelajaran

- Laksanakan penghalaan berasaskan kandungan kepada perkhidmatan yang diketahui.
- Bezakan penghalaan aplikasi daripada penghalaan kaedah HTTP/penghalaan nama.
- Rancang pengimbangan beban dengan had masa, pemeriksaan kesihatan dan kawalan tekanan balik.
- Gunakan keizinan sebelum memilih bahagian belakang.

## Jalankan contoh

Pelayan [lanjutan](../../../../05-AdvancedTopics/samples/advanced_server.py) mendedahkan
`route_query` alat itu melalui SDK MCP rasmi. Enum topiknya memilih
salah satu daripada dua bahagian belakang yang diketahui, `weather` atau `security`, serta mengembalikan teks dan
pengecam sumber. Destinasi yang tidak disokong gagal dalam pengesahan skema.

Daripada `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Klien mencetak penemuan protokol dan dokumen lekapan; ia tidak
memanggil `route_query`. Ujian memanggil alat itu dengan `security` dan menyemak bahawa
hasilnya `source` ialah `security`; ujian itu turut menyemak bahawa URL sewenang-wenangnya
ditolak. Jangkakan ringkasan lulus/gagal pytest. Jika `mcp` tidak dapat diimport,
aktifkan persekitaran dalam [persediaan modul](../README.md#run-and-validate).

Jambatan [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
menunjukkan model memilih alat ini, dengan senarai dibenarkan yang jelas serta kelulusan
sebelum hos membuat panggilan. Model tidak boleh memberikan URL destinasi sewenang-wenangnya
atau menukar alat yang dibenarkan.

## Lapisan penghalaan

| Lapisan | Tanggungjawab |
| --- | --- |
| Pengangkutan HTTP MCP | Padankan `Mcp-Method`/`Mcp-Name` dengan operasi |
| Dasar aplikasi | Semak identiti, keizinan, input dan destinasi |
| Penghala kandungan | Pilih bahagian belakang yang layak untuk topik yang diminta |
| Pengimbang beban | Pilih replika yang sihat dalam bahagian belakang yang dibenarkan |
| Klien pembekal | Hadkan permintaan; gunakan kelayakan khusus perkhidmatan |

Pengepala penghalaan bukan pengesahan identiti. Jangan gunakan pengepala yang dijana model
untuk memintas dasar. Topik atau nama dokumen memilih konteks, bukan keistimewaan.

## Skalakan keputusan dengan selamat

Gunakan peraturan penghalaan yang jelas sebelum memperkenalkan pengelas berasaskan model.
Ukur ralat pengelas, kependaman dan kos berbanding pertanyaan berlabel. Jika sesuatu
pengelas tidak dapat membuat pilihan dengan yakin, kembalikan permintaan tidak disokong secara jelas
atau minta penjelasan melalui
[permintaan berbilang perjalanan pergi balik (MRTR)](../mcp-protocol-features/README.md). Dalam
MRTR, pelayan meminta input dan klien mencuba semula dengan respons tersebut.
Jangan hantar data sensitif secara senyap kepada pembekal lain.

Dalam bahagian belakang yang dibenarkan, gunakan kedalaman baris gilir, kependaman dan kesihatan yang diukur
untuk pengimbangan. Hadkan keserentakan dan percubaan semula; pemanggilan alat yang mempunyai kesan sampingan luaran
memerlukan idempoten sebelum pengambilalihan. Pemutus litar mesti melaporkan
perkhidmatan yang tidak tersedia, bukannya memulangkan hasil rekaan.

MCP tidak lagi menyediakan sesi protokol untuk kelekatan. Letakkan keadaan yang diperlukan merentas
panggilan dalam bahagian belakang kongsi yang dibenarkan dan hantarkan
[pemegang yang dijana oleh pelayan](../mcp-root-contexts/README.md). Katalog penemuan dan alat
tidak boleh berubah mengikut sambungan.

## Latihan

Tambahkan topik ketiga yang dibenarkan, kemudian uji laluannya dan penolakan URL
sewenang-wenangnya. Reka bahagian belakang dengan dua replika dan tentukan had masanya,
had keserentakan, dasar kesihatan dan peraturan percubaan semulanya. Contoh setempat tidak
mengukur beban atau menguji pengambilalihan teragih; uji perkara tersebut dalam
pelaksanaan anda sebelum bergantung padanya.

## Semak dan imbas kembali

Bolehkah model memilih URL bahagian belakang sewenang-wenangnya dalam contoh ini? Tidak. Alat ini
hanya menerima topik `weather` dan `security` . Penghalaan memilih
destinasi selepas semakan dasar; pilihan penghalaan itu sendiri bukan kebenaran.

## Apa yang seterusnya

**Sebelumnya:** [konteks eksplisit](../mcp-root-contexts/README.md) ·
**Seterusnya:** [memanggil model secara langsung](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->