# Sampel .NET: ejen dihoskan dengan Foundry Toolbox

**Pilihan – memerlukan awan.** Sampel ini tergolong dalam
[pelajaran 5.18](../README.md), yang berada di luar laluan percuma untuk pemula.

> [!WARNING]
> **Memerlukan Azure (sumber berbayar).** Anda memerlukan langganan Azure, projek
> Microsoft Foundry dengan toolbox dan model yang telah digunakan. Sumber ini
> boleh dikenakan kos selagi masih wujud. Ikuti
> [Pembersihan](#clean-up) apabila anda selesai.

<!-- Separate callouts. -->

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Peringatan tentang titik akhir dihoskan:** Sasaran itu terpakai pada kod tempatan kursus ini
dan perkakasannya, bukan titik akhir Foundry Toolbox yang dihoskan. Sampel ini tidak
mengesahkan semakan MCP yang digunakan oleh titik akhir itu. Baca peringatan dalam
[pelajaran 5.18](../README.md) sebelum anda bergantung pada sebarang `2026-07-28` tingkah laku, dan
jejaki kemajuan dalam [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Apa yang tersedia

| Projek | Tujuan |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Ejen dihoskan pada `http://localhost:8088`. Mendapatkan alatnya daripada toolbox yang mempunyai `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Menghantar soalan kepada ejen dan meminta pengesahan anda sebelum menjalankan sebarang alat yang memerlukan kelulusan. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Pemeriksaan kelulusan. Tiada kebergantungan pakej, jadi mudah diuji. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Ujian ringkas luar talian bagi pemeriksaan kelulusan. Azure tidak diperlukan. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Templat untuk tetapan anda. Salinkannya ke `.env`; jangan sekali-kali komit `.env`. |

`HostedAgent` menggunakan `Microsoft.Agents.AI.Foundry` dan
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, yang merupakan
pakej prapelancaran.

## Prasyarat

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Langganan Azure, projek Foundry, model sembang yang telah digunakan dan
  toolbox. Untuk demo kelulusan, tandakan satu alat toolbox sebagai
  `require_approval=always`. Lihat
  [Dapatkan titik akhir toolbox](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Azure CLI [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  telah log masuk dengan `az login`, dengan akses kepada projek.

## Persediaan

Jalankan arahan ini dari `dotnet` folder ini:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Edit `.env` dan tetapkan:

- `FOUNDRY_PROJECT_ENDPOINT`: titik akhir projek anda,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: nama penggunaan model anda.
- `TOOLBOX_NAME`: nama toolbox anda.

Ejen akan berhenti dengan ralat jika mana-mana nilai ini tiada. `AddFoundryToolboxes`
bersambung ke titik akhir pengguna toolbox, jadi sampel ini sentiasa mengikuti
versi lalai toolbox. Untuk menggunakan versi baharu, promosikannya; lihat
[Tetapkan versi toolbox](../README.md#pin-a-toolbox-version).

## Jalankan ujian luar talian

```bash
dotnet run --project tests
```

Pelaksanaan memaparkan `PASS` untuk setiap pemeriksaan dan keluar dengan kod bukan sifar jika mana-mana
pemeriksaan gagal.

## Jalankan ejen dan pemanggil

1. Mulakan ejen dihoskan dalam satu terminal:

   ```bash
   dotnet run --project HostedAgent
   ```

2. Dalam terminal kedua, ajukan soalan yang memerlukan alat kelulusan anda:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Apabila ejen mahu menggunakan alat yang memerlukan kelulusan, pemanggil memaparkan nama
   alat dan argumen serta bertanya `Approve this MCP tool call? (y/N):`Taip `n`
   (atau tekan Enter) dan sahkan bahawa alat itu tidak berjalan. Jalankan pemanggil
   sekali lagi dan taip `y` untuk membenarkannya berjalan.

Jika anda mengalihkan input ke dalam pemanggil, ia menolak setiap permintaan kelulusan
tanpa bertanya. Pemanggil tidak pernah menghantar `"store": false`, kerana hos memerlukan
keadaan tersimpan untuk memadankan jawapan anda dengan permintaannya. Lihat
[Kelulusan ialah tugas kod anda](../README.md#approval-is-your-codes-job).

## Pembersihan

1. Hentikan ejen dengan Ctrl+C dan padamkan `.env`.
2. Padamkan toolbox dan mana-mana sumber lain yang anda cipta. Ikuti
   [Pembersihan apabila anda selesai](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->