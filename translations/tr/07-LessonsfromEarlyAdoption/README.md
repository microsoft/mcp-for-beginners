# Erken benimsemeden çıkarılan dersler

[![İlk MCP kullanıcılarından çıkarılan dersleri tanıtan video](../../../translated_images/tr/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Videoda eski SDK sözdizimi gösteriliyorsa aşağıdaki sürümlenmiş kaynağı kullanın.

MCP, araçlara, kaynaklara ve istemlere erişimi standartlaştırır. Kendi başına bir
model seçmez, sektörel uyumluluğu sağlamaz veya bir aracın eylemlerini güvenli kılmaz.
Bu modül, **örnek öğretici senaryoları** ile **belgelenmiş
harici projeleri**, birbirinden ayırır, ardından senaryoları çalıştırılabilir bir yerel uygulamaya dönüştürür.

Bu dersin hedeflediği sürüm: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Seviye:** Orta; yeni başlayanlara uygun rehberlik içerir. **Süre:** 20–40 dakika;
kurulum ve indirmeler hariç, temel ders ve yerel alıştırma için.
İsteğe bağlı projeler daha uzun sürer.

## Başlamadan önce

Şuradan devam edin: [Modül 06: Topluluk ve katkılar](../06-CommunityContributions/README.md).
Bu modüldeki kavramları gözden geçirin; bir ana makine, istemci, sunucu, araç, kaynak ve
istemin birbiriyle nasıl ilişkili olduğunu öğrenin.
Bunlara aşina değilseniz tekrar gözden geçirin: [Temel kavramlar](../01-CoreConcepts/README.md).
Yerel alıştırma için Python ve bir terminal gerekir;
[kurulum talimatları](samples/python/README.md) gerekli sürümleri listeler. Bulut
hesabı veya gerçek müşteri verileri gerekmez.

Bu derste **fikstür** sabit test verileridir; **model yönlendirmesi** bir isteği
hangi model sağlayıcısının işleyeceğinin seçilmesi anlamına gelir ve **yetkilendirme** bir kimliğin
bir eylemi gerçekleştirmesine izin verilip verilmediğinin kontrol edilmesidir.
Bir **SDK** yazılım geliştirme kitidir; **şema** verilerin yapısını
tanımlar ve **taşıma katmanı** istemci ile sunucu arasında mesajları taşır.
**JSON-RPC** MCP'nin istekler, yanıtlar ve
bildirimler için kullandığı mesaj biçimidir; **meta veriler** bir mesaja eklenen ilave bilgilerdir.
Bir **önbellek** sonuçları yeniden kullanmak üzere geçici olarak saklar; **kiracı** bir kuruluş
veya yalıtılmış başka bir müşteridir.

Şu yolu izleyin: yerel istemciyi çalıştırın, üç senaryoyu okuyun,
anladıklarınızı kontrol edin ve ardından
[Microsoft sunucu kılavuzunu](microsoft-mcp-servers.md)inceleyip incelemeyeceğinize karar verin. Bu kılavuz,
şuraya geçmeden önce izlenebilecek isteğe bağlı bir yoldur: [Modül 10: MCP iş akışları oluşturma](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Öğrenme hedefleri

Bu modülün sonunda şunları yapabileceksiniz:

- Müşteri desteği, sağlık hizmetleri ve finansal entegrasyon gereksinimlerini analiz etmek.
- Araçlar, kaynaklar ve istemler içeren bir MCP uygulaması oluşturup çalıştırmak.
- Protokol yeteneklerini ana makine, sağlayıcı ve yetkilendirme politikalarından ayırmak.
- Harici bir uygulamayı kaynakları ve çalıştırılabilir kanıtları kullanarak değerlendirmek.
- Yönlendirme, istem yönetimi ve gözden geçirmeli üretim için deneyler tasarlamak.

## Öğrenme uygulamasını çalıştırın

Şununla başlayın: [Python örneği](samples/python/README.md). Yalnızca resmî
`mcp==2.3.0` SDK'yı ve sentetik verileri kullanır. Hesap, API anahtarı, model indirmesi,
hasta kaydı, veritabanı veya ücretli kaynak gerekmez.

Şu [sunucu](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) salt okunur üç araç, bir kaynak
ve bir istem sunar. Şu [istemci](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) sunucuyu
standart girdi ve çıktı (stdio)üzerinden başlatır, yeteneklerini keşfeder ve her
özelliği çağırır. Örneği bir kez çalıştırmak için README dosyasını izleyin, ardından aşağıdaki senaryoları okurken JSON çıktısını
açık tutun. Keşif zaman aşımına uğrarsa örneğin sorun giderme
bölümüne başvurun ve hatayı araştırırken kavramları takip etmek için listelenen beklenen değerleri
kullanın.

Çalıştırılabilir tek bir dil, alan derslerinin karşılaştırılabilir olmasını sağlar. Diğer diller için, sürümlenmiş
şu kaynaklardaki çalışan uygulamaları inceleyin:
[C# örneği](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
ve [Java örneği](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Bunlar ayrı Modül 04 örnekleridir; Modül 07 senaryolarının C#/Java uygulamaları
değildir.

### Protokolde neler değişti

Şu [2026-07-28 değişiklik günlüğü](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
bu örnekler için önemli olan değişiklikleri açıklar. SDK protokol
mesajlarını işler; böylece uygulama kodu araçlarına ve verilerine odaklanabilir.

- Modern istekler kendi kendine yeterlidir;
  `initialize`/`notifications/initialized` el sıkışması veya protokol düzeyinde oturum gerektirmez.
- `server/discover` desteklenen sürümleri ve yetenekleri bildirir.
- Her istek, protokol sürümünü ve istemci yeteneklerini şurada taşır: `_meta`.
  Sonuçlar, türlerini belirtmek için `resultType` taşır. Önbelleğe alınabilir sonuçlarda
  `ttlMs` milisaniye cinsinden geçerlilik süresini verir ve `cacheScope` bir yanıtın
  herkese açık mı yoksa özel mi olduğunu belirtir.
- Eksik kaynaklar JSON-RPC `-32602`kullanır; desteklenmeyen revizyonlar ise şunu kullanır: `-32022`.
- Akışa uygun HTTP istekleri şunu gerektirir: `Mcp-Method` ve uygun durumlarda şunu da gerektirir: `Mcp-Name`.
  Bu örnek stdio kullanır ve **HTTP başlıklarını veya uzaktan yetkilendirmeyi test etmez**.
- Yeni uygulamalar, kullanımdan kaldırılmış Roots, Sampling veya Logging özelliklerini benimsememelidir.
  Model sağlayıcısı çağrılarını uygulamada, stdio tanılama mesajlarını ise stderr üzerinde tutun.

SDK, mesaj zarflarını işler. Tek başına Python `Client(mode="2026-07-28")` keşfin
kanıtı değildir: bu mod yerel bir keşif sonucunu önceden doldurur. Örnek,
alt sürece açıkça keşif isteği gönderir ve doğrulanmış yanıtı kullanır.
SDK eski istemcileri de destekleyebilir; bu, eski sürümleri reddetme örneği değildir.

## Üç örnek senaryo

Bunlar **kurgulanmış eğitim senaryolarıdır**, adı belirtilmiş veya belirtilmemiş
müşteriler hakkında raporlar değildir. Arkalarında ölçülmüş bir maliyet azalması, klinik iyileşme,
dağıtım hızında artış veya uyumluluk sertifikası yoktur.

### Senaryo 1: Kurumsal müşteri desteği

**Sorun:** Farklı destek ekipleri, farklı model sağlayıcılarını denerken tutarlı
yanıtlar ister. Paylaşılan bilgi bir modelin eğitim verilerine bağlı olmamalı veya
modele müşteri hesaplarını güncelleme izni vermemelidir.

**Uygulama tasarımı:** Onaylı destek makalelerini salt okunur bir aracın arkasına yerleştirin,
revizyonlarını görünür kılın ve yeniden kullanılabilir bir inceleme istemi sunun. Ana makine
modeli seçer ve önerilen yanıtı bir inceleyiciye sunar. Daha sonra ayrı bir
destek kaydı yazma aracı eklenirse bunun kendi yetkilendirme ve onay
politikasına ihtiyacı vardır; onay isteyen bir istem, kural uygulama mekanizması değildir.

**Deneyin:** İstemci çıktısında şunu bulun: `support`. İstemci şunu çağırır:
`lookup_support_article` şu argümanla: `topic="billing"`.
Sonuç şu makaleyi içerir: `KB-DEMO-001`, makalenin revizyonu, sabit yönlendirme bilgileri ve
`requires_human_review=true`. Şu `account_access` konu, parola veya erişim belirteci
istenmemesi konusunda uyarır. Bilinmeyen konular açık araç hataları üretir.

Şu `review_support_response` istemi, seçilen makaleyi ve revizyonunu içerir.
Bir istemin alınması, model çalıştırmaz veya müşteriye yanıt göndermez. Şu
`training://scenarios` kaynağı, sabit veri kümesini ve veri sınırını açıklar.

**Ders:** MCP, onaylı bağlama erişim arayüzünü standartlaştırır. Model yönlendirmesi,
kimlik bilgilerinin saklanması, önbellek yalıtımı, incelemenin zorunlu kılınması ve destek kaydı sistemi
izinleri uygulamanın sorumluluğunda kalır. Araç açıklamaları ipuçlarıdır;
erişim denetimleri değildir.

**Tasarım alıştırması:** Kiracı, makale revizyonu, yetkilendirme
bağlamı ve model yapılandırmasını içeren bir önbellek anahtarı önerin. Erişimin iptal edilmesinin
önbelleğe alınmış yanıtları nasıl geçersiz kıldığını açıklayın. Yalnızca iki
istek benzer göründüğü için müşteri metnini önbelleğe almayın.

**İyileşme iddia etmeden önce ölçün:** Her sağlayıcı için aynı sentetik soruları ve
inceleme değerlendirme ölçeğini kullanın. Yanıt doğruluğunu, kaynak atfını,
gecikmeyi, token sayılarını ve gerçek fiyat girdilerini ayrı ayrı kaydedin. Örnek hiçbir model
çağrısı yapmadığından model maliyeti veya yanıt kalitesi hakkında kanıt sunmaz.

### Senaryo 2: Sağlık hizmetlerinde referans ve insan incelemesi

**Sorun:** Bir klinik ekip, hasta verilerini açığa çıkarmadan veya referans erişimini
tanı koymayla karıştırmadan yapay zekâ tarafından üretilen özetleri inceleme provası yapmak istiyor.

**Uygulama tasarımı:** Sabit bir kurgusal vaka ve açık kaynak bilgileriyle başlayın.
Gerçek bir dağıtımda kimlik doğrulama, kayıt düzeyinde yetkilendirme,
gereken asgari erişim, saklama kuralları ve uygun şekilde korunan denetim
olayları gerekir. Bir sağlık kuruluşu, geçerli yasal,
klinik ve sözleşmesel gereksinimleri bağımsız olarak değerlendirmelidir; bir SDK ayarı HIPAA
uyumluluğunu belgelendiremez.

**Deneyin:** İstemci çıktısında şunu `healthcare` bulun. İstemci şunu çağırır:
`get_training_case` şu argümanla: `case_id="DEMO-001"` ve kurgusal bir
iş akışı ile üç inceleme adımı döndürür: fikstürü doğrulama, onaylı bir
kaynakla karşılaştırma ve yorumlama için yetkin bir klinik inceleme isteme.
Hiçbir semptom, öykü, hasta tanımlayıcısı veya rastgele sorgu kabul etmez.
Diğer vaka kimlikleri ve eksik zorunlu argümanlar hataya yol açar.

**Ders:** Elektronik sağlık kaydı
(EHR) bağlayıcısı eklemeden önce veri sınırını tanımlayın. Bu örnek bir eğitim referansı alır;
tanı koymaz, tedavi önermez, bir EHR ile entegre olmaz veya klinik
etkinliği göstermez.

**Tasarım alıştırması:** Ana makine, MCP
sunucusu ve EHR deposu arasındaki yetkilendirme sınırını çizin. İstekte bulunan sağlık uzmanının
erişiminin nerede doğrulanacağına **her istek için**. karar verin. Tanılama günlüklerine
hasta metni koymadan yararlı denetim olaylarını açıklayın.

**İyileşme iddia etmeden önce ölçün:** Klinisyenlerce onaylanmış sentetik
fikstürlerle kaynaklara sadakati ve atlanan bilgileri değerlendirin. Bu örnek
klinik güvenliği, gerçek dünya etkinliğini veya yasal uyumluluğu kanıtlamaz: hiçbir
klinik çalışma, gerçek dağıtım veya uyumluluk değerlendirmesi yapılmamıştır.

### Senaryo 3: Finansal risk hesaplaması

**Sorun:** Birden fazla departman, incelenmemiş model üretimi sayılar yerine açık
girdileri ve izlenebilir bir formülü olan, tekrarlanabilir bir hesaplamaya ihtiyaç duyar.

**Uygulama tasarımı:** Deterministik hesaplamaları uygulama kodunda tutun.
Sınırlandırılmış girdileri ve yapılandırılmış çıktıları MCP üzerinden sunun. Formülü
protokolden bağımsız olarak sürümlendirin ve inceleme için yeterli kaynak bilgisi saklayın.

**Deneyin:** İstemci çıktısında şunu `finance` bulun. İstemci şunu çağırır:
`estimate_demo_expected_loss` şu dize argümanlarıyla:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

Gösterim formülü, risk tutarının temerrüt olasılığıyla
ve ardından bir eksi geri kazanım oranıyla çarpılmasıdır. Beklenen kayıp `"12.00"` USD'dir.
Çıktı, girdi dizelerini, `formula_version="demo-el-v1"`,
`synthetic=true`ve bunun kalibre edilmiş bir risk
modeli veya finansal tavsiye olmadığını belirten bir sınırlama ifadesini içerir.

Tutarlar sıfırdan şu değere kadar olan ondalık dizelerdir: `999999999.99`; en fazla iki
ondalık basamak içerirler. Olasılıklar ve geri kazanım oranları sıfır ile bir arasındadır ve
en fazla dört ondalık basamak içerir. Bilimsel gösterim, sonlu olmayan değerler ve
aralık dışı girdiler reddedilir. `Decimal` aritmetiği, ikili
kayan nokta sapmasını önler; son tutar sente yarıya gelince yukarı yuvarlama yöntemiyle yuvarlanır.

**Ders:** Tekrarlanabilir bir formül; model kalibrasyonunu,
adaleti, düzenleyici onayı veya kredi verme ya da yatırım için uygunluğu kanıtlamaz.
Bunlar bağımsız kanıt ve yönetişim gerektirir.

**Tasarım alıştırması:** Sentetik fikstürler kullanarak ikinci bir formül sürümü ekleyin.
Açık sürüm seçimini ve yuvarlama sınırlarında regresyon vakalarını zorunlu kılın.
Bir denetçinin değişen formülü değişen girdilerden nasıl ayırt edeceğini açıklayın.

**İyileşme iddia etmeden önce ölçün:** Bilinen çıktıları, sınır durumlarını
ve reddetme davranışını kontrol edin. Testler aritmetiği ve taşıma davranışını doğrular;
risk tahminlerinin doğruluğunu, dolandırıcılık tespitini veya düzenleyici uyumluluğu doğrulamaz.

## Belgelenmiş harici projelerden öğrenin

Kaynaklar, [Microsoft MCP sunucuları kılavuzunu](microsoft-mcp-servers.md) kurulum sınırları ve
sunucu başına uyumluluk durumu için okuyun. Herkese açık bir depo
veya erişilebilir bir web sayfası, `2026-07-28` iletişim protokolü uyumluluğunu kanıtlamaz.

### Playwright MCP ile tarayıcı otomasyonu

Şu [Playwright MCP kaynağı](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
yapılandırılmış erişilebilirlik anlık görüntüleri kullanan tarayıcı araçlarını açıklar.
Bir erişilebilirlik anlık görüntüsü, sayfanın erişilebilir öğelerini ve
bunların ilişkilerini yapılandırılmış veriler olarak temsil eder.
Yayıncının uygulamasını kullanın; onu
uydurulmuş bir `createServer` API ile yeniden oluşturmayın.

Bir öğrenme deneyi için yalıtılmış bir tarayıcı profili ve geçici bir
yerel sayfa kullanın. Önce gezinme ve inceleme isteyin, ardından üretilen
testleri açık doğrulama koşullarıyla karşılaştırın. Sayfa içeriğini güvenilmeyen girdi olarak değerlendirin.
Tarayıcı erişimi kimlik bilgilerini açığa çıkarabilir ve yazma işlemleri yapabilir; MCP kendi başına
bir tarayıcıyı korumalı alana almaz veya her etkileşimi denetlenebilir kılmaz.

Playwright MCP'ye güvenmeden önce kullandığınız sürümün desteklediği protokol revizyonlarını ve
tarayıcı davranışını kontrol edin; üretkenlik üzerindeki etkileri
ayrıca ölçün.

### Azure MCP ve barındırma farklı konulardır

Şu [Azure MCP README dosyası](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
Azure hizmetlerine yönelik araçları ve ayrı uzaktan barındırma seçeneklerini açıklar.
Azure MCP Server, herhangi bir MCP
uygulaması için yönetilen barındırmayla eş anlamlı değildir. Dağıtım yapmayı seçerseniz belgelenmiş dağıtım şablonlarını kullanın;
bu derste çalıştırılabilir bir `mcp.microsoft.com/v1` özel kaynağı yoktur.

Bir deney için, hesap bağlamadan önce salt okunur bir işlem ve bunun gerektirdiği
en az ayrıcalıklı rolü belirleyin. Yalnızca kataloğu incelemek için
yazma işlemlerini etkinleştirmeyin.

Kendi ortamınız için Azure hizmet erişimini, dağıtımı, kimlik yapılandırmasını, bulut
izin sınırlarını ve protokol revizyonlarını kontrol edin.

### NLWeb ve Foundry

Şu [NLWeb README dosyası](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
yapılandırılmış web içeriği kullanan konuşmaya dayalı web sitesi arayüzlerini ve
MCP'ye yönelik bir `ask` yeteneğini açıklar. Her dağıtım için genel bir güvence değil,
kavram kanıtı uygulamaları sunar.

Şu [eski deneysel Foundry deposu](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
artık kullanıcıları uzak bir Foundry MCP Server önizlemesine yönlendiriyor. Eski deneysel başlatma talimatlarını
güncel hizmete aitmiş gibi izlemeyin.

Belirli bir dağıtım için protokol desteğini ve üretime hazır olma durumunu kontrol edin;
projelerden herhangi birinin ölçülmüş müşteri sonuçları olduğunu varsaymayın.

## Uygulamalı projeler

Bunlar ek görevlerdir; tamamlanmış veya test edilmiş ek örnekler değildir.
Sentetik fikstürler ve sahte sağlayıcılarla yerel olarak başlayın.

### Proje 1: Çok sağlayıcılı yönlendirme oluşturma

**Amaç:** Üç model bağdaştırıcısını karşılaştırırken tek bir MCP arayüzünü koruyun.

Ana bilgisayar tarafında, sağlayıcı ve model kimliklerini açıkça belirten bir yönlendirme politikası uygulayın.
Önce deterministik üç yerel taslakla başlayın, ardından kullanılamayan sağlayıcıları,
zaman aşımlarını ve farklı yanıt biçimlerini test edin. Sağlayıcı kimlik bilgilerini
istemlerden ve kaynak denetiminden ayrı tutun. Kirlenme kurallarını belirttikten sonra
kiracı farkındalığı olan bir önbellek ekleyin. Hassas istek gövdelerini
kaydetmeden yönlendirme kararlarını, gecikmeyi ve hataları raporlayın.

**Kabul kanıtı:** Aynı test veri kümesini her bağdaştırıcıdan çalıştırın;
her isteği hangi sağlayıcının işlediğini gösterin, zaman aşımının aktarımını test edin ve
bir önbellek girdisinin kiracı veya yetkilendirme sınırlarını aşamadığını kanıtlayın. Bir gösterge paneli
ancak uydurma tasarrufları değil, bu ölçümleri yansıtıyorsa işe yarar.

### Proje 2: Onaylanmış istem sürümlerini yönetin

**Amaç:** Tutarlı bir API aracılığıyla istemleri sürümleyin, inceleyin ve alın.

Destek senaryosunu sürümlenmiş bir istem deposuyla genişletin. Taslak ve
onaylanmış sürümleri ayırın, onayı uygulama kodunda zorunlu kılın ve okumaları
ve değişiklikleri birbirinden bağımsız olarak yetkilendirin. Değerlendirme kayıtlarına istem sürümünü ekleyin.
Modern MCP'de araç kataloğunu bir bağlantının önceki
isteklerine bağlı hâle getirmeyin; korunan verilere erişimi yürütme sırasında zorunlu kılın.

**Kabul kanıtı:** Yetkisiz bir değişikliğin başarısız olduğunu, onaylanmamış bir
sürümün onaylanmış olarak sunulamayacağını ve bir değerlendirmenin belirtilen
bir sürüme göre yeniden üretilebildiğini gösterin. Yalnızca yerel bir test deposu kullanın.

### Proje 3: İncelemeyle içerik oluşturun

**Amaç:** İnceleme, geri bildirim ve kaynak bilgisi içeren bir içerik oluşturma iş akışı kurun.

Yerel bir model taslağı için bağlam hazırlamak üzere destek aracını ve istemi kullanın.
Alınan içeriği güvenilir talimatlardan ayrı tutun. Her taslakla birlikte kaynak
revizyonunu, model yapılandırmasını ve inceleyen kişinin kararını kaydedin.
Yayımlamayı ayrı ve açıkça yetkilendirilmiş bir işlem hâline getirin; bu alıştırma için gerçek
e-posta, destek talebi veya sosyal medya yazma işlemleri eklemeyin.

**Kabul kanıtı:** Taslak oluşturmayı, reddedilen ve onaylanan
inceleme yollarını ve yanıltıcı, gömülü talimatlar içeren bir girdiyi gösterin.
Yalnızca çıktı akıcılığını değil, sabit makalelerle olgusal tutarlılığı ölçün.

## Gelecekteki yönelimler ve araştırmalar

Bunları uygulanmış protokol güvenceleri olarak değil, araştırılacak sorular olarak ele alın:

- Yetkilendirme ile önbellek güncelliği kuruluşlar arasında nasıl etkileşmelidir?
- Hangi çok modlu iş akışları araç girdisi yerine MCP kaynaklarından yararlanır?
- Bir ana bilgisayar, yükseltilmiş bir sunucuyu etkinleştirmeden önce şema, izin ve sürüm değişikliklerini nasıl karşılaştırabilir
  ?
- Bir kayıt defteri, yayıncının açıklamasının ötesinde hangi kanıtları istemelidir?
- Bir uç dağıtım, kaynak sınırlarını yanıt gecikmesiyle nasıl dengelemelidir?

Önerileri şu belgelerle karşılaştırın:
[mevcut belirtim](https://modelcontextprotocol.io/specification/2026-07-28/)
ve [uzantılar](https://modelcontextprotocol.io/extensions/overview).
Önerilen bir uyumluluk uzantısını veya sertifikasyon sürecini
zaten var olan bir özellikmiş gibi tanımlamayın.

## Anlayışınızı sınayın

1. İstemci çıktısında, sağlık hizmetleri senaryosunun
   sentetik olduğunu hangi alan gösteriyor? Bu sonuç klinik etkililiği neden kanıtlamaz?
2. Şunu doğrulayın: `finance.expected_loss_usd` değeri `"12.00"`. Hesaplayın ve
   1,000 × 0.02 × (1 − 0.40) sonuçla karşılaştırın.
3. Bir istem insan onayı istiyorsa uygulama, bir yanıtı yayımlamadan
   önce başka ne yapmalıdır?

**Kontrol edin::** Sağlık hizmetleri nesnesinin `synthetic` alanı `true`; kurgusal bir
test verisi klinik çalışma değildir. Hesaplama 12 USD'dir. Uygulama
incelemeyi ve yetkilendirmeyi kendisi zorunlu kılmalıdır: yalnızca istem metni
yazma işlemini engellemez.

## Ek alıştırmalar

1. Bir senaryonun MCP arayüzünü koruyarak uygulama politikasını değiştirin.
   Hangi testlerin değişmesi, hangilerinin değişmeden kalması gerektiğini belirleyin.
2. Uygulamalı projelerden biri için veri
   sınırlarını, hata davranışını ve çalıştırılabilir kabul ölçütlerini içeren bir teknik belirtim yazın.
3. Eşlik eden kılavuzdan harici bir sunucu seçin. Tam sürümünü,
   ana bilgisayar sürümünü, aktarım yöntemini, keşif yanıtını ve salt okunur bir araç sonucunu kaydedin.
   Çalıştıramadığınız adımları kaydedin ve nedenini açıklayın.
4. Başka bir sektörde bir deney önerin. Örnek niteliğindeki hedefleri
   ölçülen sonuçlardan ayırın ve hipotezinizi neyin çürüteceğini belirtin.

## Ek kaynaklar

- [Resmî Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [2026-07-28 yaşam döngüsü](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [2026-07-28 yetkilendirme](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Microsoft'un MCP proje dizini](https://github.com/microsoft/mcp)

## Özet ve sonraki adımlar

Örnek, sentetik referansları ve deterministik
aritmetiği kullanıma sunmak için MCP'yi kullanır. İzinler, inceleme ve tüm model
çağrıları yine uygulamanın sorumluluğundadır. Harici sunucuların kaynak açıklamaları uyumluluğu
veya güvenliği kanıtlamaz.

İsteğe bağlı olarak [Microsoft sunucu kılavuzunu](microsoft-mcp-servers.md)inceleyebilir veya
yönlendirmeli yolculuğa devam ederek [Modül 10: MCP iş akışları oluşturma](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->