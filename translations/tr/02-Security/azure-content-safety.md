# Azure Content Safety ile İleri Düzey MCP Güvenliği

Bu ders şu hedef kitleye yöneliktir: [MCP belirtimi 2026-07-28][mcp-spec].
Güncel [yetkilendirme gereksinimlerini](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ve [güvenlikle ilgili en iyi uygulamaları](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
içerik denetimi eklemeden önce uygulayın. İçerik filtreleme bir savunma katmanıdır,
bir işlemin yetkilendirildiğinin veya araç çıktısının güvenli olduğunun kanıtı değildir.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Düzey:** Başlangıç-orta düzey kavram. **Tahmini süre:** 20 dakika,
kurulum hariç.

**Ön koşullar:** Önce [güvenlik dersini](./README.md) tamamlayın. Bir
**jailbreak girişimi** bir yapay zekâ sistemini güvenlik önlemlerini yok saymaya yöneltmeye çalışır.
İçerik denetimi metinleri riskler açısından inceler; bir çağrı yapanın
izni olup olmadığına karar vermez. Bu kavram için Azure hesabı veya dağıtım gerekmez.

## Öğrenme hedefleri

Bu kavramı okuduktan sonra şunları yapabileceksiniz:

- İçerik denetiminin riskli metinleri belirlemeye nasıl yardımcı olabileceğini açıklayın.
- Denetim sonucunun başarılı olmasının neden yetkilendirmenin yerini tutmadığını açıklayın.

JWT ve MRTR hakkında bilgi için [ileri düzey terimlere](./README.md#terms-for-the-advanced-references).

> **Ele Alınan OWASP MCP Riski**: [MCP06 - Amaç Akışının Saptırılması](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety, MCP uygulamalarınızın güvenliğini artırabilecek çeşitli güçlü araçlar sunar. Uygulamalı deneyim kazanmak için şu kaynağa bakın: [MCP Güvenlik Zirvesi Atölyesi (Sherpa)](https://azure-samples.github.io/sherpa/) Kamp 3: I/O Güvenliği.

## Prompt Shields

Microsoft'un yapay zekâ Prompt Shields özelliği, doğrudan ve dolaylı istem enjeksiyonu
girişimlerini şu yollarla algılamaya yardımcı olur:

1. **Gelişmiş Algılama**: İçeriğe gömülü kötü amaçlı talimatları belirlemek için makine öğrenimini kullanır.
2. **Spotlighting**: Yapay zekâ sistemlerinin geçerli talimatlarla harici girdileri ayırt etmesine yardımcı olmak için girdi metnini dönüştürür.
3. **Ayraçlar ve Veri İşaretleme**: Güvenilir ve güvenilmeyen veriler arasındaki sınırları işaretler.
4. **Content Safety Entegrasyonu**: Jailbreak girişimlerini ve zararlı içeriği algılamak için Azure AI Content Safety ile birlikte çalışır.
5. **Sürekli Güncellemeler**: Microsoft, gelişen tehditlere karşı koruma mekanizmalarını düzenli olarak günceller.

## MCP ile Azure Content Safety'yi Uygulama

Bir uygulama birden çok denetimi bir arada kullanabilir:
- İşlemeden önce girdileri tarama
- Döndürmeden önce çıktıları doğrulama
- Bilinen zararlı kalıplar için engelleme listeleri kullanma
- Azure'un sürekli güncellenen içerik güvenliği modellerinden yararlanma

## İstek ve güven sınırlarını koruyun

Her isteği bağımsız olarak yetkilendirin. Gerekli `_meta` alanları
ve HTTP `MCP-Protocol-Version`, `Mcp-Method`, ayrıca geçerli `Mcp-Name`
başlıkları gönderimden önce doğrulayın. MCP el sıkışması veya protokol oturumu yoktur.
Kullanın: `server/discover`, açık araç bağımsız değişkenleri ve sorumlu kimliğe bağlı durum
tanıtıcıları; bunları [modül kontrol listesinde](./README.md#secure-the-current-request-model).

açıklandığı şekilde kullanın. Bir sınıflandırıcı içeriği kabul etse bile, alınan belgeleri ve araç çıktılarını güvenilmeyen veri olarak değerlendirin.
Araç izinlerini kısıtlayın, dosya sistemi erişimini sınırlandırın
ve hassas işlemler için onay isteyin. Bir algılayıcı enjeksiyonu kaçırabilir;
asla yeni izinler vermemeli veya JWT/kapsam doğrulamasının yerini almamalıdır.
MRTR yeniden denemeleri için yeniden yetkilendirme ve içerik denetimleri gerekir.

## Anladığınızı kontrol edin

Yetkili bir çağrı yapan, alınan bir belgenin özetini ister. Bir içerik
denetimi hizmeti belgeyi işaretlemez, ancak belgede başka dosyaların
başka bir yere gönderilmesi yönünde bir talimat vardır. Asistan bu dosyaları göndermeli mi?

**Yanıt:** Hayır. Bir algılayıcı saldırıyı kaçırabilir ve denetim sonucunun başarılı olması, dosya gönderme
izni vermez. Belgeyi güvenilmeyen içerik olarak değerlendirin; önerilen işlemi ayrıca
yetkilendirin ve uygun durumlarda işlem için onay isteyin.

## Azure Content Safety Kaynakları

MCP sunucularınızda Azure Content Safety'yi uygulama hakkında daha fazla bilgi edinmek için şu resmî kaynaklara başvurun:

1. [Azure AI Content Safety Belgeleri](https://learn.microsoft.com/azure/ai-services/content-safety/) - Azure Content Safety için resmî belgeler.
2. [Prompt Shield Belgeleri](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - İstem enjeksiyonu saldırılarını nasıl önleyeceğinizi öğrenin.
3. [Content Safety API Başvurusu](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Content Safety'yi uygulamaya yönelik ayrıntılı API başvurusu.
4. [Hızlı başlangıç: Azure Content Safety ile C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - C kullanarak hızlı uygulama kılavuzu#.
5. [Content Safety İstemci Kitaplıkları](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Çeşitli programlama dilleri için istemci kitaplıkları.
6. [Jailbreak Girişimlerini Algılama](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Jailbreak girişimlerini algılama ve önlemeye yönelik özel yönergeler.
7. [Azure AI güvenliğiyle ilgili en iyi uygulamalar](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - İçerik filtreleme ve Prompt Shields dâhil, derinlemesine savunma yönergeleri.

Daha kapsamlı bir uygulama için [Azure Content Safety Uygulama Kılavuzumuza](./azure-content-safety-implementation.md).

## bakın.

İçerik denetimi riskli metinleri belirlemeye yardımcı olur, ancak güvenilmeyen içeriği
yetkilendirilmiş bir talimata dönüştürmez.

## Sırada Ne Var?

- Önceki: [Güvenlik dersi](./README.md)
- İsteğe bağlı sonraki adım: [Azure Content Safety uygulama modeli](./azure-content-safety-implementation.md)
- Şuraya dön: [Güvenlik Modülüne Genel Bakış](./README.md)
- Temel yolculuğa devam edin: [Basit kimlik doğrulama](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->