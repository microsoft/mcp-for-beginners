# Temel mimari kavramlar

Bu ders şu sürümü hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython kullanın **3.13.17**, **mcp 2.3.0**, ve isteğe bağlı Inspector. **2.18.0**.
Bu, şu bileşen için hazırlanmış bir mimari dersidir: [paylaşılan uygulama](../solution/README.md),
bağımsız ikinci bir sunucu değil.
Kurulum ve indirmeler hariç 45–90 dakika ayırın. Önce
[giriş](../00-Introduction/README.md) bölümünü okuyun; çevrimdışı alıştırma
ayrıca şunu gerektirir: [çözüm kurulumu.](../solution/README.md#run-without-external-services).

## Öğrenme hedefleri

- Protokol, iş, veri ve altyapı katmanlarını analiz edin.
- Her bileşenin sorumluluğunu açıklayın.
- Çok kiracılı ilişkisel bir şema tasarlayın.
- Havuzlamayı ve kaynak yaşam süresi yönetimini uygulayın.
- Hata işleme ve günlük kaydı kalıplarını uygulayın.
- Mimari ödünleşimleri değerlendirin.

## Bağımlılık grafiğini izleyin

| Dosya | Sorumluluk | Şunları öğrenmek için okuyun |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, araçlar, principal kontrolleri, MRTR | İstek sınırları |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Ayarlar, repository ve embedder protokolleri, gerçek adaptörler | Kaynak yaşam süresi ve SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Perakende tabloları, anahtarlar, RLS ve dizinler | Veri bütünlüğü |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Resmî istemci, açık keşif ve çağrılar | Ana makine tarafındaki protokol akışı |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Yalnızca operatörün kullanabildiği gömme alımı | Okuma ve yazma yetkilerinin ayrılması |

`create_server(repository, embedder, principal)` resmî SDK'yı şu bileşenlerle bir araya getirir:
eklenen harici bağımlılıklar. Üretim ortamı gerçek adaptörleri şurada oluşturur:
`dependencies`; testler test paketinde sahte nesneler oluşturur. Üretim ortamında
güvenliği devre dışı bırakan veya veritabanını sahte verilerle değiştiren bir ortam değişkeni yoktur.

Üretim yaşam döngüsü, bir bağlantı havuzunu ve HTTP istemcisini bir kez açar ve
kapanışta kapatır. Her veritabanı işlemi kendi bağlantısını ve işlemini alır.
Kontrol edilmiş bir bağlantıyı, mağaza seçimini veya bearer token'ı
işlem genelindeki bir "geçerli kullanıcı" nesnesinde asla tutmayın.

## Aktarım yaşam süresini yetkiden ayırın

MCP 2026-07-28 istekleri kendi içinde tamamlanır. Bir HTTP bağlantısını veya stdio
kanalını yeniden kullanmak, yeni bir işlemin kimliğini doğrulamaz. Yerel sürecin principal'ı
güvenilir operatörü tarafından sabitlenirken her araç çağrısı mağaza ve
sorgu parametrelerini sağlar.

Uzaktan çok kullanıcılı çalışma için, her HTTP isteğinde doğrulanan bir tokendan
**bir principal türetin**, ve ardından bu istek kapsamındaki principal'ı aynı hizmet
sınırında kullanın. Bunu `ALLOWED_STORES` istemcinin denetimine bırakmayın veya kimlik olarak, korumalı ve kimliği doğrulanmış bir ağ geçidi sözleşmesi olmadan, iletilen bir başlığı kullanmayın.
kimlik olarak kullanmayın; bunun için korumalı ve kimliği doğrulanmış bir ağ geçidi sözleşmesi gerekir.

Bu sınırları belirli sorgular için çağrılar arasında paylaşılan bir uygulama tanıtıcısı gerekmez. Sayfalama
veya rapor işi eklerseniz tanıtıcıyı açık, opak, kısa ömürlü,
iptal edilebilir ve kimliği doğrulanmış çağırana, kiracıya, işleme ve
normalleştirilmiş bağımsız değişkenlere bağlı hâle getirin. Her aramada yetkilendirmeyi yeniden denetleyin. Tanıtıcı bir bearer
kimlik bilgisi veya mağazayı değiştirme izni değildir.

## Veritabanı katmanını tasarlayın

Kiracıya ait her tabloda şu alan bulunur: `store_id`. Bileşik yabancı anahtarlar,
bir mağazadaki satır öğesinin başka bir mağazanın ürününe veya satışına bağlanmasını önler.
Sorgular açık bir mağaza koşulu içerir **ve** ek bir koruma katmanı olarak RLS kullanır.

`PostgresRepository.connection` açar `transaction(readonly=True)` ve çağrı yapar
`set_config('app.store_id', $1, true)`. Son `true` bağlamı
işlem kapsamına yerel hâle getirir. Commit, rollback ve iptal işlemlerinin tümü
bir sonraki çağıranın mağazasını iliştirmeden bağlantıyı serbest bırakmalıdır.

Çalışma zamanı rolü bir tablo sahibi, süper kullanıcı veya `BYPASSRLS` rol değildir. Yalnızca
SELECT ayrıcalıklarına sahiptir. Havuz, eşzamanlı bağlantı sayısını beşle sınırlar ve
komut için on saniyelik/statement timeout uygular. Bunlar örnek sınırlardır,
evrensel kapasite belirleme önerileri değildir.

## Kullanışlı hatalar ve telemetri seçin

Beklenen girdi, yetkilendirme ve bağımlılık hataları, boş başarılı raporlara değil araç hatalarına
dönüşür. Veritabanı/sağlayıcı ayrıntıları, operatör
tanılamalarında yalnızca arındırılmış hata türleri olarak yer alır. Araç adları ve geçen süre
güvenli operasyonel etiketlerdir; ham istemler, SQL değerleri, token'lar ve müşteri satırları
güvenli değildir.

Rapor aracı, Python'ın
`logging` modülü aracılığıyla arındırılmış bir satır sayısını stderr'e yazar. MCP günlük bildirimleri göndermez: protokol günlüğü
(`logging/setLevel`, `notifications/message`) 2026-07-28'de kullanımdan kaldırılmıştır, bu nedenle
örnek, SDK'nın kullanımdan kaldırılmış günlük yardımcısına bağlı değildir. Şu değeri
sağlayan bir istek `io.modelcontextprotocol/logLevel` metadata anahtarı yine de herhangi bir
protokol günlük bildirimi almaz. Operatör günlükleri stderr'de kalır; böylece stdout MCP
JSON-RPC olarak kalır.

## Alıştırma

Çalıştırın [çevrimdışı test paketini](../solution/README.md#run-without-external-services).
Başarılı bir raporun ve bir veritabanı hatasının kaynak kodu ve testler boyunca izini sürün. Ardından
repository arayüzünü değiştirmeden, uzaktan token ile kimliği doğrulanmış
bir principal için kendi katman sınırınızı çizin.

Paylaşılan şema ve RLS tasarımını kiracı başına ayrı veritabanlarıyla karşılaştırın. Bağlantı
sayısını, geçişleri, yedek kurtarmayı, operatör hatalarını ve olası etki
alanını ele alın. Ölçüm yapmadan dizin taramalarını zorlamanın veya havuzu büyütmenin
performansı neden kötüleştirebileceğini açıklayın.

Yanıtınızı kontrol edin: işlem kapsamındaki mağaza ayarı işlem bitince sona erer,
oysa havuz bağlantıyı yeniden kullanabilir. Kiracı başına ayrı bir veritabanı
farklı bir yalıtım sınırı sağlar, ancak sağlama ve geçiş çalışması ekler.

## Öğrendikleriniz

Altyapıyı paylaşın, örtük kullanıcı yetkisini değil.
[Önceki: giriş](../00-Introduction/README.md) |
[Sonraki: güvenlik ve çok kiracılı yapı](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->