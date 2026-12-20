<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# MCP müfredatı iyileştirme raporu

## Karar ve kapsam

**Durum, 3 Aralık 2026 tarihinde şu kaynak esas alınarak güncellendi: `main` saat
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Aşağıda açıklanan geçiş PR'ları
(#1277 ile #1302) ve başlangıç yolculuğu PR'ları (#1318 ile #1332) arasındaki PR'lar
birleştirildi `main`; bu durum denetlendiğinde başka açık PR yoktu. Birinci taraf
örnekler MCP'yi hedefler `2026-07-28`, aşağıdaki kapsamlar için yerel çevrimdışı yürütme kanıtları mevcuttur. Bu
bir **güvenlik onayı veya her
SDK, dağıtım, harici entegrasyon ya da dokümantasyon parçacığı için sertifika**.

İlk denetim şu revizyonda başladı: `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`.
Birleşik kaynak doğrulama revizyonu
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Modül bazındaki aşağıdaki kanıtlar
birleştirme öncesi bu revizyonlara göre kaydedildi ve **geçmişe aittir**; güncel
barındırılan kanıtlar şu konumdadır: [CI, güncelleme kapsamı ve
yeniden üretim](#ci-update-coverage-and-reproduction). Bu rapor, tarihli
denetimde yer alan [geçmiş durum](AUDIT_REPORT.md)iddialarının yerini alır;
denetimin ilk sonuçlarını değiştirmez.

Modüller **00 ile 12** kapsanmaktadır. Oluşturulan `translations/` ve
`translated_images/` düzenlenmedi ve birinci taraf programları olarak sayılmadı.
Kimlik doğrulamalı güvenlik ham dışa aktarımları, eksiksiz uyarı kaydı, kaynak güvenliği
kanıtları ve ayrıntılı komut günlükleri bu herkese açık depoda değil, kısıtlı oturum
eserlerinde tutulmaktadır.

## Resmî temel

Resmî sürüm/spesifikasyon kaynakları 2-3 Aralık 2026'da denetlendi.
Eksiksiz spesifikasyon sürüm geçmişinde daha yeni bir kararlı revizyon veya
daha yeni bir RC bulunmadı. Daha eski olan `2026-07-28-RC` son revizyon değildir.

| Bileşen                            | Gözlemlenen hedef                                          | Resmî kanıt                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, son                                      | [Spesifikasyon][spec], [sürüm][spec-release], [değişiklik günlüğü][spec-changelog]                |
| Python SDK                           | `mcp==2.3.0`                                             | [Sürüm][python-release]                                                                  |
| TypeScript SDK                       | Modüler istemci/sunucu/çekirdek `2.4.0`; Node bağdaştırıcısı `2.1.2` | [Sürüm][typescript-release]                                                              |
| Eski monolitik TypeScript paketi | `@modelcontextprotocol/sdk` sürüm `1.32.2`             | [Sürüm][legacy-typescript-release]; monolitik bir SDK değil `2.4.0`                         |
| C# SDK'sı                               | `ModelContextProtocol` `2.4.0`                           | [Sürüm][csharp-release]                                                                  |
| Java SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rust SDK                             | `rmcp` `3.12.1`                                          | [Sürüm][rust-release]                                                                    |
| Go                                   | Uygulanamaz                                           | İzlenen Go kaynak kodu veya `go.mod` kapsam dahilinde değil                                                  |
| MCP Inspector                        | Resmî kaynak sürümü `2.17.0`                         | [Sürüm][inspector-release]; npm yapıtının başarılı kurulumu değil, kaynak kodunun yürütülmesi |
| Güvenlik / yetkilendirme             | Revizyon `2026-07-28`                                    | [Güvenlik kılavuzu][security-spec], [yetkilendirme][authorization-spec]                    |

Test edilen araç zincirleri: Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
çalışma zamanı `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`ve Rust `1.100.1`.
Bunlar **test edilmiş sürümlerdir**, bildirilen asgari çalışma zamanı sürümlerinin tümünün
çalıştığının kanıtı değildir. Araçlar ve ortamlar yalıtılmıştır; genel sistem çalışma zamanları, kimlik bilgileri,
güvenlik ayarları veya sertifika doğrulaması değiştirilmemiştir.

## Geçmiş güvenlik uyarısı anlık görüntüsü ve yerel uygulanabilirlik

> **Güncel uyarı durumu değil, geçmişe ait anlık görüntü.** Bu bölümdeki her şey
> 3 Aralık 2026'da yaklaşık 02:00-02:32 UTC arasında,
> geçiş PR'ları birleştirilmeden önce toplandı. Bu rapor için güncel uyarı durumu yeniden sorgulanmadı ve
> burada güncel durum olduğu ileri sürülmüyor. Birleştirilen değişiklikler, herhangi bir
> GitHub uyarısının kapandığını göstermez. Yetkili bir bakım sorumlusu Security
> sekmesini incelemeli ve sayfalandırılmış sorguları yeniden çalıştırmalıdır (bkz. [kalan operatör
> işleri](#documentation-and-remaining-operator-work)).

Son sayfalandırılmış API toplaması, **3 Aralık 2026'da yaklaşık 02:00
UTC'de**, başlangıçta özgün **185 kayıt kimliğinin aynısını** döndürdü
. Tüm sayfalar toplandı. Önemli bir nokta: sorgulanan uç nokta
`state=open` şunu içeriyordu: **23 Ekim'de zaten düzeltildi olarak işaretlenmiş bir kayıt**. Bağımsız bir
yinelenen sorgu bu tutarsızlığı doğruladı. Kayıtların gerçek durumları sayıldığında
şu sonuç elde edildi: **184 açık uyarı**, 185 değil. Geçmişe ait dışa aktarım, düzeltilmiş kayıt sessizce silinmeden saklanmıştır.
Son sorgu, saat **02:32 UTC'de**
şunu döndürdü: **182 açık kayıt ve önceden düzeltilmiş olan kayıt**. Doğrudan bireysel
API okumaları, temel durumdaki güncelliğini yitirmiş diğer iki kritik kaydın 02:28'de düzeltildiğini
doğruladı. O sırada henüz
birleştirilmemiş olan geçiş PR'larına hiçbir kapatma atfedilmemektedir.

| Önem derecesi  | Önceki açık | Son açık | Yerel olarak özgün aralığın dışına yeni çıkan | Denetim sırasında düzeltildiği anlaşılan, temel durumdaki eski kayıtlar | Yerel olarak hâlâ özgün aralıkta |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Kritik  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Yüksek      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Orta    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Düşük       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Toplam** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Bunlar **uyarı örneği sayılarıdır**, benzersiz tavsiyelerin veya kanıtlanmış istismar
yollarının sayısı değildir. Uzlaştırmada, her tavsiyenin sağlanan aralığı özgün
ve işlenmiş entegrasyon kilit dosyalarıyla karşılaştırıldı:

- **75** örnekte özgün aralıklarının dışında paketler bulunuyordu.
- **98** örnekte yeniden oluşturulan bağımlılık ağaçlarında bulunmayan paketler vardı.
- **9** örnek, kaldırılmış ve kullanımdan kalkmış bağımlılık bildirim dosyalarıyla ilgiliydi.
- **Başlangıçta açık olan 2 kayıt** temel durumda zaten temizlenmişti ve
  anlık görüntü sırasında GitHub tarafından düzeltildi olarak işaretlendi.
- **Düzeltilmiş 1 ek kayıt** da temel durumda zaten temizlenmişti.

Bulunmaması bir test sonucu değildir: yerine geçen programlara ilişkin kanıtlar ayrıca kaydedilmiştir.
Yerel aralık karşılaştırması, tüm tavsiyelerin yeniden taranması, bir uyarının
kapatılması veya GitHub'da kapanması anlamına gelmez. Push banner sayıları, filtrelenmemiş
dönen satır sayılarıyla değil, ilgili gerçek açık durumlarla uyuşuyordu.

| Kaynak veya ayar                  | Gözlemlenen sonuç ((anlık görüntü))                   | Kalan işlem                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Açık Dependabot / kapatılmış        | `182` / `0`; dönen sonuçlarda ek bir düzeltilmiş kayıt vardı | PR'lar birleştirildiğine göre sayfalandırılmış sorguyu yeniden çalıştırın ve durumları şimdi inceleyin                  |
| Açık kod tarama uyarıları          | `0`                                          | Boş bir listeden tarayıcı yapılandırmasının eksiksiz olduğu sonucunu çıkarmayın                            |
| Depo tavsiyeleri              | `0`                                          | Açıklanmamış kusurların bulunmadığının kanıtı değildir                                               |
| Gizli bilgi tarama uyarıları             | **DOĞRULANMADI**, HTTP `404`                   | Yönetici, erişilemez olma durumunu taramanın devre dışı olmasından ayırt etmelidir                  |
| Açık, Dependabot tarafından oluşturulmuş PR'lar       | `0`                                          | Düzeltme PR'ları bot PR'ları değil, elle hazırlandı                                   |
| CodeQL varsayılan kurulum yapılandırması | **DOĞRULANMADI**, HTTP `403`                   | Yönetici, etkin ayarları incelemelidir                                             |
| Güvenlik güncellemeleri / uyarı ayarları | **DOĞRULANMADI**, HTTP `404`                   | Hiçbir ayar değiştirilmedi                                                                  |
| Özel bildirim                  | API şu yanıtı döndürdü: `enabled: false`                | Şunları izleyin: [SECURITY.md](SECURITY.md) ve MSRC; onay almadan alternatif bir yöntemi etkinleştirmeyin |

Özel **185 satırlı Uyarı Kaydı** anlık görüntüde açık olan 182 kaydın
tamamını ve temel durumda zaten düzeltilmiş üç kaydı saklar. Kaynak/kimliği,
GHSA/CVE, CVSS, paket/ekosistemi, bildirim dosyası ve temel satırlar, örnek, etkilenen
aralık, ilk yamalı sürüm, bağımlılık ilişkisi, bot PR durumu, UTC cinsinden yaş,
temel durum ve/güncel sürümler, GitHub durumu, düzeltme grubu ve karar bilgilerini içerir. Eksik API
verileri açıkça **DOĞRULANMADI**. olarak belirtilir. Temel durumda önceden düzeltilmiş üç kayıt
bu değişikliklere atfedilmemiş ve kapatılmamıştır. Bu çalışmada canlı ortamda kapatılan bir kayıt
olduğu ileri sürülmemektedir.

### Bağımlılık düzeltme grupları

Aşağıdaki sekiz PR'ın tümü `main` 3 Aralık 2026'da birleştirildi.

| Kapsam                     | Özgün örneklerden yeni ele alınanlar | Güvenlik PR'ı     | Güncel geçiş |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Modül 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Rust dahil Modül 03 |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Modül 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Modül 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

Modül 04'ün eksiksiz geçişi (#1301) eski, asgari bağımlılık
güncellemesinin (#1282)yerine geçer; ikisi de birleştirildi. Örnek sayıları, yukarıdaki anlık görüntüde kaydedilen özgün aralık
uzlaştırmasına aittir ve güncel uyarı sayısı değildir.

## Geçiş ve yerel yürütme izleyicisi

Bu tablodaki tüm PR'lar `main` (3 Aralık 2026'da)birleştirildi. Yerel
kanıt, her PR'ın birleştirme öncesi kaynak kodunda kaydedildi; `main`üzerinde değil. Daha sonraki
barındırılan `main` çalıştırma, [CI, güncelleme kapsamı ve
yeniden üretim](#ci-update-coverage-and-reproduction). **BAŞARILI** belirtilen
yerel denetimin kaydedilen kaynak kodunda geçtiği anlamına gelir. Sağlayıcı taklitleri, canlı sağlayıcı erişimini kanıtlamadan SDK
entegrasyonunu sınar. Paylaşılan test paketleri ve örtüşen
yerel/Inspector denetimleri bağımsız uygulama
sayıları olarak toplanmamalıdır.

| Modül | Eylem ve kanıt                                                                                                                                                                                                                   | Birleştirilen PR       | Açık sınır                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Düzeltilen ana makine/istemci/model rolleri, keşif, MRTR, federasyon ve veri denetimi iddiaları; dört yerel başvuru ve kapsamı belirlenmiş Markdown lint denetimi başarılı                                                                                           | [#1293][pr1293] | Üç diyagram kaynak kodu düzeyinde incelendi, ancak görüntülenerek test edilmedi                                                                                  |
| 01     | Uydurma/eski dört dilli API'ler değiştirildi; C#/Java derlemesi, Python/JS yükleme/söz dizimi denetimi başarılı; sınırlı gerçek kablo üzerinden 36 etkileşim; son JSON şema denetimleri                                                                                | [#1302][pr1302] | Satır içi örnekler ayrı ayrı test edildi; tüm upstream uygunluğu onaylanmadı                                                    |
| 02     | Güncel OAuth/güvenlik dersleri ve korumalı resmî SDK örneği; temiz npm kurulumu/derleme, 21 test, ayrı korumalı Inspector listesi/iki çağrı                                                                                      | [#1284][pr1284] | Tarayıcı/sağlayıcı/CIMD/bulut entegrasyonu ve son danışma güncellemesi doğrulanmadı                                          |
| 03     | 14 npm kökünün tümü geri yüklendi; 13 derleme, JS söz dizimi, altı odaklı test paketi ve 14 merkezi protokol denetimi; yedi .NET derlemesi/paylaşılan duman testi; altı Java kökü/19 test; altı Rust yerel grubu; 46 Python denetimi                              | [#1289][pr1289] | Bir Python alt süreç başlatma zaman aşımı yaşandı; değişiklik yapılmadan yinelenen eksiksiz çalıştırma başarılı oldu; canlı modeller/kimlik/düzenleyici/dağıtım doğrulanmadı |
| 04     | JS/TS için dört gerçek protokol testi; Python/sayfalandırma için beş test ve her iki belgelenmiş istemci; .NET bağımsız ve Aspire tarafından yönetilen HTTP duman testi; üç Java testi ve temiz verify; sekiz Inspector işlemi                                | [#1301][pr1301] | Tamamlama verileri açıkça simüle edilmiştir; bulut dağıtımı ve son npm-audit güncellemesi doğrulanmamıştır                              |
| 05     | Eski arka kanallar, açık ve güncel akışlar, sağlayıcı tarafından yönetilen çağrılar ve çalıştırılabilir örneklerle değiştirildi; 31 Python denetimi, dört Java testi, çevrimdışı not defteri denetimleri ve beş Inspector işlemi                                      | [#1285][pr1285] | Canlı Azure/Foundry/arama/aracıları/kalite ve NVD taraması doğrulanmadı                                                             |
| 06     | Uydurma standart kitaplık/katkı API'leri, sınırlı gerçek CSV sunucusuyla değiştirildi; altı test, belgelenmiş istemci ve Inspector liste/filtre çağrısı başarılı                                                                                   | [#1296][pr1296] | URL veya/dosya erişimi yok; yayımlama ve diğer platformlar doğrulanmadı                                                                 |
| 07     | Desteklenmeyen API'ler değiştirildi/istatistikler/uyumluluk iddiaları; kaynaklara dayalı üç sentetik senaryoyla; dokuz test, istemci ve Inspector listesi/ondalık kaybı kontrolü başarılı                                                                  | [#1298][pr1298] | Klinik geçerlilik veya canlı EHR/finans/sağlayıcı iddiası yok; harici sunucu revizyon desteği doğrulanmadı                          |
| 08     | Eksik sözde kod, güncel belge arama ve istemci iş akışıyla değiştirildi; yedi yeni test, korunan altı SQLite yan dosyası testi ve Inspector listesi/arama kontrolü başarılı                                                               | [#1297][pr1297] | Yan dosya, MCP uç noktası değil, sıradan bir Python yardımcı modülüdür                                                                     |
| 09     | Chainlit kaldırıldı/Semantic Kernel `mcp<2` engeli; mevcut yerel stdio/HTTP varsayılanı ve sınırlandırılmış çalışma planı CLI'ı; 11 unittest kontrolü, derleme ve belgelenmiş komutlar başarılı                                                           | [#1286][pr1286] | Herkese açık Learn uç noktası modern keşif isteğini reddetti; isteğe bağlı, açıkça belirtilen eski sürüm birlikte çalışabilirliği ayrıdır                        |
| 10     | Güncel SDK laboratuvarları birleştirildi ve eski, paketlenmiş Inspector ağaçları kaldırıldı; karma kilitli pip ve sabitlenmiş uv ortamlarında 17 test; gerçek dinleyiciler, Chromium, geçici Git ve yakalanan düzenleyici başlatma işlemi; CLI ve gerçek Inspector GUI kanıtı | [#1290][pr1290] | Canlı çıkarım, kimlik doğrulamalı Toolkit/Copilot kullanıcı arayüzü, harici klon ve gerçek düzenleyici GUI'si doğrulanmadı                             |
| 11     | Tek bir standart veritabanı eklendi/13 ders için RAG uygulaması; 39 test başarılı, canlı veritabanıyla bir test atlandı; gerçek keşif regresyonu ve Inspector araç kontrolleri                                                                                 | [#1283][pr1283] | Canlı PostgreSQL/RLS, kimlik, gömmeler, dağıtım ve yük doğrulanmadı                                                     |
| 12     | Araç kurulumu ve uyumluluk düzeltildi/güvenlik sınırları; yerel ve harici hedefler başarılı; mevcut hesap makinesi ve ham modern kontroller başarılı                                                                                   | [#1288][pr1288] | Güncel uygulama kullanıcı arayüzü/OAuth/bulut adımları uygulanmadı                                                                                 |

Sınırlandırılmış güncel envanter, özgün 77 aday kök dizine ek olarak
yeni eklenen paylaşımlı paketleri ve değiştirme örneklerini içerir. Envanter,
bildirilen bağımlılıkları test edilen çalışma ortamlarından ve gözlemlenen iletişim
davranışlarından ayrı olarak kaydeder. Belgesel dersler, toplu kök dizinler, not defterleri, yardımcı modüller, istemciler ve
kaldırılmış başlatma paketleri, bağımsız çalışan sunucular olarak raporlanmaz.
Mevcut SDK bildirimleri ve kilit dosyaları, kaydedilen yerel kanıtlarla yeniden üretilebilirlik için korunmuştur;
kalıcı uyumluluk garantileri olarak değil. Modül 09 varsayılanındaki eski
kısıtlama kaldırıldı. Korunan hiçbir bildirim `mcp<2` özgün uyarı aralıklarına yönelik bir düzeltmeyi engellemiyor; bu sonuç, engellenmiş yeni güvenlik açığı taramalarının
yerine geçmez. Özel sabitleme kararı envanteri, gerçek SDK bildirimlerini proje adları veya
özellikleriyle ilgili geniş arama sonuçlarından ayırır.
özellikler.
özellikler.

## Protokol ve güvenlik kılavuzu değişiklikleri

| Gereksinim             | Uygulanan veya sınanan                                                                                                             | Sınırlama                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Durum tutmayan çekirdek          | Gerçek keşif; istek `_meta`, sunucu kimliği, eksiksiz sonuçlar; eski sürüm el sıkışması yok/test edilen modern yollarda oturum başlığı        | Yukarı akıştaki SDK için kapsamlı bir uygunluk paketi değildir                                                            |
| Aktarım               | Yerel stdio ve Streamable HTTP istemcileri/sunucular; modern HTTP yönlendirmesi/sonuç kontrolleri                                                  | Üretim proxy'si, tarayıcı, dağıtım ve origin ilkeleri ortama özgü doğrulama gerektirir              |
| MRTR                    | İstemcinin sahip olduğu gerçek girdi çözümleme/uygulanabilir örneklerde sağlayıcı entegrasyonu, türlenmiş yanıtlar ve korunan durum                 | Bütünlük, tek kullanımlık tüketim veya etki idempotansı anlamına gelmez; tam yetkili bir yeniden oynatma etkiyi yineleyebilir |
| Keşif kanıtı      | Python istemcileri keşif isteğini açıkça gönderir, `DiscoverResult`doğrular ve ardından bu bilgiyi kullanır                                                   | Zorunlu mod `discover()` tek başına sentetik önbelleğe alınmış veri döndürebilir ve ağ üzerinden gerçekleştiğinin kanıtı değildir                       |
| Sonuç/önbellek davranışı   | Ham kontroller şunları kapsar: `resultType`, önbellek alanları, sunucu kimliği, belirleyici listeleme ve geçersiz/adlandırılmış paketlerde eksik girdiler       | Inspector normalleştirmesi her ham alan için kanıt oluşturmaz                                                 |
| Sayfalama              | Değişmez 12 kaynaklı katalog, dört öğelik sayfalar, imleç doğrulama, okunabilir girdiler ve eski/geçersiz imleç hataları                  | Üretimde çok yazarlı anlık görüntü semantiği iddiası yoktur                                                      |
| Kullanımdan kaldırılmış özellikler     | Örnekleme/Kökler/Günlük kaydı ayrımları, güncel alternatifler, isteğe bağlı abonelikler/ilerleme ve Tasks uzantısı etiketlemesi                | Her isteğe bağlı uzantının dağıtıldığı veya sınandığı iddia edilmiyor                                            |
| OAuth ve yetkilendirme | Kaynak sunucusu ile istemci/sağlayıcı sorumlulukları, hedef kitle/veren/kapsam kontrolleri, belirteç aktarımı yok, CIMD/PKCE/SSRF kılavuzu | Etkileşimli veren entegrasyonu ve üretim ortamındaki çok kiracılı denetimler doğrulanmadı                              |
| Güven ve yan etkiler  | Çağırana bağlı yetkilendirme, sınırlandırılmış girdiler, en az ayrıcalık, güvenilmeyen araç içeriği ve uzlaştırma kılavuzu                      | Tanıtıcıların, ek açıklamaların veya içerik filtrelerinin yetkilendirmeyi uyguladığına dair genel bir iddia yoktur                         |

Takip edilen kaynaklarda yapılan eski kalıp araması **19** eşleşme buldu; bunlar körü körüne kaldırılmak yerine sınıflandırıldı: dört geçerli C
stdio-builder çağrısı, oturum başlıklarının# bulunmadığını doğrulayan altı assertion, gömülü bir MRTR örnekleme yöntemi assertion'ı, bir RSA
anahtar oluşturucu başlatması ve SDK'nın sınıfını kullanan yedi
kullanım/testte kullanım `ClientSession`
Bunlar eski sürüm ağ davranışını kanıtlamaz. Geçmiş karşılaştırmalar,
açık harici uyumluluk modları, CLI takma adları ve kullanımdan kaldırılmış özelliklere dair
açıklamalar, bilerek bu şekilde etiketlenmeye devam ediyor.

Değiştirilen üretim güven sınırları, bağımsız ve odaklı bir statik incelemeden geçti; inceleme
sonucunda **gözden geçirilen kapsamda güven düzeyi yüksek yeni bir kaynak güvenlik açığı bildirilmedi.
Kapsam**. genel taban çizgisi, çalışma zamanı, bağımlılık, dağıtım veya resmî bir güvenlik
değerlendirmesi değildi. Sınırlandırılmış kanıtlarda SDK uç durumlarına ilişkin sınırlamalar korunmuştur; hiçbir
hassas bulgu kamuya açık bir güvenlik duyurusu olarak yayımlanmamıştır.

## Tarayıcı kanıtları ve eksikler

| Kontrol                           | Mevcut kanıt                                                                                                              | Niteleme                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Özgün GitHub uyarı aralıkları    | Özgün 185 kimliğin tamamı 3 Aralık anlık görüntüsünde uzlaştırıldı: 182 açık, taban çizgisine göre eski olan üçü düzeltildi; yerel ortamda 182'si yeni temiz       | Geçmişe ait; mevcut uyarı durumu veya yeni güvenlik açığı kapsamı değildir ve bu çalışmaya canlı kapatma atfedilmemiştir         |
| npm denetimleri                      | Kapsamı belirlenmiş birkaç denetim başarılı oldu; son yenilemelerin birçoğu HTTP `429`döndürdü; doğrudan uç noktadaki TLS hataları kaydedildi            | **DOĞRULANMADI** hata verenlerde; önceki yalnızca güvenliğe yönelik grafikler modern geçiş denetimi sonuçları değildir             |
| NuGet                           | Derlenmiş sahip denetimlerinde on iki proje taramasında bilinen güvenlik açığı bildirilmedi                                           | Tüm uygulama güvenliğinin kanıtı değildir                                                                        |
| Cargo                           | Düzeltme sonrasında altı yerel denetim başarılı oldu; bilgilendirici bakım uyarıları korundu                                       | Güvenlik açığı eşleşmeleri ve GitHub uyarı örneği sayımları farklı ölçümlerdir                                     |
| Java dependency-check           | NVD veritabanı/API erişimi eksik                                                                                            | **DOĞRULANMADI**, temiz tarama değil                                                                             |
| Python                          | Önceki yerel denetim kanıtları korundu; yeni sabitlenmiş ortamlar bağımlılıkları yükleyip başarılı oluyor `pip check`                                  | Bağımlılık tutarlılığı, güvenlik açığı taraması değildir; önceki sonuçlar her nihai ortamı doğrulamaz |
| Denetleyici için isteğe bağlı kaynak derlemesi | Modül 10'un açık geçersiz kılmaları: root, web ve launcher denetimleri sıfır sonuç verdi; ayrı CLI alt projesi yenilemesi başarısız oldu `429`/TLS | Kaynak sürümü, npm yayımı, CLI, GUI ve tüm ağaç denetimi ayrı iddialardır                           |
| CodeQL                          | Modül 03 PR kontrolleri beş dil analizini başarıyla geçti; [`main` şu adresteki çalıştırma `5fea3b7`][main-codeql] altısının tümünü geçti (Actions ekler)   | Gözlemlenen çalıştırmalar depo genelindeki yapılandırmayı kanıtlamaz; varsayılan kurulum ayarları **DOĞRULANMADI**       |
| Gizli bilgiler                         | Son sansürlenmiş çalışma ağacı taramasında değişmemiş, süresi dolmuş bir laboratuvar JWT'si bulundu; doğrulanmış etkin kimlik bilgisi yok; API'ye erişilemiyor         | Etkin kimlik bilgilerinin geçerliliğini veya tüm geçmişi taramaz; rotasyon ya da geçmişi yeniden yazma yapılmadı                      |

Inspector CLI kontrollerinde resmi kaynak commit'i kullanıldı
`2069a1a4d8c777360621f4c90c04017012bd5fae`. Sürüm `2.17.0` yürütülmesi
bu kaynaktan doğrulandı. npm yayım eşleşmesi doğrulanamadı.
Modül 10, dar kapsamlı ve tekrarlanabilir isteğe bağlı araç geçersiz kılmalarını ve ayrı
GUI kanıtını belgeler; bu sonuçlar başka yerlerde kullanılan değiştirilmemiş CLI ağacını sertifikalandırmaz.

## CI, güncelleme kapsamı ve yeniden üretim

[PR #1281][pr1281] yol filtreli yerel doğrulama, manifest keşfi,
paylaşılan paket bağımlılık kenarları ve Dependabot kapsamı ekledi. Şu dala birleştirildi:
`main`.

### Güncel barındırılan kanıtın bulunduğu `main`

Şu `main` commit'te `5fea3b7f8d0919dd089a52c916daa0c89d44602c`, tüm
geçiş ve yeni başlayanların yolculuğu PR'larını içeren:

- Örnek [doğrulama çalıştırması][main-ci] (push olayı; [iş akışı
  tanımı](.github/workflows/samples-ci.yml)) **başarılı oldu: 29 işin 29'u
  geçti**. Bunlar seçim işinden ve **28 yerel yürütme biriminden**
  (6 Cargo, 8 Maven, 3 npm, 2 NuGet ve 9 pip)oluşur. Hiçbiri atlanmadı.
- CodeQL [çalıştırması][main-codeql] altı analizin tümünü **başarıyla** geçti: Rust,
  Actions, Python, JavaScript,/TypeScript, Java,/Kotlin ve C#. GitHub olay türünü
  olarak bildirdi: `dynamic`etkin varsayılan kurulum yapılandırması ise
  **DOĞRULANMADI** (bkz. [ayarlar tablosu](#historical-security-alert-snapshot-and-local-applicability)).
- Aynı commit'te yerel olarak yeniden çalıştırma, **50** altyapı regresyonlarını
  (başarıyla geçti; aşağıdaki önceki anlık görüntüde 49)kaydedilmişti. Tam seçim raporu yeniden
  şu sayıda **71** ekosistem/dizin girdisi **99** izlenen
  manifest ve kilit dosyalarını, **28** yürütülebilir birimleri ve **43** kapsanan üyeleri
  tespit etti.

Daha sonraki yeni başlayanların yolculuğu PR'ları çoğunlukla belgelendirme değişiklikleridir, ancak dördü
(#1323, #1325, #1329 ve #1332) not defterlerini, kodu veya testleri de değiştirdi; ayrıca
PR #1332 örnek kayıt defterini değiştirdi. Bu değişiklikler, modül
izleyicisinin birleştirme öncesi kanıtından sonra geldi; şu tarihteki başarılı barındırılan çalıştırma `main` bunları kapsıyor.
Bu çalıştırma; canlı sağlayıcı erişimini, grafik araçları veya
yardımcı teknolojilerin davranışını, Windows belirteç dosyası gizliliğini ya da her bir satır içi
belgelendirme örneğini doğrulamaz.
Modül 00, 01 ve 12'nin barındırılan yürütme birimi yoktur; kanıtları
yukarıda kaydedilen önceki yerel ve satır içi kontrollerdir, barındırılan matris değil.

### Birleştirme öncesi geçmiş kanıtlar

Daha önceki tümleşik kaynak anlık görüntüsünde (`a76d99d1…`):

- **77** özgün denetim adayları açık sınıflandırmalarını koruyor.
- **71** tespit edilen ekosistem/dizin girdisi **99** izlenen manifest
  ve kilit dosyalarını kapsıyor.
- **28** yerel yürütme birimleri kendilerini ve **43** paylaşılan paket
  üyelerini kapsıyor; bu 71 girdiden hiçbiri sessizce dışarıda bırakılmıyor.
- **49** Altyapı regresyonları, gerçek Dependabot-YAML
  kapsamı, bağımsız istemci/sayfalandırması,/yardımcı yönlendirmesi ve izlenen çözüm
  yolları dâhil olmak üzere başarıyla geçti.
- Yeniden oluşturulan statik envanterde **72** bağımlılık bildirimleri ve
  ayrıştırılmış **96** Python dosyaları bulundu. Sözdizimi ayrıştırması program yürütme değildir.

Sayılar farklı ve açık paydalar kullanır. Paylaşılan bir paket, her üretim projesi için yinelenmez.
Satır içi Markdown örneklerinin tümü iş akışı tarafından yürütülmez;
Modül 01'in ayrı dört dildeki kanıtı
barındırılan matris kapsamıymış gibi sunulmamalıdır.

Birim başına kesin kurulum/derleme/ve test bağımsız değişkeni dizileri
[örnek kayıt defterinde](../../.github/samples.json) tutulur ve
[çalıştırıcı belgelerinde açıklanır](.github/scripts/README.md). Eksik komutlar, sıfırdan farklı
çıkış kodları ve boş test keşfi atlanmak yerine hata verir.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

Yukarıdaki komut yerel bir seçim raporu oluşturur; oluşturulan günlükleri
veya kimlik doğrulamalı dışa aktarımları commit etmeyin. Python sözdizimi derlemesi bir paketleme derlemesi değildir;
seçicinin başarılı olması da uygulama matrisinin başarılı olduğu anlamına gelmez.

İlk [tümleştirme çalıştırması][initial-ci] hatalı bir Modül 04 çözüm
yolu ve daha önceki Modül 08'e ait eksik/10 manifest nedeniyle başarısız oldu. Eksik manifestler
ilgili geçişlerle eklendi. İkinci çalıştırma çözüm yolu kusurunu doğruladı. Bu kusur
PR'da düzeltildi: #1281; ayrıca düzeltme öncesinde başarısız olan bir regresyon testi eklendi. İkinci
çalıştırma, Modül 08'in/10 değişikliği dâhil kalan 28 işini geçti.
Düzeltilmiş [birleşik kaynak çalıştırması][final-ci] birleştirme öncesi revizyonu doğruladı:
`a76d99d1…`: **BAŞARILI: 29 işin 29'u geçti**. Bunlar keşif
ve altyapı işinin yanı sıra tüm **28 yerel yürütme birimini içeriyordu.**. Sonuç okunduğunda hiçbir iş
beklemede, iptal edilmiş, başarısız veya atlanmış değildi. Belgelenmiş
test durumu atlamaları (örneğin canlı veritabanı durumu) yine geçerlidir; başarılı işler
canlı tümleştirme kapsamını veya satır içi belgelendirme örneklerinin tümünü doğrulamaz.

### Tümleştirme geçmişi

Modül PR'ları yerel yığınlar ve bağımsız PR'lar olarak hazırlandı, ardından
şu sürüme `main` 3 Aralık 2026'da birleştirildi. Önceki inceleme sırası
referans olması için korunmuştur:

- Yerel yığın **1287**: [#1278][pr1278] ardından [#1284][pr1284].
- Yerel yığın **1299**: [#1279][pr1279], [#1289][pr1289]ardından [#1301][pr1301];
  Modül 04'ün .NET paketi, Modül 03'ün yardımcısını kullanır.
- Yerel yığın **1300**: [#1277][pr1277] ardından [#1290][pr1290].
- Kalan modül PR'ları bağımsızdı. Kök dizindeki geçmiş belgeleri güncellemeleri
  şurada; [#1280][pr1280]bu rapor ve CI altyapısı ise şuradadır:
  [#1281][pr1281].

Yığın tabanı/sırası,/başlık ve/kuyruk korumaları kayıt öncesinde ve kesin olarak denetlendi
son koşullar daha sonra doğrulandı. Yığın kaydı **birleştirmedi** kendi başına
PR'ları, otomatik birleştirmeyi etkinleştirmedi, uyarıları kapatmadı, diğer sahiplerin dallarını yeniden temellendirmedi veya değiştirmedi
ayarları. Sonraki birleştirmeler PR geçmişinde kaydedilmiştir.

## Dokümantasyon ve kalan operatör işleri

Başlangıçta doğrulanan eksik yerel başvurular ve kullanımdan kaldırılmış hedefler
ilgili modül PR’leri üzerinden düzeltildi veya kaldırıldı. Yedek bağlantılar
kontrol edildi, tahmin edilmedi. Erişimi kısıtlı/koşullu hedefler
açıkça doğrulanmamış durumda. Kapsamı sınırlı lint bulguları, tüm depoda sorun olmadığı
iddiası anlamına gelmez: korunan biçimlendirme bulguları, özellikle Modüller 01/02/04 ve
bazı ileri düzey içeriklerdeki uzun satırlar, ilgili PR’lerde açıklanmıştır. Birleştirme öncesinde yapılan kapsamlı
Markdown bağlantısı taramasında **818 yerel başvuru** içeren **174
belge**. bulundu. **449**, **441** harici hedeften başarılı yanıt alındı; sekizi
reddedilen/koşullu yanıtlar, ağ zaman aşımları veya anonim kullanıcılara HTTP 404 döndüren iki
GitHub sosyal gezinme sayfası nedeniyle doğrulanmamış durumda. Bağlantı noktaları, ham HTML,
çalışma zamanı URL’leri ve oturum açılmış kullanıcı arayüzü davranışları doğrulanmadı. Bu yenilemede İngilizce belgeler üzerinde ayrıca yapılan, yalnızca yerel bağlantıları kapsayan
tarama (haricinde `translations/` ve
`translated_images/`) şunları **1.520 yerel dosya başvurusu** içeren **175**
belge buldu ve gerçekten eksik bir hedefe rastlamadı; işaretlenen tek öğe,
içindeki bir kod çiti `03-GettingStarted/10-advanced/README.md`için yanlış pozitifti. Bu taramada
yukarıdaki geçmiş rakamlardan farklı bir sayım yöntemi kullanıldığından iki küme
karşılaştırılabilir değildir. Ayrıca hâlâ **DOĞRULANMAMIŞ**
olan harici bağlantılar yeniden kontrol edilmedi.

Değiştirilen her İngilizce Markdown kaynağı, incelemeden sonra yeniden çevrilmelidir. Her
modül ve başlangıç yolculuğu PR’sinde kaynak yollarının tamamı listelenmiştir; erişimi kısıtlı
son `retranslation-paths.json` geçiş PR’leri için yolların birleşimini sunar. Bu
yenileme ayrıca `README.md`, `changelog.md` ve `REMEDIATION_REPORT.md`.
Oluşturulan çevirileri elle düzenlemeyin. Şu `main` commit `5fea3b7`, hiçbir commit
dokunmadı `translations/` 2 Aralık 2026’dan bu yana; bu nedenle çevrilmiş kopyalar geride kaldı.
Yalnızca `samples-ci.yml` altında izleniyor
`.github/workflows/`; başvuru yapan çeviri iş akışı `AGENTS.md` bu depoda bulunmuyor. Bakım sorumluları, yeniden oluşturmanın çalıştığını varsaymak yerine
bakımı yapılan Co-op Translator sürecini doğrulamalıdır.
Remaining actions require an authorized maintainer or approved environment:

Kalan işlemler için yetkili bir bakım sorumlusu veya onaylı bir ortam gerekir:

1. PR’ler birleştirildiğine göre, sayfalandırılmış tüm uyarı dışa aktarımlarını ve güncel yerel güvenlik danışma taramalarını yeniden çalıştırın; sonuçları yukarıdaki geçmiş anlık görüntüyle karşılaştırın.
   PR’ler birleştirildiğine göre, sayfalandırılmış tüm uyarı dışa aktarımlarını ve güncel yerel güvenlik danışma taramalarını yeniden çalıştırın; sonuçları yukarıdaki geçmiş anlık görüntüyle karşılaştırın.
   Birleştirilmiş yamaları kapatılmış uyarılar olarak değerlendirmeyin. Herhangi bir uyarıyı kapatmadan önce
   başlangıç çizgisinde eski kalmış üç kaydı uzlaştırın.
2. Gizli bilgi taramasını, push protection’ı, güvenlik güncellemesi ayarlarını ve CodeQL kapsamının etkinliğini doğrulayın. Hassas bildirimler için MSRC yönergelerini izleyin.
   Hassas bildirimler için MSRC yönergelerini izleyin.
3. Onaylı kaynaklar ve kimlik bilgileriyle canlı issuer/PKCE/CIMD, veritabanı/RLS, model, bulut/proxy, kullanıcı arayüzü ve
   dağıtım kontrollerini tamamlayın. Mock’ları
   veya loopback test düzeneklerini bu entegrasyonlar olarak değerlendirmeyin.
4. Yukarı akış SDK sınırlamalarını ve engellenen tarayıcı kanıtlarını inceleyin; tam uyumluluk iddiasında bulunmadan önce
   uyumluluk test paketinin tamamını doğrulayın.
5. Çevirileri bakımı yapılan süreç üzerinden yeniden oluşturun ve
   çalıştığını doğrulayın; çünkü birleştirilen İngilizce değişiklikler henüz çevirilere yansımadı.

**Özetle:** geçiş ve başlangıç yolculuğu değişiklikleri
`main`. `5fea3b7`Hosted Sample’da (29 işin 29’u) ve CodeQL’in
(altı analizinin altısı) başarıyla tamamlandı; birinci taraf eğitim örnekleri için güncel
çevrimdışı çalışan alternatifler mevcut ve kalan eksikler kayda geçirildi. Bu rapor için güncel Security sekmesi durumu yeniden sorgulanmadı:
geçmiş anlık görüntüdeki 182 açık uyarı
birleştirmelerden öncedir ve güncel bir sayı değildir.
Dağıtım, tarayıcı ve protokol sertifikasyonunun tamamlandığı **kanıtlanmış değildir.**.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[spec-release]:
  https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28
[spec-changelog]:
  https://modelcontextprotocol.io/specification/2026-07-28/changelog
[python-release]:
  https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0
[typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0
[legacy-typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2
[csharp-release]:
  https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0
[java-release]:
  https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0
[spring-release]:
  https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0
[rust-release]:
  https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1
[inspector-release]:
  https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0
[security-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[authorization-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[initial-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47016674150
[final-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47019905957
[main-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840
[main-codeql]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357
[pr1277]: https://github.com/microsoft/mcp-for-beginners/pull/1277
[pr1278]: https://github.com/microsoft/mcp-for-beginners/pull/1278
[pr1279]: https://github.com/microsoft/mcp-for-beginners/pull/1279
[pr1280]: https://github.com/microsoft/mcp-for-beginners/pull/1280
[pr1281]: https://github.com/microsoft/mcp-for-beginners/pull/1281
[pr1282]: https://github.com/microsoft/mcp-for-beginners/pull/1282
[pr1283]: https://github.com/microsoft/mcp-for-beginners/pull/1283
[pr1284]: https://github.com/microsoft/mcp-for-beginners/pull/1284
[pr1285]: https://github.com/microsoft/mcp-for-beginners/pull/1285
[pr1286]: https://github.com/microsoft/mcp-for-beginners/pull/1286
[pr1288]: https://github.com/microsoft/mcp-for-beginners/pull/1288
[pr1289]: https://github.com/microsoft/mcp-for-beginners/pull/1289
[pr1290]: https://github.com/microsoft/mcp-for-beginners/pull/1290
[pr1293]: https://github.com/microsoft/mcp-for-beginners/pull/1293
[pr1296]: https://github.com/microsoft/mcp-for-beginners/pull/1296
[pr1297]: https://github.com/microsoft/mcp-for-beginners/pull/1297
[pr1298]: https://github.com/microsoft/mcp-for-beginners/pull/1298
[pr1301]: https://github.com/microsoft/mcp-for-beginners/pull/1301
[pr1302]: https://github.com/microsoft/mcp-for-beginners/pull/1302

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->