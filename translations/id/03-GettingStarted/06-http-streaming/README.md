# Streamable HTTP dengan Model Context Protocol (MCP)

Pelajaran ini mengacu pada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Pemula. **Perkiraan waktu:** 45–90 menit, tidak termasuk penyiapan.
**Prasyarat:** [Transport stdio](../05-stdio-server/README.md) dan
pemahaman dasar tentang HTTP.

**Urutan pembelajaran:** [Sebelumnya: transport stdio](../05-stdio-server/README.md) |
[Berikutnya: MCP Inspector](../13-mcp-inspector/README.md).

Pelajaran ini memperkenalkan streaming dengan Streamable HTTP. Contoh lokal menggunakan
HTTP melalui loopback; penerapan jarak jauh memerlukan HTTPS dan otorisasi yang sesuai
serta kontrol jaringan. Anda akan mempelajari transport, notifikasi progres, dan
migrasi dari transport HTTP+SSE yang lebih lama.

## Yang akan Anda pelajari

- Memilih antara stdio dan Streamable HTTP untuk suatu penerapan.
- Menjelaskan notifikasi progres yang cakupannya terbatas pada permintaan.
- Menjalankan contoh HTTP lokal dan mengidentifikasi kontrol yang diperlukan untuk penerapan jarak jauh.

