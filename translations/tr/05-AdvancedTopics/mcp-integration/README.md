# Kurumsal yapay zekâ hizmetleriyle MCP'yi entegre edin

Bu ders şu sürümü hedefler: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python kullanın **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, ve
`azure-ai-ml` **1.35.2**, requirements.txt dosyasında sabitlenmiş [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Aşama 5 · İleri Düzey · Tahmini 60–120 dakika**, kurulum, indirmeler,
ve bulut hazırlığı hariç. Bu derse dönmeden önce [Modül 09](../../09-CaseStudy/README.md)
tamamlayın. Yerel test ortamı için şu yönergeleri izleyin:
[modül kurulumu](../README.md#run-and-validate).
Rol tabanlı erişim denetimi (RBAC) atanmış roller aracılığıyla izinler sağlar.
Microsoft Foundry, yapay zekâ uygulamaları geliştirmek için hizmetler sunar. Azure
Machine Learning (Azure ML) ML işlerini ve modellerini yönetmek için hizmetler sunar.

## Öğrenme hedefleri

- Yapılandırılmış bir Azure OpenAI/Foundry modelini bir MCP aracından çağırın.
- Microsoft Foundry aracısını resmî MCP istemcisi üzerinden araçlara bağlayın.
- Operatör tarafından yapılandırılmış bir Azure ML işlem hattını gönderin ve model meta verilerini sunun.
- Bulut kimlik bilgilerini ve kaynak seçimini model denetimli girdilerin dışında tutun.

## Bir örnek seçin

Bu kaynak dosyaları güncel SDK'ları kullanır. Testlerinde taklit sağlayıcılar ve
resmî MCP istemcileri kullanılır:

| Entegrasyon | Kaynak | Sınır |
| --- | --- | --- |
| Doğrudan model oluşturma | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | MCP aracı, yapılandırılmış bir Responses API dağıtımını çağırır |
| Foundry aracısı düzenlemesi | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Barındırıcı, onaylanmış işlev çağrılarını modern MCP'ye eşler |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Yerel sunucu, incelenmiş bir işi ve tam kayıtlı model sürümünü sunar |

MCP istekleri, şemaları ve sonuçları taşır. Model çıkarımı, aracı
konuşma durumu ve ML işlem gücü protokolün dışındaki hizmetler olarak kalır.
Ne keşif ne de bir araç açıklaması bunları kullanma izni verir.

## Doğrudan model ve aracı kurulumu

Şu yönergeleri izleyin: [doğrudan sağlayıcıyla oluşturma](../mcp-sampling/README.md) için
OpenAI ile uyumlu uç nokta ve [Foundry entegrasyonu](../mcp-foundry-agent-integration/README.md)
proje uç noktası için. Kaynağınızdaki gerçek dağıtım adını kullanın,
bir öğreticiden kopyalanmış model adını değil. Uç nokta türleri birbirinin yerine kullanılamaz.

`DefaultAzureCredential` yetkilendirilmiş geliştirme kimliğinizi veya bir
dağıtımın yönetilen kimliğini kullanır. Her hizmetin gerektirdiği rolleri yalnızca verin.
Model hizmetinin taşıyıcı belirteci bir MCP erişim belirteci değildir; bunu
başka bir kaynağa aktarmayın.

## Azure ML yapılandırması

ML örneği, araç bağımsız değişkenlerinde rastgele bir abonelik, model, dosya sistemi yolu
veya çalıştırılabilir bir iş kabul etmez. Operatör şunları belirler:

| Değişken | Değer |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Çalışma alanını içeren abonelik |
| `AZURE_RESOURCE_GROUP` | Çalışma alanının kaynak grubu |
| `AZURE_ML_WORKSPACE` | Mevcut çalışma alanı |
| `AZURE_ML_JOB_FILE` | İncelenmiş işin mutlak yolu/işlem hattı YAML'si |
| `AZURE_ML_MODEL_NAME` | Mevcut kayıtlı model adı |
| `AZURE_ML_MODEL_VERSION` | Tam kayıtlı model sürümü |

Şu konumdan `05-AdvancedTopics`, sabitlenmiş gereksinimler yüklenmişken ve bir
yetkilendirilmiş kimlikle:

```powershell
python samples\ml_server.py
```

MCP ana makinenizi bu stdio komutunu başlatacak şekilde yapılandırın. `model_metadata` yapılandırılmış modelin kimliğini ve sürümünü
okur. `submit_pipeline` çağrıyı
`MLClient.jobs.create_or_update` işi yükleyen `load_job`ile yapar; araç
tamamlandığını iddia etmek yerine gönderimin adını, kimliğini ve durumunu döndürür.
İncelenmiş YAML, yetkilendirilmiş işlem gücüne, ortamlara ve girdilere başvurmalıdır.

**İşlem hattı gönderimi bir yan etkidir ve ücret doğurabilir.** Yürütmeden önce ana makine
onayı ve Azure RBAC gerekir. Yıkıcı/idempotent olmayan
açıklamalar, uygulama mekanizması değil ipuçlarıdır. Bu yerel
süreci kimlik doğrulaması olmayan bir uzak hizmet olarak sunmayın veya
belirsiz bir gönderimi otomatik olarak yeniden denemeyin. Yeni bir çevrimiçi model uç noktası dağıtmak bilinçli olarak
model keşfinin içine gizlenmiş bir yan etki değil, operatörün görevidir.

## Doğrulama ve alıştırma

```powershell
python -m pytest tests\test_providers.py -q
```

Testler, güncel SDK model türlerini ve ücretli/bulut işlemleri için taklitleri kullanır.
Canlı Foundry oluşturma, aracı oluşturma, Azure ML
gönderimini, model erişimini veya dağıtımını denemezler. Bunları kimlik bilgileri ve
sağlanmış kaynaklarla test edin; taklit davranışı canlı izinlerin veya modelin
kullanılabilirliğinin kanıtı değildir.

Bir entegrasyon seçin ve kimlik, izin, veri saklama ve
maliyet sınırlarını çizin. Canlı alıştırmayı çalıştırmadan önce sağlayıcı hatasını ve reddedilen işlemi test edin.
Döndürülen iş kimliklerini saklayın; böylece operatör işi yeniden göndermeden inceleyebilir veya
iptal edebilir.

## Kontrol ve özet

Eğer `submit_pipeline` bir iş kimliği döndürürse eğitim tamamlanmış mıdır? Hayır. Kimlik
gönderimi doğrular, tamamlandığını değil; işin durumunu ayrıca inceleyin.
Ana makine yan etkiyi onaylamalıdır ve bulut kimlik bilgileri
MCP yetkilendirmesinden ayrı kalır.

## Kaynaklar

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Foundry işlev çağrısı](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Azure OpenAI SDK desteği](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Sırada ne var

**Önceki:** [Modül 09 vaka çalışması](../../09-CaseStudy/README.md) ·
**Sonraki:** [çok modlu içerik](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->