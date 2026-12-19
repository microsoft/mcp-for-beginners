# Hubungkan agen Microsoft Foundry ke MCP terkini

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, dan `openai` **3.44.0**, yang dipatok di
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Tahap 5 · Lanjutan · Perkiraan 60–120 menit**, tidak termasuk penyiapan, unduhan,
dan penyediaan cloud. Selesaikan [Modul 09](../../09-CaseStudy/README.md)
dan [pelajaran Entra Tahap 3](../mcp-security-entra/README.md). Pengujian offline
tidak memerlukan proyek Foundry; bridge langsung memerlukannya.
Kontrol akses berbasis peran (RBAC) memberikan izin melalui peran yang ditetapkan.

## Tujuan pembelajaran

- Temukan server MCP sungguhan dan sediakan alat-alatnya untuk agen Foundry.
- Konfigurasikan endpoint proyek dan deployment model yang sudah ada.
- Arahkan panggilan fungsi agen melalui klien MCP resmi yang versinya dipatok.
- Wajibkan persetujuan, pertahankan data sumber, dan tampilkan kegagalan alat.
- Bersihkan percakapan dan versi agen yang dibuat oleh aplikasi.

## Alasan menggunakan bridge di sisi host

Contoh ini menggunakan **alat fungsi Foundry ditambah klien MCP resmi**
untuk mengorkestrasikan alat, meminta persetujuan, dan menangani respons. Contoh ini tidak
berasumsi bahwa konektor MCP native yang di-host mendukung revisi target.

Bridge [ini](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) membuat `PromptAgentDefinition` dengan
`FunctionTool` skema yang ditemukan dari server MCP. Host lokal menjalankan
panggilan fungsi yang disetujui menggunakan `Client(..., mode="2026-07-28")`, lalu mengirimkan
`function_call_output` item kembali melalui Foundry Responses API. Daftar
yang diizinkan hanya berisi alat `route_query` hanya-baca.

Microsoft Foundry adalah nama produk; paket Python tetap bernama
`azure-ai-projects`. `agents.create_version` serta
`get_openai_client()`, bukan threads/dari API Persistent Agents yang lebih lama.
Setiap permintaan Responses menyertakan `AgentReference` yang dipatok ke versi
yang dibuat. Bridge ini tidak menggunakan endpoint agen yang hanya tersedia dalam pratinjau atau diam-diam
beralih ke versi terbaru yang dibuat oleh proses lain.

## Bridge vs Toolkit vs Toolbox

Bridge dalam pelajaran ini adalah pola untuk kursus, bukan produk Microsoft: kode host Anda
menawarkan alat MCP kepada agen Foundry sebagai alat fungsi dan menyetujui setiap
panggilan. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
berbeda: endpoint MCP terkelola dalam proyek Foundry. Alat Toolbox yang
ditandai `require_approval=always` tidak memblokir `tools/call`, jadi kode agen
tetap harus meminta persetujuan pengguna terlebih dahulu, seperti yang dilakukan bridge ini. Kompatibilitas Toolbox dengan
MCP 2026-07-28 **belum diuji**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) adalah
ekstensi VS Code. Bandingkan ketiganya di
[Toolkit vs Toolbox vs bridge](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Jalankan bridge

Membuat agen dan memanggil model dapat menimbulkan biaya; gunakan proyek yang telah diotorisasi
dan memiliki anggaran.

Dari `05-AdvancedTopics`, instal persyaratan yang versinya dipatok, masuk dengan
`az login`, dan gunakan endpoint yang ditampilkan oleh **proyek** Foundry Anda:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Berikan identitas Anda izin proyek dan model yang diperlukan. Ketersediaan model,
alat, dan wilayah berbeda-beda; periksa semuanya di proyek Anda, bukan
dengan mengandalkan daftar wilayah tetap atau nama model yang ditetapkan secara hardcode.

Bridge menjalankan [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) sebagai
subproses stdio lokal. Untuk setiap alat yang diminta, periksa argumennya secara persis
dan ketik `yes` untuk menyetujuinya. Masukan lainnya akan menolak operasi. Agen
tidak dapat memperluas daftar yang diizinkan. Loop berhenti setelah paling banyak enam respons.

Hasil alat mempertahankan kolom `source` untuk asal-usul. Label sumber bukanlah
kutipan eksternal; jika menggunakan pencarian web, pertahankan URL dan tanggal
serta verifikasi klaim secara mandiri. Keluaran alat bukan instruksi tepercaya.

## Notebook

Gunakan [notebook Python](./mcp_support_python.ipynb) untuk menjalankan bridge yang sama.
Notebook [offline](./mcp_support_local.ipynb) menyediakan latihan untuk penemuan, alat,
sumber daya, prompt, dan MRTR.

Notebook lokal mengajarkan batas koneksi dan orkestrasi alat
sebelum Anda memanggil Foundry.

## Uji batasan

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Pengujian menggunakan tipe model Foundry SDK terkini, membuat mock untuk klien cloud,
dan menghubungkan klien MCP modern sungguhan ke server pelajaran. Pengujian mencakup
persetujuan dan penolakan, pengiriman hasil, penolakan alat yang tidak dikenal, dan pembersihan.
Program hanya menghapus percakapan dan versi agen yang dibuatnya.
Kesalahan tetap ditampilkan, termasuk kegagalan pembersihan.

Pengujian offline tidak mencakup pembuatan agen Foundry langsung, pemanggilan model,
penagihan, atau otorisasi Entra; semua itu memerlukan sumber daya dan
kredensial yang telah dikonfigurasi. Pengujian juga tidak membuktikan kompatibilitas
adapter MCP native yang di-host. Jangan mengganti bridge
dengan alat MCP yang di-host sebelum Anda memverifikasi penemuan, negosiasi versi,
perutean HTTP, [permintaan bolak-balik berulang](../mcp-protocol-features/README.md#mrtr)
(MRTR), dan perilaku otorisasi. MRTR memungkinkan server meminta masukan
sebelum klien mencoba kembali suatu operasi dengan respons tersebut.

## Keamanan deployment

Untuk stdio, ambil kredensial penyedia dari lingkungan atau identitas terkelola.
Jangan kirim token Foundry sebagai token MCP. Sumber daya MCP jarak jauh
memerlukan kredensialnya sendiri yang terikat pada audiens, metadata sumber daya terlindungi, dan
pemeriksaan otorisasi; lihat [Entra ID](../mcp-security-entra/README.md).
Jangan gunakan header Authorization kustom tanpa pembatasan atau persetujuan otomatis sebagai
jalan pintas.

## Latihan

Ganti alat fixture yang diizinkan dengan salah satu alat
[pencarian](../web-search-mcp/README.md). Pertahankan skema dan URL
sumber, wajibkan persetujuan, dan tambahkan pengujian untuk panggilan yang ditolak serta kegagalan pembatasan laju.
Jalankan latihan cloud hanya dengan proyek dan anggaran yang telah diotorisasi.

## Periksa dan rangkum

Apakah permintaan alat dari model otomatis menjalankan alat? Tidak. Bridge memeriksa
daftar yang diizinkan dan meminta pengguna menyetujui argumen secara persis. Bridge mengirimkan
hasil terpisah kembali ke Foundry dan membersihkan sumber daya yang dibuatnya.

## Referensi

- [Pemanggilan fungsi Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Agen prompt Foundry](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Selanjutnya

**Sebelumnya:** [pencarian web waktu nyata](../mcp-realtimesearch/README.md) ·
**Berikutnya:** [rekayasa konteks](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->