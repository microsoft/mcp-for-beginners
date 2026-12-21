# Doğrulama kanıtları

Bu ders şu hedefe yöneliktir: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Doğrulama tarihi: **2026-12-03 UTC**. Ortam: Windows x64, yalıtılmış
**CPython 3.13.17** sanal **mcp 2.3.0**.

## Denetimleri yeniden oluşturma

Şuradan `11-MCPServerHandsOnLabs/solution`şunu kullanın:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Sanal ortam, seçilen CPython 3.13.17 yorumlayıcısı kullanılarak oluşturuldu.
Bağımlılıklar, uv'nin paket indirme TLS el sıkışması başarısız olduktan sonra
standart pip ve sertifika doğrulamasıyla başarıyla yüklendi.
Genel paketler veya TLS doğrulamasını atlayan bayraklar kullanılmadı.

## Gözlemlenen kanıtlar

| Denetim | Sonuç ve kapsam sınırı |
| --- | --- |
| Bağımlılıkların geri yüklenmesi | Sabitlenmiş gereksinimlerle yeni bir yalıtılmış ortamda BAŞARILI |
| Varsayılan pytest paketi | BAŞARILI: **39 geçti, 1 atlandı**, uyarılar hata olarak ele alındığında (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); SDK kullanımdan kaldırma uyarısı kalmadı |
| Bağımlılık tutarlılığı | BAŞARILI: `python -m pip check` bozuk gereksinim bildirmiyor |
| Python derlemesi | BAŞARILI: çalışma zamanı kaynak kodu ve testler derleniyor |
| Markdown lint denetimi | BAŞARILI: markdownlint-cli2 0.24.2, 17 Markdown dosyası, sıfır sorun; uzun tablo/kod satırları modülün kapsamlı yapılandırmasıyla denetim dışında bırakıldı |
| PowerShell örnekleri | BAŞARILI: tüm PowerShell kod blokları yerel PowerShell ayrıştırıcısıyla ayrıştırıldı; harici komutlar yalnızca ayrıştırıldıkları için çalıştırılmadı |
| Resmî SDK araç yönlendirmesi | Beş aracın tümü, iki arama modu, doğrulama, reddedilen depolar, iptal ve bağımlılık hatası durumları için BAŞARILI; açık kablo keşfi/sunucu yanıtının benimsendiğini doğrular ve seçilen sürümü onaylar |
| Stdio JSON-RPC | BAŞARILI: keşif, gerekli sonuç türleri, desteklenmeyen sürüm hatası `-32022`eksik kaynak hatası `-32602`MRTR, stderr üzerinde operatör günlük kaydı ve protokol günlüğü bildirimi yok; bu, `logLevel` sağlandığında da geçerlidir |
| Veritabanı sınırı | Enjekte edilen havuzla BAŞARILI: işleme özgü kiracı bağlamı, bağlı SQL değerleri, geri alma/hata ve iptal durumunda serbest bırakma |
| Sağlayıcı sınırı | Gerçek HTTP istemcisi ve enjekte edilen taşıma katmanıyla BAŞARILI: dağıtım, kapsam, istek gövdesi, vektör doğrulaması ve hassas bilgileri ayıklanmış hatalar |
| Belge örnekleri | Python kaynak kodu alıntıları ve SQL/yapılandırma sözdizimi/şekil denetimleri varsayılan pytest paketinde çalıştırılır; bunlar harici hizmetlerde yürütme değildir |
| Inspector 2.17.0 | BAŞARILI: modern `tools/list` ve `tools/call` beş aracın tümü için gerçek stdio uygulamasıyla/yönlendirici; harici bağımlılıklar yalnızca test amaçlıdır |

