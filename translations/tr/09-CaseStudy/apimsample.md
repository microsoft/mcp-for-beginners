# Vaka Çalışması: API Management'ta REST API'yi MCP sunucusu olarak sunma

Bu dersin hedefi [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Düzey:** Orta. **Süre:** 20–40 dakika; hesap kurulumu ve
bulut kaynaklarının sağlanması hariç. Önce [belgelendirme vakasını tamamlayın](./docs-mcp/README.md)
ve [güvenliği](../02-Security/README.md) inceleyin. Aşağıdaki ücretsiz alıştırma
yalnızca örnek senaryoyu gerektirir; isteğe bağlı portal uygulaması için
Azure aboneliği, API Management örneği, içe aktarılmış bir REST
API'si, VS Code ve Copilot erişimi gerekir. Azure kaynakları ücretlendirmeye tabi olabilir.

API uç noktası, bir işlemin adresidir. Ağ geçidi, bir
API'nin önünde konumlanır ve isteklere yapılandırılmış kuralları uygular. JSON Web Token (JWT) yetkilendirme için kullanılan
istemleri taşıyabilir; hız sınırı, belirli bir zaman aralığındaki istek sayısını sınırlar.

## Öğrenme hedefleri

- Bir API işleminin ağ geçidi aracılığıyla nasıl MCP aracına dönüştüğünü açıklayın.
- Salt okunur bir işlem seçin ve erişim ile hız sınırı gereksinimlerini belirleyin.

Azure API Management, API'lerin önüne bir ağ geçidi yerleştirir. Yapılandırmanıza
bağlı olarak kimlik bilgilerini denetleyebilir, istek hızlarını sınırlayabilir ve
istekleri arka uç uç noktalarına yönlendirebilir. Ayrıca
[AI ağ geçidi özellikleri](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Neden MCP + Azure API Management?

Bir MCP aracı mevcut bir API işlemini kullanabilir. API Management, seçilen
işlemleri bir MCP sunucusu aracılığıyla sunarken yapılandırdığınız ağ geçidi ilkelerini uygular.

## Genel Bakış

Bu vaka, seçilen API işlemlerinin MCP araçları olarak nasıl sunulacağını inceler.

İsteğe bağlı portal iş akışı,
[API Management yönergelerini](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Dağıtımınızın hedef revizyonu destekleyip desteklemediği ayrıca test edilmelidir.
Streamable HTTP uç noktası için MCP 2026-07-28 desteğini doğrulamak üzere,
katı kurallı, modern bir SDK istemcisi
kullanarak iletin `server/discover`, inceleyin `supportedVersions`ve deneyin
`tools/list` ve salt okunur bir `tools/call`.
[Belgelendirme istemcisi](./docs-mcp/solution/python/README.md) bu keşif sınırını gösterir; bir APIM dağıtımının ayrıca kendi kimlik doğrulama yapılandırmasına ihtiyacı vardır.
; bir APIM dağıtımının ayrıca kendi kimlik doğrulama yapılandırmasına ihtiyacı vardır.

## Temel Özellikler

- Araç olarak hangi işlemlerin sunulacağını seçin.
- Bu işlemler için hız sınırı gibi ilkeleri yapılandırın.

## Dağıtım yapmadan alıştırma

Bir API'nin `GET /orders/{id}` ve `DELETE /orders/{id}`olduğunu düşünün. İlk araç için
salt okunur `GET` işlemi seçin. Gerekli sipariş kimliğini,
çağıranın ihtiyaç duyduğu izni ve sipariş
bulunamadığında ne olması gerektiğini not edin. Hız sınırı kapasiteyi korur ancak erişime yetki vermez; açık bir iş gereksinimi ve onay olmadan silme işlemini
sunmayın.

## İsteğe bağlı: API içe aktarma

API Management örneğinizde bir API yoksa şu yönergeleri izleyin:
[Bir arka uç API'sini içe aktarma ve yayımlama](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## İsteğe bağlı: API'yi MCP sunucusu olarak sunma

API uç noktalarını sunmak için şu adımları izleyelim:

1. Azure Portal'a ve aşağıdaki adrese gidin <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
API Management örneğinize gidin.

1. Sol menüde APIs'i seçin > MCP Servers > + Create new MCP Server.

1. API bölümünde, MCP sunucusu olarak sunulacak bir REST API seçin.

1. Araç olarak sunulacak bir veya daha fazla API işlemi seçin. Tüm işlemleri veya yalnızca belirli işlemleri seçebilirsiniz.

    ![Sunulacak yöntemleri seçin](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Seçin **Oluştur**.

1. Menü seçeneğine gidin **APIs** ve **MCP Servers**, şunları görmeniz gerekir:

    ![Ana bölmede MCP sunucusunu görün](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    MCP sunucusu oluşturulur ve API işlemleri araç olarak sunulur. MCP sunucusu, MCP Servers bölmesinde listelenir. URL sütununda, test için veya bir istemci uygulamasında çağırabileceğiniz MCP sunucusu uç noktası gösterilir.

## İsteğe bağlı: İlkeleri yapılandırma

İlkeler, isteklere uygulanan XML kurallarıdır. Aşağıdaki örnek, çağrıları
istemci IP adresine göre sınırlar. Hız sınırı, kimlik doğrulamanın veya yetkilendirmenin yerini tutmaz.

MCP sunucunuz için hız sınırı ilkesi şu şekilde ayarlanabilir:

1. Portalda, APIs altında **MCP Servers'ı**.

1. seçin. Oluşturduğunuz MCP sunucusunu seçin.

1. Sol menüde, MCP altında **Policies'i**.

1. seçin. İlke düzenleyicisinde, MCP sunucusunun araçlarına uygulamak istediğiniz ilkeleri ekleyin veya düzenleyin. İlkeler XML biçiminde tanımlanır. Örneğin, MCP sunucusunun araçlarına yönelik çağrıları sınırlayan bir ilke ekleyebilirsiniz (bu örnekte, istemci IP adresi başına 30 saniyede 5 çağrı). Hız sınırı uygulayacak XML şöyledir:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    İlke düzenleyicisinin görüntüsü:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Deneyin

MCP sunucumuzun beklendiği gibi çalıştığından emin olalım.

> [!NOTE]
> Azure API Management şu anda bu sunucuyu Streamable
> HTTP `/mcp` uç noktası üzerinden sunar. Eski HTTP+SSE `/sse` aktarımı kullanımdan kaldırılmıştır ve
> yalnızca eski istemcilerle kullanılmalıdır.

VS Code ve GitHub Copilot ana uygulamadır; yapılandırılmış her sunucu için bir MCP istemcisi oluşturur. Yerel kurulum için
şunu kullanın: **MCP: Add Server** ve sunucuyu
şuraya kaydedin: **Copilot Global** veya sunuluyorsa, çalışma alanı köküne `.mcp.json`.
Bu yerel hedefler şu `mcpServers` şemayı kullanır:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp"
    }
  }
}
```

Yeni bir Copilot kurulumu için `.vscode/mcp.json` kullanmayın. Düzenleyici tarafından yönetilen bu dosya
kullanımdan kaldırılmış Local harness için olan `servers` şemayı kullanır. Bkz.
[VS Code'un MCP yapılandırma kılavuzu](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
güncel hedefler ve uyumluluk ayrıntıları için.

APIM ürününüz abonelik anahtarı gerektiriyorsa şunu yapılandırın:
**Ocp-Apim-Subscription-Key**. Bu APIM'e özgü erişim mekanizması bir
OAuth taşıyıcı belirteci değildir. Anahtarı `Bearer` ön ek olmadan sağlayın ve
ortak kullanılan bir yapılandırma dosyasında saklamayın. Yerel yapılandırma bir ortam değişkenine başvurabilir:
Ortam değişkeni:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp",
      "headers": {
        "Ocp-Apim-Subscription-Key": "${APIM_KEY}"
      }
    }
  }
}
```

Şunu ayarlayın: `APIM_KEY` Copilot ana bilgisayarının erişebildiği ortamda. OAuth korumalı bir
MCP dağıtımı için şu yönergeleri izleyin:
[APIM'in MCP güvenlik yönergeleri](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
ve [güncel MCP yetkilendirme belirtimi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
; abonelik anahtarı kullanıcı yetkilendirmesinin yerini tutmaz.

Bağlantı verilen APIM ekran görüntüleri, düzenleyici tarafından yönetilen eski bir kurulumu gösterir ve
güncel Copilot arayüzüyle eşleşmeyebilir. VS Code arayüzü adımları ve uzak uç nokta
bu derste test edilmemiştir.

### Agent modunu kullanma

Sunucuyu yerel bir Copilot hedefine ekledikten sonra Agent modunu açın
ve araçlarının listelenip listelenmediğini kontrol edin. Güncel arayüz,
eski bir kurulum akışını gösteren bağlantılı ekran görüntülerinden farklı olabilir.

Sunucunuzdan sunulan araçların listelendiği bir Araçlar simgesi şöyle görünmelidir:

![Sunucudaki araçlar](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Araçlar simgesine tıklayın; aşağıdaki gibi bir araç listesi görmeniz gerekir:

    ![Araçlar](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Aracı çağırmak için sohbete bir istem girin. Örneğin, bir sipariş hakkında bilgi almak için bir araç seçtiyseniz ajana bir sipariş hakkında soru sorabilirsiniz. Örnek bir istem:

    ```text
    get information from order 2
    ```

    Şimdi, bir aracı çağırmak için devam etmenizi isteyen bir araç simgesi görürsünüz. Devam etmek için seçin; ardından aşağıdaki gibi bir çıktı görmeniz gerekir:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Denetleme ve sorun giderme

Salt okunur bir sipariş aracı için, çağıranın okumaya
yetkili olduğu bir siparişe yanıt verilmesini veya sipariş yoksa açık bir hata
mesajı gösterilmesini bekleyin. Yanıtın tam biçimi arka uca bağlıdır; örnek sipariş kimliğinin mevcut olacağı garanti edilmez.
Sunucu VS Code'da listelenmiyorsa URL'yi ve yapılandırmayı şu kılavuzla karşılaştırın:
[VS Code'un MCP yapılandırma kılavuzu](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
İstek reddedilirse APIM aboneliğini ve yetkilendirme ilkesini denetleyin;
anahtarları hiçbir zaman kaynak denetimi altındaki dosyalara yapıştırmayın. Keşif başarısız olursa
bir HTTP uç noktasının güncel olduğunu varsaymak yerine dağıtılan ağ geçidinin desteklediği protokol
sürümünü doğrulayın.

## Özet

Ağ geçidi, seçilen API işlemlerini araç olarak sunar ve yapılandırılmış
ilkeleri uygular. Seçim, yetkilendirme ve hız sınırlaması birbirinden ayrı kararlardır.
Bu alıştırma için oluşturulan kaynaklara artık ihtiyaç duyulmadığında, kuruluşunuzun
temizleme ve saklama ilkelerine uygun olarak bunları kaldırın.


## Başvurular

Daha fazla bilgi edinmek için:

- [Azure API Management ve MCP öğreticisi](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python örneği: Azure API Management kullanarak uzak MCP sunucularını güvenli hale getirme (deneysel)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [MCP istemci yetkilendirme laboratuvarı](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [API'leri içe aktarmak ve yönetmek için VS Code'da Azure API Management uzantısını kullanın](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Azure API Center'da uzak MCP sunucularını kaydetme ve keşfetme](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI Gateway](https://github.com/Azure-Samples/AI-Gateway) Azure API Management'ın birçok yapay zekâ özelliğini gösteren harika bir depo
- [AI Gateway atölyeleri](https://azure-samples.github.io/AI-Gateway/)  Azure Portal'ı kullanan atölyeler içerir; yapay zekâ özelliklerini değerlendirmeye başlamak için harika bir yoldur.

## Sırada Ne Var?

- Önceki isteğe bağlı vaka: [Azure DevOps ve YouTube](./UpdateADOItemsFromYT.md)
- Sonraki isteğe bağlı vaka: [Sosyal yayınlama](./publora-social-publishing.md)
- Şuraya dön: [Vaka çalışmalarına genel bakış](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->