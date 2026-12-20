# 3.14. dersin taşındığı yer: kullanıcıya veya modele sorun

Bu ders [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bağımsız blog özeti ve ürün açıklaması örnekleri
kaldırıldı. Sampling, yükü
çok turlu bir istek üzerinden taşısa bile kullanımdan kaldırılmıştır (MRTR). Yeni uygulamalar şunları kullanmalıdır:
doğrudan model sağlayıcısı API'leri. Bkz. [kullanımdan kaldırılan özellikler kaydı](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
ve [revizyon günlüğü](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Bunun yerini ne aldı?

Yapmak istediğiniz işe uygun satırı seçin:

| Şunu yapmak istiyorsunuz… | Şuraya gidin | Neden |
| --- | --- | --- |
| **Bir kullanıcıya** eksik ve hassas olmayan bir değer sorun | [3.18 çok turlu istekler](../18-multi-round-trip/README.md) | Sunucu bir `input_required` sonucu ve bir kullanıcıdan bilgi isteme isteği döndürür; istemci de kullanıcının yanıtıyla isteği yeniden dener. Python, TypeScript ve C# örnekleri çalıştırılabilir. |
| **Bir modelden** sunucunuzdan metin üretmesini isteyin | [5.6 Bir modeli doğrudan çağırma](../../05-AdvancedTopics/mcp-sampling/README.md) | Sağlayıcı yapılandırması, maliyet sınırları ve kimlik bilgileri sunucunun denetimindedir. Bu, silinen doğrudan LLM karşılaştırmasının da yerini alır. |
| **Bir modele** istemcinizden veya ana makinenizden sorun | [3.3 LLM istemcileri](../03-llm-client/README.md) | Sağlayıcı kimlik bilgileri, model seçimi ve araç onayı istemcide kalır. Örnekler Python, TypeScript, C#, Java ve Rust dillerini kapsar. |
| **Sunucuya bağlam verin**, örneğin hangi belgenin kullanılacağını | [3.17 durumsuz çekirdek](../17-stateless-core/README.md) ve [5.4 açık bağlam](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Roots özelliği yerine izin verilen argümanları, kaynak URI'lerini ve çağırana bağlı tanıtıcıları kullanın. |

Devam durumunu opak tutun ve değiştirmeden geri gönderin. Durum bütünlüğü ve
süre sonu, çağıran yetkilendirmesinin yerini tutmaz veya yinelenen yazmaları önlemez:
her yeniden denemede yetkilendirme yapın ve değişiklikler için kalıcı, çağırana bağlı idempotency kullanın.
Ortak [Python denetimleri](../tests/python/README.md#protocol-and-security-checks)
kurcalama, süre sonu, istek/çağıran bağlama ve yeniden oynatma kapsamını, yalnızca bilgi isteme için kullanılan bir
test fikstürüyle korur.

Bu yol, mevcut yer imleri için bir geçiş notu olarak kalır. Burada Sampling
ataması veya çalıştırılabilir Sampling örneği bulunmaz.

## Sırada ne var?

Şununla devam edin: [MCP Apps](../15-mcp-apps/README.md) veya şuraya dönün:
[öğrenme yolu](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->