Inspector, resmî 2.17.0 sürüm kaynak kodundan derlendi;
`2069a1a4d8c777360621f4c90c04017012bd5fae`Node.js kullanılarak **26.14.0**.
Bu, **kaynak koddan derleme birlikte çalışabilirlik kanıtıdır;**, yayınlanan npm
paketinin kurulduğu iddiası değildir. CLI çağrısında uygulamanın Python
yorumlayıcısı ve
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`kullanıldı; ayrıca
`--connect-timeout 15000`kullanıldı. Ardından her araç, `--method tools/call`,
kendi `--tool-name`ve açık `--tool-args-json`.

SDK, günlük bildirimi yardımcı işlevini kullanımdan kaldırılmış olarak işaretliyor (SEP-2577).
Uygulama artık bu işlevi çağırmıyor: rapor aracı, temizlenmiş satır sayısını
Python'ın `logging` modülü aracılığıyla stderr'e günlüğe kaydediyor. Bu değişiklikten önce test paketi
yardımcı işlev çağrısından dört `MCPDeprecationWarning` ileti yayımlıyordu;
uyarılar hata olarak ele alındığında artık sorunsuz geçiyor. stdio kablo testi, bir istek
sağlasa bile `notifications/message` gönderilmediğini,
`io.modelcontextprotocol/logLevel`stderr satırının göründüğünü ve hiçbir
kalıcı günlük düzeyi değişikliğinin olmadığını doğruluyor.

### 2026-12-04 tarihli günlük kaydı değişikliği yeniden doğrulaması

Test paketi 2026-12-04 UTC'de CPython 3.13.17 ve sabitlenmiş
`mcp 2.3.0`. `httpx2` sürümle yeniden çalıştırıldı; bu sürüm **2.16.2** sabitlenmiş sürüm yerine
**2.17.0**: erişilebilir paket dizini 2.16.2 sürümünde sona erdi ve PyPI dosya
barındırıcısı bu makineden gelen TLS el sıkışmasını başarısız kıldı. `mcp 2.3.0` yalnızca
`httpx2>=2.10.0`gerektiriyor; ancak tam olarak **2.17.0 sürümüne sabitleme burada DOĞRULANMADI.** Hiçbir
TLS doğrulamasını atlayan bayrak veya genel kurulum kullanılmadı. Inspector **yeniden** çalıştırılmadı;
bu günlük kaydı değişikliğine ilişkin Inspector kanıtları yukarıdakilerden öncedir.

## Sabit mod keşif gerilemesi

SDK 2.3.0, şu araç için sentetik keşfi önceden yükler: `Client(mode="2026-07-28")`;
`session.discover()` istek göndermeden bunu döndürebilir. Örnek ve
protokol testleri artık `send_discover("2026-07-28")`çağırıyor, ham yanıtı
olarak `DiscoverResult`doğrulayıp benimsiyor ve denetliyor `session.protocol_version`.

Yeni örnek giriş noktası gerileme testi, özgün istemciyle başarısız oldu:
hiçbir keşif isteği gözlemlemedi. Düzeltilmiş istemciyle,
gerçek SDK yönlendirmesi üzerinden başarılı oluyor. Odaklanmış protokol, stdio ve belge denetimleri
**24 test geçti** (sonucunu verdi; bu sırada sonradan kaldırılan dört SDK günlük yardımcı işlevi uyarısı vardı):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Tam test paketi yukarıdaki sonuçla yeniden çalıştırıldı. Önceki Inspector kanıtları
bağımsızlığını koruyor; bu Python istemcisi düzeltmesi için Inspector yeniden çalıştırılmadı.

## Açıkça doğrulanmamış

- **Canlı PostgreSQL/pgvector/RLS:** yapılandırılmış, test verileri yüklenmiş bir veritabanı yok.
  `test_live_database.py` açıkça atlar `TEST_DATABASE_URL`.
  Mock'lar ve SQL ayrıştırıcısı, RLS kanıtı sayılmaz.
- **Foundry:** canlı uç nokta, dağıtım veya Azure kimlik bilgisi yok; gerçek veri alımı,
  sağlayıcı yetkilendirmesi, benzerlik kalitesi, gecikme ve kota davranışı doğrulanmamıştır.
- **VS Code:** masaüstü etkileşimi veya tam ana makine derlemesiyle birlikte çalışabilirlik testi yok.
- **Kapsayıcılar:** Docker derlemesi/çalıştırılmadı veya temel görüntü/platform doğrulaması yapılmadı.
- **Bulut:** Azure dağıtımı, HTTP yetkilendirme sunucusu/ağ geçidi testi yok;
  PostgreSQL HA/yük devretmesi, Application Insights alımı veya bulut maliyeti ölçümü yapılmadı.
- **Yük/yedekleme:** üretim ölçeğinde kıyaslama veya canlı yedekleme/geri yükleme testi yok.

Bunlar, gerekli önkoşulları açıkça belirtilmiş harici kabul çalışmalarındandır;
çalıştırılabilir MCP uygulamasını eski bir protokolde bırakmak için gerekçe değildir. Bu
[dersin/kaynak haritası](../README.md) uygulamayı, yönlendirmeli
operatör çalışmasından ayırır.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->