> [!NOTE]
> Solusi yang disertakan dalam repositori mengacu pada **Spesifikasi MCP `2026-07-28`**.
> Permintaan Streamable HTTP saat ini bersifat mandiri
> permintaan POST dengan `MCP-Protocol-Version` serta `Mcp-Method` header, ditambah
> `Mcp-Name` jika diwajibkan. Lihat
> [Yang Berubah di MCP: Spesifikasi 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> sebelum menggunakan contoh ini dalam implementasi baru.

## Mekanisme Transport dan Streaming di MCP

Bagian ini membahas berbagai mekanisme transport yang tersedia di MCP serta perannya dalam memungkinkan kemampuan streaming untuk komunikasi real-time antara klien dan server.

### Apa itu Mekanisme Transport?

Mekanisme transport menentukan cara pertukaran data antara klien dan server. MCP mendukung beberapa jenis transport untuk memenuhi berbagai lingkungan dan kebutuhan:

- **stdio**: masukan standar/keluaran, cocok untuk alat lokal dan berbasis CLI. Sederhana, tetapi tidak cocok untuk web atau cloud.
- **HTTP+SSE**: Transport jarak jauh lama yang sudah usang di MCP `2025-03-26`
    dan digantikan oleh Streamable HTTP. Jangan gunakan untuk implementasi baru.
- **Streamable HTTP**: Transport streaming modern berbasis HTTP yang mendukung notifikasi dan skalabilitas lebih baik. Direkomendasikan untuk sebagian besar skenario produksi dan cloud.

### Tabel Perbandingan

Lihat tabel perbandingan di bawah ini untuk memahami perbedaan antara mekanisme transport tersebut:

| Transport | Status | Notifikasi | Penggunaan umum |
|---|---|---|---|
| stdio | Saat ini | Ya | Subproses lokal |
| HTTP+SSE | Usang | Ya | Implementasi jarak jauh lama |
| Streamable HTTP | Saat ini | Ya | Server jarak jauh dan cloud |

> **Tips:** Pemilihan transport yang tepat berdampak pada kinerja, skalabilitas, dan pengalaman pengguna. **Streamable HTTP** direkomendasikan untuk aplikasi modern, skalabel, dan siap digunakan di cloud.

Transport standar adalah stdio dan Streamable HTTP. HTTP+SSE hanya muncul dalam
contoh yang lebih lama.

## Streaming: Konsep dan Motivasi

Memahami konsep dasar dan motivasi di balik streaming sangat penting untuk menerapkan sistem komunikasi real-time yang efektif.

**Streaming** adalah teknik dalam pemrograman jaringan yang memungkinkan data dikirim dan diterima dalam potongan kecil yang mudah dikelola atau sebagai rangkaian peristiwa, alih-alih menunggu seluruh respons siap. Teknik ini sangat berguna untuk:

- Berkas atau kumpulan data berukuran besar.
- Pembaruan real-time (misalnya, obrolan, bilah progres).
- Komputasi berdurasi lama yang mengharuskan pengguna terus mendapat informasi.

Berikut hal-hal yang perlu diketahui tentang streaming secara umum:

- Data dikirim secara bertahap, bukan sekaligus.
- Klien dapat memproses data saat data tiba.
- Mengurangi latensi yang dirasakan dan meningkatkan pengalaman pengguna.

### Mengapa menggunakan streaming?

Alasan menggunakan streaming adalah sebagai berikut:

- Pengguna langsung mendapat umpan balik, bukan hanya di akhir
- Memungkinkan aplikasi real-time dan antarmuka pengguna yang responsif
- Penggunaan sumber daya jaringan dan komputasi yang lebih efisien

### Contoh: streaming MCP saat ini dan HTTP umum

Contoh Python menggunakan MCP saat ini. Perbandingan singkat Java WebFlux
di bawah ini adalah HTTP umum, **bukan implementasi MCP**: titik akhir GET-nya
tidak mengimplementasikan penemuan, alat, atau metadata permintaan. Untuk implementasi MCP Java saat ini yang lengkap,
gunakan panduan [server dan klien](solution/java/README.md),
yang melaporkan progres selama `calculate` pemanggilan alat.

#### Python

**Server (Python, menggunakan aplikasi HTTP MCP resmi):**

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

**Klien (Python, menggunakan klien MCP resmi):**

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

Server mengirim tiga notifikasi progres sebelum mengembalikan satu hasil alat
yang lengkap. SDK mengelola aliran respons POST dan mengaitkan progres
dengan callback pemanggilan. Tidak diperlukan dependensi `requests` atau FastAPI.

#### Java

**Server (Java, menggunakan Spring Boot dan Server-Sent Events):**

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

**Catatan Implementasi Java:**

- Menggunakan tumpukan reaktif Spring Boot dengan `Flux` untuk streaming
- `ServerSentEvent` menyediakan streaming peristiwa terstruktur dengan jenis peristiwa
- `WebClient` dengan `bodyToFlux()` memungkinkan konsumsi streaming reaktif
- `delayElements()` menyimulasikan waktu pemrosesan di antara peristiwa
- Peristiwa dapat memiliki jenis (`info`, `result`) agar penanganan klien lebih baik

### Perbandingan: Streaming Klasik vs Streaming MCP

Perbedaan cara kerja streaming secara "klasik" dan cara kerjanya di MCP dapat digambarkan sebagai berikut:

| Fitur                | Streaming HTTP Klasik         | Streaming MCP (Notifikasi)      |
|------------------------|-------------------------------|-------------------------------------|
| Respons utama          | Terpotong-potong                       | Satu, di akhir                      |
| Pembaruan progres       | Dikirim sebagai potongan data           | Dikirim sebagai notifikasi               |
| Persyaratan klien    | Harus memproses aliran           | Callback progres SDK per pemanggilan      |
| Kasus penggunaan               | Berkas besar, aliran token AI | Progres yang cakupannya terbatas pada permintaan             |

### Rekomendasi

Pilih antara titik akhir HTTP umum, seperti `/calculate`
perbandingan Java, dan MCP berdasarkan kontrak klien. Titik akhir umum mungkin cocok untuk
aliran data sederhana; notifikasi progres MCP membantu melaporkan status
pemanggilan alat yang berlangsung lama, sementara hasil akhirnya tetap terpisah.

## Streaming di MCP

Di MCP, respons akhir alat tetap berupa hasil JSON-RPC yang lengkap.
Saat permintaan sedang diproses, aliran responsnya dapat membawa
`notifications/progress` pesan yang dikorelasikan dengan token progres permintaan tersebut.

### Cara kerjanya

Hasil utama tetap dikirim sebagai satu respons. Namun, notifikasi dapat dikirim sebagai pesan terpisah selama pemrosesan sehingga klien dapat diperbarui secara real-time. Klien harus mampu menangani dan menampilkan notifikasi tersebut.

### Latihan: menggunakan progres yang cakupannya terbatas pada permintaan

Jalankan [server Python lokal](./solution/python/README.md). Klien ini
menggunakan `process_files` alat yang disertakan dalam repositori, bukan mengasumsikan layanan eksternal yang
dihosting mendukung spesifikasi saat ini. Tidak ada data yang keluar dari loopback.

Dengan CPython 3.13.17 dan lingkungan virtual yang sudah diaktifkan, instal SDK:

```sh
python -m pip install "mcp==2.3.0"
```

Simpan ini sebagai `progress_client.py` lalu jalankan `python progress_client.py`:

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

Tunggu tiga pembaruan progres yang nilainya terus meningkat, lalu hasil berkas yang lengkap.
Skrip memeriksa `is_error` karena alat dapat gagal meskipun HTTP berhasil.
Progres termasuk dalam respons POST ini; tidak diperlukan sesi protokol persisten,
aliran GET mandiri, atau pengenal sesi.

## Apa itu Notifikasi?

Kita menyebutnya "Notifikasi"; apa artinya dalam konteks MCP?

Notifikasi adalah pesan JSON-RPC yang tidak memiliki `id` dan tidak
menerima respons. MCP menggunakan notifikasi untuk progres, pembatalan, dan
peristiwa satu arah lainnya.

MCP `2026-07-28` tidak memiliki jabat tangan inisialisasi atau
`notifications/initialized`. SDK mengirim metadata permintaan secara terpisah
pada setiap operasi.

Notifikasi berbentuk seperti berikut sebagai pesan JSON:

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

Klien memberikan token progres di metadata permintaan yang memulai proses.
Gunakan callback progres SDK alih-alih membuat token secara manual.
Progres bukan saluran di luar pita: progres merupakan bagian dari permintaan aktif.
Untuk diagnostik, gunakan stderr dengan stdio atau observabilitas terstruktur seperti
OpenTelemetry, bukan fitur Logging protokol yang sudah usang.

## Menerapkan Notifikasi di MCP

Untuk menerapkan notifikasi di MCP, Anda perlu menyiapkan sisi server dan klien agar dapat menangani pembaruan real-time. Dengan demikian, aplikasi Anda dapat memberikan umpan balik langsung kepada pengguna selama operasi yang berlangsung lama.

### Sisi server: Mengirim Notifikasi

Mari mulai dari sisi server. Di MCP, Anda menentukan alat yang dapat mengirim notifikasi saat memproses permintaan. Server menggunakan objek konteks (biasanya `ctx`) untuk mengirim pesan kepada klien.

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

Alat `process_files` melaporkan progres saat memproses berkas.
`ctx.report_progress(...)` mengirim `notifications/progress`; alat ini tidak menggunakan callback pencatatan yang
sudah usang.

Pastikan streaming respons HTTP tetap diaktifkan untuk progres, dan berikan
`progress_callback` saat memanggil alat. Server yang disertakan dalam repositori dijalankan sebagai berikut:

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

Dalam contoh .NET ini, alat `ProcessFiles` ditandai dengan atribut `[McpServerTool]` dan mengirim tiga notifikasi progres kepada klien saat memproses setiap berkas. SDK menyisipkan parameter `IProgress<ProgressNotificationValue>` secara otomatis (parameter tersebut tidak muncul dalam skema masukan alat), dan setiap pemanggilan `progress.Report(...)` mengirim pesan `notifications/progress` kepada klien.

Untuk mengaktifkan notifikasi di server MCP .NET, pastikan Anda menggunakan transport Streamable HTTP dari paket `ModelContextProtocol.AspNetCore` :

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

### Sisi klien: Menerima Notifikasi

Klien harus menerapkan penangan pesan untuk memproses dan menampilkan notifikasi saat tiba.

#### Python

Dalam [klien latihan](#exercise-consume-request-scoped-progress),
`show_progress` menangani progres pemanggilan. Penemuan wire eksplisit memasang
kapabilitas server sebelum `call_tool`; SDK mengaitkan pembaruan dengan
permintaan yang memulainya.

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

Dalam contoh .NET ini, klien memberikan penangan `IProgress<ProgressNotificationValue>`
kepada `CallToolAsync`. SDK menyertakan token progres dalam permintaan
dan mengarahkan pesan `notifications/progress` yang cocok kepada penangan tersebut.
Penjadwalan callback dapat memengaruhi waktu keluarnya keluaran. Untuk jenis notifikasi
lainnya, Anda dapat mendaftarkan penangan dengan `client.RegisterNotificationHandler(...)`.

Untuk Streamable HTTP, tetap aktifkan streaming respons dan berikan callback
progres pada permintaan. Stdio juga mendukung notifikasi.

## Notifikasi Progres & Skenario

Bagian ini menjelaskan konsep notifikasi progres di MCP, alasan pentingnya, serta cara menerapkannya menggunakan Streamable HTTP. Anda juga akan menemukan tugas praktik untuk memperkuat pemahaman.

Notifikasi progres adalah pesan real-time yang dikirim dari server ke klien selama operasi yang berlangsung lama. Alih-alih menunggu seluruh proses selesai, server terus memperbarui klien tentang status terkini. Hal ini meningkatkan transparansi dan pengalaman pengguna, serta mempermudah proses debug.

**Contoh:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Cara Menerapkan Notifikasi Progres

Berikut cara menerapkan notifikasi progres di MCP:

- **Di server:** Gunakan `ctx.report_progress(progress, total, message)` saat setiap item diproses, sebelum mengembalikan hasil akhir.
  Di klien
- **Terapkan penangan pesan yang mendengarkan dan menampilkan notifikasi saat tiba. Penangan ini membedakan notifikasi dari hasil akhir.:** Latihan

Latihan [ini](#exercise-consume-request-scoped-progress) mencakup klien Python lengkap dan tautan ke servernya.
Klien Python dan tautan ke servernya.

## Pertimbangan Keamanan

Keamanan harus menjadi prioritas utama saat menerapkan server apa pun, terutama saat menggunakan transport berbasis HTTP seperti Streamable HTTP di MCP.

Saat menerapkan server MCP dengan transport berbasis HTTP, keamanan menjadi perhatian utama yang memerlukan penanganan cermat terhadap berbagai vektor serangan dan mekanisme perlindungan.

### Ikhtisar

Keamanan sangat penting saat mengekspos server MCP melalui HTTP. Streamable HTTP menghadirkan permukaan serangan baru dan memerlukan konfigurasi yang cermat.

Berikut beberapa pertimbangan keamanan utama:

- **Validasi Host dan Origin**: Validasi host HTTP dan header `Origin`
  sesuai persyaratan transport untuk membantu mencegah DNS rebinding.
  Pemeriksaan Origin bukan autentikasi; klien non-browser dapat menghilangkan header tersebut.
- **Pengikatan loopback**: Untuk pengembangan lokal, ikat ke alamat loopback
  seperti `127.0.0.1` alih-alih antarmuka publik.
- **Autentikasi**: Terapkan autentikasi (misalnya, kunci API, OAuth) untuk penerapan produksi.
- **CORS**: Konfigurasikan Cross-Origin Resource Sharing (CORS) untuk membatasi akses.
- **HTTPS**: Gunakan HTTPS di lingkungan produksi untuk mengenkripsi lalu lintas.

### Praktik Terbaik

Selain itu, berikut beberapa praktik terbaik yang perlu diikuti saat menerapkan keamanan di server streaming MCP:

- Jangan pernah memercayai permintaan masuk tanpa validasi.
- Pantau akses dan kesalahan tanpa mencatat kredensial atau masukan sensitif.
- Perbarui dependensi secara berkala untuk menambal kerentanan keamanan.

### Tantangan

Anda akan menghadapi beberapa tantangan saat menerapkan keamanan di server streaming MCP:

- Menyeimbangkan keamanan dengan kemudahan pengembangan
- Memastikan kompatibilitas dengan berbagai lingkungan klien

## Beralih dari SSE ke Streamable HTTP

Untuk aplikasi yang menggunakan transport HTTP+SSE lama, migrasikan ke Streamable
HTTP. Server-Sent Events (SSE) tetap menjadi format respons dalam Streamable HTTP.

### Mengapa Harus Melakukan Upgrade?

Gunakan Streamable HTTP modern untuk server MCP jarak jauh. SSE masih dapat mengirim
pembaruan progres dalam respons POST; hal ini bukan alasan untuk tetap menggunakan
transport HTTP+SSE mandiri atau sesi protokol yang sudah usang.

### Langkah Migrasi

Berikut cara bermigrasi dari HTTP+SSE ke Streamable HTTP:

- **Perbarui server** agar menggunakan aplikasi HTTP stateless yang ditampilkan dalam solusi yang disertakan.
- **Tetapkan versi klien** ke `2026-07-28` dan temukan kapabilitas yang sebenarnya secara eksplisit.
- **Lampirkan callback progres** pada setiap pemanggilan alat yang berjalan lama.
- **Uji kontrak wire**: metadata permintaan, header perutean, hasil lengkap,
  serta pemeriksaan Host/Origin yang tidak didukung.

### Mempertahankan Kompatibilitas

Contoh-contoh ini menolak negosiasi lama alih-alih diam-diam menurunkan versi.
Migrasikan klien dan server secara bersamaan. Jika endpoint kompatibilitas produksi
terpisah diperlukan, isolasikan dan dokumentasikan penghentiannya; endpoint tersebut bukan bagian
dari contoh-contoh spesifikasi saat ini.

### Tantangan

Pastikan Anda mengatasi tantangan berikut selama migrasi:

- Memastikan semua klien diperbarui
- Menangani perbedaan dalam pengiriman notifikasi

### Tugas: Bangun Aplikasi MCP Streaming Anda Sendiri

**Skenario:**
Bangun server dan klien MCP tempat server memproses daftar item (misalnya file atau dokumen) dan mengirim notifikasi untuk setiap item yang diproses. Klien harus menampilkan setiap notifikasi saat diterima.

**Langkah-langkah:**

1. Implementasikan alat server yang memproses daftar dan mengirim notifikasi untuk setiap item.
2. Implementasikan klien dengan callback progres per pemanggilan untuk menampilkan pembaruan.
3. Uji implementasi Anda dengan menjalankan server dan klien, lalu amati notifikasinya.

[Solusi](./solution/README.md)

## Ringkasan

Streamable HTTP mengirim permintaan mandiri dan dapat mengembalikan notifikasi
progres saat permintaan sedang berlangsung. Contoh loopback lokal memerlukan
kontrol keamanan tambahan sebelum diterapkan untuk penggunaan jarak jauh.

## Uji Pemahaman Anda

Di mana notifikasi progres yang terkait dengan permintaan diterima? Di aliran respons
untuk permintaan yang menghasilkannya, sebelum respons akhirnya.

## Bacaan Lanjutan & Langkah Berikutnya

Untuk melanjutkan perjalanan Anda mempelajari streaming MCP dan memperluas pengetahuan, bagian ini menyediakan sumber daya tambahan dan langkah selanjutnya yang disarankan untuk membangun aplikasi yang lebih canggih.

### Bacaan Lanjutan

- [Microsoft: Membaca aliran respons HTTP di .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS di ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Permintaan Streaming](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Langkah Berikutnya

- Cobalah membangun alat MCP yang lebih canggih dengan streaming untuk analitik waktu nyata, obrolan, atau pengeditan kolaboratif.
- Jelajahi integrasi streaming MCP dengan framework frontend (React, Vue, dll.) untuk pembaruan UI langsung.
- Berikutnya: [Debugging dengan MCP Inspector](../13-mcp-inspector/README.md).
- Opsional: [Gunakan Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->