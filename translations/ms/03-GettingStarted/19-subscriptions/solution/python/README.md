# Langganan dalam Python

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dengar perubahan papan, dapatkan semula data pada setiap peristiwa dan pulih selepas pelayan
menutup strim. Baca [gambaran keseluruhan pelajaran](../../README.md) dahulu.

## Prasyarat dan persediaan

Gunakan Python 3.13.17. Dalam direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pada macOS/Linux, aktifkan dengan `source .venv/bin/activate` sebaliknya.
Satu-satunya pin ialah MCP SDK 2.3.0.

## Jalankan

```powershell
python -W error client.py
```

Klien memulakan `server.py` melalui stdio, menelusuri satu kitar hayat langganan
dan mencetak laporan JSON. Bandingkan dengan
[output yang dijangkakan](../../README.md#run-the-lab).

## Sahkan

```powershell
python -W error -m unittest -v test_subscriptions
```

Jangkakan 14 ujian lulus. Kebanyakannya bersambung terus ke pelayan dalam proses.
Sebaliknya, ujian kehilangan pengangkutan menjalankan penghantar JSON-RPC SDK melalui strim
memori, menutup output pelayan tanpa hasil pelengkapan, lalu membuka
sambungan baharu. Ujian ini menyemak `SubscriptionLost`, pendengaran semula, petikan baharu
selepas perubahan terlepas, tiada main semula peristiwa dan penghantaran peristiwa baharu.
Ujian cubaan semula menghalakan pelayan melalui `recording_relay` daripada
`wire_recorder.py`, menggugurkan balasan pertama `add_task` dan mencuba semula dengan dan tanpa
ralat `operation_key`. Ujian klien terdokumen menjalankan klien stdio sebagai
subproses dengan `--record`, kemudian menyemak jejak yang direkodkan.

## Rakam jejak pada wayar

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Untuk merakam mana-mana pelayan stdio dalam sebarang bahasa, letakkan perakam di hadapan
arahannya: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Lihat [Bezakan strim pendengaran daripada strim panggilan](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->