# Langganan di Python

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dengarkan perubahan pada papan, ambil ulang data pada setiap peristiwa, dan pulihkan koneksi setelah server
menutup aliran. Baca [ikhtisar pelajaran](../../README.md) terlebih dahulu.

## Prasyarat dan penyiapan

Gunakan Python 3.13.17. Di direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Di macOS/Linux, aktifkan dengan `source .venv/bin/activate` sebagai gantinya.
Satu-satunya versi yang dipatok adalah MCP SDK 2.3.0.

## Jalankan

```powershell
python -W error client.py
```

Klien memulai `server.py` melalui stdio, menjalani satu siklus hidup langganan
dan mencetak laporan JSON. Bandingkan dengan
[keluaran yang diharapkan](../../README.md#run-the-lab).

## Verifikasi

```powershell
python -W error -m unittest -v test_subscriptions
```

Harapkan 14 pengujian lulus. Sebagian besar terhubung langsung ke server dalam proses.
Sebaliknya, pengujian kehilangan transport menjalankan dispatcher JSON-RPC SDK melalui aliran memori,
menutup keluaran server tanpa hasil penyelesaian, lalu membuka
koneksi baru. Pengujian ini memeriksa `SubscriptionLost`, mendengarkan kembali, snapshot baru
setelah perubahan terlewat, tidak ada pemutaran ulang peristiwa, dan pengiriman peristiwa baru.
Pengujian percobaan ulang mengarahkan server melalui `recording_relay` dari
`wire_recorder.py`, membuang balasan pertama, `add_task` lalu mencoba ulang dengan dan tanpa
sebuah `operation_key`. Pengujian klien terdokumentasi menjalankan klien stdio sebagai
subproses dengan `--record`, lalu memeriksa rekaman jejaknya.

## Rekam jejak wire

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Untuk merekam server stdio apa pun, dalam bahasa apa pun, letakkan perekam di depan
perintahnya: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Lihat [Bedakan aliran listen dari aliran call](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->