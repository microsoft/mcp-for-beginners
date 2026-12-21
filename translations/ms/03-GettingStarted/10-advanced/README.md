# Penggunaan pelayan lanjutan

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Lanjutan; pilihan. **Anggaran masa:** 60–120 minit, tidak termasuk
persediaan. **Prasyarat:** Bina dan uji pelayan dalam
[laluan pembelajaran teras](../README.md#your-learning-path).

**Laluan pilihan:** Daripada [laluan pembelajaran](../README.md#your-learning-path);
kemudian kembali kepadanya atau terokai
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Perkara yang akan dipelajari

Bandingkan pendaftaran aras tinggi dengan pengendali aras rendah dan sahkan
argumen alat menggunakan Pydantic atau Zod.

Fragmen kod di bawah menggambarkan bahagian pelaksanaan yang berasingan.
Untuk persediaan lengkap dan contoh yang boleh dijalankan, pilih panduan
[Python atau TypeScript](./code/README.md).

Terdapat dua jenis pelayan berbeza yang didedahkan dalam SDK MCP: pelayan biasa dan pelayan aras rendah. Biasanya, anda akan menggunakan pelayan biasa untuk menambah ciri. Namun, dalam sesetengah keadaan, anda mungkin mahu bergantung pada pelayan aras rendah seperti:

- Seni bina yang lebih baik. Anda boleh mewujudkan seni bina yang kemas dengan kedua-dua pelayan biasa dan pelayan aras rendah, tetapi boleh dikatakan bahawa hal ini sedikit lebih mudah dilakukan dengan pelayan aras rendah.
- Kawalan protokol. Pelayan aras rendah mendedahkan pengendali permintaan bertip
  secara langsung. Untuk panggilan model yang dimiliki klien, gunakan
  [klien LLM pembekal langsung](../03-llm-client/README.md), bukan yang telah ditamatkan penggunaan
  Persampelan. Untuk input pengguna yang tidak sensitif, gunakan
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Pelayan biasa berbanding pelayan aras rendah

Beginilah rupa penciptaan Pelayan MCP menggunakan pelayan biasa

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

Maksudnya, anda menambah secara eksplisit setiap alat, sumber atau gesaan yang anda mahu tersedia pada pelayan. Tiada masalah dengan pendekatan itu.  

### Pendekatan pelayan aras rendah

Dengan pendekatan aras rendah, anda mengendalikan kaedah protokol secara langsung. Untuk
alat dalam contoh ini, tentukan dua pengendali:

- Menyenaraikan semua alat. Satu fungsi bertanggungjawab mengendalikan semua permintaan untuk menyenaraikan alat.
- Mengendalikan panggilan kepada semua alat. Di sini juga, hanya ada satu fungsi yang mengendalikan panggilan kepada alat

Nampaknya kerja yang diperlukan mungkin lebih sedikit, bukan? Jadi, daripada mendaftarkan alat, saya hanya perlu memastikan alat itu disenaraikan apabila saya menyenaraikan semua alat dan dipanggil apabila terdapat permintaan masuk untuk memanggil alat. 

Mari lihat rupa kodnya sekarang:

**Python:** Dalam SDK 2.x (`mcp>=2.3.0,<3`), hantarkan pengendali tak segerak kepada
`Server` pembina. Setiap pengendali menerima konteks permintaan dan parameter bertip
serta memulangkan objek hasil yang lengkap. Latihan ini menunjukkan
[pengendali penyenaraian](#-3--handle-tool-listing).

Pengendali penyenaraian [TypeScript](#-3--handle-tool-listing) terdapat dalam latihan
yang sama.

Pengendali ini memulangkan takrifan alat. Setiap alat mempunyai nama dan skema
input; latihan Python turut menyertakan perihalan. Takrifan boleh
diletakkan dalam folder berasingan, contohnya:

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

Bagus, seni bina kita boleh disusun dengan agak kemas.

Bagaimana pula dengan panggilan alat? Adakah konsepnya sama, iaitu satu pengendali untuk memanggil mana-mana alat? Ya, tepat sekali. Berikut ialah kodnya:

**Python:** Lihat [pengendali panggilan](#-4--handle-calling-a-tool) dalam latihan.
Pengendali ini memilih alat yang dinamakan, mengesahkan argumennya dan memulangkan hasil alat.

Contoh [TypeScript](#-3--handle-tool-listing) menyertakan kedua-dua pengendali: ia
mencari alat yang dinamakan, mengesahkan argumen dan memanggil fungsi panggil baliknya.

## Menambah baik pendekatan dengan pengesahan

Pengendali alat juga mesti mengesahkan argumen yang diterimanya. Contoh ini menggunakan
Pydantic dalam Python dan Zod dalam TypeScript. Tujuannya adalah untuk:

- Memindahkan logik untuk mencipta ciri (alat, sumber atau gesaan) ke folder khususnya.
- Menambah cara untuk mengesahkan permintaan masuk, contohnya permintaan untuk memanggil alat.

### Mencipta ciri

Ciri mempunyai medan wajib yang berbeza. Latihan [alat](#-2--creating-a-tool)
mentakrifkan `add` alat dan skema inputnya. Pengendali Python mengesahkan
argumennya dengan Pydantic; ralat pengesahan dilaporkan kepada klien oleh
pengendali panggilan.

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

Pengendali panggilan [TypeScript](#-3--handle-tool-listing) menghuraikan argumen masuk menggunakan
skema Zod alat sebelum memanggil fungsi panggil baliknya. Ini
mengasingkan pengesahan dan logik alat daripada pengendali permintaan pelayan.

## Latihan: Mencipta pelayan aras rendah

Dalam latihan ini, kita akan melakukan perkara berikut:

1. Mencipta pelayan aras rendah yang mengendalikan penyenaraian dan panggilan alat.
1. Melaksanakan seni bina yang boleh anda kembangkan.
1. Menambah pengesahan untuk memastikan panggilan alat anda disahkan dengan betul.

### -1- Mencipta seni bina

Perkara pertama yang perlu ditangani ialah seni bina yang membantu kita membuat penskalaan apabila menambah lebih banyak ciri. Beginilah rupanya:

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

Kini kita telah menyediakan seni bina yang membolehkan kita menambah alat baharu dengan mudah dalam folder tools. Anda bebas mengikut corak ini untuk menambah subdirektori bagi sumber dan gesaan.

### -2- Mencipta alat

Seterusnya, mari lihat rupa penciptaan alat. Mula-mula, alat itu perlu dicipta dalam subdirektori *alat* seperti berikut:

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

Kamus `add` mengandungi nama, perihalan, skema input dan pengendali.

Terdapat juga *schema.py* yang digunakan untuk mentakrifkan skema input bagi alat kita:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Kita juga perlu mengisi *__init__.py* untuk memastikan direktori tools dianggap sebagai modul. Selain itu, kita perlu mendedahkan modul di dalamnya seperti berikut:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Kita boleh terus menambah kandungan pada fail ini apabila menambah lebih banyak alat.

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

Di sini kita mencipta kamus yang terdiri daripada sifat-sifat berikut:

- name ialah nama alat.
- rawSchema ialah skema Zod yang akan digunakan untuk mengesahkan permintaan masuk bagi memanggil alat ini.
- inputSchema ialah skema JSON yang diiklankan kepada klien apabila mereka menyenaraikan alat.
- callback digunakan untuk memanggil alat.

Fail `schema.ts` mentakrifkan skema input:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Fail `index.ts` mengumpulkan alat untuk pelayan:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Bagus, seterusnya mari kita kendalikan penyenaraian alat.

### -3- Mengendalikan penyenaraian alat

Seterusnya, untuk mengendalikan penyenaraian alat, kita perlu menyediakan pengendali permintaan. Inilah yang perlu ditambahkan pada fail pelayan kita:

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

Di sini, kita melaksanakan fungsi `handle_list_tools` dan kemudian menghantarkannya kepada pelayan sebagai `on_list_tools=handle_list_tools`. Dalam fungsi ini, kita perlu menghasilkan senarai alat. Perhatikan bahawa setiap alat perlu mempunyai nama, perihalan dan skema input (`input_schema` dalam Python, `inputSchema` pada talian). `convert_to_json` menukarkan model Pydantic kepada skema JSON; lihat [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) untuk pelaksanaannya.   

**TypeScript**

Gunakan `setRequestHandler` dengan rentetan kaedah `"tools/list"` untuk memasang pengendali penyenaraian:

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

Bagus, kini kita telah menyelesaikan bahagian penyenaraian alat. Mari lihat pula cara memanggil alat.

### -4- Mengendalikan panggilan alat

Untuk memanggil alat, kita perlu menyediakan satu lagi pengendali permintaan. Kali ini, pengendali tersebut akan mengendalikan permintaan yang menyatakan ciri yang hendak dipanggil serta argumen yang perlu digunakan.

**Python**

Mari laksanakan fungsi seperti `handle_call_tool` dan hantarkannya kepada pelayan sebagai `on_call_tool=handle_call_tool`. Dalam fungsi itu, kita perlu mendapatkan nama alat dan argumennya, serta memastikan argumen tersebut sah untuk alat berkenaan. Kita boleh mengesahkan argumen dalam fungsi ini atau di bahagian hiliran, dalam alat sebenar.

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

Beginilah prosesnya:

- Nama alat dan argumennya datang daripada parameter permintaan, `params.name` dan `params.arguments`.

- Alat dipanggil dengan `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Pengesahan argumen berlaku dalam sifat `handler` yang merujuk kepada fungsi; jika pengesahan gagal, pengecualian akan dicetuskan. 

Begitulah, kini kita memahami sepenuhnya cara menyenaraikan dan memanggil alat menggunakan pelayan aras rendah.

Lihat [contoh lengkap](./code/README.md) di sini

## Tugasan

Tambahkan alat pada direktori tools dan indeksnya. Bagi sumber atau gesaan,
tambahkan juga pengendali dan pendaftaran yang sepadan.

Gunakan [contoh lengkap](./code/README.md) sebagai titik permulaan.

## Ringkasan

Dalam bab ini, kita melihat cara pendekatan pelayan aras rendah berfungsi dan bagaimana pendekatan itu boleh membantu kita mencipta seni bina yang kemas untuk terus dikembangkan. Kita juga membincangkan pengesahan dan anda ditunjukkan cara menggunakan pustaka pengesahan untuk mencipta skema bagi pengesahan input.

## Uji pemahaman anda

Mengapa argumen perlu disahkan dalam pengendali aras rendah? Pemanggil boleh menghantar input yang tidak sah;
pengendali mesti menolaknya dan bukannya menganggap input itu sepadan dengan skema yang diiklankan.

## Seterusnya

Kembali ke [laluan pembelajaran](../README.md#your-learning-path) atau terokai
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->