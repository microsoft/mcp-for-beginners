# MCP stdio sunucusu - .NET çözümü

Bu dersin hedefi [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) resmî C# SDK 2.4.1.

## Genel Bakış

Bu çözüm, bir HTTP dinleyicisi açmak yerine standart girdi ve çıktı üzerinden iletişim kurar. SDK; keşif, istek başına sürüm ve yetenek meta verileri ile `resultType` alanlarını uygular.

## Öğrenecekleriniz

Bir stdio sunucusu başlatın ve dört aracını inceleyin.

## Ön koşullar

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (çalışma zamanı 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) Inspector 2.18.0 için
- .NET bağımlılık ekleme konusunda temel bilgi
- Şu dersi gözden geçirin: [stdio dersi](../../README.md).

## Kurulum talimatları

Komutları bu dizinden çalıştırın.

### 1. Adım: Bağımlılıkları geri yükleyin

```bash
dotnet restore
```

### 2. Adım: Projeyi derleyin

```bash
dotnet build
```

## Sunucuyu çalıştırma

stdio sunucusu, eski HTTP tabanlı sunucudan farklı çalışır. Bir web sunucusu başlatmak yerine stdin/stdout üzerinden iletişim kurar:

```bash
dotnet run
```

**Önemli**: Sunucu takılmış gibi görünecek; bu normaldir! stdin üzerinden JSON-RPC iletilerini bekliyor.
Sunucu, sağlanan adları ve sayıları stderr'e kaydeder. Hassas olmayan
örnekler kullanın ve günlükleri paylaşmadan önce gözden geçirin.

## Sunucuyu test etme

Otomatik kontroller için, tam bir depo klonundan [.NET test talimatlarını](../../../tests/dotnet/README.md) izleyin. Bu talimatlar protokol sürümünü sabitler `2026-07-28` ve keşif ile dört aracın tümünü test eder.

### Yöntem 1: MCP Inspector kullanımı (Önerilen)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Bunun sonucunda:
1. Sunucunuzu bir alt süreç olarak başlatır
2. Test için bir web arayüzü açar
3. Tüm sunucu araçlarını etkileşimli olarak test etmenizi sağlar

### Yöntem 2: Doğrudan komut satırından test

Etkileşimli arayüzü açmadan araçları listeleyin:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

npm kayıt defterinizde sabitlenmiş Inspector sürümü yoksa,
[.NET test talimatlarında](../../../tests/dotnet/README.md) kaynak kodundan nasıl
derleyeceğiniz açıklanır. Şunu kullanın: `--protocol-era modern` CLI'nin eski
varsayılanından kaçınmak için.

### Kullanılabilir araçlar

Sunucu şu araçları sağlar:

- **add_numbers(a, b)**: İki sayıyı toplar
- **multiply_numbers(a, b)**: İki sayıyı çarpar
- **get_greeting(name)**: Kişiselleştirilmiş bir selamlama oluşturur
- **get_server_info()**: Sunucu hakkında bilgi alır

C## yöntemleri şöyle adlandırılır `AddNumbers`, `MultiplyNumbers`, vb.; MCP C## SDK bunları snake_casesnake_case biçiminde yayımlar; bu nedenle araçları çağırırken bu adları kullanın.

### Claude Desktop ile test etme

Bu sunucuyu Claude Desktop ile kullanmak için şu yapılandırmayı `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

Önce derleyin ve derlenmiş DLL'nin mutlak yolunu kullanın; çünkü Claude
Desktop sunucuyu bu klasörden başlatmaz. Bu ayrıca derleme çıktısının
stdio protokolü akışına karışmasını önler.

## Proje yapısı

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Taşıma seçimi

Bu konsol uygulaması `Host.CreateApplicationBuilder()` ve `WithStdioServerTransport()`kullanır. Bir ağ hizmeti için, [Streamable HTTP örneğini](../../../06-http-streaming/solution/dotnet/README.md)kullanın; bu örnek ASP.NET Core ve `app.MapMcp()`.

**Eski kullanıma dair not:** HTTP+SSE kullanımdan kaldırılmıştır. Streamable HTTP desteklenmeye devam eder; kullanımdan kaldırılan HTTP+SSE yaklaşımıyla aynı taşıma biçimi değildir.

## Geliştirme özellikleri

- **Bağımlılık Ekleme**: Hizmetler ve günlük kaydı için tam DI desteği
- **Yapılandırılmış Günlük Kaydı**: stderr'e düzgün günlük kaydı; şu kullanılarak: `ILogger<T>`
- **Araç Öznitelikleri**: Temiz araç tanımı; şu kullanılarak: `[McpServerTool]` öznitelikler
- **Eşzamansız Destek**: Tüm araçlar eşzamansız işlemleri destekler
- **Hata İşleme**: Sorunsuz hata işleme ve günlük kaydı

## Geliştirme ipuçları

- Günlük kaydı için `ILogger` kullanın (stdout'a doğrudan asla yazmayın)
- Test etmeden önce `dotnet build` ile derleyin
- Görsel hata ayıklama için Inspector ile test edin
- Tüm günlükler stderr'e gider: `Program.cs` ayarı `LogToStandardErrorThreshold = LogLevel.Trace` varsayılan hedefi stdout olan konsol günlük kaydedicisinde belirler
- Sunucu, düzgün kapatma sinyallerini işler

Bu çözüm, .NET ve güncel MCP belirtimini kullanarak stdio taşımasını gösterir.
belirtimi.

## Sorun giderme

Inspector sunucuyu başlatamıyorsa, `dotnet build` işleminin tamamlandığını ve
derlenmiş DLL'nin yukarıda gösterilen yolda bulunduğunu kontrol edin.

## Anladığınızı kontrol edin

Sunucu günlükleri neden stderr'e yazılmalıdır? Stdout, MCP iletilerini istemciye taşır.

## Özet

Sunucu, bir HTTP bağlantı noktası açmadan stdio üzerinden araç çağrılarını işler.

## Sıradaki

Şununla devam edin: [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->