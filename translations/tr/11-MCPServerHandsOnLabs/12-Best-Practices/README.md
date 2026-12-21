# En iyi uygulamalar ve optimizasyon

Bu ders şu sürümü hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython kullanın **3.13.17**, **mcp 2.3.0**, ve isteğe bağlı Inspector'ı **2.18.0**.
Tamamlayın: [paylaşılan çözümü](../solution/README.md) bitirme projesinden önce.
Kurulum ve kaynak sağlama hariç 45–90 dakika ayırın. Önceki
laboratuvarları gözden geçirin. Canlı veri alma, veritabanı, paketleme ve bulut görevleri
ilgili isteğe bağlı bağımlılıkları gerektirir.

## Öğrenme hedefleri

- Ölçümlere dayalı performans optimizasyonları uygulayın.
- Uygulama, kimlik, ağ ve veritabanı sınırlarını güçlendirin.
- Ölçeklenebilir dağıtım modelleri tasarlayın.
- İzleme, bakım ve kurtarma prosedürleri oluşturun.
- Hataları gizlemeden maliyetleri kontrol edin.
- MCP topluluğuna yeniden üretilebilir iyileştirmelerle katkıda bulunun.

## Kanıtlara dayanarak optimize edin

Ayarlama yaparken adlandırılmış sorgu ve kiracı sınırlarını koruyun. Bilinen bir veri kümesinde
sorgu planları, havuz bekleme süresi ve sağlayıcı gecikmesiyle başlayın. Dizin, önbellek veya sıralama değişikliğini karşılaştırırken
sonuçların aynılığını ve kiracı yalıtımını koruyun.

Sıralı taramaları genel olarak devre dışı bırakmayın, sıradan havuz bağlantılarında ayrıcalıklı sunucu ayarlarını
belirlemeyin veya havuz sınırlarını yalnızca CPU sayısına göre artırmayın. Her çoğaltmayı, veri alma sürecini, bakım görevini ve aşağı akış kotasını hesaba katın.
Her çoğaltmayı, veri alma sürecini, bakım görevini ve aşağı akış kotasını hesaba katın.
Zaman aşımları ve iptal işlemleri geri alma yapmalı ve bağlantıları serbest bırakmalıdır.

Önbelleğe alma yeni bir veri sınırı oluşturur. Sonuçları şu değerlere göre anahtarlayın: kiracı, yetkilendirmeyle ilgili
kimlik,/uygulanabildiği durumlarda ilke sürümü, sorgu bağımsız değişkenleri ve model/korpus sürümü.
Önbellek boyutunu ve ömrünü sınırlayın. İzin iptali ve veri güncellemeleri geçersiz kılma gerektirir.
Öğretim uygulaması, süreç genelinde bir sonuç/gömme önbelleği
kullanmaktan bilerek kaçınır; böylece gizli bir önbellek, bir depodaki sonuçların başka bir depoya sızmasına yol açamaz.

## Güvenlik modelini koruyun

Herhangi bir ağı kullanıma açmadan önce [güvenlik laboratuvarını](../02-Security/README.md) gözden geçirin
uç noktasını. Üretim kontrol listesinde güncel OAuth meta verileri,/PKCE/kaynak
belirteçleri, veren yanıtının tam doğrulaması, hedef kitle kontrolleri, belirteç
aktarımı olmaması, Host/Origin/DNS koruması, en az ayrıcalık, parametreli SQL,
kiracı güvenli anahtarlar ve gerçek RLS olumsuz testleri bulunur.

Hiçbir model/aracı bağımsız değişkeni depoya erişim yetkisi vermez. Devam tanıtıcısı
açıkça belirtilmiş, çağırana bağlı, kapsamı sınırlandırılmış, süresi dolan ve iptal edilebilir olmalı; yetkilendirme
her kullanımda yeniden denetlenmelidir. requestState'i, keşfi, veritabanı ayarını
veya kalıcı bağlantıyı asla kimlik bilgisine dönüştürmeyin.

Çalışma zamanı, veri alımı, geçiş, yedekleme ve dağıtım kimliklerini birbirinden ayrı tutun.
Kimlik bilgilerini onaylanmış operatör iş akışını kullanarak döndürün ve eski
kimlik bilgisi/tanıtıcılarının artık çalışmadığını doğrulayın. Gerçek kimlik bilgilerini döndürmeyin veya
bir öğreticinin varsayılan test komutunun parçası olarak güvenlik ayarlarını zayıflatmayın.

