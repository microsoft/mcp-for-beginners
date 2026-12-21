# Azure ile OAuth korumalı bir MCP dağıtımı planlayın

Bu ders şu sürümü hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps kapsayıcıyı barındırır; Azure API Management (APIM) MCP uç noktasının önündeki
ağ geçididir.

**Aşama 5 · İleri Düzey · Tahmini 60–120 dakika**, kurulum, indirmeler
ve bulut hazırlığı hariç. Önce şunları tamamlayın: [Modül 02 güvenlik](../../02-Security/README.md),
ve [yerel OAuth dersi](README.md), ayrıca [Modül 09](../../09-CaseStudy/README.md).
APIM, istekler
arka ucunuza ulaşmadan önce kimlik doğrulaması yapabilen ve istekleri yönlendirebilen bir ağ geçididir; arka ucun yetkilendirme denetimlerinin yerini almaz.
Kaynaklar arası kaynak paylaşımı (CORS) hangi tarayıcı kaynaklarının yanıtları okuyabileceğini
denetler; yetkilendirmenin yerini tutmaz.
OpenID Connect (OIDC) OAuth üzerine kurulu bir kimlik katmanıdır.

> [!IMPORTANT]
> Bu ek, bir dağıtım tasarımı kontrol listesidir; denenmiş bir Azure dağıtım
> tarifi değildir. Değiştirilmemiş yerel demo
> genel erişime açılmaya hazır değildir. Yerel testlerde Container App, APIM politikası, harici kimlik
> sağlayıcısı veya bulut kimlik bilgileri denenmemiştir.

## Öğrenecekleriniz

- Genel MCP kaynağını ve yetkilendirme sunucusunun verenini belirleyin.
- Ağ geçidinde ve arka uçta gereken denetimleri açıklayın.
- Bir dağıtımı üretime hazır olarak nitelendirmeden önce kabul testlerini planlayın.

## Hedef sürümler ve test edilen kaynak kodu

| Bileşen | Hedef |
|---|---|
| MCP specification | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Bkz. [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Inspector için Node.js | 26.14.0 |

Şunlarla başlayın: [yerel kurulum ve Inspector talimatları](README.md). Gerçek
uygulama, ikinci bir yapılandırma örneğinden ziyade başvurulacak kaynaktır:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) selamlama aracını ve döngü geri dönüşü Host
  ve Origin izin listelerini kaydeder./ve Origin izin listelerini kaydeder.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  yetkilendirme sunucusu ve kaynak sunucusu filtrelerini ayırır,
  korumalı kaynak meta verilerini yayımlar ve veren, kaynak kitlesi ile kapsamı doğrular.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) şunları tanımlar:
  yerel veren, kaynak ve bağlantı noktası.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  yerel token oluşturmayı, meta verileri, kimliği doğrulanmış MCP çağrılarını ve
  taşıma katmanının reddetme durumlarını sınar.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  istemci yapılandırmasını denetler ve hatalı JWT verenleriyle kitlelerini reddeder.

Bu testler, bir ağ geçidinin aynı davranışı koruduğunu kanıtlamaz.
Bu alıştırma, dağıtılabilir bir APIM politikası sunmaz.

## Genel kaynağı ve vereni seçin

Bir **veren** tokenları imzalayan yetkilendirme sunucusunu tanımlar.
Bir **kaynak kitlesi** tokenın erişebileceği API'yi tanımlar. İstemci kimliği
istekte bulunan uygulamayı tanımlar; MCP kaynak kitlesi değildir.

Örneğin, aşağıdakiler tasarım yer tutucularıdır; dağıtılmış uç noktalar değildir:

