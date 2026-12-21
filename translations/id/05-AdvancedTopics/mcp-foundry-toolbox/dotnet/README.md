# .NET sample: agen yang dihosting dengan Foundry Toolbox

**Opsional – memerlukan cloud.** Sampel ini termasuk dalam
[pelajaran 5.18](../README.md), yang berada di luar jalur pemula gratis.

> [!WARNING]
> **Memerlukan Azure (sumber daya berbayar).** Anda memerlukan langganan Azure, sebuah
> proyek Microsoft Foundry dengan toolbox, dan model yang telah diterapkan. Sumber daya ini
> dapat menimbulkan biaya selama masih ada. Ikuti petunjuk
> [Bersihkan](#clean-up) setelah selesai.

<!-- Separate callouts. -->

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Catatan tentang endpoint yang dihosting:** Target tersebut berlaku untuk kode lokal dan
tooling kursus ini, bukan endpoint Foundry Toolbox yang dihosting. Sampel ini tidak
memastikan revisi MCP yang digunakan endpoint tersebut. Baca catatan di
[pelajaran 5.18](../README.md) sebelum mengandalkan perilaku apa pun, dan `2026-07-28` lacak progres di
. [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Isi proyek

| Proyek | Tujuan |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Agen yang dihosting di `http://localhost:8088`. Mendapatkan alatnya dari toolbox dengan `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Mengirim pertanyaan ke agen dan meminta persetujuan Anda sebelum menjalankan alat apa pun yang memerlukan persetujuan. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Pemeriksaan persetujuan. Tidak ada dependensi paket, jadi mudah diuji. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Uji coba cepat offline untuk pemeriksaan persetujuan. Tidak memerlukan Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Templat untuk pengaturan Anda. Salin ke `.env`; jangan pernah melakukan commit `.env`. |

`HostedAgent` menggunakan `Microsoft.Agents.AI.Foundry` dan
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, yang merupakan
paket prarilis.

## Prasyarat

- [SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0).
- Langganan Azure, proyek Foundry, model chat yang telah diterapkan, dan sebuah
  toolbox. Untuk demo persetujuan, tandai salah satu alat toolbox sebagai
  `require_approval=always`. Lihat
  [Dapatkan endpoint toolbox](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Azure [CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  masuk dengan `az login`, dengan akses ke proyek.

## Penyiapan

Jalankan perintah berikut dari `dotnet` folder ini:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Edit `.env` dan atur:

- `FOUNDRY_PROJECT_ENDPOINT`: endpoint proyek Anda,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: nama deployment model Anda.
- `TOOLBOX_NAME`: nama toolbox Anda.

Agen akan berhenti dengan pesan kesalahan jika salah satu dari nilai ini tidak ada. `AddFoundryToolboxes`
terhubung ke endpoint konsumen toolbox, jadi sampel ini selalu mengikuti versi default
toolbox. Untuk menggunakan versi baru, promosikan versi tersebut; lihat
[Sematkan versi toolbox](../README.md#pin-a-toolbox-version).

## Jalankan pengujian offline

```bash
dotnet run --project tests
```

Proses akan mencetak `PASS` untuk setiap pemeriksaan dan keluar dengan kode bukan nol jika ada
pemeriksaan yang gagal.

## Jalankan agen dan pemanggil

1. Mulai agen yang dihosting di satu terminal:

   ```bash
   dotnet run --project HostedAgent
   ```

2. Di terminal kedua, ajukan pertanyaan yang memerlukan alat persetujuan Anda:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Saat agen ingin menggunakan alat yang memerlukan persetujuan, pemanggil menampilkan nama
   alat dan argumennya, lalu meminta `Approve this MCP tool call? (y/N):`. Ketik `n`
   (atau tekan Enter) dan pastikan alat tersebut tidak berjalan. Jalankan pemanggil
   lagi dan ketik `y` agar alat berjalan.

Jika Anda mengalihkan input ke pemanggil, pemanggil akan menolak setiap permintaan persetujuan
tanpa bertanya. Pemanggil tidak pernah mengirim `"store": false`, karena host memerlukan
state yang tersimpan untuk mencocokkan jawaban Anda dengan permintaannya. Lihat
[Persetujuan adalah tugas kode Anda](../README.md#approval-is-your-codes-job).

## Bersihkan

1. Hentikan agen dengan Ctrl+C dan hapus `.env`.
2. Hapus toolbox dan sumber daya lain yang Anda buat. Ikuti petunjuk
   [Bersihkan setelah selesai](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->