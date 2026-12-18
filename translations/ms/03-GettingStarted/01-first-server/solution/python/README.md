# Pelayan MCP pertama dalam Python

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bina pelayan setempat yang menyediakan alat aritmetik dan sumber ucapan.
Pelayan menggunakan input dan output standard (stdio) untuk bertukar-tukar mesej
JSON-RPC berstruktur dengan klien.

## Perkara yang akan anda pelajari

Mulakan pelayan stdio dan sambungkan klien kepada alat dan sumbernya.

## Prasyarat

Gunakan CPython **3.13.17** dan SDK Python rasmi **mcp==2.3.0**.

## Sediakan dan jalankan

Dari direktori ini, cipta dan aktifkan persekitaran maya:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Pada macOS atau Linux, aktifkannya dengan `source .venv/bin/activate` sebaliknya.
Pelayan menunggu JSON-RPC pada stdin; terminal yang tidak aktif adalah seperti yang dijangkakan.
Tekan Ctrl+C untuk menghentikannya. Untuk mencuba klien contoh, buka terminal kedua,
aktifkan persekitaran maya yang sama dan jalankan dari direktori ini:

```sh
python ../../../02-client/client_example_python.py
```

Klien memulakan pelayannya sendiri, menemukannya, memanggil `add` dan `subtract`,
serta membaca `greeting://World`. Outputnya merangkumi hasil `8` dan `6` serta
greeting `Hello, World!`. Laluan pelayan ditentukan tanpa bergantung pada
direktori semasa anda. Hentikan pelayan pertama secara berasingan apabila anda selesai.

## Perkara yang anda pelajari

`MCPServer` mendapatkan skema alat daripada petunjuk jenis dan mendaftarkan templat sumber
dinamik. Skema menerangkan input yang dijangkakan bagi sesuatu alat; templat sumber
merangkumi pemboleh ubah, seperti `{name}` dalam `greeting://{name}`. Petunjuk jenis
seperti `a: int`, mengisytiharkan jenis nilai Python yang dijangkakan. SDK mengendalikan
penemuan dan metadata permintaan (maklumat yang mengiringi permintaan)serta ralat.
Tiada penyesuai strim protokol tersuai atau jabat tangan pemulaan diperlukan.

Dari akar repositori, ikuti
[arahan ujian Python yang dikongsi](../../../tests/python/README.md).
Arahan ini menguji pelayan stdio sebenar, kedua-dua alat, templat sumber,
argumen tidak sah, senarai deterministik, petunjuk cache dan versi yang tidak disokong.

Corak sumber: [langkah pertama SDK rasmi](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Penyelesaian masalah

Jika klien tidak dapat mengimport `mcp`, aktifkan persekitaran tempat anda memasang
kebergantungan. Jika pelayan kelihatan tidak aktif, itu memang dijangkakan sehingga klien
menghantar permintaan melalui stdio.

## Uji pemahaman anda

Adakah klien contoh memerlukan pelayan yang anda mulakan dalam terminal pertama?
Tidak. Klien itu memulakan proses pelayannya sendiri.

## Ringkasan

Pelayan menyediakan alat aritmetik dan sumber ucapan melalui stdio.

## Langkah seterusnya

Teruskan dengan [klien pertama anda](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->