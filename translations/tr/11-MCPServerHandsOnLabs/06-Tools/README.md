# Araç geliştirme

Bu ders [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython kullanın **3.13.17**, **mcp 2.3.0**, ve isteğe bağlı Inspector **2.18.0**.
Tüm araçlar [kanonik sunucuda](../../../../11-MCPServerHandsOnLabs/solution/server.py); parçalı kod örneklerinden
ikinci bir uygulama oluşturmayın.
Kurulum hariç 45–90 dakika ayırın. Şunları tamamlayın:
[sunucu uygulamasını](../05-MCP-Server/README.md) ve yükleyin
[test gereksinimlerini](../solution/README.md#run-without-external-services).

## Öğrenme hedefleri

- Araçları doğrulanmış parametrelerle tasarlayın.
- SQL enjeksiyonuna dayanıklı veritabanı erişimi uygulayın.
- Yararlı şema içgörülerini kullanıma sunun.
- Özel satış analizleri oluşturun.
- Hataları açıkça gösterin ve uydurma veriler sunmadan kısıtlı modda çalışın.
- Araç çalışmalarını sınırlandırın ve performansı ölçün.

## Dar kapsamlı bir sözleşme seçin

| Araç | Gerekli iş parametreleri | Sonuç |
| --- | --- | --- |
| `health` | `store_id` | Veritabanı hazır olma durumu |
| `schema` | `store_id` | Görünür perakende tablosu/sütun meta verileri |
| `sales_summary` | `start`, `end`; `store_id` MRTR aracılığıyla sağlanan veya seçilen | En yüksek ürün gelirine sahip ilk 50 ürünün toplamları |
| `search_products` | `store_id`, `query`; isteğe bağlı, sınırlandırılmış `limit`, `mode` | Anlamsal veya karma ürün eşleşmeleri |
| `recommend_products` | `store_id`, pozitif `product_id`; isteğe bağlı, sınırlandırılmış `limit` | Tohum ürün hariç, benzer ve erişim izni olan ürünler |

Tarihler, en fazla 366 günlük `[start, end)` yarı açık bir aralığı tanımlar. Arama
metni 1-1000 karakterdir; sonuç sınırları 1-50'dir. Mağaza tanımlayıcıları
sınırlandırılmış bir biçime sahiptir, ancak **erişimi asıl kişinin izin listesi verir,**, biçim değil.

Salt okunur araç açıklamaları, ana bilgisayarların karar vermesine yardımcı olur. Ancak bunlar izinleri
zorunlu kılmaz. Yetkilendirme, salt okunur işlemler, yalnızca SELECT izinleri, RLS
ve parametreleştirme bunu sağlar.

## Keyfi SQL yerine adlandırılmış sorgular kullanın

Uygulama, açık
işlemler aracılığıyla şema keşfini ve gelir analizini destekler. Model SQL gönderemez, bağlantı
rolü seçemez, RLS bağlamını doğrudan ayarlayamaz veya keyfi tanımlayıcılar sağlayamaz.

Şu dosyayı inceleyin: `SALES_SQL` ve `SEARCH_SQL` içinde [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Mağaza kimlikleri, tarihler, vektörler, metin ve sınırlar bağlı değerler olarak iletilir. Anahtar sözcük engelleme listesi
veya "SELECT-only" dize denetimi, SQL ayrıştırıcısı ya da güvenlik sınırı değildir.

Yeni bir rapor eklemek için iş parametrelerini belirtin, sabit bir sorgu yazın,
kiracı birleştirmelerini kapsamla sınırlandırın ve aracı kaydetmeden önce yetkilendirmeyi ve SQL parametre bağlamayı test edin.
Tanımlayıcıların değişmesi gerekiyorsa, küçük ve açık bir enum'u sabit SQL
parçalarıyla eşleyin; yer tutucular değerleri bağlar, SQL sözdizimini değil.

## MRTR akışını izleyin

Şunu çağırın: `sales_summary` tarihleri belirtin, ancak mağaza belirtmeyin:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Bu, eksiksiz bir ham JSON-RPC zarfı değil, araç çağrısının parametre nesnesidir.
SDK, geçerli istek meta verilerini ekler.

Sunucu şunu döndürür: `input_required` bir `inputRequests.store` girdisi; bu girdinin
yöntemi `elicitation/create` ve `params.requestedSchema` bir nesne olan
şeması. Uyumlu bir istemci seçimi alır, ardından aynı aracı yeniden çağırır
ve şu değerlerle argümanları gönderir: `inputResponses`. Opak `requestState` değerini değiştirmeden geri yansıtın
SDK bir tane döndürdüyse.

İşleyici `ctx.input_responses` ve `types.ElicitResult` Python'da,
kablo biçemindeki camelCase öznitelik tahminlerini değil, kullanır. İşleyici kabulü/reddi/iptali kontrol eder,
seçilen değeri doğrular ve sorgu çalıştırmadan önce yeniden yetkilendirir. Veritabanında
soru turunda veya iptal sırasında hiçbir işlem yapılmaz.

Mevcut akışta uygulamaya özgü bir devam belirtecine gerek yoktur: tarihler
açıkça belirtilir ve mağaza yanıtı bir yetki belirteci değildir. Tekrar oynatılan veya
istenmeden gönderilen girdi yanıtlarını yetkilendirme olarak kabul etmeyin. Daha sonraki bir alıştırmada
onay gerektiren işlemler eklenirse, onay/durumunu kimliği doğrulanmış çağırana ve
tam eyleme bağlayın; mağaza seçimi örneği, yan etkiler için onay değildir.

## Olguları ve yararlı hata mesajlarını döndürün

Rapor `CallToolResult` insan tarafından okunabilir içerik ve
`structured_content`. Diğer araçlar sözlükler döndürür; SDK bunları
mevcut sonuçlara sarar. Erişimi reddedilen bir mağaza, geçersiz aralık, eksik gömme veya bağımlılık
hatası bir hatadır; başarılı ve boş bir yedek yanıt değildir.

Gömme hizmeti başarısız olursa arama sessizce anahtar sözcük sonuçları döndürmez.
Ana bilgisayarın açıklayabilmesi, açıkça sınırlandırılmış bir ilkeyle yeniden deneyebilmesi
veya başka bir araç seçebilmesi için hatayı görünür kılın. Sağlayıcı yanıtlarını ya da
veritabanı bağlantı ayrıntılarını modele sızdırmayın.

## Alıştırma

Şu dizinden `solution`MRTR ve doğrulama testlerini çalıştırın:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Eksik mağaza, iptal edilmiş mağaza ve yetkisiz mağaza çağrılarını şurada karşılaştırın:
[test kaynak kodunda](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Şunu doğrulayın:
Seattle ile sınırlı bir kullanıcının Redmond seçimi, ne
depoya ne de sağlayıcıya erişiyor.

Mevcut ürün stok sütununu kullanarak sınırlandırılmış bir envanter raporu tasarlayın.
Raporu eklemeden önce yetkilendirme ve çıktı sözleşmesini belirtin. Sorguyu
gerçek veriler üzerinde ölçün; küçük çevrimdışı testlerin sürelerini yük
testi sonuçları gibi değerlendirmeyin.

Anladığınızı kontrol edin: MRTR aracılığıyla mağaza istemek girdi sağlar,
izin sağlamaz. Depoya veya sağlayıcıya erişmeden önce sunucu seçilen mağazayı
yetkilendirmelidir.

## Öğrendikleriniz

İyi araçlar, ham yetkiyi değil iş işlemlerini kullanıma sunar.
[Önceki: sunucu uygulaması](../05-MCP-Server/README.md) |
[Sonraki: anlamsal arama](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->