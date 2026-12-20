# Test etme ve hata ayıklama

Bu dersin hedeflediği [MCP belirtimi 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython kullanın **3.13.17**, **mcp 2.3.0**, ve isteğe bağlı Inspector **2.18.0**.
test [dizini](../../../../11-MCPServerHandsOnLabs/solution/tests) sözde kod değil, çalıştırılabilir kaynak kodudur&#46;
Kurulum hariç 45–90 dakika ayırın&#46; Önce
[araç geliştirme](../06-Tools/README.md) ve
[çevrimdışı kurulumu](../solution/README.md#run-without-external-services).
Canlı veritabanı ve sağlayıcı denetimleri, 04&#46; laboratuvardaki isteğe bağlı hizmetleri gerektirir
ve 07; bunlar olmadan da çevrimdışı yolu tamamlayabilirsiniz&#46;

## Öğrenme hedefleri

- Birim ve tümleştirme test paketleri uygulayın&#46;
- Uygun araç/ve veritabanı test sınırlarını seçin&#46;
- Protokol, uygulama, veritabanı ve sağlayıcı hatalarında hata ayıklayın&#46;
- Gerçekçi yük altında performansı doğrulayın&#46;
- Sonuçları eyleme dönüştürülebilir telemetriyle izleyin&#46;
- Belirleyici denetimleri CI&#39;da otomatikleştirin&#46;

## Çevrimdışı test paketini çalıştırın

Şuradan `solution`, yükledikten sonra `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Test dosyası | Kanıt | Kanıtlamadığı şey |
| --- | --- | --- |
| `test_protocol.py` | Gerçek resmî istemci/sunucu yönlendirmesi, tüm araçlar, belirleyici liste sıralaması, MRTR, doğrulama, reddedilen depolar, bağımlılık hataları | Veritabanı ilkesi yürütme |
| `test_stdio.py` | Gerçek JSON&#45;RPC alt süreç aktarımı, keşif, `resultType`, sürüm hatası, eksik kaynak hatası, MRTR, protokol günlük bildirimi olmadan stderr günlüğü | HTTP yetkilendirmesi veya ana bilgisayar birlikte çalışabilirliği |
| `test_database.py` | İşlem yerelindeki ayarlar, parametre bağlama, geri alma/sürüm sözleşmesi | PostgreSQL tarafından RLS zorlaması |
| `test_embeddings.py` | Enjekte edilmiş aktarım kullanan gerçek HTTP istemcisi, dağıtım/gövdesi/kitle sözleşmesi, sağlayıcı hataları | Canlı bir Foundry isteği |
| `test_documents.py` | Geçerli hedef deyimleri, Python/SQL sözdizimi, JSON biçimleri, kaynak alıntıları, yerel bağlantılar | Bulut/yapılandırma çalışma zamanı davranışı |
| `test_live_database.py` | Yapılandırıldığında gerçek kısıtlı rol RLS&#39;si ve havuzun yeniden kullanımı | Bulut HA veya üretim ölçeği |

Test taklitleri harici depo/sağlayıcı arayüzlerini uygular&#46; Uygulama
bir taklit modu ya da atlama bayrağı içermez&#46; Tel donanım düzeneği yalnızca testlerde kullanılan bir
oluşturma kökünü, aynı araç kaydı ve gerçek SDK ile çalıştırır&#46;

## Çok turlu gidiş&#45;dönüş davranışını inceleyin

El ile yapılan MRTR testi aradaki sonucu inceler `InputRequiredResult`, doğrular
yöntemin/şema biçimini ve şu değerle yeniden dener&#58; `ElicitResult`&#46; Ayrıca bir
yetkisiz depo yanıtını ve reddetme/iptal sonuçlarını dener&#46; JSON&#45;RPC testi
aynı akışı gerçek bir stdio kanalında gözlemler&#46;

Test istemcisi geçerli modu kullanır ve açıkça şunu gönderir&#58; `server/discover`,
yanıtı doğrular ve kabul eder, ayrıca seçilen protokol sürümünü denetler&#46;
Bir regresyon testi, örnek istemcinin giriş noktasını gerçek SDK yönlendirmesinden geçirir
ve sabit modun yapay keşif önbelleğine rağmen bir keşif isteği yapılmasını zorunlu kılar&#46;
Eski bir oturumu başlatmaz ya da protokol desteği olduğu sonucunu yalnızca paket
sürümünden çıkarmaz&#46;
`input_required` başarıyla tamamlanmış bir rapor değil, bir ara sonuçtur&#46;

## Gerçek PostgreSQL&#39;i ayrıca doğrulayın

04&#46; laboratuvarda açıklandığı gibi özel bir veritabanı oluşturup başlangıç verilerini yükleyin
[laboratuvar 04](../04-Database/README.md)&#46; Şunu ayarlayın&#58; `TEST_DATABASE_URL` kısıtlı
çalışma zamanı oturumu açma bilgilerini kullanın ve ardından şunu çalıştırın&#58;

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Test hiçbir zaman veritabanı oluşturmaz veya silmez&#46; Süper kullanıcı ya da
`BYPASSRLS` kimlik bilgilerini geçerli kanıt olarak kabul etmez&#46; Bağlamın yeniden kullanımını
denemek için tek bağlantılı havuz kullanır, bilinen Seattle/Redmond toplamlarını doğrular, bağlamsız
reddetmeyi denetler, geri almayı zorlar ve yasaklanmış bir yazma işlemi dener&#46;

Bu DSN olmadan pytest canlı denetimi atlar&#46; Test paketinin geri kalanı,
PostgreSQL&#39;in RLS&#39;yi uyguladığını
kanıtlamaz&#46; Üretim kimlik bilgileri yerine, atılabilir ve başlangıç verileri yüklenmiş bir veritabanı kullanın&#46;

## Sınırlara göre hata ayıklayın

İş davranışı için `test_protocol.py` ile başlayın, ardından `test_stdio.py` serileştirme
çerçeveleme için kullanın&#46; Canlı hatalarda, MCP ana bilgisayarını başlatmadan önce/kısıtlı oturum açma bilgileriyle veritabanı bağlantısını denetleyin&#46; Sağlayıcı yapılandırmasını
onaylı araçları ve hassas bilgilerden arındırılmış günlükleri kullanarak
bağımsız biçimde doğrulayın&#46;

Kesme noktalarını şuralara koyun&#58; `operation`, depo işlemi ve sağlayıcı
bağdaştırıcısı&#46; Girdi değerlerini veya erişim belirteçlerini değil, araç adını, sonucu ve süreyi günlüğe kaydedin&#46;
stderr&#39;i operatörün görebileceği şekilde tutun; tanılama `print` çağrılarını
stdio sunucusunun stdout&#39;una asla eklemeyin&#46;

Sunucu, Python&#39;ın `logging` modülünü kullanarak stderr&#39;e günlük yazar&#46; MCP protokolü
günlüğe kaydetme, 2026&#45;07&#45;28 itibarıyla kullanımdan kaldırılmıştır; bu nedenle örnek, SDK&#39;nın
günlük bildirimi yardımcısını çağırmaz&#46; Tel testi, şunu sağlayan bir isteğin
meta veri `io.modelcontextprotocol/logLevel` anahtarı yine de herhangi bir
`notifications/message`almadığını, operatör günlük satırının stderr&#39;de göründüğünü ve
stdout&#39;un saf JSON&#45;RPC olarak kaldığını denetler&#46; Kaldırılmış kalıcı
günlük düzeyi yöntemini çağırmaz&#46; Uygulamanın kullanımdan kaldırılmış hiçbir SDK yardımcısı kullanmadığını kanıtlamak için test paketini uyarıları hata sayarak çalıştırın&#58;
şunu çalıştırın&#58;

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Anlamlı yük testleri tasarlayın

Gecikme, bir isteğin tamamlanması için geçen süredir&#46; p95 gecikmesi, gözlemlenen istek gecikmelerinin %95&#39;inin eşit veya altında kaldığı değerdir&#46; Bir sürekli tümleştirme
işi, değişiklikler üzerinde denetimleri otomatik olarak çalıştırır&#46; (CI)
işi, değişiklikler üzerinde denetimleri otomatik olarak çalıştırır&#46;

Sentetik veriler ve ayrı yük kimlikleri kullanın&#46; Eşzamanlılığı aşamalar hâlinde artırın,
sabit bir sorgu/ilgi derlemini koruyun&#46; p50/p95/p99 gecikmesini, zaman aşımı
oranını, havuz bekleme süresini, veritabanı CPU&#39;sunu/I/O&#39;yu, sağlayıcı kısıtlamasını ve depolar arası
doğruluğu ölçün&#46; İptal, sağlayıcı 429/5xx hataları, soğuk önbellekler ve başka bir depo etkinken yavaş çalışan bir
sorgu ekleyin&#46;

Veri kümesi boyutunu, havuz sınırlarını, dizin yapılandırmasını, donanımı/hizmet katmanını,
istek karışımını ve gözlemlenen süreyi belirtin&#46; Hızlı, taklit kullanan bir araç döngüsü, yönlendirme
mikro kıyaslamasıdır; üretim verimliliğini veya kiracı yalıtımını göstermez&#46;

## CI sözleşmesi

CI, CPython 3&#46;13&#46;17 kullanmalı, `solution/requirements-test.txt`yüklemeli ve
`python -m pytest -q` şunu `solution`çalıştırmalıdır&#46; Sıfır olmayan çıkış kodunda işi başarısız sayın&#46;
Varsayılan denetimler için canlı kimlik bilgileri gerekmez&#46; Tümleştirme kimlik bilgilerini
isteğe bağlı, korumalı bir işle sınırlı tutun; güvenilmeyen koda açmayın&#46;

Kapsayıcı derlemeleri, bulut dağıtımı ve kullanıcı arayüzü etkileşimi
yeşil birim testine bağlı varsayımlar değil, ayrı denetimlerdir&#46;

## Uygulayın

Yalnızca testlerde kullanılan bir isteğe yanlış bir depo, taklit aktarıma ise hatalı bir sağlayıcı
yanıtı ekleyin&#46; Her birinin beklenen sınırda başarısız olduğunu doğrulayın&#46;
Ardından değişiklikleri kaldırıp yeniden çalıştırın&#46; Her harici bağımlılığı gerçek bir ortamda denetlemek için
hangi kanıtların gerekeceğini yazın&#46;

Anladığınızı denetleyin&#58; başarılı `test_database.py` taklit edilmiş
işlem sözleşmesini gösterir; gerçek RLS zorlamasını değil&#46; İlkenin kendisini denetlemek için yapılandırılmış canlı veritabanı
testi gerekir&#46;

## Öğrendikleriniz

Testler yalnızca çalıştırdıkları sınırlarda özellikleri doğrular&#46;
[Önceki&#58; anlamsal arama](../07-Semantic-Search/README.md) |
[Sonraki&#58; VS Code tümleştirmesi](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->