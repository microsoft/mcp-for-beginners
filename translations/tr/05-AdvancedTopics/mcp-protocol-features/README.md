# Durumsuz bir MCP uygulamasında protokol özellikleri

Bu ders [MCP specification 2026-07-28 sürümünü hedefler](https://modelcontextprotocol.io/specification/2026-07-28).
Çalıştırılabilir tüm Python örnekleri **3.13.17** ve resmî `mcp` SDK’yı kullanır
**2.3.0**. Şunları yükleyin: [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) için
`pytest` **9.2.0** ve sabitlenmiş bağımlılık kümesini.

**Aşama 5 · İleri Düzey · Tahmini süre: 60–120 dakika**, kurulum, indirmeler
ve bulut kaynaklarının sağlanması hariç. Önce [Modül 09’u](../../09-CaseStudy/README.md),
tamamlayın, ardından [yerel test ortamını](../README.md#run-and-validate).
Yaşam süresi (TTL) önbelleğe alınmış bir sonucun ne kadar süreyle yeniden kullanılabileceğini belirtir.
JSON-RPC, istekler, yanıtlar ve hatalar için kullanılan ileti biçimidir.
Sunucu tarafından gönderilen olaylar (SSE) sunucu olaylarını HTTP üzerinden taşır.

## Öğrenme hedefleri

- Başlatma el sıkışması olmadan sunucu özelliklerini keşfedin.
- Araçları, kaynakları, kaynak şablonlarını ve istemleri kullanın.
- İstek kapsamındaki ilerlemeyi bildirin ve iptal edilen işleri temizleyin.
- Çok turlu bir isteği (MRTR).
- tamamlayın.
- Protokol hatalarını araç yürütme hatalarından ayırt edin.

## Güncel önbellek ipuçlarını, günlük kaydı kurallarını ve uzantı sınırlarını uygulayın.

Şuradan `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

sunucu [ve](../../../../05-AdvancedTopics/samples/advanced_server.py) istemci
[bu](../../../../05-AdvancedTopics/samples/advanced_client.py) dersin çalıştırılabilir kaynak kodudur.
İstemci, gerçek bir stdio alt sürecini başlatır; `sys.executable`,
kullanır `Client(..., mode="2026-07-28")`, keşif, araç listeleme,
kaynak okuma, istem alma ve kullanıcıdan bilgi isteyen bir aracı çağırır. Şunları çağırmaz:
`initialize()` ve Roots, Sampling veya Logging özelliklerini duyurmaz.

İstemci şunları yazdırır: `Protocol: 2026-07-28 complete`, bir araç listesi, kaynak
ve kısa özet ile gözlem araçlarından gelen sonuçlar. Test komutu bir
başarılı//başarısız özeti bildirir. Eğer `mcp` içe aktarma başarısız olursa, ortamı
modül kurulumundan [etkinleştirin](../README.md#run-and-validate) ve komutları yeniden çalıştırın.

## Keşif ve istek meta verileri

`server/discover` desteklenen sürümleri, özellikleri ve sunucu kimliğini
duyurur. Her istek, sürümünü ve istemci özelliklerini bağımsız olarak taşır;
içinde `_meta`istemciyi tanımlamak önerilir. SDK bu alanları ekler. Keşif, kimliği doğrulanmış bir oturum ya da izin
verilmesi değildir. İstemci kimliği meta verilerine, isteği gönderenin kimliğinin kanıtı olarak güvenmeyin.
İstemci bu alanları ekler. Keşif, kimliği doğrulanmış bir oturum ya da izin verildiği anlamına gelmez. İstemci kimliği meta verilerine, isteği gönderenin kimliğinin kanıtı olarak güvenmeyin.

İstemci açıkça `client.session.send_discover("2026-07-28")`,
çağırır, döndürülen sürümü doğrular `DiscoverResult`ve bu sürümü benimser. SDK 2.3.0'da modern modu zorlamak
yapay keşif verilerini önceden doldurabilir; sonradan yalnızca
`session.discover()` çağırmak, ağ üzerinden bir sorgulama yapıldığını kanıtlamaz.
Gerçek sonucu benimsemek, bir protokol oturumu oluşturmadan yerel meta verileri günceller.
başarılı sıradan sonuçlar

taşır. Keşif, `resultType: "complete"`listelemeler, kaynak okumaları ve kaynak şablonu listelemeleri de
ve `ttlMs`
taşır. Sıfır TTL, güncelliğe dayalı yeniden kullanım olmadığı anlamına gelir. Özel önbelleğe alınmış veriler, kaynak URI'si eşleşse bile yetkili kullanıcı kapsamında tutulmalıdır. `cacheScope`Sıfır TTL, güncelliğe dayalı yeniden kullanım olmadığı anlamına gelir. Özel önbelleğe alınmış veriler, kaynak URI'si eşleşse bile yetkili kullanıcının kapsamıyla sınırlı kalmalıdır.
Belirleyici bir araç sıralaması döndürün; alfabetik olması gerekmez.
Bir belirleyici araç sıralaması döndürün; alfabetik olması gerekmez.

## MRTR

Bu `prepare_brief` araç, hassas olmayan bir kitle seçimi gerektirir:

1. İstemci, aracı bir konuyla çağırır.
2. Sunucu, istemcinin bilgi isteme özelliğini denetler ve bir
   `InputRequiredResult` nesnesini, `elicitation/create` isteği ve nesne şemasıyla birlikte döndürür.
3. İstemci, kitle bilgisini alır ve aynı aracı yeniden
   `inputResponses`çağırır; yeni bir JSON-RPC istek kimliği kullanır.
4. Sunucu `ctx.input_responses`yanıtını okur, yanıtı doğrular ve
   tamamlanmış özeti döndürür.

Üst düzey `Client` geri çağırımı aracılığıyla yeniden denemeleri yönetir. Test ayrıca
kullanarak `client.session.call_tool(..., allow_input_required=True)` ara sonucu inceler ve yanıtı açıkça sağlar. SDK 2.3.0'ın eski
yardımcısı kasıtlı olarak kullanılmamıştır. Modern
`ctx.elicit()` sunucuda **kullanılmaz** arka kanal yardımcısı
kullanılmaz. Yanıt doğrulanmadan önce yan etkisi olan hiçbir iş yapılmaz.

Opak bir `requestState`mevcutsa, değiştirilmeden geri yansıtılmalıdır. Erişimi veya iş mantığını etkileyen sunucu durumunu bütünlük, kimlik, istek parametreleri ve sona erme süresiyle ilişkilendirin. Tek seferlik işlemler için sunucu tarafında yeniden oynatma koruması da gerekir. Salt okunur bu kitle örneğinde devam durumu gerekmez; ayrıca bilgi isteme, kimlik doğrulama ya da işlem onayı olarak değerlendirilmez.
Erişimi veya iş mantığını etkileyen sunucu durumunu bütünlük, kimlik, istek parametreleri ve sona erme süresiyle ilişkilendirin. Tek seferlik işlemler için sunucu tarafında yeniden oynatma koruması da gerekir. Salt okunur bu kitle örneğinde devam durumu gerekmez; ayrıca bilgi isteme, kimlik doğrulama ya da işlem onayı olarak değerlendirilmez.
Tek seferlik işlemler için sunucu tarafında yeniden oynatma koruması da gerekir. Salt okunur bu kitle örneğinde devam durumu gerekmez; ayrıca bilgi isteme, kimlik doğrulama ya da işlem onayı olarak değerlendirilmez.
Salt okunur bu kitle örneğinde devam durumu gerekmez; ayrıca bilgi isteme, kimlik doğrulama ya da işlem onayı olarak değerlendirilmez.
Salt okunur bu kitle örneğinde devam durumu gerekmez; ayrıca bilgi isteme, kimlik doğrulama ya da işlem onayı olarak değerlendirilmez.

## İlerleme ve iptal

`stream_observations` sınırlandırılmış sentetik bir toplu işi işler. Tamamlanan her
kayıt bir `ctx.report_progress(...)`üretir; sonuç yalnızca
toplu iş tamamlandığında döndürülür. İstemci, istek kapsamındaki bu bildirimleri almak için bir ilerleme geri çağırımı sağlar.
İstemci, istek kapsamındaki bu bildirimleri almak için bir ilerleme geri çağırımı sağlar.

İptal farkındalığı olan await ifadeleri, sınırlandırılmış toplu işler, zaman aşımları ve `finally`
temizlik kullanın. İptali yakalayıp `BaseException` yutmayın. Bir
MCP isteğini iptal etmek, sonraki sistemdeki bir yazma işlemini geri almaz. Bozulan bir isteği yeniden denemeden önce uygulamanın bir idempotency anahtarına ihtiyaç duyup duymadığına karar verin.
Bozulan bir isteği yeniden denemeden önce uygulamanın bir idempotency anahtarına ihtiyaç duyup duymadığına karar verin.

Uzun süreli değişiklik bildirimleri `subscriptions/listen`içindir; bunlar isteğe bağlı olarak etkinleştirilen
POST yanıt akışıdır, tek başına bir GET isteği ya da oturum genelinde bir SSE kanalı değildir.
Bir işleme ait ilerleme, o işlemin yanıt akışında kalır.

## Kaynaklar, istemler ve hatalar

Sunucu şunları sağlar: `lesson://catalog`, şablon
`lesson://documents/{document}`ve `review_evidence`. Belge parametresi
bir dosya sistemi yolu olarak yorumlanmak yerine izin verilen değerlerle sınırlandırılır. İstem, önerilen model girdisi oluşturur; yürütülebilir bir yetkilendirme politikası değildir.
İstem, önerilen model girdisi oluşturur; yürütülebilir bir yetkilendirme politikası değildir.

| Hata | Geçerli işleme biçimi |
| --- | --- |
| Desteklenmeyen sürüm | JSON-RPC `-32022`desteklenen sürümlerle birlikte |
| HTTP yönlendirme/başlık uyuşmazlığı | JSON-RPC `-32020` |
| Gerekli özellik eksik | JSON-RPC `-32021` |
| Kaynak eksik veya parametreler geçersiz | JSON-RPC `-32602` |
| Bilinmeyen yöntem | JSON-RPC `-32601` |
| Araç doğrulama/sağlayıcı hatası | sonucuyla araç yanıtı `isError: true` |

Streamable HTTP üzerinden durum kodu, yanıtın bir bölümünü taşır:

- Kaldırılan `ping`gibi desteklenmeyen bir yöntem, HTTP `404` durum kodunu
  `-32601`ile döndürür. Bu, hiç `404` konuşmayan bir uç noktadan gelen yalın
  yanıtından farklıdır.
- Kabul edilen bir bildirim POST isteği, gövde olmadan `202 Accepted` döndürür. Temmuz çekirdek belirtimi, HTTP istemcisinin göndermesi gereken bir istemci bildirimi tanımlamaz; bir
  HTTP isteğini iptal etmek için yanıtını kapatın.
  Bir HTTP isteğini iptal etmek için yanıtını kapatın.
- Bir çağrı tamamlanmadan önce ilerleme bildirimi gönderirse sunucu bir
  `text/event-stream` yanıtını kesinleştirir. Sunucular, `X-Accel-Buffering: no` aracıların yanıtı arabelleğe almaması için
  göndermelidir; periyodik SSE yorumları da bağlantıyı açık tutar. Hiçbir çıktı üretmeyen çağrı, düz JSON döndürür.
  Hiçbir çıktı üretmeyen çağrı, düz JSON döndürür.

`test_http_request_contract_and_boundary` ve
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
içindeki [testler/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) her durumu denetler.

Beklenen araç hataları için SDK'nın `ToolError` özelliğini yükseltin; "Error" ile başlayan, görünüşte başarılı bir dize döndürmeyin. Anahtarlar, belirteçler veya ham istisna verileri içeren sağlayıcı URL'lerini açığa çıkarmayın.
Anahtarlar, belirteçler veya ham istisna verileri içeren sağlayıcı URL'lerini açığa çıkarmayın.
Anahtarlar, belirteçler veya ham istisna verileri içeren sağlayıcı URL'lerini açığa çıkarmayın.

## Günlük kaydı ve uzantılar

stdio için operasyonel günlükleri stdout'a değil stderr'e yazın. Dağıtımda telemetri için OpenTelemetry'yi tercih edin. Protokol Logging kullanımdan kaldırılmıştır; sürdürüyorsanız
Protokol Logging kullanımdan kaldırılmıştır; sürdürüyorsanız
özelliğini `io.modelcontextprotocol/logLevel` her **isteğinde** ayarlayın
ve bunu istemeyen çağrılar için protokol mesajı göndermeyin. `logging/setLevel`
ve `ping` kaldırılmıştır.

Uzun süre çalışan Tasks, çekirdekten çıkarılarak
[Tasks uzantısına](https://modelcontextprotocol.io/extensions/tasks).
taşındı. Uzantı desteğini açıkça müzakere edin. Önceden deneysel olan
`tasks/result` veya `tasks/list` örneklerini güncel bir uygulamaya kopyalamayın. Bu
sınırlandırılmış çekirdek örneği Tasks özelliğini duyurmaz.

## Alıştırma

Testte ham MRTR sonucunu inceleyin. Bilgi istemeyi reddedin ve hiçbir özetin döndürülmediğini doğrulayın. İptalin harici bir işlemi geri aldığını varsaymak yerine, denetiminizdeki bir sağlayıcı işlemi için kaynak temizliği de içeren bir iptal testi ekleyin.
İptalin harici bir işlemi geri aldığını varsaymak yerine, denetiminizdeki bir sağlayıcı işlemi için kaynak temizliği de içeren bir iptal testi ekleyin.
İptalin harici bir işlemi geri aldığını varsaymak yerine, denetiminizdeki bir sağlayıcı işlemi için kaynak temizliği de içeren bir iptal testi ekleyin.
İptalin harici bir işlemi geri aldığını varsaymak yerine, denetiminizdeki bir sağlayıcı işlemi için kaynak temizliği de içeren bir iptal testi ekleyin.

## Kontrol ve özet

Bir `input_required` sonucu, yan etkiye izin verir mi? Hayır. Bu sonuç
ek bilgi ister; yetkilendirme ve gerekli olabilecek onay ayrı süreçler olarak kalır.
Keşif, özellikleri açıklar; güncel her istek, bir protokol oturumuna güvenmek yerine kendi meta verilerini taşır.
Keşif, özellikleri açıklar; güncel her istek, bir protokol oturumuna güvenmek yerine kendi meta verilerini taşır.

## Kaynaklar

- [Revizyon değişiklik günlüğü](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [v2.3.0 sürümündeki Python SDK kaynak kodu](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Sırada ne var?

**Önceki:** [özel aktarım](../mcp-transport/README.md) ·
**Sonraki:** [hasmane çok etmenli akıl yürütme](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->