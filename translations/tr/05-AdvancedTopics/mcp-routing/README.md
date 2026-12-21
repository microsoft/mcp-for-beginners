# MCP araç isteklerini yönlendirme

Bu dersin hedeflediği spesifikasyon: [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Şu sürümde Python kullanın: **3.13.17** ve `mcp` **2.3.0** modülün
[requirements](../../../../05-AdvancedTopics/requirements.txt).

**Aşama 5 · İleri · Tahmini 60–120 dakika**, (kurulum, indirmeler
ve bulut kaynaklarının sağlanması hariç). Şunları tamamlayın: [Modül 09](../../09-CaseStudy/README.md)
ve [yerel test ortamını hazırlayın](../README.md#run-and-validate).
Yönlendirme, bir isteği hangi hedefin işleyeceğini belirler.
Geri basınç, bir hizmet kapasitesine ulaştığında yeni işleri yavaşlatır veya reddeder.
İdempotent bir işlem, ek bir etkiye yol açmadan yinelenebilir.

## Öğrenme hedefleri

- Bilinen hizmetlere içerik tabanlı yönlendirme uygulayın.
- Uygulama yönlendirmesini HTTP yöntem adına göre yönlendirmeden ayırt edin./yönlendirmesi.
- Zaman aşımları, sağlık denetimleri ve geri basınçla yük dengelemesini planlayın.
- Bir arka uç seçmeden önce yetkilendirme uygulayın.

## Örneği çalıştırın

Bu [ileri düzey sunucu](../../../../05-AdvancedTopics/samples/advanced_server.py) şu
`route_query` aracını resmî MCP SDK'sı üzerinden sunar. Konu enum'u şunlardan birini seçer:
bilinen iki arka uçtan biri, `weather` veya `security`; ayrıca hem metni hem de
bir kaynak tanımlayıcısını döndürür. Desteklenmeyen hedefler şema doğrulamasından geçemez.

Şu komutla çalıştırın: `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

İstemci, protokol keşif bilgilerini ve örnek belgeleri yazdırır; ancak
çağırmaz: `route_query`. Test, bu aracı şu girdiyle çağırır: `security` ve şunu denetler:
sonucunun `source` şu olduğunu: `security`; ayrıca rastgele bir URL'nin
reddedildiğini. pytest'in başarılı/ve başarısız sonuç özetini bekleyin. Eğer `mcp` içe aktarılamıyorsa,
ortamı şu modülün [kurulumunda etkinleştirin](../README.md#run-and-validate).

Bu [Foundry köprüsü](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
açık bir izin listesi ve ana bilgisayar çağrıyı gerçekleştirmeden önce onayla birlikte, bir modelin bu aracı seçtiğini gösterir. Model rastgele bir
hedef URL'si sağlayamaz veya hangi araçlara izin verildiğini değiştiremez.
hedef URL'si sağlayamaz veya hangi araçlara izin verildiğini değiştiremez.

## Yönlendirme katmanları

| Katman | Sorumluluk |
| --- | --- |
| MCP HTTP taşıması | İşleme göre eşleştir `Mcp-Method`/`Mcp-Name` değerlerini |
| Uygulama politikası | Kimliği, izinleri, girdileri ve hedefleri denetle |
| İçerik yönlendiricisi | İstenen konu için uygun bir arka uç seç |
| Yük dengeleyici | Yetkilendirilmiş arka uç içindeki sağlıklı bir kopyayı seç |
| Sağlayıcı istemcisi | İstekleri sınırla; hizmete özgü kimlik bilgileri kullan |

Yönlendirme başlıkları kimlik beyanı değildir. Politikayı aşmak için modelin oluşturduğu başlıkları
kullanmayın. Konu veya belge adı bağlamı seçer, ayrıcalıkları değil.

## Kararı güvenli biçimde ölçeklendirin

Model tabanlı bir sınıflandırıcı kullanmaya başlamadan önce açık yönlendirme kuralları kullanın.
Sınıflandırıcı hatasını, gecikmesini ve maliyetini etiketlenmiş sorgulara göre ölçün. Bir
sınıflandırıcı güvenle seçim yapamıyorsa, isteğin desteklenmediğini açıkça belirtin
veya bir
[çok turlu istek (MRTR)](../mcp-protocol-features/README.md)aracılığıyla açıklama isteyin. Bir
MRTR'de sunucu girdi ister ve istemci yanıtla yeniden dener.
Hassas verileri sessizce başka bir sağlayıcıya göndermeyin.

Yetkilendirilmiş bir arka uçta dengeleme için ölçülen kuyruk uzunluğunu, gecikmeyi ve sağlık durumunu
kullanın. Eşzamanlılığı ve yeniden denemeleri sınırlayın; harici
Yan etkiler, yük devretmeden önce idempotentlik gerektirir. Devre kesiciler
kullanılamayan hizmeti bildirmeli, uydurma sonuçlar döndürmemelidir.

MCP artık oturum bağlılığı için bir protokol oturumu sağlamıyor. Gerekli
çağrılar arası durumu yetkilendirilmiş paylaşımlı bir arka uçta tutun ve bir
[sunucu tarafından oluşturulmuş tanıtıcı](../mcp-root-contexts/README.md). Keşif ve araç
katalogları bir bağlantıya göre değişmemelidir.

## Deneyin

İzin verilenler listesine üçüncü bir konu ekleyin, ardından bu konunun rotasını ve
rastgele bir URL'nin reddedildiğini test edin. İki replikalı bir arka uç tasarlayın ve zaman aşımını,
eşzamanlılık sınırını, sağlık politikasını ve yeniden deneme kurallarını belirtin. Yerel örnek yükü ölçmez veya dağıtık yük devretmeyi
uygulamaz; bunlara güvenmeden önce kendi dağıtımınızda
test edin.

## Kontrol ve özet

Bu örnekte bir model rastgele bir arka uç URL'si seçebilir mi? Hayır. Araç
yalnızca `weather` ve `security` konularını kabul eder. Yönlendirme, politika kontrollerinden sonra bir
hedef seçer; yönlendirme seçiminin kendisi yetkilendirme değildir.

## Sırada ne var

**Önceki:** [açık bağlam](../mcp-root-contexts/README.md) ·
**Sonraki:** [bir modeli doğrudan çağırma](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->