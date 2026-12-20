# İzleme ve gözlemlenebilirlik

Bu dersin hedefi [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython kullanın **3.13.17**, **mcp 2.3.0**, ve isteğe bağlı Inspector **2.18.0**.
Şunun tarafından zaten yayımlanan telemetriyle başlayın:
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) ve [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Kurulum ve kaynak hazırlama hariç 45–90 dakika ayırın. Şunları tamamlayın:
[test etme](../08-Testing/README.md); isteğe bağlı bulut alıştırması için ayrıca
onaylı bir Azure Monitor kaynağı ve ayrı olarak yapılandırılmış bir dışa aktarıcı gerekir.

## Öğrenme hedefleri

- Application Insights tümleştirmesini planlayın.
- Yapılandırılmış ve gizliliği gözeten günlükler tasarlayın.
- Anlamlı performans ölçümleri toplayın.
- Eyleme geçirilebilir uyarılar yapılandırın.
- Operasyonel panolar oluşturun.
- Olay sorunlarını giderme kılavuzları hazırlayın.

## Uygulanmış yerel yolu gözlemleyin

Araç işlemi sarmalayıcısı, tekdüze bir saat kullanarak geçen süreyi ölçer ve
sabit bir araç adını ve süreyi stderr'e kaydeder. Beklenen hatalarda bir hata
türü; veritabanı/sağlayıcı bağdaştırıcıları, araca dönük hatadaki özel yanıt ayrıntılarını sansürler.
İşlem, tanılama bilgilerini hiçbir zaman MCP stdout
kanalına yazdırmaz.

`tool_finished` işlemin sona erdiği anlamına gelir, **başarılı olduğu** anlamına gelmez. Şunları ilişkilendirin:
ile `tool_failed` ve araç sonucunu; tamamlanan olayların sayısını başarı ölçütü olarak kullanmayın.
Üretim ortamındaki bir dışa aktarıcı, sınırlandırılmış açık bir sonuç
etiketini ve istek ilişkilendirmesini tek bir olay/aralığında kaydetmelidir.

Rapor aracı ayrıca temizlenmiş bir satır sayısını (`sales_summary row_count=N`)
aynı operatör günlükçüsü üzerinden stderr'e yazar. MCP günlükleme özelliği 2026-07-28'de kullanımdan kaldırıldığı için protokol günlükleme
bildirimleri göndermez.
Şunu sağlayan bir istek: `io.modelcontextprotocol/logLevel` metadata anahtarı
yine de herhangi bir bildirim almaz; operatör günlüklemesi değişmez ve
kalıcı günlükleme durumu oluşturulmaz.

Bu davranışı gözlemlemek için kablo testini çalıştırın. Test, sunucunun stderr çıktısını yakalar
ve stdout'un yalnızca JSON-RPC taşıdığını denetler:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Bunlar operasyonel sinyallerdir; denetim kalitesinde kalıcı bir olay deposu veya
yetkilendirmeye ilişkin bağımsız bir kanıt değildir. Telemetriye hiçbir zaman SQL değerleri, ham istemler,
vektörler, belirteçler, DSN'ler, müşteri verileri veya hassas araç sonuçları eklemeyin.

## Açık bir alıştırma olarak Application Insights ekleyin

Bir **dışa aktarıcı** telemetriyi bir uygulamadan gözlemlenebilirlik hizmetine gönderir.
Bu isteğe bağlı alıştırmada kullanılan Azure hizmeti Application Insights'tır.
Bir **histogram** ölçümleri aralıklara ayırarak dağılımlarını göstermeye yardımcı olur.

Onaylı bir Azure ortamı için güncel
[Azure Monitor OpenTelemetry Python kılavuzunu](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Ayrı ve gözden geçirilmiş bir bağımlılık değişikliğinde uyumlu bir Azure Monitor dağıtımı seçip sürümünü sabitleyin,
ardından bunu işlem başlangıcında bir kez yapılandırın. Bu yerel uygulama
bir bulut dışa aktarıcısı yüklemez ve telemetri gönderdiğini iddia etmez.

1. Onaylı Application Insights kaynağını ve saklama/erişim
   politikasını belirleyin. Dışa aktarıcı yapılandırmasını korumalı işlem ayarları üzerinden sağlayın.
1. Araç girişini/çıkışını, havuzdan bağlantı edinmeyi, SQL yürütmesini ve sağlayıcı
   çağrılarını üst/ve alt aralıklarla izleyin. Hassas değerler içeren veritabanı ifadelerini veya istek
   gövdelerini kaydetmeyin.
1. Yerel sonuç/süre olaylarını, sınırlandırılmış
   araç/durumu etiketleriyle sayaçlara ve histogramlara eşleyin. Depo/müşterisi/ve ürün kimliklerini ölçüm etiketlerine koymayın.
1. Eşzamanlı isteklerde ve iptallerde bağlam yayılımını doğrulayın; hiçbir kullanıcı
   veya kiracı bağlamı, yeniden kullanılan bir bağlantıya bağlı kalmamalıdır/görev.
1. Sentetik bir başarı, reddedilen depo erişimi, zaman aşımı ve sağlayıcı hatası oluşturun.
   Alındığını, sansürlendiğini, örneklendiğini ve arabellek boşaltma/kapatma davranışını doğrulayın.

Bu alıştırmada bir dışa aktarıcı yükleyip yapılandırmanız ve Application Insights'ın olayları aldığını
doğrulamanız gerekir. Kurulu
SDK/dışa aktarıcısının güncel API'lerini izleyin; varsayımsal araçlandırma örneklerini kopyalamayın.

## Operasyonel soruları yanıtlayan ölçümleri seçin

| Soru | Sinyal | Uyarı vermeden önce kontrol edin |
| --- | --- | --- |
| Kullanıcılar rapor alabiliyor mu? | Araca göre çağrı/sonucu ve hata oranı | En düşük istek sayısı ve eksik telemetri |
| Veritabanı aşırı yük altında mı? | Havuzda bekleme ve komut süresi | Kopya sayısı, havuz üst sınırı ve DB bağlantı sınırı |
| Arama yavaşlıyor mu? | Sağlayıcı gecikmesi/429 yanıtları ve sorgu süresi | Kota, vektör derleminin boyutu ve dizin planı |
| Bir güven sınırı yoklanıyor mu? | Reddedilen depo erişimi/belirteci/kaynak olayları | Gizli bilgileri açığa çıkarmadan ilişkilendirme ve yanlış pozitifler |
| Bir sürüm gerilemeye yol açtı mı? | Gecikme/sürüme göre hata karşılaştırması | Benzer istek karması, zaman aralığı ve örneklem büyüklüğü |

Bir pano; istek hacmini, hataları, gecikme yüzdeliklerini, veritabanı
bekleme süresini, sağlayıcı kısıtlamalarını ve dağıtım sürümünü göstermelidir. Sıfır etkinliği
eksik telemetriden ayırın. Uydurma yüzde
gecikme eşikleri yerine ölçülmüş temel değerleri ve hizmet düzeyi hedeflerini kullanın;/örneklerden alınmış eşikleri kullanmayın.

## Eyleme geçirilebilir bir işletim kılavuzu oluşturun

Her uyarı için etkilenen hizmeti, önem derecesini, sorumluyu, inceleme sorgusunu,
güvenli azaltma adımını, yükseltme yolunu ve kurtarma doğrulamasını kaydedin.

Araç hataları yükseldiğinde araç sonuçlarını havuz ve/sağlayıcı hatalarıyla karşılaştırın.
Yanıtlar yavaşladığında havuzdan bağlantı edinme süresini, veritabanı süresini, gömme süresini
ve ana makine/geçit süresini ayrı ayrı inceleyin. Yalıtımla ilgili bir endişede erişimi
onaylı süreç üzerinden kısıtlayın ve temizlenmiş kanıtları koruyun; kullanılabilirliği geri getirmek için
RLS'yi asla devre dışı bırakmayın.

Bir dışa aktarıcı hatası, sağlıklı bir etkinlik yokluğu gibi görünmemelidir. Dışa aktarma
arabellek/boşaltma hatalarını bağımsız olarak izleyin ve sınırlandırılmış bir arabelleğe alma/ve veri düşürme politikası tanımlayın.
Denetim ve izleme kimlik bilgileri en az ayrıcalık ilkesine uygun olmalı ve sınırlı saklama süresine sahip olmalıdır.

## Alıştırma

Özel bağımsız değişkenleri kaydetmeden başarılı bir yerel raporu, reddedilen bir depo erişimini ve bir bağımlılık hatasını
yakalayın. Bu olay alanlarından bir pano ve uyarı kuralı taslağı hazırlayın.
Bulut alıştırması için aynı sentetik durumları amaçlanan
kaynakta gözlemleyin.

Anladığınızı kontrol edin: `tool_finished` hem başarılı hem de başarısız
işlemleri içerir. Tek başına bir başarı sayacı olarak kullanılamaz.

## Öğrendikleriniz

Telemetri; istek sınırlarını, gizliliği ve sonuç
anlamını koruduğunda yararlıdır. [Önceki: dağıtım](../10-Deployment/README.md) |
[Sonraki: en iyi uygulamalar](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->