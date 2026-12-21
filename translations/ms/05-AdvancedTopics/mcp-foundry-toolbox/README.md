# Bina ejen dihoskan dengan Foundry Toolbox

**Pilihan – cloud diperlukan.** Pelajaran ini di luar laluan pemula percuma.

**Peringkat 5 · Lanjutan · Pilihan.** **Anggaran masa:** 60–90 minit,
tidak termasuk penyediaan cloud. **Prasyarat:**
[Apakah Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(pelajaran 3.16) dan
[Integrasikan MCP dengan ejen Foundry](../mcp-foundry-agent-integration/README.md)
(pelajaran 5.13).

> [!WARNING]
> **Memerlukan Azure (sumber berbayar).** Anda memerlukan langganan Azure, projek
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> dengan toolbox dan model yang telah digunakan. Sumber ini mungkin dikenakan kos
> selagi ia wujud. Langkau pelajaran ini jika anda mengikuti laluan pemula
> percuma; tiada apa-apa dalam kursus seterusnya bergantung padanya. Apabila selesai, ikuti
> [Bersihkan sumber selepas selesai](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Perhatian tentang titik akhir dihoskan:** Sasaran itu terpakai pada kod setempat dan
alat kursus ini, bukan perkhidmatan dihoskan Microsoft. Pelajaran ini tidak mengesahkan semakan MCP yang digunakan oleh titik akhir Foundry Toolbox
yang dihoskan, dan kursus ini belum
menguji titik akhir itu dengan `2026-07-28`. Sampel di sini memanggil toolbox
melalui pustaka ejen Microsoft, jadi ia tidak mencetak versi protokol.
Sebelum anda bergantung pada sebarang `2026-07-28` tingkah laku, semak
[dokumentasi Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
dan jalankan
[skrip senarai pelajaran 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
yang mencetak versi yang dirundingkan oleh toolbox anda. Jejak kemajuan dalam
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Perkara yang akan dipelajari

Pada akhir pelajaran ini, anda akan dapat:

- Jalankan ejen dihoskan dalam Python atau .NET yang mendapatkan alatnya daripada
  toolbox.
- Tunjukkan bahawa `require_approval=always` tidak menghentikan panggilan alat dengan sendirinya, dan
  tambahkan semakan kelulusan pada pihak pemanggil yang meminta persetujuan pengguna terlebih dahulu.
- Tetapkan satu versi toolbox untuk ejen, dan terangkan cara promosi berfungsi.
- Terangkan masa untuk menghidupkan carian alat bagi toolbox yang besar.
- Terangkan cara toolbox mengesahkan identiti kepada alat hiliran bagi pihak pengguna.

## Toolkit, Toolbox dan bridge ialah perkara yang berbeza

**Foundry Toolkit** ialah sambungan VS Code yang boleh menjana kod permulaan untuk
toolbox. **Foundry Toolbox** ialah titik akhir MCP terurus yang digunakan dalam pelajaran ini. Ciri
**MCP bridge** dalam [pelajaran 5.13](../mcp-foundry-agent-integration/README.md) ialah
corak kursus yang kod anda sendiri gunakan untuk menghantar alat MCP kepada ejen. Lihat
[jadual perbandingan](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
dan entri glosari untuk
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) dan
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## Cara sampel ini berfungsi

Setiap sampel mempunyai dua program:

- Ejen **dihoskan** yang menyediakan protokol Responses pada
  `http://localhost:8088`. Ia bersambung ke toolbox anda melalui MCP dengan token Microsoft Entra dan membenarkan model memilih alat.
  token Microsoft Entra dan membenarkan model memilih alat.
- Pemanggil **kecil** yang menghantar soalan kepada ejen. Apabila ejen mahu
  menjalankan alat yang memerlukan kelulusan, pemanggil memaparkan nama alat dan
  argumen lalu meminta persetujuan anda `y/N` sebelum apa-apa dijalankan.

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*Penerangan teks:* anda bertanya soalan kepada pemanggil, dan pemanggil menghantarnya kepada
ejen dihoskan. Ejen menyenaraikan alat dalam toolbox. Apabila model memilih alat yang memerlukan kelulusan, ejen memulangkan permintaan kelulusan dan bukannya
memanggilnya. Pemanggil memaparkan nama alat dan argumen, lalu meminta
persetujuan anda. `y`.
Ia menghantar jawapan anda kembali dalam perbualan yang sama. Ejen memanggil alat
hanya jika anda meluluskannya; jika tidak, ejen menjawab tanpa alat itu.

| Bahasa | Ejen dihoskan | Pemanggil | Semakan kelulusan |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Langkah persediaan dan pelaksanaan terdapat dalam [README Python](python/README.md) dan
[README .NET](dotnet/README.md).

## Kelulusan ialah tanggungjawab kod anda

Dalam toolbox, anda boleh menandakan alat sebagai `require_approval=always`
([Konfigurasikan require_approval pada alat](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Tetapan itu ialah **metadata**. Titik akhir MCP toolbox **tidak menyekat**
`tools/call` alat itu, jadi ejen masih boleh memanggilnya tanpa sesiapa diminta. Ayat dalam gesaan sistem seperti “sentiasa minta dahulu” juga tidak
menguatkuasakan apa-apa. Kod yang menjalankan ejen perlu berhenti seketika, meminta
pengguna, dan menyambung semula hanya selepas mendapat jawapan ya. Lihat
Penguatkuasaan kelulusan alat
[Penguatkuasaan kelulusan alat](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Rangka kerja ejen membantu, tetapi bukan itulah semakannya:

- Dalam Python, `FoundryToolbox` membaca `require_approval` metadata
  alat itu apabila anda tidak menetapkan `approval_mode`, lalu menukar panggilan kepada alat itu menjadi
  `mcp_approval_request`.
- Dalam .NET, `AddFoundryToolboxes` membalut `always` alat supaya alat tersebut menghasilkan permintaan
  kelulusan dan bukannya berjalan.

Kedua-duanya hanya **mencipta** permintaan itu. Seseorang masih perlu memaparkannya kepada orang lain
dan menghantar jawapan kembali. Dalam sampel ini, pemanggil melakukannya dan keputusan
dibuat oleh satu fungsi kecil yang boleh anda uji:

- Ia meluluskan hanya apabila anda menaip `y` atau `yes`.
- Ia **menolak** apa-apa yang lain, termasuk baris kosong.
- Ia **menolak** apabila tiada sesiapa untuk ditanya (contohnya, input disalurkan melalui paip atau
  program berjalan dalam CI).
- Ia **menolak** permintaan yang tidak diterimanya, atau permintaan yang tiada nama alat atau mempunyai
  argumen yang bukan objek JSON.
- Ia menghantar jawapan sebagai `mcp_approval_response` dengan
  `approval_request_id`yang sepadan, dalam perbualan yang sama (`previous_response_id`).

Python (`approval.py`, dipendekkan; versi penuh turut mencetak sebab penolakan):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) mengikut peraturan yang sama dalam `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Jangan matikan penyimpanan respons.** Ejen dihoskan menyimpan setiap permintaan kelulusan yang belum selesai supaya ia dapat memadankan jawapan anda dengannya. Jika pemanggil menghantar
> permintaan itu, hos Python tidak menyimpan keadaan tersebut dan jawapan anda
> `"store": false`tidak dapat dipadankan. Sampel tidak pernah menetapkan
> `mcp_approval_response` nya. `store`.

Learn mengesyorkan penggunaan `require_approval: never` melainkan masa jalan anda boleh berhenti seketika,
mengumpulkan jawapan dan menyambung semula. Sampel ini boleh berbuat demikian, sebab itulah ia mengekalkan
`always`nya. Bandingkan hal ini dengan bahan kelulusan lain dalam kursus:

- Panduan kelulusan dalam [Tambahkan LLM pada klien anda](../../03-GettingStarted/03-llm-client/README.md).
- Kelulusan bertip-`yes` dalam [pelajaran 5.13](../mcp-foundry-agent-integration/README.md).
- [Kelulusan ialah tanggungjawab ejen anda](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  dalam pelajaran 3.16.
- Modul [keselamatan](../../02-Security/README.md).

## Tetapkan versi toolbox

Setiap perubahan pada toolbox menghasilkan versi baharu yang tidak boleh diubah **versi**
([Urus versi toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Versi pertama menjadi versi `default_version`toolbox. Versi kemudian tidak
sampai kepada ejen sehingga anda
[mempromosikan satu versi sebagai lalai](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Toolbox mempunyai dua titik akhir
([Dapatkan titik akhir MCP toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Peranan | Titik akhir | Tingkah laku |
| --- | --- | --- |
| Pengguna | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Sentiasa menyediakan versi semasa `default_version` |
| Pembangun | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Menyediakan versi itu sahaja |

Pilih yang sesuai
([Pilih titik akhir toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Ikuti versi lalai** (titik akhir pengguna). Mempromosikan versi baharu mengubah
  alat ejen anda tanpa penggunaan semula. Kedua-dua sampel berbuat demikian secara lalai.
- **Tetapkan versi tertentu** (titik akhir pembangun). Ejen anda mengekalkan alat yang sama
  sehingga anda mengubah konfigurasinya. Gunakannya untuk menguji versi sebelum anda
  mempromosikannya, atau melancarkan perubahan satu ejen demi satu.

Dalam sampel Python, tetapkan versi dengan menetapkan `TOOLBOX_ENDPOINT` kepada
titik akhir pembangun; tetapan ini diutamakan berbanding `TOOLBOX_NAME`. Sampel .NET
menggunakan `AddFoundryToolboxes` dengan nama toolbox, yang bersambung ke titik akhir pengguna
dan mengikuti versi lalai.

## Cari alat dalam toolbox yang besar

Apabila toolbox mengandungi banyak alat, menghantar semua penerangannya kepada model
membazirkan konteks dan meningkatkan kemungkinan pilihan yang salah.
[Carian alat](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
menyelesaikan masalah ini. Tambahkan `{"type": "toolbox_search"}` pada toolbox, atau pilih **Carian
alat** dalam Foundry Toolkit. Kemudian `tools/list` menyembunyikan alat toolbox dan
sebaliknya memulangkan dua alat pembantu
([Cara carian alat berfungsi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` menerima pertanyaan bahasa semula jadi `query` serta `limit`
  (lalai 5, maksimum 10) pilihan dan memulangkan takrif alat yang paling sepadan,
  disusun mengikut pemeringkatan BM25.
- `call_tool` menjalankan alat yang ditemui mengikut nama.

Learn mencadangkan carian alat apabila toolbox mempunyai lebih daripada 10–15 alat. Untuk memudahkan pencarian alat penting, tetapkan
atau `pin` pada `additional_search_text` alat
([Perhalus penemuan alat](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Kelulusan masih terpakai: semakan pemanggil melihat nama alat **sebenar** dan
argumen dalam permintaan kelulusan, jadi baca dengan teliti sebelum anda meluluskan
`call_tool` permintaan. Sampel tidak memerlukan perubahan kod untuk menggunakan carian alat.

## Log masuk bagi pihak pengguna

Ejen anda sentiasa log masuk ke toolbox menggunakan identiti Entra sendiri (kelayakan
pembangun anda apabila anda menjalankannya secara setempat). Sesetengah alat hiliran juga perlu
mengetahui **pengguna yang** membuat permintaan, contohnya untuk membaca mel atau
fail pengguna itu sahaja. Anda mengkonfigurasikannya dalam **sambungan projek**, alat tersebut
bukan dalam kod ejen ([Konfigurasikan pendelegasian pengguna Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Pilih jenis pengesahan untuk sambungan
([Pilih jenis pengesahan](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Jenis pengesahan | Pihak yang bertindak | Nota |
| --- | --- | --- |
| `UserEntraToken` | Identiti Foundry atau ejen, bagi pihak pengguna | Menggunakan konteks pengguna daripada permintaan ejen yang masuk |
| `AgentOnBehalfOfUser` (**Pratonton**) | Identiti ejen, bagi pihak pengguna | Memerlukan skema titik akhir `AgentBlueprint` nya |
| `OAuth2` | Pengguna log masuk ke alat semasa perbualan | Pengguna melengkapkan persetujuan OAuth yang berasingan |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*Penerangan teks:* pengguna log masuk ke aplikasi klien, yang menghantar permintaan
kepada ejen dihoskan. Ejen memanggil toolbox dengan tokennya sendiri dan ID panggilan permintaan itu. Toolbox mencari sambungan alat, mendapatkan token
yang didelegasikan untuk pengguna itu, lalu memanggil alat hiliran. Alat itu memulangkan
data yang boleh dilihat oleh pengguna itu sahaja.
data yang boleh dilihat oleh pengguna itu sahaja.

Ingat peraturan ini:

- Integrasi ejen dihoskan menghantar ID panggilan permintaan kepada toolbox untuk
  anda (pengepala `x-agent-foundry-call-id` itu). Jangan sekali-kali mengekodkannya secara terus atau menggunakannya semula
  daripada permintaan lain.
- [Alat OpenAPI tidak menyokong laluan terus identiti OAuth](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  walaupun dalam toolbox. Gunakan pengesahan tanpa nama, berasaskan kunci atau identiti terurus
  untuknya.
- Uji dengan dua pengguna yang berbeza dan pastikan setiap pengguna hanya melihat datanya sendiri.
  Jangan log token atau pautan persetujuan.

Untuk memahami konsep ini, lihat
[Pilihan pendelegasian pengguna](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
dan
[Sambungkan ejen kepada toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Ciri pratonton

Ciri toolbox ini berada dalam **Pratonton**. Ciri ini mungkin berubah dan mungkin tidak
tersedia di setiap rantau:

- **Kemahiran** (**Pratonton**):
  [Kemahiran](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Penyambung terurus** (**Pratonton**): pelayan MCP terurus yang dikuasakan oleh
  [ruang nama penyambung](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Tugas jangka panjang** (**Pratonton**):
  [Operasi jangka panjang](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn memautkan ciri ini kepada spesifikasi MCP `2025-11-25`. Kursus ini
  belum mengujinya terhadap `2026-07-28`; lihat
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** pengesahan (**Pratonton**): lihat
  [Log masuk bagi pihak pengguna](#sign-in-on-the-users-behalf).

Sampel tidak bergantung pada sebarang ciri Pratonton.

## Jalankan sampel

1. Cipta atau gunakan semula toolbox yang mempunyai sekurang-kurangnya satu alat. Untuk melihat semakan kelulusan
   berfungsi, tandakan satu alat `require_approval=always`. Ikuti
   [Dapatkan titik akhir toolbox](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   dalam pelajaran 3.16.
2. Ikuti [README Python](python/README.md) atau
   [README .NET](dotnet/README.md) untuk menyediakan `.env`, mulakan ejen dan jalankan
   pemanggil.
3. Ajukan soalan yang memerlukan alat kelulusan. Jawab `n` dahulu dan sahkan bahawa
   alat itu tidak berjalan. Kemudian tanya sekali lagi dan jawab `y`.
4. Jalankan ujian luar talian. Ujian ini menyemak peraturan kelulusan tanpa Azure.

## Bahasa lain

Microsoft mengekalkan integrasi toolbox untuk **Python dan .NET** sahaja, jadi ini
pelajaran tidak menyertakan sampel TypeScript, Java atau Rust. Bahasa lain
memerlukan klien MCP Streamable HTTP biasa, log masuk Entra tersendiri untuk
`https://ai.azure.com/.default`, dan pelaksanaan sendiri bagi ejen terhos
kontrak masa jalan
([Gunakan toolbox dengan ejen terhos](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Sampel untuk bahasa lain dirancang. Sampel tersebut menunggu ujian terhadap
spesifikasi MCP `2026-07-28`; jejaki kemajuan di
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Bersihkan selepas selesai

Padamkan perkara yang anda cipta supaya anda tidak terus membayarnya. Gunakan
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 atau lebih baharu dengan `microsoft.foundry` sambungan):

1. Hentikan ejen setempat (Ctrl+C) dan padamkan `.env`
   fail. Jika anda menjalankan hos Python, anda juga boleh memadam folder keadaan setempatnya
   (`~/.agentserver/state_stores`, atau folder dalam `AGENTSERVER_STATE_ROOT`).
2. Padamkan toolbox. Titik akhirnya akan berhenti berfungsi selepas itu:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Jika toolbox diisytiharkan dalam `azure.yaml`, `azd deploy --all`
   menciptanya semula; keluarkannya daripada `azure.yaml` juga.
3. Padamkan sebarang sambungan yang anda cipta khusus untuk pelajaran ini:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Jika `azd` mencipta projek Foundry untuk pelajaran ini, jalankan `azd down` daripada
   folder itu. Tindakan ini memadam kumpulan sumber projek secara kekal dan
   semua yang terkandung di dalamnya, jadi jangan jalankannya pada projek kongsi. Jika anda memilih
   projek **sedia ada** , `azd down` mengekalkan projek, kumpulan sumbernya
   dan sebarang ejen terhos yang anda gunakan; padamkan yang tidak lagi diperlukan
   secara berasingan (contohnya, dalam portal Foundry).
5. Jika anda mencipta kumpulan sumber khusus untuk pelajaran ini, anda boleh memadamkannya dalam
   portal Azure sebagai ganti.

Lihat [Bersihkan sumber](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Penyelesaian masalah

| Gejala | Perkara yang perlu diperiksa |
| --- | --- |
| Ejen keluar dengan ralat tetapan yang tiada | Salin `.env.example` ke `.env` dan isi setiap nilai. |
| HTTP 401 atau 403 daripada toolbox | Log masuk semula dengan `az login`, dan semak peranan anda pada projek. Lihat [Sahkan ejen kepada toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Ejen bermula tetapi tiada alat | Semak `TOOLBOX_NAME` dan pastikan versi lalai mempunyai alat. Lihat [Selesaikan masalah sambungan](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Tiada gesaan kelulusan dipaparkan | Alat itu tidak ditandakan `require_approval=always` dalam versi yang digunakan oleh ejen anda. Semak versi itu atau tetapkan versi khusus. |
| Jawapan kelulusan ditolak | Pemanggil menghantar jawapan dalam perbualan baharu, atau storan dimatikan. Hantarkannya dengan `previous_response_id` dan jangan tetapkan `store` kepada `false`. |
| Pemanggil menolak tanpa bertanya | Input tidak interaktif ((disalurkan melalui paip atau CI)). Jalankan pemanggil dalam terminal. |
| Perkara lain | Lihat [penyelesaian masalah pelajaran 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) dan [Selesaikan masalah](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Jangan sekali-kali sertakan token dalam permintaan sokongan. |

## Semak pemahaman anda

1. Sesuatu alat ditandakan `require_approval=always`. Apakah yang menghalang panggilan yang belum diluluskan?
   *Kod anda: pemanggil bertanya kepada pengguna dan hanya jawapan ya yang jelas akan meluluskannya.
   Titik akhir toolbox tidak menyekat panggilan.*
2. Pemanggil anda berjalan dalam CI tanpa terminal. Apakah yang patut dilakukan oleh semakan kelulusan?
   *Tolak panggilan.*
3. Anda mencipta versi 3 toolbox, tetapi ejen masih menggunakan versi 2. Mengapa?
   *Versi 3 belum dijadikan versi lalai. Jadikannya versi lalai atau tetapkan ejen kepada
   titik akhir pembangun versi 3.*
4. Bilakah carian alat patut dihidupkan? *Apabila toolbox mempunyai banyak alat (Learn
   mencadangkan lebih daripada 10–15).*

## Ringkasan dan langkah seterusnya

Anda menjalankan ejen terhos yang mendapatkan alatnya daripada toolbox Foundry, dan anda
menambahkan semakan kelulusan dalam kod anda sendiri kerana toolbox tidak menguatkuasakan
`require_approval`. Anda juga melihat cara menetapkan versi khusus, mencari dalam toolbox besar,
dan log masuk bagi pihak pengguna. Ingat untuk [membersihkan](#clean-up-when-you-finish),
kemudian kembali ke [gambaran keseluruhan Topik Lanjutan](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->