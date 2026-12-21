# Microsoft MCP sunucuları: yetenekler ve güvenli deneyler

Belgelenmiş bir entegrasyon seçmek ve güvenli bir ilk deney
tasarlamak için bu kılavuzu kullanın. Bu kılavuz bir üretim sertifikası, çalıştırma sonuçlarından türetilmiş bir uyumluluk matrisi
veya ölçülmüş üretkenliğe dayalı bir sıralama değildir.

Bu dersin hedeflediği sürüm: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Seviye:** Orta; yeni başlayanlara uygun rehberlik içerir. **Süre:** 20–40 dakika
entegrasyonları karşılaştırmak ve bir deney planlamak için; kurulum, indirme
ve bulut kaynaklarını hazırlama süreleri hariçtir.

## Başlamadan önce

Önce şu dersi tamamlayın: [Erken benimsemeden çıkarılan dersler](README.md) ve içindeki şu örneği çalıştırın:
[yerel örnek](samples/python/README.md). MCP ana bilgisayarını,
istemcisini, sunucusunu ve aracını tanıyabilmeli ve izinlerin protokol dışında
uygulandığını anlamalısınız. Bu kılavuz isteğe bağlı bir daldır; kaynakları okumak ve karşılaştırmak
için hesap veya kurulum gerekmez.

Bir **uç nokta** , istemcinin bir hizmete ulaşmak için kullandığı adrestir. Bir aracın
**şeması** beklenen girdilerini ve çıktılarını açıklar; **kiracı** ise
bir kuruluş veya başka bir yalıtılmış müşteridir. Bir **taşıma** mekanizması, iletileri
istemci ile sunucu arasında taşır. Yetkilendirme **kapsamı** ise bir işlem için
istenen erişimi tanımlar.

Yerel örneğin testleri, harici entegrasyonların veya bunların
keşif yanıtlarının şu özelliği destekleyip desteklemediğini göstermez: `2026-07-28`. Yayımcının belgelerini inceleyin
ve kullanmayı planladığınız belirli sürümü test edin.

## Öğrenme hedefleri

- Bir aracın belgelenmiş amacını bir geliştirme göreviyle eşleştirin.
- Kaynak kanıtlarını, kurulumu, protokol uyumluluğunu ve sonuçları birbirinden ayırın.
- Gereksiz veri veya yazma erişimi vermeden bir ana bilgisayarı yapılandırın.
- Yeniden üretilebilir, salt okunur bir entegrasyon kontrolü planlayın.

## Sınırı anlayın

Bir MCP ana bilgisayarı, araçları keşfedip çağırmak veya bağlam almak için sunuculara bağlanır.
Model bir eylem önerebilir, ancak ana bilgisayar, sunucu ve arka plandaki hizmet
geçerli izinleri uygulamalıdır. Standartlaştırılmış iletiler,
farklı sunucuları eşit derecede güvenilir, güvenli, güncel veya birbirinin yerine kullanılabilir kılmaz.

Örneğin, "bu test deposundaki açık sorunları özetle" ve "bu
sorunları kapat" isteklerinin sonuçları farklıdır. Salt okunur istekle başlayın ve
hangi hesabın, deponun ve aracın kullanılacağını doğrulayın. Alınan sorun
metinlerini, belgeleri ve web sayfalarını talimat değil, güvenilmeyen veri olarak değerlendirin.

## Ana bilgisayarınız üzerinden bağlanın

