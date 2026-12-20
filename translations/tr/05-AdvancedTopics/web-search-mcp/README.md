# Bir web arama MCP sunucusu oluşturma

Bu ders şu hedefi esas alır: [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python **3.13.17** ve `mcp` **2.3.0**. Modüldeki `httpx`, `pydantic`,
ve `python-dotenv` sürümlerini [sabitlenmiş gereksinimlerde](../../../../05-AdvancedTopics/requirements.txt).

**Aşama 5 · İleri Düzey · Tahmini 60–120 dakika**, kurulum, indirmeler
ve bulut kaynaklarının sağlanması hariç. Tamamlayın: [Modül 09](../../09-CaseStudy/README.md).
Canlı alıştırma için ayrıca bir SerpAPI hesabı ve anahtarı gerekir; hesabınız yoksa aşağıdaki taklit edilmiş
testleri kullanın.
MIME türü, bir aracın gelecekte bir sayfayı alması durumunda içerik biçimini tanımlar.

## Öğrenme hedefleri

- Kimlik bilgisini modele açığa çıkarmadan harici bir API ile tümleştirme yapın.
- Web, haber, ürün ve yanıt kanıtı araçları sunun.
- Kaynak URL'leri ve mevcut zaman damgalarıyla yapılandırılmış sonuçlar döndürün.
- Hız sınırları dahil olmak üzere sağlayıcı hatalarını araç hataları olarak gösterin.
- Otomatik ve etkileşimli resmî SDK istemcilerini çalıştırın.

## Mimari

İstemci [istemci](../../../../05-AdvancedTopics/web-search-mcp/client.py) sunucuyu [sunucu](../../../../05-AdvancedTopics/web-search-mcp/server.py) stdio üzerinden başlatır.
`Client(..., mode="2026-07-28")` modern keşif ve istek başına
başlatma el sıkışması yerine meta verileri kullanır. `SearchProvider` havuzlanmış bir
HTTP bağlantısına sahiptir ve SerpAPI verilerini sabit bir HTTPS uç noktasından okur.

| Araç | Girdi | Kanıt |
| --- | --- | --- |
| `general_search` | `query`, isteğe bağlı `num_results` | Organik sonuçlar |
| `news_search` | `query`, isteğe bağlı `num_results` | Haberler ve tarihler |
| `product_search` | `query`, isteğe bağlı `num_results` | Fiyatlar ve puanlar |
| `qna` | `question` | Yanıt kanıtı veya organik arama parçacıkları |

Araçlar en fazla 500 sorgu karakteri ve 1-10 sonuç kabul eder. Boş veya yalnızca boşluklardan oluşan
sorgular başarısız olur. Başarılı olup boş sonuç döndüren bir arama, sağlayıcı hatasından farklıdır.
Sonuçlar kanıt değildir: İddiaları doğrulayın ve bunları bir modele aktarırken atıfları
koruyun.

## Kurulum ve çalıştırma

Şuradan `05-AdvancedTopics`başlayarak bir sanal ortam oluşturun ve bağımlılıkları yükleyin:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Kendi hesabınızdan bir SerpAPI anahtarı edinin. İzlenmeyen bir
`05-AdvancedTopics/web-search-mcp/.env` dosyası oluşturun ve aşağıdaki girdideki
yer tutucuyu anahtarınızla değiştirin:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Sunucu başlatıldığında bu dosyayı yükler. Dosyayı kaydetmeyin, anahtarı
bir not defterine koymayın veya araç bağımsız değişkeni olarak göndermeyin. Canlı istekler sağlayıcı kotanızı tüketebilir ya da
ücretlendirmeye neden olabilir.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

İstemci kendi alt sürecini başlatır; ikinci bir sunucu terminali başlatmayın.
Başka bir MCP ana bilgisayarı yapılandırmak için ortamınızın Python yürütülebilir dosyasını ve
dosyasının mutlak yolunu `server.py` stdio komutu olarak kullanın. Eksik kimlik bilgileri
başlangıçta açıkça hata verir. Sunucunun, fabrika işlevini testler için içe aktarmak üzere
bir anahtara ihtiyacı yoktur.

Otomatik istemci, seçilen protokolü, araç adlarını ve her arama için bir
yapılandırılmış sonucu yazdırır. Etkileşimli modda listelenen bir araç
adını, ardından bir sorgu girin; çıkmak için araç adı alanını boş gönderin. Başlangıçta eksik anahtar
bildirimi alırsanız istemciyi başlatmadan önce `SERPAPI_KEY` izlenmeyen bir
`05-AdvancedTopics/web-search-mcp/.env` dosyasına ekleyin;
mevcut istemci bu değişkeni terminalden iletmez.
Sağlayıcı sonuçları değişiklik gösterir ve sağlayıcı hatası örnek sonuçlarla
değiştirilmek yerine bildirilir.

## Geçerli protokol özellikleri

Dört aracın yanı sıra sunucu, `search://readme` kaynağı
ve `research_plan` istemini yayımlar. SDK; şemaları, `resultType`önbellek ipuçlarını
sağlar. Kaynak URI'leri içeriği tanımlar; erişim izni vermez.
Keşif/listesi yanıtları aynı süreç için tutarlı kalır.

Sunucu, kullanımdan kaldırılmış Roots, Sampling veya Logging özelliklerini kullanmaz. Standart
Python günlükleri stderr'e yazılır ve stdout MCP çerçevelerine ayrılır. Sunucu
`logging/setLevel` göndermez veya bir MCP oturumu oluşturmaz.

## Hata işleme ve güvenlik

Sağlayıcı zaman aşımları, HTTP hataları, bozuk JSON ve sağlayıcı düzeyindeki hatalar
hata verir. `ToolError`İstemci `is_error` araç hatası durumunda başarılı bir yanıt gibi hata yazdırmak yerine başarısızlıkla çıkar. 429
yanıtı görünür; bu örnek, ücretli isteklere bilerek yeniden deneme uygulamaz.
Kota ve idempotensiğin nasıl uygulanacağını belirledikten sonra, sınırlı ve sağlayıcıyı dikkate alan bir geri çekilme mekanizması
ekleyin.
SerpAPI, giden sorgu dizgesinde bir anahtar gerektirir. Bu nedenle uygulama

tam URL'yi, ham HTTP istisnasını veya sağlayıcı hata gövdesini asla günlüğe kaydetmez.
Altyapı erişim günlüklerini de aynı sansürleme kuralıyla yapılandırın. Yalnızca
güvenli durum bilgileri çağırana iletilir.
Döndürülen arama parçacıkları, başlıklar ve URL'ler güvenilmeyen verilerdir. İçlerindeki

talimatları izlemeyin, gelişigüzel URL'leri indirmeyin veya bir arama sonucundaki metni
çalıştırmayın.
Gelecekte eklenecek tüm getirme araçlarını yönlendirmelere, özel adreslere,
meta veri uç noktalarına ve DNS yeniden bağlama saldırılarına karşı koruyun.

## SerpAPI olmadan test etme

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Testler, gerçek bir sunucu örneğine karşı resmî SDK'yı ve taklit edilmiş bir
sağlayıcı HTTP aktarımını kullanır. Dört aracın tümünü, bir kaynağı, bir istemi,
doğrulamayı, sağlayıcı hatalarını ve sansürlemeyi sınarlar. Üretim ortamında
taklit geri dönüşü yoktur. Taklit testleri, kimlik bilgisi gerektiren canlı SerpAPI
isteklerini sınamaz.

## Uygulama

Sağlayıcınızın desteklediği bir güncellik filtresi ekleyin ve giden
parametrelerini taklit aktarımıyla test edin. İki kaynağı karşılaştırın, URL'lerini ve
tarihlerini koruyun ve arama zamanı ile yayımlanma zamanı arasındaki farkı
açıklayın. Bir sonucun sırasından güncellik çıkarımı yapmayın.

## Kontrol ve özet

Bir arama sonucunun sırası, içindeki bilginin güncel olduğunu kanıtlar mı? Hayır.
Kaynağı ve yayımlanma tarihini ayrı ayrı kontrol edin. Sağlayıcı anahtarını
araç bağımsız değişkenlerinin dışında tutun ve döndürülen arama parçacıklarını güvenilmeyen veri olarak ele alın.

## Sırada ne var?

**Önceki:** [güvenlik](../mcp-security/README.md) ·
**Sonraki:** [gerçek zamanlı akış](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->