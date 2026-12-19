# Contoh Python: agen terhosting dengan Foundry Toolbox

**Opsional – memerlukan cloud.** Contoh ini termasuk dalam
[pelajaran 5.18](../README.md), yang berada di luar jalur pemula gratis.

> [!WARNING]
> **Memerlukan Azure (sumber daya berbayar).** Anda memerlukan langganan Azure, sebuah
> proyek Microsoft Foundry dengan toolbox, dan model yang telah diterapkan. Sumber daya ini
> dapat dikenai biaya selama tersedia. Ikuti
> [Bersihkan](#clean-up) setelah selesai.

<!-- Separate callouts. -->

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Catatan tentang endpoint terhosting:** Target tersebut berlaku untuk kode lokal kursus ini
dan alatnya, bukan endpoint Foundry Toolbox yang dihosting. Contoh ini tidak
memastikan revisi MCP yang digunakan endpoint tersebut. Baca catatan di
[pelajaran 5.18](../README.md) sebelum Anda mengandalkan `2026-07-28` perilaku apa pun, dan
pantau progres di [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Yang ada di sini

| File | Tujuan |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Agen terhosting pada `http://localhost:8088`. Mendapatkan alatnya dari toolbox dengan `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Mengirim pertanyaan ke agen dan meminta persetujuan Anda sebelum menjalankan alat apa pun yang memerlukan persetujuan. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Pemeriksaan persetujuan: hanya pustaka standar, sehingga mudah diuji. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Pengujian offline untuk pemeriksaan persetujuan. Tidak memerlukan Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Templat untuk pengaturan Anda. Salin ke `.env`; jangan pernah commit `.env`. |

## Prasyarat

- Python 3.13 atau yang lebih baru.
- Langganan Azure, proyek Foundry, model chat yang telah diterapkan, dan sebuah
  toolbox. Untuk demo persetujuan, tandai salah satu alat toolbox
  `require_approval=always`. Lihat
  [Dapatkan endpoint toolbox](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Gunakan [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  yang telah masuk dengan `az login`, dengan akses ke proyek.

## Penyiapan

Jalankan perintah ini dari `python` folder ini:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Edit `.env` dan atur:

- `FOUNDRY_PROJECT_ENDPOINT`: endpoint proyek Anda,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: nama deployment model Anda.
- `TOOLBOX_NAME`: nama toolbox Anda. Agen mengikuti versi
  bawaan toolbox.
- Opsional `TOOLBOX_ENDPOINT`: atur ke endpoint berversi
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) untuk menetapkan satu
  versi. Ini lebih diutamakan daripada `TOOLBOX_NAME`.

## Jalankan pengujian offline

Pengujian ini memeriksa aturan persetujuan tanpa Azure:

```bash
python -m pytest -q
```

## Jalankan agen dan pemanggil

1. Mulai agen terhosting di satu terminal:

   ```bash
   python main.py
   ```

2. Di terminal kedua (dengan lingkungan virtual yang sama aktif), ajukan
   pertanyaan yang memerlukan alat persetujuan Anda:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Saat agen ingin menggunakan alat yang memerlukan persetujuan, pemanggil menampilkan nama alat
   dan argumen, lalu meminta `Approve this MCP tool call? (y/N):`. Ketik `n`
   (atau tekan Enter) dan pastikan alat tidak dijalankan. Jalankan pemanggil
   lagi dan ketik `y` agar alat dijalankan.

Jika Anda menyalurkan input ke pemanggil atau menjalankannya tanpa terminal, pemanggil menolak setiap
permintaan persetujuan tanpa bertanya. Pemanggil tidak pernah mengirim `"store": false`,
karena host memerlukan status tersimpan untuk mencocokkan jawaban Anda dengan permintaannya. Lihat
[Persetujuan adalah tugas kode Anda](../README.md#approval-is-your-codes-job).

## Bersihkan

1. Hentikan agen dengan Ctrl+C, hapus `.env`, dan
   nonaktifkan dan hapus `.venv` jika tidak membutuhkannya.
2. Hapus toolbox dan sumber daya lain yang Anda buat. Ikuti
   [Bersihkan setelah selesai](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->