## Güvenilir operasyonlar planlayın

Değiştirilemez yapıtları; kaynak revizyonları, bağımlılık çözümlemesi,
yürütülmüş test kanıtları ve bilinen eksikleriyle birlikte yayımlayın. SDK
yükseltmelerinden sonra protokol davranışını yeniden denetleyin: keşif, zorunlu sonuç türleri, sürüm hataları, MRTR ve istek
meta verileri gözlemlenebilir davranışlardır; yalnızca paket sürümünü işaretleyen bir onay kutusu değildir.

Test edilmiş bir yedekleme/geri yükleme kılavuzunu, yük devretme planını ve geri alma yapıtını;
nöbetçi sorumlusunu, saklama ilkesini ve sınırlı yeniden deneme ilkesini bulundurun. Günlükler,
veritabanı depolaması,/dizinler, gömmeler, ağ iletişimi ve boşta kapasite için bütçe ayırın. Bir sağlayıcı
hatası, uydurma gömmeler döndürmeye veya boş bir sonucu başarılıymış gibi sunmaya
izin vermez.

Bulut dağıtımı, ana bilgisayarlar arası birlikte çalışabilirlik ve hizmet düzeyi hedefleri
ilgili ortamda denetimler gerektirir.

## Bitirme projesi değerlendirmesi

| Görev | Kabul kanıtı |
| --- | --- |
| Resmî istemciyi başlatın | Güncel keşif ve beklenen başlangıç toplamlarını içeren yapılandırılmış bir rapor |
| MRTR'yi gösterin | Veritabanı işlemi yapmadan soru turu; kabul ve iptal sonuçlarını doğrulayın |
| Yetkisiz bir depoyu reddedin | Depo sağlayıcısı/çağrısı yapılmamalı ve açık bir hata verilmelidir |
| SQL parametre bağlamasını/doğrulayın | Çevrimdışı sözleşme testleri ve tek bağlantılı havuzla gerçek RLS testi |
| Veri alma sonuçlarını karşılaştırın | Yetkili anlamsal/karma sonuçlar ve gerçek gömmelerle ölçülmüş bir alaka düzeyi kümesi |
| Bir sorguyu ayarlayın | Önceki/ve sonraki planlar, aynı doğruluk ve gerçekçi gecikme verileri |
| Uygulamayı paketleyin | İncelenmiş imaj içeriği, root olmayan çalışma zamanı, gömülü kimlik bilgisi yok |
| Uzak dağıtımı tasarlayın | Test edilmiş belirteç/Origin/girişe açılmadan önce kiracı sınırı |
| Operasyonları uygulayın | Geri yükleme sonucu, geri alma ölçütleri, uyarı sorumlusu ve kimlik bilgileri ayıklanmış telemetri |

Bitirme projesini tamamlanmış saymadan önce geçerli olan her denetimi tamamlayın.
Yalnızca çevrimdışı test paketinin başarılı olması, canlı veritabanı/ve bulut davranışını
veya üretime hazır olunduğunu kanıtlamaz.

## Sorumlu biçimde katkıda bulunun

En küçük yeniden üretim örneğini, güncel SDK/özellik revizyonunu ve açıkça belirtilmiş
test komutlarını ve her örneğin kaynağını içeren değişiklikler gönderin. Depodaki
[katkı kılavuzunu](../../CONTRIBUTING.md) ve
[güvenlik politikasını](../../SECURITY.md) uygun bildirim kanalını bulmak için kullanın.

İleri çalışmalar için sınırları belirli bir iş raporu ekleyin veya farklı bir
veri alma stratejisini değerlendirin. Sırf demoyu daha esnek kılmak için sunucuyu
keyfî SQL çalıştıracak şekilde genişletmeyin.

## Öğrendikleriniz

Uçtan uca yol; güncel MCP mekaniklerini, açıkça belirlenmiş yetkileri, tutarlı bir
veritabanı modelini, gerçek veri alma bağdaştırıcılarını ve kanıta dayalı operasyonları bir araya getirir.
[Önceki: izleme](../11-Monitoring/README.md) |
[Sonraki: modül 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->