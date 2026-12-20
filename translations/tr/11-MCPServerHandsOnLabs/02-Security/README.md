# Güvenlik ve çok kiracılılık

Bu dersin hedefi [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython kullanın **3.13.17**, **mcp 2.3.0**, ve isteğe bağlı Inspector **2.18.0**.
Güncel [yetkilendirme gereksinimlerini](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ve [güvenlik en iyi uygulamalarını](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
ile birlikte [çalıştırılabilir uygulamayı](../solution/README.md).
Kurulum ve indirmeler hariç 45–90 dakika ayırın. Önce
[mimari laboratuvarını](../01-Architecture/README.md) okuyun; canlı izolasyon
kontrolü ayrıca şu laboratuvardaki özel veritabanını gerektirir: [lab 04](../04-Database/README.md).

## Öğrenme hedefleri

- Çok kiracılı veri yalıtımı için RLS uygulayın ve doğrulayın.
- Microsoft Entra ID ile kimlik doğrulama ve yetkilendirme tasarlayın.
- Uygun veri korumasıyla denetim günlüklerini yapılandırın.
- Uygulama ve veritabanında derinlemesine savunma uygulayın.
- Denetimleri sistematik testlerle doğrulayın.
- Güvenlik olaylarını izleyin ve bir müdahale prosedürü tanımlayın.

## Güven sınırını belirleyin

Sunulan uygulama **yalnızca stdio kullanır**. Güvenilen yerel operatörü şunları sağlar:
`DATABASE_URL` ve `ALLOWED_STORES`. Araç bağımsız değişkenleri, bilgi alma yanıtları,
istemci meta verileri ve alınan ürün metinleri güvenilmezdir. Bunların hiçbiri mağazayı
sorumlunun izin verilenler listesine ekleyemez. Her yerel güvenlik sınırı için ayrı bir süreç ve kısıtlı bir veritabanı
kimlik bilgisi kullanın.

`Principal.authorize` her araç işleminden önce veritabanı/sağlayıcısına
erişim için çalışır. MRTR yalnızca eksik mağaza seçimini alır; erişim izni vermez.
Çağıran taraf rastgele bir bilgi alma yanıtı gönderebilir; bu nedenle yetkilendirme
seçimden sonra yeniden çalışır. Önceki hiçbir araç çağrısı, keşif yanıtı, bağlantı
veya opak devam durumu bir kimlik kanıtı değildir.

## Veritabanı denetimlerini katmanlandırın

Şunları inceleyin: [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) ve
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Şunları devralan, sahip olmayan ve süper kullanıcı olmayan bir çalışma zamanı oturumu açma hesabı kullanın: `mcp_reader`,
   yetkisi yoktur `BYPASSRLS`ve yazma ya da şema oluşturma ayrıcalığı yoktur.
1. Gömülü vektörler
   ve satır öğeleri dâhil, kiracıya ait her tabloda RLS'yi etkinleştirin ve zorunlu kılın. Bileşik yabancı anahtarlar kiracı anahtarını içerir.
1. Eksik durumda kapalı kalacak bir ayar kullanan SELECT politikaları kullanın:/boş mağaza ayarı.
1. Bağlamı ayarlamadan önce salt okunur bir işlem başlatın:
   `set_config('app.store_id', $1, true)`.
1. Her sorgu değerini bağlayın. Çağırana SQL veya gelişigüzel
   tablo/sütun tanımlayıcıları yerine adlandırılmış işlemler sunun.
1. Tarih aralığını, sonuç sayısını, havuz boyutunu ve yürütme süresini sınırlandırın.

Özel bir PostgreSQL ayarı **bir kimlik doğrulama mekanizması değildir**. Bu ayarı tutan herkes
ayarlayabilir. Uygulama, veritabanı kimlik bilgisini gizli tutmalı, yetkisiz mağazaları
reddetmeli ve gelişigüzel bir SQL rotası sunmamalıdır. Güvenliği ihlal edilmiş bir uygulamaya karşı daha güçlü koruma için
ayrı kiracı kimlik bilgileri
veritabanları veya veritabanı tarafından zorlanan bir kimlik eşlemesi kullanın./kullanın.

`FORCE ROW LEVEL SECURITY` süper kullanıcıları veya `BYPASSRLS` rolleri kısıtlamaz.
Hazırlama ve veri alımı için ayrı operatör yetkisi kullanılır. Bu
kimlik bilgilerini MCP ana makine yapılandırmasına asla koymayın. Örnek yalnızca sentetik müşteri
adlarını okur; PII eklemek için veri sınıflandırması ve saklama incelemesi gerekir.

## Uzak HTTP yetkilendirme sınırı tasarlayın

Yerel sorumlu, Azure Container Apps veya paylaşılan bir HTTP
sunucusu için yeterli değildir. OAuth erişimi belirteçler aracılığıyla devreder; bir **veren** belirteç oluşturur ve
belirtecin **hedef kitlesi** amaçlanan alıcıyı belirtir. Proof Key for Code
Exchange (PKCE) yetkilendirme kodunu, kodu isteyen istemciye bağlar.
Siteler arası istek sahteciliği (CSRF) tarayıcıyı istenmeyen bir istek göndermeye kandırır;
sunucu tarafında istek sahteciliği (SSRF) sunucuyu istenmeyen bir hedefe istek göndermeye kandırır. DNS yeniden bağlama, bir isteği istenmeyen bir adrese yönlendirmek için ad çözümleme sonuçlarını değiştirir. Transport Layer Security
hedef. Uç noktayı kullanıma açmadan önce şu denetimleri tamamlayın:
İletim Katmanı Güvenliği (TLS) ağ trafiğini korur.
Alanı

| Gerekli tasarım | Korunan kaynak keşfi |
| --- | --- |
| RFC 9728 meta verilerini ve kullanışlı bir | challenge yayımlayın; istemciler, RFC 8414 veya OpenID Connect discovery aracılığıyla güvenilir yetkilendirme sunucusu meta verilerini keşfeder. `WWW-Authenticate` Yetkilendirme kodu akışı |
| OAuth 2.1, S256 kullanan PKCE, tam eşleşen yönlendirme URI'leri, CSRF koruması ve tek kullanımlık, kısa ömürlü durum bilgisi kullanın. | Kaynak göstergeleri |
| RFC 8707 | ögesini hem yetkilendirme hem de belirteç isteklerine ekleyerek kanonik MCP sunucusu URI'sini belirtin. `resource` Belirteç doğrulama |
| Her istekte imzayı doğrulayın | algoritma, güvenilir veren, MCP sunucusu hedef kitlesi, sona erme zamanı/henüz geçerli olmama zamanı ve işleme özgü kapsamlar; doğrulanmış kimliği sunucu tarafında mağazalarla eşleyin./Veren yanıtı doğrulaması |
| Doğrulanmış beklenen vereni PKCE isteğiyle birlikte kaydedin. Varsa | değerini, hata yanıtları da dâhil olmak üzere, belirteç uç noktasına kodu göndermeden önce tam olarak karşılaştırın. Eksikse reddedin: `iss` meta veriler bunu duyuruyorsa `iss` ; duyurulmuyorsa ve yoksa belirtim devam etmeye izin verir. Veren dizesini normalleştirmeyin. `authorization_response_iss_parameter_supported=true`İstemci kaydı |
| Client ID Metadata Documents'ı tercih edin | CIMD (veya desteklendiği şekilde önceden kayıt yapın. Dynamic Client Registration kullanımdan kaldırılmıştır; yeni örneğin varsayılanı değildir. Alınan meta verileri güvenilmez kabul edin ve SSRF ile DNS yeniden bağlamaya karşı korunun.) Alt sistem kimlik bilgileri |
| İstemcinin MCP erişim belirtecini asla PostgreSQL'e veya Foundry'ye aktarmayın. Uygun kapsamlı, ayrı bir alt sistem belirteci edinin | kimlik bilgisi./Ağ sınırı |
| TLS kullanın, Host ve Origin başlıklarını açık izin listelerine göre doğrulayın, geçersiz kaynakları reddedin, DNS çözümlemesini koruyun ve yerel dinleyicileri loopback üzerinde tutun. Origin başlığının bulunmaması kimlik doğrulama değildir. | Onay ve kapsam |
| En az ayrıcalığı isteyin ve yalnızca geçerli işlem için yetkiyi artırın. Bir proxy, üçüncü taraf yetkilendirmesinden önce her istemci için kullanıcı onayı almalıdır. | SDK'nın güncel stateless Streamable HTTP desteğini ve güncel protokole uygun |

istemcileri kullanın. Ham HTTP isteklerinde eşleşen yönlendirme başlıkları
ve (`Mcp-Method`,
adlandırılmış işlemler için `Mcp-Name` , sürüm meta verileri ve Authorization başlığı gerekir)her istekte. El sıkışma, oturum kimliği, eski SSE uç noktası
veya kalıcı bir
ayarını yeniden kullanıma sokmayın. `logging/setLevel` Bu ders uzak sınırı açıklar; uygulamada bir belirteç

doğrulayıcı veya bulut uç noktası bulunmaz. Yetkilendirme sunucusu, ağ geçidi ve Entra
birlikte çalışabilirliğini, olumsuz testler de dâhil olmak üzere gerçek bir dağıtımda sınayın.
Denetim ve doğrulama

## Yetkilendirme reddi, araç sonucu, süre

ve hassas olmayan bir korelasyon tanımlayıcısı için operatör denetim olaylarını saklayın. Erişimi ve saklama süresini kısıtlayın.
Taşıyıcı belirteçlerini, bağlantı dizelerini, bağımsız değişkenlerin tamamını, ürün
gömülü vektörlerini veya müşteri verilerini kaydetmeyin. Günlük iletisi, inceleme için kanıttır;
erişimin PostgreSQL tarafından reddedildiğinin kanıtı değildir.
Şunlar için

çevrimdışı testleri [reddedilen mağazalar ve MRTR iptali üzerinde çalıştırın. Gerçek RLS'yi, havuzun yeniden kullanımını, geri almayı ve salt okunur ayrıcalıkları](../solution/README.md#run-without-external-services)
canlı veritabanı testiyle
[sınayın. Taklitler yalnızca uygulama sözleşmesini; SQL ayrıştırma testleri yalnızca sözdizimini sınar.](../solution/README.md#verify-real-postgresql-isolation)
Tehdit tablosu oluşturun; güvenilmeyen bir araç çağırıcısını, güvenliği ihlal edilmiş bir ana makineyi, kötü amaçlı bir
ürün açıklamasını, sızdırılmış bir veritabanı kimlik bilgisini ve yanlış atanmış bir operatör rolünü ekleyin.

## Bunları uygulayın

Her biri için önleme, tespit, kalan risk ve sorumlu kişiyi belirleyin.
Uzak yetkilendirme için yanlış hedef kitle, süresi dolmuş
belirteç, yanlış veren, mevcut ancak eşleşmeyen

, duyurulmuş ancak eksik
güvenilmeyen Origin, iptal edilmiş mağaza erişimi ve kiracılar arası tanıtıcıların yeniden kullanımına yönelik olumsuz test planları ekleyin. Beklenen HTTP `iss`protokol hatasını kaydedin `iss`,
ve aşağı sisteme hiçbir çağrı yapılmadığını doğrulayın.
Tehdit tablonuzu kontrol edin: sızdırılmış bir çalışma zamanı veritabanı kimlik bilgisi, yalnızca bir veritabanı ayarı mağazanın kimliğini doğrulamadığından kalan bir risktir. Reddedilen bir/araç çağrısı depoya veya sağlayıcıya ulaşmamalıdır.

Bir olay durumunda erişimi kısıtlayın, hassas bilgilerden arındırılmış kanıtları koruyun, etkilenen
kimlik bilgilerini
ve tanıtıcıları onaylanmış süreç üzerinden iptal edin, kiracı sınırlarını doğrulayın

ve deponun
güvenlik politikasını/izleyin. Açıklanmamış güvenlik açığı ayrıntılarını kamuya açık olarak
yayımlamayın. [Öğrendikleriniz](../../SECURITY.md)Kimlik doğrulama, kimin çağrı yaptığını belirler; yetkilendirme işlemleri sınırlar;
RLS ek bir veritabanı denetimi sağlar.

## Önceki: mimari

Sonraki: ortam kurulumu
Önceki: mimari
[Sonraki: ortam kurulumu](../01-Architecture/README.md) |
[Sonraki: ortam kurulumu](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->