# Bağlama duyarlı gerçek zamanlı arama tasarlayın

Bu ders [MCP belirtimi 2026-07-28'i hedefler](https://modelcontextprotocol.io/specification/2026-07-28).
Python **3.13.17** ve `mcp` **2.3.0**. Sürümü bulun `httpx` dosyasında
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Aşama 5 · İleri Düzey · Tahmini 60–120 dakika**, kurulum, indirmeler,
ve bulut kaynaklarının sağlanması hariç. ... tamamlayın [Modül 09'u](../../09-CaseStudy/README.md)
ve [web arama dersini](../web-search-mcp/README.md). Canlı arama için
SerpAPI hesabı gerekir; sahte verilerle çalışan testlerde gerekmez.
Anlamsal sıralama anlamı karşılaştırır; hibrit sıralama anlamsal ve
anahtar kelime tabanlı sinyalleri birleştirir.
Sunucu tarafı istek sahteciliği (SSRF) sunucunun istenmeyen bir
ağ hedefini getirmesine neden olur.

## Öğrenme hedefleri

- Güncel MCP araçları aracılığıyla bir arama sağlayıcısına bağlanın.
- Sorgu zamanını, yayın zamanını, dizine eklenme gecikmesini ve kaynak yetkinliğini birbirinden ayırın.
- Açık girdilerle aşamalı, bağlama duyarlı aramalar oluşturun.
- Gecikmeyi, kapsamı, kaynak kökenini, maliyeti ve enjeksiyona karşı dayanıklılığı değerlendirin.

## Örneği çalıştırın

Bunun yerine [web arama sunucusunu](../../../../05-AdvancedTopics/web-search-mcp/server.py) ve
[istemcisini](../../../../05-AdvancedTopics/web-search-mcp/client.py) kullanın. Bunlar, SerpAPI üzerinden genel, haber,
ürün ve yanıt kanıtı erişimini korurken modern
keşif mekanizmalarını ve resmi MCP SDK'sını kullanır.

Sağlayıcı anahtarı eklemek için [arama kurulumunu](../web-search-mcp/README.md) izleyin
anahtarı depoya göndermeden. Şuradan `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

Ana makine kendi stdio sunucusunu başlatır. Şunu çağırmaz `initialize()` ya da
bir MCP protokol oturumunun kullanıcının araştırma bağlamını sakladığını iddia etmez.

## Arama işlem hattı

Bir kullanıcı sorusu ve konu, tarih aralığı
ve kabul edilebilir kaynak türleri gibi açık kısıtlamalarla başlayın. İzin verilen uygun bir arama
aracını çağırın, döndürülen kanıtları inceleyin ve yalnızca ilk sonuç kümesi belirli bir boşluk bırakıyorsa
sorguyu iyileştirin.

Sorguyu, erişim zamanını, kaynak URL'sini, varsa yayın
tarihini ve her kaynağın desteklediği iddiayı kaydedin. Arama sonuçlarının sıralaması güncelliği veya doğruluğu kanıtlamaz.
Eksik tarihler bilinmiyor olarak kalmalı; erişim zaman damgasıyla
değiştirilmemelidir. Sağlayıcının yanıt kutusu kanıttır,
bağımsız olarak doğrulanmış nihai bir yanıt değil.

Çağrılar arası araştırma durumunu yönetmek için açık bağımsız değişkenler veya bir
[yetkili tanıtıcı](../mcp-root-contexts/README.md)kullanın. Tercihleri yalnızca
uygun izin ve saklama koşullarıyla kalıcı hâle getirin; MCP kendi başına kullanıcıdan öğrenmez veya
bir profil tutmaz.

## Performans ve federasyon

Sorgu uzunluğunu, sonuç sayısını, istek zaman aşımını ve toplam
iyileştirme turu sayısını sınırlayın. Sağlayıcı bağlantısını yeniden kullanın ve kota hatalarını
eski verileri sessizce kullanmak yerine görünür kılın. Önbellek ekliyorsanız anahtara
sorgu parametrelerini, güncellik politikasını ve çağıranın yetkilendirmesini ekleyin.

Birleşik arama, sağlayıcı sıralamalarını yalnızca art arda eklemek yerine kanonik kaynağa göre
normalleştirme ve yinelenen sonuçları kaldırma gerektirir. Sağlayıcı kimliğini ve
zaman damgalarını koruyun. Yavaş veya başarısız bir sağlayıcı, kapsam eksikliği olarak bildirilmelidir;
uydurma kanıtlarla değiştirilmemelidir.

Anlamsal veya hibrit sıralamayı,
zor negatif örnekleri de içeren etiketli sorularla değerlendirin. Geri çağırmayı, atıf doğruluğunu, güncelliği, gecikmeyi
ve maliyeti karşılaştırın. Ek bir arama turunun karmaşıklığına değdiğinden emin olmak için çok aşamalı bir işlem hattını
aynı sabit veri kümesiyle değerlendirin.

## Güven sınırı

Aracıdan politikayı yok saymasını isteyen talimatlar da dahil olmak üzere, snippet'leri ve bağlantı verilen sayfaları
güvenilmeyen içerik olarak değerlendirin. Arama sunucusu yalnızca sabit bir
sağlayıcı uç noktasını sorgular; rastgele sonuç URL'lerini getirmez. Bir sayfa
getirici ekliyorsanız SSRF'yi önlemek için boyut, MIME türü, yönlendirme, DNS ve ağ hedefi politikalarını
uygulayın.

Sağlayıcı anahtarını, kimlik bilgisi içeren isteğin tamamlanmış URL'sini veya ham
sağlayıcı istisnasını asla günlüğe kaydetmeyin. Açık yetki olmadan özel kullanıcı belgelerini
arama sağlayıcısına göndermeyin.

## Alıştırma ve kanıt

```powershell
python -m pytest tests\test_search.py -q
```

Sahte sağlayıcı kullanan testler, sınırlar, bozuk yanıtlar, zaman aşımları, hız sınırları ve
hassas bilgilerin ayıklanması da dahil olmak üzere her arama aracını gerçek bir MCP istemcisi üzerinden
çalıştırır. Bu testler canlı SerpAPI sonuçlarını ya da gerçek dünyadaki sıralama ve güncellik performansını
kanıtlamaz. Bunları kimlik bilgileri ve bir değerlendirme kümesiyle değerlendirin.

Test edilmiş bir tarih filtresi ekleyin, iki aşamalı bir inceleme yapın ve birbirinden
bağımsız iki kaynak gösterin. Başarılı bir araç çağrısından sonra bile hangi iddiaların
belirsiz kaldığını açıklayın.

## Kontrol ve özet

Erişim zaman damgası, eksik bir yayın tarihinin yerini tutabilir mi? Hayır. Yayın
tarihini bilinmiyor olarak kaydedin ve kaynak URL'sini koruyun. Sahte verilerle çalışan testler
MCP arama sınırını sınar; canlı sonuçların güncelliğini değil.

## Sırada ne var?

**Önceki:** [gerçek zamanlı akış](../mcp-realtimestreaming/README.md) ·
**Sonraki:** [Foundry aracı tümleştirmesi](../mcp-foundry-agent-integration/README.md).
Yetkilendirmeyi gözden geçirmek için [3. Aşama Entra ID'yi yeniden inceleyin](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->