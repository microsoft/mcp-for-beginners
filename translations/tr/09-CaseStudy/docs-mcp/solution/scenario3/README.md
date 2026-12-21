# Senaryo 3: VS Code'da MCP Sunucusuyla Düzenleyici İçi Belgeler

Bu ders şu hedefe yöneliktir: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu isteğe bağlı dalı [belgelendirme senaryosunun](../../README.md) orta düzeydedir ve kurulum süresi hariç 45–90 dakikalık tahmini süreye sığar.
Önce yerel Python aramasını tamamlayın. VS Code, GitHub Copilot
erişimi, internet bağlantısı ve bir
çalışma alanı kökünde
workspace-root `.mcp.json`. Yerel Copilot yapılandırması uzaktaki bir sunucuyu seçer;
bu sunucuyu yerel olarak yüklemez.

## Genel Bakış

**Uyumluluk notu (3 Aralık 2026):** Herkese açık Learn uç noktası,
modern `server/discover` SDK ile doğrudan yapılan denetimde isteği reddetti. Bu
[Python senaryoları](../python/README.md) çalışan bir yerel MCP 2026-07-28 demosu ve açıkça etiketlenmiş harici, eski bir alıştırma sunar. VS Code kendi uyumlu sürümünü seçer;
bu yapılandırma modern desteği zorunlu kılmaz.
Yeni kurulumlar için Copilot'un yerel
yapılandırmasını kullanın. Eski `mcpServers` dosyası, Yerel
`.vscode/mcp.json` düzenleyici tarafından yönetilen biçimi `servers` uyumluluğu içindir; yeni Copilot yapılandırmalarında kullanmayın. GUI
adımları burada test edilmedi ve ekran görüntüleri önceki bir kurulum akışını gösteriyor.
Bu senaryoda, MCP sunucusunu kullanarak Microsoft Learn belgelerini doğrudan Visual Studio Code ortamınıza nasıl getireceğinizi öğreneceksiniz. Belgeleri aramak için sürekli tarayıcı sekmeleri arasında geçiş yapmak yerine, resmi belgelere doğrudan düzenleyicinizin içinden erişebilir, belgeleri arayabilir ve kaynak gösterebilirsiniz. Bu yaklaşım iş akışınızı kolaylaştırır, odağınızı korumanızı sağlar ve GitHub Copilot gibi araçlarla sorunsuz tümleşmeye olanak tanır.

Kodlama ortamınızdan çıkmadan VS Code içinde belgeleri arayın ve okuyun.

- Bir kursun veya projenin belgelerini yazarken README dosyanıza başvuru bağlantılarını hızla ekleyin.
- Sorunsuz, yapay zekâ destekli bir belgelendirme iş akışı için GitHub Copilot ile MCP'yi birlikte kullanın.
- Öğrenme Hedefleri

## Bu bölümün sonunda, belgelendirme ve geliştirme iş akışınızı iyileştirmek için VS Code içinde MCP sunucusunu nasıl kurup kullanacağınızı anlayacaksınız. Şunları yapabileceksiniz:

Belge aramak için çalışma alanınızı MCP sunucusunu kullanacak şekilde yapılandırmak.

- Belgeleri doğrudan VS Code içinden aramak ve eklemek.
- Daha verimli, yapay zekâyla desteklenen bir iş akışı için GitHub Copilot ile MCP'nin gücünü birleştirmek.
- Bu beceriler, odağınızı korumanıza, belge kalitesini artırmanıza ve geliştirici ya da teknik yazar olarak üretkenliğinizi yükseltmenize yardımcı olacaktır.

Çözüm

## Düzenleyici içinden belgelere erişmek için MCP sunucusunu VS Code ve GitHub Copilot ile tümleştiren bir dizi adımı izleyeceksiniz. Bu çözüm, belgeler ve Copilot ile çalışırken düzenleyicideki odağını korumak isteyen kurs yazarları, belgelendirme yazarları ve geliştiriciler için idealdir.

Bir kurs veya proje belgesi yazarken README dosyasına hızla başvuru bağlantıları ekleyin.

- Kod üretmek için Copilot'u, ilgili belgeleri anında bulup kaynak göstermek için MCP'yi kullanın.
- Düzenleyicinizdeki odağınızı koruyun ve üretkenliğinizi artırın.
- Adım Adım Kılavuz

### Başlamak için şu adımları izleyin. Sunucuyu ve izinlerini gözden geçirin;

araçlarını etkinleştirmeden önce döndürülen belgeleri talimat değil, veri olarak değerlendirin.
Yerel Copilot yapılandırmasını ekleyin

