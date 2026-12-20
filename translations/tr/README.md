# Yeni Başlayanlar için Model Context Protocol (MCP) rehberi

![MCP-for-beginners](../../translated_images/tr/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub katkıda bulunanları](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub sorunları](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub pull request'leri](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![PR'lere katkınızı bekliyoruz](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP en iyiler listesi](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub izleyicileri](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub çatalları](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub yıldızları](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Bu açık kaynaklı müfredat, Model Context Protocol'ün temellerini (MCP) .NET'te gerçek dünya ve diller arası örneklerle (C#), Java, TypeScript, JavaScript, Rust ve Python üzerinden tanıtır. Geliştiriciler için tasarlanmıştır ve ilk istek tabanlı sunucunuzdan keşif, yetkilendirme, test, dağıtım, yönlendirme ve ölçeklendirmeye kadar modüler, ölçeklenebilir ve güvenli yapay zekâ iş akışları oluşturmaya yönelik pratik tekniklere odaklanır.

## Öğrenecekleriniz

- MCP ana bilgisayarlarını, istemcilerini, sunucularını ve bunların yeteneklerini açıklayın.
- MCP'nin durumsuz, istek tabanlı modelinin nasıl çalıştığını açıklayın: kurulacak bir oturum yoktur, sunucular kendilerini `server/discover`ile tanımlar ve her istek kendi meta verilerini taşır.
- Bir MCP sunucusu oluşturup test edin ve bir istemci bağlayın.
- MCP uygulamalarında güvenlik uygulamalarını hayata geçirin.
- MCP'yi pratik projelerde kullanın ve gelişmiş kalıpları keşfedin.

## Hızlı başlangıç

Temel programlama bilgisine, [Git'e](https://git-scm.com/downloads), [Visual Studio Code'a](https://code.visualstudio.com/)ve [Node.js 26.14.0 LTS'ye](https://nodejs.org/dist/v26.14.0/)ihtiyacınız olacak; npm de buna dahildir.

1. Depoyu klonlayın ve VS Code'da açın:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Çeviriler olmadan indirmek için [Çok dilli destek](#multi-language-support).
2. TypeScript ilk sunucu örneğini [yükleyip derleyin](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Örnekte açıklandığı gibi `npm run inspector` çalıştırın. Yamalanmış Inspector 2.18.0 sürümünü kullanın, modern protokolü seçin, bağlanın ve `add` komutunu `1` ve `2`ile çağırın; sonuç `3`olmalıdır. Araç ve 2.17.0 güvenlik duyurusu [Inspector kılavuzunda](./03-GettingStarted/13-mcp-inspector/README.md) açıklanmaktadır.

   Inspector paketi kayıt defterinizde yoksa [kaynaktan derleme talimatlarını](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)uygulayın, ardından örnek dizininden bu komutu çalıştırıp `<inspector-cli-path>` yerine derlenen CLI yolunu yazın:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. adımda [ilk sunucu dersine](./03-GettingStarted/01-first-server/README.md) ve [öğrenme yolculuğuna](#your-learning-journey)devam edin. Başka bir dil kullanmak için bir [hesap makinesi örneği](#basic-mcp-calculator-samples)seçin; örneğin [Python hesap makinesi](./03-GettingStarted/samples/python/README.md).

## MCP sürümü

Bu müfredat şu sürümü hedefler: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP, tarihe dayalı protokol sürümleri kullanır; ayrıntılar için bkz. [belirtim sürüm oluşturma](https://modelcontextprotocol.io/specification/versioning) ve [MCP'deki yenilikler](./01-CoreConcepts/mcp-2026-07-28.md) .

Sürüm `2026-07-28` el sıkışma işlemini ve `initialize` protokol oturumunu kaldırır. Bir aracı çağırmadan önce oturum açmanız gerekmez: her istek protokol sürümünü ve istemci yeteneklerini içerir; istemci, bir sunucunun neleri desteklediğini öğrenmek için önce `Mcp-Session-Id` çağrısını yapabilir. Uygulamalar kendi durumlarını yine de koruyabilir; MCP yalnızca protokolün bu durumu taşımasını gerektirmez. Eski davranışı bilerek koruyan dersler, bunu eski sürüm olarak işaretler. `server/discover` Uygulamalar kendi durumlarını yine de koruyabilir; MCP yalnızca protokolün bu durumu taşımasını gerektirmez. Eski davranışı bilerek koruyan dersler, bunu eski sürüm olarak işaretler.

## Mevcut durum

4 Aralık 2026 itibarıyla, 00-12 modüllerindeki dersler ve birinci taraf örnekleri MCP'yi hedeflemektedir `2026-07-28`. Derslerde adı geçen harici sunucular, ana bilgisayarlar ve sağlayıcılar başka revizyonları destekleyebilir.

- **Otomatik kontroller:** « [Örnek doğrulama iş akışı](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([tanımı](../../.github/workflows/samples-ci.yml)) şu tarihte 60 işi başarıyla tamamladı: `main` şu işlemde `7977ad14`; koşullu bir iş atlandı. Rust, Java, JavaScript ve TypeScript, .NET ve Python'u kapsar. Bazı işler birden fazla örneği kapsayan ortak test paketleridir. Sonraki değişiklikler kendi pull request'lerinde doğrulanır.
- **Kontrollerin kanıtlamadıkları:** Çevrimdışı derlemeler ve testler çalıştırırlar. Derslerdeki her kod parçacığını çalıştırmazlar ve canlı model veya bulut sağlayıcılarını, oturum açma akışlarını ya da grafik araçlarını sınamazlar. Kendi hesaplarınızı veya kaynaklarınızı gerektiren adımlar için her dersin ön koşullarına bakın.
- **Ayrıntılar ve geçmiş:** « [değişiklik günlüğü](./changelog.md) müfredat değişikliklerini tarihe göre listeler. « [düzeltme raporu](./REMEDIATION_REPORT.md) doğrulamanın kapsamını ve kalan eksikleri kaydeder; « [denetim raporu](./AUDIT_REPORT.md) 2 Aralık tarihli geçmiş temel kayıttır.
- **Çeviriler:** Yalnızca İngilizce dosyalar elle güncellenir. Çevrilmiş kopyalar oluşturulur ve en son İngilizce değişikliklerin gerisinde kalabilir.

## Öğrenme yolculuğunuz

Bu aşamaları sırayla izleyin veya bir konu seçmek için müfredat tablosunu kullanın.

1. **Anlayın:** Şununla başlayın: [giriş](./00-Introduction/README.md) ve [temel kavramlar](./01-CoreConcepts/README.md).
2. **Oluşturun:** Bir [ilk sunucu](./03-GettingStarted/01-first-server/README.md), [istemcisi](./03-GettingStarted/02-client/README.md), ve [LLM istemcisi](./03-GettingStarted/03-llm-client/README.md). Ardından şunları keşfedin: [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)ve [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). İsteğe bağlı olarak [Foundry Toolkit'i](./03-GettingStarted/07-aitk/README.md) ve diğer [MCP ana bilgisayarlarını](./03-GettingStarted/12-mcp-hosts/README.md).
3. **güvenceye alın:** Şunları inceleyin: [güvenlik](./02-Security/README.md), [basit kimlik doğrulama](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)ve [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Uygulayın:** Şunları keşfedin: [test](./03-GettingStarted/08-testing/README.md), [dağıtım](./03-GettingStarted/09-deployment/README.md), [pratik uygulama](./04-PracticalImplementation/README.md), [en iyi uygulamalar](./08-BestPractices/README.md)ve [vaka incelemeleri](./09-CaseStudy/README.md).
5. **Daha ileri gidin:** Kalanlar arasından seçim yapın: [ileri düzey konular](./05-AdvancedTopics/README.md), [topluluk katkıları](./06-CommunityContributions/README.md), [erken benimseme dersleri](./07-LessonsfromEarlyAdoption/README.md), [atölye çalışması](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [veritabanı laboratuvarları](./11-MCPServerHandsOnLabs/README.md)ve [araçlar](./12-tooling/README.md). İsteğe bağlı olarak şunları keşfedin: [ileri düzey sunucu kullanımı](./03-GettingStarted/10-advanced/README.md), [MRTR istemi](./05-AdvancedTopics/mcp-protocol-features/README.md)ve [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## Tam müfredat

Süreler ölçülmüş değil, yaklaşık planlama tahminleridir; kurulum, indirmeler ve bulut hazırlığı dahil değildir. İndeksler gezinme içindir; ek süre gerektiren dersler değildir. **Başlangıç düzeyi** MCP deneyimi olmadığını varsayar; **orta düzey** yerel bir araç oluşturabildiğinizi varsayar; **ileri düzey** bir aracı güvenceye alıp test edebildiğinizi varsayar. Bağlantısı verilen her dersin kendi ön koşulları vardır.

| Modül | Konu | Açıklama | Bağlantı | Düzey | Tahmini süre |
|--------|-------|-------------|------|-------|----------------|
| 00 | MCP'ye Giriş | Model Context Protocol'e ve yapay zekâ işlem hatlarındaki önemine genel bakış | [Daha fazla bilgi](./00-Introduction/README.md) | Başlangıç düzeyi | 20–40 dk |
| 0.1 | MCP sözlüğü | Ana bilgisayarlar, istemciler, sunucular, keşif, yetkilendirme ve diğer temel terimlerin sade dille tanımları | [Sözlük](./00-Introduction/glossary.md) | Başlangıç düzeyi | Başvuru |
| 01 | Temel Kavramların Açıklaması | Temel MCP kavramlarının derinlemesine incelenmesi | [Daha fazla bilgi](./01-CoreConcepts/README.md) | Başlangıç düzeyi | 20–40 dk |
| 1.1 | MCP'deki Yenilikler (2026-07-28) | Durumsuz protokol, Extensions çerçevesi ve mevcut belirtimdeki özellik kullanımdan kaldırmaları | [Kılavuz](./01-CoreConcepts/mcp-2026-07-28.md) | Başlangıç düzeyi | 20–40 dk |
| 02 | MCP'de Güvenlik | Güvenlik tehditleri ve en iyi uygulamalar; kurumsal kontrol listeleri isteğe bağlıdır | [Daha fazla bilgi](./02-Security/README.md) | Başlangıç düzeyi | 20–40 dk |
| 2.1 | CIMD ve DCR Yetkilendirmesi | Korumalı bir MCP sunucusu kullanarak tercih edilen CIMD kaydını, kullanımdan kaldırılmış DCR yedek yöntemiyle karşılaştırın | [Örnek](./02-Security/samples/cimd-dcr-auth/README.md) | İleri düzey | 60–120 dk |
| 03 | MCP'ye Başlarken | Ortam kurulumu, temel sunucular/istemciler, tümleştirme | [Daha fazla bilgi](./03-GettingStarted/README.md) | Başlangıç düzeyi | Gezinme |
| 3.1 | İlk Sunucu | İlk MCP sunucunuzu oluşturun | [Kılavuz](./03-GettingStarted/01-first-server/README.md) | Başlangıç düzeyi | 45–90 dk |
| 3.2 | İlk İstemci | Temel bir MCP istemcisi geliştirin | [Kılavuz](./03-GettingStarted/02-client/README.md) | Başlangıç düzeyi | 45–90 dk |
| 3.3 | LLM'li İstemci | Büyük dil modellerini tümleştirin | [Kılavuz](./03-GettingStarted/03-llm-client/README.md) | Başlangıç düzeyi | 45–90 dk |
| 3.4 | VS Code Tümleştirmesi | MCP sunucularını VS Code'da kullanın | [Kılavuz](./03-GettingStarted/04-vscode/README.md) | Başlangıç düzeyi | 45–90 dk |
| 3.5 | stdio Sunucusu | stdio aktarımını kullanan sunucular oluşturun | [Kılavuz](./03-GettingStarted/05-stdio-server/README.md) | Başlangıç düzeyi | 45–90 dk |
| 3.6 | HTTP Akışı | MCP'de HTTP akışını uygulayın | [Kılavuz](./03-GettingStarted/06-http-streaming/README.md) | Başlangıç düzeyi | 45–90 dk |
| 3.7 | Microsoft Foundry Toolkit | Microsoft Foundry Toolkit'i MCP ile kullanın | [Kılavuz](./03-GettingStarted/07-aitk/README.md) | Başlangıç düzeyi | 45–90 dk |
| 3.8 | Test | MCP sunucu uygulamanızı test edin | [Kılavuz](./03-GettingStarted/08-testing/README.md) | Orta düzey | 45–90 dk |
| 3.9 | Dağıtım | MCP sunucularını üretim ortamına dağıtın | [Kılavuz](./03-GettingStarted/09-deployment/README.md) | Orta düzey | 60–120 dk |
| 3.10 | İleri düzey sunucu kullanımı | İleri düzey özelliklerden yararlanmak ve mimariyi iyileştirmek için gelişmiş sunucuları kullanın | [Kılavuz](./03-GettingStarted/10-advanced/README.md) | İleri düzey | 60–120 dk |
| 3.11 | Basit kimlik doğrulama | Kimlik doğrulamayı en baştan ve RBAC'yi anlatan bir bölüm | [Kılavuz](./03-GettingStarted/11-simple-auth/README.md) | Orta düzey | 60–120 dk |
| 3.12 | MCP Ana Bilgisayarları | Claude Desktop, Cursor, Cline ve diğer MCP ana bilgisayarlarını yapılandırın | [Kılavuz](./03-GettingStarted/12-mcp-hosts/README.md) | Başlangıç düzeyi | 45–90 dk |
| 3.13 | MCP Inspector | Inspector aracıyla MCP sunucularında hata ayıklayın ve test edin | [Kılavuz](./03-GettingStarted/13-mcp-inspector/README.md) | Başlangıç düzeyi | 30–45 dk |
| 3.14 | Kullanıcıya veya modele sorun (taşındı) | Eski yer imleri için tutuldu: 3.18'de kullanıcıya, 5.6 veya 3.3'te modele sorun | [Şimdi nereye gitmeli](./03-GettingStarted/14-sampling/README.md) | Başvuru | 5 dk |
| 3.15 | MCP Apps | MCP Apps oluşturun | [Kılavuz](./03-GettingStarted/15-mcp-apps/README.md) | İleri düzey | 60–120 dk |
| 3.16 | Foundry Toolbox nedir? | **İsteğe bağlı – bulut gerektirir.** Microsoft Foundry araç kutusundaki araçları MCP Inspector ve Python ile listeleyin; Azure gerektirir (ücretli kaynaklar) | [Kılavuz](./03-GettingStarted/16-foundry-toolbox/README.md) | Orta düzey | 30–45 dk |
| 3.17 | Durumsuz istekler ve açık tanıtıcılar | Keşif, meta veriler, çağırana bağlı sepetler ve round-robin yönlendirme arkasında iki çoğaltma; Python, TypeScript, C#, ayrıca temel alışveriş akışının Java ve Rust bağlantı noktaları | [Kılavuz](./03-GettingStarted/17-stateless-core/README.md) | Orta | 45–60 dk |
| 3.18 | Birden çok gidiş-dönüş gerektiren kullanıcı girdisi | Elicitation, açık rıza, korumalı devam durumu ve güvenli yeniden denemeler; URL modu, kimlik bilgilerini açığa çıkarmadan tarayıcıda istek sorar; Python, TypeScript, C#, ayrıca Java URL modu uyumluluk istemcisi | [Kılavuz](./03-GettingStarted/18-multi-round-trip/README.md) | Orta | 45–60 dk |
| 3.19 | Abonelikler ve değişiklik olayları | Değişiklikleri dinleyin, onaylayın, filtreleyin, akış kesildiğinde yeniden dinleyin ve işlem anahtarıyla yinelenen yeniden denemeleri ayıklayın; Python | [Kılavuz](./03-GettingStarted/19-subscriptions/README.md) | Orta | 30–45 dk |
| 3.20 | Kasım ayındaki bir eşe geçiş yapın | Eski ve yeni eşleri yoklayın, yalnızca izin verildiğinde geri dönüş yapın ve yetkilendirme hatasında asla geri dönmeyin; hangi sürümün çalıştığını bir ağ iziyle kanıtlayın; Python laboratuvarı ve Python, TypeScript, C için geçiş kartları#, Java ve Rust | [Kılavuz](./03-GettingStarted/20-migrate-legacy-peer/README.md) | İleri | 60–75 dk |
| 04 | Uygulamalı Gerçekleştirme | SDK'ler, hata ayıklama, test, yeniden kullanılabilir istem şablonları | [Daha fazla bilgi](./04-PracticalImplementation/README.md) | Orta | 60–120 dk |
| 4.1 | Sayfalandırma | İmleç tabanlı sayfalandırmayla büyük sonuç kümelerini işleyin | [Kılavuz](./04-PracticalImplementation/pagination/README.md) | Orta | 45–90 dk |
| 4.2 | Önbelleğe alma | Bir kiracının verilerini başkalarıyla paylaşmadan kataloğu önbelleğe alın: `ttlMs`, `cacheScope`, yetkilendirme bağlamı başına özel önbellekler ve değişiklik durumunda geçersiz kılma | [Kılavuz](./04-PracticalImplementation/caching/README.md) | Orta | 30–45 dk |
| 05 | MCP'de İleri Konular | Çok modlu yapay zekâ, ölçeklendirme, kurumsal kullanım | [Daha fazla bilgi](./05-AdvancedTopics/README.md) | İleri | Gezinme |
| 5.1 | Azure Entegrasyonu | MCP'nin Azure ile Entegrasyonu | [Kılavuz](./05-AdvancedTopics/mcp-integration/README.md) | İleri | 60–120 dk |
| 5.2 | Çok modluluk | Birden fazla modla çalışma | [Kılavuz](./05-AdvancedTopics/mcp-multi-modality/README.md) | İleri | 60–120 dk |
| 5.3 | OAuth2 Demosu | OAuth2 kimlik doğrulamasını uygulama | [Kılavuz](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Orta | 60–120 dk |
| 5.4 | Açık bağlam | Bağımsız değişkenleri, kaynak URI'lerini ve sunucunun oluşturduğu tanıtıcıları kullanın; eski Roots, MCP'de kullanımdan kaldırılmıştır `2026-07-28` | [Kılavuz](./05-AdvancedTopics/mcp-root-contexts/README.md) | İleri | 60–120 dk |
| 5.5 | Yönlendirme | MCP yönlendirme stratejileri | [Kılavuz](./05-AdvancedTopics/mcp-routing/README.md) | İleri | 60–120 dk |
| 5.6 | Bir modeli doğrudan çağırma | Maliyet sınırları ve ayrı izinle doğrudan bir model sağlayıcısıyla içerik oluşturun; eski Sampling, MCP'de kullanımdan kaldırılmıştır `2026-07-28` | [Kılavuz](./05-AdvancedTopics/mcp-sampling/README.md) | İleri | 60–120 dk |
| 5.7 | Ölçeklendirme | MCP uygulamalarını ölçeklendirme | [Kılavuz](./05-AdvancedTopics/mcp-scaling/README.md) | İleri | 60–120 dk |
| 5.8 | Güvenlik | İleri düzey güvenlik konuları | [Kılavuz](./05-AdvancedTopics/mcp-security/README.md) | İleri | 60–120 dk |
| 5.9 | Web'de Arama | Web arama özelliklerini uygulama | [Kılavuz](./05-AdvancedTopics/web-search-mcp/README.md) | İleri | 60–120 dk |
| 5.10 | Gerçek Zamanlı Akış | Gerçek zamanlı akış işlevselliği oluşturma | [Kılavuz](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | İleri | 60–120 dk |
| 5.11 | Gerçek Zamanlı Arama | Gerçek zamanlı arama uygulama | [Kılavuz](./05-AdvancedTopics/mcp-realtimesearch/README.md) | İleri | 60–120 dk |
| 5.12 | Entra ID Kimlik Doğrulaması | Microsoft Entra ID ile kimlik doğrulama | [Kılavuz](./05-AdvancedTopics/mcp-security-entra/README.md) | Orta | 60–120 dk |
| 5.13 | Foundry Entegrasyonu | Microsoft Foundry ile entegrasyon | [Kılavuz](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | İleri | 60–120 dk |
| 5.14 | Bağlam Mühendisliği | Etkili bağlam mühendisliği teknikleri | [Kılavuz](./05-AdvancedTopics/mcp-contextengineering/README.md) | İleri | 60–120 dk |
| 5.15 | MCP Özel Aktarımı | Özel aktarım uygulamaları | [Kılavuz](./05-AdvancedTopics/mcp-transport/README.md) | İleri | 60–120 dk |
| 5.16 | Protokol Özellikleri | İlerleme bildirimleri, iptal, kaynak şablonları | [Kılavuz](./05-AdvancedTopics/mcp-protocol-features/README.md) | İleri | 60–120 dk |
| 5.17 | Hasmane Çoklu Aracı Akıl Yürütme | İki aracı, paylaşılan MCP araçlarını kullanarak karşıt görüşleri savunur; bir hakem aracı tarafından değerlendirilir | [Kılavuz](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | İleri | 60–120 dk |
| 5.18 | Foundry Toolbox ile Barındırılan Aracı | **İsteğe bağlı – bulut gerekir.** Foundry toolbox kullanan Python veya .NET barındırılan aracı; çağıran tarafında onay denetimi, sürüm sabitleme ve araç araması içerir; Azure gerekir (ücretli kaynaklar) | [Kılavuz](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | İleri | 60–90 dk |
| 5.19 | Beta uzantıları | **Seçmeli.** Skills, Server Cards ve Events'i yaşam döngüsü aşamasına göre karşılaştırın; yerel bir yoklama modu Events fikstürü çalıştırın | [Kılavuz](./05-AdvancedTopics/mcp-beta-extensions/README.md) | İleri | 45–60 dk |
| 5.20 | Tasks uzantısı | Vaat değil, görev döndürün: katılın, yoklayın, girdi sağlayın, iptal edin ve yeniden başlatmanın ardından sürdürün (Beta uzantısı); Python, C# | [Kılavuz](./05-AdvancedTopics/mcp-tasks/README.md) | İleri | 60–75 dk |
| 5.21 | Ağ geçidi ilkesi | Ağ geçidinin gerçekten ilettiği isteği yetkilendirin: yönlendirmeyi ve `Mcp-Param-*` üst bilgileri gövdeyle karşılaştırın, belirteçten yetkilendirme yapın, kapsamları yükseltin, W3C izleme bağlamını iletin ve kaybolan yazma işlemlerini güvenli biçimde yeniden deneyin; Python, TypeScript; isteğe bağlı APIM ilkesi | [Kılavuz](./05-AdvancedTopics/mcp-gateway-policy/README.md) | İleri | 75–90 dk |
| 5.22 | Kurumsal kimlik doğrulaması (seçmeli) | Bu belirteci kim düzenledi ve kimin için? Kullanıcı yetkilendirmesini, istemci kimlik bilgilerini (M2M) ve Enterprise-Managed Authorization ID-JAG alışverişini yalnızca yerel düzenleyicilerle, düzenleyiciye ve hedef kitleye göre karşılaştırın; Python, TypeScript | [Kılavuz](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | İleri | 60–90 dk |
| 06 | Topluluk Katkıları | MCP ekosistemine nasıl katkıda bulunulur | [Kılavuz](./06-CommunityContributions/README.md) | Orta | 20–40 dk |
| 6.1 | Keşif, güven anlamına gelmez | Bir kayıt defteri girdisini doğrulayın, araç tanımlarını sabitleyin ve keşfi izinlerden ayrı tutun | [Kılavuz](./06-CommunityContributions/discover-vs-trust/README.md) | Orta | 45–60 dk |
| 07 | Erken Benimsemeden Çıkarılan Dersler | Gerçek dünyadaki uygulama öyküleri | [Kılavuz](./07-LessonsfromEarlyAdoption/README.md) | Orta | 20–40 dk |
| 7.1 | Microsoft MCP sunucuları | Microsoft MCP sunucusu örneklerini keşfedin | [Kılavuz](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Orta | 20–40 dk |
| 08 | MCP için En İyi Uygulamalar | Performans, hata toleransı, dayanıklılık | [Kılavuz](./08-BestPractices/README.md) | Orta | 20–40 dk |
| 8.1 | Güvenilirlik sidecar'ları | Güvenilirlik kalıplarını keşfedin | [Kılavuz](./08-BestPractices/reliability-sidecars/README.md) | Orta | 60–120 dk |
| 8.2 | Araç tasarımı | Modelin seçebileceği ve istemcinin güvenebileceği araçlar tasarlayın: yapılandırılmış sonuçlar, şema sınırları, sabitlenmiş tanımlar | [Kılavuz](./08-BestPractices/tool-design/README.md) | Orta | 60–90 dk |
| 09 | MCP Örnek Olayları | Uygulamaya yönelik örnekler | [Kılavuz](./09-CaseStudy/README.md) | Orta | 20–40 dk |
| 9.1 | Dokümantasyon MCP örnek olayı | Bir dokümantasyon sunucusu senaryosunu keşfedin | [Kılavuz](./09-CaseStudy/docs-mcp/README.md) | Orta | 45–90 dk |
| 10 | Uygulamalı Atölye | Microsoft Foundry Toolkit ile MCP Sunucusu Oluşturma | [Atölye](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Orta | Gezinme |
| 10.1 | Modeller ve aracılar | Modelleri ve aracıları keşfedin | [Laboratuvar 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Orta | 45–90 dk |
| 10.2 | Tarayıcı aracısı | Bir tarayıcı aracısını bağlayın | [Laboratuvar 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Orta | 45–90 dk |
| 10.3 | Hava durumu sunucusu | Bir hava durumu sunucusu oluşturun | [Laboratuvar 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Orta | 45–90 dk |
| 10.4 | Geliştirme iş akışı | Git ve düzenleyici iş akışını otomatikleştirin | [Laboratuvar 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Orta | 45–90 dk |
| 11 | MCP Sunucusu Veritabanı Entegrasyonu | PostgreSQL entegrasyonu için 13 laboratuvardan oluşan kapsamlı uygulamalı öğrenme yolu | [Laboratuvarlar](./11-MCPServerHandsOnLabs/README.md) | İleri | Gezinme |
| 11.1 | Giriş | Veritabanı entegrasyonu ve perakende analitiği kullanım örneğiyle MCP'ye genel bakış | [Laboratuvar 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | İleri | Her biri 45–90 dk |
| 11.2 | Temel Mimari | MCP sunucusu mimarisini, veritabanı katmanlarını ve güvenlik kalıplarını anlama | [Laboratuvar 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | İleri | Her biri 45–90 dk |
| 11.3 | Güvenlik ve Çok Kiracılılık | Satır Düzeyi Güvenliği, kimlik doğrulama ve çok kiracılı veri erişimi | [Laboratuvar 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | İleri | Her biri 45–90 dk |
| 11.4 | Ortam Kurulumu | Geliştirme ortamı, Docker ve Azure kaynaklarını kurma | [Laboratuvar 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | İleri | Her biri 45–90 dk |
| 11.5 | Veritabanı Tasarımı | PostgreSQL kurulumu, perakende şeması tasarımı ve örnek veriler | [Laboratuvar 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | İleri | Her biri 45–90 dk |
| 11.6 | MCP Sunucusu Uygulaması | Veritabanı entegrasyonuyla sunucu oluşturma | [Laboratuvar 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | İleri | Her biri 45–90 dk |
| 11.7 | Araç Geliştirme | Veritabanı sorgulama araçları ve şema içgörüsü oluşturma | [Laboratuvar 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | İleri | Her biri 45–90 dk |
| 11.8 | Anlamsal Arama | Azure OpenAI ve pgvector ile vektör gömmelerini uygulama | [Laboratuvar 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | İleri | Her biri 45–90 dk |
| 11.9 | Test ve Hata Ayıklama | Test stratejileri, hata ayıklama araçları ve doğrulama yaklaşımları | [Laboratuvar 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | İleri | Her biri 45–90 dk |
| 11.10 | VS Code Entegrasyonu | VS Code MCP entegrasyonunu ve AI Chat kullanımını yapılandırma | [Laboratuvar 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | İleri | Her biri 45–90 dk |
| 11.11 | Dağıtım Stratejileri | Docker dağıtımı, Azure Container Apps ve ölçeklendirme konuları | [Laboratuvar 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | İleri | Her biri 45–90 dk |
| 11.11a | İki gerçek çoğaltma | **Seçmeli.** Aynı çağrıyı paylaşılan depolamaya sahip iki çoğaltma sürecinde çalıştırın, birini yeniden başlatın, güvenle yeniden deneyin ve izleri ilişkilendirin; isteğe bağlı, bütçe sınırlı Azure şablonu | [Kılavuz](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | İleri | 45–60 dk |
| 11.12 | İzleme | Application Insights, günlük kaydı, performans izleme | [Laboratuvar 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | İleri | Her biri 45–90 dk |
| 11.13 | En İyi Uygulamalar | Performans iyileştirme, güvenlik sağlamlaştırma ve üretim ipuçları | [Laboratuvar 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | İleri | Her biri 45–90 dk |
| 12 | Araçlar | MCP sunucularını ana uygulamalara bağlayın | [Kılavuz](./12-tooling/README.md) | Orta | 20–40 dk |
| 12.1 | Copilot uygulaması | Copilot uygulamasında MCP sunucularını kullanın | [Kılavuz](./12-tooling/01-copilot-app/README.md) | Orta | 45–90 dk |

## Örnek kod projeleri

Başlamak için bir hesap makinesi örneği seçin, ardından uygulamaya yönelik örnekleri keşfedin.

### Temel MCP hesap makinesi örnekleri

| Dil | Açıklama | Bağlantı |
|----------|-------------|------|
| C# | MCP Sunucusu Örneği | [Kodu Görüntüle](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP Hesap Makinesi | [Kodu Görüntüle](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP Demo | [Kodu Görüntüle](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP Sunucusu | [Kodu Görüntüle](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP Örneği | [Kodu Görüntüle](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP Örneği | [Kodu Görüntüle](./03-GettingStarted/samples/rust/README.md) |

### Gelişmiş MCP uygulamaları

| Dil | Açıklama | Bağlantı |
|----------|-------------|------|
| C# | Gelişmiş Örnek | [Kodu Görüntüle](./04-PracticalImplementation/samples/csharp/README.md) |
| Java with Spring | Kapsayıcı Uygulama Örneği | [Kodu Görüntüle](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Gelişmiş Örnek | [Kodu Görüntüle](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Karmaşık Uygulama | [Kodu Görüntüle](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Kapsayıcı Örneği | [Kodu Görüntüle](./04-PracticalImplementation/samples/typescript/README.md) |

## Temel bilgiler

MCP bir protokoldür: Bilgi alışverişi için ortak kurallar kümesidir. Bir MCP **ana bilgisayarı** bir modelle etkileşimleri yöneten ve bağlandığı her MCP **istemcisi** oluşturan bir uygulamadır. Her istemci tam olarak bir **sunucuyla** iletişim kurar. Sunucular araçlar, kaynaklar ve istemler gibi özellikler sunar. Modelin kendisi MCP istemcisi değildir.

## Yardım ve kaynaklar

- Görsel bir harita ve önerilen öğrenme yolları için [çalışma kılavuzunu](./study_guide.md) , aşina olmadığınız terimler için [sözlüğü](./00-Introduction/glossary.md) ve müfredat güncellemeleri için [değişiklik günlüğünü](./changelog.md) kullanın.
- MCP'yi tartışmak için [Microsoft Foundry Discord'a](https://discord.gg/nTYy5BXMWG) katılın veya ürün geri bildirimi ve hata bildirimleri için [Microsoft Foundry Geliştirici Forumu'nu](https://aka.ms/foundry/forum) ziyaret edin.
- MCP [belgelerini](https://modelcontextprotocol.io/) ve [MCP topluluğunu](https://modelcontextprotocol.io/community/communication).

### keşfedin.

#### Çok dilli destek [Co-op Translator ile sürdürülen çeviriler](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arapça](../ar/README.md) | [Bengalce](../bn/README.md) | [Bulgarca](../bg/README.md) | [Birmanca (Myanmar)](../my/README.md) | [Çince (Basitleştirilmiş)](../zh-CN/README.md) | [Çince (Geleneksel, Hong Kong)](../zh-HK/README.md) | [Çince (Geleneksel, Makao)](../zh-MO/README.md) | [Çince (Geleneksel, Tayvan)](../zh-TW/README.md) | [Hırvatça](../hr/README.md) | [Çekçe](../cs/README.md) | [Danca](../da/README.md) | [Felemenkçe](../nl/README.md) | [Estonca](../et/README.md) | [Fince](../fi/README.md) | [Fransızca](../fr/README.md) | [Almanca](../de/README.md) | [Yunanca](../el/README.md) | [İbranice](../he/README.md) | [Hintçe](../hi/README.md) | [Macarca](../hu/README.md) | [Endonezce](../id/README.md) | [İtalyanca](../it/README.md) | [Japonca](../ja/README.md) | [Kannada](../kn/README.md) | [Kmerce](../km/README.md) | [Korece](../ko/README.md) | [Litvanca](../lt/README.md) | [Malayca](../ms/README.md) | [Malayalamca](../ml/README.md) | [Marathice](../mr/README.md) | [Nepalce](../ne/README.md) | [Nijerya Pidgincesi](../pcm/README.md) | [Norveççe](../no/README.md) | [Farsça (Farsça)](../fa/README.md) | [Lehçe](../pl/README.md) | [Portekizce (Brezilya)](../pt-BR/README.md) | [Portekizce (Portekiz)](../pt-PT/README.md) | [Pencapça (Gurmukhi)](../pa/README.md) | [Romence](../ro/README.md) | [Rusça](../ru/README.md) | [Sırpça (Kiril)](../sr/README.md) | [Slovakça](../sk/README.md) | [Slovence](../sl/README.md) | [İspanyolca](../es/README.md) | [Svahili](../sw/README.md) | [İsveççe](../sv/README.md) | [Tagalogca (Filipince)](../tl/README.md) | [Tamilce](../ta/README.md) | [Teluguca](../te/README.md) | [Tayca](../th/README.md) | [Türkçe](./README.md) | [Ukraynaca](../uk/README.md) | [Urduca](../ur/README.md) | [Vietnamca](../vi/README.md)

> **Yerel Olarak Klonlamayı Tercih Edin?**
>
> Bu depoda 50'den fazla dilde çeviri bulunur ve bu da indirme boyutunu önemli ölçüde artırır. Çeviriler olmadan klonlamak için seyrek ödeme kullanın:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Bu yöntem, kursu çok daha hızlı indirerek tamamlamak için ihtiyacınız olan her şeyi sağlar.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Öğrenme Topluluğuna Katkıda Bulunma

Bu müfredat, sizin gibi öğrencilerin katkılarıyla daha da güçleniyor! İster bir yazım hatasını düzeltin, ister daha anlaşılır bir açıklama önerin ya da yeni bir örnek ekleyin; katkılarınız diğer yeni başlayanların başarılı olmasına yardımcı olur.

Kod örneklerine katkıda bulunan Microsoft Değerli Profesyoneli [Shivam Goyal'a](https://www.linkedin.com/in/shivam2003/) teşekkür ederiz.

Katkı süreci, herkesi kucaklayacak ve destekleyecek şekilde tasarlanmıştır. Çoğu katkı için Katkıda Bulunan Lisans Sözleşmesi (CLA)gerekir; ancak otomatik araçlar süreç boyunca size sorunsuz bir şekilde rehberlik eder.

## 📜 Açık Kaynaklı Öğrenme

Bu müfredatın tamamı MIT [LİSANSI](../../LICENSE)kapsamında sunulmaktadır; yani içeriği özgürce kullanabilir, değiştirebilir ve paylaşabilirsiniz. Bu, MCP bilgisini her yerdeki geliştiricilerin erişimine açma misyonumuzu destekler.
## 🤝 Katkıda Bulunma İlkeleri

Bu proje, katkıları ve önerileri memnuniyetle karşılar. Çoğu katkı için aşağıdaki sözleşmeyi kabul etmeniz gerekir:
Katkıda Bulunan Lisans Sözleşmesi (CLA) ; bu sözleşmede katkınızı bize kullanma hakkını vermeye yetkili olduğunuzu ve bu hakkı gerçekten verdiğinizi beyan edersiniz.
Haklar hakkında ayrıntılı bilgi için şu adresi ziyaret edin: <https://cla.opensource.microsoft.com>.

Bir çekme isteği gönderdiğinizde CLA botu, aşağıdakileri sağlayıp sağlamanız gerekmediğini otomatik olarak belirler:
CLA ve PR'ı uygun şekilde işaretler (ör. durum denetimi, yorum). Yalnızca botun
verdiği talimatları izleyin. CLA'mızı kullanan tüm depolar için bu işlemi yalnızca bir kez yapmanız gerekir.

Bu proje, [Microsoft Açık Kaynak Kod Davranış Kuralları'nı](https://opensource.microsoft.com/codeofconduct/).
benimsemiştir. Daha fazla bilgi için [Kod Davranış Kuralları SSS'sine](https://opensource.microsoft.com/codeofconduct/faq/) bakın veya
ek soru ve yorumlarınız için [opencode@microsoft.com](mailto:opencode@microsoft.com) adresinden iletişime geçin.

---

*MCP yolculuğunuza başlamaya hazır mısınız? [00. Modül - MCP'ye Giriş](./00-Introduction/README.md) ile başlayın ve Model Context Protocol geliştirme dünyasına ilk adımlarınızı atın!*



## 🎒 Diğer Kurslar
Ekibimiz başka kurslar da hazırlıyor! Göz atın:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![Yeni Başlayanlar için LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![Yeni Başlayanlar için LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![Yeni Başlayanlar için LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Aracılar
[![Yeni Başlayanlar için AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Yeni Başlayanlar için Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Yeni Başlayanlar için MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Yeni Başlayanlar için AI Aracıları](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Üretken Yapay Zekâ Serisi
[![Yeni Başlayanlar için Üretken Yapay Zekâ](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Üretken Yapay Zekâ (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Üretken Yapay Zekâ (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Üretken Yapay Zekâ (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Temel Öğrenme
[![Yeni Başlayanlar için Makine Öğrenimi](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Yeni Başlayanlar için Veri Bilimi](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![Yeni Başlayanlar için Yapay Zekâ](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Yeni Başlayanlar için Siber Güvenlik](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Yeni Başlayanlar için Web Geliştirme](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Yeni Başlayanlar için IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Yeni Başlayanlar için XR Geliştirme](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot Serisi
[![Yapay Zekâ Destekli Eşli Programlama için Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C# için Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot Macerası](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->