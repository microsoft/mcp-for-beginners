# Tugas di Python

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aktifkan `io.modelcontextprotocol/tasks` ekstensi, simpan handle tugas,
mulai ulang, lalu polling handle yang sama hingga mendapatkan hasilnya. Baca
[ringkasan pelajaran](../../README.md) terlebih dahulu.

## Prasyarat dan penyiapan

Gunakan Python 3.13.17. Di direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Di macOS/Di Linux, aktifkan dengan `source .venv/bin/activate` sebagai gantinya.
Satu-satunya versi yang dikunci adalah MCP SDK 2.3.0. SQLite disertakan bersama Python.

## Berkas

| Berkas | Fungsinya |
| --- | --- |
| `server.py` | Server laporan. `TasksExtension` menyajikan kontrak wire Tasks dan menyimpan tugas di SQLite. |
| `client.py` | Model Tasks, `TaskClient`, `TasksClientExtension`, dan demo stdio yang dimulai ulang di tengah tugas. |
| `wire_trace.py` | Menjalankan server melalui Streamable HTTP dalam memori dengan dua pemanggil demo dan merekam wire. |
| `fixtures/wire-trace-2026-07-28.json` | Jejak wire yang di-commit. |
| `test_tasks.py` | 21 pengujian, satu untuk setiap perilaku dalam [pelajaran](../../README.md#verify-the-behavior). |

## Jalankan

```powershell
python -W error client.py
```

Klien memulai `server.py` tiga kali melalui stdio. Setiap proses server
menggunakan satu berkas SQLite bersama, sehingga proses ketiga dapat melanjutkan tugas yang dibuat oleh proses kedua
. Klien mencetak laporan JSON. Bandingkan dengan
[keluaran yang diharapkan](../../README.md#run-the-lab).

Klien menghapus direktori statusnya (`.task-state`) saat keluar. Untuk mempertahankan
`tasks.db` dan `handle.json` agar Anda dapat memeriksanya, jalankan
`python -W error client.py --keep-state`.

## Periksa jejak wire

```powershell
python -W error wire_trace.py --check
```

Harapkan baris yang dimulai dengan `Checked 8 exchanges` dan diakhiri dengan
`every request sent 2026-07-28.` Pemeriksaan ini juga memastikan bahwa setiap
`tasks/*` permintaan menyertakan ID tugasnya di `Mcp-Name` header.

Fixture mencatat nama dan versi klien bawaan SDK. Setelah Anda memperbarui
SDK, buat ulang dengan `python -W error wire_trace.py` dan tinjau
diff-nya sebelum Anda meng-commit-nya.

## Verifikasi

```powershell
python -W error -m unittest -v test_tasks
```

Harapkan 21 pengujian lulus. Sebagian besar dijalankan terhadap server Streamable HTTP dalam memori
dengan jam palsu, sehingga tidak ada proses yang tidur dan tidak ada yang mendengarkan pada port. Pengujian
restart menutup satu server dan klien, lalu membuka server dan klien baru
pada berkas SQLite yang sama. Pengujian klien terdokumentasi menjalankan `client.py` sebagai
subproses.

Anda juga dapat menjalankan pengujian yang sama dengan pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

Harapkan `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->