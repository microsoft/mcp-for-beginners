# Contoh Python: ejen dihoskan dengan Foundry Toolbox

**Pilihan – memerlukan awan.** Contoh ini tergolong dalam
[pelajaran 5.18](../README.md), yang berada di luar trek pemula percuma.

> [!WARNING]
> **Memerlukan Azure (sumber berbayar).** Anda memerlukan langganan Azure, projek
> Microsoft Foundry dengan kotak alat dan model yang telah digunakan. Sumber ini
> boleh dikenakan bayaran selagi masih wujud. Ikuti
> [Bersihkan sumber](#clean-up) setelah selesai.

<!-- Separate callouts. -->

> Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Peringatan tentang titik akhir dihoskan:** Sasaran itu terpakai pada kod tempatan
dan perkakasan kursus ini, bukan pada titik akhir Foundry Toolbox yang dihoskan. Contoh ini tidak
mengesahkan versi MCP yang digunakan oleh titik akhir itu. Baca peringatan dalam
[pelajaran 5.18](../README.md) sebelum anda bergantung pada sebarang `2026-07-28` tingkah laku, dan
jejaki kemajuan dalam [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Kandungan di sini

| Fail | Tujuan |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Ejen dihoskan pada `http://localhost:8088`. Mendapatkan alatnya daripada kotak alat yang mempunyai `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Menghantar soalan kepada ejen dan meminta pengesahan anda sebelum sebarang alat yang memerlukan kelulusan dijalankan. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Pemeriksaan kelulusan: hanya pustaka standard, jadi mudah diuji. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Ujian luar talian bagi pemeriksaan kelulusan. Azure tidak diperlukan. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Templat untuk tetapan anda. Salinnya ke `.env`; jangan sekali-kali commit `.env`. |

## Prasyarat

- Python 3.13 atau lebih baharu.
- Langganan Azure, projek Foundry, model sembang yang telah digunakan dan sebuah
  kotak alat. Untuk demo kelulusan, tandakan satu alat kotak alat
  `require_approval=always`. Lihat
  [Dapatkan titik akhir kotak alat](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Yang [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  telah log masuk dengan `az login`, dengan akses kepada projek.

## Persediaan

Jalankan arahan ini dari `python` folder ini:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Edit `.env` dan tetapkan:

- `FOUNDRY_PROJECT_ENDPOINT`: titik akhir projek anda,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: nama penggunaan model anda.
- `TOOLBOX_NAME`: nama kotak alat anda. Ejen menggunakan lalai kotak alat
  versi.
- Pilihan `TOOLBOX_ENDPOINT`: tetapkan kepada titik akhir berversi
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) untuk menetapkan satu
  versi. Tetapan ini diutamakan berbanding `TOOLBOX_NAME`.

## Jalankan ujian luar talian

Ujian ini menyemak peraturan kelulusan tanpa Azure:

```bash
python -m pytest -q
```

## Jalankan ejen dan pemanggil

1. Mulakan ejen dihoskan dalam satu terminal:

   ```bash
   python main.py
   ```

2. Dalam terminal kedua (dengan persekitaran maya yang sama sedang aktif), ajukan
   soalan yang memerlukan alat kelulusan anda:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Apabila ejen mahu menggunakan alat yang memerlukan kelulusan, pemanggil memaparkan nama alat
   dan argumen, lalu meminta `Approve this MCP tool call? (y/N):`. Taip `n`
   (atau tekan Enter) dan sahkan bahawa alat itu tidak dijalankan. Jalankan pemanggil
   sekali lagi dan taip `y` untuk membenarkan alat itu dijalankan.

Jika anda menyalurkan input kepada pemanggil atau menjalankannya tanpa terminal, pemanggil akan menolak setiap
permintaan kelulusan tanpa bertanya. Pemanggil tidak pernah menghantar `"store": false`,
kerana hos memerlukan keadaan tersimpan untuk memadankan jawapan anda dengan permintaannya. Lihat
[Kelulusan ialah tanggungjawab kod anda](../README.md#approval-is-your-codes-job).

## Bersihkan sumber

1. Hentikan ejen dengan Ctrl+C, padamkan `.env`, dan
   nyahaktifkan serta padamkan `.venv` jika anda tidak memerlukannya.
2. Padamkan kotak alat dan sebarang sumber lain yang anda cipta. Ikuti
   [Bersihkan sumber setelah selesai](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->