# MCP araçları

Bu dersin hedefi [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Son aşamanız: Daha fazlasını keşfedin

**Önceki:** [MCP veritabanı ve RAG laboratuvarları](../11-MCPServerHandsOnLabs/README.md)

**Seviye:** Orta düzey. **Süre:** Bu genel bakışı ve kaynaklarını keşfetmek için 20–40 dakika
ayırın; bu süreye kurulum, indirmeler ve bulut hazırlığı dahil değildir.

MCP sunucularını bir ana uygulamaya bağlamak için veritabanı ve RAG laboratuvarlarından sonra bu isteğe bağlı son aşamayı kullanın:
sunucu araçlarını bir AI aracısının kullanımına sunan
programı. Buradaki alıştırmalar için bir
Azure dağıtımına veya çalışan bir veritabanına ihtiyacınız yok.

İstemciler, sunucular, araçlar ve araçların güvenli kullanımı hakkında şu konulardan
[temel kavramlar](../01-CoreConcepts/README.md) ve
[güvenlik](../02-Security/README.md)hakkında zaten bilgi sahibi olmalısınız. Bu terimlerden herhangi biri size yabancı geliyorsa,
önce bu modülleri gözden geçirin.

## Sonraki adımınızı seçin

1. Şu kılavuzu izleyin: [GitHub Copilot uygulamasında MCP sunucularını kullanma](./01-copilot-app/README.md)
   genel kullanıma açık bir dokümantasyon sunucusunu ve yerel bir hesap makinesini bağlamak, ardından
   gerçek bir araç sonucunu incelemek için. Kurulum hariç, adım adım kılavuz 45–90 dakika sürer.
2. Ana uygulamanın ve sunucunun davranışını mevcut belirtimle karşılaştırın. Bir
   araç çağrısının başarılı olması, kullanılan protokol sürümünü tek başına kanıtlamaz.
3. Çalışmanızla ilgili bir sunucuyu keşfetmek için aşağıdaki kaynakları kullanın. Bağlanmadan önce
   yayıncısını, izinlerini ve güvenlik yönergelerini inceleyin.

## Bilginizi sınayın

Devam etmeden önce bir AI yanıtı ile bir araç
sonucu arasındaki farkı açıklayın. Bir yanıt, sunucu çağrısı yapılmadan oluşturulabilir; araç sonucuysa
bir sunucu çağrısını ve sunucunun döndürdüğü verileri gösterir.

## Resmî MCP kaynakları

- 📘 [MCP belgeleri](https://modelcontextprotocol.io/) –
  Ayrıntılı öğreticiler ve kullanıcı kılavuzları
- 📜 [MCP belirtimi (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
  Protokol mimarisi ve teknik başvuru kaynakları
- 🧑‍💻 [MCP GitHub kuruluşu](https://github.com/modelcontextprotocol) –
  Açık kaynaklı SDK'lar, araçlar ve kod örnekleri
- 🌐 [MCP topluluğu](https://modelcontextprotocol.io/community/communication) –
  Tartışmalara katılın ve topluluğa katkıda bulunun
- 🔒 [MCP Azure güvenlik kılavuzu](https://microsoft.github.io/mcp-azure-security-guide/mcp/)
  Güvenlik en iyi uygulamaları ve risk azaltma yöntemleri

## Topluluk ve destek

### Yardım alın

- **Azure AI Discord**: [Uzman desteği almak için katılın](https://discord.com/invite/ByRwuEEgH4)
- **MCP Topluluğu**: [Daha geniş kapsamlı MCP tartışmalarına katılın](https://modelcontextprotocol.io/community/communication)

## Yolculuğu tamamlayın

Adım adım kılavuzu izledikten sonra MCP ile geliştirmek istediğiniz bir görevi seçin,
ihtiyaç duyduğu asgari araçları ve verileri belirleyin ve bağlanmadan önce bunların izinlerini
inceleyin. Bir konuyu yeniden gözden geçirmek veya öğrendiklerinizi yukarıdaki toplulukla [müfredat ana sayfasına](../README.md) dönmek için
paylaşmak üzere buraya geri dönün.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->