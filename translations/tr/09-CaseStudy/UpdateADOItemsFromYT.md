# Vaka Çalışması: YouTube Verileriyle Azure DevOps Öğelerini Güncelleme

> **Sorumluluk Reddi:** YouTube gibi platformlardan alınan verilerle Azure DevOps öğelerini güncelleme sürecini otomatikleştirebilen mevcut çevrimiçi araçlar ve raporlar vardır. Aşağıdaki senaryo, MCP araçlarının otomasyon ve entegrasyon görevlerinde nasıl kullanılabileceğini göstermek üzere yalnızca örnek bir kullanım durumu olarak sunulmuştur.

## Genel Bakış

Bu vaka çalışması, Model Context Protocol'ün (MCP) ve araçlarının Azure DevOps (ADO) iş öğelerini YouTube gibi çevrimiçi platformlardan alınan bilgilerle güncelleme sürecini otomatikleştirmek için nasıl kullanılabileceğine dair bir örnek sunar. Açıklanan senaryo, bu araçların daha geniş kapsamlı yeteneklerinin yalnızca bir örneğidir ve benzer birçok otomasyon ihtiyacına uyarlanabilir.

Bu dersin hedeflediği sürüm: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Seviye:** Orta. **Süre:** Kurulum ve
sağlama hariç 20–40 dakika. Belgeleme [vaka çalışmasını](./docs-mcp/README.md) tamamlayın ve
gözden geçirin [MCP güvenliğini](../02-Security/README.md). Aşağıdaki alıştırma
masa başında yürütülen bir tasarımdır: hesap veya düzenleme gerekmez. Bir iş öğesi bir
Azure DevOps kaydıdır ve revizyonu, okuduğunuz sürümü belirtir.

## Öğrenme hedefleri

- Bir iş öğesinden tarayıcı aracına ve önerilen bir düzenlemeye kadar verilerin izini sürmek.
- Bir yazma işlemi için onay ve revizyon kontrollerinin neden önemli olduğunu açıklamak.

Bu örnekte bir Geliştirici İlişkileri Savunucusu, her öğesinde bir YouTube video URL'si bulunan ADO öğeleriyle çevrimiçi oturumları takip eder. Savunucu, MCP araçlarından yararlanarak görüntülenme sayısı gibi en güncel video ölçümleriyle ADO öğelerini tekrarlanabilir ve otomatik bir şekilde güncel tutabilir. Bu yaklaşım, çevrimiçi kaynaklardaki bilgilerin ADO'ya veya diğer sistemlere entegre edilmesi gereken başka kullanım durumlarına da uyarlanabilir.

## Senaryo

Bir Savunucu, çevrimiçi oturumların ve topluluk etkinliklerinin etkisini takip etmekten sorumludur. Her oturum, 'DevRel' projesinde bir ADO iş öğesi olarak kaydedilir ve iş öğesinde YouTube video URL'si için bir alan bulunur. Oturumun erişimini doğru biçimde raporlamak için Savunucunun, ADO öğesini videonun güncel görüntülenme sayısı ve bu bilginin alındığı tarihle güncellemesi gerekir.

## Kullanılan Araçlar

Bu, çalıştırılabilir bir örnek değil, harici hizmetleri kapsayan kavramsal bir iş akışıdır.
Bu araçların hedef protokol sürümünü destekleyip desteklemediği burada doğrulanmamıştır.
Bağlanmadan önce kurulum yönergelerini izleyin ve uyumluluğu doğrulayın.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): MCP aracılığıyla ADO iş öğelerine programlı erişim ve bunları güncelleme olanağı sağlar.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): YouTube video istatistikleri gibi web sayfalarındaki güncel verileri almak için tarayıcı eylemlerini otomatikleştirir.

## Adım Adım İş Akışı

