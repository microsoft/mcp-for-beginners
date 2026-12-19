# Apa itu Foundry Toolbox?

**Opsional – memerlukan cloud.** Pelajaran ini berada di luar jalur pemula gratis.

**Tingkat:** Menengah; opsional. **Perkiraan waktu:** 15 menit untuk
langkah praktik jika Anda sudah memiliki toolbox, 30–45 menit termasuk
membaca. **Prasyarat:** [Membuat klien](../02-client/README.md),
[Memeriksa dan men-debug server](../13-mcp-inspector/README.md), dan
[Toolkit vs Toolbox vs bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Jalur opsional:** Setelah [Memeriksa dan men-debug server](../13-mcp-inspector/README.md);
lalu kembali ke [jalur pembelajaran](../README.md#your-learning-path).

> [!WARNING]
> **Memerlukan Azure (dan sumber daya berbayar).** Anda memerlukan langganan Azure, sebuah
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> project dengan toolbox, dan model yang telah di-deploy. Sumber daya ini dapat menimbulkan biaya
> selama masih ada. Lewati pelajaran ini jika Anda mengikuti jalur pemula gratis;
> tidak ada materi selanjutnya dalam kursus yang bergantung padanya.

<!-- Separate callouts. -->

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Catatan tentang endpoint yang di-host:** Target tersebut berlaku untuk kode lokal dan
tooling kursus ini, bukan layanan Microsoft yang di-host. Pelajaran ini tidak memastikan revisi MCP yang digunakan oleh endpoint Foundry Toolbox yang di-host, dan kursus ini belum
menguji endpoint tersebut terhadap
versi tersebut `2026-07-28`. Sebelum mengandalkan perilaku apa pun, `2026-07-28`
periksa
[dokumentasi Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
serta versi protokol yang benar-benar dinegosiasikan oleh klien Anda;
[skrip Langkah 3](#step-3-list-tools-with-python) menampilkannya. Lacak kemajuan di
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Bersihkan setelah selesai

Pelajaran ini hanya membaca dari toolbox, jadi tidak membuat sumber daya. Jika Anda
membuat toolbox atau project khusus untuk pelajaran ini, hapus setelahnya agar Anda
berhenti membayar biayanya:

1. Hapus token akses dari shell Anda (lihat [Langkah 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` di PowerShell, atau `unset TOKEN` di bash.
2. Hapus toolbox menggunakan
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` versi 1.25 atau lebih baru dengan `microsoft.foundry` ekstensi), atau hapus
   dari tab Toolboxes di Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Setelah toolbox dihapus, endpoint-nya tidak akan berfungsi lagi.
3. Jika Anda membuat grup sumber daya khusus untuk pelajaran ini, hapus grup
   sumber daya tersebut di portal Azure, atau jalankan `azd down` dari folder project yang
   membuatnya. `azd down` Perintah ini menghapus secara permanen semua yang ada di
   grup sumber daya tersebut, jadi jangan jalankan pada project bersama atau yang sudah ada. Lihat
   [Membersihkan sumber daya](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Yang akan Anda pelajari

Setelah menyelesaikan pelajaran ini, Anda akan dapat:

- Menjelaskan apa itu Foundry toolbox dan jenis alat yang dapat dikelompokkannya.
- Menjelaskan cara agen terhubung ke toolbox.
- Masuk dengan Microsoft Entra ID dan mencantumkan alat toolbox menggunakan MCP Inspector
  serta klien MCP Python.
- Menjelaskan mengapa `require_approval=always` tidak dengan sendirinya menghentikan panggilan alat.

## Toolkit, Toolbox, dan bridge adalah hal yang berbeda

**Foundry Toolkit** adalah ekstensi VS Code. **Foundry Toolbox** adalah endpoint MCP terkelola
dalam project Foundry; itulah yang dibahas dalam pelajaran ini. Sementara
**MCP bridge** di [pelajaran 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
adalah pola kursus yang kode Anda sendiri gunakan untuk meneruskan alat MCP ke agen. Lihat
tabel [perbandingan](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) dan
glosarium [kursus](../../00-Introduction/glossary.md#foundry-toolbox).

## Apa itu toolbox?

Sebuah [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
adalah kumpulan alat terpilih yang disediakan Foundry melalui **satu
endpoint yang kompatibel dengan MCP**. Anda membuatnya sekali dalam project Foundry, lalu agen atau klien MCP mana pun
yang memiliki akses dapat menemukan dan menggunakan alatnya. Kredensial untuk setiap alat tersimpan
dalam koneksi project, bukan dalam kode agen Anda.

Setiap perubahan pada toolbox menghasilkan **versi yang tidak dapat diubah**. Versi pertama
menjadi `default_version`; versi berikutnya harus dipromosikan sebelum agen
dapat melihatnya.

### Jenis alat yang dapat dikelompokkan dalam toolbox

Menurut [daftar alat yang didukung](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
satu toolbox dapat menggabungkan:

- [Server MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  termasuk [server MCP terkelola yang didukung oleh namespace konektor](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Pratinjau**)
- [Alat OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Antaragen (A2A) tools](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Pencarian web](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), interpreter kode, pencarian file, browser
  otomatisasi, Fabric IQ, Work IQ, dan alat pengingat
- [Pencarian alat](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  yang menambahkan `tool_search` serta `call_tool` alat bantu untuk toolbox besar
- [Keterampilan](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Pratinjau**)

Beberapa alat agen tidak dapat dimasukkan ke toolbox, termasuk
[pemanggilan fungsi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Tidak semua jenis alat tersedia di setiap wilayah atau dengan setiap model.

## Cara toolbox terhubung ke agen

Toolbox adalah server MCP yang diakses melalui Streamable HTTP. Pemanggil mengirim
token bearer Microsoft Entra untuk cakupan `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Deskripsi teks:* agen atau klien MCP mengirim permintaan MCP dengan token Entra
ke satu endpoint toolbox. Toolbox meneruskan setiap panggilan ke server MCP, alat OpenAPI, agen A2A, atau alat bawaan yang sesuai, menggunakan kredensial
yang tersimpan dalam koneksi project.
Cara umum untuk terhubung:

Agen yang di-host

- **dengan integrasi** yang dikelola Microsoft untuk
  [Python dan .NET](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (lihat [agen yang di-host](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** dengan [Menggunakan Foundry Toolbox dengan LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Klien MCP apa pun**, seperti MCP Inspector atau klien Python dalam
  pelajaran ini, untuk memeriksa alat yang disediakan toolbox.

Toolbox memiliki dua [pola endpoint](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Peran | Endpoint | Kegunaan |
| --- | --- | --- |
| Konsumen | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Menghubungkan agen; selalu menyajikan `default_version` |
| Pengembang | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Menguji versi tertentu sebelum mempromosikannya |

`{project_endpoint}` tampilannya seperti
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Persetujuan adalah tugas agen Anda

Toolbox dapat menandai suatu alat `require_approval=always`. Endpoint **tidak
memblokir** `tools/call` panggilan untuk alat tersebut: agen tetap dapat memanggilnya tanpa meminta persetujuan siapa pun. Kode agen Anda sendiri harus menampilkan nama alat dan argumennya kepada pengguna, menunggu persetujuan, lalu baru melakukan panggilan. Prompt sistem saja
tidak dapat menerapkan hal ini. Lihat
Menerapkan persetujuan alat
panduan persetujuan di
[Menambahkan LLM ke klien Anda](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
serta persetujuan bertipe di [pelajaran 5.13](../03-llm-client/README.md),
dan persetujuan bertipe di`yes` pelajaran 5.13
[pelajaran 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Mencantumkan alat tidak akan menjalankannya. Contoh dalam pelajaran ini hanya mencantumkan alat.

## Sebelum memulai

Anda memerlukan:

- Project Foundry yang sudah ada dan memiliki toolbox. Untuk membuatnya, ikuti
  [Membuat dan mengelola toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  atau [panduan singkat toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Peran **Foundry User** pada project
  ([prasyarat](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Azure CLI [yang sudah masuk](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  ke tenant pemilik project. `az login` Node.js 26.14.0 LTS untuk MCP Inspector, dan Python 3.13 untuk klien Python.
- Mendapatkan endpoint toolbox

### Gunakan endpoint

konsumen **. Pilih salah satu:** Di VS Code, pilih

- Foundry Toolkit **di Bilah Aktivitas. Di bawah** Sumber Daya Saya
  **perluas project Anda, lalu**, Alat **Pada tab**. Toolboxes **, salin nilai di kolom**
  URL Endpoint **.** Atau jalankan
- dan susun URL berdasarkan `azd ai toolbox show <toolbox-name>` pola konsumen di atas.
  Simpan di variabel lingkungan. Di PowerShell:

Di bash:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

Langkah 1: Masuk dan mendapatkan token

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Inspector memerlukan token bearer. Dapatkan token Entra berumur singkat untuk Foundry dan

simpan dalam variabel lingkungan. Jangan pernah memasukkan token ke dalam URL.
PowerShell:

bash:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

Perlakukan token seperti kata sandi. Jangan mencetak, membagikan, atau melakukan commit terhadapnya.

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Token yang diketik di baris perintah dapat tersimpan dalam riwayat shell atau daftar proses,
> jadi hapus variabel tersebut setelah selesai
> lihat (Bersihkan
> [Langkah 2: Mencantumkan alat dengan MCP Inspector](#clean-up-when-you-finish)).

## Jalankan CLI Inspector yang versinya dipatok pada toolbox. CLI mengirim

dan `tools/list` menampilkan hasilnya.
PowerShell:

bash:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

Setiap alat dalam hasil memiliki

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

, sebuah `name`, sebuah `description`, dan, `inputSchema`untuk alat toolbox, sebuah nilai
. Nilai `_meta.tool_configuration.require_approval` Inspector menyamarkan header sensitif saat menampilkannya. Untuk opsi Inspector lainnya, lihat
Memeriksa dan men-debug server
Langkah 3: Mencantumkan alat dengan Python [Skrip](../13-mcp-inspector/README.md).

## masuk menggunakan

yang menggunakan kembali sesi Anda. Skrip terhubung ke toolbox, mencantumkan setiap [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) alat, dan menampilkan nama, pengaturan persetujuan, serta deskripsi setiap alat. Skrip tidak pernah
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
memanggil alat dan tidak pernah mencetak token. `az login` Dari folder
:
Skrip membaca

dari lingkungan. Sebagai alternatif, Anda dapat menyalin `16-foundry-toolbox/python` ke

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

dan menempelkan endpoint di sana; `TOOLBOX_ENDPOINT` diabaikan oleh
`.env.example` Git. Jika variabel tidak tersedia, skrip berhenti sebelum masuk. `.env` Bagian inti skrip mengirim token sebagai header dan meminta daftar alat: `.env` memungkinkan klien menggunakan handshake koneksi yang lebih lama sebagai opsi cadangan ketika
server memerlukannya. Skrip menampilkan versi protokol yang benar-benar dinegosiasikan oleh klien, sehingga Anda dapat melihat versi yang digunakan toolbox.

Contoh keluaran

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` hanya ilustrasi; nama alat, versi, dan deskripsi Anda
akan berbeda
Jika

digunakan oleh agen, kode agen harus meminta (persetujuan pengguna sebelum memanggilnya.
Bahasa lain):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Microsoft hanya menyediakan integrasi toolbox untuk `send_email` Python dan .NET
, jadi pelajaran ini tidak menyertakan contoh TypeScript, Java, atau Rust. Untuk memanggil toolbox dari bahasa lain, Anda perlu menggunakan klien MCP Streamable HTTP biasa, mendapatkan token Entra sendiri untuk

## , dan mengimplementasikan sendiri kontrak runtime agen yang di-host

Menggunakan toolbox dengan agen yang di-host **Contoh untuk bahasa lain direncanakan setelah hal tersebut dapat ditunjukkan tanpa** kode masuk khusus.
Pemecahan masalah
Gejala
Yang perlu diperiksa `https://ai.azure.com/.default`HTTP 401
Token kedaluwarsa atau menggunakan cakupan yang salah. Dapatkan token baru untuk
([HTTP 403](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Ada dua pemeriksaan akses: identitas Anda yang memanggil toolbox, dan toolbox yang memanggil setiap alat hilir. Periksa project, versi, dan peran Anda terlebih dahulu; lihat
Autentikasi Toolbox

## Tidak ada alat, atau jumlahnya lebih sedikit dari yang diharapkan

| Periksa nama toolbox dan pastikan versi default memiliki alat yang dimaksud. Untuk alat MCP, A2A, atau OpenAPI, periksa koneksi dan izinnya. Alat bawaan mungkin masih disiapkan; tunggu beberapa detik lalu coba lagi. | Gejala |
| --- | --- |
| Yang perlu diperiksa | HTTP 401 `https://ai.azure.com/.default`. |
| Token kedaluwarsa atau menggunakan cakupan yang salah. Dapatkan token baru untuk | HTTP 403 [Ada dua pemeriksaan akses: identitas Anda yang memanggil toolbox, dan toolbox yang memanggil setiap alat hilir. Periksa project, versi, dan peran Anda terlebih dahulu; lihat](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Tidak ada alat, atau jumlahnya lebih sedikit dari yang diharapkan | Periksa nama toolbox dan pastikan versi default memiliki alat yang dimaksud. Untuk alat MCP, A2A, atau OpenAPI, periksa koneksi dan izinnya. Alat bawaan mungkin masih disiapkan; tunggu beberapa detik lalu coba lagi. |
| Alat versi baru tidak muncul | Endpoint konsumen hanya menyajikan versi default. [Promosikan versi tersebut](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), atau uji dengan endpoint developer. |
| Hal lainnya | Ikuti [Pecahkan masalah](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) dan [Diagnosis kegagalan penemuan](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Jangan pernah menyertakan token dalam permintaan dukungan. |

## Uji pemahaman Anda

1. Manakah endpoint MCP terkelola: Foundry Toolkit atau Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit adalah ekstensi VS Code.*
2. Sebuah alat ditandai `require_approval=always`. Apakah toolbox akan menolak
   `tools/call` yang tidak disetujui siapa pun? *Tidak. Kode agen Anda harus meminta pengguna
   terlebih dahulu.*
3. Mengapa menggunakan endpoint konsumen di agen? *Endpoint ini selalu menyajikan versi default
   sehingga Anda dapat mempromosikan versi baru tanpa mengubah kode agen.*

## Ringkasan dan langkah selanjutnya

Foundry toolbox menempatkan beragam jenis alat di balik satu endpoint MCP, dengan autentikasi masuk
menggunakan Microsoft Entra ID. Anda mencantumkan alat-alatnya dengan Inspector dan Python
tanpa menjalankan satu pun. Ingatlah untuk [membersihkan](#clean-up-when-you-finish),
lalu kembali ke [jalur pembelajaran](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->