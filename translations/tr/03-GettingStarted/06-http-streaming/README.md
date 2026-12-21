# Model Context Protocol ile Streamable HTTP (MCP)

Bu ders [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Seviye:** Başlangıç. **Tahmini süre:** Kurulum hariç 45–90 dakika.
**Ön koşul:** [stdio aktarımı](../05-stdio-server/README.md) ve
HTTP'ye temel düzeyde aşinalık.

**İzlenecek yol:** [Önceki: stdio aktarımı](../05-stdio-server/README.md) |
[Sonraki: MCP Inspector](../13-mcp-inspector/README.md).

Bu derste Streamable HTTP ile akış kullanımı tanıtılıyor. Yerel örneklerde
döngüsel adres üzerinden HTTP kullanılır; uzaktan dağıtım için HTTPS, uygun yetkilendirme
ve ağ denetimleri gerekir. Aktarımları, ilerleme bildirimlerini ve eski HTTP+SSE aktarımından
geçişi inceleyeceksiniz.

## Öğrenecekleriniz

- Bir dağıtım için stdio ile Streamable HTTP arasında seçim yapın.
- İstek kapsamındaki ilerleme bildirimlerini açıklayın.
- Yerel bir HTTP örneğini çalıştırın ve uzaktan dağıtım için gereken denetimleri belirleyin.

> [!NOTE]
> Depoya eklenmiş çözümler şu hedefe yöneliktir: **MCP belirtimi `2026-07-28`**.
> Güncel Streamable HTTP istekleri kendi içinde tamamdır
> POST istekleri ve `MCP-Protocol-Version` ile `Mcp-Method` başlıkları; ayrıca gerektiğinde
> `Mcp-Name` . Bkz.
> [MCP'de Neler Değişti: 2026-07-28 Belirtimi](../../01-CoreConcepts/mcp-2026-07-28.md)
> bu örnekleri yeni bir uygulamada kullanmadan önce.

## MCP'de Aktarım Mekanizmaları ve Akış

Bu bölüm, MCP'de kullanılabilen farklı aktarım mekanizmalarını ve istemciler ile sunucular arasında gerçek zamanlı iletişim için akış özelliklerini etkinleştirmedeki rollerini inceler.

### Aktarım Mekanizması Nedir?

Aktarım mekanizması, istemci ile sunucu arasında verilerin nasıl değiş tokuş edildiğini tanımlar. MCP, farklı ortam ve gereksinimlere uyacak çeşitli aktarım türlerini destekler:

- **stdio**: Standart girdi//çıktı; yerel ve CLI tabanlı araçlar için uygundur. Basittir ancak web veya bulut için uygun değildir.
- **HTTP+SSE**: Eski uzak aktarım; MCP'de kullanımdan kaldırılmıştır `2025-03-26`
    ve yerini Streamable HTTP almıştır. Yeni uygulamalarda kullanmayın.
- **Streamable HTTP**: Bildirimleri ve daha iyi ölçeklenebilirliği destekleyen modern, HTTP tabanlı akış aktarımı. Çoğu üretim ve bulut senaryosu için önerilir.

### Karşılaştırma Tablosu

Bu aktarım mekanizmaları arasındaki farkları anlamak için aşağıdaki karşılaştırma tablosuna göz atın:

| Aktarım | Durum | Bildirimler | Tipik kullanım |
|---|---|---|---|
| stdio | Güncel | Evet | Yerel alt süreçler |
| HTTP+SSE | Kullanımdan kaldırıldı | Evet | Eski uzak uygulamalar |
| Streamable HTTP | Güncel | Evet | Uzak ve bulut sunucuları |

> **İpucu:** Doğru aktarımı seçmek performansı, ölçeklenebilirliği ve kullanıcı deneyimini etkiler. **Streamable HTTP** modern, ölçeklenebilir ve buluta hazır uygulamalar için önerilir.

Standart aktarımlar stdio ve Streamable HTTP'dir. HTTP+SSE yalnızca
eski örneklerde yer alır.

## Akış: Kavramlar ve Gerekçeler

Etkili gerçek zamanlı iletişim sistemleri uygulamak için akışın temel kavramlarını ve nedenlerini anlamak şarttır.

**Akış** ağ programlamasında, tüm yanıtın hazır olmasını beklemek yerine verilerin küçük, yönetilebilir parçalar halinde veya bir olay dizisi olarak gönderilip alınmasını sağlayan bir tekniktir. Bu özellikle şu durumlarda yararlıdır:

- Büyük dosyalar veya veri kümeleri.
- Gerçek zamanlı güncellemeler (ör. sohbet, ilerleme çubukları).
- Kullanıcıyı bilgilendirmek istediğiniz uzun süren hesaplamalar.

Akışla ilgili üst düzeyde bilmeniz gerekenler şunlardır:

- Veriler tek seferde değil, aşamalı olarak iletilir.
- İstemci, verileri geldikçe işleyebilir.
- Algılanan gecikmeyi azaltır ve kullanıcı deneyimini iyileştirir.

### Neden akış kullanılır?

Akış kullanmanın nedenleri şunlardır:

- Kullanıcılar yalnızca işlem sonunda değil, hemen geri bildirim alır.
- Gerçek zamanlı uygulamaları ve duyarlı kullanıcı arayüzlerini mümkün kılar.
- Ağ ve işlem kaynaklarının daha verimli kullanılmasını sağlar.

### Örnek: güncel MCP ve genel HTTP akışı

Python örneği güncel MCP'yi kullanır. Aşağıdaki kısa Java WebFlux karşılaştırması
genel HTTP'yi gösterir; **bir MCP uygulaması değildir**: GET uç noktası
keşif, araçlar veya istek meta verilerini uygulamaz. Güncel Java MCP uygulamalarının tamamı için
sunucu ve istemci kılavuzunu kullanın; bu kılavuz [ilerleme bildirimleri](solution/java/README.md),
bir araç çağrısı sırasında iletir. `calculate` araç çağrısı.

#### Python

**Sunucu (Python, resmi MCP HTTP uygulamasını kullanıyor):**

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

**İstemci (Python, resmi MCP istemcisini kullanıyor):**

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

Sunucu, tek bir tamamlanmış araç sonucu döndürmeden önce üç ilerleme bildirimi gönderir.
SDK, POST yanıt akışını yönetir ve ilerleme güncellemelerini çağrıyla ilişkilendirir.
Çağrının geri çağrısı. Herhangi bir `requests` veya FastAPI bağımlılığı gerekmez.

#### Java

**Sunucu (Java, Spring Boot ve Server-Sent Events kullanıyor):**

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

**İstemci (Java, Spring WebFlux WebClient kullanıyor):**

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

**Java Uygulamasıyla İlgili Notlar:**

- Spring Boot'un reaktif yığınını `Flux` akış için kullanır
- `ServerSentEvent` olay türleriyle yapılandırılmış olay akışı sağlar
- `WebClient` ile `bodyToFlux()` reaktif akış tüketimini etkinleştirir
- `delayElements()` olaylar arasında işlem süresini taklit eder
- Olayların türleri olabilir (`info`, `result`) daha iyi istemci işleme için

### Karşılaştırma: Geleneksel Akış ve MCP Akışı

Akışın "klasik" biçimde çalışma şekli ile MCP'de çalışma şekli arasındaki farklar şöyle gösterilebilir:

| Özellik                | Klasik HTTP Akışı         | MCP Akışı (Bildirimler)      |
|------------------------|-------------------------------|-------------------------------------|
| Ana yanıt          | Parçalı                       | Sonda tek yanıt                      |
| İlerleme güncellemeleri       | Veri parçaları olarak gönderilir           | Bildirim olarak gönderilir               |
| İstemci gereksinimleri    | Akışı işlemelidir           | Çağrı başına SDK ilerleme geri çağrısı      |
| Kullanım alanı               | Büyük dosyalar, yapay zekâ belirteç akışları | İstek kapsamındaki ilerleme             |

### Öneriler

Java `/calculate`
karşılaştırmasındaki gibi genel bir HTTP uç noktası ile MCP arasında, istemci sözleşmesine göre seçim yapın. Genel bir uç nokta
basit veri akışlarına uygun olabilir; MCP ilerleme bildirimleri, nihai sonucu ayrı tutarken
uzun süren araç çağrılarının durumunu bildirmeye yardımcı olur.

## MCP'de Akış

MCP'de nihai araç yanıtı, eksiksiz bir JSON-RPC sonucu olarak kalır.
İstek sürerken yanıt akışı,
`notifications/progress` o isteğin ilerleme belirteciyle ilişkilendirilmiş iletileri taşıyabilir.

### Nasıl çalışır?

Ana sonuç yine tek bir yanıt olarak gönderilir. Ancak işleme sırasında ayrı iletiler olarak bildirimler gönderilebilir ve böylece istemci gerçek zamanlı güncellenebilir. İstemcinin bu bildirimleri işleyip görüntüleyebilmesi gerekir.

### Alıştırma: istek kapsamındaki ilerlemeyi tüketme

Başlatın: [yerel Python sunucusunu](./solution/python/README.md). Bu istemci
depoya eklenmiş `process_files` aracını kullanır; harici bir
barındırılan hizmetin güncel belirtimi desteklediğini varsaymaz. Hiçbir veri döngüsel adresin dışına çıkmaz.

CPython 3.13.17 ve etkinleştirilmiş bir sanal ortamla SDK'yı yükleyin:

```sh
python -m pip install "mcp==2.3.0"
```

Bunu şu adla kaydedin: `progress_client.py` ve çalıştırın: `python progress_client.py`:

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

Üç ilerleme güncellemesinin giderek arttığını ve ardından eksiksiz dosya sonucunun döndürüldüğünü görmeniz gerekir.
Komut dosyası şunu denetler: `is_error` çünkü HTTP başarılı olsa bile araç başarısız olabilir.
İlerleme bu POST yanıtına aittir; kalıcı bir protokol oturumu,
bağımsız bir GET akışı veya oturum tanımlayıcısı gerekmez.

## Bildirim Nedir?

"Bildirim" dedik; MCP bağlamında bu ne anlama geliyor?

Bildirim, şu öğeye sahip olmayan bir JSON-RPC iletisidir: `id` ve
yanıt almaz. MCP; ilerleme, iptal ve
diğer tek yönlü olaylar için bildirimleri kullanır.

MCP `2026-07-28` bir başlatma el sıkışması veya
`notifications/initialized`kullanmaz. SDK, istek meta verilerini her işlemde bağımsız olarak gönderir.
her işlemde bağımsız olarak gönderir.

JSON iletisi olarak bildirim şöyle görünür:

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

İstemci, ilerleme belirtecini başlatma isteğinin meta verilerinde sağlar.
Belirteçleri elle oluşturmak yerine SDK ilerleme geri çağrılarını kullanın.
İlerleme, bant dışı bir kanal değildir: etkin isteğe aittir.
Tanılama için stdio ile stderr'yi veya
kullanımdan kaldırılmış protokol Logging özelliği yerine OpenTelemetry gibi yapılandırılmış gözlemlenebilirlik araçlarını kullanın.

## MCP'de Bildirimleri Uygulama

MCP'de bildirimleri uygulamak için sunucu ve istemci taraflarını gerçek zamanlı güncellemeleri işleyecek şekilde ayarlamanız gerekir. Bu, uzun süren işlemler sırasında uygulamanızın kullanıcılara anında geri bildirim vermesini sağlar.

### Sunucu tarafı: Bildirim Gönderme

Sunucu tarafıyla başlayalım. MCP'de, istekleri işlerken bildirim gönderebilen araçlar tanımlarsınız. Sunucu, istemciye ileti göndermek için bağlam nesnesini kullanır (genellikle `ctx`) istemciye ileti göndermek için.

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

Bu `process_files` aracı dosyaları işlerken ilerleme bildirir.
`ctx.report_progress(...)` gönderir `notifications/progress`; kullanımdan kaldırılmış günlük kaydı geri çağrısını kullanmaz.
kullanımdan kaldırılmış günlük kaydı geri çağrısını kullanmaz.

İlerleme için HTTP yanıt akışını etkin tutun ve aracı çağırırken bir
`progress_callback` sağlayın. Depoya eklenmiş sunucu şu şekilde çalışır:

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

Bu .NET örneğinde, `ProcessFiles` aracı şu öznitelikle işaretlenmiştir: `[McpServerTool]` ve her dosyayı işlerken istemciye üç ilerleme bildirimi gönderir. SDK, `IProgress<ProgressNotificationValue>` parametresini otomatik olarak ekler (bu parametre aracın girdi şemasında görünmez)ve her `progress.Report(...)` çağrısı istemciye bir `notifications/progress` iletisi gönderir.

.NET MCP sunucunuzda bildirimleri etkinleştirmek için, `ModelContextProtocol.AspNetCore` paketindeki Streamable HTTP aktarımını kullandığınızdan emin olun:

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

### İstemci tarafı: Bildirimleri Alma

İstemci, bildirimleri geldikçe işleyip görüntülemek için bir ileti işleyicisi uygulamalıdır.

#### Python

İçindeki [alıştırma istemcisi](#exercise-consume-request-scoped-progress),
`show_progress` çağrının ilerlemesini işler. Açık kablo keşfi,
öncesinde sunucunun özelliklerini yükler; SDK güncellemeleri `call_tool`başlatıcı istekle ilişkilendirir.
başlatıcı istekle ilişkilendirir.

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

Bu .NET örneğinde istemci bir `IProgress<ProgressNotificationValue>`
işleyicisini `CallToolAsync`öğesine iletir. SDK, isteğe bir ilerleme belirteci ekler
ve eşleşen `notifications/progress` iletilerini bu işleyiciye yönlendirir.
Geri çağrı zamanlaması, çıktının ne zaman görüneceğini etkileyebilir. Diğer bildirim
türleri için, şu yöntemle bir işleyici kaydedebilirsiniz: `client.RegisterNotificationHandler(...)`.

Streamable HTTP için yanıt akışını etkin tutun ve istekte bir ilerleme
geri çağrısı sağlayın. stdio da bildirimleri destekler.

## İlerleme Bildirimleri ve Senaryolar

Bu bölümde MCP'deki ilerleme bildirimleri kavramı, neden önemli oldukları ve Streamable HTTP kullanılarak nasıl uygulanacakları açıklanır. Ayrıca öğrendiklerinizi pekiştirecek uygulamalı bir ödev de bulacaksınız.

İlerleme bildirimleri, uzun süren işlemler sırasında sunucudan istemciye gönderilen gerçek zamanlı iletilerdir. Tüm işlemin bitmesini beklemek yerine sunucu, istemciyi mevcut durum hakkında bilgilendirir. Bu, şeffaflığı ve kullanıcı deneyimini iyileştirir, hata ayıklamayı da kolaylaştırır.

**Örnek:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### İlerleme Bildirimleri Nasıl Uygulanır?

MCP'de ilerleme bildirimlerini şöyle uygulayabilirsiniz:

- **Sunucuda:** kullanın `ctx.report_progress(progress, total, message)` şu durumda
  her öğe işlendiğinde, nihai sonucu döndürmeden önce.
- **İstemcide:** Bildirimleri geldikçe dinleyip görüntüleyen bir ileti işleyicisi uygulayın. Bu işleyici, bildirimleri nihai sonuçtan ayırır.

Bu [alıştırma](#exercise-consume-request-scoped-progress) eksiksiz bir
Python istemcisi içerir ve sunucusuna bağlantı verir.

## Güvenlikle İlgili Hususlar

Herhangi bir sunucuyu uygularken güvenlik en önemli öncelik olmalıdır; bu, özellikle MCP'de Streamable HTTP gibi HTTP tabanlı aktarımlar kullanıldığında geçerlidir.

HTTP tabanlı aktarımlarla MCP sunucuları uygularken güvenlik büyük önem taşır; çeşitli saldırı vektörlerine ve koruma mekanizmalarına dikkat edilerek yapılandırma yapılması gerekir.

### Genel Bakış

MCP sunucularını HTTP üzerinden kullanıma açarken güvenlik kritik önemdedir. Streamable HTTP yeni saldırı yüzeyleri oluşturur ve dikkatli yapılandırma gerektirir.

Dikkate alınması gereken bazı temel güvenlik konuları şunlardır:

- **Host ve Origin doğrulaması**: DNS yeniden bağlama saldırılarına karşı korumaya yardımcı olması için HTTP host değerini ve aktarımın gerektirdiği tüm `Origin`
  başlıklarını doğrulayın.
  Origin denetimleri kimlik doğrulama değildir; tarayıcı dışı istemciler başlığı göndermeyebilir.
- **Döngüsel adrese bağlama**: Yerel geliştirme için döngüsel bir adrese bağlanın;
  örneğin `127.0.0.1` genel bir arayüz yerine.
- **Kimlik doğrulama**: Kimlik doğrulamayı uygulayın (ör. API anahtarları, OAuth) üretim dağıtımları için.
- **CORS**: Kaynaklar Arası Kaynak Paylaşımı'nı yapılandırın (CORS) erişimi kısıtlayacak ilkeleri.
- **HTTPS**: Trafiği şifrelemek için üretimde HTTPS kullanın.

### En İyi Uygulamalar

Ayrıca MCP akış sunucunuzda güvenliği uygularken izlemeniz gereken bazı en iyi uygulamalar şunlardır:

- Gelen istekleri doğrulamadan asla güvenilir kabul etmeyin.
- Kimlik bilgilerini veya hassas girdileri günlüğe kaydetmeden erişimi ve hataları izleyin.
- Güvenlik açıklarını gidermek için bağımlılıkları düzenli olarak güncelleyin.

### Zorluklar

MCP akış sunucularında güvenliği uygularken bazı zorluklarla karşılaşacaksınız:

- Güvenlik ile geliştirme kolaylığı arasında denge kurmak
- Çeşitli istemci ortamlarıyla uyumluluğu sağlamak

## SSE'den Streamable HTTP'ye geçiş

Eski HTTP+SSE aktarımını kullanan uygulamalar için Streamable
HTTP. Sunucu Tarafından Gönderilen Olaylar (SSE) Streamable HTTP içinde bir yanıt biçimi olmaya devam eder.

### Neden Yükseltme Yapmalı?

Uzak MCP sunucuları için modern Streamable HTTP kullanın. SSE,
bir POST yanıtındaki ilerlemeyi yine de kodlayabilir; bu, kullanımdan kaldırılmış
bağımsız HTTP+SSE aktarımını veya protokol oturumunu korumak için bir neden değildir.

### Geçiş Adımları

HTTP+SSE'den Streamable HTTP'ye şu şekilde geçiş yapabilirsiniz:

- **Sunucuyu güncelleyin** sürüm deposuna eklenmiş çözümde gösterilen durum bilgisi tutmayan HTTP uygulamasını kullanacak şekilde.
- **İstemciyi sabitleyin** şu sürüme `2026-07-28` ve gerçek yetenekleri açıkça keşfedin.
- **Bir ilerleme geri çağrısı ekleyin** her uzun süren araç çağrısına.
- **İletim sözleşmesini test edin**: istek meta verilerini, yönlendirme üst bilgilerini, eksiksiz sonuçları,
  desteklenmeyen sürüm hatalarını ve Host/Origin denetimlerini.

### Uyumluluğu Korumak

Bu örnekler, eski sürüme sessizce geri dönmek yerine eski protokol anlaşmasını reddeder.
İstemcileri ve sunucuları birlikte geçirin. Ayrı bir üretim uyumluluk
uç noktası gerekiyorsa bunu yalıtın ve kullanımdan kaldırılacağını belgeleyin; bu uç nokta
bu güncel belirtim örneklerinin bir parçası değildir.

### Zorluklar

Geçiş sırasında aşağıdaki zorlukları ele aldığınızdan emin olun:

- Tüm istemcilerin güncellenmesini sağlamak
- Bildirimlerin iletilmesindeki farklılıkları ele almak

### Ödev: Kendi Akış Destekli MCP Uygulamanızı Oluşturun

**Senaryo:**
Sunucunun bir öğe listesini (ör. dosyaları veya belgeleri) işlediği ve işlenen her öğe için bir bildirim gönderdiği bir MCP sunucusu ve istemcisi oluşturun. İstemci, her bildirim geldiğinde onu görüntülemelidir.

**Adımlar:**

1. Bir listeyi işleyen ve her öğe için bildirim gönderen bir sunucu aracı uygulayın.
2. Güncellemeleri görüntülemek için çağrı başına bir ilerleme geri çağrısı kullanan bir istemci uygulayın.
3. Sunucuyu ve istemciyi birlikte çalıştırarak uygulamanızı test edin ve bildirimleri gözlemleyin.

[Çözüm](./solution/README.md)

## Özet

Streamable HTTP, kendi içinde bütünlük taşıyan istekler gönderir ve bir istek sürerken
ilerleme bildirimleri döndürebilir. Yerel geri döngü örnekleri, uzaktan dağıtımdan önce
ek güvenlik denetimleri gerektirir.

## Anlayıp Anlamadığınızı Kontrol Edin

İstek kapsamındaki ilerleme bildirimleri nereye ulaşır? Bunları oluşturan isteğin
yanıt akışına, nihai yanıtından önce ulaşır.

## Ek Okuma ve Sonraki Adımlar

MCP akışları konusundaki yolculuğunuza devam etmeniz ve bilginizi genişletmeniz için bu bölüm, daha gelişmiş uygulamalar oluşturmaya yönelik ek kaynaklar ve önerilen sonraki adımları sunar.

### Ek Okuma

- [Microsoft: .NET'te HTTP yanıt akışlarını okuma](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Sunucu Tarafından Gönderilen Olaylar (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: ASP.NET Core'da CORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Akış İstekleri](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Sırada Ne Var?

- Gerçek zamanlı analiz, sohbet veya ortak düzenleme için akış kullanan daha gelişmiş MCP araçları oluşturmayı deneyin.
- MCP akışlarını ön uç çerçeveleriyle tümleştirmeyi keşfedin (React, Vue vb.) canlı kullanıcı arayüzü güncellemeleri için.
- Sonraki: [MCP Inspector ile Hata Ayıklama](../13-mcp-inspector/README.md).
- İsteğe bağlı: [Microsoft Foundry Toolkit'i kullanın](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->