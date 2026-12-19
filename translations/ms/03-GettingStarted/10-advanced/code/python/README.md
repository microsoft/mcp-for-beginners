# Daftarkan alat Python dengan skema

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan pelayan Python peringkat rendah yang menerangkan dan mengesahkan argumen alat.
Skema menerangkan nama dan jenis argumen yang dijangkakan.

## Perkara yang akan dipelajari

Daftarkan alat dengan skema dan panggilnya daripada klien MCP.

## Prasyarat

Gunakan CPython **3.13.17** dan **mcp==2.3.0**.

## Sediakan dan jalankan

Dari direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Pada macOS atau Linux, aktifkan dengan `source .venv/bin/activate`.
Klien melancarkan pelayan stdio peringkat rendah dan memanggil `add(5, 3)`.
Output menyenaraikan `add` alat dan kandungan hasilnya mengandungi `8.0`.

## Perkara yang dipelajari

`tools/schema.py` mentakrifkan model input menggunakan Pydantic, sebuah pustaka data Python
untuk pengesahan;
`tools/add.py` memadankan skema dengan pengendaliannya. Pelayan mengiklankan
lengkap `model_json_schema()` daripada membina semula skema yang tidak lengkap secara manual.
Ia mendaftarkan pengendali SDK `on_*` dan memulangkan ralat alat untuk input yang tidak sah.

Jalankan [ujian Python kongsi](../../../tests/python/README.md) dari
akar repositori. Ujian ini mengesahkan penemuan, panggilan yang betul dan tidak sah, kestabilan senarai
serta pelaksanaan klien di luar direktori ini.

Corak sumber: [panduan rasmi pelayan peringkat rendah](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Penyelesaian masalah

Jika Python tidak dapat mengimport `mcp` atau `pydantic`, aktifkan persekitaran maya dan
jalankan semula `python -m pip install -r requirements.txt` dari direktori ini.

## Uji pemahaman anda

Mengapakah skema input yang lengkap perlu diberikan? Skema ini memberitahu klien argumen yang diterima oleh alat
dan menyokong pengesahan.

## Ringkasan

Pelayan mengesahkan argumen alat berdasarkan skema dan mengendalikan setiap panggilan.

## Langkah seterusnya

Kembali ke [pelajaran pelayan lanjutan](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->