# Penggunaan server tingkat lanjut

Pelajaran ini ditujukan untuk [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Lanjutan; opsional. **Perkiraan waktu:** 60–120 menit, tidak termasuk
penyiapan. **Prasyarat:** Buat dan uji server di
[jalur pembelajaran inti](../README.md#your-learning-path).

**Jalur opsional:** Dari [jalur pembelajaran](../README.md#your-learning-path);
lalu kembali ke sana atau jelajahi
[elisitasi MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Yang akan Anda pelajari

Bandingkan pendaftaran tingkat tinggi dengan handler tingkat rendah, serta validasi argumen tool
menggunakan Pydantic atau Zod.

Cuplikan kode di bawah ini menunjukkan bagian-bagian implementasi secara terpisah.
Untuk penyiapan lengkap dan contoh yang dapat dijalankan, pilih panduan
[Python atau TypeScript](./code/README.md).

Ada dua jenis server berbeda yang tersedia di SDK MCP: server biasa dan server tingkat rendah. Biasanya, Anda akan menggunakan server biasa untuk menambahkan fitur. Namun, dalam beberapa kasus, Anda mungkin ingin mengandalkan server tingkat rendah, misalnya:

- Arsitektur yang lebih baik. Anda dapat membuat arsitektur yang rapi dengan server biasa maupun server tingkat rendah, tetapi dapat dikatakan bahwa hal itu sedikit lebih mudah dilakukan dengan server tingkat rendah.
- Kontrol protokol. Server tingkat rendah menyediakan handler permintaan bertipe
  secara langsung. Untuk pemanggilan model yang dimiliki klien, gunakan
  [klien LLM penyedia langsung](../03-llm-client/README.md), bukan yang sudah usang
  Sampling. Untuk masukan pengguna yang tidak sensitif, gunakan
  [elisitasi MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Server biasa vs server tingkat rendah

Berikut tampilan pembuatan MCP Server dengan server biasa

**Python**

```python
from mcp.server import MCPServer

mcp = MCPServer("Demo")

# Add an addition tool

@mcp.tool()

def add(a: int, b: int) -> int:

    """Add two numbers"""

    return a + b
```

**TypeScript**

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { z } from "zod";
const server = new McpServer({ name: "demo-server", version: "1.0.0" });
server.registerTool("add", { inputSchema: z.object({ a: z.number(), b: z.number() }) }, async ({ a, b }) => ({ content: [{ type: "text", text: String(a + b) }] }));
```

Intinya, Anda secara eksplisit menambahkan setiap tool, resource, atau prompt yang ingin disediakan server. Tidak ada yang salah dengan cara itu.  

### Pendekatan server tingkat rendah

Dengan pendekatan tingkat rendah, Anda menangani metode protokol secara langsung. Untuk
tool dalam contoh ini, tentukan dua handler:

- Mencantumkan semua tool. Satu fungsi bertanggung jawab atas semua permintaan untuk mencantumkan tool.
- Menangani pemanggilan semua tool. Di sini juga, hanya ada satu fungsi yang menangani pemanggilan tool

Kedengarannya mungkin lebih mudah, bukan? Jadi, alih-alih mendaftarkan tool, saya hanya perlu memastikan tool tersebut tercantum saat saya mencantumkan semua tool dan dipanggil saat ada permintaan masuk untuk memanggilnya. 

Mari kita lihat seperti apa kode tersebut sekarang:

**Python:** Di SDK 2.x (`mcp>=2.3.0,<3`), teruskan handler async ke
`Server` konstruktor. Masing-masing menerima konteks permintaan dan parameter bertipe
serta mengembalikan objek hasil lengkap. Latihan ini menunjukkan
[handler pencantuman](#-3--handle-tool-listing).

Handler pencantuman [TypeScript](#-3--handle-tool-listing) juga tersedia dalam
latihan yang sama.

Handler ini mengembalikan definisi tool. Setiap tool memiliki nama dan skema
masukan; latihan Python juga menyertakan deskripsi. Definisi dapat
disimpan di folder terpisah, misalnya:

```text
app
--| tools
----| add
----| substract
--| resources
----| products
----| schemas
--| prompts
----| product-description
```

Bagus, arsitektur kita dapat dibuat cukup rapi.

Bagaimana dengan pemanggilan tool? Apakah idenya sama, yaitu satu handler untuk memanggil tool mana pun? Ya, tepat sekali. Berikut kodenya:

**Python:** Lihat [handler pemanggilan](#-4--handle-calling-a-tool) di dalam latihan.
Handler ini memilih tool bernama tertentu, memvalidasi argumennya, lalu mengembalikan hasil tool.

Contoh [TypeScript](#-3--handle-tool-listing) mencakup kedua handler: contoh ini
menemukan tool bernama tertentu, memvalidasi argumen, lalu memanggil callback-nya.

## Meningkatkan pendekatan dengan validasi

Handler tool juga harus memvalidasi argumen yang diterimanya. Dalam contoh ini, Python menggunakan
Pydantic, sedangkan TypeScript menggunakan Zod. Tujuannya adalah:

- Memindahkan logika untuk membuat fitur (tool, resource, atau prompt) ke folder khususnya.
- Menambahkan cara untuk memvalidasi permintaan masuk, misalnya permintaan untuk memanggil tool.

### Membuat fitur

Fitur memiliki kolom wajib yang berbeda. Latihan [tool](#-2--creating-a-tool)
mendefinisikan sebuah `add` tool beserta skema masukannya. Handler Python memvalidasi
argumennya dengan Pydantic; kesalahan validasi dilaporkan kepada klien oleh
handler pemanggilan.

**TypeScript**

```typescript
// tools/tool.ts
import { z } from 'zod';
import type { CallToolResult } from "@modelcontextprotocol/server";
import { MathInputSchema } from "./schema.js";

export interface Tool {
    name: string;
    inputSchema: z.core.JSONSchema.JSONSchema;
    rawSchema: typeof MathInputSchema;
    callback: (args: z.infer<typeof MathInputSchema>) => Promise<CallToolResult>;
}
```

Handler pemanggilan [TypeScript](#-3--handle-tool-listing) mengurai
argumen masuk dengan skema Zod milik tool sebelum memanggil callback-nya. Dengan demikian,
validasi dan logika tool terpisah dari handler permintaan server.

## Latihan: Membuat server tingkat rendah

Dalam latihan ini, kita akan melakukan hal-hal berikut:

1. Membuat server tingkat rendah yang menangani pencantuman dan pemanggilan tool.
1. Menerapkan arsitektur yang dapat Anda kembangkan.
1. Menambahkan validasi untuk memastikan pemanggilan tool divalidasi dengan benar.

### -1- Membuat arsitektur

Hal pertama yang perlu kita bahas adalah arsitektur yang membantu kita berkembang seiring penambahan fitur. Berikut tampilannya:

**Python**

```text
server.py
--| tools
----| __init__.py
----| add.py
----| schema.py
client.py
```

**TypeScript**

```text
server.ts
--| tools
----| add.ts
----| schema.ts
client.ts
```

Kini kita telah menyiapkan arsitektur yang memudahkan penambahan tool baru ke folder tools. Silakan ikuti pola ini untuk menambahkan subdirektori bagi resource dan prompt.

### -2- Membuat tool

Selanjutnya, mari lihat cara membuat tool. Pertama, tool perlu dibuat di subdirektori *tool* seperti ini:

**Python**

```python
from .schema import AddInputModel

async def add_handler(args) -> float:
    """Handler function for the add tool."""
    input_model = AddInputModel.model_validate(args)
    return float(input_model.a) + float(input_model.b)

add = {
    "name": "add",
    "description": "Adds two numbers",
    "input_schema": AddInputModel,
    "handler": add_handler
}
```

Kamus `add` berisi nama, deskripsi, skema masukan, dan handler.

Ada juga *schema.py* yang digunakan untuk menentukan skema masukan bagi tool kita:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Kita juga perlu mengisi *__init__.py* agar direktori tools dikenali sebagai modul. Selain itu, kita perlu mengekspos modul-modul di dalamnya seperti ini:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Kita dapat terus menambahkan isi ke file ini seiring penambahan tool.

**TypeScript**

```typescript
import { Tool } from "./tool.js";
import { MathInputSchema } from "./schema.js";
import { z } from "zod";

export default {
    name: "add",
    rawSchema: MathInputSchema,
    inputSchema: z.toJSONSchema(MathInputSchema, { target: "draft-7" }),
    callback: async ({ a, b }) => {
        return {
            content: [{ type: "text", text: String(a + b) }]
        };
    }
} as Tool;
```

Di sini kita membuat kamus yang terdiri atas properti berikut:

- name, yaitu nama tool.
- rawSchema, yaitu skema Zod yang akan digunakan untuk memvalidasi permintaan masuk untuk memanggil tool ini.
- inputSchema, yaitu skema JSON yang ditampilkan kepada klien saat mereka mencantumkan tool.
- callback, yang digunakan untuk menjalankan tool.

File `schema.ts` mendefinisikan skema masukan:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

File `index.ts` mengumpulkan tool untuk server:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Bagus, selanjutnya kita akan menangani pencantuman tool.

### -3- Menangani pencantuman tool

Selanjutnya, untuk menangani pencantuman tool, kita perlu menyiapkan handler permintaan. Berikut yang perlu ditambahkan ke file server:

**Python**

```python
import sys
import mcp.types as types
from mcp.server import ServerRequestContext
from tools import tools

def convert_to_json(model_cls: type) -> dict:
    return model_cls.model_json_schema()

async def handle_list_tools(
    ctx: ServerRequestContext, params: types.PaginatedRequestParams | None
) -> types.ListToolsResult:
    """List available tools."""
    vm_tools = []
    for tool in tools.values():
        # stdio servers must keep stdout for MCP messages, so log to stderr
        print(f"Registered tool: {tool['name']}", file=sys.stderr)
        vm_tools.append(
            types.Tool(
                name=tool["name"],
                description=tool["description"],
                input_schema=convert_to_json(tool["input_schema"]),
            )
        )
    return types.ListToolsResult(tools=vm_tools)
```

Di sini, kita mengimplementasikan fungsi `handle_list_tools` dan kemudian meneruskannya ke server sebagai `on_list_tools=handle_list_tools`. Dalam fungsi ini, kita perlu menghasilkan daftar tool. Perhatikan bahwa setiap tool harus memiliki nama, deskripsi, dan skema masukan (`input_schema` dalam Python, `inputSchema` pada protokol). `convert_to_json` mengubah model Pydantic menjadi skema JSON. Lihat [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) untuk implementasinya.   

**TypeScript**

Gunakan `setRequestHandler` dengan string metode `"tools/list"` untuk memasang handler pencantuman:

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { tools } from "./tools/index.js";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" }, { capabilities: { tools: {} } });
  server.server.setRequestHandler("tools/list", async () => ({
    tools: tools.map(tool => ({
      name: tool.name, inputSchema: {
        ...tool.inputSchema,
        type: "object" as const,
        properties: z.record(z.string(), z.json()).parse(tool.inputSchema.properties),
      },
    })),
  }));
  server.server.setRequestHandler("tools/call", async request => {
    const tool = tools.find(tool => tool.name === request.params.name);
    if (!tool) {
      return { isError: true, content: [{ type: "text", text: `Tool ${request.params.name} not found.` }] };
    }
    const parsed = tool.rawSchema.safeParse(request.params.arguments);
    if (!parsed.success) {
      return { isError: true, content: [{ type: "text", text: `Invalid arguments: ${parsed.error.message}` }] };
    }
    const input = parsed.data;
    const result = await tool.callback(input);
      return {
        content: [{
          type: "text",
          text: `Tool ${tool.name} called with arguments: ${JSON.stringify(input)}, result: ${JSON.stringify(result)}`,
        }],
      };
  });
  return server;
}

export async function start(): Promise<void> {
  serveStdio(createServer, { legacy: "reject", onerror: console.error });
  console.error("Starting modern MCP server...");
}
```

Bagus, kini kita sudah menangani pencantuman tool. Selanjutnya, mari lihat cara memanggil tool.

### -4- Menangani pemanggilan tool

Untuk memanggil tool, kita perlu menyiapkan handler permintaan lain, kali ini untuk menangani permintaan yang menentukan fitur mana yang akan dipanggil dan dengan argumen apa.

**Python**

Mari implementasikan fungsi seperti `handle_call_tool` dan teruskan ke server sebagai `on_call_tool=handle_call_tool`. Di dalam fungsi tersebut, kita perlu mengurai nama tool dan argumennya, lalu memastikan argumen itu valid untuk tool yang bersangkutan. Kita dapat memvalidasi argumen di fungsi ini atau di bagian hilir, dalam tool itu sendiri.

```python
async def handle_call_tool(
    ctx: ServerRequestContext, params: types.CallToolRequestParams
) -> types.CallToolResult:
    name = params.name
    arguments = params.arguments or {}

    # tools is a dictionary with tool names as keys
    if name not in tools:
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Unknown tool: {name}")],
            is_error=True,
        )

    tool = tools[name]

    try:
        result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)
    except ValueError as e:
        # Report tool failures as a result with is_error set, so the client
        # (and the LLM behind it) sees the message instead of a protocol error
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Error calling tool {name}: {e}")],
            is_error=True,
        )

    return types.CallToolResult(
        content=[types.TextContent(type="text", text=str(result))]
    )

server = Server("example-server", on_list_tools=handle_list_tools, on_call_tool=handle_call_tool)
```

Berikut yang terjadi:

- Nama tool dan argumennya berasal dari parameter permintaan, `params.name` dan `params.arguments`.

- Tool dipanggil dengan `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Validasi argumen dilakukan di properti `handler` yang menunjuk ke sebuah fungsi. Jika validasi gagal, pengecualian akan muncul. 

Nah, kini kita telah memahami sepenuhnya cara mencantumkan dan memanggil tool menggunakan server tingkat rendah.

Lihat [contoh lengkap](./code/README.md) di sini

## Tugas

Tambahkan tool ke direktori tools dan indeksnya. Untuk resource atau prompt,
tambahkan juga handler dan pendaftaran yang sesuai.

Gunakan [contoh lengkap](./code/README.md) sebagai titik awal.

## Ringkasan

Dalam bab ini, kita melihat cara kerja pendekatan server tingkat rendah dan bagaimana pendekatan itu dapat membantu kita membuat arsitektur rapi yang bisa terus dikembangkan. Kita juga membahas validasi dan mempelajari cara menggunakan pustaka validasi untuk membuat skema validasi masukan.

## Uji pemahaman Anda

Mengapa argumen perlu divalidasi dalam handler tingkat rendah? Pemanggil dapat mengirim masukan yang tidak valid;
handler harus menolaknya, bukan berasumsi bahwa masukan tersebut sesuai dengan skema yang ditampilkan.

## Selanjutnya

Kembali ke [jalur pembelajaran](../README.md#your-learning-path) atau jelajahi
[elisitasi MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->