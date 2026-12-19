# Membangun agen ter-host dengan Foundry Toolbox

**Opsional – cloud diperlukan.** Pelajaran ini berada di luar jalur pemula gratis.

**Tahap 5 · Lanjutan · Opsional.** **Perkiraan waktu:** 60–90 menit,
tidak termasuk penyediaan cloud. **Prasyarat:**
[Apa itu Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(pelajaran 3.16) dan
[Mengintegrasikan MCP dengan agen Foundry](../mcp-foundry-agent-integration/README.md)
(pelajaran 5.13).

> [!WARNING]
> **Memerlukan sumber daya (berbayar Azure).** Anda memerlukan langganan Azure, proyek
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> dengan toolbox, dan model yang telah di-deploy. Sumber daya ini dapat menimbulkan biaya
> selama tersedia. Lewati pelajaran ini jika Anda mengikuti jalur pemula
> gratis; tidak ada bagian kursus berikutnya yang bergantung padanya. Setelah selesai, ikuti
> [Bersihkan setelah selesai](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Pelajaran ini mengacu pada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Catatan tentang endpoint ter-host:** Target tersebut berlaku untuk kode lokal dan
peralatan kursus ini, bukan untuk layanan ter-host Microsoft. Pelajaran ini tidak memastikan revisi MCP mana yang digunakan endpoint Foundry Toolbox ter-host, dan kursus ini belum
menguji endpoint tersebut terhadap
versi `2026-07-28`. Contoh di sini memanggil toolbox
melalui pustaka agen Microsoft, sehingga tidak mencetak versi protokol.
Sebelum mengandalkan perilaku `2026-07-28` apa pun, periksa
[dokumentasi Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
dan jalankan skrip daftar
[pelajaran 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
yang mencetak versi yang dinegosiasikan toolbox Anda. Lacak progres di
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Yang akan Anda pelajari

Di akhir pelajaran ini, Anda akan dapat:

- Menjalankan agen ter-host dengan Python atau .NET yang mendapatkan alatnya dari
  toolbox Foundry.
- Menunjukkan bahwa `require_approval=always` tidak dengan sendirinya menghentikan pemanggilan alat, dan
  menambahkan pemeriksaan persetujuan di sisi pemanggil yang bertanya kepada pengguna terlebih dahulu.
- Menetapkan satu versi toolbox untuk agen, dan menjelaskan cara kerja promosi.
- Menjelaskan kapan pencarian alat perlu diaktifkan untuk toolbox yang besar.
- Menjelaskan cara toolbox masuk ke alat hilir atas nama pengguna.

## Toolkit, Toolbox, dan bridge adalah hal yang berbeda

**Foundry Toolkit** adalah ekstensi VS Code yang dapat membuat kode awal untuk sebuah
toolbox. **Foundry Toolbox** adalah endpoint MCP terkelola yang digunakan pelajaran ini. Adapun
**MCP bridge** di [pelajaran 5.13](../mcp-foundry-agent-integration/README.md) merupakan
pola kursus yang memungkinkan kode Anda sendiri meneruskan alat MCP ke agen. Lihat
[tabel perbandingan](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
dan entri glosarium untuk
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) dan
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## Cara kerja contoh

Setiap contoh memiliki dua program:

- Sebuah **agen ter-host** yang menyajikan protokol Responses di
  `http://localhost:8088`. Agen ini terhubung ke toolbox Anda melalui MCP dengan token Microsoft Entra dan membiarkan model memilih alat.
  Token Microsoft Entra dan membiarkan model memilih alat.
- Sebuah **pemanggil** kecil yang mengirim pertanyaan ke agen. Ketika agen ingin
  menjalankan alat yang memerlukan persetujuan, pemanggil menampilkan nama alat dan
  argumen, lalu meminta persetujuan Anda `y/N` sebelum apa pun dijalankan.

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

*Deskripsi teks:* Anda mengajukan pertanyaan kepada pemanggil, lalu pemanggil mengirimkannya ke
agen ter-host. Agen mencantumkan alat-alat toolbox. Ketika model memilih alat yang
memerlukan persetujuan, agen mengembalikan permintaan persetujuan alih-alih
memanggilnya. Pemanggil menampilkan nama alat dan argumen, lalu meminta `y`.
Pemanggil mengirimkan jawaban Anda kembali dalam percakapan yang sama. Agen memanggil alat
hanya jika Anda menyetujuinya; jika tidak, agen menjawab tanpa alat tersebut.

| Bahasa | Agen ter-host | Pemanggil | Pemeriksaan persetujuan |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Langkah penyiapan dan menjalankan tersedia di [README Python](python/README.md) dan
[README .NET](dotnet/README.md).

## Persetujuan adalah tugas kode Anda

Di dalam toolbox, Anda dapat menandai sebuah alat `require_approval=always`
([sebagai require_approval Konfigurasi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Pengaturan itu adalah **metadata**. Endpoint MCP toolbox **tidak memblokir**
`tools/call` pemanggilan alat tersebut, sehingga agen tetap dapat memanggilnya tanpa meminta persetujuan siapa pun. Kalimat dalam prompt sistem seperti "selalu minta persetujuan terlebih dahulu" juga tidak
menegakkan apa pun. Kode yang menjalankan agen harus menjeda proses, meminta
persetujuan pengguna, dan melanjutkan hanya setelah mendapat jawaban ya. Lihat
Terapkan persetujuan alat
[Kerangka kerja agen membantu, tetapi bukan merupakan pemeriksaan itu sendiri:](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Di Python,

- membaca `FoundryToolbox` metadata alat `require_approval` jika Anda tidak menetapkan
  , lalu mengubah pemanggilan alat tersebut menjadi `approval_mode`permintaan persetujuan.
  `mcp_approval_request`.
- Di .NET, `AddFoundryToolboxes` membungkus `always` alat sehingga menghasilkan
  permintaan persetujuan alih-alih menjalankannya.

Keduanya hanya **membuat** permintaan. Tetap diperlukan pihak yang menampilkannya kepada seseorang
dan mengirimkan jawabannya. Dalam contoh ini, pemanggil yang melakukannya, dan keputusan
dibuat oleh satu fungsi kecil yang dapat Anda uji:

- Fungsi ini menyetujui hanya jika Anda mengetik `y` atau `yes`.
- Fungsi ini **menolak** apa pun selain itu, termasuk baris kosong.
- Fungsi ini **menolak** jika tidak ada orang yang dapat dimintai persetujuan (misalnya, input dialirkan melalui pipe atau
  program berjalan di CI).
- Fungsi ini **menolak** permintaan yang tidak diterimanya, atau permintaan dengan nama alat yang hilang atau
  argumen yang bukan objek JSON.
- Fungsi ini mengirimkan jawaban sebagai `mcp_approval_response` dengan
  `approval_request_id`yang cocok, dalam percakapan yang sama (`previous_response_id`).

Python (`approval.py`, versi ringkas; versi lengkap juga mencetak alasan penolakannya):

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

.NET (`ApprovalGate.cs`) mengikuti aturan yang sama dalam `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Jangan nonaktifkan penyimpanan respons.** Agen ter-host menyimpan setiap permintaan
> persetujuan yang tertunda agar dapat mencocokkan jawaban Anda dengannya. Jika pemanggil mengirimkan
> `"store": false`, host Python tidak menyimpan status tersebut, dan
> `mcp_approval_response` tidak dapat dicocokkan. Contoh-contoh ini tidak pernah menetapkan `store`.

Learn menyarankan penggunaan `require_approval: never` kecuali jika runtime Anda dapat menjeda proses,
mengumpulkan jawaban, lalu melanjutkan. Contoh-contoh ini dapat melakukannya, sehingga tetap menggunakan
`always`. Bandingkan ini dengan materi persetujuan lain di kursus:

- Panduan persetujuan dalam [Menambahkan LLM ke klien Anda](../../03-GettingStarted/03-llm-client/README.md).
- persetujuan bertipe di`yes` pelajaran 5.13 [Persetujuan adalah tugas agen Anda](../mcp-foundry-agent-integration/README.md).
- [di pelajaran 3.16.](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  Modul
- keamanan [Tetapkan versi toolbox](../../02-Security/README.md).

## Setiap perubahan pada toolbox membuat versi baru yang tidak dapat diubah

versi **Kelola versi toolbox**
([Versi pertama menjadi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
versi default toolbox. Versi berikutnya tidak `default_version`tersedia bagi agen sampai Anda
menjadikannya sebagai default
[Toolbox memiliki dua endpoint](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Dapatkan endpoint MCP toolbox
([Peran](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Endpoint | Perilaku | Konsumen |
| --- | --- | --- |
| Selalu menyajikan versi terkini | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Pengembang `default_version` |
| Menyajikan versi tersebut saja | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Pilih yang sesuai |

Pilih endpoint toolbox
([Ikuti default](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **endpoint konsumen** (. Mempromosikan versi baru akan mengubah)alat agen Anda tanpa perlu men-deploy ulang. Secara default, kedua contoh melakukan hal ini.
  Tetapkan versi tertentu
- **endpoint pengembang** (. Agen Anda mempertahankan alat yang sama)sampai Anda mengubah konfigurasinya. Gunakan ini untuk menguji versi sebelum
  mempromosikannya, atau meluncurkan perubahan satu agen setiap kalinya.
  Dalam contoh Python, tetapkan versi dengan mengatur

ke `TOOLBOX_ENDPOINT` endpoint pengembang; pengaturan ini lebih diutamakan daripada
. Contoh .NET `TOOLBOX_NAME`menggunakan
dengan nama toolbox, yang terhubung ke endpoint konsumen `AddFoundryToolboxes` dan mengikuti versi default.
Menemukan alat dalam toolbox besar

## Jika toolbox memiliki banyak alat, mengirimkan semua deskripsinya ke model

membuang-buang konteks dan meningkatkan kemungkinan model membuat pilihan yang salah.
Pencarian alat
[mengatasi hal ini. Tambahkan](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
ke toolbox, atau pilih `{"type": "toolbox_search"}` Pencarian **alat
di Foundry Toolkit. Kemudian** fitur ini menyembunyikan alat-alat toolbox dan `tools/list` mengembalikan dua alat bantu
Cara kerja pencarian alat
([menerima kueri bahasa alami](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` dan `query` opsional `limit`
  (default 5, maksimum 10) lalu mengembalikan definisi alat yang paling sesuai,
  diurutkan menggunakan BM25.
- `call_tool` menjalankan alat yang ditemukan berdasarkan nama.

Learn menyarankan pencarian alat jika toolbox memiliki lebih dari 10–15 alat. Agar
alat penting mudah ditemukan, tetapkan `pin` atau `additional_search_text` pada sebuah alat
([Sesuaikan penemuan alat](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Persetujuan tetap berlaku: pemeriksaan pemanggil melihat nama alat yang **sebenarnya** dan
argumen dalam permintaan persetujuan, jadi bacalah dengan saksama sebelum menyetujui
`call_tool` permintaan. Contoh-contoh ini tidak memerlukan perubahan kode untuk menggunakan pencarian alat.

## Masuk atas nama pengguna

Agen Anda selalu masuk ke toolbox dengan identitas Entra-nya sendiri (kredensial
pengembang Anda saat menjalankan secara lokal). Beberapa alat hilir juga perlu
mengetahui **pengguna mana** yang mengajukan permintaan, misalnya agar hanya dapat membaca email atau
file milik pengguna tersebut. Anda mengaturnya pada **koneksi proyek**, alat, bukan di dalam
kode agen ([Konfigurasikan delegasi pengguna Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Pilih jenis autentikasi untuk koneksi
([Pilih jenis autentikasi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Jenis autentikasi | Pihak yang bertindak | Catatan |
| --- | --- | --- |
| `UserEntraToken` | Foundry atau identitas agen, atas nama pengguna | Menggunakan konteks pengguna dari permintaan agen yang masuk |
| `AgentOnBehalfOfUser` (**Pratinjau**) | Identitas agen, atas nama pengguna | Memerlukan skema endpoint `AgentBlueprint` skema |
| `OAuth2` | Pengguna masuk ke alat selama percakapan | Pengguna menyelesaikan persetujuan OAuth terpisah |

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

*Deskripsi teks:* pengguna masuk ke aplikasi klien, yang mengirimkan permintaan
ke agen ter-host. Agen memanggil toolbox menggunakan tokennya sendiri dan
ID panggilan dari permintaan. Toolbox mencari koneksi alat, memperoleh
token yang didelegasikan untuk pengguna tersebut, lalu memanggil alat hilir. Alat itu hanya mengembalikan
data yang boleh dilihat pengguna tersebut.

Ingat aturan berikut:

- Integrasi agen ter-host meneruskan ID panggilan dari permintaan ke toolbox untuk
  Anda (header `x-agent-foundry-call-id` tersebut). Jangan pernah menuliskannya langsung dalam kode atau menggunakan ulang ID
  dari permintaan lain.
- [Alat OpenAPI tidak mendukung penerusan identitas OAuth](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  bahkan di dalam toolbox. Gunakan autentikasi anonim, berbasis kunci, atau identitas terkelola
  untuk alat tersebut.
- Uji dengan dua pengguna yang berbeda dan pastikan masing-masing hanya melihat datanya sendiri.
  Jangan mencatat token atau tautan persetujuan.

Untuk memahami konsepnya, lihat
[Opsi delegasi pengguna](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
dan
[Hubungkan agen ke toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Fitur pratinjau

Fitur toolbox ini berstatus **Pratinjau**. Fitur-fitur ini dapat berubah dan mungkin tidak
tersedia di setiap wilayah:

- **Keterampilan** (**Pratinjau**):
  [Keterampilan](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Konektor terkelola** (**Pratinjau**): server MCP terkelola yang didukung oleh
  [namespace konektor](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Tugas berdurasi panjang** (**Pratinjau**):
  [Operasi berdurasi panjang](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn menghubungkan fitur ini dengan spesifikasi MCP `2025-11-25`. Kursus ini
  belum mengujinya terhadap `2026-07-28`; lihat
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** autentikasi (**Pratinjau**): lihat
  [Masuk atas nama pengguna](#sign-in-on-the-users-behalf).

Sampel tidak bergantung pada fitur Pratinjau apa pun.

## Jalankan sampel

1. Buat atau gunakan kembali toolbox yang memiliki setidaknya satu alat. Untuk melihat pemeriksaan persetujuan
   berfungsi, tandai satu alat `require_approval=always`. Ikuti
   [Dapatkan endpoint toolbox](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   di pelajaran 3.16.
2. Ikuti [README Python](python/README.md) atau
   [README .NET](dotnet/README.md) untuk menyiapkan `.env`, mulai agen dan jalankan
   pemanggil.
3. Ajukan pertanyaan yang memerlukan alat persetujuan. Jawab `n` terlebih dahulu dan pastikan
   alat tersebut tidak berjalan. Lalu ajukan pertanyaan lagi dan jawab `y`.
4. Jalankan pengujian luring. Pengujian ini memeriksa aturan persetujuan tanpa Azure.

## Bahasa lain

Microsoft memelihara integrasi toolbox untuk **Python dan .NET** saja, jadi
pelajaran ini tidak menyertakan sampel TypeScript, Java, atau Rust. Bahasa lain
memerlukan klien MCP Streamable HTTP biasa, proses masuk Entra sendiri untuk
`https://ai.azure.com/.default`, dan implementasi sendiri atas kontrak runtime
agen yang di-host
([Gunakan toolbox dengan agen yang di-host](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Sampel untuk bahasa lain sedang direncanakan. Sampel tersebut menunggu pengujian terhadap
spesifikasi MCP `2026-07-28`; pantau perkembangannya di
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Bersihkan setelah selesai

Hapus semua yang Anda buat agar tidak terus dikenai biaya. Gunakan
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` versi 1.25 atau yang lebih baru dengan `microsoft.foundry` ekstensi):

1. Hentikan agen lokal (Ctrl+C) dan hapus berkas `.env`
   Anda. Jika menjalankan host Python, Anda juga dapat menghapus folder status lokalnya
   (`~/.agentserver/state_stores`, atau folder di `AGENTSERVER_STATE_ROOT`).
2. Hapus toolbox. Endpoint-nya tidak akan berfungsi lagi setelah itu:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Jika toolbox dideklarasikan di `azure.yaml`, `azd deploy --all`
   akan membuatnya lagi; hapus dari `azure.yaml` juga.
3. Hapus koneksi apa pun yang dibuat khusus untuk pelajaran ini:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Jika `azd` membuat proyek Foundry untuk pelajaran ini, jalankan `azd down` dari
   folder tersebut. Tindakan ini akan menghapus grup sumber daya proyek secara permanen beserta
   semua yang ada di dalamnya, jadi jangan jalankan pada proyek bersama. Jika Anda memilih
   proyek yang **sudah ada** , `azd down` akan membiarkan proyek dan grup sumber dayanya
   serta agen apa pun yang di-host yang Anda terapkan tetap ada; hapus sendiri yang tidak lagi diperlukan
   secara terpisah (misalnya, di portal Foundry).
5. Jika Anda membuat grup sumber daya khusus untuk pelajaran ini, Anda dapat menghapusnya di
   portal Azure sebagai gantinya.

Lihat [Bersihkan sumber daya](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Pemecahan masalah

| Gejala | Hal yang perlu diperiksa |
| --- | --- |
| Agen keluar dengan kesalahan pengaturan yang hilang | Salin `.env.example` ke `.env` dan isi setiap nilai. |
| HTTP 401 atau 403 dari toolbox | Masuk lagi dengan `az login`, lalu periksa peran Anda di proyek. Lihat [Autentikasi agen ke toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Agen dimulai tetapi tidak memiliki alat | Periksa `TOOLBOX_NAME` dan pastikan versi default memiliki alat. Lihat [Pecahkan masalah koneksi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Tidak ada permintaan persetujuan yang muncul | Alat tidak ditandai `require_approval=always` dalam versi yang digunakan agen Anda. Periksa versinya, atau tetapkan versi tertentu. |
| Jawaban persetujuan ditolak | Pemanggil mengirim jawaban dalam percakapan baru, atau penyimpanan tidak aktif. Kirim jawaban dengan `previous_response_id` dan jangan atur `store` menjadi `false`. |
| Pemanggil menolak tanpa meminta persetujuan | Input tidak interaktif (dialihkan melalui pipe atau CI). Jalankan pemanggil di terminal. |
| Masalah lainnya | Lihat [pemecahan masalah pelajaran 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) dan [Pecahkan masalah](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Jangan pernah menyertakan token dalam permintaan dukungan. |

## Uji pemahaman Anda

1. Sebuah alat ditandai `require_approval=always`. Apa yang mencegah pemanggilan tanpa persetujuan?
   *Kode Anda: pemanggil meminta persetujuan pengguna dan hanya jawaban ya yang eksplisit yang menyetujuinya.
   Endpoint toolbox tidak memblokir pemanggilan.*
2. Pemanggil Anda berjalan di CI tanpa terminal. Apa yang harus dilakukan pemeriksaan persetujuan?
   *Tolak pemanggilan.*
3. Anda membuat versi 3 toolbox, tetapi agen masih menggunakan versi 2. Mengapa?
   *Versi 3 belum dipromosikan menjadi default. Promosikan versi tersebut, atau tetapkan agen ke
   endpoint pengembang versi 3.*
4. Kapan Anda harus mengaktifkan pencarian alat? *Saat toolbox memiliki banyak alat (Learn
   menyarankan lebih dari 10–15 alat).*

## Ringkasan dan langkah berikutnya

Anda menjalankan agen yang di-host dan mendapatkan alatnya dari toolbox Foundry, lalu
menambahkan pemeriksaan persetujuan dalam kode Anda sendiri karena toolbox tidak menerapkan
`require_approval`. Anda juga telah melihat cara menetapkan versi, mencari di toolbox besar,
dan masuk atas nama pengguna. Ingatlah untuk [membersihkan](#clean-up-when-you-finish),
lalu kembali ke [Ikhtisar Topik Lanjutan](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->