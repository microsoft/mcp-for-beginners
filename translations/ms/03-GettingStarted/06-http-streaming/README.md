# HTTP Boleh Strim dengan Model Context Protocol (MCP)

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pemula. **Anggaran masa:** 45–90 minit, tidak termasuk persediaan.
**Prasyarat:** [Pengangkutan stdio](../05-stdio-server/README.md) dan
pengetahuan asas tentang HTTP.

**Laluan:** [Sebelumnya: pengangkutan stdio](../05-stdio-server/README.md) |
[Seterusnya: MCP Inspector](../13-mcp-inspector/README.md).

Pelajaran ini memperkenalkan penstriman dengan HTTP Boleh Strim. Contoh setempat menggunakan
HTTP pada gelung balik; penggunaan jarak jauh memerlukan HTTPS serta kebenaran yang sesuai
dan kawalan rangkaian. Anda akan meneroka pengangkutan, pemberitahuan kemajuan dan
migrasi daripada pengangkutan HTTP+SSE yang lebih lama.

## Perkara yang akan dipelajari

- Pilih antara stdio dengan HTTP Boleh Strim untuk penggunaan.
- Terangkan pemberitahuan kemajuan yang terikat pada permintaan.
- Jalankan contoh HTTP setempat dan kenal pasti kawalan yang diperlukan untuk penggunaan jarak jauh.

