# Tugas dalam Python

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pilih untuk menggunakan `io.modelcontextprotocol/tasks` sambungan itu, simpan pemegang tugas,
mulakan semula, dan tinjau pemegang yang sama sehingga hasilnya. Baca
[gambaran keseluruhan pelajaran](../../README.md) dahulu.

## Prasyarat dan persediaan

Gunakan Python 3.13.17. Dalam direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pada macOS/Linux, aktifkan dengan `source .venv/bin/activate` sebaliknya.
Satu-satunya pin ialah MCP SDK 2.3.0. SQLite disertakan dengan Python.

## Fail

| Fail | Fungsinya |
| --- | --- |
| `server.py` | Pelayan laporan. `TasksExtension` menyediakan kontrak wayar Tasks dan menyimpan tugas dalam SQLite. |
| `client.py` | Model Tasks, `TaskClient`, `TasksClientExtension`, dan demo stdio yang dimulakan semula di tengah-tengah tugas. |
| `wire_trace.py` | Menjalankan pelayan melalui Streamable HTTP dalam memori dengan dua pemanggil demo dan merekodkan wayar. |
| `fixtures/wire-trace-2026-07-28.json` | Jejak wayar yang dikomitkan. |
| `test_tasks.py` | 21 ujian, satu bagi setiap tingkah laku dalam [pelajaran](../../README.md#verify-the-behavior). |

## Jalankan

```powershell
python -W error client.py
```

Klien memulakan `server.py` tiga kali melalui stdio. Setiap proses pelayan
berkongsi satu fail SQLite, jadi proses ketiga boleh menyambung semula tugas yang dicipta oleh proses kedua
. Klien mencetak laporan JSON. Bandingkannya dengan
[output yang dijangkakan](../../README.md#run-the-lab).

Klien memadam direktori keadaannya (`.task-state`) apabila ia keluar. Untuk mengekalkan
`tasks.db` dan `handle.json` supaya anda boleh memeriksanya, jalankan
`python -W error client.py --keep-state`.

## Semak jejak wayar

```powershell
python -W error wire_trace.py --check
```

Jangkakan baris yang bermula dengan `Checked 8 exchanges` dan berakhir dengan
`every request sent 2026-07-28.` Semakan itu juga mengesahkan bahawa setiap
`tasks/*` permintaan membawa ID tugasnya dalam `Mcp-Name` pengepala.

Lekapan itu merekodkan nama dan versi klien SDK itu sendiri. Selepas anda menaik taraf
SDK, jana semula dengan `python -W error wire_trace.py` dan semak
perbezaannya sebelum anda mengomitkannya.

## Sahkan

```powershell
python -W error -m unittest -v test_tasks
```

Jangkakan 21 ujian lulus. Kebanyakannya dijalankan terhadap pelayan Streamable HTTP dalam memori
dengan jam palsu, jadi tiada apa-apa yang menunggu dan tiada apa-apa yang mendengar pada port. Ujian
mula semula menutup satu pelayan dan klien, kemudian membuka pelayan dan klien baharu
pada fail SQLite yang sama. Ujian klien yang didokumenkan dijalankan `client.py` sebagai
subproses.

Anda juga boleh menjalankan ujian yang sama dengan pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

Jangkakan `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->