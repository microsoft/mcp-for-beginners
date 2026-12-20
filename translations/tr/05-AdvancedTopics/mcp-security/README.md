# Gelişmiş bir MCP uygulamasının güvenliğini sağlayın

Bu ders şunları hedefler: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python örneklerinde **3.13.17** ve `mcp` **2.3.0**. Güvenli Java örneği
Java **25.0.5.1+2**, Spring AI **2.1.0**, ve MCP Java SDK **2.2.0**.
Tam kurulum için [Python sürüm sabitlemelerine](../../../../05-AdvancedTopics/requirements.txt) ve
[OAuth örneğine](../mcp-oauth2-demo/README.md) bakın.

**Aşama 5 · İleri Düzey · Tahmini 60–120 dakika**, kurulum, indirmeler
ve bulut hazırlığı hariç. Önce [Modül 02 güvenlik](../../02-Security/README.md),
[basit kimlik doğrulama](../../03-GettingStarted/11-simple-auth/README.md),
ve [OAuth](../mcp-oauth2-demo/README.md) ile
[Entra ID](../mcp-security-entra/README.md) derslerini Aşama 3'te tamamlayın.

Yetkilendirme kararı, kimliği doğrulanmış bir çağıranın bir işlemi gerçekleştirip gerçekleştiremeyeceğini sorar.
Onay, bir kişiden alınan izni kaydeder; sunucunun yetkilendirme denetiminin yerini almaz.
Sunucu tarafında istek sahteciliği (SSRF) şu durumda gerçekleşir:
Bir saldırgan, sunucunun amaçlanmamış bir ağ hedefine istek göndermesine neden olduğunda.
Siteler arası istek sahteciliği (CSRF) tarayıcıyı, istenmeyen bir isteği göndermesi için kandırır
ve bunu kullanıcının mevcut kimlik bilgileriyle yapar.
Çok turlu istek (MRTR) sunucunun, istemcinin
yanıtla işlemi yeniden denemesinden önce girdi istemesine olanak tanır.

## Öğrenme hedefleri

- Kimlik doğrulama, yetkilendirme, onay ve model güvenliğini birbirinden ayırın.
- Güncel OAuth keşif ve kaynak hedefli belirteç gereksinimlerini uygulayın.
- Kafa karışıklığına dayalı vekil davranışını, belirteç aktarımını, SSRF'yi ve handle'ların kötüye kullanımını önleyin.
- Araç çalıştırmayı sınırlandırın ve alınan talimatları güvenilmeyen veri olarak ele alın.
- Kapsamı olduğundan fazla göstermeden operasyonel izleme ve tedarik zinciri denetimlerini planlayın.

## Güven sınırlarını belirleyin

Bir MCP ana bilgisayarı, sunucularla iletişim kuran istemci bileşenleri içerir. Bir model
araç çağrısı önerebilir; ancak ilkelerden ana bilgisayar ve sunucu sorumludur.
Araç açıklamaları, istemler ve çıktı ek açıklamaları yetkilendirme değildir.
Çağıranın kimliğini doğrulayın, işlemin izinlerini denetleyin, bağımsız değişkenlerini
doğrulayın, gerekli onayı alın ve ancak bundan sonra işlemi gerçekleştirin.

stdio için ana bilgisayar yerel bir süreç başlatır ve kimlik bilgilerini
ortamı veya gizli bilgi mekanizması aracılığıyla sağlar. HTTP OAuth akışları, stdio
kimlik doğrulama mekanizması değildir. Yerel bir süreç de dosya sistemi yalıtımına,
en az ayrıcalık ilkesine ve gözden geçirilmiş bir başlatma yapılandırmasına ihtiyaç duyar.

## HTTP yetkilendirme kontrol listesi

