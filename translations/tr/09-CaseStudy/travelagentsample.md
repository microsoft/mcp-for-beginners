# Örnek olay incelemesi: Azure AI Travel Agents

## Genel bakış

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
çok etmenli bir referans uygulamasıdır. Orkestratörü bir seyahat
isteğini yorumlar ve MCP istemcileri aracılığıyla uzmanlaşmış araçları çağırır. MCP bu
araç etkileşimlerini standartlaştırır; ancak kendi başına etmenleri orkestre etmez veya konuşmaları saklamaz.

Bu dersin hedefi [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Düzey:** Orta. **Süre:** 20–40 dakika; kurulum, indirmeler
ve bulut kaynaklarının sağlanması hariç. Önce [belgelendirme vakasını](./docs-mcp/README.md)
tamamlayın. Bu inceleme için bir tarayıcı ve bağlantılı kaynak gerekir; uygulamayı
çalıştırmak isteğe bağlıdır.

Bir *orkestratör* adımları koordine eden uygulama kodudur. Bir MCP istemcisi
uygulamayı, araç adı verilen işlemleri sunan bir sunucuya bağlar.

Bu açıklama, yukarı akıştaki
[c80ca461 revizyonundaki README dosyasını](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
esas alır; 3 Aralık 2026 tarihinde gözden geçirilmiştir. Harici uygulamanın
MCP 2026-07-28 ile uyumluluğu burada doğrulanmamıştır. Bir mimari açıklaması, protokol desteğinin veya
üretime hazır olmanın kanıtı değildir.

## Öğrenme hedefleri

- Uygulama orkestrasyonunu MCP araç erişiminden ayırt etmek.
- Bir kullanıcı isteğini uzmanlaşmış hizmetlere ve geri arayüze kadar izlemek.
- Araç sınırını tutarlı tutarken orkestrasyon çerçevelerini karşılaştırmak.
- Dağıtım, kimlik, model çıkarımı ve gözlemlenebilirliğin nerede yer aldığını belirlemek.

## Mimari

![Seyahat uygulaması arayüzü, orkestratörler ve bağımsız olarak barındırılan MCP araç sunucuları](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

Yukarı akıştaki uygulama, bağımsız üç orkestrasyon seçeneğini belgeliyor:
**LangChain.js**, **LlamaIndex.TS**, ve **Microsoft Agent Framework**. Her bir
orkestratör, etmenleri ve MCP istemcilerini koordine eder. MCP sunucuları
Python, Node.js, Java ve .NET ile bağımsız olarak uygulanır.

Belgelenen etmen sorumlulukları şunlardır:

| Bileşen | Sorumluluk |
|---|---|
| Müşteri sorgusunu anlama | Kullanıcının isteğinden seyahat tercihlerini çıkarmak. |
| Destinasyon önerisi | Bu tercihlere göre destinasyonlar önermek. |
| Seyahat programı planlama | Bir seyahat programı ve planı oluşturmak. |
| Echo Ping | Bağlantı denetimleri için küçük bir MCP sunucusu örneği sağlamak. |

Konteynerler, Azure Container Apps'e dağıtımı destekler. Yukarı akıştaki README
ayrıca OpenTelemetry enstrümantasyonunu ve Aspire Dashboard'u açıklar. Orkestratör,
model sağlayıcısı ve MCP sunucuları birbirinden ayrı konulardır: bir
model uç noktasını değiştirmek, bir aracın girdi şemasını değiştirmeyi gerektirmez.

Her dağıtımın Azure AI Search içerdiğini, MCP sunucusunun
konuşmayı yönettiğini veya uygulama Azure'da çalışıyor diye kimlik denetimlerinin
etkin olduğunu varsaymayın. Bu özellikler için seçilen yukarı akış varyantını
ve dağıtım yapılandırmasını inceleyin.

## Bir seyahat isteğini izleme

Şu isteği ele alın: "Müzeler ve toplu taşıma içeren, Paris'te üç günlük bir
ziyaret planla."

1. Arayüz, isteği seçilen uygulama orkestratörüne gönderir.
2. Sorguyu anlama bileşeni destinasyonu, süreyi ve
   tercihleri çıkarır. Ana bilgisayar, ihtiyaç duyduğu konuşma durumunu saklar.
3. Orkestratör, uygun destinasyon ve seyahat programı araçlarını çağırmak için MCP istemcilerini
   kullanır. Her sunucu, araç bağımsız değişkenlerini kendi başına doğrular.
4. Orkestratör, araç sonuçlarını model çıktısıyla birleştirir ve bir planı
   arayüze döndürür.
5. Gözlemlenebilirlik, tek tek çağrıları kaydederek hataların
   eksik veya desteklenmeyen bir öneriden ayırt edilmesini sağlar.

Bu, yakalanmış bir çalıştırma değil, belgelenen bileşenlerin kavramsal bir
izidir. Seyahat önerileri, onaylanmış rezervasyonlar değildir. Rezervasyon yapan
veya ödeme alan her genişletme açık onay ve sunucu tarafında yetkilendirme gerektirir;
araç açıklamaları ipucudur, izin denetimi değildir.

## Uygulamalı inceleme

Eski bir dağıtım betiğini kopyalamak yerine, seçtiğiniz revizyon için yukarı akıştaki
[kurulum ve mimari yönergelerini](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
kullanın.

1. Bağlantılı README dosyasında mimari şemasını bulun ve bir
   orkestratör seçin. Şemada arayüzü, orkestratörü ve araç sunucularını belirleyin.
2. Paris isteğinin kullanıcıdan seyahat programı hizmetine ve
   geri dönüş yolunu kaydedin. Bunu [yukarıdaki kavramsal izle](#follow-a-travel-request).
3. karşılaştırın. İsteğe bağlı: bir aracın şemasını ve uygulamasını izlemek için seçilen uygulamayı
   inceleyin. Girdilerini, çıktılarını, veri kaynaklarını ve hatalarını kaydedin.
4. Kendi ortamınızda çalıştıracaksanız gerçek protokol revizyonunu inceleyin.
   MCP 2026-07-28 için, bir istek gönderirken `2026-07-28` sürümünü
   `_meta` (örneğin `server/discover`kullanıp ardından şunu denetleyin: `supportedVersions`),
   ardından salt okunur bir aracı listeleyip çağırın. Başarılı bir `initialize` el sıkışma yalnızca
   eski sürümlerle birlikte çalışabilirliği kanıtlar; güncel protokol desteğini kanıtlamaz.
5. Aynı araç sınırını başka bir orkestrasyon varyantında karşılaştırın. Çerçeveye özgü durumu protokol iletilerinden ve iş mantığından ayırın.
   iş mantığından ayırın.

Yukarı akıştaki yerel önizleme Docker Model Runner'ı ve büyük bir modeli kullanır; bu
modülün çevrimdışı Python test paketinin parçası değildir. Azure'a dağıtım ücretlendirilebilir kaynaklar oluşturabilir.
Çalıştırmadan önce ön koşulları, maliyet tahminlerini, kimlik ayarlarını
ve temizleme yönergelerini gözden geçirin.

Bir kaynak yolu değişmişse en son dalın aynı olduğunu varsaymak yerine yukarıdaki
sabitlenmiş README dosyasını kullanın. Yerel bir model veya konteyner başlatılamazsa
yukarı akışın ön koşullarını ve günlüklerini denetleyin; şema alıştırması
bir dağıtım gerektirmez.

## Anladığınızı denetleyin

Etmenleri hangi bileşen koordine eder? Orkestratör; MCP ise
istemci-sunucu araç isteklerini taşır. Bir öneri, onaylanmış bir rezervasyon değildir.
Rezervasyon aracı için açık onay isteyin ve yetkilendirmeyi yalnızca istemde değil,
sunucuda uygulayın.

## Başka durumlara aktarılabilir kalıplar

Orkestrasyonu uygulamada tutun, dar kapsamlı araç arayüzleri sunun ve
verileri sunucu sınırında doğrulayın. Korunan HTTP araçları için önceki bir bağlantıya veya
oturum tanımlayıcısına güvenmek yerine her istekte kimlik ve yetkilendirme kullanın.
Korunan uzak sunucular için
[güncel MCP yetkilendirme akışını](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
tercih edin; stdio kimlik bilgilerini ortamdan alın.

Bunlar kendi uygulamanız için tasarım önerileridir; yukarı akıştaki her varyantın
bunları zaten uyguladığına dair iddialar değildir.

## Kaynaklar

- [Azure AI Travel Agents kaynak kodu](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [MCP 2026-07-28 sürüm oluşturma](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Yerel modern MCP belgeleri istemcisi](./docs-mcp/solution/python/README.md)

## Sırada ne var?

- Önceki: [Belge alımı](./docs-mcp/README.md)
- İsteğe bağlı sonraki örnek: [YouTube'dan Azure DevOps öğelerini güncelleme](./UpdateADOItemsFromYT.md)
- Geri dön: [Örnek olay incelemeleri genel bakışı](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->