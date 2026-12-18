# Inti stateless di Python

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pelajari discovery, metadata per panggilan, handle eksplisit, dan
otorisasi lintas replika. Baca [pelajaran dan peringatan identitas yang hanya berlaku lokal](../../README.md)
sebelum menjalankan mode HTTP.

## Prasyarat dan penyiapan

Gunakan Python 3.13.17. Di direktori ini, buat dan aktifkan lingkungan virtual,
lalu instal versi yang dipatok secara persis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Di macOS//Linux, aktifkan dengan `source .venv/bin/activate` sebagai gantinya.
Versi yang dipatok adalah MCP SDK 2.3.0, Uvicorn 0.54.0, dan httpx2 2.17.0.
Versi minimum SDK yang didukung adalah 2.0.0; 2.3.0 adalah target repositori.

## Jalankan

```powershell
python -W error client.py
```

Harapkan penemuan `2026-07-28`, penolakan terhadap
versi (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`, dan
`Documents: guide`. Kedua panggilan STDIO melaporkan replika `stdio`.

Untuk HTTP, biarkan server ini tetap berjalan:

```powershell
python -W error server.py --http
```

Di terminal lain dengan lingkungan yang sama:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Harapkan replika yang berbeda untuk pembuatan dan kelanjutan, serta `Documents: guide`.
Hentikan server dengan Ctrl+C.

Gateway meneruskan potongan respons langsung, termasuk acknowledgement
. Hanya `subscriptions/listen` yang tidak memiliki batas waktu baca; panggilan biasa
mempertahankan batas waktu upstream lima detik. Gateway menutup respons upstream
saat aliran downstream berakhir. Lihat [pelajaran 3.19](../../../19-subscriptions/README.md)
untuk peristiwa perubahan dan mendengarkan ulang; katalog basket ini tidak berubah.
Versi server eksplisit menyediakan metadata identitas respons yang direkomendasikan
Identitas tersebut tidak pernah menggantikan kredensial pengajaran.

## Verifikasi

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Harapkan lima pengujian lulus dan dua alat tercantum. Pengujian menjalankan dan menghentikan servernya
sendiri. Asal-usul API dan batasan bukti dibahas dalam [pelajaran](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->