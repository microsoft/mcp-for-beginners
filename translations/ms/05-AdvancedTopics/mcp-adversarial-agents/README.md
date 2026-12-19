# Penaakulan adversarial berbilang ejen dengan MCP

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Python **3.13.17**, `mcp` **2.3.0**, dan `openai` **3.44.0**, dipinkan dalam
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Peringkat 5 · Lanjutan · Anggaran 60–120 minit**, tidak termasuk persediaan, muat turun,
dan penyediaan awan. Lengkapkan [Modul 09](../../09-CaseStudy/README.md)
dan sediakan [persekitaran ujian setempat](../README.md#run-and-validate).
Di sini, adversarial bermaksud ejen sengaja mempertimbangkan hujah yang bertentangan;
ini tidak memberi mereka kebenaran untuk memintas perlindungan alat.
Garis dasar ialah pendekatan perbandingan, seperti menjawab soalan yang sama
dengan satu ejen, yang digunakan untuk menilai perdebatan.

## Objektif pembelajaran

- Berikan peranan penaakulan yang bertentangan kepada ejen bebas berdasarkan bukti MCP yang dikongsi.
- Kekalkan asal usul bukti sambil memastikan perbualan setiap ejen kekal berasingan.
- Tambahkan langkah hakim yang terhad dan melaporkan ketidakpastian.
- Bezakan persetujuan dalam perdebatan daripada ketepatan dan kuatkuasakan dasar alat secara berpusat.

## Terokai contoh

Fungsi [debate](../../../../05-AdvancedTopics/samples/debate.py) menggunakan SDK penyedia semasa dan MCP
rasmi `Client`. Fungsi ini mendapatkan bukti baca sahaja yang sama melalui
`route_query`, kemudian menghantarnya kepada dua panggilan Responses yang berasingan:

| Peranan | Arahan |
| --- | --- |
| Pihak | Berhujah menyokong dakwaan itu dengan memetik sumber dan menyatakan ketidakpastian |
| Menentang | Berhujah menentang dakwaan itu menggunakan bukti yang sama |
| Hakim | Bandingkan kedua-dua hujah dengan bukti; persetujuan bukan bukti |

`asyncio.TaskGroup` mengehadkan dua tugasan hujah selari dan membatalkan tugasan
sejajar jika salah satu gagal. Panggilan penyedia ketiga yang berasingan menilai hasilnya.
Setiap hujah dihadkan kepada 400 token output; hakim dihadkan kepada 500 token.
Tiada penciptaan ejen secara rekursif atau gelung perdebatan tanpa had.

Bukti datang daripada lekapan sintetik eksplisit dalam
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Ia tidak dipersembahkan sebagai
cuaca semasa atau sebagai pengganti apabila penyedia gagal. Untuk latihan penyelidikan
langsung, gantikannya dengan sengaja dengan
[pelayan carian yang telah diuji](../web-search-mcp/README.md), sambil mengekalkan URL dan tarikh.

## Jalankan dan uji

Daripada `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

Ujian ini memanggil `debate` dengan klien MCP moden sebenar dan penyedia yang dipalsukan.
Ujian ini menyemak bukti yang dikongsi, peranan yang bertentangan, panggilan berasingan,
input hakim, had output dan pengendalian kegagalan. Jambatan
[Foundry](../mcp-foundry-agent-integration/README.md) menyediakan corak
penggunaan dan kelayakan untuk aplikasi hos langsung.

Untuk memanggil perdebatan daripada hos itu, berikan klien penyedia yang dikonfigurasikan,
`Client(..., mode="2026-07-28")`, nama penggunaan dan dakwaan yang terhad.
Simpan kelayakan penyedia di luar gesaan dan argumen alat.
Ujian setempat tidak menguji perdebatan model langsung atau membuktikan peningkatan
kualiti mahupun tingkah laku pengebilan awan. Penilaian perkara tersebut memerlukan kelayakan
dan set data penilaian.

## Had dan keselamatan

Dua ejen mungkin berkongsi andaian palsu yang sama. Hakim mungkin mengutamakan prosa yang lancar
berbanding bukti. Nilai corak ini berbanding garis dasar satu ejen menggunakan
soalan yang jawapannya diketahui, semakan petikan dan tinjauan manusia. Ukur juga
kependaman dan kos tambahan selain kadar ralat.

Akses alat kekal sebagai keputusan dasar/pelayan hos. Peranan yang bertentangan tidak memberikan
kebenaran untuk melaksanakan kod, menyemak imbas sumber peribadi atau memintas kelulusan.
Contoh ini sengaja tidak mendedahkan sebarang alat pelaksanaan kod sewenang-wenangnya.
Teks yang diperoleh kekal sebagai data tidak dipercayai, walaupun dipetik oleh kedua-dua ejen.

MCP tidak mempunyai sesi protokol yang berkongsi sejarah ejen secara tersirat. Fungsi ini
menghantar himpunan bukti eksplisit kepada panggilan penyedia yang berasingan.
Jika anda menyimpan artifak perdebatan, pautkan pemegang kepada prinsipal yang disahkan,
hadkan tempoh penyimpanan dan sahkan semula kebenaran untuk bacaan.

## Latihan

Bina set penilaian kecil yang mengandungi dakwaan yang samar dan palsu. Bandingkan hasil
daripada ejen tunggal, perdebatan dan semakan manusia. Tambahkan kes kegagalan penyedia
dan pastikan aplikasi melaporkan kegagalan, bukannya mereka-reka
hujah atau mengisytiharkan konsensus.

## Semak dan imbas kembali

Jika kedua-dua ejen bersetuju, adakah dakwaan itu terbukti? Tidak. Mereka mungkin berkongsi andaian palsu
atau bukti yang mengelirukan. Semak sumber secara berasingan dan bandingkan perdebatan itu
dengan garis dasar; hos tetap menguatkuasakan kebenaran alat yang sama.

## Seterusnya

**Sebelumnya:** [ciri protokol](../mcp-protocol-features/README.md) ·
**Seterusnya:** kembali ke [indeks topik lanjutan](../README.md) untuk memilih topik lain.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->