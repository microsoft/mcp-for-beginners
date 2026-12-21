# Başlarken

Bu ders şu hedefe yöneliktir: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![İlk MCP Sunucunuzu Oluşturun](../../../translated_images/tr/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Bu dersin videosunu izlemek için yukarıdaki görsele tıklayın)_

## Öğrenme yolunuz

Önce şunları tamamlayın: [Temel kavramlar](../01-CoreConcepts/README.md). Ardından şu dersleri izleyin:
dersleri sırayla. Bir **sunucu** araçları veya verileri sunar; bir **istemci** ona bağlanır
. Büyük dil modeli (LLM) ilk iki ders için isteğe bağlıdır.
Stdio, standart girdi ve çıktı anlamına gelir: bir ana bilgisayarın yerel bir sunucu süreciyle alışveriş yapmak için kullandığı akışlar.
mesajlar.

1. [İlk sunucunuzu oluşturun](01-first-server/README.md).
2. [Bir istemci oluşturun](02-client/README.md).
3. [İstemcinize bir LLM ekleyin](03-llm-client/README.md).
4. [Visual Studio Code'da bir sunucu kullanın](04-vscode/README.md).
5. [Yerel stdio aktarımını kullanın](05-stdio-server/README.md).
6. [Streamable HTTP'yi kullanın](06-http-streaming/README.md).
7. [Bir sunucuyu inceleyin ve hatalarını ayıklayın](13-mcp-inspector/README.md).

Sonra şunları inceleyin: [MCP güvenliği](../02-Security/README.md), ardından
[basit kimlik doğrulama](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md)ve
[Microsoft Entra güvenliği](../05-AdvancedTopics/mcp-security-entra/README.md).
Şunlar için buraya geri dönün: [test](08-testing/README.md) ve
[dağıtım](09-deployment/README.md), ardından devam edin:
[pratik uygulama](../04-PracticalImplementation/README.md).

### İsteğe bağlı yollar

Şunları keşfedin: [Microsoft Foundry Toolkit](07-aitk/README.md) veya
[diğer MCP ana bilgisayarlarını](12-mcp-hosts/README.md) yerel bir sunucuyu çalıştırabilir hâle geldikten sonra.
Temel öğrenme yolunu tamamladıktan sonra şunları deneyin: [gelişmiş sunucu kullanımı](10-advanced/README.md),
[durumsuz istekler ve açık tanıtıcılar](17-stateless-core/README.md),
[birden fazla gidiş-dönüş içeren kullanıcı girdisi](18-multi-round-trip/README.md) (şunlar dahil:
URL modu: kimlik bilgilerini açığa çıkarmadan tarayıcıda sorun),
[abonelikler ve değişiklik olayları](19-subscriptions/README.md),
[bir November eşini geçirin ve hangi protokolün çalıştığını kanıtlayın](20-migrate-legacy-peer/README.md)ya da
[MCP Apps](15-mcp-apps/README.md). Bunlar başlangıç yolunun ötesine geçer.

Bağımsız Sampling demoları kaldırıldı. Şuraya bakın:
[3.14 numaralı dersin nereye taşındığına](14-sampling/README.md): 3.18'de kullanıcıya sorun veya
5.6'da doğrudan bir modeli çağırın.

**İsteğe bağlı – bulut gerekir:** [Foundry Toolbox nedir?](16-foundry-toolbox/README.md)
bir Microsoft Foundry araç kutusundaki araçları listeler. Azure gerektirir: (ücretli kaynaklar)
ve ücretsiz başlangıç yolunun kapsamı dışındadır.

Model Context Protocol (MCP) uygulamaların LLM'lere nasıl bağlam sağladığını standartlaştıran açık bir protokoldür. MCP'yi yapay zekâ uygulamaları için bir USB-C bağlantı noktası gibi düşünün: yapay zekâ modellerini farklı veri kaynaklarına ve araçlara bağlamak için standart bir yol sunar.

## Öğrenme hedefleri

Bu dersin sonunda şunları yapabileceksiniz:

- C'de MCP için geliştirme ortamlarını kurma#, Java, Python, TypeScript ve JavaScript
- Özel özelliklere sahip temel MCP sunucuları oluşturma ve dağıtma (kaynaklar, istemler ve araçlar)
- MCP sunucularına bağlanan ana bilgisayar uygulamaları oluşturma
- MCP uygulamalarını test etme ve hatalarını ayıklama
- Yaygın kurulum sorunlarını ve çözümlerini anlama
- MCP uygulamalarınızı popüler LLM hizmetlerine bağlama

## MCP ortamınızı kurma

MCP ile çalışmaya başlamadan önce geliştirme ortamınızı hazırlamanız ve temel iş akışını anlamanız önemlidir. Bu bölüm, MCP'ye sorunsuz bir başlangıç yapmanızı sağlamak için ilk kurulum adımlarında size yol gösterecektir.

### Ön koşullar

MCP geliştirmeye başlamadan önce şunlara sahip olduğunuzdan emin olun:

- **Geliştirme ortamı**: Seçtiğiniz dil için (C#, Java, Python, TypeScript veya JavaScript)
- **IDE/Düzenleyici**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm veya herhangi bir modern kod düzenleyici
- **Paket yöneticileri**: NuGet, Maven/Gradle, pip veya npm/yarn
- **API anahtarları**: Yalnızca harici bir yapay zekâ hizmetini çağıran örnekler için; ilk
  yerel sunucu ve istemci için gerekmez. Anahtarları kaynak denetimi dışında tutun.


### Resmî SDK'lar

İlerleyen bölümlerde Python, TypeScript,
Java ve .NET kullanılarak oluşturulmuş çözümleri göreceksiniz. Resmî SDK'lar şunlardır.

MCP için SDK desteği `2026-07-28` her dil için bağımsız olarak kullanıma sunuluyor.
Bir örneği çalıştırmadan önce paket sürümünü ve desteklenen protokol revizyonları için
SDK'nın sürüm notlarını kontrol edin. Şuraya bakın:
[resmî SDK listesi](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK'sı](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoft ile iş birliği içinde sürdürülüyor
- [Java SDK'sı](https://github.com/modelcontextprotocol/java-sdk) - Spring AI ile iş birliği içinde sürdürülüyor
- [TypeScript SDK'sı](https://github.com/modelcontextprotocol/typescript-sdk) - Resmî TypeScript uygulaması
- [Python SDK'sı](https://github.com/modelcontextprotocol/python-sdk) - Resmî Python uygulaması (`MCPServer`, şu adla anılır: `FastMCP` SDK 2.x öncesinde)
- [Kotlin SDK'sı](https://github.com/modelcontextprotocol/kotlin-sdk) - Resmî Kotlin uygulaması
- [Swift SDK'sı](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AI ile iş birliği içinde sürdürülüyor
- [Rust SDK'sı](https://github.com/modelcontextprotocol/rust-sdk) - Resmî Rust uygulaması
- [Go SDK'sı](https://github.com/modelcontextprotocol/go-sdk) - Resmî Go uygulaması

## Anladıklarınızı kontrol edin

1. MCP istemcisi ile MCP sunucusu arasındaki fark nedir?
2. Hangi aktarım, yerel bir sunucuyu alt süreç olarak başlatır?
3. Bir sunucuyu diğer kullanıcılara açmadan önce neyi incelemelisiniz?

Bir MCP istemcisi, araçlar gibi yetenekleri sunan bir sunucuya bağlanır.
Stdio aktarımı yerel bir alt süreç kullanır. Bir sunucuyu başkalarının
kullanımına açmadan önce güvenlik aşamasını inceleyin.

## Önemli çıkarımlar

- MCP geliştirme ortamı kurmak, dile özgü SDK'larla kolaydır
- MCP sunucuları oluşturmak, açık şemalara sahip araçlar oluşturmayı ve kaydetmeyi içerir
- MCP istemcileri, genişletilmiş yeteneklerden yararlanmak için sunuculara ve modellere bağlanır
- Güvenilir MCP uygulamaları için test ve hata ayıklama çok önemlidir
- Dağıtım seçenekleri yerel geliştirmeden bulut tabanlı çözümlere kadar uzanır

## Pratik yapma

Bu bölümdeki tüm alıştırmaları tamamlayan bir örnekler koleksiyonumuz var. Ayrıca her bölümün kendi alıştırmaları ve ödevleri de bulunuyor.

- [Java Hesap Makinesi](./samples/java/calculator/README.md)
- [.NET Hesap Makinesi](./samples/csharp/README.md)
- [JavaScript Hesap Makinesi](./samples/javascript/README.md)
- [TypeScript Hesap Makinesi](./samples/typescript/README.md)
- [Python Hesap Makinesi](./samples/python/README.md)

## Ek kaynaklar

- [Azure'da Model Context Protocol kullanarak aracı oluşturma](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Sırada ne var?

İlk dersle başlayın: [İlk MCP Sunucunuzu Oluşturma](01-first-server/README.md)

Inspector'dan sonra, güvenlik ve test aşamalarını izleyin:
[öğrenme yolunuzda](#your-learning-path) Modül 4'e geçmeden önce.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->