# Bir modeli doğrudan çağırma

Bu dersin hedeflediği [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python kullanın **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, ve
`azure-identity` **1.27.1**, dosyasında sabitlenmiş [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Aşama 5 · İleri · Tahmini 60–120 dakika**, kurulum, indirme ve
ve bulut sağlama hariç. Tamamlayın [Modül 09](../../09-CaseStudy/README.md)
ve hazırlayın [yerel test ortamını](../README.md#run-and-validate).
Model sağlayıcısı, model yanıtları üreten hizmeti sağlar.
Responses API, burada yanıt üretimi istemek için kullanılan sağlayıcı arayüzüdür.

## Öğrenme hedefleri

- Bilgi çıkarma, açıklama ve beyin fırtınası için üretim parametrelerini seçin.
- Girdi boyutunu, çıktı boyutunu, gecikmeyi ve maliyeti sınırlayın.
- Kullanımdan kaldırılan MCP Sampling yerine doğrudan bir sağlayıcıyla tümleştirin.
- Yeniden üretilebilirlik hedeflerini, bir model hizmetinin garanti etmediği şeylerden ayırın.
- İnsan onayını ve sağlayıcı kimlik bilgilerini güvenilmeyen model girdisinin dışında tutun.

## Mimari

şu [üretim sunucusu](../../../../05-AdvancedTopics/samples/generation_server.py) bir `generate`
aracını resmi MCP SDK'sı üzerinden sunar. Yapılandırılmış bir Microsoft Foundry
model dağıtımını OpenAI uyumlu Responses API üzerinden çağırır. MCP, araç
isteğini ve sonucunu taşır; modeli seçmez veya çalıştırmaz.

| Görev | Akıl yürütme çabası | Maksimum çıktı belirteci sayısı |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Bunlar uygulama ön ayarlarıdır; MCP alanları veya evrensel olarak desteklenen model
parametreleri değildir. Bu örnek, Responses API üzerinden GPT-5 akıl yürütme çabasını kullanır;
her ikisini de destekleyen bir dağıtım seçin. Daha yüksek çaba gecikmeyi ve
akıl yürütme belirteci kullanımını artırabilir. Bu `max_output_tokens` sınır, akıl yürütmeyi ve
görünen çıktıyı kapsar; bu nedenle bütçe çok küçükse yanıt eksik olabilir.
Desteklenmeyen parametreler açıkça hata vermelidir; başka bir
modele sessizce yeniden denemeyin veya denetimleri kaldırmayın.

Akıl yürütme çabası, modelin ne kadar akıl yürüteceğini denetler; bu bir rastgelelik
denetimi değildir ve **deterministik çıktıyı garanti etmez**. Sağlayıcı sürümü
değişiklikleri, altyapı ve deterministik olmayan işlemler yanıtları değiştirebilir.
Destekleniyorsa dağıtım sürümünü sabitleyin, değerlendirme girdilerini ve sağlayıcı
tanımlayıcılarını kaydedin ve bayt düzeyinde birebir
yeniden üretilebilirlik vadetmek yerine kalite ölçümlerini karşılaştırın.

## Dağıtımınızla çalıştırın

Yapılandırılmış modeli çağırmak ücretlendirmeye neden olabilir; yetkili bir dağıtım
ve bütçe kullanın.

Şu dizinde `05-AdvancedTopics`, sabitlenmiş gereksinimleri yükleyin, şu komutla oturum açın
`az login`, uç noktayı ve **kullandığınız gerçek dağıtım adını**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Uç nokta HTTPS kullanmalı ve şu ifadeyle bitmelidir: `/openai/v1/`. `DefaultAzureCredential`
Foundry hizmeti için bir belirteç alır; hiçbir API anahtarı veya kullanıcı erişim belirteci
araç bağımsız değişkenine yerleştirilmez. Yalnızca gerekli model çağırma rolünü verin.
Bu stdio sürecini bir MCP ana bilgisayarından çalıştırın veya ana bilgisayarı süreci başlatacak şekilde yapılandırın.
Kimlik bilgileri veya kişisel veriler içeren serbest biçimli istemler göndermeyin.

Sunucu girdi uzunluğunu ve görev enum değerini doğrular, açıkça belirtilmiş bir
dağıtımı ve sınırlandırılmış bir ön ayarı iletir ve sağlayıcıdan gelen eksik veya boş
yanıtları reddeder. Sağlayıcı hataları, uydurulmuş bir yanıt yerine MCP araç hatalarına
dönüşür. Ücretli bir işleme otomatik yeniden denemeler eklemeden önce hata ve yeniden deneme
politikasını inceleyin.

## Bulut erişimi olmadan test edin

```powershell
python -m pytest tests\test_providers.py -q
```

Testler, bir sağlayıcı taklidi kullanır ve gerçek SDK isteği parametrelerini,
eksik yanıtların işlenmesini ve hata yayılımını doğrular. Yapılandırılmış dağıtım ve kimlik bilgileri gerektiren
canlı Foundry üretimini test etmezler.
Taklit kullanan testler; bölgesel kullanılabilirliği, model desteğini veya canlı
yetkilendirmeyi doğrulamaz.

## İnsan denetimi

Üretim ayarları rıza anlamına gelmez ve model çağrısı ücretsiz değildir. Üç
konuyu birbirinden ayrı tutun:

| Konu | Nerede ele alınıyor |
| --- | --- |
| **Maliyet**: belirteçleri, gecikmeyi, eşzamanlılığı ve sağlayıcı harcamalarını sınırlayın | [Ölçeklendirme: sağlayıcı maliyet sınırları](../mcp-scaling/README.md) ve yukarıdaki ön ayarlar |
| **Rıza**: bir araç mesaj göndermeden, para harcamadan veya verileri değiştirmeden önce onay verin | [Güvenlik uygulaması: araç isteğini değerlendirme](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Eksik girdi**: sunucunun kullanıcıdan hassas olmayan bir değere ihtiyacı var | [3.18 çok turlu istekler](../../03-GettingStarted/18-multi-round-trip/README.md) |

3.18'i yalnızca eksik girdileri toplamak için kullanın. Sunucu
`resultType: "input_required"` bir bilgi isteme isteğiyle yanıt verir ve istemci
kullanıcının yanıtıyla özgün çağrıyı yeniden dener. Bu yanıt bir girdidir; para harcama
onayı değildir ve MCP Sampling de değildir: bu derste model
sağlayıcısının kendisi çağrılır.
Operasyonel günlükler için stderr veya OpenTelemetry kullanın; protokol
günlüğünü tutuyorsanız, çağıranın istek başına belirttiği
`io.modelcontextprotocol/logLevel` değere uyun ve bu değer olmadan protokol günlüğü çıkarmayın.

## Alıştırma

Daha küçük bir çıktı bütçesi kullanan, test edilmiş bir özetleme ön ayarı ekleyin. Bunu
aynı girdiler üzerinde `explain`ile değerlendirin; gecikmeyi ve yanıt kalitesini ölçün ve
dağıtım sürümünü kaydedin. Akıl yürütme çabasını değiştirmenin neden doğruluk veya
determinizm garantisi olmadığını açıklayın.

## Eski sürümlerle ilgili not

MCP Sampling, `2026-07-28`sürümünde kullanımdan kaldırılmıştır; yeni uygulamalar
doğrudan sağlayıcı API'lerini çağırmalıdır. Uyumluluk bakımı sırasında örnekleme isteklerinde
istenmeden yapılan `sampling/createMessage` çağrılar yerine MRTR kullanılır. Örneğe bir
örnekleme yeteneği eklemeyin.

## Kontrol ve özet

Akıl yürütme çabasını `none` olarak ayarlamak her seferinde aynı yanıtı garanti eder mi?
Hayır. Dağıtım ve sağlayıcı yine de farklı sonuçlar üretebilir. MCP,
araç isteğini taşır; yapılandırılmış sağlayıcı üretimi gerçekleştirir ve kendi erişim ve
maliyet denetimlerini uygulamalıdır.

## Kaynaklar

- [Kullanımdan kaldırılan özellikler](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Foundry OpenAI uyumlu uç noktası](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Sırada ne var?

**Önceki:** [yönlendirme](../mcp-routing/README.md) ·
**Sonraki:** [ölçeklendirme](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->