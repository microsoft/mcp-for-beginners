# Aplikasi MCP

Pelajaran ini menyasarkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Lanjutan; pilihan. **Anggaran masa:** 60–120 minit, tidak termasuk
persediaan. **Prasyarat:** Bina dan uji pelayan dalam
[laluan pembelajaran teras](../README.md#your-learning-path).

**Laluan pilihan:** Terokai
[pencetusan MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md) atau
kembali ke [laluan pembelajaran](../README.md#your-learning-path).

MCP Apps membolehkan pelayan menyediakan antara muka interaktif di samping alat
hasil. Hos yang serasi boleh memaparkan antara muka itu, supaya pelajar dapat menggunakan
hasil itu tanpa membina bahagian hadapan yang berasingan.

## Gambaran Keseluruhan

Pelajaran ini memperkenalkan sambungan MCP Apps dan menunjukkan cara membina serta
mencuba aplikasi ringkas dalam hos yang serasi.

## Objektif Pembelajaran

Untuk sampel TypeScript lengkap dalam `code/typescript/my-app`, jalankan
`npm ci` diikuti dengan `npm test` daripada direktori itu. Ujian membina UI
serta menggunakan klien SDK rasmi melalui stdio untuk memanggil setiap alat dan membaca setiap
sumber. Sampel ini menggunakan SDK modular 2.4.0, sambungan MCP Apps 2.0.4,
serta protokol `2026-07-28`.

Pada akhir pelajaran ini, anda akan dapat:

- Menjelaskan apa itu Aplikasi MCP.
- Bila menggunakan Aplikasi MCP.
- Membangun dan mengintegrasi Aplikasi MCP anda sendiri.

## Aplikasi MCP - bagaimana ia berfungsi

Idea MCP Apps adalah untuk menyediakan respons yang pada asasnya merupakan komponen yang akan dipaparkan. Komponen sedemikian boleh merangkumi visual dan interaktiviti, contohnya klik butang, input pengguna dan banyak lagi. Mari kita mulakan dengan bahagian pelayan dan MCP Server kita. Untuk mencipta komponen MCP App, anda perlu mencipta tool dan juga resource aplikasi. Kedua-dua bahagian ini dihubungkan melalui resourceUri. 
Fragmen di bawah menggambarkan bahagian-bahagiannya; gunakan
[sampel lengkap](./code/typescript/README.md) untuk semua import, pendaftaran sumber
dan arahan permulaan.

Berikut adalah contoh. Mari cuba visualisasikan apa yang terlibat dan bahagian mana melakukan apa:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Visual ini menerangkan seni bina untuk membuat komponen dan logiknya.

```mermaid
flowchart LR
  subgraph Backend[Backend: Pelayan MCP]
    T["Daftar alat: registerAppTool()"]
    C["Daftar sumber komponen: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Laman Web Induk]
    H[Host aplikasi]
    IFRAME[Kontena IFrame]
    H -->|Suntik UI Aplikasi MCP| IFRAME
  end

  subgraph Frontend[Frontend: Aplikasi MCP dalam IFrame]
    UI["Antaramuka pengguna: mcp-app.html"]
    EH["Pengendali acara: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Klik mencetuskan panggilan alat pelayan| T
  T -->|Data keputusan alat| EH
  EH -->|Hantar mesej ke laman induk| H
```

Mari cuba terangkan tanggungjawab seterusnya untuk backend dan frontend masing-masing.

### Backend

Ada dua perkara yang perlu kita capai di sini:

- Mendaftar alat yang ingin kita interaksi.
- Mendefinisikan komponen.

**Mendaftar alat**

```typescript
registerAppTool(
    server,
    "get-time",
    {
      title: "Get Time",
      description: "Returns the current server time.",
      inputSchema: zod.object({}),
      _meta: { ui: { resourceUri } }, // Links this tool to its UI resource
    },
    async () => {
      const time = new Date().toISOString();
      return { content: [{ type: "text", text: time }] };
    },
  );

```

Kod di atas menerangkan tingkah laku, di mana ia mendedahkan alat yang dipanggil `get-time`. Ia tidak mengambil input tetapi akhirnya menghasilkan masa semasa. Kita boleh mentakrifkan `inputSchema` untuk alat di mana kita perlu menerima input pengguna.

**Mendaftar komponen**

Dalam fail yang sama, kita juga perlu mendaftar komponen:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Daftarkan sumber, yang mengembalikan HTML/JavaScript yang dibundel untuk UI.
registerAppResource(
  server,
  resourceUri,
  resourceUri,
  { mimeType: RESOURCE_MIME_TYPE },
  async () => {
    const html = await fs.readFile(path.join(DIST_DIR, "mcp-app.html"), "utf-8");

    return {
    contents: [
        { uri: resourceUri, mimeType: RESOURCE_MIME_TYPE, text: html },
    ],
    };
  },
);
```

Perhatikan bagaimana kita menyebut `resourceUri` untuk menghubungkan komponen dengan alatnya. Yang menarik juga adalah callback di mana kita memuatkan fail UI dan mengembalikan komponen.

### Frontend komponen

Sama seperti backend, ada dua bahagian di sini:

- Frontend yang ditulis dalam HTML tulen.
- Kod yang mengendalikan acara dan apa yang perlu dilakukan, contohnya memanggil alat atau menghantar mesej ke tetingkap induk.

**Antara muka pengguna**

Mari kita lihat antara muka pengguna.

```html
<!-- mcp-app.html -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>Get Time App</title>
  </head>
  <body>
    <p>
      <strong>Server Time:</strong> <code id="server-time">Loading...</code>
    </p>
    <button id="get-time-btn">Get Server Time</button>
    <script type="module" src="/src/mcp-app.ts"></script>
  </body>
</html>
```

**Penyambungan acara**

Bahagian terakhir adalah penyambungan acara. Itu bermakna kita mengenal pasti bahagian mana dalam UI kita memerlukan pengendali acara dan apa yang perlu dilakukan jika acara dicetuskan:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Dapatkan rujukan elemen
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Buat contoh aplikasi
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Tangani hasil alat dari pelayan. Tetapkan sebelum `app.connect()` untuk mengelakkan
// kehilangan hasil alat awal.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Sambungkan klik butang
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` membolehkan UI meminta data baru dari pelayan
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Sambung ke hos
app.connect();
```

Seperti yang anda lihat di atas, ini adalah kod biasa untuk mengaitkan elemen DOM kepada acara. Yang patut diperhatikan adalah panggilan ke `callServerTool` yang akhirnya memanggil alat di backend.

## Hos dengan dan tanpa sokongan MCP Apps

MCP Apps ialah sambungan pilihan yang stabil bernama `io.modelcontextprotocol/ui`.
Hos yang menyokongnya mengiklankan sambungan itu dalam
`io.modelcontextprotocol/clientCapabilities` pada setiap permintaan.
[gambaran keseluruhan sambungan](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
menyatakan bahawa sambungan yang tidak disertakan hendaklah dianggap tidak disokong, dan bahawa pelayan yang menawarkan
alat dengan UI dipertingkat masih harus mengembalikan kandungan teks yang bermakna untuk klien yang
tidak menyokong sambungan UI.

| Langkah | Hos yang mengiklankan `io.modelcontextprotocol/ui` | Hos tanpa sambungan |
| --- | --- | --- |
| Menyenaraikan alat | Membaca `_meta.ui.resourceUri` dan mungkin memuatkan lebih awal `ui://` sumber. | Melihat alat biasa dan tidak menggunakan metadata UI. |
| Memanggil alat | Memaparkan sumber UI, biasanya dalam iframe berkotak pasir yang menggunakan `_meta.ui.csp`, dan menyerahkan hasilnya kepadanya. | Hanya memaparkan `content`, seperti rentetan masa daripada `get-time`. |
| Tindakan susulan | Aplikasi memanggil `callServerTool()` melalui hos. | Model atau pengguna memanggil alat secara langsung. |
| Perkara yang boleh diandaikan oleh pelayan | Hanya sambungan itu telah diiklankan. Hos masih boleh memilih untuk tidak memaparkannya. | Tiada apa-apa tentang pemaparan. Hasil teks mesti dapat berdiri sendiri. |

Setiap alat dalam contoh pelajaran ini mengembalikan hasil teks, jadi ia masih berfungsi dalam
hos yang tidak dapat memaparkan antara muka. Contoh ini
[ujian pelayan](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) menggunakan klien SDK biasa
yang tidak mengiklankan sambungan UI, memanggil setiap alat dan menyemak teks
dalam setiap hasil. Sebagai amalan, jangan letakkan maklumat hanya dalam antara muka, dan
jangan anggap sokongan terhadap protokol `2026-07-28` sebagai sokongan untuk MCP Apps; semak
sambungan yang diiklankan sebagai gantinya.

## Mengendalikan input pengguna

Setakat ini, kita telah melihat komponen yang mempunyai butang yang apabila diklik memanggil alat. Mari lihat jika kita boleh tambah elemen UI seperti medan input dan lihat jika kita boleh menghantar argumen ke alat. Mari laksanakan fungsi FAQ. Begini caranya ia sepatutnya berfungsi:

- Harus ada butang dan elemen input di mana pengguna menaip kata kunci untuk mencari contohnya "Shipping". Ini harus memanggil alat pada backend yang membuat carian dalam data FAQ.
- Alat yang menyokong carian FAQ yang disebutkan.

Mari tambah sokongan yang diperlukan pada backend dahulu:

```typescript
const faq: { [key: string]: string } = {
    "shipping": "Our standard shipping time is 3-5 business days.",
    "return policy": "You can return any item within 30 days of purchase.",
    "warranty": "All products come with a 1-year warranty covering manufacturing defects.",
  }

const faqResourceUri = "ui://get-faq/mcp-faq.html";

registerAppTool(
    server,
    "get-faq",
    {
      title: "Search FAQ",
      description: "Searches the FAQ for relevant answers.",
      inputSchema: zod.object({
        query: zod.string().default("shipping"),
      }),
      _meta: { ui: { resourceUri: faqResourceUri } }, // Links this tool to its UI resource
    },
    async ({ query }) => {
      const answer: string = faq[query.toLowerCase()] || "Sorry, I don't have an answer for that.";
      return { content: [{ type: "text", text: answer }] };
    },
  );
```

Apa yang kita lihat di sini adalah bagaimana kita mengisi `inputSchema` dan memberinya skema `zod` seperti berikut:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

Dalam skema di atas kita mengisytiharkan kita mempunyai parameter input bernama `query` dan bahawa ia adalah pilihan dengan nilai lalai "shipping".

Ok, mari teruskan ke *mcp-app.html* untuk lihat UI apa yang perlu kita cipta untuk ini:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Label yang kelihatan mengenal pasti input. Seterusnya, sambungkan peristiwa dalam
*mcp-app.ts*:

```typescript
const getFaqBtn = document.getElementById("get-faq-btn")!;
const faqQueryInput = document.getElementById("faq-query") as HTMLInputElement;
const faqResponseEl = document.getElementById("faq-response")!;

getFaqBtn.addEventListener("click", async () => {
  const query = faqQueryInput.value;
  const result = await app.callServerTool({ name: "get-faq", arguments: { query } });
  const faq = result.content?.find((c) => c.type === "text")?.text;
  faqResponseEl.textContent = faq ?? "[ERROR]";
});
```

Dalam kod di atas kita:

- Mencipta rujukan kepada elemen UI yang interaktif.
- Mengendalikan klik butang untuk mengurai nilai elemen input dan juga memanggil `app.callServerTool()` dengan `name` dan `arguments` di mana yang terakhir menghantar `query` sebagai nilai.

Apa yang sebenarnya berlaku apabila anda memanggil `callServerTool` adalah ia menghantar mesej ke tetingkap induk dan tetingkap itu akhirnya memanggil Server MCP.

### Cuba ia

Dengan mencuba ini, kita kini sepatutnya melihat perkara berikut:
Imej-imej ini menggambarkan contoh tersebut; antara muka hos mungkin berbeza.

![Medan pertanyaan FAQ dengan respons pemuatan dan butang Dapatkan Respons FAQ](../../../../translated_images/ms/faq.f78abe6b2cc68c83.webp)

dan ini adalah apabila kita cuba dengan input seperti "warranty"

![Pertanyaan waranti yang menunjukkan respons waranti satu tahun dan masa pelayan](../../../../translated_images/ms/faq-input.3e276f1c3d7e061e.webp)

Untuk jalankan kod ini, pergi ke [seksyen Kod](./code/README.md)

## Ujian dalam Visual Studio Code

Dengan pelayan sampel sedang berjalan, pilih **Copilot** sebagai sesi VS Code
sasaran. Jalankan **MCP: Add Server**, pilih **HTTP**, dan masukkan
`http://127.0.0.1:3001/mcp`. Namakan pelayan, kemudian pilih **Global** >
**Copilot Global**. Semak sebarang gesaan kepercayaan sebelum menerimanya. Lihat
[rujukan konfigurasi](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
untuk destinasi konfigurasi lain.

Minta hos menggunakan `get-faq` dan periksa butiran panggilan alat. Model punya
pilihan dan antara muka hos boleh berbeza:

![VS Code meminta kebenaran untuk menjalankan alat Soalan Lazim Carian.](../../../../translated_images/ms/vscode-run.16cbab9436499f32.webp)

Sebagai contoh, hos mungkin memaparkan antara muka Soalan Lazim:

![Antara muka FAQ dalam VS Code yang memaparkan respons waranti.](../../../../translated_images/ms/vscode-ui.f2771dcfce25ca0f.webp)

## Tugasan

Cipta permainan batu gunting kertas. Ia sepatutnya mengandungi yang berikut:

UI:

- senarai turun dengan pilihan
- butang untuk menghantar pilihan
- label yang menunjukkan siapa memilih apa dan siapa yang menang

Server:

- harus mempunyai alat batu gunting kertas yang mengambil "choice" sebagai input. Ia juga harus merender pilihan komputer dan menentukan pemenang

## Penyelesaian

[Penyelesaian](./assignment/README.md)

## Rumusan

MCP Apps membolehkan pelayan menawarkan antara muka bersama-sama datanya. Hos boleh
memaparkan antara muka itu dalam iframe dan menyalurkan mesejnya kepada pelayan.
Pustaka untuk JavaScript dan React membantu mengurus komunikasi tersebut.

## Perkara Penting

Berikut adalah apa yang anda telah pelajari:

- MCP Apps ialah standard baharu yang berguna apabila anda mahu menyediakan kedua-dua data dan ciri UI.
- Hos boleh mengasingkan antara muka aplikasi dalam iframe. Pengasingan semata-mata tidak
  menggantikan semakan terhadap aplikasi, kebenarannya dan kawalan keselamatan hos.

## Uji pemahaman anda

Adakah meletakkan aplikasi dalam iframe sahaja menjadikannya selamat untuk dipercayai? Tidak. Semak
aplikasi, kebenaran, pengendalian mesej dan kawalan keselamatan hos juga.

## Apa Seterusnya

Kembali ke [laluan pembelajaran](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->