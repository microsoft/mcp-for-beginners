# Microsoft Foundry aracılarını güncel MCP'ye bağlama

Bu ders şu sürümü hedefler: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, ve `openai` **3.44.0**, sabitlenen
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Aşama 5 · İleri Düzey · Tahmini süre 60–120 dakika**, kurulum, indirmeler
ve bulut sağlama işlemleri hariç. Tamamlayın: [Modül 09](../../09-CaseStudy/README.md)
ve [Aşama 3 Entra dersi](../mcp-security-entra/README.md). Çevrimdışı
testler Foundry projesi gerektirmez; canlı köprü gerektirir.
Rol tabanlı erişim denetimi (RBAC) atanmış roller aracılığıyla izinler verir.

## Öğrenme hedefleri

- Gerçek bir MCP sunucusunu keşfedin ve araçlarını bir Foundry aracısının kullanımına sunun.
- Bir proje uç noktası ve mevcut bir model dağıtımı yapılandırın.
- Aracı işlev çağrılarını, resmi ve sürümü sabitlenmiş bir MCP istemcisi üzerinden yönlendirin.
- Onay isteyin, kaynak verileri koruyun ve araç hatalarını görünür kılın.
- Uygulamanın oluşturduğu konuşmaları ve aracı sürümlerini temizleyin.

## Ana makine tarafında köprü kullanmanın nedeni

Bu örnek, **Foundry işlev araçlarını ve resmi MCP istemcisini**
araçları düzenlemek, onay istemek ve yanıtları işlemek için kullanır. Şunu
varsaymaz: barındırılan yerel bir MCP bağlayıcısı hedef revizyonu destekler.

Bu [köprü](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) bir `PromptAgentDefinition` şemasıyla oluşturur; bu şema MCP sunucusundan keşfedilir.
`FunctionTool` Yerel ana makine, onaylanan işlev çağrılarını kullanarak yürütür
onaylanan işlev çağrılarını `Client(..., mode="2026-07-28")`ardından gönderir
`function_call_output` öğelerini Foundry Responses API üzerinden geri. İzin verilenler
listesinde yalnızca salt okunur `route_query` araç bulunur.

Microsoft Foundry ürünün adıdır; Python paketi ise
`azure-ai-projects`. Yüklü SDK şunları kullanır: `agents.create_version` ve
`get_openai_client()`, eski Persistent Agents API'deki iş parçacıkları/çalıştırmaları yerine.
Her Responses isteği, oluşturulan `AgentReference` sürüme sabitlenmiş bir
sürüm içerir. Köprü, yalnızca önizleme aşamasındaki aracı uç noktasını kullanmaz veya başka bir süreç tarafından oluşturulan en yeni sürüme sessizce
geçiş yapmaz.

## Köprü, Toolkit ve Toolbox karşılaştırması

