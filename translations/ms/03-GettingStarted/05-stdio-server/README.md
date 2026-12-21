# Pelayan MCP dengan Pengangkutan stdio

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pemula. **Anggaran masa:** 45–90 minit, tidak termasuk persediaan.
**Prasyarat:** [Pelayan pertama anda](../01-first-server/README.md).

**Perjalanan:** [Sebelumnya: VS Code](../04-vscode/README.md) |
[Seterusnya: HTTP Boleh Strim](../06-http-streaming/README.md).

Gunakan **stdio** apabila klien melancarkan proses pelayan setempat. Gunakan
**HTTP Boleh Strim** untuk pelayan yang dihoskan secara berasingan, dengan pengesahan
dan kawalan keselamatan HTTP. Tiada satu pun pengangkutan ini sentiasa lebih selamat
atau lebih pantas; pilih berdasarkan sempadan penggunaan anda.

Pengangkutan stdio membawa mesej MCP melalui input dan output standard
proses anak. Pengangkutan HTTP+SSE lama tidak digunakan lagi; itu tidak
bermakna respons SSE dalam HTTP Boleh Strim semasa turut dihentikan.

## Gambaran Keseluruhan

Pelajaran ini merangkumi cara membina dan menggunakan Pelayan MCP dengan pengangkutan stdio.

## Objektif Pembelajaran

Pada akhir pelajaran ini, anda akan dapat:

- Membina Pelayan MCP menggunakan pengangkutan stdio.
- Menyahpepijat Pelayan MCP menggunakan Inspector.
- Menggunakan Pelayan MCP dengan Visual Studio Code.
- Memilih stdio untuk proses setempat yang diurus oleh klien dan HTTP untuk pelayan yang dihoskan.


## Pengangkutan stdio - Cara Ia Berfungsi

Pengangkutan stdio ialah salah satu daripada dua pengangkutan standard dalam Spesifikasi MCP
`2026-07-28`. Begini cara ia berfungsi:

- **Komunikasi Mudah**: Pelayan membaca mesej JSON-RPC daripada input standard (`stdin`) dan menghantar mesej kepada output standard (`stdout`).
- **Berasaskan Proses**: Klien melancarkan pelayan MCP sebagai subproses.
- **Format Mesej**: Mesej ialah permintaan, pemberitahuan atau respons JSON-RPC individu, yang dipisahkan oleh baris baharu.
- **Pengelogan**: Pelayan BOLEH menulis rentetan UTF-8 kepada ralat standard (`stderr`) untuk tujuan pengelogan.

### Keperluan Utama:
- Mesej MESTI dipisahkan oleh baris baharu dan TIDAK BOLEH mengandungi baris baharu terbenam
- Pelayan TIDAK BOLEH menulis apa-apa kepada `stdout` yang bukan mesej MCP yang sah
- Klien TIDAK BOLEH menulis apa-apa kepada `stdin` pelayan yang bukan mesej MCP yang sah

### TypeScript

