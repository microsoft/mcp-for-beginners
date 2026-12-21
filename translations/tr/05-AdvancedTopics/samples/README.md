# Çalıştırılabilir gelişmiş MCP örnekleri

Bu örnekler şu hedefleri [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python kullanın **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, ve
`azure-ai-ml` **1.35.2**, içindeki tam sürüm sabitlemeleriyle
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). `pytest` **9.2.0**.
Çok turlu gidiş-dönüş istekleri (MRTR) sunucunun, istemci bir işlemi yanıtla yeniden denemeden önce girdi istemesine olanak tanır
yanıtı kullanarak bir işlemi yeniden dener.

İzleyin [modül kurulumunu](../README.md#run-and-validate) oluşturup etkinleştirmek için
... dizininden `05-AdvancedTopics`, şunu çalıştırın:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Kaynak | Ders | Harici hizmet |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) ve [istemci](../../../../05-AdvancedTopics/samples/advanced_client.py) | Bağlam tanıtıcıları, yönlendirme, medya, ilerleme, kaynaklar, istemler, MRTR | Yok; herkese açık sentetik test verileri |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Durumsuz Streamable HTTP, Host/Origin denetimleri | Yok; yalnızca aritmetik, yerel ve kimlik doğrulamasız |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Sınırlı akış bağdaştırıcısı ve temizleme | Yok; işlem içi SDK kuyrukları |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Sampling için doğrudan sağlayıcı ikamesi | Yapılandırılmış Foundry model dağıtımı |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | İncelenmiş Azure ML işi ve kayıtlı model aracı | Yapılandırılmış çalışma alanı, iş ve model |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Paylaşılan MCP kanıtları üzerinde çalışan iki karşıt aracı ve bir hakem | Enjekte edilen sağlayıcı istemcisi |
| [Arama sunucusu](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Dört SerpAPI aracı | Canlı yürütme için SerpAPI anahtarı |
| [Foundry köprüsü](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Modern MCP aracılığıyla onaylanmış aracı işlev çağrıları | Yapılandırılmış Foundry projesi |

Testler ücretli/bulut sağlayıcılarını sınırlarında taklit eder; bunları hiçbir zaman üretim
yedek çözüm olarak kullanmaz. Yerel testler canlı Azure/Foundry, SerpAPI veya
dağıtık aracılarda çalışmaz; bunlar için sağlanmış kaynaklar ve kimlik bilgileri gerekir. Hiçbir
başarılı yerel test, bulut yetkilendirmesi veya kapasitesi hakkında bir iddia anlamına gelmez.

Bağlam sunucusunun kimlik eşlemesi, başlatan işletim sistemi kullanıcısına dayanır ve yalnızca yerel stdio için uygundur.
Bunu paylaşılan bir HTTP hizmeti olarak kullanıma açmayın. Korunan uzak kaynaklar için
[OAuth örneğini](../mcp-oauth2-demo/README.md) ve
[güvenlik yönergelerini](../mcp-security/README.md) kullanın.

Temel SDK API'leri için şunlara bakın:
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry işlev çağrısı](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
ve [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Ders ve alıştırma seçmek için [modül dizinine](../README.md) geri dönün.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->