# Server MCP dengan Transport stdio

Pelajaran ini mengacu pada [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Pemula. **Perkiraan waktu:** 45–90 menit, tidak termasuk persiapan.
**Prasyarat:** [Server pertama Anda](../01-first-server/README.md).

**Perjalanan:** [Sebelumnya: VS Code](../04-vscode/README.md) |
[Berikutnya: Streamable HTTP](../06-http-streaming/README.md).

Gunakan **stdio** saat klien menjalankan proses server lokal. Gunakan
**Streamable HTTP** untuk server yang dihosting secara terpisah, dengan autentikasi
dan kontrol keamanan HTTP. Tidak ada transport yang selalu lebih aman
atau lebih cepat; pilih sesuai batas deployment Anda.

Transport stdio membawa pesan MCP melalui input dan output standar
proses anak. Transport HTTP+SSE lama sudah usang; hal itu tidak berarti
respons SSE dalam Streamable HTTP saat ini juga usang.

## Ringkasan

Pelajaran ini membahas cara membangun dan menggunakan Server MCP dengan transport stdio.

## Tujuan Pembelajaran

Di akhir pelajaran ini, Anda akan mampu:

- Membangun Server MCP menggunakan transport stdio.
- Men-debug Server MCP menggunakan Inspector.
- Menggunakan Server MCP dengan Visual Studio Code.
- Memilih stdio untuk proses lokal yang dikelola klien dan HTTP untuk server yang dihosting.


## Transport stdio - Cara Kerjanya

Transport stdio adalah salah satu dari dua transport standar dalam Spesifikasi MCP
`2026-07-28`. Berikut cara kerjanya:

- **Komunikasi Sederhana**: Server membaca pesan JSON-RPC dari input standar (`stdin`) dan mengirimkan pesan ke output standar (`stdout`).
- **Berbasis proses**: Klien menjalankan server MCP sebagai subproses.
- **Format Pesan**: Pesan berupa permintaan, notifikasi, atau respons JSON-RPC individual yang dipisahkan oleh baris baru.
- **Pencatatan log**: Server BOLEH menulis string UTF-8 ke standard error (`stderr`) untuk keperluan pencatatan log.

### Persyaratan Utama:
- Pesan HARUS dipisahkan oleh baris baru dan TIDAK BOLEH berisi baris baru tertanam
- Server TIDAK BOLEH menulis apa pun ke `stdout` yang bukan pesan MCP valid
- Klien TIDAK BOLEH menulis apa pun ke `stdin` milik server yang bukan pesan MCP valid

### TypeScript

Contoh [TypeScript](#typescript-stdio-server-example) menggunakan entri serving modern, bukan koneksi handshake lama.
entri serving, bukan koneksi handshake lama.

### Python

Lab [Python](#step-1-create-a-basic-stdio-server) membuat sebuah `MCPServer`
(yang disebut `FastMCP` di SDK 1.x), mendaftarkan alat dengan dekorator, lalu memulai
transport stdio dengan `server.run(transport="stdio")`.

### .NET

Fragmen ini mengonfigurasi transport; contoh lengkap di bawah juga
mendefinisikan kelas `Tools` .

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

Berbeda dengan server yang menggunakan transport HTTP+SSE lama, server stdio:

- Tidak memerlukan penyiapan server web atau endpoint HTTP
- Dijalankan oleh klien sebagai subproses
- Berkomunikasi melalui aliran stdin/dan stdout
- Lebih mudah diterapkan dan di-debug

## Latihan: Membuat Server stdio

Untuk membuat server kita, ada dua hal yang perlu diperhatikan:

- Klien menjalankan server sebagai subproses dan berkomunikasi dengannya melalui stdin/dan stdout, sehingga tidak diperlukan server web atau endpoint HTTP.
- stdout dikhususkan untuk pesan JSON-RPC, jadi semua pencatatan log harus dikirim ke stderr.

## Lab: Membuat server MCP stdio sederhana

Dalam lab ini, buat server stdio lokal dengan alat yang dapat dipanggil oleh klien MCP.

### Prasyarat

- Python 3.10 atau yang lebih baru
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- Pemahaman dasar tentang pemrograman async

## Perbedaan utama dari pendekatan SSE yang sudah usang

Yang dimaksud dengan pendekatan usang di sini adalah transport HTTP+SSE lama, bukan
format respons SSE yang digunakan oleh Streamable HTTP.

**Transport stdio (Standar Saat Ini):**

- Model subproses sederhana - klien menjalankan server sebagai proses anak
- Komunikasi melalui stdin/dan stdout menggunakan pesan JSON-RPC
- Tidak memerlukan penyiapan server HTTP
- Tidak ada pemroses jaringan untuk proses server lokal
- Lebih mudah untuk debugging dan pengembangan

**Transport HTTP+SSE** (sudah usang sejak
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Memerlukan server HTTP dengan endpoint SSE
- Penyiapan lebih rumit dengan infrastruktur server web
- Pertimbangan keamanan tambahan untuk endpoint HTTP
- Kini digantikan oleh Streamable HTTP untuk skenario berbasis web

### Membuat server dengan transport stdio

Untuk membuat server stdio, kita perlu:

1. **Mengimpor pustaka yang diperlukan** - Kita memerlukan komponen server MCP dan transport stdio
2. **Membuat instance server** - Menentukan server beserta kapabilitasnya
3. **Menentukan alat** - Menambahkan fungsionalitas yang ingin kita sediakan
4. **Menyiapkan transport** - Mengonfigurasi komunikasi stdio
5. **Menjalankan server** - Memulai server dan menangani pesan

Mari kita buat langkah demi langkah:

### Langkah 1: Membuat server stdio dasar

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

### Langkah 2: Menambahkan alat lain

Tambahkan fungsi-fungsi ini ke `server.py` sebelum blok `if __name__ == "__main__"`
. Jika tidak, server akan dimulai sebelum fungsi-fungsi tersebut didaftarkan.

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

### Langkah 3: Menjalankan server

Simpan kode sebagai `server.py` dan jalankan dari baris perintah:

```bash
python server.py
```

Server akan dimulai dan menunggu input dari stdin. Server berkomunikasi menggunakan pesan JSON-RPC melalui transport stdio.

### Langkah 4: Menguji dengan Inspector

Anda dapat menguji server menggunakan MCP Inspector:

1. Mulai Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Pilih era protokol **modern** dan hubungkan ke server Anda
3. Uji alat yang telah Anda buat

## Men-debug server stdio Anda

### Menggunakan MCP Inspector

MCP Inspector adalah alat yang berguna untuk men-debug dan menguji server MCP. Berikut cara menggunakannya dengan server stdio Anda:

1. **Jalankan Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Pilih mode protokol modern dan hubungkan**, lalu uji server Anda:
   - Lihat kapabilitas server
   - Uji alat dengan parameter yang berbeda
   - Pantau pesan JSON-RPC
   - Debug masalah koneksi

Jika registri npm Anda tidak menyediakan Inspector 2.18.0, lihat
[alternatif membangun dari sumber CLI](../13-mcp-inspector/README.md#installation).

### Menggunakan VS Code

Inspector menjalankan proses servernya sendiri. Peluncuran debug VS Code yang terpisah
memulai proses yang berbeda, sehingga breakpoint-nya tidak akan memantau server
milik Inspector. Gunakan log stderr atau pasang debugger pada proses yang dijalankan oleh
klien.

### Tips debugging umum

- Gunakan `stderr` untuk pencatatan log - jangan pernah menulis ke `stdout` karena saluran tersebut dikhususkan untuk pesan MCP
- Pastikan semua pesan JSON-RPC dipisahkan oleh baris baru
- Uji dengan alat sederhana terlebih dahulu sebelum menambahkan fungsionalitas yang rumit
- Gunakan Inspector untuk memverifikasi format pesan

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Menghubungkan server stdio ke Claude Desktop

Setelah membuat server MCP stdio, Anda dapat menghubungkannya ke Claude Desktop
sebagai host terpisah jika klien MCP-nya mendukung versi protokol server tersebut.
Untuk VS Code dengan Copilot, ikuti
[pelajaran VS Code](../04-vscode/README.md) sebagai gantinya.

### Konfigurasi

1. **Tambahkan entri server MCP** ke `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) atau `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Buat file jika belum ada, dan pertahankan entri yang sudah ada.
   Ganti jalur contoh dengan jalur absolut ke server Anda:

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

   Atur `command` ke executable Python di lingkungan tempat Anda
   memasang dependensi server. Escape garis miring terbalik pada jalur Windows
   menjadi `\\` dalam JSON.

2. **Mulai ulang Claude**: Tutup lalu buka kembali Claude untuk memuat konfigurasi server yang baru.

3. **Uji koneksi**: Mulai percakapan dengan Claude dan coba gunakan alat server Anda:
   - "Bisakah Anda menyapa saya menggunakan alat greeting?"
   - "Hitung jumlah 15 dan 27"
   - "Apa info servernya?"

### Contoh server stdio TypeScript

File [solusi TypeScript](solution/typescript/README.md) yang disertakan menerapkan keempat alat ini. Berikut titik masuk lengkapnya:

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

### Contoh server stdio .NET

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

Dalam pelajaran yang diperbarui ini, Anda telah mempelajari cara:

- Membangun server MCP lokal menggunakan transport **stdio**
- Membedakan transport HTTP+SSE yang sudah usang dari stdio dan Streamable HTTP
- Membuat alat yang dapat dipanggil oleh klien MCP
- Men-debug server menggunakan MCP Inspector
- Mengintegrasikan server stdio dengan VS Code dan Claude

Stdio menghindari pembukaan pemroses HTTP untuk proses anak lokal. Namun, stdio tidak
menggantikan otorisasi, perancangan alat yang aman, atau transport HTTP modern untuk
deployment jarak jauh.


## Latihan: Menguji server stdio Anda

Setelah membuat server stdio, mari kita uji untuk memastikan server berfungsi dengan benar.

### Prasyarat

1. Pastikan Node.js dan npm tersedia untuk Inspector 2.18.0.
2. Simpan kode server Anda sebagai `server.py`.

### Menguji dengan Inspector

1. **Mulai Inspector dengan server Anda**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Buka antarmuka web**, pilih mode protokol modern, lalu hubungkan.

3. **Uji alat**: 
   - Coba alat `get_greeting` dengan nama yang berbeda
   - Uji alat `calculate_sum` dengan berbagai angka
   - Panggil alat `get_server_info` untuk melihat metadata server

4. **Pantau komunikasi**: Inspector menampilkan pesan JSON-RPC yang dipertukarkan antara klien dan server.

### Hal yang seharusnya Anda lihat

Saat server dimulai dengan benar, Anda akan melihat:
- Kapabilitas server tercantum di Inspector
- Alat tersedia untuk diuji
- Pertukaran pesan JSON-RPC berhasil
- Respons alat ditampilkan di antarmuka

### Masalah umum dan solusinya

**Server tidak dapat dimulai:**
- Pastikan semua dependensi telah terpasang: `pip install "mcp[cli]>=2.3.0,<3"`
- Periksa sintaks dan indentasi Python
- Cari pesan kesalahan di konsol

**Alat tidak muncul:**
- Pastikan dekorator `@server.tool()` sudah disertakan
- Pastikan fungsi alat didefinisikan sebelum `main()`
- Pastikan server dikonfigurasi dengan benar

**Masalah koneksi:**
- Pastikan server menggunakan transport stdio dengan benar
- Pastikan tidak ada proses lain yang mengganggu
- Periksa sintaks perintah Inspector

## Tugas

Tambahkan alat lokal ke server Anda dan uji dengan beberapa masukan. Jika Anda
memilih untuk memanggil API eksternal, hindari mengirim data sensitif dan perlakukan
responsnya sebagai data yang tidak tepercaya.
## Solusi

[Solusi](./solution/README.md) Berikut salah satu solusi dengan kode yang berfungsi.

## Poin Penting

Poin-poin penting dari bab ini adalah sebagai berikut:

- Transport stdio adalah mekanisme yang direkomendasikan untuk server MCP lokal.
- Transport stdio memungkinkan komunikasi yang lancar antara server dan klien MCP menggunakan aliran input dan output standar.
- Anda dapat menggunakan Inspector maupun Visual Studio Code untuk langsung menggunakan server stdio, sehingga debugging dan integrasi menjadi mudah.

## Uji pemahaman Anda

Di mana server stdio seharusnya menulis log diagnostik? Gunakan stderr; stdout membawa
pesan MCP ke klien.

## Contoh 

- [Kalkulator Java](../samples/java/calculator/README.md)
- [Kalkulator .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulator JavaScript](../samples/javascript/README.md)
- [Kalkulator TypeScript](../samples/typescript/README.md)
- [Kalkulator Python](../../../../03-GettingStarted/samples/python) 

## Selanjutnya

Setelah mempelajari cara membangun server MCP dengan transport stdio, Anda dapat menjelajahi topik yang lebih lanjut:

- **Berikutnya**: [Streaming HTTP dengan MCP (Streamable HTTP)](../06-http-streaming/README.md) - Pelajari mekanisme transport lain yang didukung untuk server jarak jauh
- **Lanjutan**: [Praktik Terbaik Keamanan MCP](../../02-Security/README.md) - Terapkan keamanan pada server MCP Anda
- **Produksi**: [Strategi Deployment](../09-deployment/README.md) - Deploy server Anda untuk penggunaan produksi

## Sumber Daya Tambahan

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Spesifikasi saat ini
- [Dokumentasi MCP SDK](https://github.com/modelcontextprotocol) - Referensi SDK untuk semua bahasa
- [Contoh Komunitas](../../06-CommunityContributions/README.md) - Contoh server lainnya dari komunitas

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->