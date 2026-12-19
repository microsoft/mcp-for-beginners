# Contoh MCP lanjutan yang dapat dijalankan

Sampel ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, dan
`azure-ai-ml` **1.35.2**, dengan pin versi lengkap di
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Pengujian menggunakan `pytest` **9.2.0**.
Permintaan multi-putaran (MRTR) memungkinkan server meminta input sebelum klien
mengulangi operasi dengan respons.

Ikuti [penyiapan modul](../README.md#run-and-validate) untuk membuat dan mengaktifkan
lingkungan virtual. Dari `05-AdvancedTopics`, jalankan:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Sumber | Pelajaran | Layanan eksternal |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) dan [klien](../../../../05-AdvancedTopics/samples/advanced_client.py) | Handle konteks, perutean, media, progres, sumber daya, prompt, MRTR | Tidak ada; fixture sintetis publik |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Streamable HTTP tanpa status, pemeriksaan Host/dan Origin | Tidak ada; hanya aritmetika, lokal, dan tanpa autentikasi |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Adaptor aliran terbatas dan pembersihan | Tidak ada; antrean SDK dalam proses |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Pengganti penyedia langsung untuk Sampling | Deployment model Foundry yang dikonfigurasi |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Tool tugas Azure ML dan model terdaftar yang telah ditinjau | Workspace, tugas, dan model yang dikonfigurasi |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Dua agen yang berlawanan beserta juri, menggunakan bukti MCP bersama | Klien penyedia yang disuntikkan |
| [Server pencarian](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Empat tool SerpAPI | Kunci SerpAPI untuk eksekusi langsung |
| [Jembatan Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Pemanggilan fungsi agen yang disetujui melalui MCP modern | Proyek Foundry yang dikonfigurasi |

Pengujian menggunakan mock untuk penyedia/cloud berbayar pada batasnya, bukan sebagai
fallback produksi. Pengujian lokal tidak menjalankan Azure/Foundry, SerpAPI, atau
broker terdistribusi secara langsung; semua itu memerlukan sumber daya dan kredensial yang telah disediakan. Tidak ada
pengujian lokal yang berhasil yang menjadi klaim otorisasi atau kapasitas cloud.

Pengikatan identitas server konteks menggunakan pengguna OS yang menjalankannya, sehingga cocok
hanya untuk stdio lokal. Jangan mengeksposnya sebagai layanan HTTP bersama. Gunakan
[contoh OAuth](../mcp-oauth2-demo/README.md) dan
[panduan keamanan](../mcp-security/README.md) untuk sumber daya jarak jauh yang dilindungi.

Untuk API SDK yang mendasarinya, lihat
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Pemanggilan fungsi Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
dan [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Kembali ke [indeks modul](../README.md) untuk memilih pelajaran dan latihannya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->