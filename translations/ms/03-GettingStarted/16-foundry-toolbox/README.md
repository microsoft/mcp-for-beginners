# Apakah itu Foundry Toolbox?

**Pilihan – memerlukan awan.** Pelajaran ini di luar laluan pemula percuma.

**Tahap:** Pertengahan; pilihan. **Anggaran perancangan:** 15 minit untuk
langkah amali jika anda sudah mempunyai toolbox, 30–45 minit termasuk
bacaan. **Prasyarat:** [Cipta klien](../02-client/README.md),
[Periksa dan nyahpepijat pelayan](../13-mcp-inspector/README.md), dan
[Toolkit berbanding Toolbox berbanding bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Laluan pilihan:** Selepas [Periksa dan nyahpepijat pelayan](../13-mcp-inspector/README.md);
kemudian kembali ke [laluan pembelajaran](../README.md#your-learning-path).

> [!WARNING]
> **Memerlukan Azure (sumber berbayar).** Anda memerlukan langganan Azure,
> [projek Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> dengan toolbox dan model yang telah digunakan. Sumber ini boleh dikenakan bayaran
> selagi wujud. Langkau pelajaran ini jika anda mengikuti laluan pemula percuma
> ; tiada apa-apa selepas ini dalam kursus yang bergantung padanya.

<!-- Separate callouts. -->

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Perhatian tentang titik akhir yang dihoskan:** Sasaran itu terpakai pada kod setempat dan
alat kursus ini, bukan perkhidmatan yang dihoskan oleh Microsoft. Pelajaran ini tidak mengesahkan semakan MCP yang digunakan oleh
titik akhir Foundry Toolbox yang dihoskan, dan kursus ini belum
menguji titik akhir itu dengan `2026-07-28`. Sebelum anda bergantung pada apa-apa `2026-07-28`
tingkah laku, semak
[dokumentasi Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
dan versi protokol yang benar-benar dirundingkan oleh klien anda; skrip
[Langkah 3](#step-3-list-tools-with-python) mencetaknya. Jejak kemajuan dalam
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Bersihkan selepas selesai

Pelajaran ini hanya membaca daripada toolbox, jadi tidak mencipta sumber. Jika anda
mencipta toolbox atau projek khusus untuk pelajaran ini, padamkannya selepas itu supaya anda
berhenti membayarnya:

1. Kosongkan token akses daripada shell anda (lihat [Langkah 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` dalam PowerShell, atau `unset TOKEN` dalam bash.
2. Padamkan toolbox menggunakan
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` versi 1.25 atau lebih baharu dengan `microsoft.foundry` sambungan), atau padamkannya
   daripada tab Toolboxes dalam Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Selepas anda memadamkan toolbox, titik akhirnya tidak lagi berfungsi.
3. Jika anda mencipta kumpulan sumber khusus untuk pelajaran ini, padamkan kumpulan sumber
   itu dalam portal Azure, atau jalankan `azd down` daripada folder projek yang
   menciptanya. `azd down` memadamkan secara kekal semua kandungan dalam kumpulan sumber itu,
   jadi jangan jalankannya pada projek kongsi atau sedia ada. Lihat
   [Bersihkan sumber](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Perkara yang akan dipelajari

Pada akhir pelajaran ini, anda akan dapat:

- Menerangkan maksud Foundry toolbox dan jenis alat yang boleh dihimpunkannya.
- Menghuraikan cara ejen bersambung ke toolbox.
- Log masuk dengan Microsoft Entra ID dan menyenaraikan alat dalam toolbox menggunakan MCP Inspector
  dan klien MCP Python.
- Menerangkan sebab `require_approval=always` tidak menghentikan panggilan alat dengan sendirinya.

## Toolkit, Toolbox dan bridge ialah perkara yang berbeza

**Foundry Toolkit** ialah sambungan VS Code. **Foundry Toolbox** ialah titik akhir MCP terurus
dalam projek Foundry; inilah yang dibincangkan dalam pelajaran ini.
**MCP bridge** dalam [pelajaran 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
ialah corak kursus yang mana kod anda sendiri menghantar alat MCP kepada ejen. Lihat
jadual [perbandingan](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) dan
glosari [istilah](../../00-Introduction/glossary.md#foundry-toolbox).

## Apakah itu toolbox?

Sebuah [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ialah set alat terpilih yang disediakan oleh Foundry melalui **satu titik akhir yang serasi dengan MCP
sahaja**. Anda membinanya sekali dalam projek Foundry, dan mana-mana ejen atau klien MCP
yang mempunyai akses boleh menemui dan menggunakan alatnya. Bukti kelayakan bagi setiap alat disimpan
dalam sambungan projek, bukan dalam kod ejen anda.

Setiap perubahan pada toolbox menghasilkan **versi**. yang tidak boleh diubah. Versi pertama
menjadi versi `default_version`; versi seterusnya mesti dinaikkan taraf sebelum ejen
dapat melihatnya.

### Jenis alat yang boleh dihimpunkan dalam toolbox

Menurut senarai [alat yang disokong](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
satu toolbox boleh menggabungkan:

- [Pelayan MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  termasuk [pelayan MCP terurus yang dikuasakan oleh ruang nama penyambung](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Pratonton**)
- [Alat OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Antara ejen (A2A) alat](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Carian web](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), jurubahasa kod, carian fail, pelayar
  automasi, Fabric IQ, Work IQ dan alat peringatan
- [Carian alat](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  yang menambah `tool_search` dan `call_tool` alat bantuan untuk toolbox yang besar
- [Kemahiran](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Pratonton**)

Sesetengah alat ejen tidak boleh dimasukkan ke dalam toolbox, termasuk
[panggilan fungsi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Bukan setiap jenis alat tersedia di setiap rantau atau dengan setiap model.

## Cara toolbox bersambung ke ejen

Toolbox ialah pelayan MCP yang dicapai melalui Streamable HTTP. Pemanggil menghantar
token pembawa Microsoft Entra untuk skop `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Penerangan teks:* ejen atau klien MCP menghantar permintaan MCP dengan token Entra
ke satu titik akhir toolbox. Toolbox memajukan setiap panggilan ke
pelayan MCP, alat OpenAPI, ejen A2A atau alat terbina dalam yang sepadan, menggunakan bukti kelayakan
yang disimpan dalam sambungan projek.

Cara biasa untuk bersambung:

- **Ejen yang dihoskan** dengan integrasi yang diselenggara oleh Microsoft untuk
  [Python dan .NET](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (lihat [ejen yang dihoskan](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** dengan [Gunakan Foundry Toolbox dengan LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Mana-mana klien MCP**, seperti MCP Inspector atau klien Python dalam
  pelajaran ini, untuk memeriksa alat yang didedahkan oleh toolbox.

Toolbox mempunyai dua [corak titik akhir](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Peranan | Titik akhir | Kegunaan |
| --- | --- | --- |
| Pengguna | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Sambungkan ejen; sentiasa menyediakan `default_version` |
| Pembangun | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Uji versi tertentu sebelum menaikkan tarafnya |

`{project_endpoint}` kelihatan seperti
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Kelulusan ialah tanggungjawab ejen anda

Toolbox boleh menandakan sesuatu alat `require_approval=always`. Titik akhir **tidak
menyekat panggilan** `tools/call` untuk alat itu: ejen masih boleh memanggilnya tanpa meminta kebenaran sesiapa. Kod ejen anda sendiri mesti menunjukkan nama alat dan
argumennya kepada pengguna, menunggu persetujuan, kemudian barulah membuat panggilan. Gesaan sistem sahaja
tidak menguatkuasakan perkara ini. Lihat
panduan
[Kuatkuasakan kelulusan alat](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
kelulusan dalam [Tambahkan LLM pada klien anda](../03-llm-client/README.md),
dan kelulusan`yes` berjenis dalam
[pelajaran 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Menyenaraikan alat tidak menjalankannya. Contoh dalam pelajaran ini hanya menyenaraikan alat.

## Sebelum bermula

Anda perlukan:

- Projek Foundry sedia ada yang sudah mempunyai toolbox. Untuk menciptanya, ikuti
  [Cipta dan urus toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  atau [panduan permulaan pantas toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Peranan **Foundry User** pada projek
  ([prasyarat](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Azure CLI [yang telah](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  dilog masuk `az login` ke penyewa yang memiliki projek tersebut.
- Node.js 26.14.0 LTS untuk MCP Inspector dan Python 3.13 untuk klien Python.

### Dapatkan titik akhir toolbox

Gunakan titik akhir **pengguna** . Pilih salah satu:

- Dalam VS Code, pilih **Foundry Toolkit** dalam Bar Aktiviti. Di bawah
  **Sumber Saya**, kembangkan projek anda, kemudian **Alat**. Pada tab **Toolboxes**
  , salin nilai dalam lajur **URL Titik Akhir** .
- Atau jalankan `azd ai toolbox show <toolbox-name>` dan bina URL daripada
  corak pengguna di atas.

Simpan dalam pemboleh ubah persekitaran. Dalam PowerShell:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

Dalam bash:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Langkah 1: Log masuk dan dapatkan token

Inspector memerlukan token pembawa. Dapatkan token Entra berjangka pendek untuk Foundry dan
simpan dalam pemboleh ubah persekitaran. Jangan sekali-kali meletakkan token dalam URL.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Anggap token seperti kata laluan. Jangan cetaknya, kongsikannya atau komitkannya.
> Token yang ditaip pada baris perintah boleh muncul dalam sejarah shell atau senarai
> proses, jadi kosongkan pemboleh ubah itu selepas selesai (lihat
> [Bersihkan](#clean-up-when-you-finish)).

## Langkah 2: Senaraikan alat dengan MCP Inspector

Jalankan CLI Inspector yang dipinkan terhadap toolbox. Ia menghantar `tools/list` dan
mencetak hasilnya.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

Setiap alat dalam hasil tersebut mempunyai `name`, `description`, `inputSchema`, dan
bagi alat toolbox, nilai `_meta.tool_configuration.require_approval` .
Inspector menyunting keluar pengepala sensitif semasa mencetaknya. Untuk pilihan Inspector yang lain,
lihat [Periksa dan nyahpepijat pelayan](../13-mcp-inspector/README.md).

## Langkah 3: Senaraikan alat dengan Python

Skrip [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) itu log masuk menggunakan
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
yang menggunakan semula `az login` sesi anda. Skrip bersambung ke toolbox, menyenaraikan setiap
alat dan mencetak nama, tetapan kelulusan dan perihalan setiap alat. Skrip tidak pernah
memanggil alat dan tidak pernah mencetak token.

Daripada folder `16-foundry-toolbox/python` :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Skrip membaca `TOOLBOX_ENDPOINT` daripada persekitaran. Sebagai alternatif, anda boleh menyalin
`.env.example` ke `.env` dan menampal titik akhir di situ; `.env` diabaikan oleh
Git. Jika pemboleh ubah itu tiada, skrip berhenti sebelum log masuk.

Bahagian teras skrip menghantar token sebagai pengepala dan meminta senarai alat:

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

`mode="auto"` membolehkan klien menggunakan jabat tangan sambungan lama sebagai pilihan sandaran apabila
pelayan memerlukannya. Skrip mencetak versi protokol yang benar-benar
dirundingkan oleh klien, supaya anda dapat melihat versi yang digunakan oleh toolbox anda.

Contoh output (untuk gambaran sahaja; nama alat, versi dan perihalan anda
akan berbeza):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Jika `send_email` digunakan oleh ejen, kod ejen perlu meminta
pengguna sebelum memanggilnya.

## Bahasa lain

Microsoft hanya menyelenggara integrasi toolbox untuk **Python dan .NET** sahaja, jadi
pelajaran ini tidak menyertakan contoh TypeScript, Java atau Rust. Untuk memanggil toolbox daripada
bahasa lain, anda perlu menggunakan klien MCP Streamable HTTP biasa, mendapatkan
token Entra anda sendiri untuk `https://ai.azure.com/.default`, dan melaksanakan kontrak
masa jalan ejen yang dihoskan sendiri
([Gunakan toolbox dengan ejen yang dihoskan](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Contoh untuk bahasa lain dirancang apabila perkara itu dapat ditunjukkan tanpa
kod log masuk tersuai.

## Penyelesaian masalah

| Gejala | Perkara yang perlu diperiksa |
| --- | --- |
| HTTP 401 | Token telah tamat tempoh atau menggunakan skop yang salah. Dapatkan token baharu untuk `https://ai.azure.com/.default`. |
| HTTP 403 | Terdapat dua semakan akses: identiti anda yang memanggil toolbox, dan toolbox yang memanggil setiap alat hiliran. Periksa projek, versi dan peranan anda dahulu; lihat [Pengesahan Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Tiada alat, atau bilangannya kurang daripada jangkaan | Periksa nama toolbox dan pastikan versi lalai mempunyai alat tersebut. Bagi alat MCP, A2A atau OpenAPI, periksa sambungan dan kebenarannya. Alat terbina dalam mungkin masih disediakan; tunggu beberapa saat dan cuba lagi. |
| Alat versi baharu tidak muncul | Titik akhir pengguna hanya menyediakan versi lalai. [Promosikan versi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), atau uji dengan titik akhir pembangun. |
| Perkara lain | Ikuti [Selesaikan masalah](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) dan [Diagnosis kegagalan penemuan](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Jangan sertakan token dalam permintaan sokongan. |

## Semak pemahaman anda

1. Yang manakah titik akhir MCP terurus: Foundry Toolkit atau Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit ialah sambungan VS Code.*
2. Sesuatu alat ditandakan `require_approval=always`. Adakah toolbox akan menolak
   `tools/call` yang tidak diluluskan oleh sesiapa? *Tidak. Kod ejen anda mesti meminta pengguna
   terlebih dahulu.*
3. Mengapa menggunakan titik akhir pengguna dalam ejen? *Titik akhir ini sentiasa menyediakan versi lalai
   jadi anda boleh mempromosikan versi baharu tanpa mengubah kod ejen.*

## Ringkasan dan langkah seterusnya

Foundry Toolbox meletakkan pelbagai jenis alat di sebalik satu titik akhir MCP, dan dilog masuk
menggunakan Microsoft Entra ID. Anda menyenaraikan alatnya dengan Inspector dan Python
tanpa menjalankan mana-mana daripadanya. Ingat untuk [membersihkan](#clean-up-when-you-finish),
kemudian kembali ke [laluan pembelajaran](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->