# Contoh MCP lanjutan yang boleh dijalankan

Sampel ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, dan
`azure-ai-ml` **1.35.2**, dengan pin lengkap dalam
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Ujian menggunakan `pytest` **9.2.0**.
Permintaan berbilang pusingan (MRTR) membolehkan pelayan meminta input sebelum klien
mencuba semula operasi dengan respons.

Ikuti [persediaan modul](../README.md#run-and-validate) untuk mencipta dan mengaktifkan
persekitaran maya. Dari `05-AdvancedTopics`, jalankan:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Sumber | Pelajaran | Perkhidmatan luaran |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) dan [klien](../../../../05-AdvancedTopics/samples/advanced_client.py) | Pengendalian konteks, penghalaan, media, kemajuan, sumber, gesaan, MRTR | Tiada; data ujian sintetik awam |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | HTTP Streamable tanpa status, Host/pemeriksaan Origin | Tiada; aritmetik sahaja, setempat dan tanpa pengesahan |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Penyesuai strim terhad dan pembersihan | Tiada; baris gilir SDK dalam proses |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Penggantian terus penyedia untuk Sampling | Penggunaan model Foundry yang dikonfigurasikan |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Alat tugas Azure ML dan model berdaftar yang telah disemak | Ruang kerja, tugas dan model yang dikonfigurasikan |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Dua ejen yang bertentangan serta seorang hakim menggunakan bukti MCP yang dikongsi | Klien penyedia yang disuntik |
| [Pelayan carian](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Empat alat SerpAPI | Kunci SerpAPI untuk pelaksanaan langsung |
| [Jambatan Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Panggilan fungsi ejen yang diluluskan melalui MCP moden | Projek Foundry yang dikonfigurasikan |

Ujian menggunakan mock untuk penyedia awan berbayar/pada sempadannya, bukan sebagai
sandaran produksi. Ujian setempat tidak menguji Azure secara langsung/Foundry, SerpAPI atau
broker teragih; semua ini memerlukan sumber dan bukti kelayakan yang disediakan. Tiada
ujian setempat yang lulus merupakan dakwaan tentang kebenaran atau kapasiti awan.

Pengikatan identiti pelayan konteks menggunakan pengguna OS yang melancarkannya, dan hanya sesuai
untuk stdio setempat. Jangan dedahkannya sebagai perkhidmatan HTTP kongsi. Gunakan
[contoh OAuth](../mcp-oauth2-demo/README.md) dan
[panduan keselamatan](../mcp-security/README.md) untuk sumber jauh yang dilindungi.

Untuk API SDK yang mendasarinya, lihat
[SDK Python](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[panggilan fungsi Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
dan [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Kembali ke [indeks modul](../README.md) untuk memilih pelajaran dan latihannya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->