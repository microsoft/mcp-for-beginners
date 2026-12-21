# MCP güvenlik kontrolleri

Bu ders şu belgeyi temel alır: [MCP Specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Seviye:** İleri düzey başvuru. **Tahmini süre:** Kurulum hariç 40 dakika.

**Ön koşullar:** Önce şu dersi tamamlayın: [güvenlik dersi](./README.md) ve şu belgeyi:
[güvenlik en iyi uygulamaları başvuru belgesi](./mcp-security-best-practices.md) .
Bir belirtecin **hedef kitlesi** belirtecin kullanılmasının amaçlandığı hizmeti tanımlar; **kapsamı** ise izin verilen
işlemi adlandırır. Aşağıdaki [ileri düzey terimler](./README.md#terms-for-the-advanced-references)
OAuth ve istek modeli terimlerini tanımlar. YAML blokları
çalıştırılabilir yapılandırmalar değil, açıklama amaçlı politikalardır.

## Öğrenme hedefleri

Bu başvuru belgesini okuduktan sonra şunları yapabileceksiniz:

- İstenen bir işlemi yetkilendirme, durum ve içerik işleme kontrolleriyle eşleştirmek.
- Bir kontrolün ne yaptığını ve nelerin bağımsız olarak doğrulanması gerektiğini belirlemek.

## Kontrolleri kullanma

İlk incelemeniz için 1–4. bölümleri okuyun: istek yetkilendirmesi, belirteçler, durum
ve güvenilmeyen içerik. Gerçek bir işlem seçin ve çağıranı, kaynağı, gerekli izni
ve doğrulama başarısız olduğunda ne olduğunu kaydedin.
5–9. bölümlerde daha karmaşık sistemlere yönelik ek proxy, yalıtım, tedarik zinciri ve operasyon
kontrolleri ele alınır.

**Kontrol:** Bir çağıranın geçerli bir belirteci ve başka bir kullanıcıya ait bir tanıtıcısı var.
Sunucu bu kullanıcının verilerini döndürebilir mi? Hayır. Kimliği doğrulanmış
çağıranın bu tanıtıcıyı kullanmaya yetkili olup olmadığını denetlemelidir; tahmin edilmesi zor bir tanıtıcı
sahipliğin kanıtı değildir. Açıklama amaçlı YAML'ı üretim yapılandırmasına kopyalamayın.

> **Geçerli standart:** Bu belge şu kaynakları yansıtır:
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> ve resmî belge olan
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Bu kontrollerin yanı sıra [geçerli yetkilendirme gereksinimlerini](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ve modülün [istek modeli ve OAuth kontrol listesini](./README.md#secure-the-current-request-model)
kullanın. Çalıştırılabilir [yetkilendirme örneği](./samples/cimd-dcr-auth/README.md)
modern HTTP sunumuyla SDK 2.4.0 kullanır.

## İstek sınırları

Her POST isteğini bağımsız olarak yetkilendirin. Ayrılmış istek başına alanları `_meta`
ve eşleşen `MCP-Protocol-Version`, `Mcp-Method`alanları ile geçerli
`Mcp-Name` başlıkları zorunlu tutun. Doğrulayın `Host` ve mevcut bir `Origin`başlığını da, bir
proxy arkasında da doğrulayın; iletilen başlıklara yalnızca açıkça güvenilen bir proxy'den geliyorsa güvenin.
MCP'de başlatma el sıkışması, oturum kimliği, GET olay uç noktası veya
oturum genelinde izin verme yoktur. `2026-07-28`.

Yetenekler için `server/discover` kullanın. Çağırana bağlı önbelleğe alınmış sonuçları
özel tutun. (`cacheScope: "private"`); `ttlMs` yalnızca güncellik ipucudur; yetkilendirmeyi atlama izni vermez.
Sonuçlar `resultType`kullanır; MRTR yeniden denemeleri
`inputResponses` ve opak `requestState` değerlerini taşır ve özgün çağrıyla aynı yetkilendirme
denetimlerinden geçmelidir. Hassas durumu kurcalamaya, farklı kullanıcılar arasında yeniden kullanıma, süresi dolmaya
ve yeniden oynatmaya karşı koruyun.

Model Context Protocol (MCP) hem geleneksel yazılım güvenliğini hem de yapay zekâya özgü tehditleri ele alan gelişmiş güvenlik kontrolleriyle önemli ölçüde olgunlaşmıştır. Bu belge, OWASP MCP Top 10 çerçevesiyle uyumlu, güvenli MCP uygulamalarına yönelik kapsamlı güvenlik kontrolleri sunar.

## 🏔️ Uygulamalı Güvenlik Eğitimi

Güvenliği uygulamaya yönelik pratik deneyim kazanmak için şu çalışmayı öneriyoruz: **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** - "güvenlik açığı → istismar → düzeltme → doğrulama" metodolojisini kullanarak Azure'daki MCP sunucularının güvenliğini sağlamaya yönelik kapsamlı, rehberli bir keşif.

Bu belgedeki tüm güvenlik kontrolleri şu kaynakla uyumludur: **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, Bu kılavuz, OWASP MCP Top 10 risklerine yönelik başvuru mimarileri ve Azure'a özgü uygulama yönergeleri sunar.

## **ZORUNLU Güvenlik Gereksinimleri**

### **MCP Specification'daki Kritik Yasaklar:**

> **YASAKTIR**: MCP sunucuları **KESİNLİKLE KABUL ETMEMELİDİR** MCP sunucusu için açıkça düzenlenmemiş belirteçleri
>
> **YASAKTIR**: MCP sunucuları **KESİNLİKLE KULLANMAMALIDIR** bir durum tanıtıcısına sahip olmayı kimlik doğrulama olarak
>
> **ZORUNLUDUR**: yetkilendirme uygulayan MCP sunucuları **MUTLAKA** gelen TÜM istekleri doğrulamalıdır
>
> **ZORUNLUDUR**: sabit bir üçüncü taraf istemci kimliği kullanan MCP proxy sunucuları
> **MUTLAKA** yetkilendirmeyi iletmeden önce her MCP istemcisinden onay almalıdır

---

## 1. **Kimlik Doğrulama ve Yetkilendirme Kontrolleri**

### **Harici Kimlik Sağlayıcı Entegrasyonu**

**MCP Specification `2026-07-28`** MCP sunucularının kimlik doğrulamayı
harici kimlik sağlayıcılarına devretmesine izin verir. HTTP
aktarımları için yetkilendirme her istek başına değerlendirilir; yerel stdio sunucuları kimlik bilgilerini
ortamlarından alır.

**Ele Alınan OWASP MCP Riski**: [MCP07 - Yetersiz Kimlik Doğrulama ve Yetkilendirme](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Güvenlik Avantajları:**
1. **Özel Kimlik Doğrulama Risklerini Azaltır**: Kimlik sağlayıcısını kendiniz uygulama ihtiyacını ortadan kaldırır; sunucunuz yine de belirteçleri doğrulamalı ve izinleri uygulamalıdır
2. **Kurumsal Düzeyde Güvenlik**: Gelişmiş güvenlik özelliklerine sahip Microsoft Entra ID gibi yerleşik kimlik sağlayıcılarından yararlanır
3. **Merkezi Kimlik Yönetimi**: Kullanıcı yaşam döngüsü yönetimini, erişim denetimini ve uyumluluk denetimini kolaylaştırır
4. **Çok Faktörlü Kimlik Doğrulama**: Kurumsal kimlik sağlayıcılarının MFA özelliklerinden yararlanır
5. **Koşullu Erişim İlkeleri**: Risk tabanlı erişim denetimlerinden ve uyarlanabilir kimlik doğrulamadan yararlanır

**Uygulama Gereksinimleri:**
- **İstemci Kaydı**: İstemci Kimliği Meta Veri Belgelerini veya
  ön kayıt yöntemini tercih edin; kullanımdan kaldırılmış Dinamik İstemci Kaydı'nı yalnızca
  uyumluluk için kullanın
- **Belirteç Hedef Kitle Doğrulaması**: Tüm belirteçlerin açıkça MCP sunucusu için düzenlendiğini doğrulayın
- **Düzenleyen Doğrulaması**: Belirteç düzenleyicisinin beklenen kimlik sağlayıcıyla eşleştiğini doğrulayın
- **İmza Doğrulaması**: Belirteç bütünlüğünün kriptografik olarak doğrulanması
- **Süre Sonu Uygulaması**: Belirteç ömrü sınırlarını kesin biçimde uygulayın
- **Kapsam Doğrulaması**: Belirteçlerin istenen işlemler için uygun izinleri içerdiğinden emin olun
- **Keşif**: RFC 9728 Korumalı Kaynak Meta Verilerini yayımlayın ve bunun
  URL'sini `WWW-Authenticate`alanında duyurun; yetkilendirme sunucusu meta verilerini
  doğrulanmamış bir belirteçten değil, kaynaktan keşfedin
- **Yetkilendirme kodu akışı**: PKCE'yi zorunlu tutun **S256'yı**, ve tam yönlendirme URI'larını kullanın; ayrıca
  RFC 8707'yi `resource` hem yetkilendirme hem de belirteç isteklerinde kullanın
- **Yanıt düzenleyicisi**: Varsa RFC 9207 `iss` değerini düzenleyiciyle tam olarak karşılaştırın
  yönlendirmeden önce kaydedin; duyurulmamış olsa bile. Sunucu desteği duyurmuşsa kodu değiştirmeden önce
  bu değerin eksik olmasını reddedin
- **Kimlik Bilgilerinin Bağlanması**: Kayıtları ve belirteçleri düzenleyiciye göre depolayın;
  yetkilendirme sunucuları değiştirildiğinde yeni bir kayıt alın
- **Meta veri getirme işlemleri**: CIMD ve/OAuth çıkış izin listelerini, çözümlenmiş adres
  doğrulamasını, yönlendirme yeniden doğrulamasını ve boyut/ile süre sınırlarını uygulayarak SSRF'yi önleyin

### **Yetkilendirme Mantığı Güvenliği**

**Kritik Kontroller:**
- **Kapsamlı Yetkilendirme Denetimleri**: Tüm yetkilendirme karar noktalarının düzenli güvenlik incelemeleri
- **Güvenli Varsayılanlar**: Yetkilendirme mantığı kesin bir karar veremediğinde erişimi reddedin
- **İzin Sınırları**: Farklı ayrıcalık düzeyleri ve kaynak erişimi arasında net ayrım
- **Denetim Günlüğü**: Güvenlik izleme için tüm yetkilendirme kararlarının eksiksiz kaydı
- **Düzenli Erişim İncelemeleri**: Kullanıcı izinlerinin ve ayrıcalık atamalarının belirli aralıklarla doğrulanması

## 2. **Belirteç Güvenliği ve Belirteç Aktarımını Önleme Kontrolleri**

**Ele Alınan OWASP MCP Riski**: [MCP01 - Belirteçlerin Kötü Yönetimi ve Gizli Bilgilerin Açığa Çıkması](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Belirteç Aktarımını Önleme**

**Belirteç aktarımı, kritik güvenlik riskleri nedeniyle** MCP Yetkilendirme Spesifikasyonu'nda açıkça yasaklanmıştır:

**Ele Alınan Güvenlik Riskleri:**
- **Kontrollerin Aşılması**: Hız sınırlama, istek doğrulama ve trafik izleme gibi temel güvenlik kontrollerini atlar
- **Hesap Verebilirlik Riski**: Hangi istemci ve aracının bir işlemi gerçekleştirdiğini belirsizleştirerek denetim ve olay incelemesini zorlaştırabilir
- **Proxy Tabanlı Veri Sızdırma**: Kötü niyetli kişilerin sunucuları yetkisiz veri erişimi için proxy olarak kullanmasını sağlar
- **Güven Sınırı İhlalleri**: Aşağı akış hizmetlerinin belirteç kaynaklarına ilişkin güven varsayımlarını bozar
- **Yanal Hareket**: Birden fazla hizmette ele geçirilen belirteçler, saldırının daha geniş alana yayılmasını sağlar

**Uygulama Kontrolleri:**
```yaml
Token Validation Requirements:
  audience_validation: MANDATORY
  issuer_verification: MANDATORY  
  signature_check: MANDATORY
  expiration_enforcement: MANDATORY
  scope_validation: MANDATORY
  
Token Lifecycle Management:
  rotation_frequency: "Short-lived tokens preferred"
  secure_storage: "Azure Key Vault or equivalent"
  transmission_security: "TLS 1.3 minimum"
  replay_protection: "Implemented via nonce/timestamp"
```

### **Güvenli Belirteç Yönetimi Kalıpları**

**En İyi Uygulamalar:**
- **Kısa Ömürlü Belirteçler**: Belirteçleri sık sık döndürerek maruz kalma süresini en aza indirin
- **Tam Zamanında Verme**: Belirteçleri yalnızca belirli işlemler için gerektiğinde verin
- **Güvenli Depolama**: Donanım güvenlik modülleri ((HSM'ler)) veya güvenli anahtar kasaları kullanın
- **Belirteç Bağlama**: Belirteç hedef kitlesini ve düzenleyicisini amaçlanan MCP
  kaynağı, istemcisi ve işlemi için doğrulayın
- **İzleme ve Uyarı**: Belirteçlerin kötüye kullanımını veya yetkisiz erişim örüntülerini gerçek zamanlı olarak saptayın

## 3. **Uygulama Durumu Güvenlik Kontrolleri**

### **Durum Tanıtıcısının Ele Geçirilmesini Önleme**

**Ele Alınan Saldırı Vektörleri:**
- **Tanıtıcı Tahmini**: Tahmin edilebilir tanımlayıcılar başka bir çağıranın durumunu açığa çıkarır
- **Kullanıcılar Arası Yeniden Kullanım**: Çalınan bir tanıtıcı farklı bir kimlikle kullanılır
- **Örtük Yetkilendirme**: Bir tanıtıcıya sahip olma yanlışlıkla
  erişim kanıtı olarak değerlendirilir

**Durum Tanıtıcısı Kontrolleri:**

```yaml
State Handle Generation:
  randomness_source: "Cryptographically secure RNG"
  entropy_bits: 128 # Minimum recommended
  format: "Base64url encoded"
  predictability: "MUST be non-deterministic"

State Binding:
  user_binding: "Bind server-side to the authenticated principal"
  authorization: "Recheck on every request"
  client_input: "Never trust a client-supplied user ID"
  
State Lifecycle:
  expiration: "Configurable timeout policies"
  rotation: "After privilege escalation events"
  invalidation: "Immediate on security events"
  cleanup: "Automated expired state removal"
```

**Aktarım Güvenliği:**
- **HTTPS'yi Zorunlu Tutma**: Uzak HTTP aktarımları için HTTPS'yi zorunlu tutun
- **Kimlik Bilgilerinin İşlenmesi**: Her HTTP isteğinde yetkilendirme bilgisini gönderin ve doğrulayın
- **stdio Yalıtımı**: Yerel stdio sunucularını işlem yalıtımı ve
  ortam kimlik bilgisi kontrolleriyle koruyun

### **Durumlu ve Durumsuz Kullanım Değerlendirmeleri**

MCP `2026-07-28` protokol katmanında durumsuzdur. Uygulamalar yine de
bir araç çağrısında açık bir tanıtıcı döndürerek ve sonraki çağrılarda
bunu sıradan bir bağımsız değişken olarak kabul ederek durum tutabilir.

- Durumu herhangi bir tek aktarım bağlantısından bağımsız olarak depolayın.
- Durum tanıtıcılarını sunucu tarafında kimliği doğrulanmış özneye bağlayın.
- Tanıtıcıyı taşıyıcı kimlik bilgisi olarak değil, ad olarak değerlendirin.
- Eski tanıtıcılar için süre sonu ve kurtarma davranışını tanımlayın.

## 4. **Yapay Zekâya Özgü Güvenlik Kontrolleri**

**Ele Alınan OWASP MCP Riskleri**:
- [MCP06 - Niyet Akışının Saptırılması](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - Araç Zehirleme](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - Komut Enjeksiyonu ve Yürütme](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **İstem Enjeksiyonuna Karşı Savunma**

**Microsoft Prompt Shields Entegrasyonu:**
```yaml
Detection Mechanisms:
  - "Advanced ML-based instruction detection"
  - "Contextual analysis of external content"
  - "Real-time threat pattern recognition"
  
Protection Techniques:
  - "Spotlighting trusted vs untrusted content"
  - "Delimiter systems for content boundaries"  
  - "Data marking for content source identification"
  
Integration Points:
  - "Azure Content Safety service"
  - "Real-time content filtering"
  - "Threat intelligence updates"
```

**Uygulama Kontrolleri:**

- **Girdi doğrulama**: Bağımsız değişkenler üzerinde şemaları ve iş kısıtlarını uygulayın;
  araç çıktılarını, alınan içerikleri ve meta verileri güvenilmeyen veri olarak değerlendirin; bunları asla
  talimat veya yetki olarak görmeyin
- **İçerik Sınırlarını Tanımlama**: Sistem talimatları ile kullanıcı içeriği arasında net ayrım
- **Talimat Hiyerarşisi**: Çakışan talimatlar için uygun öncelik kuralları
- **Çıktı İzleme**: Olası zararlı veya manipüle edilmiş çıktıların saptanması

### **Araç Zehirlenmesini Önleme**

**Araç Güvenliği Çerçevesi:**
```yaml
Tool Definition Protection:
  validation:
    - "Schema validation against expected formats"
    - "Content analysis for malicious instructions" 
    - "Parameter injection detection"
    - "Hidden instruction identification"
  
  integrity_verification:
    - "Cryptographic hashing of tool definitions"
    - "Digital signatures for tool packages"
    - "Version control with change auditing"
    - "Tamper detection mechanisms"
  
  monitoring:
    - "Real-time change detection"
    - "Behavioral analysis of tool usage"
    - "Anomaly detection for execution patterns"
    - "Automated alerting for suspicious modifications"
```

**Dinamik Araç Yönetimi:**
- **Onay İş Akışları**: Araç değişiklikleri için açık kullanıcı onayı
- **Geri Alma Özellikleri**: Önceki araç sürümlerine dönebilme
- **Değişiklik Denetimi**: Araç tanımı değişikliklerinin eksiksiz geçmişi
- **Risk Değerlendirmesi**: Araç güvenlik duruşunun otomatik olarak değerlendirilmesi

## 5. **Kafa Karışıklığına Uğramış Vekil Saldırısını Önleme**

### **OAuth Proxy Güvenliği**

**Saldırı Önleme Kontrolleri:**
```yaml
Client Registration:
  preferred_methods:
    - "Pre-registration when client and server have an existing relationship"
    - "Client ID Metadata Documents for clients without prior registration"
  compatibility_fallback:
    - "Dynamic Client Registration only when CIMD is unavailable"
    - "Consent bypass prevention mechanisms"  
    - "Cookie-based consent validation"
    - "Redirect URI strict validation"
    
  authorization_flow:
    - "PKCE implementation (OAuth 2.1)"
    - "State parameter validation"
    - "Authorization code binding"
    - "Nonce verification for ID tokens"
```

**Uygulama Gereksinimleri:**
- **İstemci Kaydı**: Ön kaydı veya İstemci Kimliği Meta Veri
  Belgelerini tercih edin; Dinamik İstemci Kaydı'nı uyumluluk için yedek yöntem olarak değerlendirin
- **Kullanıcı Onayını Doğrulama**: Sabit bir üçüncü taraf istemci
  kimliği kullanan MCP proxy'leri, yetkilendirmeyi iletmeden önce istemci başına onay almalıdır
- **Yönlendirme URI'sını Doğrulama**: Yönlendirme hedeflerini izin listesi tabanlı, katı bir yöntemle doğrulayın
- **Yetkilendirme Kodunu Koruma**: Tek kullanımlı ve kısa ömürlü kodlar kullanın
- **İstemci Kimliğini Doğrulama**: İstemci kimlik bilgilerini ve meta verilerini sağlam biçimde doğrulayın

## 6. **Araç Yürütme Güvenliği**

### **Kum Havuzu ve Yalıtım**

**Kapsayıcı Tabanlı Yalıtım:**
```yaml
Execution Environment:
  containerization: "Docker/Podman with security profiles"
  resource_limits:
    cpu: "Configurable CPU quotas"
    memory: "Memory usage restrictions"
    disk: "Storage access limitations"
    network: "Network policy enforcement"
  
  privilege_restrictions:
    user_context: "Non-root execution mandatory"
    capability_dropping: "Remove unnecessary Linux capabilities"
    syscall_filtering: "Seccomp profiles for syscall restriction"
    filesystem: "Read-only root with minimal writable areas"
```

**İşlem Yalıtımı:**
- **Ayrı İşlem Bağlamları**: Her araç yürütmesini yalıtılmış işlem alanında çalıştırın
- **İşlemler Arası İletişim**: Doğrulama içeren güvenli IPC mekanizmaları kullanın
- **İşlem İzleme**: Çalışma zamanı davranış analizi ve anormallik saptama
- **Kaynak Sınırlandırması**: CPU, bellek ve G/Ç için katı sınırlar/işlemleri

### **En Az Ayrıcalık İlkesini Uygulama**

**İzin Yönetimi:**
```yaml
Access Control:
  file_system:
    - "Minimal required directory access"
    - "Canonicalize paths and enforce a filesystem jail, including symlinks"
    - "Read-only access where possible"
    - "Temporary file cleanup automation"
    
  network_access:
    - "Explicit allowlist for external connections"
    - "DNS resolution restrictions" 
    - "Port access limitations"
    - "SSL/TLS certificate validation"
  
  system_resources:
    - "No administrative privilege elevation"
    - "Limited system call access"
    - "No hardware device access"
    - "Restricted environment variable access"
```

## 7. **Tedarik Zinciri Güvenlik Kontrolleri**

**Ele Alınan OWASP MCP Riski**: [MCP04 - Yazılım Tedarik Zinciri Saldırıları ve Bağımlılıkların Kurcalanması](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Bağımlılık Doğrulaması**

**Kapsamlı Bileşen Güvenliği:**
```yaml
Software Dependencies:
  scanning: 
    - "Automated vulnerability scanning (GitHub Advanced Security)"
    - "License compliance verification"
    - "Known vulnerability database checks"
    - "Malware detection and analysis"
  
  verification:
    - "Package signature verification"
    - "Checksum validation"
    - "Provenance attestation"
    - "Software Bill of Materials (SBOM)"

AI Components:
  model_verification:
    - "Model provenance validation"
    - "Training data source verification" 
    - "Model behavior testing"
    - "Adversarial robustness assessment"
  
  service_validation:
    - "Third-party API security assessment"
    - "Service level agreement review"
    - "Data handling compliance verification"
    - "Incident response capability evaluation"
```

### **Sürekli İzleme**

**Tedarik Zinciri Tehdidi Tespiti:**
- **Bağımlılık Sağlığı İzleme**: Tüm bağımlılıkların güvenlik sorunları açısından sürekli değerlendirilmesi
- **Tehdit İstihbaratı Entegrasyonu**: Ortaya çıkan tedarik zinciri tehditlerine ilişkin gerçek zamanlı güncellemeler
- **Davranış Analizi**: Harici bileşenlerde olağandışı davranışların saptanması
- **Otomatik Yanıt**: Ele geçirilen bileşenlerin derhal etkisiz hâle getirilmesi

## 8. **İzleme ve Tespit Kontrolleri**

**Ele Alınan OWASP MCP Riski**: [MCP08 - Denetim ve Telemetri Eksikliği](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Güvenlik Bilgileri ve Olay Yönetimi (SIEM)**

**Kapsamlı Günlük Kaydı Stratejisi:**
```yaml
Authentication Events:
  - "All authentication attempts (success/failure)"
  - "Token issuance and validation events"
  - "Application state handle creation, expiry, and revocation"
  - "Authorization decisions and policy evaluations"

Tool Execution:
  - "Tool name and authorization outcome, with sensitive parameters redacted"
  - "Execution duration and resource usage"
  - "Content analysis outcome without raw sensitive output"
  - "Error conditions and exception handling"

Security Events:
  - "Potential prompt injection attempts"
  - "Tool poisoning detection events"
  - "Cross-principal state handle use"
  - "Unusual access patterns and anomalies"
```

### **Gerçek Zamanlı Tehdit Algılama**

**Davranışsal Analitik:**
- **Kullanıcı Davranışı Analitiği (UBA)**: Olağandışı kullanıcı erişim örüntülerinin algılanması
- **Varlık Davranışı Analitiği (EBA)**: MCP sunucusu ve araç davranışlarının izlenmesi
- **Makine Öğrenimiyle Anomali Algılama**: Güvenlik tehditlerinin yapay zekâ destekli olarak belirlenmesi
- **Tehdit İstihbaratı Korelasyonu**: Gözlemlenen etkinliklerin bilinen saldırı örüntüleriyle eşleştirilmesi

## 9. **Olay Müdahalesi ve Kurtarma**

### **Otomatik Müdahale Yetenekleri**

**Anında Müdahale Eylemleri:**
```yaml
Threat Containment:
  access_containment:
    - "Revoke affected credentials and application state handles"
    - "Account lockout procedures"
    - "Access privilege revocation"
  
  system_isolation:
    - "Network segmentation activation"
    - "Service isolation protocols"
    - "Communication channel restriction"

Recovery Procedures:
  credential_rotation:
    - "Automated token refresh"
    - "API key regeneration"
    - "Certificate renewal"
  
  system_restoration:
    - "Clean state restoration"
    - "Configuration rollback"
    - "Service restart procedures"
```

### **Adli İnceleme Yetenekleri**

**Soruşturma Desteği:**
- **Denetim İzinin Korunması**: Kriptografik bütünlüğe sahip, değiştirilemez günlük kaydı
- **Kanıt Toplama**: İlgili güvenlik yapıtlarının otomatik olarak toplanması
- **Zaman Çizelgesinin Yeniden Oluşturulması**: Güvenlik olaylarına yol açan olayların ayrıntılı sıralaması
- **Etki Değerlendirmesi**: İhlalin kapsamının ve verilerin açığa çıkmasının değerlendirilmesi

## **Temel Güvenlik Mimarisi İlkeleri**

### **Derinlemesine Savunma**
- **Birden Fazla Güvenlik Katmanı**: Güvenlik mimarisinde tek hata noktası bulunmaması
- **Yedekli Denetimler**: Kritik işlevler için örtüşen güvenlik önlemleri
- **Hata Durumunda Güvenli Mekanizmalar**: Sistemler hatalarla veya saldırılarla karşılaştığında güvenli varsayılanların kullanılması

### **Sıfır Güven Uygulaması**
- **Asla Güvenme, Her Zaman Doğrula**: Tüm varlıkların ve isteklerin sürekli doğrulanması
- **En Az Ayrıcalık İlkesi**: Tüm bileşenlere asgari erişim haklarının verilmesi
- **Mikro Bölümlendirme**: Ayrıntılı ağ ve erişim denetimleri

### **Sürekli Güvenlik Gelişimi**
- **Tehdit Ortamına Uyum**: Ortaya çıkan tehditleri ele almak için düzenli güncellemeler
- **Güvenlik Denetimlerinin Etkinliği**: Denetimlerin sürekli değerlendirilmesi ve iyileştirilmesi
- **Belirtim Uyumluluğu**: Gelişen MCP güvenlik standartlarıyla uyum

---

## **Uygulama Kaynakları**

### **Resmî MCP Belgeleri**
- [MCP Belirtimi (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP Güvenlik En İyi Uygulamaları](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP Yetkilendirme Belirtimi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP Güvenlik Kaynakları**
- [OWASP MCP Azure Güvenlik Kılavuzu](https://microsoft.github.io/mcp-azure-security-guide/) - Azure uygulamasını da içeren kapsamlı OWASP MCP İlk 10 listesi
- [OWASP MCP İlk 10](https://owasp.org/www-project-mcp-top-10/) - Resmî OWASP MCP güvenlik riskleri
- [MCP Güvenlik Zirvesi Atölyesi (Sherpa)](https://azure-samples.github.io/sherpa/) - Azure üzerinde MCP için uygulamalı güvenlik eğitimi

### **Microsoft Güvenlik Çözümleri**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure İçerik Güvenliği](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Gelişmiş Güvenlik](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Güvenlik Standartları**
- [OAuth 2.0 Güvenlik En İyi Uygulamaları (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [Büyük Dil Modelleri için OWASP İlk 10](https://genai.owasp.org/)
- [NIST Siber Güvenlik Çerçevesi](https://www.nist.gov/cyberframework)

---

> **Önemli:** Bu güvenlik denetimleri MCP Belirtimini yansıtır
> `2026-07-28`. Standartlar gelişmeye devam ettiğinden, her zaman
> [güncel resmî belgelere](https://modelcontextprotocol.io/specification/2026-07-28/)
> göre doğrulama yapın.

## Önemli Nokta

Her güven sınırı için denetimler seçin, ardından uygulamayı doğrulayın;
örnek ilke listeleri, uygulamaya koymanın yerini tutmaz.

## Sırada Ne Var

- Önceki: [MCP güvenlik en iyi uygulamaları](./mcp-security-best-practices.md)
- Geri dön: [Güvenlik dersi](./README.md)
- Temel yolculuğa devam edin: [Basit kimlik doğrulama](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->