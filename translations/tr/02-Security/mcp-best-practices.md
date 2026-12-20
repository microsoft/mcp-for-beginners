# MCP güvenliği hızlı başvuru kılavuzu

Bu ders şu sürümü temel alır: [MCP belirtimi 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Düzey:** Orta düzey başvuru kaynağı. **Tahmini süre:** 30 dakika;
kurulum hariç.

**Ön koşullar:** Önce [güvenlik dersini](./README.md) tamamlayın. Bir
belirtecin **hedef kitlesi** hangi hizmet için tasarlandığını belirtir; **kapsamı**
izin verilen bir işlemi adlandırır. OAuth ve istek terminolojisi için [gelişmiş terimlere](./README.md#terms-for-the-advanced-references)
bakın.

## Öğrenme hedefleri

Bu başvuru kaynağını okuduktan sonra şunları yapabileceksiniz:

- Bir araç için kimlik doğrulama, yetkilendirme ve girdi işleme kontrollerini belirlemek.
- Bir durum tanıtıcısının veya içerik filtresinin neden izin vermediğini açıklamak.

## Bu başvuru kaynağını kullanma

İlk incelemenizde zorunlu kontrollere, girdi doğrulamaya,
kimlik doğrulamaya ve uygulama durumuna odaklanın. Geri kalan bölümler,
yüklemeniz gereken ürünlerin listesi değil, daha karmaşık dağıtımlar için isteğe bağlı
önerilerdir. Örneğin, bir araç dosya okuyorsa, çağıranın o dosyayı okuma izni olduğunu
ve çözümlenen yolun izin verilen dizinin içinde kaldığını doğrulayın.

**Kontrol:** Tahmin edilmesi zor bir dosya tanıtıcısı, okuma yetkisi vermek için yeterli midir?
Hayır. Her istekte çağıranı ve söz konusu dosyaya erişim hakkını doğrulayın.
Daha kapsamlı bir inceleme için [kontroller başvuru kaynağını](./mcp-security-controls.md) kullanın.

Bu kapsamlı kılavuz,
Model Context Protocol ((MCP)) sistemlerini uygulamaya yönelik temel güvenlik en iyi uygulamalarını,
**MCP Belirtimi 2026-07-28'i** ve güncel sektör standartlarını temel alarak açıklar. Bu
uygulamalar, hem geleneksel güvenlik kaygılarını hem de MCP dağıtımlarına özgü
yapay zekâ tehditlerini ele alır.

Protokol gereksinimlerinin kaynağı olarak [MCP `2026-07-28` belirtimini,](https://modelcontextprotocol.io/specification/2026-07-28/),
[yetkilendirme gereksinimlerini](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
ve [resmî güvenlik kılavuzunu](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
kullanın.

## Güncel istek modeli

Ayrılmış protokol sürümünü, istemci kimliğini ve yeteneklerini her istekte
`_meta` gönderin. HTTP ayrıca `MCP-Protocol-Version`,
`Mcp-Method`gerektirir ve `Mcp-Name` adlandırılmış işlemler için gereklidir. Kullanıldığında `server/discover`;
el sıkışma veya protokol oturumu yoktur. İsteği yönlendirmeden önce Host ve Origin değerlerini doğrulayın. Kullanıcıya bağlı veriler için
ve özel önbellek ipuçlarını kullanın. `resultType` MRTR kullanın, her yeniden denemede yetkilendirmeyi yeniden yapın ve korumalı

öğeleri asıl kimliğe, işleme ve sona erme süresine bağlayın. Araç çıktısını ve
`requestState` kaynak metnini güvenilmeyen veri olarak değerlendirin. Uygulama durumu için bağlantıyı değil, açık bağımsız değişkenleri ve asıl kimliğe bağlı
tanıtıcıları kullanın. Bkz.
tam istek modeli kontrol listesi
[ve](./README.md#secure-the-current-request-model)
yetkilendirme örneği [.](./samples/cimd-dcr-auth/README.md).

## Kritik Güvenlik Gereksinimleri

### Zorunlu Güvenlik Kontrolleri (MUST Gereksinimleri)

1. **Belirteç doğrulama**: MCP sunucuları **MUST NOT** doğrudan MCP sunucusu için oluşturulmamış belirteçleri kabul etmelidir
2. **Yetkilendirme doğrulaması**: Yetkilendirme uygulayan MCP sunucuları **MUST** gelen TÜM istekleri doğrulamalıdır
3. **Kullanıcı izni**: Statik üçüncü taraf istemci kimlikleri kullanan MCP proxy sunucuları **MUST** bir yetkilendirme akışını iletmeden önce her MCP istemcisi için açık izin almalıdır
4. **Durum tanıtıcısı güvenliği**: MCP sunucuları **MUST NOT** bir
	uygulama durumu tanıtıcısına sahip olmayı kimlik doğrulama olarak kabul etmelidir ve **MUST** bu tanıtıcıyı kullanan her
	isteği yetkilendirmelidir

## Temel Güvenlik Uygulamaları

### 1. Girdi Doğrulama ve Temizleme
- **Girdi doğrulama**: Araç bağımsız değişkenlerini şemalara ve iş kurallarına göre doğrulayın. Alınan içeriği güvenilmeyen kabul edin; tek başına doğrulama, her istem enjeksiyonunu önleyemez.
- **Parametre şeması zorunluluğu**: Tüm araç parametreleri ve API girdileri için katı JSON şeması doğrulaması uygulayın
- **İçerik filtreleme**: Uygun olduğunda Microsoft Prompt Shields ve Azure Content Safety gibi algılama araçlarını kullanın; başarılı bir sonuç içeriğin güvenli olduğunu garanti etmez
- **Çıktı temizleme**: Kullanıcılara veya aşağı akış sistemlerine sunmadan önce tüm model çıktılarını doğrulayın ve temizleyin

### 2. Kimlik Doğrulama ve Yetkilendirme Mükemmelliği  
- **Harici kimlik sağlayıcıları**: Kimlik doğrulamayı yerleşik kimlik sağlayıcılara devredin (Microsoft Entra ID, OAuth 2.1 sağlayıcıları) özel bir kimlik doğrulama uygulamak yerine
- **İstemci kaydı**: İstemci Kimliği Meta Veri Belgelerini veya ön kaydı tercih edin; kullanım dışı bırakılan Dinamik İstemci Kaydını yalnızca uyumluluk için kullanın
- **OAuth keşfi**: RFC 9728 kaynak meta verilerini ve bir
  `resource_metadata` challenge yayımlayın. RFC 8707'yi `resource` hem
  yetkilendirme hem de belirteç isteklerine ekleyin
- **PKCE ve yanıt doğrulaması**: S256 kullanın. Varsa RFC 9207 `iss`
  değerini, duyurulmamış olsa bile belirteç değişiminden önce tam eşleşme yoluyla doğrulayın;
  eksik bir `iss` değer varsa ve destek duyurulmuşsa isteği reddedin
- **Yayıncıya bağlı kimlik bilgileri**: Kayıtları ve belirteçleri yayıncıya bağlayın;
  yetkilendirme sunucuları değiştirilirken yeniden kayıt yapın
- **Meta veri getirme**: CIMD kimlik/yönlendirme doğrulamasını ve SSRF
  kontrollerini çözümlenen adresler, yönlendirmeler, DNS değişiklikleri, boyutlar ve zaman aşımları için uygulayın
- **Ayrıntılı izinler**: En az ayrıcalık ilkesini izleyerek araçlara özgü ayrıntılı izinler uygulayın
- **Belirteç yaşam döngüsü yönetimi**: Güvenli döndürme ve uygun hedef kitle doğrulamasıyla kısa ömürlü erişim belirteçleri kullanın
- **Çok faktörlü kimlik doğrulama**: İnsan yöneticilerin erişimi için MFA isteyin; hizmet iş yükleri için uygun etkileşimsiz kimlik bilgileri kullanın

### 3. Güvenli İletişim Protokolleri
- **Aktarım Katmanı Güvenliği**: Uygun sertifika doğrulamasıyla HTTPS kullanın
	uzak HTTP MCP iletişimleri için; yerel stdio sunucuları için süreç yalıtımı ve ortam
	kimlik bilgileri kullanın
- **Uçtan uca şifreleme**: Aktarımda ve beklemede olan yüksek hassasiyetli veriler için ek şifreleme katmanları uygulayın
- **Sertifika yönetimi**: Otomatik yenileme süreçleriyle uygun bir sertifika yaşam döngüsü yönetimi sağlayın
- **Protokol sürümünü zorunlu kılma**: MCP'yi kullanın `2026-07-28`, her istekte gerekli
	sürüm meta verilerini ekleyin ve desteklenmeyen sürümleri reddedin

### 4. Gelişmiş Hız Sınırlama ve Kaynak Koruması
- **Çok katmanlı hız sınırlama**: Kullanıcıya, kimlik bilgisine,
  işleme, araca ve kaynağa göre kötüye kullanımı önlemek için hız sınırlaması uygulayın
- **Uyarlanabilir hız sınırlama**: Kullanım örüntülerine ve tehdit göstergelerine uyum sağlayan makine öğrenmesi tabanlı hız sınırlaması kullanın
- **Kaynak kota yönetimi**: İşlem kaynakları, bellek kullanımı ve yürütme süresi için uygun sınırlar belirleyin
- **DDoS koruması**: Kapsamlı DDoS koruması ve trafik analizi sistemleri devreye alın

### 5. Kapsamlı Günlük Kaydı ve İzleme
- **Yapılandırılmış denetim günlükleri**: Tüm MCP işlemleri, araç yürütmeleri ve güvenlik olayları için ayrıntılı, aranabilir günlükler tutun
- **Gerçek zamanlı güvenlik izleme**: MCP iş yükleri için yapay zekâ destekli anomali algılama özellikli SIEM sistemleri devreye alın
- **Gizlilik uyumlu günlük kaydı**: Veri gizliliği gereksinimlerine ve düzenlemelere uyarak güvenlik olaylarını kaydedin
- **Olay müdahalesi entegrasyonu**: Günlük sistemlerini otomatik olay müdahale iş akışlarına bağlayın

### 6. Gelişmiş Güvenli Depolama Uygulamaları
- **Donanım Güvenlik Modülleri**: HSM destekli anahtar depolama kullanın (Azure Key Vault, AWS CloudHSM) kritik şifreleme işlemleri için
- **Şifreleme anahtarı yönetimi**: Şifreleme anahtarları için uygun anahtar döndürme, ayrıştırma ve erişim denetimleri uygulayın
- **Gizli bilgi yönetimi**: Tüm API anahtarlarını, belirteçleri ve kimlik bilgilerini özel gizli bilgi yönetim sistemlerinde saklayın
- **Veri sınıflandırması**: Verileri hassasiyet düzeylerine göre sınıflandırın ve uygun koruma önlemlerini uygulayın

### 7. Gelişmiş Belirteç Yönetimi
- **Belirteç aktarımını önleme**: Güvenlik denetimlerini atlayan belirteç aktarımı örüntülerini açıkça yasaklayın
- **Hedef kitle doğrulaması**: Belirteç hedef kitle taleplerinin amaçlanan MCP sunucusu kimliğiyle eşleştiğini her zaman doğrulayın
- **Talep tabanlı yetkilendirme**: Belirteç taleplerine ve kullanıcı özniteliklerine dayalı ayrıntılı yetkilendirme uygulayın
- **Belirteç bağlama**: Belirteçlerin amaçlanan MCP kaynağını hedeflediğini doğrulayın ve
	uygulama durumu tanıtıcılarını sunucu tarafında kimliği doğrulanmış asıl kimliğe bağlayın

### 8. Güvenli Uygulama Durumu

- **Kriptografik durum tanıtıcıları**: Opak, deterministik olmayan tanıtıcılar oluşturun
	istekler arasında süren durum için
- **Kullanıcıya özgü bağlama**: Her tanıtıcıyı sunucu tarafında kimliği doğrulanmış
	asıl kimliğe bağlayın; istemcinin sağladığı kullanıcı kimliğine güvenmeyin
- **Yaşam döngüsü denetimleri**: Tanıtıcıların süresini doldurun ve iptal edin; çağıranların
	geçersiz durumdan nasıl kurtulacağını tanımlayın
- **İstek başına yetkilendirme**: Bir tanıtıcı
	sunulduğunda yetkilendirmeyi yeniden denetleyin; tanıtıcı bir addır, kimlik bilgisi değildir

### 9. Yapay Zekâya Özgü Güvenlik Kontrolleri
- **İstem enjeksiyonuna karşı savunma**: Vurgulama, ayraçlar ve veri işaretleme teknikleriyle Microsoft Prompt Shields'ı devreye alın
- **Araç zehirlenmesini önleme**: Araç meta verilerini doğrulayın, dinamik değişiklikleri izleyin ve araç bütünlüğünü doğrulayın
- **Model çıktısı doğrulaması**: Model çıktılarını olası veri sızıntısı, zararlı içerik veya güvenlik politikası ihlalleri açısından tarayın
- **Bağlam penceresi koruması**: Bağlam penceresinin zehirlenmesini ve manipülasyon saldırılarını önleyecek kontroller uygulayın

### 10. Araç Yürütme Güvenliği
- **Yürütme korumalı alanı**: Araç yürütmelerini kaynak sınırları olan yalıtılmış kapsayıcı ortamlarda çalıştırın
- **Dosya sistemi hapishanesi**: İzin verilen dizini uygulamadan önce yolları standartlaştırın ve sembolik bağlantıları çözümleyin;
  yol parametresi veya kaynak URI'si yetkilendirme değildir
- **Ayrıcalık ayrımı**: Araçları gereken en düşük ayrıcalıklarla ve ayrı hizmet hesaplarıyla çalıştırın
- **Ağ yalıtımı**: Araç yürütme ortamları için ağ bölümlemesi uygulayın
- **Yürütme izleme**: Araç yürütmelerini anormal davranışlar, kaynak kullanımı ve güvenlik ihlalleri açısından izleyin

### 11. Sürekli Güvenlik Doğrulaması
- **Otomatik güvenlik testleri**: Güvenlik testlerini CI/CD işlem hatlarına GitHub Advanced Security gibi araçlarla entegre edin
- **Güvenlik açığı yönetimi**: Yapay zekâ modelleri ve harici hizmetler dâhil tüm bağımlılıkları düzenli olarak tarayın
- **Sızma testleri**: Özellikle MCP uygulamalarını hedefleyen düzenli güvenlik değerlendirmeleri yapın
- **Güvenlik kod incelemeleri**: MCP ile ilgili tüm kod değişiklikleri için zorunlu güvenlik incelemeleri uygulayın

### Yapay Zekâ Tedarik Zinciri Güvenliği
- **Bileşen doğrulaması**: Tüm yapay zekâ bileşenlerinin kaynağını, bütünlüğünü ve güvenliğini doğrulayın (modeller, gömmeler, API'ler)
- **Bağımlılık yönetimi**: Güvenlik açığı takibiyle tüm yazılım ve yapay zekâ bağımlılıklarının güncel envanterlerini tutun
- **Güvenilir depolar**: Tüm yapay zekâ modelleri, kitaplıkları ve araçları için doğrulanmış, güvenilir kaynaklar kullanın
- **Tedarik zinciri izleme**: Yapay zekâ hizmet sağlayıcılarında ve model depolarında güvenlik ihlali olup olmadığını sürekli izleyin

## Gelişmiş Güvenlik Örüntüleri

### Eski notlar

[Roots, Sampling, Logging ve DCR kullanımdan kaldırılmıştır, ancak kaldırılmamıştır](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Açık bağımsız değişkenleri, doğrudan LLM sağlayıcı API'lerini, stderr'i,/OpenTelemetry'yi
ve CIMD'yi veya ön kaydı tercih edin. Tutulan protokol günlüğü kaydı, istek başına
`_meta["io.modelcontextprotocol/logLevel"]`kullanır; `logging/setLevel`.

### MCP için Sıfır Güven Mimarisi
- **Asla güvenme, her zaman doğrula**: Tüm MCP katılımcıları için sürekli doğrulama uygulayın
- **Mikro bölümleme**: MCP bileşenlerini ayrıntılı ağ ve kimlik denetimleriyle yalıtın
- **Koşullu erişim**: Bağlama ve davranışa uyum sağlayan, riske dayalı erişim denetimleri uygulayın
- **Sürekli risk değerlendirmesi**: Güvenlik duruşunu güncel tehdit göstergelerine göre dinamik olarak değerlendirin

### Gizliliği koruyan yapay zekâ uygulaması
- **Veri minimizasyonu**: Her MCP işlemi için yalnızca gerekli asgari veriyi açığa çıkarın
- **Diferansiyel gizlilik**: Hassas verilerin işlenmesinde gizliliği koruyan teknikler uygulayın
- **Homomorfik şifreleme**: Şifrelenmiş veriler üzerinde güvenli hesaplama için gelişmiş şifreleme teknikleri kullanın
- **Birleşik öğrenme**: Veri yerelliğini ve gizliliğini koruyan dağıtık öğrenme yaklaşımları uygulayın

### Yapay Zekâ Sistemleri için Olay Müdahalesi
- **Yapay zekâya özgü olay prosedürleri**: Yapay zekâya ve MCP'ye özgü tehditlere uyarlanmış olay müdahale prosedürleri geliştirin
- **Otomatik müdahale**: Yaygın yapay zekâ güvenlik olayları için otomatik sınırlama ve iyileştirme uygulayın  
- **Adli inceleme yetenekleri**: Yapay zekâ sistemi ihlallerine ve veri sızıntılarına karşı adli incelemeye hazır olun
- **Kurtarma prosedürleri**: Yapay zekâ modeli zehirlenmesi, istem enjeksiyonu saldırıları ve hizmet ihlallerinden kurtulma prosedürleri oluşturun

## Uygulama Kaynakları ve Standartlar

### 🏔️ Uygulamalı Güvenlik Eğitimi
- **[MCP Security Summit Atölyesi (Sherpa)](https://azure-samples.github.io/sherpa/)** - Azure'da MCP sunucularının güvenliğini sağlamaya yönelik kapsamlı uygulamalı atölye
- **[OWASP MCP Azure Güvenlik Kılavuzu](https://microsoft.github.io/mcp-azure-security-guide/)** - Başvuru mimarisi ve OWASP MCP Top 10 uygulama kılavuzu

### Resmî MCP Belgeleri
- [MCP Belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Güncel MCP protokol belirtimi
- [MCP Güvenlik En İyi Uygulamaları](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Resmî güvenlik kılavuzu
- [MCP Yetkilendirme Belirtimi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - HTTP yetkilendirme örüntüleri
- [MCP Aktarımları](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Aktarım gereksinimleri

### Microsoft Güvenlik Çözümleri
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Gelişmiş istem enjeksiyonu koruması
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Kapsamlı yapay zekâ içerik filtreleme
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Kurumsal kimlik ve erişim yönetimi
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Güvenli gizli bilgi ve kimlik bilgisi yönetimi
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Tedarik zinciri ve kod güvenliği taraması

### Güvenlik Standartları ve Çerçeveleri
- [OAuth 2.1 Güvenlik En İyi Uygulamaları](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Güncel OAuth güvenlik kılavuzu
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Web uygulaması güvenlik riskleri
- [LLM'ler için OWASP Top 10](https://genai.owasp.org/download/43299/?tmstv=1731900559) - Yapay zekâya özgü güvenlik riskleri
- [NIST Yapay Zekâ Risk Yönetimi Çerçevesi](https://www.nist.gov/itl/ai-risk-management-framework) - Kapsamlı yapay zekâ risk yönetimi
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Bilgi güvenliği yönetim sistemleri

### Uygulama Kılavuzları ve Eğitimler
- [MCP Kimlik Doğrulama Ağ Geçidi Olarak Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Kurumsal kimlik doğrulama kalıpları
- [MCP Sunucularıyla Microsoft Entra ID](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Kimlik sağlayıcı entegrasyonu
- [Güvenli Belirteç Depolama Uygulaması](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Belirteç yönetimi en iyi uygulamaları
- [Gizli Yapay Zekâ](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Gizli bilgi işlem kullanarak kullanım sırasında verileri ve modelleri koruyun

### İleri Düzey Güvenlik Kaynakları
- [Microsoft Güvenli Yazılım Geliştirme Yaşam Döngüsü](https://www.microsoft.com/sdl) - Güvenli geliştirme uygulamaları
- [Yapay Zekâ Kırmızı Ekip Kılavuzu](https://learn.microsoft.com/security/ai-red-team/) - Yapay zekâya özgü güvenlik testleri
- [Yapay Zekâ Sistemleri için Tehdit Modellemesi](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Yapay zekâ tehdit modelleme metodolojisi
- [Yapay Zekâ için Gizlilik Mühendisliği](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Gizliliği koruyan yapay zekâ teknikleri

### Uyumluluk ve Yönetişim
- [Yapay Zekâ için GDPR Uyumluluğu](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Yapay zekâ sistemlerinde gizlilik uyumluluğu
- [Yapay Zekâ Yönetişim Çerçevesi](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Sorumlu yapay zekâ uygulaması
- [Yapay Zekâ Hizmetleri için SOC 2](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Yapay zekâ hizmet sağlayıcıları için güvenlik kontrolleri
- [Yapay Zekâ için HIPAA Uyumluluğu](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Sağlık hizmetlerinde yapay zekâya yönelik uyumluluk gereklilikleri

### DevSecOps ve Otomasyon
- [Yapay Zekâ için DevSecOps İş Hattı](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Güvenli yapay zekâ geliştirme iş hatları
- [Otomatik Güvenlik Testleri](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Sürekli güvenlik doğrulaması
- [Kod Olarak Altyapı Güvenliği](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Güvenli altyapı dağıtımı
- [Yapay Zekâ için Konteyner Güvenliği](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Yapay zekâ iş yüklerinin konteynerleştirilmesinde güvenlik

### İzleme ve Olaylara Müdahale  
- [Yapay Zekâ İş Yükleri için Azure Monitor](https://learn.microsoft.com/azure/azure-monitor/overview) - Kapsamlı izleme çözümleri
- [Yapay Zekâ Güvenlik Olaylarına Müdahale](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Yapay zekâya özgü olay prosedürleri
- [Yapay Zekâ Sistemleri için SIEM](https://learn.microsoft.com/azure/sentinel/overview) - Güvenlik bilgileri ve olay yönetimi
- [Microsoft Sentinel tehdit istihbaratı](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Tehdit istihbaratı akışlarını güvenlik izlemeye entegre edin

## 🔄 Sürekli İyileştirme

### Gelişen Standartları Takip Edin
- **MCP Belirtimi Güncellemeleri**: Resmî MCP belirtimi değişikliklerini ve güvenlik uyarılarını izleyin
- **Tehdit İstihbaratı**: Yapay zekâ güvenlik tehdit akışlarına ve güvenlik açığı veritabanlarına abone olun  
- **Topluluk Katılımı**: MCP güvenlik topluluğundaki tartışmalara ve çalışma gruplarına katılın
- **Düzenli Değerlendirme**: Üç ayda bir güvenlik duruşu değerlendirmeleri yapın ve uygulamaları buna göre güncelleyin

### MCP Güvenliğine Katkıda Bulunma
- **Güvenlik Araştırmaları**: MCP güvenlik araştırmalarına ve güvenlik açığı bildirim programlarına katkıda bulunun
- **En İyi Uygulamaların Paylaşımı**: Güvenlik uygulamalarını ve çıkarılan dersleri toplulukla paylaşın
- **Standart Geliştirme**: MCP belirtimi geliştirme çalışmalarına ve güvenlik standardı oluşturulmasına katılın
- **Araç Geliştirme**: MCP ekosistemi için güvenlik araçları ve kitaplıkları geliştirip paylaşın

---

*Bu belge, 9 Eylül 2026 itibarıyla MCP güvenliğine yönelik en iyi uygulamaları yansıtır;
MCP Specification'a dayanır `2026-07-28`. Güvenlik uygulamaları düzenli olarak
protokol ve tehdit ortamı geliştikçe gözden geçirilmelidir.*

## Önemli Nokta

Her işlemi ayrı ayrı yetkilendirin, harici içeriği güvenilmeyen olarak değerlendirin
ve bir tanıtıcıya sahip olmaya güvenmeden durumu koruyun.

## Sırada Ne Var

- Önceki: [Güvenlik dersi](./README.md)
- İsteğe bağlı sonraki: [MCP Güvenliği için En İyi Uygulamalar](./mcp-security-best-practices.md)
- Şuraya dön: [Güvenlik Modülüne Genel Bakış](./README.md)
- Temel yolculuğa devam edin: [Basit kimlik doğrulama](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->