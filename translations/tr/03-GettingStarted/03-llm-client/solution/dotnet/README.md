# Bu örneği çalıştırın

Bu ders, [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ile resmi C# SDK 2.4.1.

Bir modeli yerel bir hesap makinesi sunucusuna bağlayan .NET istemcisini çalıştırın.

## Öğrenecekleriniz

MCP araçlarını model araç tanımlarına dönüştürün ve seçilen bir aracı çalıştırın.

## Ön koşullar

> [!NOTE]
> Şu tür etkin bir model dağıtın: `gpt-5.1` Microsoft Foundry'de ve şunları yapılandırın:
> uç noktasını, API anahtarını ve dağıtım adını.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Şunu kullanın: [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (10.0.15 çalışma zamanı).
Depoyu tamamen klonlayın ve komutları bu dizinden çalıştırın. Sağlayıcı
istekleri ücrete tabi olabilir. Sabit aritmetik istemi ve araç tanımları
model sağlayıcısına gönderilir; bunları değiştirirseniz hassas olmayan örnekler kullanın.
Araç çağrısı bağımsız değişkenleri yazdırılır; bu nedenle çıktıyı paylaşmadan önce gözden geçirin.

MCP istemcisi protokol sürümünü sabitler: `2026-07-28` böylece keşif ve istek başına meta veriler fark edilmeden eski bir el sıkışma protokolüne geri dönmez. OpenAI istemcisi modeli doğrudan çağırır; bu örnekte sunucu tarafından başlatılan MCP örneklemesi kullanılmaz.

## Sunucuyu derleyin

İstemci, derlenmiş .NET sunucusunu şu dizinden başlatır: `02-client/solution/server`; bu nedenle önce derleyin:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Kitaplıkları yükleyin

```sh
dotnet restore
```

Bu işlem OpenAI .NET istemcisini ve Model Context Protocol SDK'sını yükler.

## Çalıştırın

```sh
dotnet run
```

Şunu seçen bir modelle `add` aracını seçtiğinde adını ve bağımsız değişkenlerini gözden geçirin ve
onaylamak için `y` girin. Reddetme veya etkileşimsiz girdi işlemin güvenli biçimde başarısız olmasına neden olur. Çıktı
aşağıdakine benzeyebilir; modelin seçimi ve yanıtı değişebilir.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

İstemci sunucu araçlarını listeler, tanımlarını modele sağlar
ve model bir araç seçtiğinde sonucu yazdırır. Bu örnek, araç sonucunu
başka bir yanıt alması için modele geri göndermez.

## Bulut kimlik bilgileri olmadan test edin

Depoyu tamamen klonladıktan sonra [.NET test yönergelerini](../../../tests/dotnet/README.md). izleyin. Test paketi yerel bir sahte model uç noktası başlatır, oluşturulan araç tanımını denetler ve etkileşimsiz bir araç çağrısının reddedildiğini doğrular. Bulut çağrısı yapmaz ve kimlik bilgilerine ihtiyaç duymaz.

Microsoft Foundry'de canlı yürütme için kimlik bilgileri ve etkin bir dağıtım gerekir.
Sahte uç nokta, bulut yetkilendirmesini veya model kullanılabilirliğini doğrulamaz.

## Sorun giderme

İstemci sunucusunu başlatamıyorsa, `dotnet build` sunucu dizininde tamamlandığını denetleyin. Sağlayıcı hatalarında uç noktayı, dağıtım adını
ve aynı terminaldeki API anahtarını denetleyin; anahtarı paylaşmayın.
Anlayıp anlamadığınızı kontrol edin

## Çevrimdışı sahte uç nokta, bulut dağıtımınıza erişimi doğrular mı? Hayır. İstemciyi ve MCP sunucusunu

bulut isteği yapmadan test eder.
Özet

## İstemci, MCP araç tanımlarını modele sağlar ve sunucuyu çağırır.

Sırada ne var?

## Şununla devam edin:

VS Code'da bir sunucu kullanma [.](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->