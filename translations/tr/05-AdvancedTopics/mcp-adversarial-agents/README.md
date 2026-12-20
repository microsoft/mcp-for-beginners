# MCP ile çok ajanlı hasmane akıl yürütme

Bu ders şu sürümü hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python kullanın **3.13.17**, `mcp` **2.3.0**, ve `openai` **3.44.0**, şu dosyada sabitlenmiş
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Aşama 5 · İleri Düzey · Tahmini 60–120 dakika**, kurulum, indirmeler
ve bulut sağlama işlemleri hariç. Önce [Modül 09'u](../../09-CaseStudy/README.md)
tamamlayın ve [yerel test ortamını](../README.md#run-and-validate).
Burada hasmane, ajanların karşıt savları kasıtlı olarak değerlendirdiği anlamına gelir;
bu, araç güvenlik önlemlerini aşmalarına izin vermez.
Bir temel yaklaşım, aynı soruları yanıtlamak gibi bir karşılaştırma yöntemidir;
tartışmayı bu yaklaşıma göre değerlendirirsiniz.

## Öğrenme hedefleri

- Bağımsız ajanlara, paylaşılan MCP kanıtları üzerinde karşıt akıl yürütme rolleri verin.
- Her ajanın konuşmasını ayrı tutarken kaynak bilgisini koruyun.
- Belirsizliği bildiren, sınırları belirlenmiş bir yargıç adımı ekleyin.
- Tartışmadaki uzlaşmayı doğruluktan ayırın ve araç politikasını merkezi olarak uygulayın.

## Örneği inceleyin

Bu [debate function](../../../../05-AdvancedTopics/samples/debate.py) mevcut sağlayıcı SDK'sını ve bir
resmî MCP `Client`kullanır. Aynı salt okunur kanıtı buradan alır
`route_query`ve ardından bunu birbirinden bağımsız iki Responses çağrısına gönderir:

| Rol | Yönerge |
| --- | --- |
| Lehte | Kaynağa ve belirsizliğe atıfta bulunarak iddiayı savun |
| Aleyhte | Aynı kanıtı kullanarak iddiaya karşı çık |
| Yargıç | Her iki savı da kanıtlarla karşılaştır; uzlaşma kanıt değildir |

`asyncio.TaskGroup` iki paralel sav görevinin kapsamını sınırlar ve biri başarısız olursa
diğerini iptal eder. Sonuçları ayrı bir üçüncü sağlayıcı çağrısı değerlendirir.
Her savın çıktı sınırı 400 token, yargıcınki ise 500 tokendır.
Özyinelemeli ajan oluşturma veya sınırsız tartışma döngüsü yoktur.

Kanıt, içindeki açık sentetik test verisinden gelir
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Bu,
canlı hava durumu olarak ya da sağlayıcı hatası durumunda onun yerine kullanılacak bir içerik olarak sunulmaz. Canlı araştırma
alıştırması için bunu bilinçli olarak
[test edilmiş arama sunucusuyla](../web-search-mcp/README.md)değiştirin; URL'leri ve tarihleri koruyun.

## Çalıştırma ve test etme

Şuradan `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

Test, gerçek bir modern MCP istemcisi ve taklit edilmiş bir `debate` sağlayıcıyla
çalışır. Paylaşılan kanıtı, karşıt rolleri, birbirinden ayrı çağrıları,
yargıç girdisini, çıktı bütçelerini ve hata işlemeyi denetler.
[Foundry köprüsü](../mcp-foundry-agent-integration/README.md) canlı bir ana uygulama için
dağıtım ve kimlik bilgisi örüntüsünü sağlar.

Bu ana uygulamadan tartışmayı çağırmak için yapılandırılmış sağlayıcı istemcisini,
`Client(..., mode="2026-07-28")`dağıtım adını ve sınırları belirlenmiş bir iddiayı iletin.
Sağlayıcı kimlik bilgilerini istemlerin ve araç bağımsız değişkenlerinin dışında tutun.
Yerel testler canlı model tartışmalarını yürütmez ve kalite
artışını ya da bulut faturalandırmasının davranışını ortaya koymaz. Bunları değerlendirmek için kimlik bilgileri
ve bir değerlendirme veri kümesi gerekir.

## Sınırlar ve güvenlik

İki ajan aynı yanlış varsayımı paylaşabilir. Bir yargıç, kanıttansa akıcı anlatımı
tercih edebilir. Bu örüntüyü, bilinen yanıtları olan sorular, atıf kontrolleri
ve insan incelemesi kullanarak tek ajanlı bir temel yaklaşımla değerlendirin. Hata oranının yanı sıra ek
gecikmeyi ve maliyeti de ölçün.

Araç erişimi, ana/sunucunun politika kararı olmaya devam eder. Karşıt roller,
kod yürütme, özel kaynaklara göz atma veya onayları aşma izni vermez.
Bu örnekte kasıtlı olarak gelişigüzel kod yürütme aracı sunulmaz.
Her iki ajan da alıntılasa bile, alınan metin güvenilmeyen veri olarak kalır.

MCP'de ajan geçmişini örtük olarak paylaşan bir protokol oturumu yoktur. Bu
işlev, sağlayıcılara yapılan ayrı çağrılara açık bir kanıt paketi gönderir.
Tartışma çıktılarını kalıcı olarak saklıyorsanız tanıtıcıları kimliği doğrulanmış özneye bağlayın,
saklama süresini sınırlayın ve okumalar için yeniden yetkilendirme yapın.

## Alıştırma

Belirsiz ve yanlış iddialar içeren küçük bir değerlendirme kümesi oluşturun. Tek ajanlı, tartışmalı ve insan incelemesinden geçmiş sonuçları karşılaştırın.
Başarısız bir sağlayıcı durumu ekleyin
ve uygulamanın bir sav uydurmak veya uzlaşma ilan etmek yerine başarısızlığı bildirdiğini doğrulayın.
iddia ya da uzlaşma ilan etmek.

## Kontrol ve özet

İki ajan da aynı fikirdeyse iddia kanıtlanmış olur mu? Hayır. Aynı yanlış varsayımı
veya yanıltıcı kanıtı paylaşabilirler. Kaynakları bağımsız olarak kontrol edin ve tartışmayı
bir temel yaklaşımla karşılaştırın; ana uygulama aynı araç izinlerini uygulamaya devam eder.

## Sırada ne var?

**Önceki:** [protokol özellikleri](../mcp-protocol-features/README.md) ·
**Sonraki:** başka bir konu seçmek için [ileri düzey konular dizinine](../README.md) dönün.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->