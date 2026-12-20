# stdio Aktarımı Kullanan MCP Sunucusu

Bu dersin hedeflediği [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Seviye:** Başlangıç. **Tahmini süre:** Kurulum hariç 45–90 dakika.
**Ön koşul:** [İlk sunucunuz](../01-first-server/README.md).

**İzlenecek yol:** [Önceki: VS Code](../04-vscode/README.md) |
[Sonraki: Streamable HTTP](../06-http-streaming/README.md).

Yerel bir sunucu sürecini istemci başlattığında **stdio** kullanın. Kimlik doğrulamalı, ayrı olarak barındırılan bir sunucu için
**Streamable HTTP** kullanın
ve HTTP güvenlik denetimlerini uygulayın. Her iki aktarım da her koşulda diğerinden daha güvenli
veya hızlı değildir; dağıtım sınırınıza uygun olanı seçin.

stdio aktarımı, MCP mesajlarını alt sürecin standart girdi ve çıktısı üzerinden taşır.
Eski HTTP+SSE aktarımı kullanımdan kaldırılmıştır; bu, mevcut Streamable HTTP içindeki SSE yanıtlarının
kullanımdan kaldırıldığı anlamına gelmez.

## Genel Bakış

Bu derste, stdio aktarımını kullanarak MCP Sunucularının nasıl oluşturulup kullanılacağı ele alınmaktadır.

## Öğrenme Hedefleri

Bu dersin sonunda şunları yapabileceksiniz:

- stdio aktarımını kullanarak bir MCP Sunucusu oluşturmak.
- Inspector kullanarak bir MCP Sunucusunda hata ayıklamak.
- Visual Studio Code kullanarak bir MCP Sunucusunu kullanmak.
- İstemcinin yönettiği yerel bir süreç için stdio'yu, barındırılan bir sunucu için HTTP'yi seçmek.


## stdio Aktarımı - Nasıl Çalışır?

stdio aktarımı, MCP Specification içindeki iki standart aktarımdan biridir
`2026-07-28`. İşleyişi şöyledir:

- **Basit İletişim**: Sunucu, JSON-RPC mesajlarını standart girdiden okur (`stdin`) ve standart çıktıya mesaj gönderir (`stdout`).
- **Süreç tabanlı**: İstemci, MCP sunucusunu bir alt süreç olarak başlatır.
- **Mesaj Biçimi**: Mesajlar; satır sonlarıyla ayrılmış, ayrı JSON-RPC istekleri, bildirimleri veya yanıtlarıdır.
- **Günlük Kaydı**: Sunucu, UTF-8 dizelerini standart hataya yazabilir (`stderr`) günlük kaydı amacıyla.

### Temel Gereksinimler:
- Mesajlar satır sonlarıyla AYRILMALIDIR ve satır içi yeni satırlar İÇERMEMELİDİR
- Sunucu, geçerli bir MCP mesajı olmayan hiçbir şeyi `stdout` akışına yazmamalıdır
- İstemci, geçerli bir MCP mesajı olmayan hiçbir şeyi sunucunun `stdin` akışına yazmamalıdır

### TypeScript

Bu [TypeScript örneği](#typescript-stdio-server-example) eski bir el sıkışma bağlantısı yerine modern
sunma giriş noktasını kullanır.

### Python

Bu [Python uygulaması](#step-1-create-a-basic-stdio-server) SDK 1.x'te `MCPServer`
(adlı bir öğe oluşturur `FastMCP` , araçları dekoratörlerle kaydeder ve)başlatır
stdio aktarımını kullanarak. `server.run(transport="stdio")`.

### .NET

Bu parça aktarımı yapılandırır; aşağıdaki eksiksiz örnekte ayrıca
sınıfı `Tools` tanımlanır.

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

Eski HTTP+SSE aktarımını kullanan sunuculardan farklı olarak, stdio sunucuları:

- Web sunucusu kurulumu veya HTTP uç noktaları gerektirmez
- İstemci tarafından alt süreç olarak başlatılır
- stdin/ve stdout akışları üzerinden iletişim kurar
- Uygulaması ve hata ayıklaması daha kolaydır

## Alıştırma: stdio Sunucusu Oluşturma

Sunucumuzu oluştururken iki noktayı göz önünde bulundurmamız gerekir:

- İstemci sunucuyu alt süreç olarak başlatır ve onunla stdin/ve stdout üzerinden iletişim kurar; bu nedenle web sunucusu veya HTTP uç noktaları gerekmez.
- stdout, JSON-RPC mesajlarına ayrılmıştır; bu yüzden tüm günlükler stderr'e yazılmalıdır.

## Uygulama: Basit bir MCP stdio sunucusu oluşturma

Bu uygulamada, bir MCP istemcisinin çağırabileceği araçlara sahip yerel bir stdio sunucusu oluşturun.

### Ön Koşullar

- Python 3.10 veya üzeri
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- Eşzamansız programlamaya ilişkin temel bilgiler

## Kullanımdan kaldırılan SSE yaklaşımından temel farklar

Burada kullanımdan kaldırılan yaklaşım, Streamable HTTP tarafından kullanılan SSE yanıt biçimi değil,
eski HTTP+SSE aktarımıdır.

**stdio Aktarımı (Mevcut Standart):**

- Basit alt süreç modeli - istemci sunucuyu alt süreç olarak başlatır
- stdin/ve stdout üzerinden JSON-RPC mesajlarıyla iletişim
- HTTP sunucusu kurulumu gerekmez
- Yerel sunucu süreci için ağ dinleyicisi gerekmez
- Hata ayıklama ve geliştirme daha kolaydır

**HTTP+SSE aktarımı** (şu sürümden beri kullanımdan kaldırılmıştır:
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- SSE uç noktalarına sahip bir HTTP sunucusu gerektirir
- Web sunucusu altyapısıyla daha karmaşık kurulum
- HTTP uç noktaları için ek güvenlik değerlendirmeleri
- Web tabanlı senaryolarda yerini artık Streamable HTTP almıştır

### stdio aktarımıyla sunucu oluşturma

stdio sunucumuzu oluşturmak için şunları yapmamız gerekir:

1. **Gerekli kitaplıkları içe aktarın** - MCP sunucusu bileşenlerine ve stdio aktarımına ihtiyacımız var
2. **Bir sunucu örneği oluşturun** - Sunucuyu yetenekleriyle birlikte tanımlayın
3. **Araçları tanımlayın** - Sunmak istediğimiz işlevleri ekleyin
4. **Aktarımı ayarlayın** - stdio iletişimini yapılandırın
5. **Sunucuyu çalıştırın** - Sunucuyu başlatın ve mesajları işleyin

Bunu adım adım oluşturalım:

### 1. Adım: Temel bir stdio sunucusu oluşturma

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

### 2. Adım: Daha fazla araç ekleme

Bu işlevleri şuraya ekleyin: `server.py` öncesine `if __name__ == "__main__"`
bloğu. Aksi takdirde sunucu, işlevler kaydedilmeden önce başlar.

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

### 3. Adım: Sunucuyu çalıştırma

Kodu şu adla kaydedin: `server.py` ve komut satırından çalıştırın:

```bash
python server.py
```

Sunucu başlar ve stdin'den girdi bekler. stdio aktarımı üzerinden JSON-RPC mesajları kullanarak iletişim kurar.

### 4. Adım: Inspector ile test etme

Sunucunuzu MCP Inspector kullanarak test edebilirsiniz:

1. Inspector'ı başlatın: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Şunu seçin: **modern** protokol dönemini seçin ve sunucunuza bağlanın
3. Oluşturduğunuz araçları test edin

## stdio sunucunuzda hata ayıklama

### MCP Inspector'ı kullanma

MCP Inspector, MCP sunucularında hata ayıklamak ve onları test etmek için değerli bir araçtır. stdio sunucunuzla şu şekilde kullanabilirsiniz:

1. **Inspector'ı çalıştırın**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Modern protokol modunu seçin ve bağlanın**, ardından sunucunuzu test edin:
   - Sunucu yeteneklerini görüntüleyin
   - Araçları farklı parametrelerle test edin
   - JSON-RPC mesajlarını izleyin
   - Bağlantı sorunlarında hata ayıklayın

npm kayıt defteriniz Inspector 2.18.0'ı sunmuyorsa şu kaynağa bakın:
[CLI'yi kaynaktan derleme alternatifi](../13-mcp-inspector/README.md#installation).

### VS Code'u kullanma

Inspector kendi sunucu sürecini başlatır. VS Code'dan ayrı bir hata ayıklama başlatması
başka bir süreç başlatır; dolayısıyla bu süreçteki kesme noktaları Inspector'ın
sunucusunu gözlemlemez. stderr günlüklerini kullanın veya
istemcinin başlattığı sürece hata ayıklayıcı bağlayın.

### Yaygın hata ayıklama ipuçları

- Günlük kaydı için `stderr` kullanın - MCP mesajları için ayrıldığından `stdout` akışına asla yazmayın
- Tüm JSON-RPC mesajlarının satır sonlarıyla ayrıldığından emin olun
- Karmaşık işlevler eklemeden önce basit araçlarla test edin
- Mesaj biçimlerini doğrulamak için Inspector'ı kullanın

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## stdio sunucunuzu Claude Desktop'a bağlama

MCP stdio sunucunuzu oluşturduktan sonra, Claude Desktop'a
ayrı bir ana bilgisayar olarak bağlayabilirsiniz; ancak bunun için MCP istemcisinin sunucunuzun protokol sürümünü desteklemesi gerekir.
Copilot ile VS Code kullanıyorsanız
[VS Code dersini](../04-vscode/README.md) izleyin.

### Yapılandırma

1. **Bir MCP sunucusu girdisi ekleyin** şuraya: `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) veya `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Dosya yoksa oluşturun ve mevcut girdileri koruyun.
   Örnek yolu, sunucunuzun mutlak yolu ile değiştirin:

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

   Şunu ayarlayın: `command` sunucunun bağımlılıklarını
   yüklediğiniz ortamdaki Python çalıştırılabilir dosyasına. Windows yollarındaki ters eğik çizgileri
   JSON'da `\\` şeklinde kaçış karakteriyle belirtin.

2. **Claude'u yeniden başlatın**: Yeni sunucu yapılandırmasını yüklemek için Claude'u kapatıp yeniden açın.

3. **Bağlantıyı test edin**: Claude ile bir konuşma başlatın ve sunucunuzun araçlarını kullanmayı deneyin:
   - "Beni selamlama aracını kullanarak selamlar mısın?"
   - "15 ile 27'nin toplamını hesapla"
   - "Sunucu bilgisi nedir?"

### TypeScript stdio sunucusu örneği

Depoya alınmış [TypeScript çözümü](solution/typescript/README.md) bu dört aracı uygular. Eksiksiz giriş noktası şöyledir:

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

### .NET stdio sunucusu örneği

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

## Özet

Bu güncellenmiş derste şunları öğrendiniz:

- Mevcut **stdio aktarımını**
- kullanarak yerel MCP sunucuları oluşturmayı
- Kullanımdan kaldırılan HTTP+SSE aktarımını stdio ve Streamable HTTP'den ayırt etmeyi
- MCP istemcilerinin çağırabileceği araçlar oluşturmayı
- MCP Inspector ile sunucunuzda hata ayıklamayı

stdio, yerel bir alt süreç için HTTP dinleyicisi açılmasını önler. Ancak
uzak dağıtımlarda yetkilendirmenin, güvenli araç tasarımının veya modern HTTP aktarımının
yerini almaz.


## Alıştırma: stdio sunucunuzu test etme

stdio sunucunuzu oluşturduğunuza göre, doğru çalıştığından emin olmak için test edelim.

### Ön Koşullar

1. Inspector 2.18.0 için Node.js ve npm kullanılabilir olmalıdır.
2. Sunucu kodunuzu şu adla kaydedin: `server.py`.

### Inspector ile test etme

1. **Inspector'ı sunucunuzla başlatın**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Web arayüzünü açın**, modern protokol modunu seçin ve bağlanın.

3. **Araçları test edin**: 
   - Şunu deneyin: `get_greeting` aracını farklı adlarla
   - Şunu test edin: `calculate_sum` aracını çeşitli sayılarla
   - Sunucu meta verilerini görmek için `get_server_info` aracını çağırın

4. **İletişimi izleyin**: Inspector, istemci ile sunucu arasında alınıp verilen JSON-RPC mesajlarını gösterir.

### Görmeniz gerekenler

Sunucunuz doğru şekilde başladığında şunları görmelisiniz:
- Inspector'da listelenen sunucu yetenekleri
- Test edilebilir araçlar
- Başarılı JSON-RPC mesaj alışverişleri
- Arayüzde görüntülenen araç yanıtları

### Yaygın sorunlar ve çözümleri

**Sunucu başlamıyor:**
- Tüm bağımlılıkların yüklü olduğunu kontrol edin: `pip install "mcp[cli]>=2.3.0,<3"`
- Python sözdizimini ve girintileri doğrulayın
- Konsolda hata mesajlarını arayın

**Araçlar görünmüyor:**
- Dekoratörlerin `@server.tool()` mevcut olduğundan emin olun
- Araç işlevlerinin, şundan önce tanımlandığını kontrol edin: `main()`
- Sunucunun doğru yapılandırıldığını doğrulayın

**Bağlantı sorunları:**
- Sunucunun stdio aktarımını doğru kullandığından emin olun
- Başka süreçlerin etkileşimde bulunmadığını kontrol edin
- Inspector komutunun sözdizimini doğrulayın

## Ödev

Sunucunuza yerel bir araç ekleyin ve bunu birkaç girdiyle test edin. Harici bir API
çağırmayı seçerseniz hassas verileri göndermekten kaçının ve API'nin yanıtını
güvenilmeyen veri olarak değerlendirin.
## Çözüm

[Çözüm](./solution/README.md) Çalışan kod içeren olası bir çözüm burada.

## Temel Çıkarımlar

Bu bölümün temel çıkarımları şunlardır:

- stdio aktarımı, yerel MCP sunucuları için önerilen mekanizmadır.
- stdio aktarımı, standart girdi ve çıktı akışlarını kullanarak MCP sunucuları ile istemcileri arasında sorunsuz iletişim sağlar.
- stdio sunucularını doğrudan kullanmak için hem Inspector'ı hem de Visual Studio Code'u kullanabilirsiniz; böylece hata ayıklama ve tümleştirme kolaylaşır.

## Bilginizi sınayın

stdio sunucusu tanılama günlüklerini nereye yazmalıdır? stderr'i kullanın; stdout
istemciye MCP mesajları taşır.

## Örnekler 

- [Java Hesap Makinesi](../samples/java/calculator/README.md)
- [.NET Hesap Makinesi](../../../../03-GettingStarted/samples/csharp)
- [JavaScript Hesap Makinesi](../samples/javascript/README.md)
- [TypeScript Hesap Makinesi](../samples/typescript/README.md)
- [Python Hesap Makinesi](../../../../03-GettingStarted/samples/python) 

## Sırada ne var?

Artık stdio aktarımıyla MCP sunucuları oluşturmayı öğrendiğinize göre daha ileri konuları inceleyebilirsiniz:

- **Sonraki**: [MCP ile HTTP Akış İletişimi (Streamable HTTP)](../06-http-streaming/README.md) - Uzak sunucular için desteklenen diğer aktarım mekanizmasını öğrenin
- **İleri Düzey**: [MCP Güvenliği için En İyi Uygulamalar](../../02-Security/README.md) - MCP sunucularınızda güvenliği uygulayın
- **Üretim**: [Dağıtım Stratejileri](../09-deployment/README.md) - Sunucularınızı üretim ortamında kullanıma alın

## Ek Kaynaklar

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Güncel belirtim
- [MCP SDK Belgeleri](https://github.com/modelcontextprotocol) - Tüm diller için SDK başvuruları
- [Topluluk Örnekleri](../../06-CommunityContributions/README.md) - Topluluktan daha fazla sunucu örneği

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->