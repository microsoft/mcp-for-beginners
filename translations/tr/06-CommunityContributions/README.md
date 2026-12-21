# Topluluk ve katkılar

Bu dersin hedeflediği [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Düzey:** Orta. **Tahmini süre:** Kurulum hariç 20–40 dakika.
İsteğe bağlı [CSV uygulamalı alıştırması](samples/python/README.md) tahmini olarak
kurulum hariç 45–90 dakika sürer.

**Başlamadan önce:** Tamamlayın: [Modül 05 ileri konular](../05-AdvancedTopics/README.md),
veya gerektiğinde derslerini gözden geçirin. Bir MCP istemcisinin bir
sunucunun aracını nasıl çağırdığını bilmeli ve Python işlevleriyle JSON'u rahatça okuyabilmelisiniz. İsteğe bağlı
alıştırma için bir terminale ve Python'a da ihtiyacınız var; örnek README
kurulum yönergelerini içerir.

[![MCP'ye nasıl katkıda bulunulur: araçlar, belgeler, kod ve daha fazlası](../../../translated_images/tr/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Dersi izlemek için görseli seçin. Videoda eski SDK sözdizimi veya katkı
süreçleri gösteriliyorsa aşağıdaki sürümlenmiş kaynağı kullanın.

## Genel bakış

Model Context Protocol'e (MCP) belgeler, sorun
raporları, yazılım geliştirme kiti (SDK) düzeltmeleri ve bağımsız olarak sürdürülen
sunucular aracılığıyla katkıda bulunun. Bu ders, topluluk rehberliğini çalıştırılabilir bir
virgülle ayrılmış değerler (CSV)aracıyla bir araya getiriyor; bu, tablo verileri için kullanılan bir metin biçimidir.

SDK, protokolü uygulamanıza yardımcı olan bir kütüphanedir. Örnek,
Python SDK'sını `mcp==2.3.0` ve CPython'ı `3.13.17`kullanır. Paket sürümü ile
protokol revizyonu farklı tanımlayıcılardır.

## Öğrenme hedefleri

Bu dersin sonunda şunları yapabileceksiniz:

- Uygun MCP topluluğunu ve katkı kanalını bulmak.
- Spesifikasyon değişikliklerini SDK ve sunucu katkılarından ayırt etmek.
- Özel bir MCP aracını çalıştırıp incelemek.
- Yeniden üretilebilir kanıtlarla odaklı bir katkı hazırlamak.
- Protokol düzeyinde paket API'si uydurmadan bir sunucunun nasıl paylaşılacağını açıklamak.

## MCP topluluk ekosistemi

Protokol bakımcıları, SDK bakımcıları, sunucu yazarları, entegrasyon sağlayıcıları
ve kullanıcılar farklı depolara katkıda bulunur. Her yerde aynı sürecin geçerli olduğunu
varsaymak yerine projenin katkı kılavuzuyla başlayın.
Bir **sorun** bir problemi veya öneriyi açıklar; bir **çekme isteği ((PR))** başkalarının incelemesi için belirli bir değişiklik önerir. Bir sunucu,
işlemleri araçlar olarak sunar; bir istemci de ana bilgisayarı adına bu işlemleri ister.
**araçlar**, ve istemci, ana bilgisayarı adına bu işlemleri ister.

### Resmî kanallar ve kaynaklar

- [MCP GitHub kuruluşu](https://github.com/modelcontextprotocol)
- [MCP belgeleri](https://modelcontextprotocol.io/)
- [MCP spesifikasyonu](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP iletişim kanalları](https://modelcontextprotocol.io/community/communication)
- [Çalışma ve ilgi grupları](https://modelcontextprotocol.io/community/working-interest-groups)
- [Referans sunucular](https://github.com/modelcontextprotocol/servers)
- [Resmî SDK genel bakışı](https://modelcontextprotocol.io/docs/sdk)
- [MCP Registry](https://modelcontextprotocol.io/registry/about)

### Topluluk kaynakları

Topluluk tarafından sürdürülen
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) ve
[PulseMCP](https://www.pulsemcp.com/) gibi dizinler projeleri keşfetmenize yardımcı olur. Bunlar, bir sunucunun güvenli, bakımlı veya ana sisteminizle uyumlu olduğunun
kanıtı değildir.
Kaynak kodunu, sürüm geçmişini, istenen izinleri ve test kanıtlarını inceleyin.
Doğrulanmamış bir davete veya etikete güvenmek yerine güncel tartışma kanallarını bulmak için
resmî iletişim sayfasını kullanın.

## MCP'ye katkıda bulunmak

### Doğru katkı türünü seçin

Bir **şema** verilerin yapısını tanımlar. Bir **gerileme testi** daha önce gözlemlenmiş bir sorunun yeniden ortaya çıkması hâlinde bunu yakalar.
yeniden ortaya çıkması hâlinde bunu yakalar.

| Katkı | Eklenecek kanıtlar |
| --- | --- |
| Spesifikasyon veya şema | Sorun, revizyon, grup tartışması, prototip |
| SDK hata düzeltmesi | Tam sürüm, yeniden üretme adımları, başarısız gerileme testi |
| Belgeler | Kaynaklarla desteklenen düzeltme, bağlantılar, çalıştırılabilir örnekler |
| Yeni araç veya sunucu | Sürümler, şemalar, sınırlar, testler, kurulum |
| Topluluk desteği | Özel veri içermeyen yeniden üretme ayrıntıları |

Protokol değişiklikleri için spesifikasyon katkı kılavuzunu, SDK hataları için
ilgili SDK'nın sorun izleyicisini, belge düzeltmeleri içinse belgeler deposunun kılavuzunu
kullanın. Yeni sunucular kendi depolarında yer alabilir.

Belgeler, sorunları önceliklendirme, test, mentorluk ve erişilebilirlik iyileştirmeleri
değerli katkılardır. Her deponun davranış kurallarına, lisansına, katkı gereksinimlerine
ve yapay zekâ desteğini açıklama politikasına uyun.

### Spesifikasyona katkı süreci

Resmî [katkı kılavuzu](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
somut uygulama kanıtı gerektirir ve önerilerin
[Spesifikasyon Geliştirme Önerisi ((SEP)) süreci üzerinden iletilmesini öngörür.](https://modelcontextprotocol.io/community/sep-guidelines).
Bir taslak hazırlamadan önce öneriyi ilgili çalışma grubuyla görüşün ve bir SEP çekme isteğini incelemeye hazır olarak işaretlemeden önce
sponsor bulun.

Kontrol edilen tarihte yalnızca `modelcontextprotocol` GitHub
kuruluşunun üyeleri spesifikasyon deposuna çekme isteği açabiliyordu.
Üye olmayanlar, değişikliğin değerlendirilmesini sağlamak için sorun şablonlarını veya çalışma gruplarını kullanmalıdır.
Bu kısıtlama SDK'lar veya bağımsız
sunucu depoları için genel bir kural değildir; kendi kılavuzlarını okuyun.

### Hedef depoyu kurun

Spesifikasyon çalışmaları için güncel
[kurulum yönergelerini](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
izleyin. İlgisiz bir SDK'nın çalışma zamanı gereksinimleri yerine `.nvmrc` (Node sürümünü) ve kilit dosyasındaki (bağımlılık sürümlerini)kullanın. Aşağıdaki betik adları şu sürüme göre denetlenmiştir:
denetlendiği sürüm:
[`package.json` konumunda `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Görev | Üst depodaki betik |
| --- | --- |
| TypeScript şema kaynağını doğrulama | `npm run check:schema:ts` |
| Şema yapıtlarını yeniden oluşturma | `npm run generate:schema` |
| Belgeleri denetleme | `npm run check:docs` |
| Kaynak kodu ve belgeleri biçimlendirme | `npm run format` |
| Belgelerin önizlemesini görüntüleme | `npm run serve:docs` |

Yerel CSV alıştırması bu üst depo komutlarını çalıştırmaz. Bazıları
Bash gibi POSIX uyumlu bir kabuk gerektirir; ortamınız için üst deponun
kılavuzuna bakın. Oluşturulan şema yapılarını elle düzenlemeyin.

## Katkı alıştırması: yerel bir CSV sunucusu

MCP aracı, protokol tarafından tanımlanmış bir "standart kütüphane" alt sınıfı değil, sunucunun sunduğu bir işlemdir.
Bu müfredat için hazırlanmış örnek, resmî Python SDK'sının
API'lerini `MCPServer` ve `@mcp.tool()` API'lerini kullanır.

Çalıştırılabilir [örneği ve kurulum yönergelerini açın](samples/python/README.md).
Alıştırma isteğe bağlıdır: herhangi bir şey kurmadan katkı rehberini okuyup
Modül 07'ye geçebilirsiniz. İletişim standart
giriş ve çıkış ((stdio))üzerinden, yerel süreçler arasında gerçekleşir.
Tam kaynak kodları:

- [Sunucu](../../../06-CommunityContributions/samples/python/csv_server.py): CSV'yi özetler, satırları bir
  alt dizeyle eşleşecek şekilde filtreler veya satırları JSON uyumlu kayıtlara dönüştürür.
- [İstemci](../../../06-CommunityContributions/samples/python/client.py): sunucuyu stdio üzerinden başlatır,
  keşif isteği gönderir, aracını listeler ve her işlemi çalıştırır.
- [Testler](../../../06-CommunityContributions/samples/python/test_csv_server.py): CSV davranışını, sınırları belirlenmiş
  girdileri, görünür hataları ve gerçek protokol isteklerini doğrular.

Alıştırma yalnızca CSV metnini kabul eder. URL'leri almaz, yerel dosyaları okumaz,
model yüklemez ve pandas gerektirmez. Girdi, UTF-8 kodlamasında 16.384 baytla,
(karakter kodlamasıyla)100 veri satırıyla ve 32 sütunla sınırlıdır. Yinelenen veya boş başlıkları ve tutarsız satır genişliklerini reddeder.
CSV değerleri dizge olarak kalır: dönüştürme işlemi
sayısal türleri tahmin etmez, formülleri çalıştırmaz veya dosyaları değiştirmez.
dosyaları değiştirmez.

### Bir hatayı düzeltmeye katkıda bulunun

Bir CSV filtresinin kullanıcının arama değerini yanlışlıkla düzenli
ifade olarak ele aldığını varsayalım. Normal bir nokta `.` yerine neredeyse her satırla eşleşir. Örnekteki
örnek
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) gerçek bir araç çağrısıyla amaçlanan
davranışı yakalar. Bu bir müfredat alıştırmasıdır; resmî bir SDK'da bu hatanın bulunduğu iddiası değildir.
resmî bir SDK'da bu hatanın bulunduğu iddiası değildir.

Mevcut bir projeye katkıda bulunmak için:

1. Bildirilen davranışı belirli bir sürümde yeniden üretin.
2. Düzeltmeden önce başarısız olan, odaklı bir gerileme testi ekleyin.
3. En küçük düzeltmeyi yapın ve projenin belirlediği kontrolleri çalıştırın.
4. PR'nizde nedeni, beklenen davranışı ve gözlemlenen sonuçları açıklayın.

### Aracı genişletin

Sütunların bir alt kümesini seçmek gibi bir iyileştirme belirleyin. Girdi
ve/çıktı sözleşmesini tanımlayın, mevcut sınırları koruyun, bilinmeyen sütunları reddedin
ve uygulamayı değiştirmeden önce gerçek bir istemci testi ekleyin. Henüz
uygulanmamış bir işlem için başarı mesajı döndürmeyin.

Sunucu özetleme, filtreleme ve dönüştürme işlemlerini zaten uygular. Bir dönüştürme
işlemi bilerek sunulmuyor; eklemek bir genişletme görevidir, başarılı yanıtın arkasına
gizlenmiş tamamlanmamış bir yol değildir.

### Mevcut protokol davranışını anlayın

MCP `2026-07-28` her istekte sürüm, kimlik ve yetenekleri taşır;
başlatma el sıkışması veya MCP oturum kimliği kullanmaz. Bkz.
[sürüm oluşturma ve uyumluluk](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Örnek istemci, sunucunun hangi protokol `server/discover` sürümlerini ve yeteneklerini desteklediğini sormak için
isteğinde bulunur. Yanıtı doğrular ve hedef revizyonu seçer. Sabitlenmiş Python istemcisi aksi hâlde yerel olarak oluşturulmuş bir keşif sonucu kullanabileceğinden, bu açık istek gerçek sunucuyu denetler. Ardından aracı listeler ve stdio üzerinden gerçek çağrılar yapar.
sürümlerini ve yeteneklerini desteklediğini sormak için
isteğinde bulunur. Yanıtı doğrular ve hedef revizyonu seçer. Sabitlenmiş Python istemcisi aksi hâlde yerel olarak oluşturulmuş bir keşif sonucu kullanabileceğinden, bu açık istek gerçek sunucuyu denetler. Ardından
aracı listeler ve stdio üzerinden gerçek çağrılar yapar.

SDK, aracın girdi şemasını (kabul edilen argümanların
açıklaması olan) işlev imzasındaki tür açıklamalarından oluşturur ve doğrular. Uygulama
doğrulaması UTF-8 bayt ve satır sınırlarını yine de uygular.
Geçersiz CSV, uydurma veri veya başarılı bir boş yanıt yerine bir hata aracı sonucu döndürür.
Testler, desteklenmeyen bir protokol revizyonunun reddedildiğini de denetler.

## MCP sunucuları oluşturma ve paylaşma

### Resmî bir SDK kullanın

SDK [genel bakışı](https://modelcontextprotocol.io/docs/sdk) dil
uygulamalarına ve destek düzeylerine bağlantılar verir. Başka bir dil için Python
sınıf adlarını tahminî API'lere çevirmek yerine güncel örneklerinden ve paket
manifestolarından başlayın.

Bu modülün çalıştırılabilir örneği Python dilindedir. Başka bir dil için o dilin
SDK katkı kılavuzunu izleyin ve yayımlamadan önce seçtiğiniz sürümü doğrulayın.

### Kodu ve kurulum yönergelerini paylaşın

Bir sunucu deposunu lisans, sabitlenmiş bağımlılıklar, çalıştırılabilir
kaynak kodu, testler ve README ile paylaşın. Aktarım yöntemini, desteklenen protokol
revizyonlarını, girdi/ve çıktı şemalarını, hata durumlarını, izinleri ve kaynak sınırlarını belgeleyin.
Yerel stdio sürecini uzak bir hizmetten ayırın.

Bir Python paketi dağıtıyorsanız
[Python Paketleme Kullanıcı Kılavuzu'nu](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
izleyin. Güncel `pyproject.toml` iş akışını kullanın ve oluşturulan
yapıtın kurulumunu temiz bir ortamda test edin. Var olmayan bir
`mcp_tools` veya `mcp_server` paketini içe aktarmanın MCP SDK'sını uyguladığını varsaymayın. Burada kullanılan resmî SDK
bağımlılığı şudur: `mcp`.

Bu alıştırma paket yayımlamaz, registry kaydı göndermez veya uzak bir hizmet dağıtmaz.
Yayımlama kendi paket kimliğinizi, kimlik bilgilerinizi
ve sürüm incelemesini gerektirir. Kimlik bilgilerini asla kaynak koduna veya günlüklere koymayın.

### Mevcut MCP Registry'yi kullanın

Resmî [MCP Registry](https://modelcontextprotocol.io/registry/about)
sunucu meta verilerinin keşfini zaten sağlar. Paketlere veya uzak
sunuculara işaret eder; paket barındırıcısı veya tek tek araç çağrılarının kaydı değildir.
Şu anda önizleme olarak belgelendiğinden güncel şemayı ve
[yayımlama kılavuzunu](https://modelcontextprotocol.io/registry/quickstart)
meta veri göndermeden önce kontrol edin.

Bir topluluk projesi için belgeleri iyileştirmeyi veya belgelenmiş API'sini kullanan
salt okunur bir dizin oluşturmayı düşünebilirsiniz. Bellek içi bir CRUD demosunu
üretim amaçlı bir registry ile karıştırmayın. Yayımlama ve silme işlemleri kimlik
doğrulaması, yetkilendirme, kalıcı depolama, kötüye kullanım denetimleri ve
işletim sorumlusu gerektirir. Registry kaydı, sunucu incelemesinin yerini tutmaz.

### Laboratuvar: keşif, güven anlamına gelmez

[Keşif, güven anlamına gelmez](discover-vs-trust/README.md) (45–60 dakika,
ve isteğe bağlı 15 dakikalık seçmeli çalışma) bir Registry kaydını, bir Sunucu
Kartını `server/discover`ve `tools/list`karşılaştırır. Sabitlenmiş bir şemaya ve paket meta verilerine göre yerel bir `server.json`
öğeyi doğrular, değişen bir açıklamanın yeniden onay gerektirmesi için araç tanımlarını sabitler ve keşfi
izinlerden ayrı tutarsınız.
uzantılar karşılaştırması [yayımlanmış yaşam döngüsü aşamalarıyla](discover-vs-trust/extensions-comparison.md)
Skills, Server Cards ve Events öğelerini etiketler.
Gerçek bir registry'ye hiçbir şey yayımlanmaz.

## İş birliği ve paylaşım için en iyi uygulamalar

Çekme isteklerini odaklı tutun ve incelemelere yapıcı biçimde yanıt verin. İyi bir
incelemede şunlar denetlenir:

- **Açıklık:** Başka bir katkıcı örneği kurup anlayabiliyor mu?
- **Doğruluk:** Testler gerçek protokol davranışını ve hata yollarını kapsıyor mu?
- **Uyumluluk:** SDK, çalışma zamanı ve protokol revizyonu açıkça belirtilmiş mi?
- **İzinler:** Veri erişimi, harici çağrılar ve yan etkiler açık mı?
- **Eksiksizlik:** Bağımlılıklar, sınırlamalar ve komutlar belgelenmiş mi?

Güvenlik sorunlarını hedef projenin güvenlik politikası aracılığıyla özel olarak
bildirin. Açıklanmamış ayrıntıları, belirteçleri, özel CSV verilerini veya hassas
yeniden üretme günlüklerini herkese açık bir soruna ya da PR'ye koymayın.

## Önemli noktalar

- Doğru depoyu seçin ve güncel katkı sürecini izleyin.
- Resmî SDK API'lerini kullanın ve müfredat örneklerini doğru biçimde tanımlayın.
- Başarılı işlemleri ve hataları gerçek aktarım üzerinden test edin.
- Çalıştırılmamış örneklerin işe yaradığını iddia etmek yerine yeniden üretilebilir kanıt paylaşın.
- Paket dağıtımını, sunucu keşfini ve araç çağrısını birbirinden ayırın.

## Anlayıp anlamadığınızı kontrol edin

1. Bir sunucu, değişmez bir filtre için yanlış satırları döndürüyor. Bunu nereye bildirirsiniz
   ve bir bakım sorumlusunun sorunu yeniden oluşturmasına hangi kanıtlar yardımcı olur?
2. Bir kayıt defteri listesi, bir sunucuyu çalıştırmanın güvenli olduğunun neden kanıtı değildir?
3. Örnek neden açıkça ister `server/discover`?

<details>
<summary>Önerilen yanıtlar</summary>

1. Bu sunucunun sorun izleyicisini kullanın ve sürümünü, hassas olmayan küçük bir
   girdiyi, beklenen sonucu, gerçek sonucu ve yeniden oluşturma adımlarını ekleyin.
2. Bir liste sunucuyu tanımlar; kodunu, izinlerini, bakımını veya uyumluluğunu bağımsız olarak
   doğrulamaz.
3. İstek, istemcide yerel olarak oluşturulmuş keşif sonucuna güvenmek yerine, gerçek sunucunun bildirdiği sürümleri ve yetenekleri
   denetler.

</details>

Alıştırma için [isteğe bağlı CSV alıştırmasını](samples/python/README.md), ardından
Aracı genişlet bölümündeki geliştirmeyi [Aracı genişlet](#extend-the-tool). Bir
değişiklik paylaşırsanız, hedef projenin katkı politikasına uyun.

## Ek kaynaklar

- [Python SDK `v2.3.0` kaynak kodu](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Python SDK katkı kılavuzu](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [MCP topluluk projeleri](https://github.com/topics/model-context-protocol)

## Sırada ne var?

Önceki: [İleri düzey konular](../05-AdvancedTopics/README.md) |
İsteğe bağlı alıştırma: [Yerel CSV örneği](samples/python/README.md) |
Sonraki: [Erken benimsemeden çıkarılan dersler](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->