| Ayar | Örnek | Gerekli mutabakat |
|---|---|---|
| Genel MCP kaynağı | `https://mcp.example.com/mcp` | İstemcinin `resource` parametresi, JWT kitlesi, APIM kitle denetimi ve arka uç kitle denetimi |
| Yetkilendirme sunucusu vereni | `https://login.example.com/tenant` | Sağlayıcı meta verileri, JWT vereni, APIM güveni ve arka uç güveni |
| Gerekli izin | `mcp.access` | Token izinleri ve hem ağ geçidinin hem de/arka ucun yetkilendirme kuralları |
| Korumalı kaynak meta verileri | MCP sorgulamasında duyurulan genel HTTPS URL'si | Meta verilerin `resource` genel MCP kaynağıdır; `authorization_servers` güvenilen vereni adlandırır |

APIM farklı bir özel arka uç ana makine adına erişse bile kitle olarak genel MCP kaynak URI'sini kullanın.
Bu değerleri tutarlı tutun; doğrulamayı
istemci kimliğini veya ilgisiz bir API'nin tokenını kabul edecek şekilde gevşetmeyin.

Örnek, yerel bir istemci kimlik bilgileri yetkilendirme türü, bellekte tutulan bir istemci kayıt defteri
ve başlangıçta oluşturulan imzalama anahtarlarını kullanır. Değişiklik yapmak `DEMO_OAUTH_ISSUER` veya
`DEMO_OAUTH_RESOURCE` demo adreslerini değiştirir; harici bir kimlik sağlayıcıyla entegrasyon sağlamaz, anahtarları kalıcı kılmaz veya üretim güvenini yapılandırmaz.
veya

