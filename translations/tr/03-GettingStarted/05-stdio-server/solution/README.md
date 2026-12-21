# MCP stdio sunucu çözümleri

Bu ders şu özellikleri hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

stdio dersinden [stdio dersi](../README.md)sonra bir çözüm seçin. Her kılavuz şunları açıklar:
çalışma zamanı önkoşullarını ve nasıl çalıştırılacağını. Stdio (standart giriş ve çıkış)
bir istemciyi yerel bir sürece bağlar. Ayrı olarak barındırılan bir sunucu için Streamable HTTP kullanın; eski HTTP+SSE kullanımdan kaldırılmıştır.
Ayrı olarak barındırılan bir sunucu için Streamable HTTP kullanın; eski HTTP+SSE kullanımdan kaldırılmıştır.

Bir çalışma zamanı seçin:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Çözümler, stdio üzerinden araçları gösterir. Stdio yerel bir HTTP dinleyicisine gerek bırakmaz,
ancak güvenli araç uygulamasının veya yetkilendirmenin yerini almaz. Her
kılavuzda hedef protokolü destekleyen bir istemciye yönelik talimatları izleyin.

## Sırada ne var

Şununla devam edin: [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->