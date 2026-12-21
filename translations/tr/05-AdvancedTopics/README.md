# İleri MCP konuları

Bu ders şu sürümü hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python örneklerinde **3.13.17** ve resmi `mcp` SDK **2.3.0**.
OAuth örneğinde Java **25.0.5.1+2**, Spring AI **2.1.0**, ve MCP Java
SDK **2.2.0**. Tüm sağlayıcı sürümleri için [çalıştırılabilir örneklere](./samples/README.md) bakın
ve [Maven ile Spring Boot sürümleri için](./mcp-oauth2-demo/README.md) OAuth kurulumuna bakın.

[![İleri MCP: Güvenli, Ölçeklenebilir ve Çok Modlu Yapay Zekâ Aracıları](../../../translated_images/tr/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Ders videosunu izlemek için görseli seçin.

Model Context Protocol'de çok modlu entegrasyonu, ölçeklenebilirliği, güvenliği ve kurumsal
entegrasyonu (MCP) uygulamalarında keşfedin.

## Bu modülün yeri

Modül numaraları, her dersi okuma sırasını göstermez. Rehberli yolculukta iki noktada bu
dizine dönün:

1. **Aşama 3: yetkilendirme.** Önce [02. Modül'deki güvenlik konusunu](../02-Security/README.md)
   ve [basit kimlik doğrulamayı](../03-GettingStarted/11-simple-auth/README.md).
   tamamlayın. Ardından [OAuth](./mcp-oauth2-demo/README.md) ve
   [Microsoft Entra ID](./mcp-security-entra/README.md)derslerini bu sırayla izleyin. Sonra
   test ve [dağıtım](../03-GettingStarted/08-testing/README.md) konularına dönün.
2. **Aşama 5: ileri konular.** 09. Modül'ü [tamamladıktan](../09-CaseStudy/README.md),
   sonra buraya dönün ve hedeflerinize yönelik diğer dersleri seçin. Şununla başlayın:
   [entegrasyon](./mcp-integration/README.md)ya da tablodan bir konu seçin.

OAuth ve Entra dersleri orta düzeydedir; diğer dersler ileri düzeydedir.
Ders başına tahmini **60–120 dakika**, kurulum, indirmeler
ve bulut kaynaklarının hazırlanması hariç. Dizin gezinme amaçlıdır, süreli bir ders değildir.

## Genel bakış

Protokol davranışını öğrenmek için yerel örnekleri kullanın, ardından dağıtımdan önce kimlik,
hizmet kullanılabilirliği ve kapasiteyi ayrı ayrı değerlendirin.

Çalıştırılabilir derslerde başlatma el sıkışması veya protokol oturumu olmadan modern keşif ve istek başına meta veriler kullanılır.
Kullanımdan kaldırılan Roots ve Sampling örneklerinin yerini açık bağlam ve doğrudan sağlayıcı çağrıları almıştır.
Görevler isteğe bağlı bir uzantıdır; deneysel bir temel özellik değildir.
Birden fazla gidiş dönüş içeren istek
(MRTR) (sunucunun ek girdi istemesini) ve
istemcinin yanıtla işlemi yeniden denemesini sağlar.

## Öğrenme hedefleri

Bu dersin sonunda şunları yapabileceksiniz:

- MCP çerçevelerinde çok modlu özellikler uygulamak
- Yoğun talep senaryolarına yönelik ölçeklenebilir MCP mimarileri tasarlamak
- MCP'nin güvenlik ilkeleriyle uyumlu en iyi güvenlik uygulamalarını hayata geçirmek
- MCP'yi kurumsal yapay zekâ sistemleri ve çerçeveleriyle entegre etmek
- Üretim ortamlarında performansı ve güvenilirliği iyileştirmek

## Dersler ve örnek projeler

| Bağlantı | Başlık | Açıklama |
| ------ | ------- | ------------- |
| [5.1 Azure ile entegrasyon](./mcp-integration/README.md) | Azure ile entegrasyon | MCP Sunucunuzu Azure'da nasıl entegre edeceğinizi öğrenin |
| [5.2 Çok modlu örnek](./mcp-multi-modality/README.md) | MCP çok modlu örnekleri | Ses, görsel ve çok modlu yanıt örnekleri |
| [5.3 MCP OAuth2 örneği](./mcp-oauth2-demo/README.md) | OAuth2 demosu | Yerel, kaynağa bağlı yetkilendirme ve gerçek MCP araçları; Azure dağıtımı ayrı yapılandırma ve doğrulama gerektirir. |
| [5.4 Açık bağlam](./mcp-root-contexts/README.md) | Açık bağlam | Bağlamı bağımsız değişkenler, kaynak URI'leri ve yetkili sunucu tarafından oluşturulan tanıtıcılar aracılığıyla aktarın |
| [5.5 Yönlendirme](./mcp-routing/README.md) | Yönlendirme | Farklı yönlendirme türlerini öğrenin |
| [5.6 Bir modeli doğrudan çağırma](./mcp-sampling/README.md) | Bir modeli doğrudan çağırma | Kullanımdan kaldırılan Sampling yerine sınırlandırılmış, açıkça yapılandırılmış sağlayıcı çağrıları kullanın |
| [5.7 Ölçeklendirme](./mcp-scaling/README.md) | Ölçeklendirme | Ölçeklendirme hakkında bilgi edinin |
| [5.8 Güvenlik](./mcp-security/README.md) | Güvenlik | MCP Sunucunuzu güvenli hale getirin |
| [5.9 Web araması örneği](./web-search-mcp/README.md) | Web araması MCP'si | Gerçek zamanlı web, haber ve ürün araması ile soru-cevap için SerpAPI ile entegre edilmiş Python MCP sunucusu ve istemcisi. Çok araçlı orkestrasyonu, harici API entegrasyonunu ve sağlam hata işlemeyi gösterir. |
| [5.10 Gerçek zamanlı akış](./mcp-realtimestreaming/README.md) | Akış | İşletmelerin ve uygulamaların zamanında karar verebilmek için bilgilere anında erişmesi gereken günümüzün veri odaklı dünyasında, gerçek zamanlı veri akışı vazgeçilmez hale gelmiştir. |
| [5.11 Gerçek zamanlı web araması](./mcp-realtimesearch/README.md) | Web araması | MCP'nin yapay zekâ modelleri, arama motorları ve uygulamalar arasında bağlam yönetimi için standartlaştırılmış bir yaklaşım sağlayarak gerçek zamanlı web aramasını nasıl dönüştürdüğü. |
| [5.12 Model Context Protocol Sunucuları için Entra ID Kimlik Doğrulaması](./mcp-security-entra/README.md) | Entra ID kimlik doğrulaması | Microsoft Entra ID, bulut tabanlı sağlam bir kimlik ve erişim yönetimi çözümü sunarak MCP sunucunuzla yalnızca yetkili kullanıcıların ve uygulamaların etkileşime girmesini sağlamaya yardımcı olur. |
| [5.13 Microsoft Foundry Aracı Entegrasyonu](./mcp-foundry-agent-integration/README.md) | Microsoft Foundry entegrasyonu | Model Context Protocol sunucularını Microsoft Foundry aracılarıyla entegre ederek standartlaştırılmış harici veri kaynağı bağlantılarıyla güçlü araç orkestrasyonu ve kurumsal yapay zekâ özellikleri sağlamayı öğrenin. |
| [5.14 Bağlam Mühendisliği](./mcp-contextengineering/README.md) | Bağlam Mühendisliği | Bağlam optimizasyonu, dinamik bağlam yönetimi ve MCP çerçevelerinde etkili istem mühendisliği stratejileri dahil olmak üzere, MCP sunucularına yönelik bağlam mühendisliği tekniklerinin gelecekteki fırsatları. |
| [5.15 MCP Özel Aktarımı](./mcp-transport/README.md) | Özel aktarım | Özel MCP iletişim senaryoları için özel aktarım mekanizmalarının nasıl uygulanacağını öğrenin. |
| [5.16 Protokol Özelliklerine Derinlemesine Bakış](./mcp-protocol-features/README.md) | Protokol özellikleri | İlerleme bildirimleri, istek iptali, kaynak şablonları ve hata işleme kalıpları dahil olmak üzere gelişmiş protokol özelliklerinde uzmanlaşın. |
| [5.17 Çekişmeli Çoklu Aracı Akıl Yürütme](./mcp-adversarial-agents/README.md) | Çekişmeli aracılar | Halüsinasyonları yakalamak, uç durumları ortaya çıkarmak ve yapılandırılmış tartışmalar yoluyla daha iyi kalibre edilmiş çıktılar üretmek için karşıt görüşleri savunan iki aracıyı tek bir MCP araç kümesini paylaşacak şekilde kullanın. |
| [5.18 Foundry Toolbox ile Barındırılan Aracı](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **İsteğe bağlı – bulut gerekir.** Araçlarını Microsoft Foundry toolbox'ından alan, onay gerektiren araçları kullanmadan önce kullanıcıya soran, toolbox sürümlerini sabitleyen ve araç aramasını kullanan, Python veya .NET ile barındırılan bir aracı oluşturun. Azure (ücretli kaynakları gerekir). |
| [5.19 Beta uzantıları](./mcp-beta-extensions/README.md) | Uzantılar | **Seçmeli.** Skills, Server Cards ve Events'i yaşam döngüsü aşaması ve tarihe göre karşılaştırın, ardından yerel bir yoklama kipinde Events fikstürünü çalıştırın. Bunların hiçbiri zorunlu temel özellik değildir. |
| [5.20 Tasks uzantısı: söz değil, görev döndürün](./mcp-tasks/README.md) | Uzantılar | Beta Tasks uzantısında anlaşın, uzun süren bir araç çağrısı için kalıcı bir görev tanıtıcısı döndürün, ardından yoklayın, girdi sağlayın `tasks/update`, iptal edin ve yeniden başlatmanın ardından sürdürün. Açıkça etkinleştirilmediği sürece Tasks kullanılmaz. |
| [5.21 Ağ geçidi ilkesi: ağ geçidinin gerçekten ilettiği isteği yetkilendirin](./mcp-gateway-policy/README.md) | Ağ geçitleri | Yönlendirme ve `Mcp-Param-*` üstbilgileri gövdeyle karşılaştırın, belirteç üzerinden yetkilendirin, kapsam gereksinimlerini artırın, W3C izleme bağlamını iletin ve kaybolan yazma işlemlerini güvenle yeniden deneyin. Python ve TypeScript; isteğe bağlı APIM ilkesi. |
| [5.22 Kurumsal kimlik doğrulama: bu belirteci kim verdi ve kimin için?](./mcp-enterprise-auth/README.md) | Kurumsal yetkilendirme (seçmeli) | Yalnızca yerel verenleri kullanarak kullanıcı yetkilendirmesini, istemci kimlik bilgilerini ve Enterprise-Managed Authorization ID-JAG değiş tokuşunu veren ve hedef kitleye göre karşılaştırın. Python, TypeScript. |
## Çalıştırma ve doğrulama

Yerel Python örnekleri için PowerShell'i şu dizinde açın: `05-AdvancedTopics` ve
bir sanal ortam oluşturup etkinleştirin:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

İstemci seçilen protokolü, araçları, bir kaynağı ve sınırlandırılmış bir gözlem sonucunu yazdırır. Test komutu başarılı/
başarısız özetini bildirir. Bir/etkinleştirme ilkesi etkinleştirmeyi engelliyorsa
PowerShell ilkesinin engellemesi durumunda `.\.venv\Scripts\python.exe`
yerine `python` her komutta kullanın. Bir bağımlılık yüklenemiyorsa
yeniden çalıştırmadan önce Python sürümünüzü ve paket hatasını kontrol edin.

Windows'ta Python 3.13.14 ile stdio istemcisi ve çevrimdışı not defteri, keşif sırasında
olmadan zaman aşımına uğradı `PYTHONUNBUFFERED=1`; gösterildiği gibi ayarlamak
ikisinin de çalışmasını sağladı. Altta yatan neden bilinmiyor ve geçici çözüm Python 3.13.17 ile farklı davranabilir. Keşif yine zaman aşımına uğrarsa
işlem içi kuyruk alıştırmasını kullanın ve bunu başarılı bir çalıştırma gibi değerlendirmek yerine hatayı bildirin.
başarılı bir çalıştırma gibi değerlendirmek yerine hatayı bildirin.
başarılı bir çalıştırma olarak değerlendirmeyin.

Dizin [örnek dizini](./samples/README.md) her dersi çalıştırılabilir kaynak kodla eşleştirir.
Testlerde, bulut sağlayıcısı sınırları taklit edilerek resmi MCP istemcileri kullanılır./sağlayıcı sınırları taklit edilmiştir.
Çevrimdışı [not defteri](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
bulut kimlik bilgisi gerektirmez. Aracı entegrasyonu için Python köprüsünü
ve çevrimdışı protokol alıştırmasını kullanın.

**DOĞRULANMADI:** Canlı Azure/Foundry, harici kimlik sağlayıcıları, SerpAPI
ve aracı dağıtımı burada test edilmedi; gerekli kaynaklara ve kimlik bilgilerine erişim yoktu. Yük özellikleri ölçülmemiştir;
bunları dağıtım ortamınızda ölçün.
Yapay yerel veriler açıkça etiketlenmiştir ve
hiçbir zaman üretim yedeği olarak kullanılmaz. Yerel aritmetik HTTP örnekleri güvenli dağıtımlar değildir; korumalı bir aktarım için
OAuth örneğini kullanın ve güncel
yetkilendirme
[gereksinimlerini inceleyin.](./mcp-security/README.md) gereksinimlerini inceleyin.

## Ek kaynaklar

İleri MCP konuları hakkındaki en güncel bilgiler için şu kaynaklara başvurun:

- [MCP belgeleri](https://modelcontextprotocol.io/)
- [MCP belirtimi (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [GitHub deposu](https://github.com/modelcontextprotocol)
- [Açık Dünya Çapında Uygulama Güvenliği Projesi (OWASP) riskleri][owasp] -
  Güvenlik riskleri ve azaltma yöntemleri
- [Sherpa güvenlik atölyesi](https://azure-samples.github.io/sherpa/) -
  Uygulamalı güvenlik eğitimi

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Temel çıkarımlar

- Çok modlu MCP uygulamaları, yapay zekâ yeteneklerini metin işlemenin ötesine taşır
- Ölçümlü yatay ve dikey ölçeklendirmeyle kurumsal dağıtımları ölçeklendirin
- Kapsamlı güvenlik önlemleri verileri korur ve uygun erişim denetimini sağlar
- Azure OpenAI ve Microsoft Foundry'yi açık sınırlar aracılığıyla entegre edin
- Mimariyi iyileştirin ve kaynakları bilinçli biçimde yönetin

## Alıştırma

Belirli bir kullanım senaryosu için kurumsal düzeyde bir MCP uygulaması tasarlayın:

1. Kullanım senaryonuzun çok modlu gereksinimlerini belirleyin
2. Hassas verileri korumak için gereken güvenlik denetimlerini ana hatlarıyla belirtin
3. Değişken yükleri kaldırabilecek ölçeklenebilir bir mimari tasarlayın
4. Kurumsal yapay zekâ sistemleriyle entegrasyon noktalarını planlayın
5. Olası performans darboğazlarını ve azaltma stratejilerini belgeleyin

## Ek kaynaklar

- [Azure OpenAI belgeleri](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Microsoft Foundry belgeleri](https://learn.microsoft.com/azure/foundry/)

---

## Sırada ne var?

Aşama 3'te [OAuth](./mcp-oauth2-demo/README.md)ile başlayın. Aşama 5'te
şununla başlayın: [entegrasyon](./mcp-integration/README.md) ya da ders tablosunu kullanarak
ileri konulardan birini seçin. Seçtiğiniz konuları bitirdikten sonra
[topluluk katkılarına](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->