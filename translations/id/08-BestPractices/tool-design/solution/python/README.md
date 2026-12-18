# Desain alat dengan Python

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Buat meja pemesanan yang alat-alatnya dapat dipilih oleh model dan dapat
diperiksa sebelum dipercaya. Baca [ringkasan pelajaran](../../README.md) terlebih dahulu.

## Prasyarat dan penyiapan

Gunakan Python 3.13.17. Di direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Di macOS/Linux, aktifkan dengan `source .venv/bin/activate` sebagai gantinya.
`requirements.txt` mengunci MCP SDK 2.3.0, serta versi Pydantic dan `jsonschema`
versi yang ditetapkannya, sehingga skema yang dihasilkan dan hash dalam
`tool_pins.json` tetap stabil.

## Jalankan

```powershell
python -W error demo.py
python pin_tools.py --check
```

Demo ini terhubung ke `server.py` dan `untrusted_server.py` dalam satu proses, lalu mencetak
laporan JSON. Bandingkan dengan [keluaran yang diharapkan](../../README.md#run-the-lab).
Pemeriksaan pin mencetak `All 4 tool definitions match their pins.` dan keluar dengan kode
0. Program keluar dengan kode 1 jika definisi alat atau urutan alat berubah.

Untuk menjalankan meja pemesanan melalui stdio, misalnya dengan MCP Inspector, gunakan:

```powershell
python server.py
```

Jika Anda sengaja mengubah nama, judul, deskripsi, skema, atau anotasi alat pada
tinjau definisi baru, lalu jalankan `python pin_tools.py` untuk menulis ulang
`tool_pins.json`.

## Verifikasi

```powershell
python -W error -m unittest -v test_tool_design
```

Harapkan 37 pengujian lulus. Sebagian besar terhubung langsung ke server dalam satu proses. Satu
menjalankan `server.py` dua kali sebagai subprocess stdio untuk memeriksa bahwa daftar alat
tetap sama setelah dimulai ulang. Pengujian jaringan memblokir pencarian DNS, koneksi soket non-loopback, dan pengambilan URL saat memeriksa nilai
jarak `$ref` jauh.

Jika Anda memiliki `pytest` terpasang, rangkaian pengujian yang sama akan dijalankan:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->