# MCP müfredatı doğrulama denetimi

> **2 Aralık 2026 tarihli geçmiş temel çizgi:** Bu kısmi rapor
> özgün denetim anlık görüntülerini ve örnek sonuçlarını korur; güncel bir geçiş
> durum raporu veya güvenlik onayı değildir. Bkz.
> [iyileştirme raporu](./REMEDIATION_REPORT.md) sonraki değişiklikler, güncel
> doğrulama kapsamı ve kalan engeller için. Bu eşlikçi rapor
> ayrı olarak [PR'da #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> göreli bağlantısının çalışması için söz konusu PR'ın birleştirilmesi gerekir.
>
> **Düzeltme, 3 Aralık 2026:** Koordinasyon denetiminin
> her kaydın gerçek durumunu incelemesi, 185 kayıtlı dışa aktarımın her ikisinde de
> **184 açık uyarı bulunduğunu** (21 kritik, 45 yüksek, 96 orta, 22 düşük) ve bir orta
> uyarının bu denetimden önce, 23 Ekim'de zaten düzeltildiğini ortaya koydu. Bağımsız
> sayfalandırılmış bir sorgu bu durumları doğruladı. 184 sayısı veren anlık bildirim
> doğruydu; döndürülen 185 kayıt, 185 açık uyarı anlamına gelmiyordu. Önerilen yamalara
> canlı kapatma atfedilmemiştir. Aşağıdaki özgün sayılar
> düzeltilmiş güncel durum toplamları olarak değil, tarihsel raporlama olarak korunmuştur; bkz.
> [iyileştirme raporu](./REMEDIATION_REPORT.md) nihai mutabakat için.
> Kapatılmış Dependabot
> uyarıları, açık kod tarama uyarıları ve depo güvenlik bildirimlerinin her biri
> sıfır sonuç verdi; bu sayılar tarayıcı kapsamını kanıtlamaz. Gizli bilgi taraması
> HTTP 404, güvenlik ayarları ise HTTP 403/404 döndürdü; bu nedenle bunlar
> DOĞRULANMADI **DOĞRULANMADI**. Açık PR'lardaki yamalar, canlı uyarı kapatmaları değildir.

## Yönetici özeti

**Durum: kısmi; güvenlik onayı değildir.** Bu denetim şu tarihteki
`main` sürümden `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` 2 Aralık'ta başladı,
2026. Oluşturulan çeviriler ve çevrilmiş görseller kapsam dışı bırakıldı.
Düzeltme açıklamaları, zaten
birleştirilmiş değişiklikleri değil, hazırlanan çekme isteklerini ifade eder. `main`.

Geçerli belirtim hâlâ **2026-07-28**. Test edilen birkaç örnek
bu sürümü kullanıyor; test edilen sekiz JavaScript//TypeScript sunucusu hâlâ
2025-11-25 sürümü üzerinde anlaşıyor. Bunlar eski uyumluluk örnekleridir, güncel protokol
uygulamaları değildir.

GitHub'dan alınan sayfalandırılmış anlık görüntülerin her ikisinde de **185 açık Dependabot uyarısı bulunuyor**.
Hiçbir uyarı kapatılmadı, hiçbir çekme isteği birleştirilmedi ve hiçbir gizli bilgi
döndürülmedi. Gizli bilgi taramasına erişilemiyordu; boş bir kod tarama uyarısı
yanıtı, CodeQL'in depoyu kapsadığını kanıtlamaz.

| Önem derecesi | Önce canlı | Sonra canlı | Yerelde özgün aralığın dışına yeni çıkan | Denetlenen ana dalda zaten temiz | Yerelde hâlâ etkilenen veya yükseltilmemiş |
|---|---:|---:|---:|---:|---:|
| Kritik | 21 | 21 | 4 | 2 | 15 |
| Yüksek | 45 | 45 | 36 | 0 | 9 |
| Orta | 97 | 97 | 89 | 1 | 7 |
| Düşük | 22 | 22 | 20 | 0 | 2 |
| Toplam | 185 | 185 | 149 | 3 | 33 |

Bunlar **uyarı örneği sayılarıdır**, benzersiz güvenlik açıklarının sayısı değil. Yerel
aralık karşılaştırmaları GitHub çözümlemeleri, kapsamlı yeni bir danışma taraması
veya istismar edilebilirliğin kanıtı değildir. Bakımcılar ilgili değişiklikleri
birleştirip GitHub uyarıları yeniden hesaplayana kadar GitHub sayıları değişmez.

Erişimi kısıtlı eşlikçi rapor; 185 satırlık Uyarı Kaydı'nı, özgün
ve nihai sürüm karşılaştırmalarını, danışma kimliklerini, düzeltme gruplarını, tek tek
engelleri ve envanterin tamamını içerir. Kimlik doğrulamalı ham uyarı dışa aktarımları ve
sansürlenmiş gizli bilgi taraması adayları kasıtlı olarak **bu herkese açık depoya
işlenmemiştir**, uyarınca [SECURITY.md](./SECURITY.md).
Eşlikçi rapor ve komut kanıtları denetim oturumunda saklanmıştır.

## Temel çizgi

Resmî kaynaklar şu tarihte kontrol edildi: **2026-12-02 UTC**. Bir paketin sürümü, bir
protokol sürümü değildir; bir sürüm duyurusu da örneğin derlendiğini kanıtlamaz.

| Bileşen | Gözlemlenen en son kararlı sürüm | Kaynak ve niteleme |
|---|---|---|
| MCP belirtimi | 2026-07-28 | [Belirtim](https://modelcontextprotocol.io/specification), [sürüm](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [değişiklik günlüğü](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Sayfalandırılmış sürüm geçmişinin tamamında daha yeni bir sürüm veya RC yoktu; 2026-07-28-RC, nihai sürümden öncedir. |
| Python `mcp` | 2.3.0 | [Resmî sürüm](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 veya üzeri. |
| TypeScript bölünmüş SDK | 2.4.0 | [Resmî sürüm](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core ve server-legacy ayrı paketlerdir. Node adapter sürümü 2.1.2'dir. |
| TypeScript monolitik `@modelcontextprotocol/sdk` | 1.32.2 | [Resmî sürüm](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Var olmayan monolitik SDK 2.4.0'ı yüklemeyin. |
| C# `ModelContextProtocol` | 2.4.0 | [Resmî sürüm](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Çalışma zamanında yürütme burada doğrulanmamıştır. |
| Java SDK | 2.2.0 | [Resmî sürüm](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Resmî sürüm](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI ve temel Java SDK'sının sürüm numaraları farklıdır. |
| Rust `rmcp` | 3.12.1 | [Resmî sürüm](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Bulunamadı | Denetlenen İngilizce modüllerde izlenen Go bağımlılık bildirim dosyası bulunamadı. |
| MCP Inspector | 2.17.0 sürümü | [Resmî sürüm](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Yapılandırılmış npm yansısı 2.16.0 bildirdi; yayım eşitliği ve Inspector 2.17.0'ın yürütülmesi **DOĞRULANMADI**. |
| Yetkilendirme | 2026-07-28 | [Resmî yetkilendirme gereksinimleri](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Güvenlik için en iyi uygulamalar | 2026-07-28 | [Resmî güvenlik kılavuzu](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Uyarı Kaydı

Erişimi kısıtlı kayıt, kaynak,
numara, GHSA/CVE, önem derecesi ve sağlanan CVSS puanı, paket, ekosistem, bildirim dosyası,
modül, etkilenen aralık, yamalı sürüm, bağımlılık ilişkisi ve kapsam,
Dependabot PR'ı, UTC cinsinden gün yaşı, temel çizgi sürümleri, nihai sürümler ve durumu dâhil olmak üzere her canlı uyarı için bir satır içerir.
Eksik alanlar **DOĞRULANMADI**, olarak etiketlenir; çıkarım yapılmaz.

Dışa aktarma, açık ve kapatılmış tüm Dependabot uyarılarını, açık
kod tarama uyarılarını ve depo güvenlik bildirimlerini içerir. Her iki anlık görüntü de şu sonuçları verdi:

| Kaynak | Gözlemlenen sonuç |
|---|---|
| Açık Dependabot uyarıları | 185: 179 npm, 2 pip, 4 Rust |
| Kapatılmış Dependabot uyarıları | 0 |
| Açık kod tarama uyarıları | 0; tarayıcının etkinleştirilmesi ve dil kapsamı doğrulanmadı |
| Açık gizli bilgi tarama uyarıları | **DOĞRULANMADI: HTTP 404**, devre dışı veya erişilemiyor |
| Depo güvenlik bildirimleri | 0 |
| Açık Dependabot PR'ları | 0; incelenecek veya birleştirilecek Dependabot PR'ı yok |

Üç canlı uyarı, denetlenen `main` kilit dosyalarına göre güncelliğini yitirmiştir. Erişimi kısıtlı
ek, kesin kanıtları kaydeder ve
kapatmayı değerlendirmeden önce yeniden hesaplama `inaccurate` önerir. Bu uyarılar bu düzeltmelere atfedilmemiştir.
Çözülmemiş diğer grupların adlandırılmış bir sorumlu rolü, açık bir engeli ve
geçici bir azaltımı vardır; depo tarafından herhangi bir kişiye özel sorumlu atanmamıştır.

### Hazırlanan çekme istekleri

| Kapsam | Çekme isteği | Özgün uyarı örneklerinden yeni ele alınanlar | Sınırlamalar |
|---|---|---:|---|
| Modül 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | 12 kimlik doğrulama testinin tümü başarılı; bu, npm audit'in temiz olduğu iddiası değildir. |
| Modül 03 npm ve hesap makineleri | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | İki yer tutucu test komutu başarısız; basic-host temiz kurulumu engellenmiş; eski SDK geçişi tamamlanmamış. |
| Modül 10 laboratuvar kilit dosyaları | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Önceden yamalanmış iki sahipsiz kilit girdisi de kaldırıldı; harici Git/masaüstü eylemleri yürütülmedi. |

Yerel paket yöneticisinin bağımlılık çözümlemesi kullanıldı. Değiştirilmemiş npm yapıtlarının
mevcut SHA512 bütünlük değerleri korundu. Python kilit dosyaları özgün
genel yapıt URL'lerini ve karmalarını korudu; bağımlılık grafikleri yerel `uv`
yeniden oluşturmayla eşleşiyor. Yansıya özgü kayıt defteri URL'leri bilerek eklenmedi.
Modül 04'te net bağımlılık değişikliği yok: yapılan güncelleme
kalan uyarılarını çözmedi.

## Envanter

Statik envanterde **77 olası örnek/laboratuvar kökü** ve **46
bağımlılık bildirimi** 00'dan 12'ye kadar olan modüller genelinde bulunuyor. Bazı kökler üst düzey
dersler veya gömülü kod laboratuvarlarıdır; bu, birbirinden bağımsız olarak çalıştırılabilen 77
uygulama olduğu ya da her kod çiti içindeki parçanın eksiksiz sayıldığı anlamına gelmez.

<!-- audit:inventory-summary -->

| Algılanan tür | Olası kökler |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/gömülü parçalar | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

Erişimi kısıtlı envanter, istenen kök başına alanları sağlar: modül, yol,
dil, belirtilen çalışma zamanı, MCP SDK bildirimi ve mevcutsa çözümlenmiş sürümü,
belirtilen ve gözlemlenen protokol sürümleri, aktarım sinyalleri, kimlik doğrulama
inceleme durumu, test algılama, README/çalıştırma adımı inceleme durumu ve önem derecesine göre uyarı sayıları
her kök için. Anahtar sözcük eşleşmeleri, doğru yetkilendirme veya aktarım davranışının kanıtı olarak değerlendirilmez.
değerlendirilmez.

### Sabit sürümler ve uyumluluk kararları

- Kimlik doğrulama örneğindeki güncel modüler TypeScript paketleri SDK 2.4.0'a çözümlenir;
  bildirimdeki sürüm aralıkları bu kararlı sürüm hattıyla uyumludur.
- Test edilmiş monolitik SDK 1.x örnekleri eski sürüm olarak kalır. İçe aktarmalar,
  API'ler, bildirimler, istemciler ve protokol denetimleri birlikte geçirilene kadar etiketlerini koruyun;
  tek başına başarılı bir TypeScript derlemesi yeterli değildir.
- Vaka çalışması Python `<2` sürüm üst sınırı Chainlit/Semantic Kernel
  uyumluluğunu korur. Yeni bir kısıtlı çözümleme başarılı oldu `pip-audit`. Tümleştirmeyi denemeden
  üst sınırı kaldırmak **DOĞRULANMADI**.
- Rust `rmcp` 2.1.0 bildirimleri kararlı 3.12.1'in gerisinde. Spring
  AI 2.0.2 kullanan Java örnekleri 2.1.0'ın gerisinde. Bu kısıtlar altında uyumluluk ve iyileştirme
  için mevcut olmayan araç zincirleri gerekir; test edilmemiş büyük sürüm yükseltmeleri uygulanmadı.
- C# 2.4.0 bildirimleri gözlemlenen SDK temel çizgisiyle eşleşiyor, ancak paket geri yükleme,
  derlemeler, testler ve protokol yürütmesi **DOĞRULANMADI**.
- olarak kalıyor. Inspector bağımlılıkları daha eski ve ön sürüm SDK bileşenleri içeriyor. Yansıdaki
  tutarsızlık, en son Inspector'ın yüklendiğini ileri sürmeyi engelliyor.

Erişimi kısıtlı ek, kaynak kodu satırlarındaki sürüm sabitleme dizinini ve kararları içerir.
Düzyazıdaki ifadeler otomatik olarak zorunlu bağımlılık üst sınırları sayılmaz.

## Belirtime uygunluk

Aşağıdaki durumlar **atıfta bulunulan kanıtlara**, uygulanır; depodaki
her örneğe değil. Belgelerin doğru olması, çalışma zamanı uygunluğundan farklıdır.

<!-- audit:conformance -->

| Gereksinim | Değerlendirme | Dosya/satır kanıtı | Niteleme |
|---|---|---|---|
| Durumsuz çekirdek ve istek meta verileri | Kılavuzda doğru; eski kod hâlâ mevcut | `01-CoreConcepts/mcp-2026-07-28.md:73` | Yedi modern Python keşif denetimi başarılı oldu; test edilen sekiz JS/TS hedefi hâlâ eski el sıkışma yöntemini kullanıyor. |
| Keşif ve sürüm hataları | Kılavuzda ve test edilen modern alt kümede doğru | `01-CoreConcepts/mcp-2026-07-28.md:73` | Yedi hedef, desteklenmeyen bir sürümü -32022 ile reddetti. |
| Yönlendirme başlıkları ve kaldırılan GET/yeniden başlatılabilirlik | Kılavuzda doğru; diğer HTTP örnekleri DOĞRULANMADI | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Kimlik doğrulama HTTP testleri başarılı; depo genelinde HTTP uygunluğu iddiası yok. |
| MRTR girdi istekleri ve yanıtları | Hatalı örnek düzeltildi | `01-CoreConcepts/mcp-2026-07-28.md:106` | Örnek artık method/params ve bir nesne şeması kullanıyor; InputRequiredResult, MCP 2.3.0 türlerine göre doğrulandı. |
| Zorunlu resultType | Eksik açıklama eklendi; test edilen alt küme doğru | `01-CoreConcepts/mcp-2026-07-28.md:135` | Gözlemlenen tüm başarılı modern duman test yanıtları complete içeriyor. |
| Kaldırılan ping ve logging/setLevel | Eksik açıklama eklendi | `01-CoreConcepts/mcp-2026-07-28.md:151` | İstek başına günlük düzeyi belgelendi; bu yöntemlerin bulunmadığı kapsamlı biçimde test edilmedi. |
| Görevler ve uzantılar | Kılavuzda doğru; çalışma kılavuzundaki etiketler düzeltildi | `01-CoreConcepts/mcp-2026-07-28.md:170` | Deneysel Tasks tümleştirmeleri bütünüyle yürütülmedi. |
| Önbellek alanları ve deterministik listeler | Eksik açıklama düzeltildi; test edilen alt kümede gözlemlendi | `01-CoreConcepts/mcp-2026-07-28.md:144` | Önbelleğe alınabilir modern duman testi yanıtları incelendi; yinelenen araç listeleri her süreçte sıralarını korudu. |
| Eksik kaynak hatası -32602 | Kılavuzda doğru; çalışma zamanı hata kapsamı DOĞRULANMADI | `01-CoreConcepts/mcp-2026-07-28.md:225` | Her sunucudaki eksik kaynak dalının çalıştırıldığı ileri sürülmüyor. |
| 3.14 Örnekleme | Doğru kullanımdan kaldırma bildirimi ve ikame | `03-GettingStarted/14-sampling/README.md:4` | Sağlayıcı destekli ikame çağrıları kimlik bilgileri olmadan DOĞRULANMADI. |
| 5.4 Kökler | Doğru kullanımdan kaldırma bildirimi ve ikame | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Köklerin açıkça bir erişim denetimi mekanizması olmadığı belirtiliyor. |
| 5.6 Örnekleme | Doğru kullanımdan kaldırma bildirimi ve ikame | `05-AdvancedTopics/mcp-sampling/README.md:4` | Ayarlar/sağlayıcı örnekleri eksiksiz yürütülmedi. |
| Açık çağrılar arası tutamaçlar | Kılavuzda doğru; yetkilendirme açıklaması eklendi | `01-CoreConcepts/mcp-2026-07-28.md:93` | Çağıran bağlamı, işlem başına yetkilendirme, süre sonu ve iptal belgelenmiştir. |
| Ana bilgisayar/istemci/sunucu/model terminolojisi | Örneklenen temel tanımlarda doğru; genel inceleme DOĞRULANMADI | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Bir ana bilgisayar istemci bileşenleri oluşturur; modelin amacı tek başına bir MCP aktarım uygulaması oluşturmaz. |

<!-- /audit:conformance -->

Yedi Python hedefi, 2026-07-28 tarihli keşfi kabul etti ve desteklenmeyen bir
sürümü `-32022`JavaScript/TypeScript hedefi bunun yerine eski
eşdeğerini görüştü. Yinelenen `tools/list` istekler, test edilen her süreçte kararlı bir sıralamaya sahipti.
Bu, örnekler arası sıralamayı veya tüm
uygunluk paketi senaryolarını kanıtlamaz.

## Örnek sonuçlar

**BAŞARILI** aşağıda, adı verilen kontrolün başarılı olduğu anlamına gelir; istenen her
uçtan uca senaryonun başarılı olduğu anlamına gelmez. **DÜZELTİLDİ** yeniden oluşturulup düzeltilen bir
kusuru belirtir. **BAŞARISIZ** yürütülen bir kontrolün başarısız olduğu anlamına gelir. **ENGELLENDİ** gerekli
kapsamın eksik olduğu anlamına gelir. Kök başına eksiksiz matris aşağıdadır.

<!-- audit:sample-results -->

| Kök | Yürütülen kontroller | Durum | Açıklama |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm paketi BAŞARILI | ENGELLENDİ | Derleme/kurulum kontrolleri başarılı; örneğin tümleştirme/kapsamı eksik kalıyor |
| `03-GettingStarted/01-first-server/solution/dotnet` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/01-first-server/solution/java` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/01-first-server/solution/python` | stdio BAŞARILI (2026-07-28) | ENGELLENDİ | stdio temel testi başarılı; eksiksiz bir README/bulut/HTTP doğrulaması değil |
| `03-GettingStarted/01-first-server/solution/rust` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/01-first-server/solution/typescript` | npm paketi BAŞARILI; stdio BAŞARILI (2025-11-25) | ENGELLENDİ | stdio temel testi başarılı; eksiksiz bir README/bulut/HTTP doğrulaması değil |
| `03-GettingStarted/02-client` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/02-client/solution/dotnet` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/02-client/solution/java` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/02-client/solution/python` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/02-client/solution/rust` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/02-client/solution/server` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/02-client/solution/typescript` | npm paketi BAŞARILI; stdio BAŞARILI (2025-11-25) | ENGELLENDİ | stdio temel testi başarılı; eksiksiz bir README/bulut/HTTP doğrulaması değil |
| `03-GettingStarted/03-llm-client/solution/dotnet` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/03-llm-client/solution/java` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/03-llm-client/solution/python` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/03-llm-client/solution/rust` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm paketi BAŞARILI; stdio BAŞARILI (2025-11-25) | ENGELLENDİ | stdio temel testi başarılı; eksiksiz bir README/bulut/HTTP doğrulaması değil |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio BAŞARILI (2026-07-28) | ENGELLENDİ | stdio temel testi başarılı; eksiksiz bir README/bulut/HTTP doğrulaması değil |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm paketi BAŞARILI; stdio BAŞARILI (2025-11-25) | ENGELLENDİ | stdio temel testi başarılı; eksiksiz bir README/bulut/HTTP doğrulaması değil |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/06-http-streaming/solution/python` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/10-advanced/code/python` | stdio BAŞARILI (2026-07-28) | ENGELLENDİ | stdio temel testi başarılı; eksiksiz bir README/bulut/HTTP doğrulaması değil |
| `03-GettingStarted/10-advanced/code/typescript` | npm paketi BAŞARISIZ | BAŞARISIZ | Derleme başarılı; belirtilen test, başarısız bir yer tutucudur |
| `03-GettingStarted/11-simple-auth/code/basic/python` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm paketi BAŞARILI | ENGELLENDİ | Derleme/kurulum kontrolleri başarılı; örneğin tümleştirme/kapsamı eksik kalıyor |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm paketi BAŞARILI | ENGELLENDİ | Derleme/kurulum kontrolleri başarılı; örneğin tümleştirme/kapsamı eksik kalıyor |
| `03-GettingStarted/11-simple-auth/solution/python` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm paketi BAŞARILI | ENGELLENDİ | Derleme/kurulum kontrolleri başarılı; örneğin tümleştirme/kapsamı eksik kalıyor |
| `03-GettingStarted/14-sampling/code/python` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/14-sampling/solution/python` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm paketi BAŞARISIZ | BAŞARISIZ | Derleme başarılı; belirtilen test, başarısız bir yer tutucudur |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm paketi BAŞARISIZ | ENGELLENDİ | Gerekli yansıtma deposu yapıtı kullanılamadığından temiz kurulum engellendi |
| `03-GettingStarted/samples/csharp/src` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/samples/java/calculator` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/samples/javascript` | npm paketi BAŞARILI; stdio BAŞARILI (2025-11-25) | DÜZELTİLDİ | Yeniden oluşturulan stdout protokol hatası düzeltildi; aritmetik ve sıfıra bölme regresyonu başarılı |
| `03-GettingStarted/samples/python` | stdio BAŞARILI (2026-07-28); 2 pytest testi ve doğrudan protokol/işlev kontrolleri BAŞARILI | BAŞARILI | Calculator stdio kontrolleri başarılı; genel bir uygunluk sertifikasyonu değildir |
| `03-GettingStarted/samples/rust` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `03-GettingStarted/samples/typescript` | npm paketi BAŞARILI; stdio BAŞARILI (2025-11-25) | DÜZELTİLDİ | Yeniden oluşturulan stdout protokol hatası düzeltildi; aritmetik ve sıfıra bölme regresyonu başarılı |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `04-PracticalImplementation/samples/java/containerapp` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `04-PracticalImplementation/samples/javascript` | npm paketi BAŞARILI; stdio BAŞARILI (2025-11-25) | ENGELLENDİ | stdio temel testi başarılı; eksiksiz bir README/bulut/HTTP doğrulaması değil |
| `04-PracticalImplementation/samples/python` | stdio BAŞARILI (2026-07-28) | ENGELLENDİ | stdio temel testi başarılı; eksiksiz bir README/bulut/HTTP doğrulaması değil |
| `04-PracticalImplementation/samples/typescript` | npm paketi BAŞARILI; stdio BAŞARILI (2025-11-25) | ENGELLENDİ | stdio temel testi başarılı; eksiksiz bir README/bulut/HTTP doğrulaması değil |
| `05-AdvancedTopics` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `05-AdvancedTopics/mcp-oauth2-demo` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `05-AdvancedTopics/web-search-mcp` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `08-BestPractices/reliability-sidecars/python` | 6 unittest vakası BAŞARILI | BAŞARILI | Belgelenen yerel güvenilirlik deneyi test edildi; barındırılan hizmet tümleştirmesi iddia edilmiyor |
| `09-CaseStudy/docs-mcp/solution/python` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio BAŞARILI (2026-07-28) | ENGELLENDİ | stdio temel testi başarılı; eksiksiz bir README/bulut/HTTP doğrulaması değil |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm paketi BAŞARILI | ENGELLENDİ | Derleme/kurulum kontrolleri başarılı; örneğin tümleştirme/kapsamı eksik kalıyor |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio ENGELLENDİ (2026-07-28) | ENGELLENDİ | Keşif/sahte hava durumu kontrolü başarılı; harici Git ve VS Code araçları bilerek çağrılmadı |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm paketi BAŞARILI | ENGELLENDİ | Derleme/kurulum kontrolleri başarılı; örneğin tümleştirme/kapsamı eksik kalıyor |
| `11-MCPServerHandsOnLabs/00-Introduction` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `11-MCPServerHandsOnLabs/01-Architecture` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `11-MCPServerHandsOnLabs/02-Security` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `11-MCPServerHandsOnLabs/03-Setup` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `11-MCPServerHandsOnLabs/04-Database` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | Çalışma zamanı DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz, yalnızca README kurulum; çalışma zamanı/araç çağrıları veya tümleştirmeler eksiksiz denenmedi |
| `11-MCPServerHandsOnLabs/06-Tools` | ÇALIŞMA ZAMANI DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz README tabanlı kurulum, çalışma zamanı/araç çağrıları veya entegrasyonlar tamamen denenmedi |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | ÇALIŞMA ZAMANI DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz README tabanlı kurulum, çalışma zamanı/araç çağrıları veya entegrasyonlar tamamen denenmedi |
| `11-MCPServerHandsOnLabs/08-Testing` | ÇALIŞMA ZAMANI DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz README tabanlı kurulum, çalışma zamanı/araç çağrıları veya entegrasyonlar tamamen denenmedi |
| `11-MCPServerHandsOnLabs/09-VS-Code` | ÇALIŞMA ZAMANI DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz README tabanlı kurulum, çalışma zamanı/araç çağrıları veya entegrasyonlar tamamen denenmedi |
| `11-MCPServerHandsOnLabs/10-Deployment` | ÇALIŞMA ZAMANI DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz README tabanlı kurulum, çalışma zamanı/araç çağrıları veya entegrasyonlar tamamen denenmedi |
| `11-MCPServerHandsOnLabs/11-Monitoring` | ÇALIŞMA ZAMANI DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz README tabanlı kurulum, çalışma zamanı/araç çağrıları veya entegrasyonlar tamamen denenmedi |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | ÇALIŞMA ZAMANI DOĞRULANMADI; yalnızca statik envanter | ENGELLENDİ | Gerekli temiz README tabanlı kurulum, çalışma zamanı/araç çağrıları veya entegrasyonlar tamamen denenmedi |

<!-- /audit:sample-results -->

### Komutlar ve gözlemlenen çıktı

| Kontrol | Komutlar | Gözlemlenen kanıt |
|---|---|---|
| npm proje kontrolleri | 17 projenin her birinde: `npm ci --ignore-scripts --no-audit --no-fund`, tanımlı derleme, varsa tanımlı testler | 14 komut paketi başarılı, 3'ü başarısız oldu. Çoğu projede test yok. Yaşam döngüsü betikleri bilerek devre dışı bırakıldığından bu, README'deki tüm kurulum prosedürlerinin birebir yürütüldüğü anlamına gelmez. |
| Hesap makinesi regresyonu | JavaScript `npm test`; TypeScript `npm test` derlemeleri, ardından ortak testi çalıştırır | Her ikisi de başarılı oldu. Düzeltmeden önce başlangıçtaki stdout metni JSON ayrıştırmasının başarısız olmasına neden oluyordu. Dört aritmetik aracının tümü ve sıfıra bölme kontrol edildi. |
| TypeScript kimlik doğrulaması | `npm run build` ve `npm test` | Derleme ve 12 test başarılı oldu. Harici yetkilendirme sağlayıcısıyla oturum açma denenmedi. |
| Python hesap makinesi | `python -m pytest -q`; mevcut `test_calculator.py` | İki pytest testi ve doğrudan protokol/işlev kontrolleri başarılı oldu. |
| Güvenilirlik yan bileşeni | `python -m unittest discover` örnek dizininde | Başarısızlık/sonrası yeniden başlatma/ve eşzamanlılık durumları dâhil altı test başarılı oldu. |
| Stdio protokolü duman testi | Oturum başına `smoke-stdio.py` her sunucuyu başlatır ve JSON-RPC gönderir | 14 BAŞARILI, 1 ENGELLENDİ. Keşif veya eski başlatma, yinelenen araç listeleme, incelenmiş güvenli araç çağrıları, sunulan kaynaklar/şablonları ve istemler denendi. Gerekli modern `resultType` ve önbellek alanları incelendi. |
| Python sözdizimi | İzlenen tüm İngilizce Python dosyalarını ayrıştır `ast.parse` | 39 dosya ayrıştırıldı. Bu, çalışma zamanı doğruluğunu kanıtlamaz. |
| Lab kilit geri yüklemesi | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Her iki nihai kanonik kilit de geri yüklendi; her birinde 38 paket var. Duman testlerinde bu laboratuvar ortamlarının aynısı kullanıldı. |

Gelişmiş TypeScript ve MCP Apps my-app projeleri derleniyor, ancak tanımlı
test betikleri başarısız yer tutuculardan oluşuyor. Basic-host, yapılandırılmış yansının gerekli bir yapıt için 404 döndürmesi nedeniyle temiz
kurulumu tamamlayamıyor.
Bu başarısızlıkları sessizce kaldırmayın veya örneklerin tümüyle test edildiğini söylemeyin.

Yalıtılmış denetim araçlarında Node 24.23.0 ve Python 3.13.14 kullanıldı. Ana makinede
.NET çalışma zamanı vardı ancak .NET SDK yoktu; Java/Maven veya Rust/Cargo araç zinciri de yoktu.
Bu derlemeler, testler, yerel tarayıcılar ve canlı protokol kontrolleri **DOĞRULANMADI**.
Paylaşılan makinede genel çalışma zamanı değişiklikleri yapılmadı.

Bulut tabanlı kod, modelin kullanımdan kaldırılması/dağıtım kullanılabilirliği, Azure
yapılandırması, canlı OAuth sağlayıcısı akışları, veritabanı RLS yalıtımı, VS Code
etkileşimi ve kimlik doğrulama testlerinin dışındaki HTTP davranışları **DOĞRULANMADI**.
Kimlik bilgisi sağlanmadı. Dağıtım takma adlarının
kanonik model kimlikleri olduğu varsayılmamalıdır. Her README kod parçacığı derlenmedi veya
uygulamasıyla karşılaştırılmadı; tüm laboratuvarlara eksik duman testleri eklenmedi.

## Güvenlik bulguları

### İçerik incelemesi

Kaynak [güvenlik kılavuzu](./02-Security/mcp-security-best-practices.md)
belirteç hedef kitle doğrulamasını, aktarım yapılmamasını, çağırana bağlı tanıtıcıları,
en az ayrıcalık ilkesini, girdi sınırlarını, araç tanımı değişikliklerini ve vekil onayını zaten kapsıyor.
Kimlik doğrulama [örneği](./02-Security/samples/cimd-dcr-auth/README.md) şunları birbirinden ayırıyor:
kaynak sunucusu doğrulamasının, istemci/yetkilendirme sunucusunun sorumluluklarından farkını;
CIMD'yi tercih ediyor, PKCE ve SSRF denetimlerini belgeliyor ve JWT ile
kapsam testlerini çalıştırmış. Bu gözlemler, tüm güvenlik parçacıklarının eksiksiz incelendiği anlamına gelmez.

<!-- audit:security-coverage -->

| Konu | Değerlendirme | Dosya/satır kanıtı |
|---|---|---|
| OAuth 2.1 / PKCE | Kimlik doğrulama kurulumunda mevcut; canlı sağlayıcı akışı DOĞRULANMADI | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Korumalı kaynak meta verileri ve kaynak göstergeleri | Kimlik doğrulama yönergelerinde mevcut; sağlayıcılar arası birlikte çalışabilirlik DOĞRULANMADI | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Hedef kitle doğrulaması / aktarım yapılmaması | Mevcut; JWT/kapsam testleri kimlik doğrulama örneğinde başarılı | `02-Security/mcp-security-best-practices.md:42` |
| RFC 9207 veren doğrulaması | Koşullu eksik veren kuralı düzeltildi; istemcinin tarayıcı akışı DOĞRULANMADI | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD tercih ediliyor / DCR kullanımdan kaldırıldı | Mevcut; mekanizma sınıflandırması test edildi | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Kafası karışmış vekil | Mevcut; vekil uygulamasının tamamı DOĞRULANMADI | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Yetkilendirme sunucusunun sorumluluğu olarak belgelenmiş; uygulama kapsamı DOĞRULANMADI | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Oturum ve tanıtıcı ele geçirme | Tanıtıcılar için mevcut; saklanan tüm eski oturumlar DOĞRULANMADI | `02-Security/mcp-security-best-practices.md:56` |
| İstem enjeksiyonu, zehirleme ve rug pull saldırıları | Sınırlar/meta veri değişikliği denetimleri mevcut; etkililik DOĞRULANMADI | `02-Security/mcp-security-best-practices.md:76` |
| En az ayrıcalık ve girdi doğrulaması | Mevcut; gömülü her örnekte uygulandığını kanıtlamaz | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / DNS yeniden bağlama | Tüm HTTP örneklerinde DOĞRULANMADI | `03-GettingStarted/11-simple-auth/README.md:235` |
| Gizli bilgi işleme ve belirteç/PII günlüğe kaydı | Tarayıcı kapsamı kısmi; geçmiş ve tüm günlük yolları DOĞRULANMADI | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID ve veritabanı RLS | Seçili metin incelendi; kiracı yalıtımı ve canlı kimlik akışı DOĞRULANMADI | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Düzeltilen eğitim metni koşullu eksik-`iss` reddetmeyi,
bütünlük korumalı MRTR durumunu ve her tanıtıcı işleminde yetkilendirmeyi açıklıyor.
Veritabanı, gelişmiş OAuth, Entra ID ve diğer büyük gömülü örnekler
çalışma zamanı ve satır satır anlamsal inceleme gerektiriyor.
Tüm yetkilendirme, kabuk, SQL, dosya yolu, Origin, belirteç günlüğü veya PII işleme yöntemlerinin güvenli olduğu
iddia edilmiyor.

### Kod incelemesi kapsamı

Bu ortamda kullanılabilen güvenlik inceleme yardımcısı yalnızca değiştirilmiş
dosyaları kabul etti ve ilk fark boş olduğunda temel çizgi incelemesini reddetti. Bu nedenle
boş fark yanıtı bir **temel çizgi güvenlik açığı değerlendirmesi** değildir.
Burada bağımsız olarak doğrulanmış yeni bir temel çizgi kaynak güvenlik açığı öne sürülmüyor.

| # | Önem derecesi | Dosya | Satırlar | Güvenlik açığı | Güven düzeyi |
|---|----------|------|-------|---------------|------------|

Boş bir tablo, **temel çizgi incelemesinin eksik olduğunu**, kaydeder; depo riskinin sıfır olduğunu değil.
Bilinen bağımlılık uyarıları, kısıtlı Uyarı Kaydı'nda eksiksiz biçimde listelenmiştir.
Potansiyel olarak hassas kaynak bulguları herkese açık sorunlar yerine MSRC sürecini izlemelidir.

### Bağımlılık ve gizli bilgi tarayıcıları

| Tarayıcı | Sonuç | Kapsam sınırlamaları |
|---|---|---|
| `npm audit --package-lock-only --json` | 17 npm bildiriminin tümü için denendi; yapılandırılmış denetim hizmetinde HTTP 429 nedeniyle çoğunlukla engellendi | Daha sonra başarılı olan kimlik doğrulama projesi denetiminde hâlâ çözümlenmemiş bilinen bir uyarı raporlandı. Doğrudan kayıt defteri erişiminde TLS başarısız oldu. Başarısızlık, güvenlik açığı olmadığı anlamına gelmez; yeni uyarı kapsamı doğrulanmadı. |
| `pip-audit` | İncelenen beş Python bildirim çözümleme hedefinin tümünde bilinen güvenlik açığı yok/incelendi | Hesap makinesi ortamı, gelişmiş gereksinimler, kısıtlı vaka incelemesi gereksinimleri ve iki sabitlenmiş laboratuvar ortamının aynısı. Araçların başlangıçta eski olan pip'i yalıtılmış ortamda yükseltildi ve yeniden denetlendi. Bunlar, belirtildiği üzere yeni çözümlemeler veya tam ortam kontrolleridir; geçmişteki tüm kilit dosyalarının taraması değildir. |
| NuGet yerel taraması | **DOĞRULANMADI** | `dotnet list package --vulnerable --include-transitive` mevcut olmayan SDK gerekiyor. |
| OWASP dependency-check | **DOĞRULANMADI** | Java/Maven araçları yok. |
| `cargo audit` | **DOĞRULANMADI** | Rust/Cargo araçları yok. Dört Rust uyarısı belgelenmeye devam ediyor. |
| `govulncheck` | Uygulanamaz | Go bildirimi saptanmadı. |
| Gitleaks 8.30.1 | Çalışma ağacında maskelenmiş üç aday | Özel triyajda bir gizli olmayan kabuk ikamesi ve süresi dolmuş iki belge JWT'si belirlendi. İmzaların geçerliliği ve bu belirteçlerin hâlen kabul edilip edilmediği doğrulanmadı; hiçbiri etkin bir kimlik bilgisi olarak teyit edilmedi. Oluşturulan çeviriler, bağımlılıklar ve derlemeler hariç tutuldu. Git geçmişi taranmadı. |

Tamamlanan ek taramalarla canlı kayıt dışındaki yeni bir uygulama güvenlik uyarısı doğrulanmadı
Bu, eksik yerel taramalar nedeniyle GitHub'ın her sorunu bulduğunun
kanıtı değildir. Bir aday gerçek bir kimlik bilgisi ise ele geçirilmiş kabul edin:
sahibi hemen yenilemeli ve geçmişi
yeniden yazıp yazmayacağına karar vermelidir. Belirteç değerlerini sorunlara, PR'lara veya bu rapora kopyalamayın.

### Depo güvenlik ayarları

Ayarlar yalnızca incelendi; hiçbirinde değişiklik yapılmadı.

| Ayar | Gözlem | Önerilen işlem |
|---|---|---|
| Dependabot uyarıları | 185 canlı uyarıya okuma erişimi çalışıyor; ayarlar uç noktası HTTP 404 döndürdü | Bir yönetici ayarları doğrulamalı ve birleştirmelerden sonra yeniden hesaplamaya izin vermelidir. |
| Güvenlik güncellemeleri | **DOĞRULANMADI: HTTP 404** | Yönetici doğrulaması gerekiyor; açık Dependabot PR'ı olmaması, güncellemelerin devre dışı olduğunun kanıtı değildir. |
| Sürüm güncellemeleri | İzlenen `.github/dependabot.yml` veya `.yaml` bulunamadı | Bakımcı incelemesinden sonra her bildirim dizini ve ekosistemi için kapsam ekleyin. |
| CodeQL varsayılan kurulumu/diller | **DOĞRULANMADI: HTTP 403**, yönetici yetkilendirmesi gerekiyor; izlenen bir CodeQL iş akışı bulunamadı | Mevcut diller için gerçek yapılandırmayı ve kapsamı doğrulayın. |
| Gizli bilgi taraması/gönderim koruması | **DOĞRULANMADI**: uyarı uç noktası 404 döndürdü; depo güvenlik ayarları yanıtta yok | Yönetici, devre dışı özelliklerle yetersiz erişimi birbirinden ayırmalıdır. |
| Özel güvenlik açığı bildirimi | API açıkça şunu döndürdü: `enabled: false` | İlkeyi bakımcılarla doğrulayın; belgelenmiş bildirim yolu MSRC'dir. Onay almadan çakışan başka bir bildirim yolu etkinleştirmeyin. |

## Belge sorunları

Bağlantı denetleyicisi şunları ayrıştırdı: **158 İngilizce Markdown dosyası**, ve şu bulguları kaydetti: **599 yerel
bağlantı örneği** ve **601 benzersiz harici hedef** yeni rapordan önce.
583 mevcut yerel yol ve eksik yola ilişkin 16 örnek buldu. Harici
sonuçlarda 530 erişilebilir, 34 HTTP 404/GET ile doğrulanmış 410 adayı,
27 doğrulanmamış HTTP yanıtı, 9 ağ hatası ve atlanan 1 örnek/yerel URL vardı.
Kimlik doğrulaması gerektiren veya bağlama bağlı bir 404, kaynağın kullanım dışı kaldığını göstermeyebilir.

<!-- audit:links -->

| Kaynak | Hedef | Bulgu |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Eksik yol (4 örnek) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Eksik yol (2 örnek) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Eksik yol (2 örnek) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Eksik yol (4 örnek) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Eksik yol (2 örnek) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Eksik yol (2 örnek) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 404; alternatif DOĞRULANMADI |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 404; alternatif DOĞRULANMADI |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 404; alternatif DOĞRULANMADI |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 404; alternatif DOĞRULANMADI |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 404; alternatif DOĞRULANMADI |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 404; alternatif DOĞRULANMADI |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 404; alternatif DOĞRULANMADI |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 404; alternatif DOĞRULANMADI |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 404; alternatif DOĞRULANMADI |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 404; alternatif DOĞRULANMADI |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 404; alternatif DOĞRULANMADI |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 404; alternatif DOĞRULANMADI |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 404; alternatif DOĞRULANMADI |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 404; alternatif DOĞRULANMADI |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; ikame DOĞRULANMADI |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; ikame DOĞRULANMADI |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; ikame DOĞRULANMADI |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; ikame DOĞRULANMADI |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; ikame DOĞRULANMADI |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; ikame DOĞRULANMADI |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; ikame DOĞRULANMADI |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; ikame DOĞRULANMADI |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; ikame DOĞRULANMADI |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; ikame DOĞRULANMADI |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; ikame DOĞRULANMADI |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; ikame DOĞRULANMADI |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; ikame DOĞRULANMADI |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; ikame DOĞRULANMADI |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; ikame DOĞRULANMADI |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; ikame DOĞRULANMADI |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; ikame DOĞRULANMADI |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; ikame DOĞRULANMADI |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; ikame DOĞRULANMADI |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; ikame DOĞRULANMADI |

<!-- /audit:links -->

Ham HTML bağlantıları, başlık sabitleyicileri, dinamik olarak oluşturulan URL'ler ve
çitle çevrili örneklerin içindeki URL'ler kapsamlı biçimde denetlenmedi. Kısıtlı kanıtlar
tüm URL/kaynak eşlemelerini içerir. Yalnızca bir
denetimi geçmek için hiçbir ikame URL tahmin edilmedi.

Kök README ve çalışma kılavuzu artık bu denetime bağlantı veriyor ve eski
örnekleri mevcut SDK kullanılabilirliğinden ayırıyor. Değişiklik günlüğü bu düzeltmeleri kaydediyor.
İki hesap makinesi README'si, gerçekte kullandıkları eski protokolü, testleri ve
stderr gereksinimlerini belgeliyor. Diğer kod parçacıkları ve tüm müfredat tablosu
değişen her bağımlılığa göre kapsamlı biçimde karşılaştırılmadı.

PR #1279, ilk sunucu, istemci ve LLM istemcisi TypeScript README'lerindeki
asgari Node.js sürümünü, Node.js 18 uyumluluğu vaat etmek yerine kilitli Hono adaptörüyle
eşleşecek şekilde Node.js 20'ye yükseltiyor. Bu projelerde kilitli tüm Node motoru sürüm aralıkları
20.0.0'ı kabul ediyor; bu, Node.js 20 üzerinde çalıştırma değil, bir meta veri denetimidir.

## Önceliklendirilmiş iyileştirme

| Öncelik | Eylem | Sorumlu modül/rolü | Efor |
|---|---|---|---|
| Kritik | Kapsamı belirlenmiş üç PR'ı inceleyip birleştirin, ardından uyarıları yeniden sorgulayın; uyarıların otomatik kapandığını varsaymayın | 02, 03, 10. modül sorumluları | M |
| Kritik | Kalan danışma gruplarını çözümleyin ve etkilenen her yolu doğrulayın; engeller kısıtlı kayıt defterindedir | 03, 04, 10. modüllerin ve Rust örneğinin sorumluları | L |
| Yüksek | Gizli bilgi adaylarını ve erişilemeyen gizli bilgi tarama uyarılarını özel olarak inceleyin; yalnızca gerçek bir kimlik bilgisi belirlenirse yenileyin | Depo güvenliği sorumlusu, kimlik bilgisi sahipleri | M |
| Yüksek | Temel kaynak güvenliği incelemesini, yerel ekosistem taramalarını, HTTP denetimlerini, bulut/veritabanı denetimlerini ve yalnızca README içeriğine dayalı temiz kurulumları tamamlayın | Tüm örneklerin sorumluları | L |
| Yüksek | Eski SDK örneklerini protokol düzeyinde gerileme testleriyle taşıyın; doğrulanana kadar açık eski sürüm etiketlerini koruyun | 03, 04, 09, 10. modüller | L |
| Orta | Başarısız yer tutucu testleri değiştirin ve eksik duman testlerini ekleyin; her örneğe ilişkin çalıştırma kanıtlarını tamamlayın | 03. modül ve kalan laboratuvarlar | L |
| Orta | Haklı bir kapatma kararı vermeden önce üç eski uyarıyı varsayılan dalın bağımlılık grafikleriyle karşılaştırın | Depo güvenlik yöneticisi | S |
| Orta | Güvenlik ayarlarını doğrulayın ve sorumlu incelemesi altında sürüm güncelleme kapsamı ekleyin | Depo yöneticileri | M |
| Düşük | Doğrulanmış yerel bağlantıları düzeltin ve harici 404 adayları için ikameleri doğrulayın | 02 ile 12. modüller ve kök gezinme | M |
| Düşük | Onaylanan İngilizce kaynak değişiklikleri birleştirildikten sonra çevirileri yeniden oluşturun | Çeviri otomasyonu sorumluları | S |

## İnsan kararı gerektiren konular

- Çözümlenmemiş uyarı grupları ve tamamlanmamış örnek yürütmeleri için sorumlular atayın;
  bu rapordaki sorumlu rolleri belirli kişilere atanmış değildir.
- Eski derslerin korunup korunmayacağına veya tamamen doğrulanmış SDK geçişlerinin finanse edilip edilmeyeceğine karar verin.
- Erişilemeyen yamalı yapıtları yeniden erişilebilir kılın ya da uyumluluk incelemesinden sonra desteklenen
  ikame seçeneklerini belirleyin. Sertifika denetimlerini devre dışı bırakmayın.
- Uyarıları kapatma kararını yalnızca kısıtlı uygulanabilirlik kanıtlarını inceledikten sonra verin; burada hiçbir uyarı kapatılmadı.
  ; burada hiçbir uyarı kapatılmadı.
- Herhangi bir gizli bilgi adayı gerçekse onu yenileyin ve geçmişin yeniden yazılması gerekip gerekmediğine karar verin.
  Kimlik bilgisi yenileme veya geçmişi bozucu herhangi bir işlem denenmedi.
- Bir yöneticiye erişilemeyen tarayıcı ayarlarını doğrulatın ve
  devre dışı özel raporlamanın MSRC politikası kapsamında kasıtlı olup olmadığına karar verdirin.
- Onaylanmış bulut/veritabanı test ortamlarını ve kimlik bilgilerini kalan canlı doğrulamalar için
  güvenli kanallar üzerinden sağlayın.

## Kanıtlar ve sonuç

Denetim oturumu, zaman damgalı önceki/ve sonraki uyarı dışa aktarımlarını, API hatalarını,
resmî sürüm meta verilerini, envanter ve sabitleme JSON'larını, npm komut günlüklerini,
`pip-audit` çıktıları, tam stdio istek-denetim sonuçlarını, bağlantı sonuçlarını ve bir
sansürlenmiş Gitleaks raporunu saklar. Kısıtlı eşlikçi belge, kimlik bilgilerini veya ham kimliği doğrulanmış güvenlik kayıtlarını depoya eklemeden bu yapıtları
referans gösterir.

**En son MCP belirtimiyle güncel: kısmen. Tüm örneklerin çalıştığı:
kanıtlanmadı. Güvenli olduğu: kanıtlanmadı.** Temel değerlendirme güncel ve
belirli öğretim ve hesap makinesi kusurları düzeltildi; ancak gözlemlenen sekiz
sunucu eski bir protokolü kullanmaya devam ediyor ve önemli miktarda çalıştırma/güvenliği kapsamı
doğrulanmamış durumda. Son canlı sorguda hâlâ **185 açık Dependabot uyarısı bulunuyor:
21 kritik, 45 yüksek, 97 orta ve 22 düşük**. Üç PR, başlangıçtaki 149 uyarı örneğini yerel olarak bildirilen sürüm aralıklarının dışına yeni taşıyor; diğer üç canlı uyarı
denetlenen main dalında zaten giderilmişti ve 33 uyarı yerel olarak etkilenmiş veya giderilmemiş durumda
kalıyor.
Gizli bilgi taraması sayıları bilinmiyor; sıfır değiller.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->