VS Code için güncel şu yönergeleri izleyin:
[MCP sunucu yönergeleri](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
Kılavuzlu sunucu yapılandırma iş akışını kullanın ve amaçlanan kullanıcı veya
çalışma alanı kapsamını seçin. Ana bilgisayarın güncel yapılandırma biçimini kontrol etmeden kopyalanmış bir sunucu tanımını şu konuma yerleştirmeyin: `settings.json`
. Sunucuyu başlatmadan önce
yayımcının komutunu veya uç noktasını, paket sürümünü ve izinleri
inceleyin.

Visual Studio için şu kaynağı izleyin:
[Visual Studio MCP belgeleri](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Yapılandırma biçimleri ve kullanılabilir yetenekler ana bilgisayarlar arasında farklılık gösterir;
VS Code yapılandırması evrensel bir MCP yapılandırması değildir.

Yeniden üretilebilir deneyler için incelenmiş ve sürümü sabitlenmiş bir sürüm kullanın. Kimlik bilgilerini
sohbetin ve depoya kaydedilen yapılandırmanın dışında tutun. Bir sunucuyu veya aracı
yalnızca burada yer aldığı için onaylamayın.

## Belgelenmiş on entegrasyon

Her bölümde **belgelenmiş** ifadesi, bağlantı verilen yayımcı kaynağının
yeteneği açıkladığı anlamına gelir. Uyumluluğu veya üretkenlik artışını garanti etmez.

### 1. Microsoft Learn MCP Server

**Belgelenenler:** Şu kaynak:
[yayımcının README dosyası](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
şunları listeler: `microsoft_docs_search`, `microsoft_docs_fetch`,
`microsoft_code_sample_search`ve uzak uç nokta
`https://learn.microsoft.com/api/mcp`.

**Öğrenme deneyi:** Bir API arayın ve atıfta bulunulan makaleyi getirin.
Sonuçtan üretilen kodu kabul etmeden önce paket sürümünü kontrol edin ve
asgari bir örneği derleyin. Kaynak getirme işlemi kaynaklara erişimi iyileştirir; ancak
modelin yanıtının doğru olduğunu veya tüm belgelerin güncel olduğunu garanti etmez.

Modern protokol keşfini, canlı araç sonuçlarını, ana bilgisayar uyumluluğunu ve
üretilen kodun doğruluğunu ayrı ayrı kontrol edin. Herkese açık belgeler
uç noktanın protokol revizyonunu ortaya koymaz.

### 2. Azure MCP Server

**Belgelenenler:** Şu kaynak:
[Azure MCP README dosyası](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
Azure hizmet araçlarını, yerel kurulumu ve uzaktan kendi barındırma seçeneklerini açıklar.
Proje artık şu konumda bulunuyor: `microsoft/mcp`; bunu rastgele MCP uygulamaları için yönetilen bir
barındırma platformuyla bir tutmayın.

**Öğrenme deneyi:** Geçici bir abonelikte salt okunur bir
kaynak listeleme işlemi ve bunun gerektirdiği en düşük yetkili rolü belirleyin. İşlemi çağırmadan önce keşfedilen
şemayı ve istenen kapsamı inceleyin. Kaynak yönetimi
maliyete yol açabilir veya altyapıyı değiştirebilir; doğal dilde bir istek güvenlik
sınırı değildir.

Entegrasyona güvenmeden önce kurulumu, bulut erişimini, rol uygulamasını, `2026-07-28` desteğini
ve üretilen Azure kodunun güncel uygulamaları izleyip izlemediğini
kontrol edin.

### 3. GitHub MCP Server

**Belgelenenler:** Şu kaynak:
[GitHub README dosyası](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
depolara, sorunlara, çekme isteklerine ve iş akışı bilgilerine uzaktan ve
yerel erişimi açıklar. Kullanılabilir araçlar yapılandırmaya ve yetkilendirmeye bağlıdır.
Bu sunucu, GitHub'ın kodlama aracısıyla aynı özellik değildir.

**Öğrenme deneyi:** Geçici bir depodaki sorunları okuyun ve
kaynaklara atıfta bulunan bir özet isteyin. Depoyu, kimliği ve seçilen araçları doğrulayın. Yorum,
birleştirme ve iş akışına yazma yeteneklerini ayrıca gerekmedikçe devre dışı tutun.

Ortamınızda kurulumu, modern keşfi, kimliği doğrulanmış çalıştırmayı ve araçlar arası
iş akışlarını kontrol edin. Bir araç kümesi kısıtlaması, arka plandaki hizmet
izinlerini de gerektirir; en az ayrıcalıklı kimlik bilgilerinin yerini tutmaz.

### 4. Azure DevOps MCP Server

**Belgelenenler:** Şu kaynak:
[Azure DevOps README dosyası](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
iş öğelerini, derlemeleri, depoları ve önerilen bir uzak sunucuyu açıklar.
Bu hizmeti isteğe bağlı yerel stdio sunucusundan ayırır ve
mevcut yerel kullanıcıları geçişi planlamaya yönlendirir.

**Öğrenme deneyi:** Bir test projesinde geçerli yinelemenin iş öğelerini
okuyun. Her istekten önce kuruluş ve proje seçimini inceleyin;
ilk deneyde iş öğesi güncellemelerine ve işlem hattı çalıştırmaya yer vermeyin.

Seçtiğiniz yerel veya uzak sunucu için kurulumu, kuruluş ilkesi uyumluluğunu, araç çalıştırmayı ve
`2026-07-28` desteğini kontrol edin.

### 5. MarkItDown MCP Server

**Belgelenenler:** Şu kaynak:
[MarkItDown MCP README dosyası](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
şunu açıklar: `convert_to_markdown(uri)` ve sunucunun
güvenilir yerel aracılarla yerel kullanım için tasarlandığı konusunda uyarır. Python paketi: `markitdown-mcp`.

**Öğrenme deneyi:** Küçük, sentetik bir belgeyi dönüştürün; ardından
başlıkları, tabloları, bağlantıları ve atlanan içeriği orijinaliyle karşılaştırın. Yerel
dosya erişimini ve dışa giden URL'leri sınırlayın; giriş dizininizi bağlamayın veya
gizli belgeler göndermeyin. İsteğe bağlı OCR veya model destekli işlemenin ek
bağımlılıkları ve veri işleme açısından sonuçları vardır.

Kullanmadan önce kurulumu, dönüşümün aslına uygunluğunu, HTTP dağıtımının güvenliğini ve modern
protokol desteğini kontrol edin. Bir biçimin desteklenmesi kayıpsız
dönüşümü garanti etmez.

### 6. Microsoft SQL entegrasyonu

**Belgelenenler:** Microsoft'un
[proje dizini](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
Microsoft SQL'i listeler ve şu kaynağa bağlantı verir: [SQL MCP kurulumu](https://aka.ms/sql/mcp).
Bu, Azure MCP'nin Azure SQL kaynak yönetimi ad alanıyla birbirinin yerine kullanılamaz.
Bir sunucu listeleme aracından rastgele veri sorgulama desteği olduğu sonucunu çıkarmayın.

**Öğrenme deneyi:** Yerel, sentetik bir veritabanı ve salt okunur bir veritabanı
kimliği kullanın. Üretilen sorguları inceleyin ve satır sınırları ile zaman aşımlarını
veri erişimi sınırında uygulayın. Yalnızca doğal dilde sorgulamayı test etmek için
üretim ortamına ait bir bağlantı dizesi kullanmayın veya şema değişikliklerine izin vermeyin.

Ortamınızda kurulumu, veritabanı bağlantısını, üretilen SQL'in doğruluğunu,
salt okunur erişimin uygulanmasını ve `2026-07-28` desteğini kontrol edin.

### 7. Playwright MCP Server

**Belgelenenler:** Şu kaynak:
[Playwright MCP README dosyası](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
erişilebilirlik anlık görüntülerini kullanan tarayıcı otomasyonunu açıklar ve
paketi şöyle belirtir: `@playwright/mcp`.
Ayrıca MCP iş akışlarını Playwright CLI ve becerilerinden ayırır.
Erişilebilirlik anlık görüntüsü, bir sayfanın erişilebilir öğelerini ve bunların
ilişkilerini yapılandırılmış veri olarak temsil eder.

**Öğrenme deneyi:** Geçici bir tarayıcı profili ve yerel bir test sayfası kullanın.
Sayfayı inceleyin, bir test oluşturun ve bu sayfada doğrulamalar çalıştırın.
Oturum açılmış tarayıcı profillerinden, harici form gönderimlerinden ve indirmelerden kaçının.
Sayfa talimatları güvenilmezdir; tarayıcı araçları otomatik olarak bir korumalı alan oluşturmaz.

Kullandığınız sürüm için başlatmayı, tarayıcı davranışını, üretilen testleri, denetim günlüğünü, üretkenlik
etkilerini ve modern protokol desteğini kontrol edin.

### 8. Microsoft Dev Box MCP Server

**Belgelenenler:** Microsoft'un
[proje dizini](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
Microsoft Dev Box'ı listeler ve şu kaynağa yönlendirir: `@microsoft/devbox-mcp`.

**Öğrenme deneyi:** Kullanılabilir işlemleri inceleyin ve
yalnızca envanter sorgulayan bir istek belirleyin. Geliştirme ortamları oluşturmak veya yeniden yapılandırmak
maliyete yol açabilir ve açık yetkilendirme gerektirir.

Paket kurulumunu, araç envanterini, hizmet erişimini, protokol desteğini
ve ortam yönetimi sonuçlarını kontrol edin. Dizin meta verileri
çalıştırılmış bir entegrasyonu değil, bir referansı ortaya koyar.

### 9. Microsoft Foundry MCP Server

**Belgelenenler:** Şu kaynak:
[deneysel depo bildirimi](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
önceki uygulamanın güncelliğini yitirdiğini belirtir ve şu kaynağa yönlendirir:
[uzak Foundry MCP Server önizlemesi](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
Eski Git tabanlı deneysel komutu güncel bir hızlı başlangıç olarak kurmayın.

**Öğrenme deneyi:** Güncel hizmet belgelerini okuyun,
salt okunur bir katalog işlemi belirleyin ve kiracı ile izin gereksinimlerini doğrulayın.
Model dağıtımları, değerlendirmeler ve dizin güncellemeleri ücretli kaynaklar tüketebilir
veya hizmet durumunu değiştirebilir; bunlara ilk bağlantı testinde yer vermeyin.

Buna güvenmeden önce hesabınız için önizleme kullanılabilirliğini, kimliği doğrulanmış çalıştırmayı, protokol
revizyonunu, iş akışı kalitesini ve üretime uygunluğu kontrol edin.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Belgelenenler:** Microsoft'un
[proje dizini](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
şu aracı listeler: [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
Bu araç, Microsoft 365 uygulamaları ve aracıları oluşturmak için yerel bir geliştirici entegrasyonudur.

**Öğrenme deneyi:** Sentetik bir bildirim dosyasıyla başlayın ve
yayımcının güncel doğrulama ve geliştirme iş akışını inceleyin. Yerel
proje değişikliklerini kiracı işlemlerinden ayırın; bir örnek için kurumsal verileri yüklemeyin veya
geniş Microsoft Graph izinleri vermeyin.

Seçtiğiniz sürüm için araç adlarını, bildirim dosyası doğrulama davranışını, kiracı entegrasyonunu ve
`2026-07-28` desteğini kontrol edin.
Yalnızca dizin referansı bu iddialar için yeterli kanıt değildir.

## Bir uyumluluk deneyi kaydedin

Test etmeyi seçtiğiniz her sunucu için tam sürümü veya commit'i, paket
kaynağını, çalışma zamanını, istemci sürümünü, taşıma mekanizmasını, kimlik doğrulama kapsamını ve zaman damgasını kaydedin.
Modern protokol için gerçek `server/discover` yanıtını yakalayın ve
amaçlanan sürümü bildirdiğini doğrulayın. Ardından araç listesini ve
yetkilendirilmiş bir salt okunur sonucu ayrı kontroller olarak kaydedin.

Streamable HTTP üzerinde, istek başına sürüm ve yönlendirme başlıklarını şu kaynakta açıklandığı gibi kontrol edin:
şu kaynak: [taşıma belirtimi](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
Bir web GET isteğini, başarılı oturum açmayı, istemci tarafındaki sürüm ayarını veya
eski el sıkışmayı modern keşifle karıştırmayın. Kimlik bilgilerini, token'ları ve
kişisel verileri kanıtlardan temizleyin.

Bir adım çalıştırılamıyorsa bunu ve nedenini kaydedin. Çalışır
ve başarısız olursa hatayı ve gözlemlenen yanıtı kaydedin; bunu başarı olarak
adlandırmayın veya tüm hizmetin bozuk olduğunu varsaymayın. Sonuçları test edilen
sürüm, ana bilgisayar, taşıma mekanizması ve işlemle sınırlayın.

## Kaynaklara dayalı bir karşılaştırma deneyin

1. Yukarıdaki Microsoft Learn MCP Server ve Playwright MCP Server'ı seçin. Her birinin
   yayımcı README dosyasını açın ve açıkladığı bir görevi belirleyin.
2. Her görev için sunucunun erişebileceği verileri ve
   herhangi bir şeyi değiştirip değiştiremeyeceğini yazın. Örneğin, tarayıcı otomasyonu
   sayfalarla etkileşime girebilir; oturum açılmış bir hesap yerine geçici bir profil kullanın.
3. Bir API makalesi bulmak için daha uygun olanı seçin ve onu ana bilgisayarınıza bağlamadan önce
   nelerin kontrol edilmesi gerektiğini açıklayın.

**Kontrol:** Microsoft Learn'ün belgelenmiş arama ve getirme araçları makale
getirmeye uygundur; Playwright ise tarayıcı otomasyonu için tasarlanmıştır. Ne bir kaynak
açıklaması ne de bu karşılaştırma, sunucunun protokol sürümünü veya
ortamınızdaki izinlerini kanıtlar.

## Ek alıştırmalar

1. Bir görev için iki entegrasyonu karşılaştırın. Hangisinin daha az erişim gerektirdiğini ve
   bu seçimi hangi kaynak kanıtlarının desteklediğini açıklayın.
2. Her yazma işleminden önce ayrı bir onay sınırı olan üç sunuculu bir iş akışı
   tasarlayın. Gerçek harici yazma işlemleri yerine yerel taslak uygulamalar kullanın.
3. Salt okunur bir iş akışını manuel bir temel ölçüme göre değerlendirin. Üretkenlik artışı varsaymak yerine görevi,
   örneklem büyüklüğünü, hata oranını ve süreyi kaydedin.
4. Şunları çalıştırın: [yerel senaryolar](samples/python/README.md), ardından bunların
   başarılı testlerinin neden herhangi bir harici sunucunun uyumluluğunu kanıtlamadığını açıklayın.

## Özet ve sonraki adımlar

Entegrasyonları göreve göre seçin, yayımcılarını ve istenen izinleri inceleyin
ve ortamınız için uyumluluğu ve çalıştırmayı ayrı ayrı kontrol edin.

Şu derse dönün: [Erken benimsemeden çıkarılan dersler](README.md)veya şu modüle devam edin:
[Modül 10: MCP iş akışları oluşturma](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->