Üretim için, dağıtımdan önce kalıcı anahtar döndürme ve kimlik bilgisi yönetimi içeren özel bir yetkilendirme sunucusu
entegrasyonu uygulayıp doğrulayın.
Etkileşimli istemciler OAuth 2.1 yetkilendirme kodu akışını PKCE ile,
yetkilendirme yanıtı veren doğrulamasını ve güncel istemci kaydı
gereksinimlerini kullanmalıdır; kullanımdan kaldırılmış DCR yerine CIMD tercih edilmelidir. Yerel makineden makineye
demo, bu etkileşimli akışları uygulamaz. Şunları izleyin:
[güncel MCP yetkilendirme gereksinimleri](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Container App sınırını hazırlayın

Bu özel Java sunucusu için bağımsız bir kapsayıcı uygulaması kullanın. Bir kapsayıcı
barındırmak MCP yetkilendirmesini otomatik olarak eklemez veya yükseltmez.

1. Projeyi yerel olarak oluşturup doğrulayın; bunun için [README](README.md)dosyasını kullanın, ardından
   şurada bulunan [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) dosyasını Docker'ın bulunduğu bir ortamda derleyin. Kapsayıcı
   çalıştırma, yerel Maven testlerinin kapsamında değildir.
2. Şu hedef bağlantı noktası için bir giriş planlayın: **8081**, bu örnekte buna eşleşen. Varsayılanı
   `SERVER_ADDRESS=127.0.0.1` kapsayıcı bağlantı noktası yönlendirmesi üzerinden erişilebilir değildir.
   Kapsayıcının içinde şu adrese bağlanmak `SERVER_ADDRESS=0.0.0.0` giriş için gereklidir,
   ancak uygulamayı genel kullanıma hazır hâle getirmez.
3. SDK başlık doğrulayıcısını koruyun. Yalnızca yerel kullanıma yönelik izin listelerini,
   gözden geçirilmiş ve açıkça belirtilmiş arka uç/ve seçilen topoloji için onaylanmış tarayıcı Origin değerleriyle değiştirin.
   Yönlendirmeyi çalıştırmak için doğrulamayı kaldırmayın veya sınırsız
   joker karakterler kullanmayın. İletilen başlıklara yalnızca denetiminizdeki
   ağ geçidinden geldiklerinde güvenin.
4. APIM'in erişebileceği özel bir arka ucu tercih edin veya arka uç girişini
   hedeflenen ağ geçidi ağıyla sınırlayın. Ağ geçidi yapılandırmasını basitleştirmek
   için Container App'i herkese açık hâle getirmeyin.
5. Genel sınırda HTTPS zorunlu kılın ve arka uç TLS sertifikalarını doğrulayın.
   Kimlik bilgilerini görüntü katmanlarında, komutlarda veya kaynak dosyalarında değil,
   yönetilen gizli bilgilerde ya da Key Vault'ta saklayın.
6. Çoğaltma eklemeden önce anahtar kalıcılığını ve sağlayıcı entegrasyonunu çözün.
   Değiştirilmemiş demonun işlem başına kullandığı imzalama anahtarları, paylaşılan bir kimlik
   hizmeti değildir ve hizmet yeniden başlatıldığında değişir.

Desteklenen barındırma ve giriş seçenekleri için bkz.
[Container Apps üzerinde MCP](https://learn.microsoft.com/azure/container-apps/mcp-overview)
ve [Container Apps girişi](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## APIM sınırını yapılandırın

Mevcut MCP HTTP uç noktasını korumak ve yönlendirmek için APIM kullanın. Yönetilen bir MCP özelliğini etkinleştirmenin
arka uç protokolünü yükselttiğini varsaymayın.

**Her iki sınırda da doğrulayın.** Yönlendirmeden önce güvenilen imzayı, vereni, genel MCP kitlesini
ve gerekli izni denetlemek üzere uygun bir token doğrulama politikası
yapılandırın. Sağlayıcının gerçek kapsam veya uygulama izni talebi biçimiyle
eşleşin. APIM aynı isteği doğrulasa bile arka uçtaki JWT ve
izin doğrulamasını etkin tutun.

APIM'in `validate-jwt` politikası, imzalama anahtarlarını bulmak için sağlayıcının OpenID Connect keşif
belgesini kullanabilir. Gerçek sağlayıcının desteklenen meta veri ve anahtar döndürme yapılandırmasını
kullanın. Bu demo OIDC keşfini etkinleştirmez:
öğesinin mevcut olduğunu `/.well-known/openid-configuration` varsaymayın ve
yetkilendirme sunucusu keşfini MCP korumalı kaynak meta verileriyle karıştırmayın.

**Keşif uç noktalarına erişimi koruyun.** Korumalı kaynak meta verilerini, istemcilerin almaya çalıştığı erişim tokenını
zorunlu kılmadan yönlendirin. 401 sorgulamasını ve içindeki
`WWW-Authenticate` URL'yi koruyun. Sorgulama `resource_metadata` ve meta verilerde, döngü geri dönüşü veya özel kapsayıcı adresleri değil, erişilebilir genel HTTPS URL'leri bulunmalıdır. APIM bir isteği arka uca
ulaşmadan reddederse APIM'in kendi 401 yanıtı uygun meta veri sorgulamasını sağlamalıdır.
yetkilendirme sunucusu keşfini ve token uç noktalarını MCP aracı
rotasının erişim tokenı gereksiniminin dışında tutun; token uç noktası yine de sağlayıcısının istemci kimlik doğrulamasını gerektirir.
Birleşik yerel demo, her iki rol de aynı kaynağı paylaştığından meta veri sorgulamasını
yerel verene göre oluşturur. Yetkilendirme sunucusunu
MCP kaynağından ayırmak, bu mantığın uyarlanmasını ve ağ geçidi üzerinden sınanmasını gerektirir;

yalnızca adres özelliklerini değiştirmek yeterli değildir.
Protokolü koruyun
POST isteklerini,
dâhil olmak üzere JSON gövdesini,

**istek başına.** ve gerekli içerik müzakere başlıklarını iletin. JSON-RPC hatalarını ve akışlı POST yanıtlarını koruyun; bunları oturum açma HTML'siyle değiştirmeyin, ilerleme bilgilerini `/mcp`tamamlanana kadar arabelleğe almayın veya uygun olmayan bir zaman aşımı uygulamayın. Başlangıç el sıkışması,
oturum başlığı ya da devam ettirilebilir GET taşıması eklemeyin. Kimliği doğrulanmış MCP sonuçlarını `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`istekte bulunanlar arasında paylaşılan önbelleğe almayın.
İlgisiz tokenları iletmeyin
Aynı MCP kaynağına bağlı taşıyıcı tokenı
APIM üzerinden kendi MCP arka ucuna iletilebilir; burada tekrar doğrulanır.
Bu, tek bir mantıksal kaynak için ağ geçidi üzerinden iletimdir; başka bir API için verilmiş tokenı kabul etme
veya sonraki bir hizmete aktarma izni değildir. Sonraki çağrılar için ayrı olarak yetkilendirilmiş, hedefi doğru belirlenmiş kimlik bilgileri edinin.

**Bir tokenı kabul ettirmek için arka uç doğrulamasını asla devre dışı bırakmayın veya kitle denetimlerini.** değiştirmeyin.
Bkz.
APIM'de MCP erişimini güvenceye alma
ve
validate-jwt ilkesi başvurusu
Dağıtım kabul kontrol listesi
Dağıtımı çalışıyor olarak nitelendirmeden önce bu denetimleri genel ağ geçidine karşı çalıştırın ve gerçek komutları

ve çıktıları kaydedin: [Eksik token, erişilebilir bir korumalı kaynak meta verisi](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
sorgulamasıyla birlikte 401 döndürür; meta veriler genel kaynağı ve güvenilen vereni tanımlar. [Yanlış veren, kitle veya izinler, süresi dolmuş tokenlar ve geçersiz imzalar](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## APIM ve arka uç tarafından reddedilir. Denetimleri atlayan alternatif bir rota yoktur.

Yetkili ve güncel protokolü kullanan bir istemci sunucuyu keşfeder, araçları listeler ve çağırır;
APIM üzerinden beklenen selamlama yanıtını alır.

- Ham yanıtlar
  değerini korur; desteklenmeyen sürümler reddedilir;
- Origin
  ve Host korumaları ile yalnızca POST davranışı etkili kalır.
- Kullanılıyorsa akış, ilerleme ve tamamlanma bilgilerini korur. Ağ geçidi önbelleğe alma,
  `hello`CORS, hata politikaları ve zaman aşımları MCP sözleşmesini değiştirmez.
- Yeniden başlatma, imzalama anahtarı döndürme ve çoğaltma testleri, tokenları günlüklerde açığa çıkarmadan `resultType`amaçlanan yetkilendirme davranışını korur.
  Yerel Java ve Inspector sonuçları yalnızca yerel örnek için geçerlidir;/Azure dağıtım davranışını kanıtlamaz. Azure kaynaklarını, yönlendirmeyi, politikaları,
- sağlayıcı güvenini ve dağıtım maliyetlerini kendi yapılandırdığınız dağıtımda doğrulayın.
  Kontrol edin ve sonraki adım
- Bir ağ geçidi tokenı doğruluyorsa arka uç kendi kitle ve
  izin denetimlerini atlayabilir mi? Hayır. Yetkilendirmeyi her iki sınırda da uygulayın ve doğrulayın.

Bu ek, bir dağıtım tarifi değil, tasarım alıştırmasıdır. Başka bir Aşama 5 konusu seçmek için
ileri düzey konular dizinine
dönün.

## Kontrol ve sonraki adım

Bir ağ geçidi tokenı doğruluyorsa arka uç kendi kitle ve
izin denetimlerini atlayabilir mi? Hayır. Yetkilendirmeyi her iki sınırda da uygulayın ve doğrulayın.
Bu ek, bir dağıtım tarifi değil, tasarım alıştırmasıdır. Başka bir Aşama 5 konusu seçmek için
[ileri düzey konular dizinine](../README.md) dönün.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->