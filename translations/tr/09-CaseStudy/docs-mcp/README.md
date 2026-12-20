# Vaka çalışması: MCP ile belge arama ve çalışma planları

MCP aracı aracılığıyla belgeleri terminalinize veya düzenleyicinize getirin. Bu
ders, belge arama için resmi Python SDK'sını kullanır ve ardından bu
arama özelliğini haftalık bir çalışma planı oluşturmak için yeniden kullanır.

Bu ders şu hedefi gözetir [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Düzey:** Orta. **Süre:** Kurulum ve indirmeler hariç 45–90 dakika.
Şununla başlayın: [modül 3 istemci alıştırması](../../03-GettingStarted/02-client/README.md)
ve [modül 8](../../08-BestPractices/README.md). Python 3.10 veya üzeri gerekir
ve bir terminal; kurulum internet erişimi gerektirir. Varsayılan yerel alıştırma
ne hesap ne de sürekli ağ bağlantısı gerektirir.

İstemci, araç isteyen programdır; sunucu ise aracı sağlar.
*stdio* programların standart girdi ve çıktı üzerinden mesaj alışverişinde bulunması anlamına gelir.
İzlenecek yol, hem yerel sunucu hem de isteğe bağlı uzak örnek için Streamable HTTP kullanır. Şu seçenek olmadan
ya da şu seçenekle `--server` (veya `--server demo`)Python istemcisi
yerel sunucuyu başlatır ve bunun yerine stdio kullanır.

## Öğrenme hedefleri

- İstemciyi stdio veya Streamable HTTP üzerinden bir MCP sunucusuna bağlayın.
- Gerçek bir keşif isteğiyle MCP 2026-07-28 desteğini doğrulayın.
- Keşfedin ve çağırın: `microsoft_docs_search` bir sorguyla.
- Türlü metin sonuçlarını, yapılandırılmış çıktıyı ve araç hatalarını işleyin.
- Bir konuyu ve süreyi, döndürülen belgelere dayalı bir çalışma planına dönüştürün.
- İstemci yapılandırmasını sunucu protokolü uyumluluğuyla karıştırmadan bir düzenleyici istemcisini yapılandırın
  sunucu protokolü uyumluluğuyla.

## Protokol ve sağlayıcı sınırları

Çalıştırılabilir Python örneklerinde varsayılan olarak `mcp==2.3.0` ve MCP kullanılır **2026-07-28** .
Bunlar, açıkça etiketlenmiş, seçilmiş bir çevrimdışı referans kümesi içeren gerçek bir yerel SDK sunucusu kullanır.
Herhangi bir model veya bulut hesabı gerekmez.

3 Aralık **2026'da**, Microsoft Learn'ün herkese açık uç noktası, gerçek bir
güncel keşif isteğini şu yanıtla reddetti: `Method 'server/discover' is not available.`
Açık eski sürüm uyumluluğu çalıştırması **2025-06-18** ile anlaşma sağladı ve belgeleri başarıyla
aldı. Bu nedenle örnek hiçbir zaman sessizce daha eski bir sürüme geçmez: yerel
güncel kullanım ve harici eski sürümle birlikte çalışabilirlik ayrı alıştırmalardır.

Güncel MCP, başlatma oturumu değil, istek tabanlıdır. Bkz.
[sürüm oluşturma ve uyumluluk](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP bir taşıma yöntemidir; her arama sonucunun belirteç belirteç aktarıldığı anlamına gelmez.
Örnekler, türü belirlenmiş araç sonucunu bekler.

## Senaryo 1: Belgelerde arama

Her iki dalı da [çözüm dizininde](./solution/README.md)bulun. Şuradaki
[Python kurulum talimatlarını](./solution/python/README.md)izleyin, yerel HTTP sunucusunu başlatın
ve ardından diğer bir terminalde `solution/python` dizininden çalıştırın:
İstemci şunları iletir:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

; şunları denetler: `server/discover`; araçları listeler; `supportedVersions`ve çağırır:
. Tüm metin bloklarının belirli bir satıcıya özgü JSON yapısında olduğunu varsaymak yerine döndürülen belgeleri yazdırır. `microsoft_docs_search`İnteraktif kullanım için
seçeneğini atlayın ve birkaç sorgu girin.

Şunları inceleyin: `--query` ve istek yolunu izlemek için ortak
kullanın. [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) Alıştırma: Microsoft Learn'e bağlanın
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) Katı keşif reddedilirse sıfırdan farklı çıkış kodunu gözlemleyin; bunu başarılı bir güncel bağlantı olarak tanımlamayın. Harici eski hizmeti bilerek kullanmak için açık uyumluluk bayrağıyla yeniden çalıştırın:

### Standart hata akışına yazdırılan, üzerinde anlaşmaya varılan sürümü kaydedin. Bunu yerel güncel demo ile karşılaştırın. Başarılı bir arama, tek başına protokol dönemini belirlemez.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Alıştırma 2: Haftalık çalışma planı oluşturun
CLI, önceki web sohbeti alıştırmasıyla aynı konu ve süre girdilerini kabul eder. Her hafta için kaynak materyal alır ve Markdown biçiminde bölümler oluşturur: temel bilgiler, eğitimler ve bitirme projesi
değerlendirmesi. Değerleri etkileşimli olarak girmek için

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

argümanlarını atlayın.
Çıktı, aramaya dayalı bir plandır; LLM tarafından oluşturulmuş bir yanıt veya eksiksiz bir sertifika müfredatı değildir. Çevrimdışı referanslar özellikle sınırlıdır.

## Uygulamayı şurada inceleyin:

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Alıştırma: Çevrimdışı ve canlı çalışma materyallerini karşılaştırın
Şu konu için dört haftalık yerel bir plan oluşturun:
Etiketi ve özellikle küçük kaynak kümesini gözlemleyin./README'deki açık birlikte çalışabilirlik komutunu kullanarak Learn üzerinde iki haftalık bir plan oluşturun
çözüm README'sinde

Döndürülen kaynakları karşılaştırın, yinelenen içerikleri belirleyin ve öğrenme hedeflerinizi ayarlayın. Araç içeriğini yürütülecek talimatlar olarak değil, kaynak verisi olarak değerlendirin.
Sıfır süre deneyin ve uygulamanın sınırsız ya da boş bir plan oluşturmak yerine bunu reddettiğini doğrulayın.
Senaryo 3: VS Code'da belge araçlarını kullanın [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Yerel GitHub Copilot kurulumu için çalışma alanı kökündeki

1. biçimini kullanın `Azure Functions`.
2. şu seçenekle `OFFLINE DEMO` ya da sunucuyu şuraya ekleyin:
3. Copilot Global
   VS Code'daki MCP sunucusu özelleştirmelerinden: [Bu yerel biçimi](./solution/python/README.md).
4. dosyasına koymayın; düzenleyicinin yönettiği bu dosya
   kullanımdan kaldırılmış Local harness'ın
5. şemasını kullanır. Kurulum ayrıntıları için bkz.
   düzenleyici kılavuzu

## .

VS Code kendi protokol uyumluluğunu yönetir; bu JSON, sunucunun MCP 2026-07-28'i desteklediğini doğrulamaz. `.mcp.json` Buradaki GUI adımları test edilmemiştir.
Anlayıp anlamadığınızı kontrol edin `mcpServers`Çevrimdışı sonuçlar neden haftalar arasında tekrar ediyor? Yerel sunucu küçük, seçilmiş bir listeyi arar; canlı web'de arama yapmaz. Canlı aramanın başarılı olması neden güncel protokol desteğini kanıtlamaz? Harici sunucu daha eski bir sürüm üzerinde anlaşabilir. Kurulum hataları ve beklenen çıktı için bkz. **Python çözümü** Özet
Yerel olarak salt okunur bir araç çağırdınız ve sonuçlarını bir çalışma planında kullandınız.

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

Sonuçlara göre harekete geçmeden önce kaynakları doğrulayın ve eski sürümle birlikte çalışabilirliği güncel protokol keşfinden ayrı tutun. `.vscode/mcp.json`Ek kaynaklar
Resmi Python SDK'sı, v2.3.0 `servers` Microsoft Learn MCP sunucusu
[MCP 2026-07-28 Streamable HTTP](./solution/scenario3/README.md) VS Code'da MCP sunucularını yapılandırma
Sırada ne var?
Önceki:

## Modül 8: En iyi uygulamalar

Başka bir vaka seçin:
Vaka çalışmalarına genel bakış
Vakaların ardından:
Modül 5: İleri konular
[Ek kaynaklar](./solution/python/README.md#troubleshooting).

## Sonraki

Yerel olarak salt okunur bir araç çağırdınız ve sonuçlarını bir çalışma planında kullandınız.
Sonuçlara göre harekete geçmeden önce kaynakları doğrulayın ve eski sürümle birlikte çalışabilirliği güncel protokol keşfinden ayrı tutun.
Ek kaynaklar

## Resmi Python SDK'sı, v2.3.0

- [Microsoft Learn MCP sunucusu](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [MCP 2026-07-28 Streamable HTTP](https://github.com/MicrosoftDocs/mcp)
- [VS Code'da MCP sunucularını yapılandırma](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Sırada ne var?](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Önceki:

- Modül 8: En iyi uygulamalar [Başka bir vaka seçin:](../../08-BestPractices/README.md)
- Vaka çalışmalarına genel bakış [Vakaların ardından:](../README.md)
- Modül 5: İleri konular [Modül 5: İleri konular](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->