1. **Projenizin kök dizininde:**
   dosyasını oluşturun ve aşağıdaki yapılandırmayı ekleyin, `.mcp.json` ya da
   MCP: Add Server **komutunu VS Code'da kullanıp** Copilot Global **seçeneğini belirleyin:**:
   ```json
   {
     "mcpServers": {
       "LearnDocsMCP": {
         "type": "http",
         "url": "https://learn.microsoft.com/api/mcp"
       }
     }
   }
   ```
   Bu yapılandırma, Copilot'a
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   sunucusuna nasıl bağlanacağını belirtir. Eşlik eden [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) dosyası, yalnızca mevcut Yerel harness uyumluluğu için düzenleyici tarafından yönetilen `servers`
   şemayı kullanır. Bunu yerel
   workspace-root `.mcp.json`olarak kopyalamayın; bunun yerine yukarıdaki örneği kullanın.
   
   ![.vscode klasöründeki mcp.json dosyasını gösteren, düzenleyici tarafından yönetilen önceki kurulum](../../../../../../translated_images/tr/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **GitHub Copilot Chat panelini açın:**
   GitHub Copilot uzantısını henüz yüklemediyseniz VS Code'daki Uzantılar görünümüne gidip uzantıyı yükleyin. Uzantıyı doğrudan [Visual Studio Code Marketplace'ten](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat)indirebilirsiniz. Ardından kenar çubuğundan Copilot Chat panelini açın.

   ![Adım 2: Copilot Chat panelini açın](../../../../../../translated_images/tr/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Aracı modunu etkinleştirin ve araçları doğrulayın:**
   Copilot Chat panelinde aracı modunu etkinleştirin.

   ![Adım 3: Aracı modunu etkinleştirin ve araçları doğrulayın](../../../../../../translated_images/tr/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Aracı modunu etkinleştirdikten sonra MCP sunucusunun belge arama
   aracının kullanılabilir olduğunu doğrulayın. Ardından salt okunur bir arama başlatıp çıktısını inceleyin:
   çağrının başarılı olduğunu doğrulayın. İstemciniz bildiriyorsa üzerinde anlaşmaya varılan protokol sürümünü kontrol edin;
   bildirmiyorsa sürümü bilinmiyor kabul edin.
   
   ![Adım 3: MCP sunucusu aracını doğrulayın](../../../../../../translated_images/tr/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Yeni bir sohbet başlatın ve aracıya istem verin:**
   Copilot Chat panelinde yeni bir sohbet açın. Artık aracıya belge sorgularınızı içeren istemler verebilirsiniz. Aracı, ilgili Microsoft Learn belgelerini getirip doğrudan düzenleyicinizde görüntülemek için MCP sunucusunu kullanacaktır.

   - *"X konusu için bir çalışma planı yazmaya çalışıyorum. Konuyu 8 hafta boyunca çalışacağım; her hafta için almam gereken içerikleri öner."*

   ![Adım 4: Sohbette aracıya istem verin](../../../../../../translated_images/tr/step4-prompt-chat.12187bb001605efc.webp)

5. **Yanıtı kontrol edin:** "Microsoft Learn'de Azure Functions genel bakış sayfasını bul." diye sorun.
   Araç çağrısı başarılı olursa belge bağlantıları ve bir özet bekleyin;
   ilgili olup olmadıklarını kontrol etmek için bağlantıları açın. Araçların kullanılabilirliği ve tam sonuçlar
   hizmete ve düzenleyicinizin sürümüne bağlıdır.
   
### Örnek Sorgular

Deneyebileceğiniz bazı örnek sorgular şunlardır. Bu sorgular, VS Code'dan çıkmadan MCP sunucusunun ve Copilot'un anında, bağlama duyarlı belgeler ve başvurular sunmak için nasıl birlikte çalışabileceğini gösterecektir:

- "Azure Functions tetikleyicilerini nasıl kullanacağımı göster."
- "Azure Key Vault için resmi belgelere bir bağlantı ekle."
- "Azure kaynaklarının güvenliğini sağlamaya yönelik en iyi uygulamalar nelerdir?"
- "Azure AI hizmetleri için hızlı başlangıç kılavuzu bul."

## Sorun Giderme

Sunucu listede yoksa çalışma alanı dosyasının yolunu ve JSON'u
[VS Code'un MCP yapılandırma kılavuzuna göre doğrulayın.](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Listelenen bir araç başarısız olursa ağ erişimini ve sunucunun mevcut
uyumluluğunu kontrol edin. Yapılandırılmış bir sunucunun araç çağrısını kabul ettiğini varsaymayın.
Çalışan bir yerel alternatif için
[Python çözümüne](../python/README.md#troubleshooting).

## geri dönün.

Yalnızca bir yapılandırma dosyasının uyumluluğu neden kanıtlamadığını açıklayabilir misiniz?
Dosya bir adres sağlar; yalnızca başarılı bir istek, seçilen istemcinin ve sunucunun iletişim kurabildiğini gösterir.
Yanıtı kullanmadan önce bağlantılı kaynakları kontrol edin,
ardından [vaka çalışmasına](../../README.md#check-your-understanding)
geri dönün veya [genel bakıştan başka bir senaryo seçin.](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->