Bu dersteki köprü bir Microsoft ürünü değil, ders kapsamında kullanılan bir kalıptır: ana makine
kodunuz, MCP araçlarını bir Foundry aracısına işlev araçları olarak sunar ve her
çağrıyı onaylar. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
farklıdır: Foundry projesindeki yönetilen bir MCP uç noktasıdır. Toolbox aracı
olarak işaretlenmişse `require_approval=always` engellemez `tools/call`, dolayısıyla aracı kodu
bu köprüde olduğu gibi önce yine kullanıcıya sormalıdır. Toolbox'ın
MCP 2026-07-28 **ile uyumluluğu test edilmemiştir**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) ise
VS Code uzantısıdır. Üçünü de şu sayfada karşılaştırın:
[Toolkit, Toolbox ve köprü karşılaştırması](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Köprüyü çalıştırma

Aracı oluşturmak ve modeli çağırmak ücrete tabi olabilir; bütçesi olan, yetkili bir
proje kullanın.

Şuradan `05-AdvancedTopics`sabitlenmiş gereksinimleri yükleyin,
`az login`ile oturum açın ve şu yerde gösterilen uç noktayı kullanın: **Foundry** projeniz:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Kimliğinize gerekli proje ve model izinlerini verin. Model,
araç ve bölgesel kullanılabilirlik farklılık gösterir; sabit bir bölge listesine veya kod içine yazılmış bir model adına güvenmek yerine bunları projenizde
doğrulayın.

Köprü şunu başlatır: [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) yerel bir
stdio alt süreci olarak. İstenen her araç için tam bağımsız değişkenlerini inceleyin
ve onaylamak için `yes` yazın. Diğer tüm girdiler işlemi reddeder. Aracı
izin verilenler listesini genişletemez. Döngü en fazla altı yanıttan sonra durur.

Araç sonuçları, köken bilgisi için bir `source` alanını korur. Kaynak etiketi,
harici bir alıntı değildir; bunun yerine web araması kullanırken URL'leri ve tarihleri koruyun
ve iddiaları bağımsız olarak doğrulayın. Araç çıktısı güvenilir bir talimat değildir.

## Not defterleri

Aynı köprüyü çalıştırmak için [Python not defterini](./mcp_support_python.ipynb) kullanın.
Bu [çevrimdışı not defteri](./mcp_support_local.ipynb) Azure kimlik bilgileri olmadan keşif, araçlar,
kaynaklar, istemler ve MRTR alıştırmaları sunar.

Yerel not defteri, Foundry'yi çağırmadan önce bağlantı ve araç düzenleme sınırlarını
öğretir.

## Sınırları test etme

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Testler güncel Foundry SDK model türlerini örnekler, bulut istemcisini taklit eder
ve ders sunucusuna gerçek bir modern MCP istemcisi bağlar. Testler
onay ve ret, sonuç gönderimi, bilinmeyen araçların reddedilmesi ve temizliği kapsar.
Program yalnızca oluşturduğu konuşmayı ve aracı sürümünü siler.
Temizleme hataları da dahil olmak üzere hatalar görünür kalır.

Çevrimdışı testler canlı Foundry aracısı oluşturma, model çağırma,
ücretlendirme veya Entra yetkilendirme süreçlerini kapsamaz; bunlar yapılandırılmış kaynaklar ve
kimlik bilgileri gerektirir. Testler ayrıca yerel olarak barındırılan MCP bağdaştırıcısının
uyumluluğunu kanıtlamaz. Köprüyü
barındırılan bir MCP aracıyla değiştirmeden önce aracın keşif, sürüm uzlaşımı,
HTTP yönlendirmesi, [çok turlu gidiş dönüş istekleri](../mcp-protocol-features/README.md#mrtr)
(MRTR)ve yetkilendirme davranışını doğrulayın. MRTR, sunucunun istemciden bir girdi istemesine
ve ardından istemcinin yanıtla işlemi yeniden denemesine olanak tanır.

## Dağıtım güvenliği

stdio için sağlayıcı kimlik bilgilerini ortamdan veya yönetilen
kimlikten alın. Foundry belirtecini asla MCP belirteci olarak göndermeyin. Uzak bir MCP kaynağının
kendi hedef kitle bağlı kimlik bilgisine, korumalı kaynak meta verilerine ve
yetkilendirme denetimlerine ihtiyacı vardır; bkz. [Entra ID](../mcp-security-entra/README.md).
Sınırsız özel Authorization başlıklarını veya otomatik onayları kestirme yol olarak
kullanmayın.

## Alıştırma

İzin verilenler listesindeki örnek aracı, test edilmiş arama
[araçlarından](../web-search-mcp/README.md)biriyle değiştirin. Şemasını ve kaynak
URL'lerini koruyun, onay isteyin ve reddedilen çağrılar ile hız sınırı
hataları için testler ekleyin. Bulut alıştırmasını yalnızca yetkili bir proje ve bütçeyle çalıştırın.

## Kontrol ve özet

Bir modelin araç isteği, aracın otomatik olarak çalıştırılmasına neden olur mu? Hayır. Köprü,
izin verilenler listesini denetler ve kullanıcıdan tam bağımsız değişkenleri onaylamasını ister. Ayrı bir
sonucu Foundry'ye geri gönderir ve oluşturduğu kaynakları temizler.

## Kaynaklar

- [Foundry işlev çağırma](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Foundry istem aracıları](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Sırada ne var?

**Önceki:** [gerçek zamanlı web araması](../mcp-realtimesearch/README.md) ·
**Sonraki:** [bağlam mühendisliği](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->