Normatif
[yetkilendirme belirtimini](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ve
[güvenlik en iyi uygulamalarını](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Sınır | Gerekli uygulama davranışı |
| --- | --- |
| Kaynak keşfi | RFC 9728 meta verisi ve herkese açık 401 yanıtı |
| Düzenleyici keşfi | RFC 8414'ü doğrulayın/OpenID Connect düzenleyici meta verisi |
| Tarayıcı akışı | PKCE S256, state ve tam olarak kayıtlı yönlendirme URI'leri |
| Belirteç hedeflemesi | RFC 8707 `resource` kanonik MCP kaynağı için |
| Yetkilendirme yanıtı | Beklenen düzenleyiciyi bağlayın; mevcutsa doğrulayın `iss` |
| Duyurulan `iss` destek | Eksikse reddedin `iss` destek duyurulmuşsa |
| Belirteç doğrulama | İmza, düzenleyici, hedef kitle, sona erme, kapsamlar veya roller |
| Kimlik bilgisi depolama | Kimlik bilgilerini yetkilendirme sunucusu düzenleyicisine göre yalıtın |
| İstemci kaydı | CIMD veya ön kayıt; DCR kullanımdan kaldırılmıştır |

Etkileşimli istemciler için PKCE S256 kullanan yetkilendirme kodu akışını kullanın. Şunu gönderin:
RFC 8707 `resource` hem yetkilendirme hem de belirteç isteklerinde. Şunu kaydedin:
PKCE işlemiyle birlikte beklenen düzenleyiciyi kaydedin ve mevcut yanıtı, kodu kullanmadan önce
`iss` tam dize karşılaştırmasıyla karşılaştırın. Meta veriler şu değeri belirtiyorsa
`authorization_response_iss_parameter_supported: true`eksikse
`iss` bunu da reddedin. Belirteci ve işleme özgü izinleri her
kaynak isteğinde doğrulayın; yalnızca keşif sırasında değil.

Destekleniyorsa (CIMD) tercih edin veya
ön kayıt kullanın. Düzenleyici değişikliğinden sonra istemci kimlik bilgilerini yeniden kullanmayın.

CIMD, keyfi HTTPS meta verilerini güvenli hâle getirmez. Getirme boyutunu ve süresini sınırlandırın,
yönlendirmeleri doğrulayın, hedef adresleri çözümleyip yeniden doğrulayın ve
ayrı bir yerel geliştirme ilkesiyle açıkça yetkilendirilmedikçe özel, döngüsel, bağlantı-yerel
ve bulut meta verisi hedeflerini engelleyin. Aynı SSRF
denetimlerini kaynak meta verilerine, düzenleyici meta verilerine ve araçların yönlendirdiği URL getirmelerine uygulayın.

Herkese açık istemciler istemci sırrını gizli tutamaz. Gizli istemciler kimlik bilgilerini
korumalıdır; tercihen yönetilen kimlik veya güvenli bir kimlik bilgisi
deposu kullanmalıdır. Bir modelin sırrı tekrarlayabilmesini kimlik doğrulama olarak kullanmayın.

## Belirteç aktarımı yok

MCP sunucusu, kendi kaynak hedef kitlesi için verilmemiş belirteçleri reddetmelidir.
Microsoft Graph veya Foundry için tasarlanmış bir belirteci kabul edip
değiştirmeden iletmeyin. Açıkça
yetkilendirilmiş bir değişim, yetkilendirilmiş akış veya iş yükü kimliği aracılığıyla ayrı bir alt akış kimlik bilgisi edinin. Hem
MCP işlemi yetkilendirmesini hem de alt akış API'si yetkilendirmesini uygulayın.

OAuth vekili olarak çalışırken **her istemciden önceden onay** alın
ve ardından üst akışını başlatın. Onayı kullanıcıya, istemci kimliğine, kapsamlara ve tam
yönlendirme URI'sine bağlayın. Üst akış sağlayıcısının mevcut onay çerezi, yeni kaydedilmiş
bir MCP istemcisini yetkilendirmez. Tarayıcı onayı için CSRF koruması, tek kullanımlık state, güvenli
çerezler ve çerçevelemeyi önleme denetimleri kullanın.

## Durum bilgisiz olmak, izinsiz olmak demek değildir

Geçerli çekirdek protokolde oturum veya başlatma el sıkışması yoktur.
Her istek sürümü ve yetenekleri şu alanda taşır: `_meta`; HTTP yönlendirmesi şu bilgileri kullanır:
`Mcp-Method` ve `Mcp-Name` gerektiğinde. Bu alanlar güvenilmeyen meta verilerdir,
kimlik değildir. İstemci adına, bağlantı kimliğine veya hatırlanan bir oturuma dayanarak asla yetkilendirme yapmayın.
oturum.

Şu [bağlam örneği](../../../../05-AdvancedTopics/samples/advanced_server.py) açıkça tanımlanmış
sunucu tarafından oluşturulan, sona erme süresi, iptal ve sahip denetimleri olan handle'ları gösterir. İşletim sistemi kullanıcısına
bağlama yalnızca yerel stdio içindir. Uzak bir sunucu, handle'ları
doğrulanmış sorumluya bağlamalı ve her kullanımda paylaşılan bir depoya göre yeniden yetkilendirmelidir. Tahmin
edilmeye karşı direnç tek başına yetkilendirme değildir.

MRTR `requestState` istemci tarafından döndürüldüğünde saldırgan denetimindedir.
İş mantığını etkileyen durumu bütünlük, sorumlu, işlem,
parametre ve sona erme bilgilerine bağlayarak koruyun. Tek seferlik eylemler için
sunucu tarafında tek kullanımlılık zorlaması ekleyin. Form üzerinden bilgi istemeyi
kimlik doğrulama veya yan etkinin onaylanması yerine kullanmayın.

## Yerel aktarım denetimleri

Şu [HTTP deneme sunucusu](../../../../05-AdvancedTopics/samples/http_server.py) şu adrese bağlanır: `127.0.0.1`
ve açık Host ile Origin izin listelerini etkinleştirir. Yalnızca aritmetik işlemleri sunar
ve **güvenli** bir üretim uç noktası değildir. Döngüsel adres ve Origin denetimleri
DNS yeniden bağlamayı azaltır; kimlik doğrulamanın yerini almaz.

Şunu [OAuth selamlaşmasını](../mcp-oauth2-demo/README.md) korumalı yerel
makineden makineye akış için kullanın. Testleri gerçek belirteç verilmesini, yanlış
kaynak için reddetmeyi, düzenleyici ve hedef kitle denetimlerini ve resmi SDK araç çağrılarını sınar.
Bu, üretim yetkilendirme sunucusu veya tarayıcı oturum açma uygulaması değildir.

## Model ve araç güvenliği

Arama parçalarını, belgeleri, araç çıktılarını ve aracı bağımsız değişkenlerini
güvenilmeyen veri olarak ele alın. Talimatları ayrı tutun, kaynağı koruyun, izin listeleriyle
araçları ve hedefleri sınırlandırın ve hassas eylemler için açık onay isteyin.
Girdi boyutunu, çıktı boyutunu, eşzamanlılığı, yürütme süresini ve sağlayıcı maliyetini sınırlandırın.
Yürütülebilir iş yükleri için süreç/ve kapsayıcı yalıtımı kullanın; kısıtlanmamış bir
kabuk veya dosya yazma aracını başlangıç düzeyinde bir örnek olarak sunmayın.

Microsoft Prompt Shields ve Azure AI Content Safety, algılama
sinyalleri ekleyebilir; ancak bunlar istem enjeksiyonuna veya bir yetkilendirme
sınırına karşı kanıt değildir. Etkinleştirmeden önce yanlış pozitifleri, yanlış negatifleri, kesintileri ve veri saklama
gereksinimlerini sınayın. Burada canlı Content Safety tümleştirmesi olduğu
iddia edilmemektedir.

## İzleme ve tedarik zinciri

stdio günlüklerini stderr'e yazın ve dağıtımlar için OpenTelemetry'yi veya onaylı telemetri
işlem hattınızı kullanın. Belirteçleri, sorgu dizelerindeki API anahtarlarını, kişisel
içeriği ve sağlayıcıların ham istisnalarını ayıklayın. İşlem adlarını, güvenli durum
kodlarını, süreleri, bağıntı tanımlayıcılarını ve ilke kararlarını kaydedin. Telemetri
erişimini kısıtlayın ve saklama süresini bilinçli olarak belirleyin.

Bağımlılık sürümlerini sabitleyin, yukarı akış sürümlerini gözden geçirin, yerel bağımlılık taraması çalıştırın
ve ekosistem kullanıyorsa test edilmiş kilit dosyalarını saklayın. Birim testinin başarılı olması,
bağımlılık taramasının kapsamını kanıtlamaz. Bildirilen
güvenlik bulgularını deponun özel güvenlik süreci aracılığıyla inceleyin.

## Uygulama ve kanıt

Şuradan `05-AdvancedTopics`şunu çalıştırın:

```powershell
python -m pytest tests -q
```

Yanlış sahip, süresi dolmuş handle'lar, geçersiz Host ve/Origin, protokol sürümü hataları ve sağlayıcı arızalarına yönelik odaklı testleri inceleyin; Foundry
onayını da kontrol edin.
Ayrı Java örneği testlerini belgelerde belirtildiği gibi kendi dizininden çalıştırın.
Bunlar davranış denetimleridir; sızma testi veya güvenlik onayı değildir.
Bu denetimler canlı Entra, harici OAuth, Azure dağıtımı veya
güvenlik hizmeti çağrılarını sınamaz; bunlar yapılandırılmış kaynaklar ve kimlik bilgileri gerektirir.

## Kontrol edin ve özetleyin

Başka bir API için alınmış OAuth belirteci bu MCP kaynağını çağırmak için yeterli mi? Hayır.
Belirtecin amaçlanan hedef kitlesini ve her işlem için gereken izni doğrulayın.
Keşif meta verileri ve istemcinin sağladığı bir handle, kimlik kanıtı değildir.

## Sırada ne var?

**Önceki:** [ölçeklendirme](../mcp-scaling/README.md) ·
**Sonraki:** [web araması](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->