> [!NOTE]
> Penyelesaian yang disertakan menyasarkan **Spesifikasi MCP `2026-07-28`**.
> Permintaan HTTP Boleh Strim semasa berdikari
> permintaan POST dengan `MCP-Protocol-Version` dan `Mcp-Method` pengepala, serta
> `Mcp-Name` jika diperlukan. Lihat
> [Perkara yang Berubah dalam MCP: Spesifikasi 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> sebelum menggunakan contoh ini dalam pelaksanaan baharu.

## Mekanisme Pengangkutan dan Penstriman dalam MCP

Bahagian ini meneroka pelbagai mekanisme pengangkutan yang tersedia dalam MCP dan peranannya dalam membolehkan keupayaan penstriman untuk komunikasi masa nyata antara klien dengan pelayan.

### Apakah Mekanisme Pengangkutan?

Mekanisme pengangkutan mentakrifkan cara data ditukar antara klien dengan pelayan. MCP menyokong berbilang jenis pengangkutan untuk memenuhi persekitaran dan keperluan yang berbeza:

- **stdio**: Input standard/output, sesuai untuk alat setempat dan berasaskan CLI. Ringkas tetapi tidak sesuai untuk web atau awan.
- **HTTP+SSE**: Pengangkutan jarak jauh legasi, yang ditamatkan penggunaannya dalam MCP `2025-03-26`
    dan digantikan dengan HTTP Boleh Strim. Jangan gunakannya untuk pelaksanaan baharu.
- **HTTP Boleh Strim**: Pengangkutan penstriman moden berasaskan HTTP, yang menyokong pemberitahuan dan kebolehskalaan lebih baik. Disyorkan untuk kebanyakan senario awan dan produksi.

### Jadual Perbandingan

Lihat jadual perbandingan di bawah untuk memahami perbezaan antara mekanisme pengangkutan ini:

| Pengangkutan | Status | Pemberitahuan | Kegunaan lazim |
|---|---|---|---|
| stdio | Semasa | Ya | Subproses setempat |
| HTTP+SSE | Ditamatkan | Ya | Pelaksanaan jarak jauh legasi |
| HTTP Boleh Strim | Semasa | Ya | Pelayan jarak jauh dan awan |

> **Petua:** Pemilihan pengangkutan yang tepat mempengaruhi prestasi, kebolehskalaan dan pengalaman pengguna. **HTTP Boleh Strim** disyorkan untuk aplikasi moden, boleh skala dan sedia untuk awan.

Pengangkutan standard ialah stdio dan HTTP Boleh Strim. HTTP+SSE hanya muncul dalam
contoh lama.

## Penstriman: Konsep dan Motivasi

Memahami konsep asas dan motivasi di sebalik penstriman penting untuk melaksanakan sistem komunikasi masa nyata yang berkesan.

**Penstriman** ialah teknik dalam pengaturcaraan rangkaian yang membolehkan data dihantar dan diterima dalam cebisan kecil yang mudah diurus atau sebagai jujukan peristiwa, dan bukannya menunggu sehingga keseluruhan respons tersedia. Teknik ini amat berguna untuk:

- Fail atau set data yang besar.
- Kemas kini masa nyata (cth., sembang, bar kemajuan).
- Pengiraan yang mengambil masa lama dan anda mahu pengguna sentiasa dimaklumkan.

Berikut perkara yang perlu diketahui tentang penstriman secara umum:

- Data dihantar secara beransur-ansur, bukan sekali gus.
- Klien boleh memproses data semasa data diterima.
- Mengurangkan kependaman yang dirasai dan meningkatkan pengalaman pengguna.

### Mengapa menggunakan penstriman?

Sebab menggunakan penstriman adalah seperti berikut:

- Pengguna menerima maklum balas serta-merta, bukan hanya pada penghujungnya
- Membolehkan aplikasi masa nyata dan UI yang responsif
- Penggunaan sumber rangkaian dan pengkomputeran yang lebih cekap

### Contoh: penstriman MCP semasa dan HTTP umum

Contoh Python menggunakan MCP semasa. Perbandingan ringkas Java WebFlux
di bawah ialah HTTP umum, **bukan pelaksanaan MCP**: titik akhir GETnya
tidak melaksanakan penemuan, alat atau metadata permintaan. Untuk pelaksanaan MCP Java
semasa yang lengkap, gunakan panduan [pelayan dan klien](solution/java/README.md),
yang melaporkan kemajuan semasa `calculate` panggilan alat.

#### Python

**Pelayan (Python, menggunakan aplikasi HTTP MCP rasmi):**

```python
"""Stateless MCP Streamable HTTP with request-scoped progress."""

import asyncio

from mcp.server import MCPServer
from mcp.server.mcpserver import Context
from mcp.server.transport_security import TransportSecuritySettings

mcp = MCPServer("File processing")
security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)


@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}


app = mcp.streamable_http_app(
    stateless_http=True, transport_security=security, host="127.0.0.1",
)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
```

**Klien (Python, menggunakan klien MCP rasmi):**

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

Pelayan melaporkan tiga pemberitahuan kemajuan sebelum memulangkan satu hasil alat
yang lengkap. SDK mengurus strim respons POST dan mengaitkan kemajuan
dengan panggil balik panggilan itu. Tiada kebergantungan pada `requests` atau FastAPI diperlukan.

#### Java

**Pelayan (Java, menggunakan Spring Boot dan Server-Sent Events):**

```java
@RestController
public class CalculatorController {

    @GetMapping(value = "/calculate", produces = MediaType.TEXT_EVENT_STREAM_VALUE)
    public Flux<ServerSentEvent<String>> calculate(@RequestParam double a,
                                                   @RequestParam double b,
                                                   @RequestParam String op) {
        
        double result;
        switch (op) {
            case "add": result = a + b; break;
            case "sub": result = a - b; break;
            case "mul": result = a * b; break;
            case "div": result = b != 0 ? a / b : Double.NaN; break;
            default: result = Double.NaN;
        }

        return Flux.<ServerSentEvent<String>>just(
                    ServerSentEvent.<String>builder()
                        .event("info")
                        .data("Calculating: " + a + " " + op + " " + b)
                        .build(),
                    ServerSentEvent.<String>builder()
                        .event("result")
                        .data(String.valueOf(result))
                        .build()
                )
                .delayElements(Duration.ofSeconds(1));
    }
}
```

**Klien (Java, menggunakan Spring WebFlux WebClient):**

```java
@SpringBootApplication
public class CalculatorClientApplication implements CommandLineRunner {

    private final WebClient client = WebClient.builder()
            .baseUrl("http://localhost:8080")
            .build();

    @Override
    public void run(String... args) {
        client.get()
                .uri(uriBuilder -> uriBuilder
                        .path("/calculate")
                        .queryParam("a", 7)
                        .queryParam("b", 5)
                        .queryParam("op", "mul")
                        .build())
                .accept(MediaType.TEXT_EVENT_STREAM)
                .retrieve()
                .bodyToFlux(String.class)
                .doOnNext(System.out::println)
                .blockLast();
    }
}
```

**Nota Pelaksanaan Java:**

- Menggunakan tindanan reaktif Spring Boot dengan `Flux` untuk penstriman
- `ServerSentEvent` menyediakan penstriman peristiwa berstruktur dengan jenis peristiwa
- `WebClient` dengan `bodyToFlux()` membolehkan penggunaan penstriman reaktif
- `delayElements()` mensimulasikan masa pemprosesan antara peristiwa
- Peristiwa boleh mempunyai jenis (`info`, `result`) untuk pengendalian klien yang lebih baik

### Perbandingan: Penstriman Klasik berbanding Penstriman MCP

Perbezaan cara penstriman berfungsi secara "klasik" berbanding cara ia berfungsi dalam MCP boleh digambarkan seperti berikut:

| Ciri                | Penstriman HTTP Klasik         | Penstriman MCP (Pemberitahuan)      |
|------------------------|-------------------------------|-------------------------------------|
| Respons utama          | Berbahagian                       | Satu, pada penghujungnya                      |
| Kemas kini kemajuan       | Dihantar sebagai cebisan data           | Dihantar sebagai pemberitahuan               |
| Keperluan klien    | Mesti memproses strim           | Panggil balik kemajuan SDK bagi setiap panggilan      |
| Kes penggunaan               | Fail besar, strim token AI | Kemajuan terikat pada permintaan             |

### Syor

Pilih antara titik akhir HTTP umum, seperti `/calculate`
perbandingan Java, dengan MCP berdasarkan kontrak klien. Titik akhir umum mungkin sesuai untuk
strim data ringkas; pemberitahuan kemajuan MCP membantu melaporkan status
panggilan alat yang mengambil masa lama sambil mengasingkan hasil akhir.

## Penstriman dalam MCP

Dalam MCP, respons alat akhir kekal sebagai hasil JSON-RPC yang lengkap.
Semasa permintaan sedang berjalan, strim responsnya boleh membawa
`notifications/progress` mesej yang dikaitkan dengan token kemajuan permintaan itu.

### Cara ia berfungsi

Hasil utama masih dihantar sebagai satu respons. Walau bagaimanapun, pemberitahuan boleh dihantar sebagai mesej berasingan semasa pemprosesan lalu mengemas kini klien dalam masa nyata. Klien mesti dapat mengendalikan dan memaparkan pemberitahuan ini.

### Latihan: gunakan kemajuan terikat pada permintaan

Mulakan [pelayan Python setempat](./solution/python/README.md). Klien ini
menggunakan alat yang disertakan dan bukannya mengandaikan bahawa perkhidmatan luaran yang `process_files` dihoskan menyokong spesifikasi semasa. Tiada data meninggalkan gelung balik.
Tiada data meninggalkan gelung balik.

Dengan CPython 3.13.17 dan persekitaran maya yang diaktifkan, pasang SDK:

```sh
python -m pip install "mcp==2.3.0"
```

Simpan ini sebagai `progress_client.py` dan jalankannya `python progress_client.py`:

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

Jangkakan tiga kemas kini kemajuan yang meningkat diikuti hasil fail yang lengkap.
Skrip ini menyemak `is_error` kerana alat boleh gagal walaupun HTTP berjaya.
Kemajuan tergolong dalam respons POST ini; tiada sesi protokol berterusan,
strim GET kendiri atau pengecam sesi diperlukan.

## Apakah Pemberitahuan?

Kita menyebut "Pemberitahuan"; apakah maksudnya dalam konteks MCP?

Pemberitahuan ialah mesej JSON-RPC yang tidak mempunyai `id` dan tidak
menerima respons. MCP menggunakan pemberitahuan untuk kemajuan, pembatalan dan
peristiwa sehala yang lain.

MCP `2026-07-28` tidak mempunyai jabat tangan pemulaan atau
`notifications/initialized`. SDK menghantar metadata permintaan secara berasingan
pada setiap operasi.

Pemberitahuan kelihatan seperti berikut sebagai mesej JSON:

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/progress",
  "params": {
    "progressToken": "request-42",
    "progress": 1,
    "total": 3,
    "message": "Processed file 1"
  }
}
```

Klien membekalkan token kemajuan dalam metadata permintaan yang memulakan proses.
Gunakan panggil balik kemajuan SDK dan bukannya membina token secara manual.
Kemajuan bukan saluran luar jalur: ia tergolong dalam permintaan yang sedang aktif.
Untuk diagnostik, gunakan stderr dengan stdio atau kebolehcerapan berstruktur seperti
OpenTelemetry, bukan ciri Pengelogan protokol yang telah ditamatkan.

## Melaksanakan Pemberitahuan dalam MCP

Untuk melaksanakan pemberitahuan dalam MCP, anda perlu menyediakan bahagian pelayan dan klien supaya dapat mengendalikan kemas kini masa nyata. Ini membolehkan aplikasi anda memberikan maklum balas segera kepada pengguna semasa operasi yang mengambil masa lama.

### Bahagian pelayan: Menghantar Pemberitahuan

Mari mulakan dengan bahagian pelayan. Dalam MCP, anda mentakrifkan alat yang boleh menghantar pemberitahuan semasa memproses permintaan. Pelayan menggunakan objek konteks (biasanya `ctx`) untuk menghantar mesej kepada klien.

#### Python

```python
from mcp.server.mcpserver import Context

