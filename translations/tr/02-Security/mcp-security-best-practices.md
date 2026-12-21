# MCP güvenliği için en iyi uygulamalar

Bu ders şu belgeyi temel alır: [MCP Specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Seviye:** Orta ve ileri düzey başvuru kaynağı. **Tahmini süre:** 30 dakika,
kurulum hariç.

**Ön koşullar:** Önce [güvenlik dersini](./README.md) tamamlayın. Bir
**JWT** iddialar taşıyan bir belirteç biçimidir; hedef kitlesi, belirtecin amaçlandığı
hizmeti; kapsamı ise izin verilen işlemleri belirtir.
[İleri düzey terimler](./README.md#terms-for-the-advanced-references) MRTR'yi,
PKCE'yi ve istemci kaydını açıklar.

## Öğrenme hedefleri

Bu başvuru kaynağını okuduktan sonra şunları yapabileceksiniz:

- Belirteç doğrulamayı, durum sahipliğini ve araç içeriği kontrollerini birbirinden ayırt etmek.
- Sunucu incelemesi için güvenlik kontrol listesi bölümlerinden hangilerinin geçerli olduğunu seçmek.

## İnceleme yolu seçin

Belirteç güvenliği, durum tanıtıcıları, yapay zekâya özgü tehditler ve izinler
(1–4. bölümlerle başlayın). 5–12. bölümler isteğe bağlı operasyonel ve kurumsal
uygulamaları kapsar. Her denetim için, denetimi uygulayan bileşeni ve inceleyeceğiniz
kanıtları belirleyin; tek başına bir kontrol listesi sunucuyu güvenli hâle getirmez.

**Kontrol:** Bir çağıran farklı bir sunucu için geçerli olan bir belirteç sunarsa, bu sunucu
belirteci kabul etmeli midir? Hayır. Belirteç bu sunucu için düzenlenmiş olmalı ve
gerekli kapsam da dâhil olmak üzere yetkilendirme gereksinimlerini karşılamalıdır.

> **Önemli:** Bu belge,
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> ve resmî
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

belgelerini temel alır. [Yetkilendirme spesifikasyonunu](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ve [güncel istek modeli kontrol listesini](./README.md#secure-the-current-request-model).
izleyin. [Çalıştırılabilir yetkilendirme örneğini](./samples/cimd-dcr-auth/README.md) şunları
uygulamak için kullanın: her istekte JWT doğrulama ve işleme özgü kapsamlar.

## Güncel protokol sınırları

MCP `2026-07-28` durumsuzdur: hiçbir `initialize`, protokol oturum başlığı veya
bağımsız GET akışı yoktur. Yetenekleri `server/discover` ile keşfedin ve
ayrılmış `_meta` alanları her istekle birlikte gönderin. HTTP'de sürümü,
yöntemi ve adlandırılmış işlemi `MCP-Protocol-Version`, `Mcp-Method`ve
`Mcp-Name`içinde eşleştirin. `Host` ile varsa `Origin`.

doğrulayın. Sonuçlar `resultType`taşır; çağırana bağlı önbellek ipuçlarını gizli tutun ve
önbelleğe alınmış okumaları yeniden yetkilendirin. Ek girdi, bağımsız sunucu tarafından başlatılan istekler yerine MRTR kullanır. Bütünlük korumalı
öğesini `requestState` çağırana, özgün işleme ve sona erme zamanına
bağlayın; yeniden denemeleri yeniden yetkilendirin ve gerektiğinde
tek kullanımlı olmasını zorunlu kılın.

## 🏔️ Uygulamalı Güvenlik Eğitimi

Uygulamalı uygulama deneyimi için şu eğitimi öneriyoruz: **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** — Azure'da MCP sunucularını güvenli hâle getirmeye yönelik kapsamlı ve rehberli bir keşif. Atölye, “savunmasız → istismar et → düzelt → doğrula” metodolojisiyle OWASP MCP Top 10 risklerinin tümünü ele alır.

Bu belgedeki tüm uygulamalar şu belgeyle uyumludur: **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** Azure'a özgü uygulama rehberi.

## MCP Uygulamaları için Temel Güvenlik Uygulamaları

Model Context Protocol, geleneksel yazılım güvenliğinin ötesine geçen
kendine özgü güvenlik zorlukları ortaya çıkarır. Bu uygulamalar, temel
gereksinimleri ve istem enjeksiyonu, araç zehirlenmesi, durum tanıtıcısının ele
geçirilmesi, şaşkın vekil sorunları ve belirteç
geçişi güvenlik açıkları dâhil MCP'ye özgü tehditleri ele alır.

### **ZORUNLU Güvenlik Gereksinimleri** 

**MCP Spesifikasyonundaki Kritik Gereksinimler:**

> **YAPMAMALIDIR**: MCP sunucuları **YAPMAMALIDIR** MCP sunucusu için açıkça düzenlenmemiş hiçbir belirteci kabul etmek
> 
> **ZORUNDADIR**: yetkilendirme uygulayan MCP sunucuları **ZORUNDADIR** gelen TÜM istekleri doğrulamak
>  
> **YAPMAMALIDIR**: MCP sunucuları **YAPMAMALIDIR** bir durum tanıtıcısına sahip olmayı kimlik doğrulama olarak kabul etmek
>
> **ZORUNDADIR**: sabit bir üçüncü taraf istemci kimliği kullanan MCP vekil sunucuları **ZORUNDADIR**
> yetkilendirmeyi iletmeden önce her MCP istemcisi için onay almak

---

## 1. **Belirteç Güvenliği ve Kimlik Doğrulama**

**Kimlik Doğrulama ve Yetkilendirme Denetimleri:**
   - **Titiz Yetkilendirme İncelemesi**: Yalnızca amaçlanan kullanıcıların ve istemcilerin kaynaklara erişebildiğinden emin olmak için MCP sunucusu yetkilendirme mantığını kapsamlı biçimde denetleyin
   - **Harici Kimlik Sağlayıcı Entegrasyonu**: Özel kimlik doğrulama uygulamak yerine Microsoft Entra ID gibi yerleşik kimlik sağlayıcılarını kullanın
   - **Belirteç Hedef Kitle Doğrulaması**: Belirteçlerin MCP sunucunuz için açıkça düzenlendiğini daima doğrulayın; üst akış belirteçlerini asla kabul etmeyin
   - **Belirteç Yaşam Döngüsünün Doğru Yönetimi**: Güvenli belirteç döndürme ve sona erme ilkeleri uygulayın; belirteç tekrar saldırılarını önleyin
   - **Kaynak keşfi**: RFC 9728 meta verilerini ve bir `resource_metadata`
     challenge yayımlayın; yetkilendirme ve belirteç isteklerine RFC 8707 `resource` bilgisini ekleyin
   - **Düzenleyiciye bağlama**: Kayıtları ve belirteçleri düzenleyiciye ve
     göre anahtarlayın; yeni seçilen bir yetkilendirme sunucusuna yeniden kaydolun

**Korumalı Belirteç Depolama:**
   - Tüm gizli bilgiler için Azure Key Vault veya benzeri güvenli kimlik bilgisi depolarını kullanın
   - Belirteçleri hem bekleme sırasında hem de aktarım sırasında şifreleyin
   - Kimlik bilgilerini düzenli olarak döndürün ve yetkisiz erişimi izleyin

## 2. **Durum Tanıtıcısı ve Aktarım Güvenliği**

**Güvenli Uygulama Durumu Uygulamaları:**

- **Opak Durum Tanıtıcıları**: İstekler arasında devam eden uygulama durumu için güvenli, öngörülemez tanıtıcılar
   kullanın
- **Kullanıcıya Özgü Bağlama**: Tanıtıcıları sunucu tarafında kimliği doğrulanmış
   sorumluya bağlayın ve kullanıcılar arası yeniden kullanımı reddedin
- **Yaşam Döngüsü Yönetimi**: Güvenlik açığına maruz kalma
   sürelerini sınırlamak için tanıtıcıların süresini doldurun ve onları iptal edin
- **Her İstek İçin Yetkilendirme**: Bir durum tanıtıcısını asla kimlik doğrulama olarak kabul etmeyin; onu sunan
   her isteği yetkilendirin

**Aktarım Katmanı Güvenliği:**

- Üretimde uzak HTTP aktarımları için HTTPS zorunlu kılın
- Yerel stdio sunucuları için süreç yalıtımı ve ortam kimlik bilgileri kullanın
- Uygun sertifika döndürme ve doğrulama ile güncel TLS yapılandırın

## 3. **Yapay Zekâya Özgü Tehditlere Karşı Koruma** 🤖

**İstem Enjeksiyonuna Karşı Savunma:**
   - **Microsoft Prompt Shields**: Kötü amaçlı talimatları gelişmiş biçimde algılamak ve filtrelemek için AI Prompt Shields'ı devreye alın
   - **Girdi doğrulama**: Bağımsız girdi doğrulamasının her istem enjeksiyonunu veya şaşkın vekil saldırısını önleyemeyeceğini göz önünde bulundurarak bağımsız değişkenleri doğrulayın ve yetkilendirmeyi zorunlu kılın
   - **İçerik sınırları**: Araç çıktısını, kaynak metnini ve meta verileri
     güvenilmeyen veri olarak değerlendirin. Ayraçlar ve sınıflandırıcılar yetkilendirme denetimi değildir

**Araç Zehirlenmesini Önleme:**
   - **Araç Meta Verilerini Doğrulama**: Araç tanımları için bütünlük denetimleri uygulayın ve beklenmedik değişiklikleri izleyin
   - **Dinamik Araç İzleme**: Çalışma zamanı davranışını izleyin ve beklenmedik yürütme örüntüleri için uyarılar kurun
   - **Onay İş Akışları**: Araç değişiklikleri ve yetenek değişiklikleri için açık kullanıcı onayı gerektir

## 4. **Erişim Denetimi ve İzinler**

**En Az Ayrıcalık İlkesi:**
   - MCP sunucularına yalnızca amaçlanan işlevsellik için gereken asgari izinleri verin
   - Rol tabanlı erişim denetimi uygulayın (RBAC) ince ayarlı izinlerle
   - Ayrıcalık yükseltmelerine karşı düzenli izin incelemeleri ve sürekli izleme yapın

**Çalışma Zamanı İzin Denetimleri:**
   - Kaynak tüketimi saldırılarını önlemek için kaynak sınırları uygulayın
   - Araç yürütme ortamları için kapsayıcı yalıtımı kullanın  
   - Kanonikleştirme ve sembolik bağlantı çözümlemesinden sonra dosya sistemi erişimini sınırlandırın;
     açık yol bağımsız değişkenleri ve kaynak URI'leri izin vermez
   - Yönetim işlevleri için tam zamanında erişim uygulayın

## 5. **İçerik Güvenliği ve İzleme**

**İçerik Güvenliğinin Uygulanması:**
   - **Azure Content Safety Entegrasyonu**: Zararlı içeriği, jailbreak girişimlerini ve ilke ihlallerini tespit etmek için Azure Content Safety kullanın
   - **Davranış Analizi**: MCP sunucusu ve araç yürütmesindeki anomalileri tespit etmek için çalışma zamanı davranış izlemesi uygulayın
   - **Kapsamlı Günlük Kaydı**: Tüm kimlik doğrulama girişimlerini, araç çağrılarını ve güvenlik olaylarını güvenli, kurcalamaya karşı korumalı depolamayla kaydedin

**Sürekli İzleme:**
   - Şüpheli örüntüler ve yetkisiz erişim girişimleri için gerçek zamanlı uyarılar  
   - Merkezi güvenlik olayı yönetimi için SIEM sistemleriyle entegrasyon
   - MCP uygulamalarında düzenli güvenlik denetimleri ve sızma testleri

## 6. **Tedarik Zinciri Güvenliği**

**Bileşen Doğrulaması:**
   - **Bağımlılık Taraması**: Tüm yazılım bağımlılıkları ve yapay zekâ bileşenleri için otomatik güvenlik açığı taraması kullanın
   - **Kaynak Doğrulaması**: Modellerin, veri kaynaklarının ve harici hizmetlerin kaynağını, lisansını ve bütünlüğünü doğrulayın
   - **İmzalı Paketler**: Kriptografik olarak imzalanmış paketler kullanın ve dağıtımdan önce imzaları doğrulayın

**Güvenli Geliştirme Hattı:**
   - **GitHub Advanced Security**: Gizli bilgi taraması, bağımlılık analizi ve CodeQL statik analizi uygulayın
   - **CI/CD Güvenliği**: Güvenlik doğrulamasını otomatik dağıtım hatlarının tamamına entegre edin
   - **Yapı Eseri Bütünlüğü**: Dağıtılan yapı eserleri ve yapılandırmalar için kriptografik doğrulama uygulayın

## 7. **OAuth Güvenliği ve Şaşkın Vekil Önleme**

**OAuth 2.1 Uygulaması:**

- **PKCE**: Yetkilendirme kodu akışını **S256**
- **İstemci kaydı**: İstemci Kimliği Meta Veri Belgelerini veya
  ön kaydı tercih edin; kullanımdan kaldırılmış Dinamik İstemci Kaydını yalnızca bir
  uyumluluk alternatifi olarak kullanın
- **Açık rıza**: Statik bir üçüncü taraf istemci kimliği kullanan MCP proxy'leri,
  yetkilendirmeyi iletmeden önce her MCP istemcisi için onay
- **Yönlendirme URI'si doğrulaması**: Tam yönlendirme URI'si ve istemci kimliği denetimleri gerektirin
- **Yanıt veren**: Mevcut bir RFC 9207 değerini `iss` ile tam olarak karşılaştırın
  yönlendirmeden önce kaydedilmiş doğrulanmış verenle; ilan edilmemiş olsa bile.
  Eksik bir değeri reddedin `iss` destek ilan edilmişse, kod değişiminden önce
- **CIMD ve keşif SSRF'si**: Meta veri kimliğini ve yönlendirme URI'lerini doğrulayın.
  Giden trafiği, çözümlenen IP'leri, yönlendirmeleri, DNS değişikliklerini, yanıt boyutlarını ve
  zaman aşımlarını kısıtlayın; HTTPS URL'sinin getirilmesinin güvenli olduğunu varsaymayın

### Eski notlar

[Roots, Sampling, Logging ve DCR kullanımdan kaldırılmıştır](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
bu sürümden çıkarılmamıştır. Jail ile açık yol bağımsız değişkenlerini,
doğrudan sağlayıcı API'lerini, stderr'i/OpenTelemetry'yi ve CIMD'yi ya da ön kaydı tercih edin.
Protokol günlük kaydı tutuluyorsa, `io.modelcontextprotocol/logLevel` değerini
her isteğin `_meta`olarak ayarlayın; kalıcı bir günlük kaydı düzeyi ayarı kullanmayın.

**Proxy Güvenliği:**

- Statik istemci kimliğinin kötüye kullanılması yoluyla yetkilendirme atlatmayı önleyin
- Üçüncü taraf API erişimi için uygun onay iş akışları uygulayın
- Yetkilendirme kodunun çalınmasını ve yetkisiz API erişimini izleyin

## 8. **Olay Müdahalesi ve Kurtarma**

**Hızlı Müdahale Yetenekleri:**
   - **Otomatik Müdahale**: Kimlik bilgilerini döndürmek ve tehditleri kontrol altına almak için otomatik sistemler uygulayın
   - **Geri Alma Prosedürleri**: Bilinen iyi yapılandırmalara ve bileşenlere hızla geri dönme olanağı
   - **Adli İnceleme Yetenekleri**: Olay incelemesi için ayrıntılı denetim izleri ve günlük kaydı

**İletişim ve Koordinasyon:**
   - Güvenlik olayları için açık eskalasyon prosedürleri
   - Kurumsal olay müdahale ekipleriyle entegrasyon
   - Düzenli güvenlik olayı simülasyonları ve masa başı tatbikatları

## 9. **Uyumluluk ve Yönetişim**

**Mevzuat Uyumluluğu:**
   - MCP uygulamalarının sektöre özgü gereksinimleri karşıladığından emin olun (GDPR, HIPAA, SOC 2)
   - Yapay zekâ veri işleme için veri sınıflandırması ve gizlilik denetimleri uygulayın
   - Uyumluluk denetimi için kapsamlı belgeler tutun

**Değişiklik Yönetimi:**
   - Tüm MCP sistemi değişiklikleri için resmi güvenlik inceleme süreçleri
   - Yapılandırma değişiklikleri için sürüm denetimi ve onay iş akışları
   - Düzenli uyumluluk değerlendirmeleri ve boşluk analizi

## 10. **Gelişmiş Güvenlik Denetimleri**

**Sıfır Güven Mimarisi:**
   - **Asla Güvenme, Her Zaman Doğrula**: Kullanıcıların, cihazların ve bağlantıların sürekli doğrulanması
   - **Mikro segmentasyon**: MCP bileşenlerini tek tek yalıtan ayrıntılı ağ denetimleri
   - **Koşullu Erişim**: Mevcut bağlama ve davranışa uyum sağlayan risk tabanlı erişim denetimleri

**Çalışma Zamanı Uygulama Koruması:**
   - **Çalışma Zamanı Uygulama Kendini Koruması (RASP)**: Gerçek zamanlı tehdit tespiti için RASP tekniklerini devreye alın
   - **Uygulama Performansı İzleme**: Saldırılara işaret edebilecek performans anomalilerini izleyin
   - **Dinamik Güvenlik İlkeleri**: Mevcut tehdit ortamına göre uyum sağlayan güvenlik ilkeleri uygulayın

## 11. **Microsoft Güvenlik Ekosistemi Entegrasyonu**

**Kapsamlı Microsoft Güvenliği:**
   - **Microsoft Defender for Cloud**: MCP iş yükleri için bulut güvenliği duruşu yönetimi
   - **Azure Sentinel**: Gelişmiş tehdit tespiti için bulut tabanlı SIEM ve SOAR yetenekleri
   - **Microsoft Purview**: Yapay zekâ iş akışları ve veri kaynakları için veri yönetişimi ve uyumluluk

**Kimlik ve Erişim Yönetimi:**
   - **Microsoft Entra ID**: Koşullu erişim ilkeleriyle kurumsal kimlik yönetimi
   - **Ayrıcalıklı Kimlik Yönetimi (PIM)**: Yönetim işlevleri için tam zamanında erişim ve onay iş akışları
   - **Kimlik Koruması**: Risk tabanlı koşullu erişim ve otomatik tehdit müdahalesi

## 12. **Sürekli Güvenlik Gelişimi**

**Güncel Kalma:**
   - **Spesifikasyon İzleme**: MCP spesifikasyonu güncellemelerini ve güvenlik kılavuzundaki değişiklikleri düzenli olarak inceleyin
   - **Tehdit İstihbaratı**: Yapay zekâya özgü tehdit akışlarının ve ihlal göstergelerinin entegrasyonu
   - **Güvenlik Topluluğuyla Etkileşim**: MCP güvenlik topluluğuna ve güvenlik açığı bildirim programlarına etkin katılım

**Uyarlanabilir Güvenlik:**
   - **Makine Öğrenimi Güvenliği**: Yeni saldırı örüntülerini belirlemek için makine öğrenimi tabanlı anomali tespiti kullanın
   - **Öngörücü Güvenlik Analitiği**: Tehditleri proaktif olarak belirlemek için öngörücü modeller uygulayın
   - **Güvenlik Otomasyonu**: Tehdit istihbaratına ve spesifikasyon değişikliklerine dayalı otomatik güvenlik ilkesi güncellemeleri

---

## **Kritik Güvenlik Kaynakları**

### **Resmî MCP Belgeleri**
- [MCP Spesifikasyonu (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP Güvenliği İçin En İyi Uygulamalar](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP Yetkilendirme Belirtimi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP Güvenlik Kaynakları**
- [OWASP MCP Azure Güvenlik Kılavuzu](https://microsoft.github.io/mcp-azure-security-guide/) - Azure uygulamasını da içeren kapsamlı OWASP MCP İlk 10 listesi
- [OWASP MCP İlk 10 listesi](https://owasp.org/www-project-mcp-top-10/) - OWASP'nin resmî MCP güvenlik riskleri
- [MCP Güvenlik Zirvesi Atölyesi (Sherpa)](https://azure-samples.github.io/sherpa/) - Azure'da MCP için uygulamalı güvenlik eğitimi

### **Microsoft Güvenlik Çözümleri**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure İçerik Güvenliği](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Microsoft Entra ID Güvenliği](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Güvenlik Standartları**
- [OAuth 2.0 Güvenliği İçin En İyi Uygulamalar (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [Büyük Dil Modelleri İçin OWASP İlk 10 Listesi](https://genai.owasp.org/)
- [NIST Yapay Zekâ Risk Yönetimi Çerçevesi](https://www.nist.gov/itl/ai-risk-management-framework)

### **Uygulama Kılavuzları**
- [Azure API Management MCP Kimlik Doğrulama Ağ Geçidi](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [MCP Sunucularıyla Microsoft Entra ID](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Güvenlik uyarısı:** MCP güvenlik uygulamaları hızla gelişiyor. Her zaman doğrulayın
> güncel [MCP belirtimini](https://modelcontextprotocol.io/specification/2026-07-28/)
> ve [resmî güvenlik belgelerini](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> uygulamaya geçmeden önce.

## Özet

Belirteç doğrulaması, erişim kararları, durum sahipliği denetimleri ve içerik
incelemesi farklı sınırları korur. Bunların hiçbiri diğerlerinin yerini tutmaz.

## Sırada Ne Var?

- Önceki: [Güvenlik hızlı başvuru kılavuzu](./mcp-best-practices.md)
- İsteğe bağlı sonraki adım: [MCP Güvenlik Denetimleri](./mcp-security-controls.md)
- Şuraya dön: [Güvenlik Modülüne Genel Bakış](./README.md)
- Temel yolculuğa devam et: [Basit kimlik doğrulama](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->