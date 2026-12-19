# Contoh kalkulator TypeScript

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Perkara yang akan anda pelajari

Jalankan dan uji kalkulator setempat yang menyediakan alat aritmetik melalui stdio.

## Prasyarat

Kalkulator ini menggunakan SDK modular 2.4.0 dan stdio moden bagi setiap permintaan. Mesej
permulaan dihantar ke stderr; stdout dikhaskan untuk mesej MCP JSON-RPC. Gunakan
Node.js 26.14.0 LTS.

Contoh pilihan ini disertakan bersama [pelayan pertama anda](../../01-first-server/README.md).
Contoh ini menyediakan alat aritmetik kepada klien MCP setempat tanpa perkhidmatan AI atau kunci API.
Stdio bermaksud input dan output standard; pelayan menerima permintaan daripada
klien setempat melalui strim tersebut.

Berikut ialah pelaksanaan kalkulator dalam [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## Pasang

Dalam `03-GettingStarted/samples/typescript`, jalankan:

```bash
npm install
```

## Jalankan

```bash
npm start
```

Pelayan menunggu mesej MCP pada input standard; ia bukan pelayan web.
Tekan Ctrl+C untuk menghentikannya. Hos MCP yang serasi mesti melancarkannya sebagai subproses.

## Bina dan uji

Bina tanpa memulakan pelayan yang berjalan lama:

```bash
npm run build
```

Jalankan ujian ringkas stdio setempat, yang membina contoh ini, menyenaraikan dan memanggil setiap alat
kalkulator, serta menguji pembahagian dengan sifar:

```bash
npm test
```

Ujian ini menyemak penemuan, empat operasi aritmetik dan ralat pembahagian dengan sifar.
Jika kebergantungan tiada, jalankan langkah pemasangan dalam direktori ini;
jika binaan gagal, pastikan Node.js 26.14.0 dipilih.

## Semak pemahaman anda

Mengapa `npm start` tidak membuka halaman web? Pelayan ini menunggu mesej MCP
melalui stdio daripada klien.

## Ringkasan

Kalkulator pilihan ini menyediakan alat aritmetik kepada klien stdio setempat.

## Langkah seterusnya

Teruskan dengan [klien pertama anda](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->