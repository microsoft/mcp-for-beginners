# Contoh kalkulator JavaScript

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kalkulator ini menggunakan SDK modular 2.4.0 dan stdio modern per permintaan. Pesan
startup dikirim ke stderr; stdout dikhususkan untuk pesan MCP JSON-RPC. Gunakan
Node.js 26.14.0 LTS.

Contoh opsional ini melengkapi [server pertama Anda](../../01-first-server/README.md).
Contoh ini menyediakan alat aritmetika untuk klien MCP lokal tanpa layanan AI atau kunci API.

## Yang akan Anda pelajari

Jalankan dan uji kalkulator lokal yang menyediakan alat aritmetika melalui stdio.

## Prasyarat

Tinjau pelajaran server pertama di atas dan gunakan Node.js 26.14.0 LTS.
Stdio adalah singkatan dari input dan output standar; server menerima permintaan dari
klien lokal melalui aliran tersebut.

Berikut implementasi kalkulator dalam [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

```javascript
// index.js - Sample MCP Calculator Server implementation in JavaScript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
const server = new McpServer({
  name: "Calculator MCP Server",
  version: "1.0.0"
});

// Define calculator tools for each operation
server.registerTool(
  "add",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

server.registerTool(
  "subtract",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a - b) }]
  })
);

server.registerTool(
  "multiply",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a * b) }]
  })
);

server.registerTool(
  "divide",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => {
    if (b === 0) {
      return {
        content: [{ type: "text", text: "Error: Cannot divide by zero" }],
        isError: true
      };
    }
    return {
      content: [{ type: "text", text: String(a / b) }]
    };
  }
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("Calculator MCP Server started");
```

## Instalasi

Dari `03-GettingStarted/samples/javascript`, jalankan:

```bash
npm install
```

## Jalankan

```bash
npm start
```

Server menunggu pesan MCP pada input standar; ini bukan server web.
Tekan Ctrl+C untuk menghentikannya. Host MCP yang kompatibel harus meluncurkannya sebagai subproses.

## Uji

Jalankan uji singkat stdio lokal, yang memulai server, mencantumkan dan memanggil setiap
alat kalkulator, serta memeriksa pembagian dengan nol:

```bash
npm test
```

Pengujian ini memeriksa penemuan, empat operasi aritmetika, dan kesalahan pembagian dengan nol.
Jika dependensi belum tersedia, jalankan langkah instalasi di direktori ini;
jika server tidak dapat dimulai, pastikan Node.js 26.14.0 yang dipilih.

## Uji pemahaman Anda

Mengapa `npm start` tidak membuka halaman web? Server ini menunggu pesan MCP
melalui stdio dari klien.

## Ringkasan

Kalkulator ini menyediakan alat aritmetika untuk klien stdio lokal.

## Langkah berikutnya

Lanjutkan dengan [klien pertama Anda](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->