Contoh [TypeScript](#typescript-stdio-server-example) menggunakan titik masuk penyajian moden dan bukannya sambungan jabat tangan lama.
titik masuk penyajian dan bukannya sambungan jabat tangan lama.

### Python

Makmal [Python](#step-1-create-a-basic-stdio-server) mencipta `MCPServer`
(yang dipanggil `FastMCP` dalam SDK 1.x), mendaftarkan alat dengan penghias dan memulakan pengangkutan
stdio dengan `server.run(transport="stdio")`.

### .NET

Fragmen ini mengkonfigurasi pengangkutan; contoh lengkap di bawah turut
mentakrifkan kelas `Tools` .

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

// The console logger writes to stdout by default; stdout carries the JSON-RPC
// messages, so send all log output to stderr instead
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

var app = builder.Build();
await app.RunAsync();
```

Tidak seperti pelayan yang menggunakan pengangkutan HTTP+SSE lama, pelayan stdio:

- Tidak memerlukan persediaan pelayan web atau titik akhir HTTP
- Dilancarkan sebagai subproses oleh klien
- Berkomunikasi melalui strim stdin/dan stdout
- Lebih mudah dilaksanakan dan dinyahpepijat

## Latihan: Mencipta Pelayan stdio

Untuk mencipta pelayan kita, kita perlu mengingati dua perkara:

- Klien melancarkan pelayan sebagai subproses dan berkomunikasi dengannya melalui stdin/dan stdout, jadi pelayan web atau titik akhir HTTP tidak diperlukan.
- stdout dikhaskan untuk mesej JSON-RPC, jadi semua pengelogan mesti menggunakan stderr.

## Makmal: Mencipta pelayan stdio MCP yang ringkas

Dalam makmal ini, cipta pelayan stdio setempat dengan alat yang boleh dipanggil oleh klien MCP.

### Prasyarat

- Python 3.10 atau lebih baharu
- SDK Python MCP: `pip install "mcp[cli]>=2.3.0,<3"`
- Pemahaman asas tentang pengaturcaraan async

## Perbezaan utama daripada pendekatan SSE yang tidak digunakan lagi

Di sini, pendekatan yang tidak digunakan lagi merujuk kepada pengangkutan HTTP+SSE lama, bukan
format respons SSE yang digunakan oleh HTTP Boleh Strim.

**Pengangkutan Stdio (Standard Semasa):**

- Model subproses yang ringkas - klien melancarkan pelayan sebagai proses anak
- Komunikasi melalui stdin/dan stdout menggunakan mesej JSON-RPC
- Tidak perlu persediaan pelayan HTTP
- Tiada pendengar rangkaian untuk proses pelayan setempat
- Penyahpepijatan dan pembangunan lebih mudah

**Pengangkutan HTTP+SSE** (tidak digunakan lagi sejak
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Memerlukan pelayan HTTP dengan titik akhir SSE
- Persediaan lebih rumit dengan infrastruktur pelayan web
- Pertimbangan keselamatan tambahan untuk titik akhir HTTP
- Kini digantikan oleh HTTP Boleh Strim untuk senario berasaskan web

### Mencipta pelayan dengan pengangkutan stdio

Untuk mencipta pelayan stdio kita, kita perlu:

1. **Mengimport pustaka yang diperlukan** - Kita memerlukan komponen pelayan MCP dan pengangkutan stdio
2. **Mencipta tika pelayan** - Mentakrifkan pelayan dengan keupayaannya
3. **Mentakrifkan alat** - Menambahkan fungsi yang ingin kita dedahkan
4. **Menyediakan pengangkutan** - Mengkonfigurasi komunikasi stdio
5. **Menjalankan pelayan** - Memulakan pelayan dan mengendalikan mesej

Mari kita bina langkah demi langkah:

### Langkah 1: Cipta pelayan stdio asas

```python
import logging

from mcp.server import MCPServer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the server
server = MCPServer("example-stdio-server")

@server.tool()
def get_greeting(name: str) -> str:
    """Generate a personalized greeting"""
    return f"Hello, {name}! Welcome to MCP stdio server."

if __name__ == "__main__":
    # Run the server over the stdio transport
    server.run(transport="stdio")
```

### Langkah 2: Tambah lebih banyak alat

Tambahkan fungsi ini pada `server.py` sebelum blok `if __name__ == "__main__"`
. Jika tidak, pelayan akan bermula sebelum fungsi tersebut didaftarkan.

```python
@server.tool()
def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers"""
    return a + b

@server.tool()
def calculate_product(a: int, b: int) -> int:
    """Calculate the product of two numbers"""
    return a * b

@server.tool()
def get_server_info() -> dict:
    """Get information about this MCP server"""
    return {
        "server_name": "example-stdio-server",
        "version": "1.0.0",
        "transport": "stdio",
        "capabilities": ["tools"]
    }
```

### Langkah 3: Menjalankan pelayan

Simpan kod sebagai `server.py` dan jalankannya daripada baris perintah:

```bash
python server.py
```

Pelayan akan bermula dan menunggu input daripada stdin. Ia berkomunikasi menggunakan mesej JSON-RPC melalui pengangkutan stdio.

### Langkah 4: Menguji dengan Inspector

Anda boleh menguji pelayan menggunakan MCP Inspector:

1. Mulakan Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Pilih **era protokol moden** dan sambungkan kepada pelayan anda
3. Uji alat yang telah anda cipta

## Menyahpepijat pelayan stdio anda

### Menggunakan MCP Inspector

MCP Inspector ialah alat yang berguna untuk menyahpepijat dan menguji pelayan MCP. Begini cara menggunakannya dengan pelayan stdio anda:

1. **Jalankan Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Pilih mod protokol moden dan sambungkan**, kemudian uji pelayan anda:
   - Lihat keupayaan pelayan
   - Uji alat dengan parameter yang berbeza
   - Pantau mesej JSON-RPC
   - Nyahpepijat masalah sambungan

Jika registri npm anda tidak menyediakan Inspector 2.18.0, lihat
[alternatif binaan sumber CLI](../13-mcp-inspector/README.md#installation).

### Menggunakan VS Code

Inspector melancarkan proses pelayannya sendiri. Pelancaran penyahpepijatan VS Code yang berasingan
memulakan proses yang berbeza, jadi titik henti tidak akan memantau pelayan
Inspector. Gunakan log stderr atau lampirkan penyahpepijat pada proses yang dilancarkan oleh
klien.

### Petua penyahpepijatan lazim

- Gunakan `stderr` untuk pengelogan - jangan sekali-kali menulis kepada `stdout` kerana ia dikhaskan untuk mesej MCP
- Pastikan semua mesej JSON-RPC dipisahkan dengan baris baharu
- Uji dengan alat ringkas dahulu sebelum menambah fungsi yang rumit
- Gunakan Inspector untuk mengesahkan format mesej

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Sambungkan pelayan stdio anda kepada Claude Desktop

Setelah anda membina pelayan stdio MCP, anda boleh menyambungkannya kepada Claude Desktop
sebagai hos berasingan jika klien MCP-nya menyokong versi protokol pelayan tersebut.
Untuk VS Code dengan Copilot, ikuti
[pelajaran VS Code](../04-vscode/README.md) sebaliknya.

### Konfigurasi

1. **Tambahkan entri pelayan MCP** pada `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) atau `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Cipta fail itu jika belum wujud dan kekalkan entri sedia ada.
   Gantikan laluan contoh dengan laluan mutlak ke pelayan anda:

   ```json
   {
     "mcpServers": {
       "example-stdio-server": {
         "command": "python",
         "args": ["path/to/your/server.py"]
       }
     }
   }
   ```

   Tetapkan `command` kepada boleh laku Python dalam persekitaran tempat anda
   memasang kebergantungan pelayan. Lepaskan aksara garis sendeng terbalik dalam laluan Windows
   sebagai `\\` dalam JSON.

2. **Mulakan semula Claude**: Tutup dan buka semula Claude untuk memuatkan konfigurasi pelayan baharu.

3. **Uji sambungan**: Mulakan perbualan dengan Claude dan cuba gunakan alat pelayan anda:
   - "Bolehkah anda menyapa saya menggunakan alat greeting?"
   - "Kira jumlah 15 dan 27"
   - "Apakah maklumat pelayan?"

### Contoh pelayan stdio TypeScript

Fail [penyelesaian TypeScript](solution/typescript/README.md) yang disertakan melaksanakan empat alat ini. Titik masuk lengkapnya ialah:

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### Contoh pelayan stdio .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);

builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

var app = builder.Build();
await app.RunAsync();

[McpServerToolType]
public class Tools
{
    [McpServerTool, Description("Get a personalized greeting")]
    public string GetGreeting(string name)
    {
        return $"Hello, {name}! Welcome to MCP stdio server.";
    }

    [McpServerTool, Description("Calculate the sum of two numbers")]
    public int CalculateSum(int a, int b)
    {
        return a + b;
    }
}
```

## Ringkasan

Dalam pelajaran yang dikemas kini ini, anda telah mempelajari cara untuk:

- Membina pelayan MCP setempat menggunakan **pengangkutan stdio**
- Membezakan pengangkutan HTTP+SSE yang tidak digunakan lagi daripada stdio dan HTTP Boleh Strim
- Mencipta alat yang boleh dipanggil oleh klien MCP
- Menyahpepijat pelayan anda menggunakan MCP Inspector
- Mengintegrasikan pelayan stdio anda dengan VS Code dan Claude

Stdio mengelakkan pembukaan pendengar HTTP untuk proses anak setempat. Ia tidak
menggantikan kebenaran, reka bentuk alat yang selamat atau pengangkutan HTTP moden untuk
penggunaan jauh.


## Latihan: Menguji pelayan stdio anda

Kini setelah anda membina pelayan stdio, mari uji untuk memastikan ia berfungsi dengan betul.

### Prasyarat

1. Pastikan Node.js dan npm tersedia untuk Inspector 2.18.0.
2. Simpan kod pelayan anda sebagai `server.py`.

### Menguji dengan Inspector

1. **Mulakan Inspector dengan pelayan anda**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Buka antara muka web**, pilih mod protokol moden dan sambungkan.

3. **Uji alat**: 
   - Cuba alat `get_greeting` dengan nama yang berbeza
   - Uji alat `calculate_sum` dengan pelbagai nombor
   - Panggil alat `get_server_info` untuk melihat metadata pelayan

4. **Pantau komunikasi**: Inspector memaparkan mesej JSON-RPC yang ditukar antara klien dengan pelayan.

### Perkara yang sepatutnya anda lihat

Apabila pelayan anda bermula dengan betul, anda sepatutnya melihat:
- Keupayaan pelayan disenaraikan dalam Inspector
- Alat yang tersedia untuk diuji
- Pertukaran mesej JSON-RPC yang berjaya
- Respons alat dipaparkan dalam antara muka

### Masalah lazim dan penyelesaiannya

**Pelayan tidak dapat dimulakan:**
- Pastikan semua kebergantungan telah dipasang: `pip install "mcp[cli]>=2.3.0,<3"`
- Sahkan sintaks dan inden Python
- Cari mesej ralat dalam konsol

**Alat tidak dipaparkan:**
- Pastikan penghias `@server.tool()` digunakan
- Pastikan fungsi alat ditakrifkan sebelum `main()`
- Sahkan konfigurasi pelayan adalah betul

**Masalah sambungan:**
- Pastikan pelayan menggunakan pengangkutan stdio dengan betul
- Pastikan tiada proses lain yang mengganggu
- Sahkan sintaks perintah Inspector

## Tugasan

Tambahkan alat setempat pada pelayan anda dan uji dengan beberapa input. Jika anda
memilih untuk memanggil API luaran, elakkan menghantar data sensitif dan anggap responsnya
sebagai tidak dipercayai.
## Penyelesaian

[Penyelesaian](./solution/README.md) Berikut ialah satu penyelesaian yang mungkin dengan kod yang berfungsi.

## Perkara Utama

Perkara utama daripada bab ini adalah seperti berikut:

- Pengangkutan stdio ialah mekanisme yang disyorkan untuk pelayan MCP setempat.
- Pengangkutan stdio membolehkan komunikasi lancar antara pelayan dan klien MCP menggunakan strim input dan output standard.
- Anda boleh menggunakan Inspector dan Visual Studio Code untuk menggunakan pelayan stdio secara langsung, sekali gus memudahkan penyahpepijatan dan penyepaduan.

## Uji pemahaman anda

Di manakah pelayan stdio patut menulis log diagnostik? Gunakan stderr; stdout membawa
mesej MCP kepada klien.

## Contoh 

- [Kalkulator Java](../samples/java/calculator/README.md)
- [Kalkulator .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulator JavaScript](../samples/javascript/README.md)
- [Kalkulator TypeScript](../samples/typescript/README.md)
- [Kalkulator Python](../../../../03-GettingStarted/samples/python) 

## Langkah seterusnya

Kini setelah anda mempelajari cara membina pelayan MCP dengan pengangkutan stdio, anda boleh meneroka topik yang lebih lanjutan:

- **Seterusnya**: [Penstriman HTTP dengan MCP (HTTP Boleh Strim)](../06-http-streaming/README.md) - Ketahui mekanisme pengangkutan lain yang disokong untuk pelayan jauh
- **Lanjutan**: [Amalan Terbaik Keselamatan MCP](../../02-Security/README.md) - Laksanakan keselamatan dalam pelayan MCP anda
- **Pengeluaran**: [Strategi Penggunaan](../09-deployment/README.md) - Gunakan pelayan anda untuk kegunaan pengeluaran

## Sumber Tambahan

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Spesifikasi semasa
- [Dokumentasi SDK MCP](https://github.com/modelcontextprotocol) - Rujukan SDK untuk semua bahasa
- [Contoh Komuniti](../../06-CommunityContributions/README.md) - Lebih banyak contoh pelayan daripada komuniti

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->