1. **ADO Öğesini Belirleme**: ADO iş öğesi kimliğiyle başlayın (ör. 1234) 'DevRel' projesinde.
2. **YouTube URL'sini Alma**: İş öğesindeki YouTube URL'sini almak için Azure DevOps MCP aracını kullanın.
3. **Video Görüntülenme Sayısını Alma**: YouTube URL'sine gitmek ve güncel görüntülenme sayısını almak için Playwright MCP aracını kullanın.
4. **ADO öğesini inceleme ve güncelleme**: Alınan sayıyı, kaynak URL'yi,
   alınma zaman damgasını ve önerilen alan değişikliğini yazma işleminden önce onay için gösterin
   ve yazma işlemini Azure DevOps aracı üzerinden gerçekleştirin. İlgisiz iş öğesi içeriğini koruyun ve
   eşzamanlı düzenlemelerin üzerine yazmamak için API'nin revizyon denetimini kullanın. Görüntülenme
   sayısı güvenilir biçimde okunamıyorsa bir değer uydurmak veya sıfır yazmak yerine
   kullanılamadığını bildirin.

## Örnek İstem

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid Akış Şeması

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Teknik Uygulama

- **Orkestrasyon**: Ana uygulama veya aracı, Azure DevOps ve Playwright için ayrı MCP
  istemcilerini koordine eder. MCP, her sunucunun araçlarına erişim sağlar;
  ancak iş akışlarını kendisi zamanlamaz veya sunuculardan birini orkestratör yapmaz.
- **Güven sınırı**: Tarayıcı sayfalarını ve iş öğesi metinlerini talimat olarak değil,
  güvenilmeyen veriler olarak değerlendirin. Tarayıcı gezinmesini beklenen herkese açık video
  kaynağıyla sınırlayın ve yalnızca onaylanan düzenleme için gereken iş öğesi izinlerini verin.
- **Otomasyon**: ADO öğelerini güncel tutmak için süreç elle başlatılabilir veya düzenli aralıklarla çalışacak şekilde zamanlanabilir.
- **Genişletilebilirlik**: Aynı model, ADO öğelerini başka çevrimiçi ölçümlerle (ör. beğeniler, yorumlar) veya başka platformlardan alınan verilerle güncelleyecek şekilde genişletilebilir.

## Alıştırma ve kontrol

Her iki hizmete de bağlanmadan, öğe için önerilen bir güncelleme yazın: `1234`:
bir kaynak URL'si, gözlemlenen bir sayı, bu sayının alınma zamanı ve öğenin
revizyonunu ekleyin. Uydurma değerler kullanın ve bunları açıkça belirtin. Sayı yoksa
önerinizde "kullanılamıyor" yazmalı ve hiçbir güncelleme yapılmamalıdır. Revizyon
okuduktan sonra değişmişse yeniden okuyun ve gözden geçirilmiş öneri için onay alın.
İsteğe bağlı canlı bir uygulama için, yazma işlemlerine izin vermeden önce seçilen aracın
revizyon denetimini desteklediğini doğrulayın; desteklemiyorsa korumasız bir
güncellemeyle devam etmeyin.

## Özet

- **Verimlilik**: Video ölçümlerinin alınmasını ve güncellenmesini otomatikleştirerek Savunucuların elle harcadığı emeği azaltır.
- **Doğruluk hedefi**: Kesin ve güncel bir ölçüm olduğunu iddia etmek yerine gözlemlenen sayıyı ve alınma zamanını
  kaydedin. Sayfa düzenindeki değişiklikler, kısaltılmış sayılar ve içeriğin
  kullanılamaması verilerin alınmasını engelleyebilir; mevcut olduğunda yetkili ve yapılandırılmış bir
  veri API'sini tercih edin.
- **Tekrarlanabilirlik**: Diğer veri kaynaklarını veya ölçümleri içeren benzer senaryolar için yeniden kullanılabilir bir iş akışı sunar.

## Kaynaklar

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Sırada Ne Var

- Önceki isteğe bağlı vaka: [Seyahat acenteleri](./travelagentsample.md)
- Sonraki isteğe bağlı vaka: [API Management](./apimsample.md)
- Şuraya dön: [Vaka çalışmaları genel bakışı](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->