@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}
```

Alat `process_files` melaporkan kemajuan semasa memproses fail.
`ctx.report_progress(...)` menghantar `notifications/progress`; ia tidak menggunakan
panggil balik pengelogan yang telah ditamatkan.

Pastikan penstriman respons HTTP didayakan untuk kemajuan dan berikan
`progress_callback` semasa memanggil alat. Pelayan yang disertakan berjalan seperti berikut:

```python
# app was built with stateless_http=True and Host/Origin checks.
import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)
```

#### .NET

```csharp
using System.ComponentModel;
using ModelContextProtocol;
using ModelContextProtocol.Server;

[McpServerToolType]
public sealed class FileTools
{
    [McpServerTool, Description("A tool that sends progress notifications")]
    public static async Task<string> ProcessFiles(
        string message,
        IProgress<ProgressNotificationValue> progress,
        CancellationToken cancellationToken)
    {
        for (int i = 1; i <= 3; i++)
        {
            progress.Report(new ProgressNotificationValue
            {
                Progress = i,
                Total = 3,
                Message = $"Processing file {i}/3..."
            });
            await Task.Delay(500, cancellationToken);
        }

        return $"Done: {message}";
    }
}
```

Dalam contoh .NET ini, alat `ProcessFiles` ditandakan dengan atribut `[McpServerTool]` dan menghantar tiga pemberitahuan kemajuan kepada klien semasa memproses setiap fail. SDK menyuntik parameter `IProgress<ProgressNotificationValue>` secara automatik (parameter itu tidak muncul dalam skema input alat), dan setiap panggilan `progress.Report(...)` menghantar mesej `notifications/progress` kepada klien.

Untuk mendayakan pemberitahuan dalam pelayan MCP .NET anda, pastikan anda menggunakan pengangkutan HTTP Boleh Strim daripada `ModelContextProtocol.AspNetCore` pakej:

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Configuration["AllowedHosts"] = "localhost;127.0.0.1;[::1]";
builder.WebHost.UseUrls("http://127.0.0.1:5000");

builder.Services
    .AddMcpServer()
    .WithHttpTransport(options => options.Stateless = true)
    .WithTools<FileTools>();

var app = builder.Build();
app.Use(async (context, next) =>
{
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 &&
        (origin.Count != 1 || !string.Equals(origin[0],
            $"{context.Request.Scheme}://{context.Request.Host}", StringComparison.OrdinalIgnoreCase)))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    await next(context);
});
app.MapMcp("/mcp");
app.Run();
```

