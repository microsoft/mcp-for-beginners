# .NET hesap makinesi istemcisi

Bu ders [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ile resmi C## SDK 2.4.1.

Yerel bir .NET hesap makinesi sunucusu başlatan bir istemci çalıştırın.

## Neler öğreneceksiniz?

Sunucuyu keşfedin ve stdio üzerinden toplama aracını çağırın.

## Ön koşullar

Şunu kullanın: [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (çalışma zamanı 10.0.15).
Deponun tam bir klonunu kullanın ve komutları bu dizinden çalıştırın.
Şunları gözden geçirin: [ilk istemci dersi](../../README.md).

İstemci, `McpClientOptions.ProtocolVersion` sürümünü `2026-07-28`olarak sabitler; bu da eski bir el sıkışma yöntemine geri dönülmesini önler. SDK sunucuyu keşfeder ve her istekle birlikte sürüm ve yetenek meta verilerini gönderir.

## -1- Sunucuyu derleyin

İstemci, derlenmiş sunucuyu kardeş
[sunucu](../server/README.md) projesinden başlatır; bu nedenle önce derleyin:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Bağımlılıkları yükleyin

```bash
dotnet restore
```

## -3- Örneği çalıştırın

```bash
dotnet run
```

İstemci `add` aracını listeler ve sonucu bildirir `Result: Sum 4`. Sunucu günlük
iletileri de stderr üzerinde görünebilir.

## Otomatik test

Deponun tam bir klonunda, [.NET test yönergelerini](../../../tests/dotnet/README.md)izleyin. Test paketi bu istemciyi çalıştırır ve `Result: Sum 4` sunucunun protokol yanıtlarına ek olarak bunu da denetler.

## Sorun giderme

İstemci sunucuyu başlatamıyorsa, kardeş `server` projesini
yukarıda gösterildiği gibi derleyin ve SDK sürümünü kontrol edin. Ardından istemciyi bu dizinden çalıştırın.

## Anladığınızı kontrol edin

Sunucuyu neden önce derlemelisiniz? Bu istemci derlenmiş sunucu derlemesini başlatır.

## Özet

İstemci sunucuyu başlatır, aracını keşfeder ve çağırır.

## Sırada ne var?

Şu dersle devam edin: [LLM istemcisi dersi](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->