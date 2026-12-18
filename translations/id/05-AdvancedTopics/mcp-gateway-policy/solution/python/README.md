# Kebijakan gateway di Python

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan gateway kebijakan, server MCP, dan stub penyedia di loopback, lalu
amati klien host mencerminkan header, meningkatkan cakupan, membawa jejak, dan mencoba kembali
penulisan yang gagal dengan aman. Baca [ringkasan pelajaran](../../README.md) terlebih dahulu.

## Prasyarat dan penyiapan

Gunakan Python 3.13.17. Di direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Di macOS/Linux, aktifkan dengan `source .venv/bin/activate` sebagai gantinya.
Satu-satunya pin adalah MCP SDK 2.3.0. Lab ini juga mengimpor `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, dan `opentelemetry-api`, yang
dipasang oleh rilis SDK tersebut.

## Jalankan

```powershell
python -W error client.py
```

Klien memulai penyedia, server MCP, dan gateway pada port loopback yang bebas,
menjalankan satu panduan, dan mencetak lima baris JSON. Bandingkan dengan
keluaran yang [diharapkan](../../README.md#run-the-lab).

Agar tumpukan tetap berjalan sehingga Anda dapat mengirim permintaan sendiri, jalankan
`python gateway.py --port 8765`. Perintah ini mencetak URL gateway dan penerbit lab,
dan terus berjalan sampai Anda menekan Ctrl+C. Di terminal lain dalam direktori ini, buat token
lab untuk gateway tersebut:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Kirim token itu sebagai `Authorization: Bearer <token>` dengan header perutean yang dijelaskan dalam
pelajaran. Gateway menolak permintaan apa pun yang memiliki `Origin` header,
jadi gunakan klien nonbrowser seperti `curl`.

## Berkas

| Berkas | Isi |
| --- | --- |
| `gateway.py` | Gateway kebijakan, `running_stack()` helper, dan gangguan respons yang dibuang. |
| `server.py` | `MCPServer` dengan `get_forecast` dan `book_slot`, yang idempoten `BookingStore`, dan `ProviderStub`. |
| `client.py` | `HostClient`: pencerminan header, peningkatan cakupan terbatas, konteks jejak, dan percobaan ulang yang aman. |
| `tokens.py` | Penerbit lab: token HS256, hierarki cakupan, persetujuan, dan pertukaran kode dengan `iss`. |
| `tracing.py` | W3C `traceparent` penguraian, penyaringan baggage, dan log span dalam memori. |
| `test_gateway.py` | 44 pengujian yang dikelompokkan berdasarkan kriteria. |

## Verifikasi

```powershell
python -W error -m unittest -v test_gateway
```

Harapkan 44 pengujian berhasil. Pengujian ini berjalan luring dan hanya menggunakan `127.0.0.1` di
port-port sementara. `python -m pytest -q` menjalankan pengujian yang sama.

| Kelas pengujian | Kriteria |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, dan versi protokol cocok dengan isi; `tools/list` tanpa `Mcp-Name` berhasil. |
| `McpParamTests` | Token yang valid `Region` anotasi, anotasi tidak valid, dan header/yang tidak cocok dengan isi. |
| `AuthorizationTests` | Kegagalan penerbit, audiens, kedaluwarsa, dan tanda tangan (401) terpisah dari kegagalan cakupan (403); header tidak pernah memberikan otorisasi. |
| `StepUpTests` | Tantangan, persetujuan, gabungan cakupan, satu percobaan ulang, penolakan, percobaan ulang terbatas, dan RFC 9207 `iss`. |
| `TraceTests` | ID jejak dan tautan induk yang sama melalui penyedia, dengan `tracestate`baggage sensitif yang dibuang. |
| `DroppedResponseTests` | ID permintaan baru dengan kunci operasi yang sama menghasilkan satu pemesanan. |
| `DemoTests` | `client.py` mencetak keluaran yang didokumentasikan dalam pelajaran. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->