# MCP Apps

Pelajaran ini ditujukan untuk [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Lanjutan; opsional. **Estimasi perencanaan:** 60–120 menit, tidak termasuk
penyiapan. **Prasyarat:** Bangun dan uji server dalam
[jalur pembelajaran inti](../README.md#your-learning-path).

**Jalur opsional:** Jelajahi
[Elisitasi MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md) atau
kembali ke [jalur pembelajaran](../README.md#your-learning-path).

MCP Apps memungkinkan server menyediakan antarmuka interaktif bersama hasil dari sebuah alat
tersebut. Host yang kompatibel dapat menampilkan antarmuka tersebut, sehingga seorang pelajar dapat bekerja
dengan hasil tersebut tanpa membangun frontend terpisah.

## Ikhtisar

Pelajaran ini memperkenalkan ekstensi MCP Apps dan menunjukkan cara membuat serta
mencoba aplikasi sederhana di host yang kompatibel.

## Tujuan Pembelajaran

Untuk contoh TypeScript lengkap di `code/typescript/my-app`, jalankan
`npm ci` diikuti oleh `npm test` dari direktori tersebut. Pengujian membangun UI
dan menggunakan klien SDK resmi melalui stdio untuk memanggil setiap alat dan membaca setiap
sumber daya. Contoh-contoh ini menggunakan SDK modular 2.4.0, ekstensi MCP Apps 2.0.4,
dan protokol `2026-07-28`.

Pada akhir pelajaran ini, Anda akan dapat:

- Menjelaskan apa itu MCP Apps.
- Kapan menggunakan MCP Apps.
- Membangun dan mengintegrasikan MCP Apps Anda sendiri.

## MCP Apps - bagaimana cara kerjanya

Ide MCP Apps adalah menyediakan respons yang pada dasarnya merupakan komponen untuk dirender. Komponen semacam itu dapat memiliki tampilan visual dan interaktivitas, misalnya klik tombol, input pengguna, dan lainnya. Mari mulai dari sisi server dan MCP Server kita. Untuk membuat komponen MCP App, Anda perlu membuat tool sekaligus resource aplikasi. Kedua bagian ini terhubung melalui resourceUri. 
Fragmen di bawah ini mengilustrasikan bagian-bagiannya; gunakan
[contoh lengkap](./code/typescript/README.md) untuk semua impor, pendaftaran resource
dan instruksi startup.

Berikut contoh. Mari coba memvisualisasikan apa yang terlibat dan bagian mana melakukan apa:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Visual ini menggambarkan arsitektur untuk membuat komponen dan logikanya.

```mermaid
flowchart LR
  subgraph Backend[Backend: Server MCP]
    T["Daftar alat: registerAppTool()"]
    C["Daftar sumber daya komponen: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Halaman Web Induk]
    H[Aplikasi host]
    IFRAME[Kontainer IFrame]
    H -->|Suntikkan UI Aplikasi MCP| IFRAME
  end

  subgraph Frontend[Frontend: Aplikasi MCP dalam IFrame]
    UI["Antarmuka pengguna: mcp-app.html"]
    EH["Penangkap acara: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Klik memicu panggilan alat server| T
  T -->|Data hasil alat| EH
  EH -->|Kirim pesan ke halaman induk| H
```

Mari coba jelaskan tanggung jawab selanjutnya untuk backend dan frontend secara berurutan.

### Backend

Ada dua hal yang perlu kita capai di sini:

- Mendaftarkan alat yang ingin kita interaksikan.
- Mendefinisikan komponen.

**Mendaftarkan alat**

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

Kode di atas menggambarkan perilaku, di mana ia membuka alat yang disebut `get-time`. Alat ini tidak memerlukan input tetapi menghasilkan waktu saat ini. Kita memiliki kemampuan untuk mendefinisikan `inputSchema` untuk alat di mana kita perlu bisa menerima input pengguna.

**Mendaftarkan komponen**

Di file yang sama, kita juga perlu mendaftarkan komponen:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Mendaftarkan sumber daya, yang mengembalikan HTML/JavaScript yang digabungkan untuk UI.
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

Perhatikan bagaimana kita menyebut `resourceUri` untuk menghubungkan komponen dengan alatnya. Yang menarik juga adalah callback di mana kita memuat file UI dan mengembalikan komponen.

### Frontend komponen

Sama seperti backend, ada dua bagian di sini:

- Frontend yang ditulis dalam HTML murni.
- Kode yang menangani acara dan apa yang harus dilakukan, misalnya memanggil alat atau mengirim pesan ke jendela induk.

**Antarmuka pengguna**

Mari lihat antarmuka pengguna.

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

**Pengkabelan acara**

Bagian terakhir adalah pengkabelan acara. Itu berarti kita mengidentifikasi bagian mana dalam UI kita yang membutuhkan pengelola acara dan apa yang harus dilakukan jika acara itu dipicu:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Mengambil referensi elemen
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Membuat instance aplikasi
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Menangani hasil alat dari server. Setel sebelum `app.connect()` untuk menghindari
// kehilangan hasil alat awal.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Menghubungkan klik tombol
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` membiarkan UI meminta data baru dari server
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Terhubung ke host
app.connect();
```

Seperti yang Anda lihat dari atas, ini adalah kode biasa untuk menghubungkan elemen DOM ke acara. Yang patut disebutkan adalah panggilan ke `callServerTool` yang akhirnya memanggil alat di backend.

## Host dengan dan tanpa dukungan MCP Apps

MCP Apps adalah ekstensi stabil opsional bernama `io.modelcontextprotocol/ui`.
Host yang mendukungnya mengiklankan ekstensi tersebut di
`io.modelcontextprotocol/clientCapabilities` pada setiap permintaan. Bagian
[ikhtisar ekstensi](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
menyatakan bahwa ekstensi yang tidak disertakan harus dianggap tidak didukung, dan bahwa server yang menawarkan
alat yang disempurnakan dengan UI tetap harus mengembalikan konten teks yang bermakna bagi klien yang
tidak mendukung ekstensi UI.

| Langkah | Host yang mengiklankan `io.modelcontextprotocol/ui` | Host tanpa ekstensi |
| --- | --- | --- |
| Mencantumkan alat | Membaca `_meta.ui.resourceUri` dan mungkin memuat terlebih dahulu `ui://` sumber daya. | Melihat alat biasa dan tidak memerlukan metadata UI. |
| Memanggil alat | Merender sumber daya UI, biasanya dalam iframe terisolasi yang menerapkan `_meta.ui.csp`, dan meneruskan hasilnya kepadanya. | Hanya menampilkan `content`, seperti string waktu dari `get-time`. |
| Tindakan lanjutan | Aplikasi memanggil `callServerTool()` melalui host. | Model atau pengguna memanggil alat secara langsung. |
| Hal yang dapat diasumsikan server | Hanya bahwa ekstensi tersebut diiklankan. Host tetap dapat memutuskan untuk tidak merendernya. | Tidak ada asumsi tentang perenderan. Hasil teks harus dapat berdiri sendiri. |

Setiap alat dalam contoh pelajaran ini mengembalikan hasil teks, jadi tetap berfungsi di
host yang tidak dapat merender antarmuka. Contoh
[pengujian server](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) menggunakan klien SDK biasa
yang tidak mengiklankan ekstensi UI, memanggil setiap alat, dan memeriksa teks
di setiap hasil. Sebagai latihan, jangan menaruh informasi hanya di antarmuka, dan
jangan menganggap dukungan terhadap protokol `2026-07-28` sebagai dukungan untuk MCP Apps; periksa ekstensi yang
diiklankan sebagai gantinya.

## Menangani input pengguna

Sejauh ini, kita telah melihat komponen yang memiliki tombol yang ketika diklik memanggil alat. Mari kita lihat apakah kita bisa menambahkan elemen UI lain seperti bidang input dan melihat apakah kita bisa mengirim argumen ke alat. Mari implementasikan fungsi FAQ. Berikut cara kerjanya:

- Harus ada tombol dan elemen input di mana pengguna mengetik kata kunci untuk pencarian misalnya "Shipping". Ini harus memanggil alat di backend yang melakukan pencarian dalam data FAQ.
- Alat yang mendukung pencarian FAQ seperti yang disebutkan.

Mari tambahkan dukungan yang diperlukan ke backend terlebih dahulu:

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

Dalam skema di atas kita menyatakan memiliki parameter input bernama `query` dan bahwa itu opsional dengan nilai default "shipping".

Baik, mari lanjut ke *mcp-app.html* untuk melihat UI apa yang perlu kita buat untuk ini:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Label yang terlihat mengidentifikasi input. Selanjutnya, hubungkan peristiwa di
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

Dalam kode di atas kita:

- Membuat referensi untuk elemen UI interaktif.
- Menangani klik tombol untuk mengambil nilai elemen input dan kita juga memanggil `app.callServerTool()` dengan `name` dan `arguments` di mana yang terakhir mengirim `query` sebagai nilainya.

Apa yang sebenarnya terjadi saat Anda memanggil `callServerTool` adalah bahwa itu mengirim pesan ke jendela induk dan jendela itu kemudian memanggil MCP Server.

### Coba sendiri

Dengan mencobanya, sekarang kita seharusnya melihat hal berikut:
Gambar-gambar ini menggambarkan contoh tersebut; antarmuka host dapat berbeda.

![Bidang kueri FAQ dengan respons pemuatan dan tombol Dapatkan Respons FAQ](../../../../translated_images/id/faq.f78abe6b2cc68c83.webp)

dan ini adalah ketika kita coba dengan input seperti "warranty"

![Permintaan garansi yang menampilkan respons garansi satu tahun dan waktu server](../../../../translated_images/id/faq-input.3e276f1c3d7e061e.webp)

Untuk menjalankan kode ini, buka [Bagian Kode](./code/README.md)

## Pengujian di Visual Studio Code

Dengan server contoh berjalan, pilih **Copilot** sebagai target sesi VS Code
target. Jalankan **MCP: Add Server**, pilih **HTTP**, dan masukkan
`http://127.0.0.1:3001/mcp`. Beri nama server, lalu pilih **Global** >
**Copilot Global**. Tinjau setiap permintaan kepercayaan sebelum menyetujuinya. Lihat
[referensi konfigurasi](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
untuk tujuan konfigurasi lainnya.

Minta host menggunakan `get-faq` dan periksa detail pemanggilan alat. Pilihan model
serta antarmuka host dapat bervariasi:

![VS Code meminta izin untuk menjalankan alat FAQ Penelusuran.](../../../../translated_images/id/vscode-run.16cbab9436499f32.webp)

Sebagai contoh, host dapat merender antarmuka FAQ:

![Antarmuka FAQ di VS Code yang menampilkan jawaban tentang garansi.](../../../../translated_images/id/vscode-ui.f2771dcfce25ca0f.webp)

## Tugas

Buat permainan gunting batu kertas. Harus terdiri dari yang berikut:

UI:

- daftar dropdown dengan opsi
- tombol untuk mengirim pilihan
- label yang menunjukkan siapa memilih apa dan siapa yang menang

Server:

- harus memiliki alat gunting batu kertas yang menerima "choice" sebagai input. Juga harus merender pilihan komputer dan menentukan pemenang

## Solusi

[Solusi](./assignment/README.md)

## Ringkasan

MCP Apps memungkinkan server menawarkan antarmuka bersama datanya. Host dapat
menampilkan antarmuka dalam iframe dan meneruskan pesannya ke server.
Pustaka untuk JavaScript dan React membantu mengelola komunikasi tersebut.

## Poin Penting

Berikut yang Anda pelajari:

- MCP Apps adalah standar baru yang dapat berguna saat Anda ingin menghadirkan fitur data dan UI sekaligus.
- Host dapat mengisolasi antarmuka aplikasi dalam iframe. Isolasi saja tidak
  menggantikan peninjauan terhadap aplikasi, izinnya, dan kontrol keamanan host.

## Periksa pemahaman Anda

Apakah menempatkan aplikasi dalam iframe dengan sendirinya membuatnya aman untuk dipercaya? Tidak. Tinjau
aplikasi, izin, penanganan pesan, serta kontrol keamanan host juga.

## Selanjutnya

Kembali ke [jalur pembelajaran](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->