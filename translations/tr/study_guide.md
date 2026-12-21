# Yeni Başlayanlar İçin MCP çalışma kılavuzu

MCP'yi anlamaktan kendi entegrasyonunuzu oluşturmaya, güvenli hâle getirmeye ve uygulamaya kadar beş aşamayı izleyin.
Kendi entegrasyonunuzu oluşturun. Şuradan başlayın: [ana README](./README.md), çalışmanızı planlamak için aşağıdaki
ders haritasını kullanın ve bilmediğiniz terimler için
[sözlüğü](./00-Introduction/glossary.md) yakınınızda bulundurun.

Bu dersin hedefi [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Belirtim ve bağlantılı müfredatın başlangıç noktaları şu tarihte kontrol edildi:
3 Aralık 2026. Bir dersin hedef revizyonu, her
harici barındırıcının veya hizmetin bunu desteklediği anlamına gelmez; dersin uyumluluk notlarını izleyin.

## Yolunuzu seçin

- **MCP'de yeni misiniz?:** Şununla başlayın: [Anlayın](#stage-1-understand), ardından tamamlayın:
  [Oluşturun](#stage-2-build), [Güvenli hâle getirin](#stage-3-secure)ve
  [Uygulayın](#stage-4-apply) ardından bir [İleri düzey](#stage-5-go-further) konu seçin.
- **İsteğe bağlı hızlandırılmış yol:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Tahmini süre: 180-345 dakika (yaklaşık 3-6 saat), kurulum hariç.** Bu yol
  Oluşturma derslerini atlar; bu derslere [2. Aşama](#stage-2-build) öncesinde
  LLM istemcilerine, barındırıcı entegrasyonlarına veya uzak taşımalara güveniyorsanız geri dönün.
- **Yerel sunucu oluşturdunuz mu?:** Anlama ve Oluşturma aşamalarındaki kilometre taşlarını kontrol edin,
  ardından Güvenli Hâle Getirme aşamasından başlayın. Her uygulamayı değil, tek bir dili seçin.
- **Bulut erişiminiz yok mu?:** Anlama aşamasını ve Oluşturma aşamasındaki yerel
  sunucu/istemci alıştırmalarını izleyin. Model sağlayıcısı, kimlik sağlayıcısı ve
  dağıtım alıştırmalarının ayrı ön koşulları vardır; yalnızca müfredatı okumak için
  hizmetleri kullanıma açmayın.

## Başlamadan önce

Anlama aşaması MCP deneyimi veya bulut hesabı gerektirmez. Oluşturma aşaması için desteklenen bir dilde
dosya düzenleme ve terminal komutu çalıştırma konusunda rahat olun.
Şunu kullanın: [Başlarken](./03-GettingStarted/README.md) ilgili dilin
çalışma zamanını, paket yöneticisini ve düzenleyicisini hazırlamak için. Her örneğin README dosyası kendi
bağımlılıklarını ve komutlarını içerir.

Bir [barındırıcı](./00-Introduction/glossary.md#host) model erişimini ve izinleri yönetir;
barındırıcının [istemcileri](./00-Introduction/glossary.md#client) iletişim kurar
[sunucularla](./00-Introduction/glossary.md#server). Model bir
[araç](./00-Introduction/glossary.md#tool) çağrısı önerebilir, ancak MCP istemcisi değildir.
Gerçek verileri veya yazma yetkili araçları bağlamadan önce yerel bir hesap makinesiyle başlayın.

**Düzeyler başlangıç becerilerini tanımlar:** Başlangıç düzeyi, daha önce MCP ile çalışmamış olmanız demektir;
orta düzey, yerel bir araç oluşturup inceleyebileceğiniz; ileri düzey ise
ayrıca aracı test edip yetkilendirme sınırlarını açıklayabileceğiniz anlamına gelir.

**Tüm süreler ölçülmüş tamamlama süreleri değil, planlama tahminleridir.** Bir kavram veya örnek olay okuması için
20-40 dakika, sıradan bir uygulamalı ders için 45-90 dakika ve ileri düzey
bir entegrasyon için 60-120 dakika ayırın. İstisnalar aşağıda
belirtilmiştir. Sürelere çalışma zamanı kurulumu, indirmeler, bulut kaynaklarının
hazırlanması ve sorun giderme dâhil değildir. Gezinme dizinleri ve alternatif dil çözümleri
ek süre gerektiren dersler değildir.

## Beş aşamalı öğrenme yolu

| Aşama | Hedef | Devam etmeye hazır olduğunuzda şunları yapabilirsiniz... |
| --- | --- | --- |
| [1. Anlama](#stage-1-understand) | Protokolü ve sınırlarını açıklamak | Barındırıcıyı, istemciyi, sunucuyu, aracı, kaynağı ve istemi birbirinden ayırmak. |
| [2. Oluşturma](#stage-2-build) | Yerel bir sunucuyu ve istemciyi çalıştırıp incelemek | Bir aracı çağırmak, bağımsız değişkenlerini ve sonucunu incelemek, taşıma yöntemini açıklamak. |
| [3. Güvenli hâle getirme](#stage-3-secure) | Bir entegrasyonu paylaşmadan önce erişimi korumak | Kimlik doğrulamayı yetkilendirmeden ayırmak ve yetkisiz bir işlemi reddetmek. |
| [4. Uygulama](#stage-4-apply) | Entegrasyonu gerçek bir senaryoda test edip kullanmak | Başarılı bir testi göstermek, bir hatayı açıklamak ve dağıtım denetimlerini gerekçelendirmek. |
| [5. İleri düzey](#stage-5-go-further) | Bir uzmanlık alanı seçmek veya katkıda bulunmak | Seçilen bir dalı tamamlamak ve varsayımlarını, sınırlamalarını belgelemek. |

Her dersin aşağıda bir **ana aşaması** vardır. Klasör numaraları sabit kalır:
öğrenme sırası yalnızca dizin sırası değildir. Destekleyici örneklerin ve çözüm
README dosyaları, bağlı oldukları dersle aynı aşamaya aittir. Başvurular ve
sözlük her aşamada yeniden incelenebilir.

## 1. Aşama: Anlama

**Başlangıç:** MCP deneyimi gerekmez. **Düzey:** Başlangıç.
Bu sırayla okuyun; sözlüğü ezberlenecek bir metin değil, başvuru kaynağı olarak kullanın.

| Sıra | Ders | Tahmini süre |
| --- | --- | --- |
| 1 | [00 Giriş](./00-Introduction/README.md) | 20-40 dk |
| 2 | [01 Temel kavramlar](./01-CoreConcepts/README.md) | 20-40 dk |
| 3 | [2026-07-28 belirtimi](./01-CoreConcepts/mcp-2026-07-28.md) | 20-40 dk |

**Kontrol noktası:** Bir barındırıcının sunucuyu çağırmak için istemciyi nasıl kullandığını açıklayın ve
birer [kaynak](./00-Introduction/glossary.md#resource),
[istem](./00-Introduction/glossary.md#prompt)ve araç örneği verin. Bir aracın
açıklamasının, onu çalıştırma izni vermediğini açıklayın. Ardından Oluşturma aşamasına geçin.

## 2. Aşama: Oluşturma

**Başlangıç:** Anlama kontrol noktası ve yapılandırılmış bir programlama ortamı.
**Düzey:** Başlangıç. Önce
[ortam kurulumunu](./03-GettingStarted/README.md)yapın, ardından temel sırayı izleyin.
LLM istemcisi, ilgili derste açıklanan sağlayıcı yapılandırmasını gerektirir;
kimlik bilgilerini kaynak dosyalara koymayın.

| Sıra | Ders | Tahmini süre |
| --- | --- | --- |
| 1 | [03.01 İlk sunucunuz](./03-GettingStarted/01-first-server/README.md) | 45-90 dk |
| 2 | [03.02 İstemci](./03-GettingStarted/02-client/README.md) | 45-90 dk |
| 3 | [03.03 LLM içeren istemci](./03-GettingStarted/03-llm-client/README.md) | 45-90 dk |
| 4 | [03.04 VS Code entegrasyonu](./03-GettingStarted/04-vscode/README.md) | 45-90 dk |
| 5 | [03.05 stdio taşıması](./03-GettingStarted/05-stdio-server/README.md) | 45-90 dk |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45-90 dk |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30-45 dk |
| İsteğe bağlı | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45-90 dk |
| İsteğe bağlı | [03.12 MCP barındırıcılarını yapılandırma](./03-GettingStarted/12-mcp-hosts/README.md) | 45-90 dk |
| İsteğe bağlı – bulut gerekir | [03.16 Foundry Toolbox nedir?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, ücretli kaynaklar) | 30-45 dk |

03.02 için [eksiksiz istemci örnekleri](./03-GettingStarted/02-client/complete_examples.md)
başka bir süreli temel adım değil, isteğe bağlı destekleyici materyaldir.

İsteğe bağlı dersler alternatif barındırıcı/araçları alıştırmalarıdır, her sonraki dersin ön koşulu değildir
olarak düşünülmemelidir. Listelenen düzenleyici ve hesap gereksinimlerini kullanın.
Model sağlayıcısı hesabınız yoksa önce yerel sunucu/istemcisi
ve taşıma çalışmalarını tamamlayın, LLM alıştırmasına daha sonra dönün.

Inspector için yamalanmış 2.18.0 sürümünü kullanın ve modern protokolü seçin.
Kayıt deponuzda bu sürüm yoksa
[Inspector kılavuzu](./03-GettingStarted/13-mcp-inspector/README.md) bir
kaynaktan derlenen CLI alternatifine bağlantı verir. Etkilenen 2.17.0 sürümünü kullanmayın.

**Kontrol noktası:** İstemciniz üzerinden bir hesap makinesi çağrısı yapın, sonucu inceleyin,
ve açıklayın: [stdio](./00-Introduction/glossary.md#stdio) ile
[Streamable HTTP arasındaki farkı](./00-Introduction/glossary.md#streamable-http).
Faydalı olacaksa şimdi [03.08 Test etme](./03-GettingStarted/08-testing/README.md)
dersindeki yerel denetimleri uygulayın; ana aşaması Uygulama'dır. Kimlik doğrulaması olmayan örnekleri yerelde tutun,
ardından hassas verileri kullanmadan veya sunucuyu paylaşmadan önce Güvenli Hâle Getirme aşamasına geçin.

## 3. Aşama: Güvenli Hâle Getirme

**Başlangıç:** Oluşturma kontrol noktası. **Düzey:** Uygulamalı çalışma için orta düzey;
güvenlik özeti başlangıç düzeyindekilerin erişimine uygundur. Destekleyici okumaların
düzeyleri aşağıda ayrıca belirtilmiştir.
Uygulamanıza kimlik bilgileri eklemeden önce genel bakışı okuyun.

| Sıra | Ders | Tahmini süre |
| --- | --- | --- |
| 1 | [02 Güvenlik özeti](./02-Security/README.md) | 20-40 dk |
| 2 | [03.11 Basit kimlik doğrulama](./03-GettingStarted/11-simple-auth/README.md) | 60-120 dk |
| 3 | [05 OAuth yetkilendirmesi](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60-120 dk |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60-120 dk |

Entra alıştırması, kiracı/uygulama yapılandırmasını gerektirir; bu yapılandırma ilgili
README'de açıklanmıştır. Erişiminiz yoksa kaynakları hazırlamadan tasarımı okuyun.
Temel kimlik doğrulaması veya bağımsız bir
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) gösterimi, MCP HTTP yetkilendirme akışının yerini tutmaz
.

Bu destekleyici okumaları gerektiğinde kullanın; tümü Güvenli Hâle Getirme aşamasına aittir. Kurumsal
kontrol listeleri isteğe bağlı başvuru kaynaklarıdır; ilk yerel sunucu için ön koşul değildir.

| Okuma veya alıştırma | Düzey | Tahmini süre |
| --- | --- | --- |
| [Güvenlik için en iyi uygulamalar](./02-Security/mcp-security-best-practices.md) | Orta ile ileri düzey arası | 30 dk |
| [Güvenlik denetimleri](./02-Security/mcp-security-controls.md) | İleri düzey | 40 dk |
| [En iyi uygulamalar hızlı başvuru kılavuzu](./02-Security/mcp-best-practices.md) | Orta düzey | 30 dk |
| [Azure Content Safety kavramları](./02-Security/azure-content-safety.md) | Başlangıç ile orta düzey arası | 20 dk |
| [Azure Content Safety uygulaması](./02-Security/azure-content-safety-implementation.md) (tasarım başvurusu) | Orta düzey | 20 dk |
| [CIMD ve eski DCR karşılaştırması](./02-Security/samples/cimd-dcr-auth/README.md) | İleri düzey | 60-120 dk |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) açıklar
istemci meta verilerini; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
ise kullanımdan kaldırılmış kayıt alternatifidir.

**Kontrol noktası:** Şunları açıklayın: [kimlik doğrulama](./00-Introduction/glossary.md#authentication)
ile [yetkilendirme arasındaki farkı](./00-Introduction/glossary.md#authorization), erişim belirtecinin hangi hizmet için tasarlandığını belirleyin ve
yerel alıştırmanızda yetkisiz bir isteğin
reddedildiğini gösterin. OAuth ve Entra dersleri, 05. modülde saklansalar da
buraya aittir. Dağıtım dersinden ve kimliğe bağlı İleri düzey entegrasyonlardan önce
bu derslere yeniden göz atın.

## 4. Aşama: Uygulama

**Başlangıç:** Güvenli Hâle Getirme kontrol noktası. **Düzey:** Orta düzey.
Test ve dağıtım için 03. modüle dönün, ardından bu becerileri
04. modülde uygulayın, 08. modülde güvenilirliği inceleyin ve 09. modülden bir örnek olay seçin.
Dağıtım, derste belirtilen platforma özgü ön koşulları gerektirir ve
ücret doğurabilir; dağıtım tasarımı, ortamın hazır olduğunun kanıtı değildir.

| Sıra | Ders | Tahmini süre |
| --- | --- | --- |
| 1 | [03.08 Test etme](./03-GettingStarted/08-testing/README.md) | 45-90 dk |
| 2 | [03.09 Dağıtım](./03-GettingStarted/09-deployment/README.md) | 60-120 dk |
| 3 | [04 Uygulamalı uygulama](./04-PracticalImplementation/README.md) | 60-120 dk |
| 4 | [04 Sayfalandırma](./04-PracticalImplementation/pagination/README.md) | 45-90 dk |
| İsteğe bağlı alıştırma | [04 Önbelleğe alma](./04-PracticalImplementation/caching/README.md) | 30-45 dk |
| 5 | [08 En iyi uygulamalar](./08-BestPractices/README.md) | 20-40 dk |
| İsteğe bağlı alıştırma | [08 Güvenilirlik sidecar'ları](./08-BestPractices/reliability-sidecars/README.md) | 60-120 dk |
| İsteğe bağlı alıştırma | [08 Araç tasarımı](./08-BestPractices/tool-design/README.md) | 60-90 dk |
| 6 | [09 Örnek olaylara genel bakış](./09-CaseStudy/README.md) | 20-40 dk |

Temel alıştırmaları tamamladıktan sonra bir örnek olay seçin. Bunların tümü,
başvurulan her hizmeti dağıtmanız gerektiği anlamına gelmez:

| Örnek olay | Tahmini süre |
| --- | --- |
| [Seyahat acenteleri](./09-CaseStudy/travelagentsample.md) | 20-40 dk |
| [Azure DevOps ve YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20-40 dk |
| [Belge alma, çalışma planları ve düzenleyici entegrasyonu](./09-CaseStudy/docs-mcp/README.md) | 45-90 dk |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20-40 dk |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20-40 dk |
| [Sosyal yayınlama](./09-CaseStudy/publora-social-publishing.md) | 20-40 dk |

**Kontrol noktası:** Seçtiğiniz örneğe yönelik kontrolleri çalıştırın, beklenen bir
başarısızlığı açıklayın ve dış hizmet gereksinimleriyle izin gereksinimlerini belirleyin.
Paylaşmadan önce Secure bölümüne dönün ve yapılandırma
değişikliklerinden sonra Testing'i tekrarlayın. Bir İleri git dalına devam edin; her dalı tamamlamanız gerekmez.

## Aşama 5: İleri git

**Başlangıç:** Kontrol noktasını ve aşağıdaki dal ön koşullarını uygulayın.
Tüm ileri düzey dersleri dizin sırasına göre okumak yerine hedefinizi destekleyen konuları seçin
in directory order. The [ileri düzey konu dizini](./05-AdvancedTopics/README.md)
ve [örnek dizini](./05-AdvancedTopics/samples/README.md) okumaları
uygulamalarıyla ilişkilendirir. OAuth ve Entra, Secure kapsamında kalır.

### Uygulamanızı genişletin

**Düzey:** İleri düzey. Başlangıç noktası olarak test edilmiş yerel sunucunuzu kullanın.
Sağlayıcı destekli konular, her
derste belirtilen kimlik bilgilerini ve kaynakları gerektirir; doğrudan sağlayıcı üretimi, kullanımdan kaldırılmış MCP Sampling özelliği değildir.
Doğrudan üretim alıştırması için Responses API ve akıl yürütme çabası ayarlarıyla uyumlu, desteklenen bir dağıtım
seçin. Dersin
ön koşullarını ve maliyetlerini kontrol edin; yerel testler için bulut hesabı gerekmez.

| Ders | Ek ön koşul veya odak | Tahmini süre |
| --- | --- | --- |
| [03.10 İleri düzey sunucu kullanımı](./03-GettingStarted/10-advanced/README.md) | Araçlar, kaynaklar ve istemler | 60-120 dk |
| [03.14 Kullanıcıya veya modele sor (taşındı)](./03-GettingStarted/14-sampling/README.md) | Eski yer işaretleri için korundu; 3.18'e yönlendirir (kullanıcıya sor) ve 5.6 veya 3.3'te (modele sor) | 5 dk |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | Apps desteğiyle uyumlu ana makine | 60-120 dk |
| [03.16 Foundry Toolbox nedir?](./03-GettingStarted/16-foundry-toolbox/README.md) (isteğe bağlı – bulut gerekir) | Azure aboneliği ve toolbox içeren bir Foundry projesi (ücretli kaynaklar) | 30-45 dk |
| [03.17 Durumsuz istekler ve açık tutamaçlar](./03-GettingStarted/17-stateless-core/README.md) | İlk sunucu/istemci dersleri; Python, TypeScript veya C# (Java ve Rust bağlantı noktaları yalnızca temel alışverişi kapsar); bulut bağımlılığı yok | 45-60 dk |
| [03.18 Çok turlu kullanıcı girdisi](./03-GettingStarted/18-multi-round-trip/README.md) | Durumsuz istekler; Python, TypeScript veya C#; hassas olmayan yerel girdi; Python'da URL modu ve Java'da URL modu eşdeğerliği sağlayan istemci | 45-60 dk |
| [03.19 Abonelikler ve değişiklik olayları](./03-GettingStarted/19-subscriptions/README.md) | Durumsuz istekler ve önbelleğe alma laboratuvarı; yalnızca Python; bulut bağımlılığı yok | 30-45 dk |
| [03.20 Bir Kasım eşini taşıyın ve hangi protokolün çalıştığını kanıtlayın](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Durumsuz istekler; Python laboratuvarı, Python, TypeScript, C#, Java ve Rust için taşıma kartları; bulut bağımlılığı yok | 60-75 dk |
| [05 Azure tümleştirmesi](./05-AdvancedTopics/mcp-integration/README.md) | Canlı çalışma için Azure yapılandırması | 60-120 dk |
| [05 Çok modluluk](./05-AdvancedTopics/mcp-multi-modality/README.md) | Seçilen medya için model/sağlayıcısı desteği | 60-120 dk |
| [05 OAuth dağıtım tasarımı eki](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (isteğe bağlı) | [Yerel OAuth dersi](./05-AdvancedTopics/mcp-oauth2-demo/README.md) ve [vaka incelemeleri](./09-CaseStudy/README.md) | 60-120 dk |
| [05 Açık bağlam](./05-AdvancedTopics/mcp-root-contexts/README.md) | Kaynak URI'leri ve yetkilendirme | 60-120 dk |
| [05 Yönlendirme](./05-AdvancedTopics/mcp-routing/README.md) | İstek işleme ve araç şemaları | 60-120 dk |
| [05 Bir modeli doğrudan çağırma](./05-AdvancedTopics/mcp-sampling/README.md) | Açık model sağlayıcısı yapılandırması, maliyet sınırları ve izin | 60-120 dk |
| [05 Ölçeklendirme](./05-AdvancedTopics/mcp-scaling/README.md) | Güvenilirlik ve dağıtım derslerini uygulayın | 60-120 dk |
| [05 Güvenliği güçlendirme](./05-AdvancedTopics/mcp-security/README.md) | Önce Secure bölümünü gözden geçirin | 60-120 dk |
| [05 Web arama aracı örneği](./05-AdvancedTopics/web-search-mcp/README.md) | Canlı arama için SerpAPI kimlik bilgileri | 60-120 dk |
| [05 Gerçek zamanlı akış](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Akış yapılabilir HTTP ve iptal | 60-120 dk |
| [05 Gerçek zamanlı arama](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Arama iş akışı ve sonuç işleme | 60-120 dk |
| [05 Foundry aracı tümleştirmesi](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Canlı tümleştirme için Foundry yapılandırması | 60-120 dk |
| [05 Bağlam mühendisliği](./05-AdvancedTopics/mcp-contextengineering/README.md) | Açık bağlam ve araç sonuçları | 60-120 dk |
| [05 Özel taşıma yöntemleri](./05-AdvancedTopics/mcp-transport/README.md) | Standart taşıma yöntemleri ve JSON-RPC | 60-120 dk |
| [05 Protokol özellikleri](./05-AdvancedTopics/mcp-protocol-features/README.md) | Keşif, meta veriler ve hatalar | 60-120 dk |
| [05 Hasmane çoklu aracı akıl yürütmesi](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Aracı düzenleme ve sınırlandırılmış araç erişimi | 60-120 dk |
| [05.18 Foundry Toolbox ile barındırılan aracı](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (isteğe bağlı – bulut gerekir) | Ders 03.16; Azure aboneliği, toolbox içeren bir Foundry projesi ve dağıtılmış bir model (ücretli kaynaklar); yalnızca Python veya .NET | 60-90 dk |
| [05.19 Beta uzantıları: Skills, Server Cards ve Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (seçmeli) | Protokol özellikleri; yalnızca Python; yerel yoklama modu Events fikstürü | 45-60 dk |
| [05.20 Tasks uzantısı: bir söz değil, görev döndürün](./05-AdvancedTopics/mcp-tasks/README.md) | Protokol özellikleri; Python veya C#; yerel görev deposu | 60-75 dk |
| [05.21 Ağ geçidi ilkesi: Ağ geçidinin gerçekten ilettiği isteği yetkilendirin](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Durumsuz istekler ve OAuth temelleri; Python veya TypeScript; yerel veren; isteğe bağlı APIM ilkesi uygulanmaz | 75-90 dk |
| [05.22 Kurumsal kimlik doğrulama: Bu belirteci kim verdi ve kimin için?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | OAuth temelleri ve [güvenlik dersi](./02-Security/README.md); Python veya TypeScript; yalnızca yerel verenler, Entra veya Okta kiracısı yok | 60-90 dk |

### Topluluktan öğrenin

**Düzey:** Orta düzey. Tartışmak için somut bir soruyla veya küçük bir değişiklikle gelin.
Önce 06'yı, sonra 07'yi okuyun; sunucu kılavuzunu bir onay olarak değil, başvuru kaynağı olarak kullanın
listelenen her tümleştirme için.

| Ders | Tahmini süre |
| --- | --- |
| [06 Topluluğa katkılar](./06-CommunityContributions/README.md) | 20-40 dk |
| [06 Keşfetmek güvenmekle aynı şey değildir](./06-CommunityContributions/discover-vs-trust/README.md) | 45-60 dk |
| [07 Erken benimsemeden çıkarılan dersler](./07-LessonsfromEarlyAdoption/README.md) | 20-40 dk |
| [07 Microsoft MCP sunucu kılavuzu](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20-40 dk |

### Eksiksiz bir iş akışı oluşturun

**Düzey:** Orta düzey. Şunları izleyin:
[10. modülün ön koşulları](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
Python, Git, düzenleyici ve seçilen tarayıcı/model alıştırmaları için.
Bu laboratuvarları sırayla tamamlayın:

| Laboratuvar | Tahmini süre |
| --- | --- |
| [10.1 Modelleri ve aracıları keşfedin](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45-90 dk |
| [10.2 Bir tarayıcı aracısını bağlayın](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45-90 dk |
| [10.3 Bir hava durumu sunucusu oluşturun](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45-90 dk |
| [10.4 Bir geliştirme iş akışını otomatikleştirin](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45-90 dk |

### Veritabanı erişimi ekleyin

**Düzey:** İleri düzey. Şunları kullanın:
[veritabanı ve RAG laboratuvarına genel bakış](./11-MCPServerHandsOnLabs/README.md)
çevrimdışı alıştırmaları veya yapılandırılmış PostgreSQL/Azure çalışmalarını seçmek için.
Şunları öğrenin: [RAG'i](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
ve [gömme vektörlerini](./00-Introduction/glossary.md#embedding) uygulama kavramları olarak,
ek MCP ilkelleri olarak değil. Laboratuvarları sırayla izleyin; tek bir uygulama oluştururlar.

| Laboratuvar | Tahmini süre |
| --- | --- |
| [11.00 Giriş](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45-90 dk |
| [11.01 Mimari](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45-90 dk |
| [11.02 Güvenlik](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45-90 dk |
| [11.03 Kurulum](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45-90 dk |
| [11.04 Veritabanı](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45-90 dk |
| [11.05 MCP sunucusu](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45-90 dk |
| [11.06 Araçlar](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45-90 dk |
| [11.07 Anlamsal arama](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45-90 dk |
| [11.08 Test](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45-90 dk |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45-90 dk |
| [11.10 Dağıtım](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45-90 dk |
| [11.10 Seçmeli: iki gerçek çoğaltma](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45-60 dk |
| [11.11 İzleme](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45-90 dk |
| [11.12 En iyi uygulamalar](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45-90 dk |

### Başka bir ana makineyi keşfedin

**Düzey:** Orta düzey. Şunu kullanın:
[araçlara genel bakış](./12-tooling/README.md) ve sunucuyu bağlamadan önce ana makinenin desteklediği
protokol sürümünü ve izin modelini kontrol edin.

| Ders | Tahmini süre |
| --- | --- |
| [12.01 GitHub Copilot uygulamasında MCP](./12-tooling/01-copilot-app/README.md) | 45-90 dk |

**Kontrol noktası:** Seçtiğiniz dalın ne kattığını açıklayın, varsa yerel
alıştırmasını yeniden üretin ve yerel fikstürleri canlı sağlayıcı
davranışından ayırt edin. Taşıma yöntemlerini,
kimlik bilgilerini, veri erişimini veya yan etkileri değiştirdiğinizde Testing ve Secure bölümlerine dönün.

## Öğrenmeye devam edin

Şunu kullanın: [sözlük](./00-Introduction/glossary.md) tanımlar için,
[resmî MCP belgeleri](https://modelcontextprotocol.io/) protokol
kılavuzu için ve [MCP GitHub kuruluşu](https://github.com/modelcontextprotocol)
SDK ve belirtim geliştirme çalışmaları için.

Küçük bir iyileştirmeye katkıda bulunmak için şu adımları izleyin:
[Topluluk katkıları](./06-CommunityContributions/README.md).
Müfredat; dile özgü örnekler, kaynak görselleri ve
otomatik olarak oluşturulmuş çeviriler içerir. Kaynak kodda değişiklik yapmaya
başlarken İngilizce dersi ve örneğin README dosyasını temel alın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->