### Bahagian klien: Menerima Pemberitahuan

Klien mesti melaksanakan pengendali mesej untuk memproses dan memaparkan pemberitahuan apabila diterima.

#### Python

Dalam klien latihan [ini](#exercise-consume-request-scoped-progress),
`show_progress` mengendalikan kemajuan panggilan. Penemuan wire yang jelas memasang keupayaan
pelayan sebelum `call_tool`; SDK mengaitkan kemas kini dengan
permintaan yang memulakan proses.

#### .NET

```csharp
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var transport = new HttpClientTransport(new()
{
    Endpoint = new Uri("http://127.0.0.1:5000/mcp")
});

await using var client = await McpClient.CreateAsync(transport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

// Handle progress notifications as they arrive
var progress = new Progress<ProgressNotificationValue>(p =>
    Console.WriteLine($"NOTIFICATION: {p.Progress}/{p.Total} {p.Message}"));

var result = await client.CallToolAsync(
    "process_files",
    new Dictionary<string, object?> { ["message"] = "hello" },
    progress);

Console.WriteLine(result.Content.OfType<TextContentBlock>().First().Text);
```

Dalam contoh .NET ini, klien memberikan pengendali `IProgress<ProgressNotificationValue>`
kepada `CallToolAsync`. SDK melampirkan token kemajuan pada permintaan
dan menghalakan mesej `notifications/progress` yang sepadan kepada pengendali itu.
Penjadualan panggil balik boleh mempengaruhi masa output dipaparkan. Untuk jenis pemberitahuan
lain, anda boleh mendaftarkan pengendali dengan `client.RegisterNotificationHandler(...)`.

Untuk HTTP Boleh Strim, pastikan penstriman respons didayakan dan sediakan panggil balik
kemajuan pada permintaan. Stdio juga menyokong pemberitahuan.

## Pemberitahuan Kemajuan & Senario

Bahagian ini menerangkan konsep pemberitahuan kemajuan dalam MCP, sebab pemberitahuan itu penting dan cara melaksanakannya menggunakan HTTP Boleh Strim. Anda juga akan menemui tugasan praktikal untuk mengukuhkan pemahaman anda.

Pemberitahuan kemajuan ialah mesej masa nyata yang dihantar daripada pelayan kepada klien semasa operasi yang mengambil masa lama. Daripada menunggu keseluruhan proses selesai, pelayan terus memaklumkan klien tentang status semasa. Ini meningkatkan ketelusan dan pengalaman pengguna serta memudahkan penyahpepijatan.

**Contoh:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Cara Melaksanakan Pemberitahuan Kemajuan

Berikut cara anda boleh melaksanakan pemberitahuan kemajuan dalam MCP:

- **Pada pelayan:** Gunakan `ctx.report_progress(progress, total, message)` semasa
  setiap item diproses, sebelum memulangkan hasil akhir.
- **Pada klien:** Laksanakan pengendali mesej yang mendengar dan memaparkan pemberitahuan apabila diterima. Pengendali ini membezakan pemberitahuan daripada hasil akhir.

Latihan [ini](#exercise-consume-request-scoped-progress) merangkumi klien Python yang lengkap serta pautan ke pelayannya.
merangkumi klien Python yang lengkap serta pautan ke pelayannya.

## Pertimbangan Keselamatan

Keselamatan harus menjadi keutamaan utama semasa melaksanakan mana-mana pelayan, khususnya apabila menggunakan pengangkutan berasaskan HTTP seperti HTTP Boleh Strim dalam MCP.

Apabila melaksanakan pelayan MCP dengan pengangkutan berasaskan HTTP, keselamatan menjadi perkara amat penting yang memerlukan perhatian teliti terhadap pelbagai vektor serangan dan mekanisme perlindungan.

### Gambaran Keseluruhan

Keselamatan amat penting apabila mendedahkan pelayan MCP melalui HTTP. HTTP Boleh Strim memperkenalkan permukaan serangan baharu dan memerlukan konfigurasi yang teliti.

Berikut ialah beberapa pertimbangan keselamatan utama:

- **Pengesahan Host dan Origin**: Sahkan host HTTP dan sebarang pengepala `Origin`
  seperti yang diperlukan oleh pengangkutan untuk membantu mempertahankan diri daripada pengikatan semula DNS.
  Semakan Origin bukan pengesahan; klien bukan pelayar boleh menggugurkan pengepala itu.
- **Pengikatan gelung balik**: Untuk pembangunan setempat, ikat pada alamat gelung balik
  seperti `127.0.0.1` dan bukannya antara muka awam.
- **Pengesahan**: Laksanakan pengesahan (cth., kunci API, OAuth) untuk penggunaan produksi.
- **CORS**: Konfigurasikan Perkongsian Sumber Silang Asal (CORS) untuk mengehadkan akses.
- **HTTPS**: Gunakan HTTPS dalam produksi untuk menyulitkan trafik.

### Amalan Terbaik

Selain itu, berikut ialah beberapa amalan terbaik yang perlu diikuti semasa melaksanakan keselamatan dalam pelayan penstriman MCP anda:

- Jangan sekali-kali mempercayai permintaan masuk tanpa pengesahan.
- Pantau akses dan ralat tanpa merekodkan kelayakan atau input sensitif.
- Kemas kini kebergantungan secara berkala untuk menampal kelemahan keselamatan.

### Cabaran

Anda akan menghadapi beberapa cabaran semasa melaksanakan keselamatan dalam pelayan penstriman MCP:

- Mengimbangi keselamatan dengan kemudahan pembangunan
- Memastikan keserasian dengan pelbagai persekitaran klien

## Menaik taraf daripada SSE kepada HTTP Boleh Strim

Bagi aplikasi yang menggunakan pengangkutan HTTP+SSE legasi, beralih kepada Streamable
HTTP. Server-Sent Events (SSE) kekal sebagai format respons dalam Streamable HTTP.

### Mengapa Naik Taraf?

Gunakan Streamable HTTP moden untuk pelayan MCP jauh. SSE masih boleh mengekodkan
kemajuan dalam respons POST; ini bukan alasan untuk mengekalkan pengangkutan
HTTP+SSE kendiri atau sesi protokol yang telah ditamatkan.

### Langkah Migrasi

Berikut cara untuk berhijrah daripada HTTP+SSE kepada Streamable HTTP:

- **Kemas kini pelayan** kepada aplikasi HTTP tanpa keadaan yang ditunjukkan dalam penyelesaian yang disertakan.
- **Tetapkan versi klien** kepada `2026-07-28` dan temui keupayaan sebenar secara jelas.
- **Lampirkan panggil balik kemajuan** pada setiap panggilan alat yang berjalan lama.
- **Uji kontrak wayar**: metadata permintaan, pengepala penghalaan, hasil lengkap,
  ralat versi tidak disokong dan semakan Host/Origin.

### Mengekalkan Keserasian

Sampel ini menolak rundingan legasi dan bukannya beralih secara senyap kepada versi lebih rendah.
Migrasikan klien dan pelayan secara serentak. Jika titik akhir keserasian produksi yang berasingan
diperlukan, asingkannya dan dokumentasikan penamatannya; titik akhir itu bukan sebahagian
daripada sampel spesifikasi semasa ini.

### Cabaran

Pastikan anda menangani cabaran berikut semasa migrasi:

- Memastikan semua klien dikemas kini
- Mengendalikan perbezaan dalam penghantaran pemberitahuan

### Tugasan: Bina Aplikasi MCP Penstriman Anda Sendiri

**Senario:**
Bina pelayan dan klien MCP, dengan pelayan memproses senarai item (contohnya, fail atau dokumen) dan menghantar pemberitahuan bagi setiap item yang diproses. Klien harus memaparkan setiap pemberitahuan sebaik sahaja diterima.

**Langkah-langkah:**

1. Laksanakan alat pelayan yang memproses senarai dan menghantar pemberitahuan bagi setiap item.
2. Laksanakan klien dengan panggil balik kemajuan bagi setiap panggilan untuk memaparkan kemas kini.
3. Uji pelaksanaan anda dengan menjalankan kedua-dua pelayan dan klien, kemudian perhatikan pemberitahuan yang diterima.

[Penyelesaian](./solution/README.md)

## Ringkasan

Streamable HTTP menghantar permintaan kendiri dan boleh mengembalikan pemberitahuan kemajuan
semasa permintaan sedang berjalan. Contoh gelung balik setempat memerlukan
kawalan keselamatan tambahan sebelum digunakan dari jauh.

## Uji pemahaman anda

Di manakah pemberitahuan kemajuan yang terikat pada skop permintaan diterima? Pada strim respons
bagi permintaan yang menghasilkannya, sebelum respons akhirnya.

## Bacaan Lanjut & Langkah Seterusnya?

Untuk meneruskan perjalanan anda dengan penstriman MCP dan memperluas pengetahuan, bahagian ini menyediakan sumber tambahan serta langkah seterusnya yang disarankan untuk membina aplikasi yang lebih canggih.

### Bacaan Lanjut

- [Microsoft: Membaca strim respons HTTP dalam .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Peristiwa Dihantar Pelayan (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS dalam ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Permintaan Penstriman](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Langkah Seterusnya?

- Cuba bina alat MCP yang lebih canggih menggunakan penstriman untuk analitik masa nyata, sembang atau penyuntingan kolaboratif.
- Terokai penyepaduan penstriman MCP dengan rangka kerja bahagian hadapan (React, Vue dan sebagainya) untuk kemas kini UI secara langsung.
- Seterusnya: [Menyahpepijat dengan MCP Inspector](../13-mcp-inspector/README.md).
- Pilihan: [Gunakan Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->