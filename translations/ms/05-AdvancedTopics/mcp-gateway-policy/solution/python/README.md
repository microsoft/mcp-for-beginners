# Dasar get laluan dalam Python

> Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan get laluan dasar, pelayan MCP dan stub penyedia pada gelung balik, kemudian
lihat klien hos mencerminkan pengepala, meningkatkan skop, membawa jejak dan mencuba semula
tulisan yang hilang dengan selamat. Baca [gambaran keseluruhan pelajaran](../../README.md) terlebih dahulu.

## Prasyarat dan persediaan

Gunakan Python 3.13.17. Dalam direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pada macOS/Linux, aktifkan dengan `source .venv/bin/activate` sebaliknya.
Satu-satunya pin ialah MCP SDK 2.3.0. Makmal ini juga mengimport `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, dan `opentelemetry-api`, yang
dipasang oleh keluaran SDK itu.

## Jalankan

```powershell
python -W error client.py
```

Klien memulakan penyedia, pelayan MCP dan get laluan pada port gelung balik yang kosong,
menjalankan satu panduan langkah demi langkah dan mencetak lima baris JSON. Bandingkannya
dengan [output yang dijangkakan](../../README.md#run-the-lab).

Untuk memastikan tindanan terus berjalan supaya anda boleh menghantar permintaan sendiri, jalankan
`python gateway.py --port 8765`. Ia mencetak URL get laluan dan pengeluar makmal,
dan berjalan sehingga anda menekan Ctrl+C. Dalam terminal lain dalam direktori ini, jana token
makmal untuk get laluan itu:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Hantar token itu sebagai `Authorization: Bearer <token>` bersama pengepala penghalaan yang
diterangkan dalam pelajaran. Get laluan menolak sebarang permintaan yang mempunyai `Origin` pengepala,
jadi gunakan klien bukan pelayar seperti `curl`.

## Fail

| Fail | Kandungannya |
| --- | --- |
| `gateway.py` | Get laluan dasar, `running_stack()` pembantu dan ralat respons yang digugurkan. |
| `server.py` | `MCPServer` dengan `get_forecast` dan `book_slot`, yang idempoten `BookingStore`, dan `ProviderStub`. |
| `client.py` | `HostClient`: pencerminan pengepala, peningkatan skop terhad, konteks jejak dan percubaan semula yang selamat. |
| `tokens.py` | Pengeluar makmal: token HS256, hierarki skop, persetujuan dan pertukaran kod dengan `iss`. |
| `tracing.py` | W3C `traceparent` penghuraian, penapisan bagasi dan log span dalam memori. |
| `test_gateway.py` | 44 ujian yang dikelompokkan mengikut kriteria. |

## Sahkan

```powershell
python -W error -m unittest -v test_gateway
```

Jangkakan 44 ujian lulus. Ujian ini luar talian dan hanya mengikat pada `127.0.0.1` pada
port sementara. `python -m pytest -q` menjalankan ujian yang sama.

| Kelas ujian | Kriteria |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, dan versi protokol sepadan dengan isi badan; `tools/list` tanpa `Mcp-Name` lulus. |
| `McpParamTests` | Yang sah `Region` anotasi, anotasi tidak sah dan pengepala/yang tidak sepadan dengan isi badan. |
| `AuthorizationTests` | Kegagalan pengeluar, khalayak, tempoh luput dan tandatangan (401) diasingkan daripada kegagalan skop (403); pengepala tidak pernah memberikan kebenaran. |
| `StepUpTests` | Cabaran, persetujuan, gabungan skop, satu percubaan semula, penolakan, percubaan semula terhad dan RFC 9207 `iss`. |
| `TraceTests` | ID jejak dan pautan induk yang sama melalui penyedia, dikekalkan `tracestate`, bagasi sensitif digugurkan. |
| `DroppedResponseTests` | ID permintaan baharu dengan kunci operasi yang sama menghasilkan satu tempahan. |
| `DemoTests` | `client.py` mencetak output yang didokumenkan dalam pelajaran. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->