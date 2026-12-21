# .NET istemcisi için hesap makinesi sunucusu

Bu ders [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ile resmi C## SDK 2.4.1.

.NET istemcisi tarafından kullanılan hesap makinesi sunucusunu oluşturun.

## Öğrenecekleriniz

Bir stdio sunucusu başlatıp yardımcı istemciye bağlayın.

## Ön koşullar

Şunu kullanın: [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (çalışma zamanı 10.0.15) ve deponun tam bir klonunu edinin.
Şunu inceleyin: [ilk istemci dersi](../../README.md).

## Oluşturma ve çalıştırma

Bu dizinden:

```shell
dotnet build
dotnet run --no-build
```

Sunucu stdio isteklerini bekler ve stderr'e günlük kaydı yazar. SDK; keşif, istek başına protokol meta verileri ve sonuç zarflarını yönetir. Sunucunun `add` aracı tamsayı bağımsız değişkenleri alır `a` ve `b`; `a=2, b=4` şunu döndürür `Sum 6`.

Şu [temel istemci](../dotnet/README.md) derlenmiş sunucuyu otomatik olarak başlatır. İstemci için ayrı bir sunucu sürecini çalışır durumda bırakmayın.

## Test etme

Depo kök dizininden başlayarak şuradaki talimatları izleyin: [.NET test talimatları](../../../tests/dotnet/README.md). Test paketi, sunucuyu keşfetmek, listelemek ve çağırmak için katı bir `2026-07-28` istemci kullanır `add`ve başlatma el sıkışması olmadan desteklenmeyen sürüm hatalarını doğrular.

## Sorun giderme

İstemci sunucuyu başlatamıyorsa şunu bu dizinde çalıştırın: `dotnet build` bu dizinde
ve .NET 10 SDK'sının seçili olduğunu kontrol edin.

## Anladığınızı kontrol edin

.NET istemcisi için ayrı bir sunucu sürecine ihtiyacınız var mı? Hayır. İstemci
derlenmiş sunucuyu otomatik olarak başlatır.

## Özet

Yardımcı istemci, derlenmiş bu sunucuyu bir alt süreç olarak başlatır.

## Sırada ne var?

Şunu çalıştırın: [temel .NET istemcisi](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->