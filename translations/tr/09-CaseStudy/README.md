# MCP İş Başında: Gerçek Dünyadan Vaka İncelemeleri

[![MCP İş Başında: Gerçek Dünyadan Vaka İncelemeleri](../../../translated_images/tr/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Bu dersin videosunu izlemek için yukarıdaki görsele tıklayın)_

Model Context Protocol (MCP) yapay zekâ uygulamalarının veriler, araçlar ve hizmetlerle etkileşim kurma biçimini dönüştürüyor. Bu bölüm, MCP'nin çeşitli kurumsal senaryolardaki pratik uygulamalarını gösteren gerçek dünyadan vaka incelemeleri sunar.

## Genel Bakış

Bu bölüm, kuruluşların karmaşık iş sorunlarını çözmek için bu protokolden nasıl yararlandığını vurgulayan somut MCP uygulaması örnekleri sunar. Bu vakaları inceleyerek MCP'nin gerçek dünyadaki çok yönlülüğü, ölçeklenebilirliği ve pratik faydaları hakkında bilgi edineceksiniz.

Bu dersin hedeflediği sürüm: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Harici sunucular farklı bir revizyonu destekleyebilir; bağlanmadan önce
uyumluluklarını kontrol edin. Yerel dokümantasyon örneği hedef revizyonu destekler.

## Vakalarda izleyeceğiniz yol

Önce [modül 8'i](../08-BestPractices/README.md)tamamlayın, ardından şu vakayla başlayın:
[dokümantasyon vakası](./docs-mcp/README.md): çevrimdışı alıştırması Python gerektirir
ancak bulut hesabı gerektirmez. Ardından ilginizi çeken bir vaka seçin. Diğer vakalar
öncelikle tasarım incelemeleridir; isteğe bağlı canlı iş akışları
harici hizmetler gerektirir ve maliyete yol açabilir.

| Vaka | Ne üzerinde pratik yapacaksınız | Seviye ve süre |
|---|---|---|
| [Dokümantasyon arama](./docs-mcp/README.md) | Yerel bir istemci çalıştırın ve çevrimdışı sonuçları canlı dokümantasyonla karşılaştırın. | Orta seviye, 45–90 dakika |
| [Seyahat ajanları](./travelagentsample.md) | Bir isteği uygulama ve MCP araçları boyunca takip edin. | Orta seviye, 20–40 dakika |
| [Azure DevOps ve YouTube](./UpdateADOItemsFromYT.md) | Onaylı ve revizyonu kontrol edilmiş bir güncelleme tasarlayın. | Orta seviye, 20–40 dakika |
| [API Management](./apimsample.md) | Bir REST işlemini araç olarak sunun ve erişim kontrollerini değerlendirin. | Orta seviye, 20–40 dakika |
| [Sosyal medyada yayınlama](./publora-social-publishing.md) | Harici verileri değiştiren bir araç için koruma önlemleri tasarlayın. | Orta seviye, 20–40 dakika |
| [GitHub MCP dizini](#7-github-mcp-registry--accelerating-agentic-integration) | Bir entegrasyona güvenmeden önce onu değerlendirin. | Orta seviye, 20–40 dakika |

Tahminlere kurulum, indirmeler, hesap oluşturma ve bulut
kaynaklarının hazırlanması dahil değildir. Bu dizin, gezinme içindir; ayrıca süre ayrılmış bir ders değildir.
Başlamadan önce, temel sunucu ve istemci alıştırmalarını şu modülde tamamlayın:
[modül 3](../03-GettingStarted/README.md) ve şu konuyu gözden geçirin:
[güvenlik](../02-Security/README.md). Bir MCP *ana bilgisayarı* şu uygulamadır:
bir sunucuyla iletişim kurmak için MCP istemcisi kullanır; *araç* ise şu işlemdir:
sunucu tarafından sunulur. Bilgilerinizi tazelemek için bkz. [temel kavramlar](../01-CoreConcepts/README.md) bölümü.

## Temel Öğrenme Hedefleri

Bu vakaları inceleyerek şunları yapacaksınız:

- MCP'nin belirli iş sorunlarını çözmek için nasıl uygulanabileceğini anlamak
- Farklı entegrasyon kalıpları ve mimari yaklaşımlar hakkında bilgi edinmek
- MCP'yi kurumsal ortamlarda uygulamaya yönelik en iyi uygulamaları tanımak
- Gerçek dünyadaki uygulamalarda karşılaşılan zorluklar ve çözümler hakkında bilgi edinmek
- Benzer kalıpları kendi projelerinizde uygulama fırsatlarını belirlemek

## Öne Çıkan Vaka İncelemeleri

### 1. [Azure AI Travel Agents – Referans Uygulama](./travelagentsample.md)

Bir seyahat isteğini uygulama düzenleyicisi ve bağımsız olarak
barındırılan MCP araçları boyunca takip edin. Düzenleyici ajanları koordine eder; MCP ise
istemci-sunucu araç sınırını sağlar.

### 2. [YouTube Verileriyle Azure DevOps Öğelerini Güncelleme](./UpdateADOItemsFromYT.md)

Bir YouTube görüntülenme sayısını kullanarak Azure DevOps iş öğesine onaylı bir
güncelleme planlayın. Herhangi bir yazma işleminden önce kaynağı, sayıyı, zaman damgasını ve öğe revizyonunu inceleyin.

### 3. [MCP ile Gerçek Zamanlı Dokümantasyon Arama](./docs-mcp/README.md)

Yerel, özenle derlenmiş bir dokümantasyon sunucusuna karşı bir Python istemcisi çalıştırın. İsteğe bağlı olarak
sonucu, açıkça belirtilmiş eski sürüm
uyumluluğunu kullanarak canlı bir Microsoft Learn aramasıyla karşılaştırın.

### 4. [MCP ile etkileşimli çalışma planı oluşturucu](./docs-mcp/README.md)

Aynı dokümantasyon vakasında, arama sonuçlarından haftalık bölümler
oluşturmak için bir konu ve süre girin. Çıktı, LLM tarafından oluşturulmuş bir yanıt veya
doğrulanmış bir sertifikasyon müfredatı değildir.

### 5. [VS Code'da MCP Server ile Düzenleyici İçi Dokümantasyon](./docs-mcp/README.md)

Aynı dokümantasyon vakasında isteğe bağlı bir VS Code rehberi bulunur.
Uzak sunucuyu yapılandırın, salt okunur bir arama isteyin ve kaynaklarını kontrol edin.

### 6. [APIM MCP Server Oluşturma](./apimsample.md)

Araç olarak sunulacak bir API işlemi seçin ve erişim kontrollerini değerlendirin.
İsteğe bağlı bir rehberde Azure API Management (APIM)kullanılır; bu hizmet maliyete yol açabilir.

### 7. [GitHub MCP Registry — Ajan Tabanlı Entegrasyonu Hızlandırma](https://github.com/mcp)

GitHub MCP dizini, sunucu entegrasyonlarını bulmanıza yardımcı olur.

#### Genel Bakış
Sunucular, uygulamaları harici araçlara ve verilere bağlar. Bir dizin,
adayları bulmanıza yardımcı olabilir; bunların güvenli veya uyumlu olduğunu garanti etmez.

#### Sorun Tanımı
Sunucular yayıncı, izinler, kalite ve desteklenen protokol sürümü bakımından farklılık gösterir.
Tanımadığınız bir entegrasyonu bağlamadan önce incelemeniz gerekir.

#### Çözüm Mimarisi
Dizin kaydını ve yayıncının kaynak ve kurulum talimatlarını inceleyin.
Bağlanmadan önce istenen izinleri ve istemcinizle uyumluluğunu kontrol edin.

#### Olası faydalar
Dizin kayıtları yapılandırma ayrıntılarını bulmayı kolaylaştırabilir. Bunlar
değerlendirme için başlangıç noktalarıdır; onay anlamına gelmez.

#### Stratejik Değer
İncelediğiniz sürümü ve izinleri kaydedin; böylece başka biri
değerlendirmeyi tekrarlayabilir.

#### Deneyin: Bir kaydı değerlendirin

Şu dizini açın: [GitHub MCP dizini](https://github.com/mcp), bir kayıt seçin
ve yayıncısını, kaynak deposunu, istenen izinleri ve
belgelenmiş protokol sürümünü kaydedin. Bu alıştırma için kurulum yapmayın. Bu
ayrıntılardan herhangi biri eksikse bilinmiyor olarak işaretleyin ve bağlanmadan önce yayıncının
dokümantasyonunu inceleyin. Bir dizin kaydı keşif aracıdır;
sunucunun güvenli olduğunun veya belirli bir protokol revizyonunu desteklediğinin kanıtı değildir.

### 8. [Bir Ajan Üzerinden Sosyal Ağlarda Yayınlama](./publora-social-publishing.md)

Bu vaka incelemesi, **yazma yeteneğine sahip uzak bir MCP sunucusunu** — araçları
harici eylemler gerçekleştirebilen bir sunucuyu — sosyal medyada yayınlamayı örnek alarak inceler.
Gerçek bir gönderi gerektirmeden taslak, insan onayı ve zamanlama konularını ele alır.

Yetkilendirmeyi, insan onayını, güvenli yeniden denemeleri ve yalıtılmış testleri değerlendirin.
Araç açıklamaları ipucu niteliğindedir; izinleri zorunlu kılmaz.

## Sonuç

Bu vakalar MCP'nin farklı kullanımlarını gösterir: dokümantasyon okuma,
mevcut API'leri bağlama ve harici verileri değiştirebilecek çalışmaları koordine etme.
Bu kalıpları üretime hazır olunduğunun sertifikası olarak değil, başlangıç noktası olarak kullanın.
Seçilen protokol revizyonunu, SDK'yı, sağlayıcı davranışını ve yetkilendirmeyi
her entegrasyonu çalıştırmayı planladığınız ortamda doğrulayın.

## Ek Kaynaklar

- [Azure AI Travel Agents GitHub Deposu](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Azure DevOps MCP Aracı](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP Aracı](https://github.com/microsoft/playwright-mcp)
- [Microsoft Docs MCP Server](https://github.com/MicrosoftDocs/mcp)
- [GitHub MCP Registry — Ajan Tabanlı Entegrasyonu Hızlandırma](https://github.com/mcp)
- [MCP Topluluk Örnekleri](https://github.com/microsoft/mcp)

## Anladıklarınızı kontrol edin

Bir vaka seçin ve hangi uygulamanın çalışmayı koordine ettiğini, hangi
işlemin MCP aracı olduğunu ve aracın hangi izne ihtiyaç duyduğunu açıklayın. Örneğin,
dokümantasyon vakasında Python istemcisi salt okunur bir arama aracı çağırır;
sunucu bir çalışma planını koordine etmez.

## Sırada ne var

- Önceki: [Modül 8: En iyi uygulamalar](../08-BestPractices/README.md)
- Başlangıç: [Dokümantasyon arama](./docs-mcp/README.md)
- Vakalardan sonra: [Modül 5: İleri konular](../05-AdvancedTopics/README.md)
- Daha sonra yapılabilecek isteğe bağlı laboratuvar: [Modül 10: Yapay zekâ iş akışları](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->