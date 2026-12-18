# Pelayan stdio Python aras rendah

Pelajaran ini menyasarkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Terokai pelayan yang mengendalikan permintaan alat MCP melalui input dan output standard.
Hos memulakan pelayan sebagai subprocess dan bertukar-tukar mesej JSON-RPC
(permintaan dan respons berstruktur) melalui strim tersebut.

## Perkara yang akan dipelajari

Gunakan pengendali aras rendah untuk menyenaraikan alat dan mengesahkan panggilan.

## Prasyarat

Gunakan CPython **3.13.17** dan **mcp==2.3.0**.

## Sediakan dan jalankan

Dari direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Pada macOS atau Linux, aktifkan dengan `source .venv/bin/activate`.
Pelayan menunggu pada stdin. Sambungkan hos MCP moden menggunakan
executable Python persekitaran ini dan laluan mutlak ke `server.py`.
Pastikan output diagnostik pada stderr: stdout hanya membawa JSON-RPC.
Pelayan mencatat nama dan nombor yang dibekalkan ke stderr. Gunakan nilai
contoh yang tidak sensitif dan semak log sebelum berkongsinya.

## Perkara yang dipelajari

Pelaksanaan aras rendah `Server` menerima `on_list_tools` dan `on_call_tool` pengendali,
bukannya penghias lama. Ia mendedahkan `add`, `multiply`, `get_greeting`, dan
`get_server_info`. Tidak seperti `MCPServer`, pengendali aras rendah mesti mengesahkan
argumen; contoh ini mengesahkan setiap panggilan terhadap Skema JSON yang diiklankan.
Skema itu menerangkan nama dan jenis argumen yang dijangkakan.
Argumen tidak sah dan alat yang tidak diketahui menghasilkan hasil ralat yang jelas.
Contohnya, memanggil `add` dengan `{"a": 5, "b": 3}` mengembalikan teks `8`.

Jalankan [ujian Python kongsi](../../../tests/python/README.md) dari
akar repositori. Ujian tersebut menemui subprocess sebenar, memanggil setiap alat, dan
menyemak metadata hasil moden serta ralat versi yang tidak disokong.

Corak sumber: [panduan pelayan aras rendah rasmi](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Cuba pelayan

Selepas memasang keperluan ujian kongsi, jalankan ini dari akar repositori
dalam persekitaran Python yang sama:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Ujian yang dipilih sepatutnya lulus. Ujian itu memulakan subprocess pelayan sendiri, jadi
hentikan pelayan di terminal pertama apabila anda selesai.

## Penyelesaian masalah

Jika import gagal, aktifkan persekitaran yang mengandungi sampel dan
keperluan ujian kongsi. Jika penemuan tamat masa pada Windows, cuba tetapkan
`PYTHONUNBUFFERED=1` di terminal ujian sebelum menjalankan semula arahan.
Dalam PowerShell, tetapkan dengan `$env:PYTHONUNBUFFERED = "1"`.

## Semak pemahaman anda

Apakah yang mesti dilakukan oleh pengendali aras rendah ini terhadap argumen alat? Sahkan argumen terhadap
skema yang diiklankan sebelum menjalankan alat.

## Ringkasan

Pelayan mengesahkan input alat dan bertukar-tukar mesej MCP melalui stdio.

## Langkah seterusnya

Teruskan dengan [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->