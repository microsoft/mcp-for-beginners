# Reka bentuk alat dalam Python

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bina meja pesanan yang alat-alatnya boleh dipilih oleh model dan diperiksa oleh klien sebelum
dipercayai. Baca [gambaran keseluruhan pelajaran](../../README.md) dahulu.

## Prasyarat dan persediaan

Gunakan Python 3.13.17. Dalam direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pada macOS/Linux, aktifkan dengan `source .venv/bin/activate` sebaliknya.
`requirements.txt` menetapkan MCP SDK 2.3.0, serta versi Pydantic dan `jsonschema`
yang ditentukannya, supaya skema yang dijana dan cincangan dalam
`tool_pins.json` kekal stabil.

## Jalankan

```powershell
python -W error demo.py
python pin_tools.py --check
```

Demo ini bersambung kepada `server.py` dan `untrusted_server.py` dalam proses lalu mencetak
laporan JSON. Bandingkannya dengan [output yang dijangka](../../README.md#run-the-lab).
Pemeriksaan pin mencetak `All 4 tool definitions match their pins.` dan keluar dengan
kod 0. Ia keluar dengan kod 1 jika sebarang definisi alat atau susunan alat berubah.

Untuk menjalankan meja pesanan melalui stdio, contohnya dengan MCP Inspector, gunakan:

```powershell
python server.py
```

Jika anda sengaja menukar nama, tajuk, perihalan, skema atau anotasi alat secara
sengaja, semak definisi baharu itu, kemudian jalankan `python pin_tools.py` untuk menulis semula
`tool_pins.json`.

## Sahkan

```powershell
python -W error -m unittest -v test_tool_design
```

Jangkakan 37 ujian lulus. Kebanyakannya bersambung terus ke pelayan dalam proses. Satu
dimulakan `server.py` dua kali sebagai subproses stdio untuk memastikan senarai alat adalah
sama selepas dimulakan semula. Ujian rangkaian menyekat carian DNS, sambungan soket bukan gelung balik
dan pengambilan URL semasa menyemak nilai jauh `$ref` .

Jika anda mempunyai `pytest` dipasang, suite yang sama akan dijalankan:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->