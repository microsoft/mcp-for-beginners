# Contoh kalkulator TypeScript

Pelajaran ini ditujukan untuk [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Yang akan Anda pelajari

Menjalankan dan menguji kalkulator lokal yang menyediakan alat aritmetika melalui stdio.

## Prasyarat

Kalkulator ini menggunakan SDK modular 2.4.0 dan stdio modern per permintaan. Pesan startup
ditulis ke stderr; stdout dikhususkan untuk pesan MCP JSON-RPC. Gunakan
Node.js 26.14.0 LTS.

Contoh opsional ini menyertai [server pertama Anda](../../01-first-server/README.md).
Contoh ini menyediakan alat aritmetika bagi klien MCP lokal tanpa layanan AI atau kunci API.
Stdio adalah singkatan dari input dan output standar; server menerima permintaan dari
klien lokal melalui aliran tersebut.

Berikut implementasi kalkulator di [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

```typescript
// src/index.ts - Sample MCP Calculator Server implementation in TypeScript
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

## Instal

Dari `03-GettingStarted/samples/typescript`, jalankan:

```bash
npm install
```

## Jalankan

```bash
npm start
```

Server menunggu pesan MCP pada input standar; server ini bukan server web.
Tekan Ctrl+C untuk menghentikannya. Host MCP yang kompatibel harus meluncurkannya sebagai subprocess.

## Bangun dan uji

Bangun tanpa menjalankan server dalam waktu lama:

```bash
npm run build
```

Jalankan uji asap stdio lokal, yang membangun contoh, mencantumkan dan memanggil setiap
alat kalkulator, serta memeriksa pembagian dengan nol:

```bash
npm test
```

Uji ini memeriksa penemuan, empat operasi aritmetika, dan kesalahan pembagian dengan nol.
Jika dependensi belum tersedia, jalankan langkah instalasi di direktori ini;
jika proses build gagal, pastikan Node.js 26.14.0 yang dipilih.

## Uji pemahaman Anda

Mengapa `npm start` tidak membuka halaman web? Server ini menunggu pesan MCP
melalui stdio dari klien.

## Ringkasan

Kalkulator opsional ini menyediakan alat aritmetika bagi klien stdio lokal.

## Langkah selanjutnya

Lanjutkan dengan [klien pertama Anda](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->