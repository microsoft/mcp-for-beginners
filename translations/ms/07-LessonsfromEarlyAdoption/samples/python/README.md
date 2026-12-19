# Jalankan senario ilustrasi

Aplikasi setempat ini menguji pengambilan rujukan sokongan pelanggan,
pengambilan kes latihan penjagaan kesihatan dan pengiraan kewangan melalui
SDK Python MCP rasmi. Semua data contoh direka-reka. Ia tidak memanggil model,
menghantar tiket, mengakses rekod kesihatan elektronik (EHR), membuat keputusan kewangan
, atau menggunakan perkhidmatan luaran.

Pelajaran ini menyasarkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ini latihan setempat untuk [Lessons from early adoption](../../README.md).
Luangkan masa 10–15 minit untuk menjalankan dan memeriksanya, tidak termasuk pemasangan Python dan
muat turun kebergantungan.

Pelajaran induk menerangkan stdio, JSON-RPC, skema dan istilah MCP yang lain.
Dalam Python, penghias mendaftarkan fungsi dengan pelayan, manakala model Pydantic
menerangkan dan mengesahkan data berstruktur.

## Objektif pembelajaran

- Jalankan klien dan kenal pasti hasil daripada tiga alat sintetiknya.
- Terangkan sebab gesaan yang diperoleh semula itu sendiri tidak mewajibkan semakan manusia.

## Keperluan

- Python 3.10 atau lebih baharu; garis dasar contoh ialah CPython `3.13.17`.
- `mcp==2.3.0`, dipinkan dalam `requirements.txt`.
- `pytest==9.2.0` untuk ujian, dipinkan dalam `requirements-test.txt`.

Versi SDK dan protokol adalah berasingan.

## Pasang dan jalankan

Buka terminal di punca repositori, kemudian pergi ke direktori sampel:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

Dalam PowerShell pada Windows:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

Pada macOS atau Linux, tukar ke `07-LessonsfromEarlyAdoption/samples/python`,
gunakan `python3` untuk mencipta persekitaran, jalankan `export PYTHONUNBUFFERED=1`, dan
gantikan `.\.venv\Scripts\python.exe` dengan `./.venv/bin/python`.
Tiada kelayakan diperlukan. Klien melancarkan dan menutup
subproses stdio; ia tidak meninggalkan perkhidmatan rangkaian yang sedang mendengar.

Jika berjaya, klien mengeluarkan JSON yang mengandungi nilai-nilai ini, antara
medan yang lain:

| Medan | Nilai dijangka |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Arahan ujian sepatutnya selesai dengan bilangan ujian lulus yang bukan sifar dan tanpa
kegagalan. Klien memanggil tiga alat, membaca sumber dan mendapatkan semula
gesaan semakan dalam satu pelaksanaan; ia tidak memanggil model.

Jalankan `server.py` secara terus hanya apabila melampirkan klien MCP stdio. Ia menunggu
JSON-RPC pada stdin; ia bukan aplikasi terminal interaktif. Jangan sekali-kali mencetak
diagnostik ke stdout kerana aliran itu membawa mesej protokol.

## Penyelesaian masalah

- **Python tidak ditemui:** Pasang Python dan buka semula terminal; gunakan
  `python --version` (atau `python3 --version` pada macOS/Linux) untuk menyemaknya.
- **Kebergantungan tidak dapat dipasang:** Semak akses rangkaian dan ketersediaan
  pakej, kemudian jalankan semula arahan pemasangan dalam direktori sampel. Fail
  keperluan meminkan kebergantungan langsung tetapi bukan setiap pakej transitif.
- **Modul tidak ditemui:** Jalankan arahan pemasangan dan klien menggunakan
  Python persekitaran maya, bukan penterjemah sistem.
- **Pelayan kelihatan seperti sedang menunggu:** Hentikan `server.py` yang dilancarkan secara terus dengan
  Ctrl+C dan jalankan `client.py` sebaliknya. Pelayan menjangkakan mesej protokol pada
  stdin, bukannya arahan yang ditaip.
- **`server/discover` tamat masa:** Pastikan `PYTHONUNBUFFERED=1` ditetapkan dalam
  terminal dan cuba semula klien. Tidak diketahui sama ada ini membantu: SDK tidak
  meneruskan pemboleh ubah itu kepada subproses pelayan, dan tamat masa pernah berlaku walaupun
  pemboleh ubah itu ditetapkan. Jika masalah berterusan, catat ralat penuh, versi Python
  dan versi pakej yang dipasang. Kebergantungan transitif yang tidak dipinkan mungkin berbeza
  antara pemasangan.
- **Ujian gagal atau output berbeza:** Semak versi Python dan SDK yang dipasang
  serta baca ralat yang dilaporkan.

## Baca pelaksanaan

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) mendaftarkan alat, sumber dan gesaan dengan
`MCPServer` penghias. Model Pydantic menghasilkan skema output alat berstruktur.
Jenis `Literal` Python mengehadkan input sokongan dan penjagaan kesihatan kepada nilai-nilai
tertentu; skema rentetan perpuluhan mengehadkan input kewangan. Pelayan memulangkan
ralat alat yang jelas untuk input tidak sah. Anotasi alat menerangkan tingkah laku
tetapi tidak memberikan atau menguatkuasakan kebenaran.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) menggunakan milik persekitaran itu sendiri `sys.executable` untuk subproses
nya. Dalam SDK ini, mod klien yang dipinkan sahaja menyediakan penemuan sintetik,
jadi ia menghantar `server/discover`secara jelas, mengesahkan versi yang dipulangkan,
dan menggunakan hasil sebenar. Penemuan cache tidak diterima sebagai bukti.

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) meliputi kedua-dua topik sokongan,
kes penjagaan kesihatan, semua primitif yang diiklankan, sempadan kehilangan dan pembundaran
yang tepat, argumen tidak sah, sumber yang tiada `-32602`, klien yang didokumenkan
, metadata hasil moden mentah dan versi yang tidak disokong `-32022`.

## Asal usul dan batasan

Pendaftaran mengikuti sumber rasmi di
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Contoh alat dan sumber](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Contoh gesaan](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Pelaksanaan klien](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Pelaksanaan penemuan dan penggunaan](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Data contoh domain dan pengiraan ialah contoh pengajaran asli, bukan salinan
pelaksanaan pelanggan atau model klinikal/dan kewangan. Hanya stdio setempat telah
diuji. HTTP, pengesahan, penggunaan, penghalaan model, pematuhan, pelayan luaran
dan pelaksanaan bukan Windows tidak diuji. Keserasian legasi SDK
tidak dilumpuhkan atau diliputi oleh ujian ini.

## Ringkasan dan langkah seterusnya

Kembali kepada [tiga senario](../../README.md#three-illustrative-scenarios)
dan bandingkan huraian masing-masing dengan output. Sampel ini mendapatkan semula data sintetik
dan gesaan semakan; ia tidak mewajibkan kelulusan atau memanggil model. Kemudian
cuba semakan pengetahuan dalam pelajaran induk.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->