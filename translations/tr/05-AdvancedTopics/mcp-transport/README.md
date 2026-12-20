# MCP'yi değiştirmeden bir taşıma katmanını uyarlama

Bu ders şu spesifikasyonu hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python'ı kullanın **3.13.17** ve resmi `mcp` SDK **2.3.0**, sürümü şurada sabitlenmiş olan
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Aşama 5 · İleri düzey · Tahmini süre: 60–120 dakika**, kurulum ve indirmeler hariç,
bulut sağlama da hariçtir. Şunları tamamlayın: [Modül 09'u](../../09-CaseStudy/README.md)
ve [yerel test ortamını hazırlayın](../README.md#run-and-validate).
Taşıma katmanı, MCP iletilerini istemci ve sunucu arasında taşır.
Zehirli bir ileti, işlenmesi tekrar tekrar başarısız olan ve sonsuz bir yeniden deneme döngüsü yerine bilinçli bir
işleme politikası gerektiren iletidir.
İdempotent bir işlem, ek bir etkiye yol açmadan tekrarlanabilir.
Sunucu tarafından gönderilen olaylar (SSE) sunucunun HTTP üzerinden olay göndermesinin bir yoludur.
JSON-RPC, istekler ve yanıtlar için kullanılan ileti biçimidir.
Çoklu gidiş-dönüş isteği (MRTR) sunucunun istemciden girdi istemesine, ardından istemcinin işlemi bir yanıtla
yeniden denemesine olanak tanır.

## Öğrenme hedefleri

- JSON-RPC'yi/MCP semantiğinden ve taşımanın iletim mekanizmasından ayırın.
- Sınırlı kuyruklar, yanıt ilişkilendirme ve iptal temizleme işlemlerini uygulayın.
- İstek başına meta verileri ve mevcut keşif davranışını koruyun.
- Event Grid/ve Event Hubs tasarımlarını SDK arayüzleri uydurmadan değerlendirin.
- Birlikte çalışabilir bir istemcinin bağlanması gerektiğinde standart taşıma katmanlarını tercih edin.

## Örneği çalıştırma

Bu [kuyruk taşıma katmanı](../../../../05-AdvancedTopics/samples/queue_transport.py) şunu gösterir:
adaptör sınırını. Herkese açık düşük seviyeli `Server` geri çağrıları,
resmî SDK bellek akışlarını ve `ClientSession`.

Şuradan `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

Kuyruk örneği bir `echo` aracı listeler ve çıktısını yazdırır. `Bounded queue transport`.
Testler başarı//başarısızlık özetini bildirir. Eğer `mcp` içe aktarılamazsa, ortamı
modül kurulumundaki [talimatlara göre etkinleştirin.](../README.md#run-and-validate).

İki sınırlı, tek iletili kuyruk `SessionMessage` nesneleri istemci ile sunucu arasında taşır. SDK; istek kimliklerini, keşfi, sürüm meta verilerini,
şemaları ve yanıt zarflarını yönetir. Adaptör, sunucuyu bir görev grubunda başlatır
ve bağlantı kapandığında iptal edip
görevleri bekler. Yük doğrulaması/eko girdisini 1.000 karakterle sınırlar.
Bu,

süreç içi, eğitim amaçlı bir taşıma katmanıdır; **bir aracı ileti biçimi,**, kalıcı kuyruk veya dağıtık yetkilendirme mekanizması değildir. Bu taşıma katmanı
Event Grid, Event Hubs, Kafka veya Pulsar bağlantısı sunduğunu iddia etmez. Gerçek bir ağ adaptörü
çerçeveleri serileştirmeli ve doğrulamalı, ayrıca eşlerinin kimliğini bağımsız olarak doğrulamalıdır.
Mevcut sözleşmeyi koruyun

## Her istek kendi içinde tamamdır; keşif bir oturum oluşturmaz.

Her istek için sürümü ve istemci yeteneklerini
kullanın `server/discover`, sonuçlarda istek başına sürüm ve istemci yeteneklerini, ayrıca
`resultType` kullanın. Kararlı listeler mevcut önbellek ipuçlarını içerir. Taşıma katmanının
ileti kimliğini JSON-RPC istek kimliğinden ayrı tutun.

İstek kapsamındaki ilerleme ve tanılama bildirimlerini, bunları başlatan işlemle birlikte iletin. MRTR
sonuçlarını döndürün ve `input_required` istemcinin
yeniden denemesini işleyin; talep edilmemiş ters RPC çağrıları yapmayın. Devam durumunu doğrulayın ve kuyruk bölümlemesinden yetkilendirme çıkarımı yapmayın.
Kalıcı bir aracının en az bir kez teslimatı, yan etki oluşturan bir aracı

tam olarak bir kez çalıştırmaz. Uygulama düzeyinde idempotency, yinelenenleri engelleme ve sınırlı
saklama süresi, son tarihler, iptal ve zehirli ileti işleme politikası tanımlayın. Belirsiz bir sonuçtan sonra yeniden teslimat
ücretli bir işlemi fark ettirmeden iki kez yürütmemelidir.
Standart HTTP alternatifi

## Bu

HTTP örneği [resmî Streamable HTTP](../../../../05-AdvancedTopics/samples/http_server.py) taşımasını ve döngüsel bağlantı Host
Origin denetimlerini kullanır. Örneği modül dizininden çalıştırın:/Mevcut POST istekleri

```powershell
python samples\http_server.py
```

ve `Mcp-Method` gerektiğinde taşır. `Mcp-Name` Gövde meta verileri de birbiriyle uyuşmalıdır. GET akışları, SSE olay
`MCP-Protocol-Version` kimlikleri,
yeniden teslimat ve protokol oturumu başlıkları mevcut taşımanın parçası değildir. Uzun ömürlü değişiklik bildirimleri, açıkça etkinleştirilmiş bir `Last-Event-ID` POST akışı kullanır.
Yerel aritmetik sunucusu bilerek kimlik doğrulamasız bırakılmıştır ve korunan veri içermez. Korunan bir uzak dağıtım tasarlamadan önce
`subscriptions/listen` OAuth örneğini

kullanın.
Event Grid ve Event Hubs tasarım alıştırması [Kenar katmanında standart bir MCP uç noktası tutun ve hem istemci hem sunucu aynı özel taşıma katmanını bilinçli olarak uygulamıyorsa aracıyı bir aracın arkasında kullanın.](../mcp-oauth2-demo/README.md) Bu yaklaşım istemciler arası birlikte çalışabilirliği korur ve aracı iletim semantiğini protokol davranışından ayırır.
Event Grid için, bir webhook'un alındı onayını araç tamamlanmasından nasıl ayıracağını, yinelenen olayların nasıl algılanacağını ve yanıtın nereden alınabileceğini belirleyin. Event Hubs için bölüm anahtarlarını, tüketici denetim noktalarını, sıralamayı ve saklama süresini tanımlayın. Her iki tasarımda da yönetilen kimlik bilgileri, en az ayrıcalık ilkesi, şifreleme, güvenli telemetri ve işlem başına yetkilendirme kullanın.

## Sırasız teslimatı, yinelenen teslimatı, aşırı büyük iletileri, iptali, süresi dolmuş istekleri ve kaybolan yanıtları test edin. Sınırlı bir iş yükü altında gecikmeyi ve kuyruk derinliğini ölçün. Kuyruk örneğinin testleri, canlı Azure aracısı teslimatını, dağıtımı veya performansı doğrulamaz; bunlar sağlanan kaynakları ve ayrı testleri gerektirir.

Kontrol ve özet
Süreç içi kuyruk örneği kalıcı teslimat sağlar mı? Hayır. Sınırlı kuyruklar, tek bir süreçte ileti alışverişini ve temizliği gösterir. Dağıtık bir
adaptörün, MCP istek ve yanıt sözleşmesini korurken kimlik doğrulama, teslimat ve yeniden oynatma davranışlarının bağımsız olarak doğrulanması gerekir.
Kaynaklar

Taşıma gereksinimleri
Streamable HTTP
Python SDK v2.3.0
Sırada ne var
Önceki

bağlam mühendisliği
Sonraki
protokol özellikleri
Önceki
bağlam mühendisliği

## Sonraki

protokol özellikleri
Önceki
bağlam mühendisliği
Sonraki

## protokol özellikleri

- [Taşıma gereksinimleri](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Sırada ne var

**Önceki:** [bağlam mühendisliği](../mcp-contextengineering/README.md) ·
**Sonraki:** [protokol özellikleri](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->