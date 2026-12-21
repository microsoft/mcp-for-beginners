# Microsoft Entra ID ve MCP yetkilendirmesi

Bu ders, [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Yerel Python alıştırmalarında Python **3.13.17**, `mcp` **2.3.0**, ve
`azure-identity` **1.27.0**. Korunan
[Java örneğinde](../mcp-oauth2-demo/README.md) Java **25.0.5.1+2**,
Spring AI **2.1.0**, ve MCP Java SDK kullanılır. **2.2.0**.

**Aşama 3 · Orta · Tahmini 60–120 dakika**, kurulum hariç,
indirmeler ve bulut hazırlığı. Önce şu dersleri tamamlayın: [Modül 02 güvenlik](../../02-Security/README.md),
[basit kimlik doğrulama](../../03-GettingStarted/11-simple-auth/README.md),
ve [yerel OAuth dersi](../mcp-oauth2-demo/README.md).

Microsoft Entra ID bir kimlik sağlayıcısıdır. Belirteçler verir; bu belirteçleri ayrı
yapılandırılmış bir MCP sunucusu doğrulayabilir. Tek başına uygulama kaydetmek bir uç noktayı
korumaz.

Aşağıdaki akışta şu terimler kullanılır:

| Terim | Anlamı |
| --- | --- |
| Veren | Belirteci veren yetkilendirme sunucusu |
| Hedef kitle | Belirtecin amaçlandığı kaynak |
| Kapsam veya rol | Bir işlem için istenen ya da verilen izin |
| JWT | Veren ve hedef kitle gibi imzalı talepler içeren JSON Web Token |
| OIDC | OAuth üzerine kurulu bir kimlik katmanı olan OpenID Connect |
| SSRF | Bir sunucunun istenmeyen bir hedefe istek göndermeye yönlendirildiği sunucu tarafı istek sahteciliği |
| PKCE | Yetkilendirme kodunu onu isteyen istemciye bağlayan Proof Key for Code Exchange |
| CIMD | İstemci kaydı bilgilerini yayımlama yöntemi olan Client ID Metadata Documents |
| DCR | Geçerli MCP belirtiminde kullanımdan kaldırılmış bir kayıt mekanizması olan Dynamic Client Registration |

## Öğrenme hedefleri

- Halka açık ve gizli OAuth istemcilerini MCP sunucularından ayırt edin.
- Uzak bir MCP kaynağı için Entra kayıtlarını planlayın.
- Her işlemde hedef kitleyi, vereni, kapsamları ve uygulama rollerini doğrulayın.
- MCP yetkilendirmesini aşağı akış Foundry kimlik bilgilerinden ayırın.
- Kimlik bilgisi gerektiren bir dağıtımdan önce yerel yetkilendirme sınırlarını test edin.

## Roller ve akış

MCP sunucusu korunan bir kaynaktır. MCP istemcisi bu kaynak için bir erişim belirteci
alır. Entra ID harici kimlik ve yetkilendirme
sağlayıcısıdır; model bu bileşenlerden hiçbiri değildir.

Masaüstü veya tarayıcı uygulaması genellikle bir **halka açık istemcidir**, ;
MCP sunucusu yerel de uzak da olsa bu değişmez. İstemci, istemci sırrını güvenli biçimde saklayamaz.
Korunan kimlik bilgilerine sahip bir arka plan hizmeti ise bir **gizli istemcidir**. Sunucunun
konumu tek başına istemci türünü belirlemez.

Etkileşimli bir HTTP istemcisi için:

1. Sunucunun 401 meydan okumasını ve RFC 9728 Korunan Kaynak Meta Verilerini okuyun.
2. Doğrulanmış OAuth/OIDC meta verileri aracılığıyla seçilen yetkilendirme sunucusunu keşfedin.
3. Sağlayıcının desteklediği durumlarda önceden kaydedilmiş bir istemci veya CIMD kullanın.
4. Durum korumasıyla ve bu MCP kaynağı için
   RFC 8707 `resource` göstergeciyle birlikte S256 PKCE kullanan yetkilendirme kodunu isteyin.
5. Kodu kullanmadan önce, varsa yetkilendirme yanıtındaki
   `iss` veren değerini kaydedilmiş verenle tam olarak karşılaştırın. Meta veriler veren
   desteği sunuyorsa, eksikse `iss` onu da reddedin.
6. Belirteç isteğinde aynı kaynak göstergecini kullanın.
7. Hedef kitleye bağlanmış erişim belirtecini her MCP HTTP isteğinde gönderin.

Karşılaştırmadan önce yetkilendirme yanıtındaki veren değerini normalleştirmeyin.
Kimlik bilgilerini yalnızca sunucunun görünen adına göre değil, bunları veren yetkilendirme sunucusuna göre saklayın. DCR kullanımdan kaldırılmıştır; geriye dönük uyumluluk için kullanmayı sürdürüyorsanız,
doğru
ve verenle ilişkilendirilmiş kaydı kullanın. `application_type` Entra uygulama kayıtları ve desteklenen belirteç parametreleri kiracınıza ve seçtiğiniz akışa bağlıdır. Entegrasyonu güncel Entra ve MCP yönergelerine göre doğrulayın; yalnızca genel bir OAuth taşıyıcı belirteci çalışıyor diye protokole uygunluk iddiasında bulunmayın.

Entra uygulama kayıtları ve desteklenen belirteç parametreleri kiracınıza ve seçtiğiniz akışa bağlıdır. Entegrasyonu güncel
Entra ve MCP yönergelerine göre doğrulayın;
genel bir OAuth taşıyıcı belirtecinin çalışmasını protokole uygunluk kanıtı saymayın.
genel bir OAuth taşıyıcı belirtecinin çalışmasını protokole uygunluk kanıtı saymayın.

## Uzak bir kaynağı bilinçli biçimde yapılandırın

Bir kaynak uygulaması kaydedin ve dar kapsamlı temsilci
izinleri/veya uygulama rolleri sunun. İstemciyi ayrı olarak uygun
halka açık veya/gizli türle ve tam yönlendirme URI'larıyla kaydedin. Açıkça uygulayıp
test edilmiş çok kiracılı bir güven ilkesi yoksa, kiracıya özel güvenilir bir
veren kullanın.

Kaynak sunucusu JWT imzasını verenin güvenilir anahtarlarıyla; vereni, beklenen hedef kitleyi, zaman taleplerini ve her araç için gereken kapsamları ya da rolleri doğrulamalıdır.
Kaynak sunucusu JWT imzasını verenin güvenilir anahtarlarıyla; vereni, beklenen hedef kitleyi, zaman taleplerini ve her araç için gereken kapsamları ya da rolleri doğrulamalıdır.
Yalnızca tanıdık bir kiracıdan gelen herhangi bir belirteci kabul etmek
yeterli değildir. Anahtarları güvenli biçimde önbelleğe alın ve anahtar döndürmeyi destekleyin; meta veriler alınamadığında imza
veya geçerlilik süresi doğrulamasını devre dışı bırakmayın.

MCP uygulamanız veya ağ geçidiniz aracılığıyla doğru korunan kaynak meta verilerini ve yararlı bir meydan okumayı yayımlayın.
Tek başına bir Entra uygulama kaydı, MCP uç noktanız için RFC 9728 meta verilerini
yayımlamaz.

## Aktarım ve uygulama denetimleri

Uzak uç noktaları HTTPS üzerinden sunun. Yerel HTTP için `127.0.0.1` bağlantıyı
DNS yeniden bağlama saldırılarını önlemek amacıyla Host ve Origin üstbilgilerini açık izin listelerine göre doğrulayın. OAuth
CIMD meta verilerinin alınmasını bir SSRF sınırı olarak ele alın;/yönlendirmeleri ve DNS'in yeniden çözümlenmesini de denetleyin.
yönlendirmeleri ve DNS'in yeniden çözümlenmesini de denetleyin.

Gelen bir Foundry veya Graph belirtecini MCP'ye iletmeyin; MCP belirtecini de değiştirmeden aşağı akış kaynağına göndermeyin.
Aşağı akış için ayrı bir yetkilendirilmiş kimlik bilgisi alın.
OAuth proxy'si olarak çalışıyorsanız, üst akışa geçmeden önce istemci başına kullanıcı onayını zorunlu kılın;
mevcut bir üst akış onay çerezi yeterli değildir.

MCP durum bilgisizdir: istemci meta verileri kimlik değildir. Bir uygulama istekler arasında
durum saklıyorsa erişimi doğrulanmış çağırana bağlayın ve
her kullanımda yetkilendirmeyi yeniden denetleyin. Aşama 5'teki [güvenlik kontrol listesi](../mcp-security/README.md)
tutamaçları ve birden fazla gidiş dönüş içeren istekleri daha ayrıntılı ele alır.

## Yetkilendirme sınırını uygulayın

Şunu kullanarak [OAuth korumalı MCP selamlaması](../mcp-oauth2-demo/README.md) meta verileri,
kaynağa bağlı belirteçleri, veren/ve hedef kitle denetimini ve modern araç çağrılarını öğrenin.
Sürecin içindeki yetkilendirme sunucusu, yerel makineden makineye iletişim için kullanılan bir düzenektir;
**Entra ID değildir**, ve tarayıcı PKCE'sini ya da CIMD'yi uygulamaz.

Şu [Foundry köprüsü](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
ayrı bulut bağlantısı için `DefaultAzureCredential` kullanır ve yerel bir alt süreç için resmi, modern bir MCP istemcisinden yararlanır. Testleri Foundry'yi taklit eder
ve kimlik bilgisi gerektirmeden onay ve temizleme sınırlarını sınar.
ve kimlik bilgisi gerektirmeden onay ve temizleme sınırlarını sınar.

Yerel alıştırma; canlı Entra oturum açma, kiracı onayı, harici
yetkilendirme sunucusu keşfi veya Azure dağıtımını kapsamaz. Bunlar
yapılandırılmış bir kiracı ve kaynaklar gerektirir. Bir dağıtımı
Entra ID ile güvence altına alınmış olarak tanımlamadan önce bu testleri tamamlayın.

## Alıştırma

Amaçladığınız vereni, MCP kaynak URI'sini/hedef kitlesini, temsilci kapsamlarını veya
uygulama rollerini, yönlendirme URI'sini ve istemci türünü belgeleyin. Yanlış veren, yanlış
hedef kitle, süresi dolmuş belirteç, eksik kapsam, değiştirilmiş meta veriler ve reddedilen onayı test edin.
Gerçek belirteçleri kaynak koda, not defterlerine, test düzeneklerine veya sorun açıklamalarına asla yapıştırmayın.

Yerel bir denetim için OAuth örneğindeki `mvn clean verify` komutunu yeniden inceleyin.
Testleri `BUILD SUCCESS` ile bitmeli ve Entra kiracısı olmadan kaynağa bağlı
yetkilendirmeyi göstermelidir. Yerel denetim başarısız olursa devam etmeden önce Maven
hatasını ve OAuth dersindeki sorun giderme adımlarını kullanın.

## Anladığınızı kontrol edin

Kiracınızdan alınmış geçerli bir belirteç, tüm MCP araçlarını otomatik olarak yetkilendirir mi?
Hayır. Sunucu ayrıca hedeflenen hedef kitleyi doğrulamalı ve her işlem için gereken kapsamları
veya rolleri denetlemelidir. Yerel alıştırma canlı bir Entra dağıtımını doğrulamaz.
veya rolleri denetlemelidir. Yerel alıştırma canlı bir Entra dağıtımını doğrulamaz.

## Kaynaklar

- [MCP yetkilendirmesi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP güvenlik en iyi uygulamaları](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Microsoft kimlik platformu](https://learn.microsoft.com/entra/identity-platform/)
- [Foundry Entra kimlik doğrulaması](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Sırada ne var

**Önceki:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Sonraki:** [MCP uygulamalarını test etme](../../03-GettingStarted/08-testing/README.md),
ardından dağıtım.
Şuraya dönün: [Foundry aracı entegrasyonu](../mcp-foundry-agent-integration/README.md)
Aşama 5'te.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->