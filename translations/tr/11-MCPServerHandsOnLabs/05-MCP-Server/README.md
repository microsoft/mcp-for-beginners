# MCP sunucusu uygulaması

Bu dersin hedeflediği [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython kullanın **3.13.17**, **mcp 2.3.0**, ve isteğe bağlı Inspector **2.18.0**.
Paylaşılan [kaynak](../../../../11-MCPServerHandsOnLabs/solution/server.py) resmî SDK'nın
yüksek seviyeli `MCPServer` sınıfını kullanır.
Kurulum süresi hariç 45–90 dakika ayırın. Şunları tamamlayın: [lab 04](../04-Database/README.md)
ve gerçek istemciyi çalıştırmak için kısıtlı veritabanı oturum açma bilgilerini yapılandırın. Çevrimdışı
protokol testleri yalnızca [yerel kurulumu](../solution/README.md#run-without-external-services).

## Öğrenme hedefleri

- Güncel resmî SDK ile düzenli bir MCP sunucusu oluşturun.
- Bağlantı havuzunu ve açık hata işlemeyi entegre edin.
- Şema içgözlemi ve sorgu yürütme araçları oluşturun.
- RLS bağlamını tek bir işlemle sınırlandırın.
- Sağlık denetimleri ve gözlemlenebilirlik ekleyin.
- Yerel olarak test edin ve uyumlu bir VS Code ana makinesine bağlanın.

## Bileşim köklerini inceleyin

Bu [sunucu fabrikası](../../../../11-MCPServerHandsOnLabs/solution/server.py) şunları kabul eder `Repository`, ayrıca
`Embedder`ve güvenilir bir `Principal`. Araçları sabit bir sırayla kaydeder.
Üretim `main` bu bağımlılıkları SDK yaşam döngüsü içinde oluşturur;
testler harici sınırları taklit eder, ancak yine de gerçek SDK yönlendiricisini kullanır.

Test edilmiş kaynaktan alınan iki temel içe aktarma şunlardır:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` istek kapsamındadır. Geçerli protokol meta verilerini ve MRTR
girdi yanıtlarını sağlar. Kullanıcıya ait bir/depo seçimini sonraki
çağrılarda saklamak için kullanılacak bir yer değildir; protokol günlük bildirim yardımcıları da
2026-07-28 tarihinde kullanımdan kaldırılmıştır; günlükleri bunun yerine Python'ın `logging` modülü üzerinden stderr'e yazın.

`dependencies` içindeki [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) asyncpg havuzunu açıp kapatır;
Entra kimlik bilgisi ve HTTP istemcisini de yönetir. Başlangıçta süper kullanıcı ve
`BYPASSRLS` çalışma zamanı rolleri reddedilir. Şunu izleyin: [lab 04](../04-Database/README.md) rolün
yalnızca amaçlanan izinlere sahip, sahip olmayan bir rol de olduğundan emin olmak için.

## Araçları çağırmadan önce keşif yapın

Çalıştırın: [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), eski bir başlatma sıralamasını değil.
Şunu kullanır: `Client(..., mode="2026-07-28")` ve açıkça şunu gönderir:
`client.session.send_discover("2026-07-28")` önce `client.call_tool`.
Yanıtı şununla doğrular: `types.DiscoverResult.model_validate`, bu sonucu benimser
ve şunu denetler: `client.session.protocol_version` olup olmadığını. `2026-07-28`.
SDK 2.3.0'da sabit mod, sentetik keşfi önceden yükler:
`client.session.discover()` tek başına çağrıldığında sunucuyla iletişim kurmadan bu önbelleği döndürebilir.
İsteğin açıkça gönderilmesi, sunucunun desteğini gerçekten doğrular.

SDK, her istek için ayrılmış meta verileri oluşturur ve Python
snake_case alanlarını protokol adlarına dönüştürür. Başarılı kablo yanıtları
`resultType: "complete"`içerir; MRTR yanıtları ise `resultType: "input_required"`.
Desteklenmeyen sürümler şu hatayla başarısız olur: `-32022`, kablo testiyle de görüldüğü üzere.

Bağlantı/oturum başlatma seçenekleri eklemeyin. Mağaza ve tarih bağımsız değişkenleri
her isteğe aittir. Uygulama, yerel bir alıştırma için bilerek stdio kullanır;
uzak Streamable HTTP için ayrı bir
[yetkilendirme sınırı](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Uygulamayı çalıştırın

Önce [kurulumu](../solution/README.md) tamamlayın ve bir veritabanı sağlayın.
Şuradan `solution`, güvenilir ortam değerlerini sağlayarak çalıştırın:

```powershell
.\.venv\Scripts\python.exe client.py
```

Bu, sunucuyu bir alt süreç olarak başlatır, sunucuyu keşfeder ve
Seattle raporunu şu değer için ister: `[2026-01-01, 2027-01-01)`. Sentetik başlangıç verileriyle
raporda Rain jacket, iki adet ve şu gelir yer alır: `"160.00"`Hatalar
istemcinin boş bir "başarılı" sonuç yazdırmak yerine başarısız olmasına neden olur.

Başka bir ana makinenin süreci başlatabilmesi için onu `server.py`
aynı sanal ortamla çalıştıracak şekilde yapılandırın. stdout'a elle başlık veya tanılama
verisi yazdırmayın; stdio aktarımı stdout'u kullanır. Günlükler stderr'e yazılır.

## Sağlığı ve hataları inceleyin

`health(store_id)` mağazayı yetkilendirir ve veritabanını, veri araçlarıyla aynı
işlem kapsamlı yolu kullanarak denetler. Herkese açık, kimlik doğrulamasız bir
yönetim uç noktası değildir. `schema(store_id)` kısıtlı role görünür olan tablo/sütun meta verilerini
döndürür; müşteri kayıtlarının içeriğini döndürmez.

Harici hizmetlere bağlanmadan önce çevrimdışı protokol testlerini çalıştırın:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Testler her aracı resmî SDK yönlendirmesi üzerinden çalıştırır ve ham
stdio protokolünü bağımsız olarak denetler. Canlı veritabanının hazır olduğunu doğrulamaz.

## Alıştırma

Şunu izleyin: `sales_summary` dekoratör, şema, bağımsız değişken doğrulaması, asıl kimlik
denetimi, depo çağrısı ve serileştirilmiş sonuç. Şuradan `solution`, mevcut
geçersiz istek testini çalıştırın:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Tarih aralığı durumunu inceleyin ve testin hiçbir bağımlılığın çağrılmadığını doğruladığından emin olun.
Bir araç hatasını, desteklenmeyen bir sürüm için oluşan protokol hatasıyla karşılaştırın.

Anladığınızı kontrol edin: geçersiz bir tarih aralığı araç hatasıdır; desteklenmeyen
protokol sürümü, protokol sınırında şu hatayla reddedilir: `-32022`.

## Öğrendikleriniz

SDK protokol mekanizmalarını sağlar; uygulama kodu ise sınırları belirlenmiş
işlemleri ve yetkilendirmeyi sağlar. [Önceki: veritabanı tasarımı](../04-Database/README.md) |
[Sonraki: araç geliştirme](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->