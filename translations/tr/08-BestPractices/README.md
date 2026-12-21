# MCP geliştirme için en iyi uygulamalar

[![MCP geliştirme için en iyi uygulamalar ders videosu](../../../translated_images/tr/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Video tamamlayıcı niteliktedir. Güncel protokol için aşağıdaki
sürümü belirtilmiş kılavuzu ve çalıştırılabilir örnekleri kullanın.

## Genel bakış

Güvenilir Model Context Protocol (MCP) araçları oluşturmak için üç şeyi kontrol edin:
istemci ile sunucu arasındaki mesajları, uygulamanızın davranışını ve
çağırdığı harici hizmetleri. Tek başına başarılı bir birim testi,
istemci ile sunucunun iletişim kurabildiğini veya dağıtımın üretime hazır olduğunu kanıtlamaz.

Bu dersin hedeflediği sürüm: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Derste yerel bir Python MCP sunucusu ve istemcisinin yanı sıra isteğe bağlı bir SQLite
güvenilirlik alıştırması bulunur. Örnekler kurgusal veriler kullanır ve bulut
hesabı veya model API anahtarı gerektirmez.

**Seviye:** Orta. **Süre:** Kurulum ve indirmeler hariç 20–40 dakika.

## Başlamadan önce

Önce [Pratik uygulama](../04-PracticalImplementation/README.md)
dersini veya eşdeğer bir ilk MCP sunucusu ve istemcisi alıştırmasını tamamlayın. Python fonksiyonlarına,
JSON nesnelerine, komut satırı araçlarına ve MCP'deki
*istemci*, *sunucu*, ve *araç*. terimlerine aşina olmalısınız. Üretim ortamına dağıtım deneyimine ihtiyacınız yoktur.

Aşağıdaki belge aramasıyla başlayın, ardından her uygulamayı gözlemlenebilir
bir sonuçla ilişkilendirmek için testlerini kullanın. Bilgi kontrolünden sonra
isteğe bağlı güvenilirlik dersini seçin veya örnek olaylara geçin.

## Öğrenme hedefleri

Bu dersin sonunda şunları yapabileceksiniz:

- Sınırlandırılmış girdileri ve yapılandırılmış çıktıları olan, odaklı araçlar tasarlamak.
- Protokol hatalarını araç yürütme hatalarından ayırt etmek.
- Hataları gizlemeden veya sonucu belirsiz yazma işlemlerini tekrarlamadan araçları birleştirmek.
- Uygulama davranışını, istemci-sunucu iletişimini ve ham mesajları
  ayrı ayrı test etmek.
- Bir alıştırmayı üretim ortamına dağıtımla karıştırmadan erişim kontrollerini,
  izlemeyi, önbelleğe almayı ve performans testlerini planlamak.

## MCP'nin temel ilkeleri

MCP, JSON-RPC 2.0 kullanır (istekler bir yöntem belirtir ve yanıtı eşleştirmek için
bir kimlik taşır); aşağıdakiler gibi standartlaştırılmış REST rotaları kullanmaz:
`GET /tools` veya `POST /mcp/execute`. Streamable HTTP için JSON-RPC yöntemlerini
sunucunun MCP POST uç noktasına gönderin. stdio için sunucu süreciyle standart girdi ve çıktı akışları üzerinden
satır sonlarıyla ayrılmış mesajlar alışverişi yapın.

Bir SDK (yazılım geliştirme kiti) istemci veya sunucu uygulamak için
kod sağlar. Bir şema, girdinin veya çıktının yapısını ve sınırlarını tanımlar.
Yetkilendirme, kimliği belirlenmiş bir çağıranın bir işlemi yapıp yapamayacağını belirler.
Bir işlem, tekrarlandığında etkisi tekrarlanmıyorsa *idempotenttir* (eşetkilidir).

### Keşif ve araç çağrısıyla başlayın

Bu dersin ilerleyen bölümlerindeki yerel örnek şu adımları izler:

1. İstemci, sunucuya hangi protokol sürümlerini ve yetenekleri
   sunduğunu sorar. Bu adıma *keşif* denir ve bu adımda şu kullanılır: `server/discover`.
2. İstemci, sunucunun şu özelliği sunduğunu kontrol eder: `2026-07-28` ve şunu çağırır:
   `search_documents`. Testler ayrıca kullanılabilir araçları kontrol eder.
3. Sunucu bir sonuç döndürür; istemci araç hatası olup olmadığını kontrol eder ve
   sonucu kullanmadan önce doğrular.

Her istek, protokol sürümünü, istemci kimliğini ve istemci
yeteneklerini şu adlı bir meta veri nesnesinde taşır: `_meta`. Bu meta veri kimlik
kanıtı değildir: korumalı işlemler yine de kimlik doğrulama ve yetkilendirme gerektirir.
Bu revizyonda istekler bir MCP el sıkışmasına veya protokol oturumuna dayanmaz.

Streamable HTTP için şu başlıkları gönderin: `MCP-Protocol-Version` ve `Mcp-Method` .
Ayrıca şunu da gönderin: `Mcp-Name` Şunlar için: `tools/call`, `resources/read`, ve `prompts/get`.
Her başlık değeri, istek gövdesindeki karşılık gelen alanla eşleşmelidir.
Yerel alıştırma stdio kullandığından bu HTTP başlıklarını test etmez.

### İhtiyaç duyduğunuzda kontrol edilecek özellikler

Örnek, MCP'nin küçük bir alt kümesini kullanır. Uygulamanıza başka
özellikler eklediğinizde bunları ayrı ayrı test edin:

| Uygulamanızın ihtiyacı... | Şu davranışı kontrol edin |
| --- | --- |
| Sonuçlar veya yeniden kullanılabilir yanıtlar | `resultType` şu değerdedir: `"complete"` veya `"input_required"`ya da `"task"` Tasks uzantısı üzerinde anlaşılmışsa. Tanımadığınız bir değeri reddedin. Keşif, listeler ve kaynak okumaları önbellek ipuçları içerir: `ttlMs` bir yanıtın ne kadar süre yeniden kullanılabileceğini, `cacheScope` ise nerede yeniden kullanılabileceğini açıklar. |
| Değişiklik bildirimleri | Şununla etkinleştirin: `subscriptions/listen`. Değişiklik bildirimi, tek bir isteğe ait ilerleme güncellemelerinden ayrıdır. |
| Bir isteği tamamlamak için birden fazla gidiş-dönüş | Birden fazla gidiş-dönüş gerektiren istek (MRTR) aynı değerle devam eder: `requestState` ve yeni bir JSON-RPC kimliğiyle. Sunucu bu duruma güvenmeden önce bütünlüğünü, çağıranı, kaynak isteği ve sona erme zamanını doğrular. |
| Uzun süren işler | Şu sürümdeki deneysel Tasks API yerine isteğe bağlı Tasks uzantısını kullanın: `2025-11-25`. Task ID, yinelenen yazma işlemlerini önlemez. |

Seçilen revizyonu uygulayan bir SDK kullanın, ardından gerçek taşıma katmanı
üzerinden gönderilen mesajları test edin. Başarılı bir içe aktarma veya tek başına
bir sürüm ayarı uyumluluğu kanıtlamaz. Eski istemcileri desteklemek,
ayrı testler gerektiren ayrı bir tercihtir. Ayrıntılar şu kaynaklarda bulunur: [sürümleme kuralları][versioning],
[taşıma katmanı bağlaması][http]ve [değişiklik günlüğü][changelog] .

## Resmî MCP en iyi uygulamaları

### Kullanıcı kontrolü ve yetkilendirme

Şu kaynak: [araçlar belirtimi][tools] özellikle hassas işlemler için insanın sürece dahil edilmesini,
araç etkinliğinin görünür olmasını ve onay istemlerini önerir. Belirli bir kullanıcı
arayüzünü veya her araç çağrısından önce yeni bir onay iletişim kutusunu **zorunlu kılmaz** . İşlemin riskini yansıtan bir uygulama onay politikası
seçin; onayı asla sunucu yetkilendirmesinin yerine
kullanmayın.
Sunucu yetkilendirmesi gereklidir.

Her korumalı istekte kimliği ve izinleri doğrulayın. İşlem yapan kimliği,
modelin sağladığı bir değerden değil, güvenilir taşıma katmanından veya sunucu bağlamından türetin:
`caller_id`, rol veya kiracı. Döndürülen bir belge kimliği veya iş akışı tanıtıcısı
bir durumu adlandırır; ona erişim yetkisi vermez.

Uzak HTTP dağıtımlarında şu belirtime uyun: [yetkilendirme belirtimi][auth]
ve Origin doğrulaması, uygun kimlik doğrulama, hız sınırları
ve sınırlandırılmış istek boyutları dahil taşıma katmanı gerekliliklerine uyun. Kimlik bilgilerini
amaçlanan düzenleyici ve hedef kitleyle sınırlı tutun. Üst akıştan gelen bir
belirteci genel amaçlı kimlik bilgisi olarak aktarmayın.

### Girdi, çıktı ve özellik sınırları

Girdileri JSON Schema ile tanımlayın ve aynı kısıtlamaları yürütme sırasında uygulayın.
Şunun gibi dar kapsamlı işlemler kullanın: `search_documents(category, limit)` genel amaçlı bir SQL
yürütme aracı yerine. Veritabanı değerlerini yer tutucularla bağlayın;
argümanları birleştirerek SQL oluşturmayın veya anahtar sözcük filtrelemesine güvenmeyin.

Yalnızca çağıranın ihtiyaç duyduğu alanları döndürün. Bir araç şu tanımı yaptığında: `outputSchema`,
şu öğesi: `structuredContent` buna uymalıdır. Araç açıklamalarını, ek açıklamaları,
kaynak metnini ve aşağı akış içeriğini talimat veya yetki değil, veri olarak ele alın.

Kullanımdan kaldırılmış Roots, Sampling, Logging veya Dynamic
Client Registration özelliklerine yeni bağımlılıklar eklemeyin. Şu kaynak: [kullanımdan kaldırılmış özellikler kaydı][deprecated] geçiş yollarını ve
uyumluluk süresini açıklar.

## Pratik uygulama örnekleri

### Belge aramasını çalıştırın

Gereksinimler: **Python 3.13**, şu bileşen dahil: `sqlite3`ve sabitlenmiş bağımlılıkları
yüklemek için internet erişimi. Depo kök dizininden bir sanal
ortam oluşturun ve etkinleştirin:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS veya Linux'ta bunun yerine şunları kullanın: `python3 -m venv .venv` ve
`source .venv/bin/activate` . Ardından aşağıdakileri depo kök dizininden
çalıştırın. Ortam değişkeni, istemci ve onun sunucu alt süreci için
Python'un standart akışlarında arabelleğe almayı devre dışı bırakır:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

macOS veya Linux'ta bunun yerine şunu ayarlayın: `export PYTHONUNBUFFERED=1` ve yollarda
eğik çizgi kullanın.

İstemci kendi stdio sunucusunu başlatır ve durdurur. Standart çıktıdaki JSON iki kılavuz ve bir
başvuru içerir:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

Test komutu şu sonuçlarla sona erer: `Ran 7 tests` ve `OK`. Bir sınırı incelemek için
şunu açın: `test_practices.py` ve şunu bulun:
`test_workflow_does_not_report_partial_success`: gerekli bir arama başarısız olursa iş akışı eksik bir okuma listesi
döndürmek yerine başarısız olmalıdır.

Şu bulunamazsa: `python` Python 3.13'ü yükleyin ve terminali yeniden açın. Şu görünürse:
`No module named 'mcp'` yükleme için kullanılan sanal ortamı etkinleştirin
ve şu komutu yeniden çalıştırın: `pip install` . Şu işlem: `server/discover`
zaman aşımına uğrarsa istemciyi çalıştıran terminalde şu değişkenin: `PYTHONUNBUFFERED` ayarlandığını doğrulayın.
Windows'ta bu ayarla bile zaman aşımı oluşabilir. Zaman aşımı
devam ederse komutu yeniden çalıştırın ve hatasını inceleyin. Araştırmaya devam ederken
[tamamlayıcı güvenilirlik alıştırmasına](./reliability-sidecars/README.md)
geçebilirsiniz. Bir test başarısız olursa sabitlenmiş bağımlılıklarla depo
kök dizininden çalıştırıldığını doğrulayın; kısmi bir sonucu başarı saymayın.

Bir SDK'yı parçalardan yeniden oluşturmak yerine kaynakların tamamını açın:

- [Sunucu ve veritabanı işlemi](../../../08-BestPractices/samples/python/server.py)
- [SDK istemcisi ve sınırlandırılmış iş akışı](../../../08-BestPractices/samples/python/client.py)
- [Uygulama, SDK ve iletişim testleri](../../../08-BestPractices/samples/python/test_practices.py)
- [Sabitlenmiş bağımlılık](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Bu, sabit bir gösterim kimliği ve geçici bir veritabanı kullanan
> yerel bir stdio alıştırmasıdır. Uzak, kimliği doğrulanmış, çok kullanıcılı bir hizmet değildir.
> Sahip filtresi, güvenilir kimliğin sorguyu nerede kısıtladığını gösterir;
> kimlik doğrulaması veya üretime uygun bir hız sınırlayıcı uygulamaz.

### Aracı odaklı tutun

`search_documents` bir kategori ve bir sınır kabul eder. Python tür açıklamaları
ve Pydantic kısıtlamaları SDK'nın girdi şemasını oluşturur: kategori bir
numaralandırmadır ve sınır 1 ile 20 arasında kesin bir tam sayıdır. Model,
aracın tanımlanmış argümanları üzerinden bir veritabanı yolu veya çağıran seçemez.

İşleyici görevi şuna devreder: `query_documents`. Bu öğe uygulama girdilerini
bağımsız olarak kontrol eder. Böylece doğrudan çağrılar MCP sunucusu çalıştırılmadan
test edilebilir. Yapılandırılmış veritabanını salt okunur olarak açar ve açıkça belirtilmiş
sütunları, belirlenimci bir sırayla ve bağlı bir sınır değeriyle seçer:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Bu, şu dosyadan bir alıntıdır: `query_documents`; bağımsız bir program değildir.
Temel API için şu kaynağa bakın: [SQLite parametre bağlama kılavuzu][sqlite] .
Dağıtılmış bir hizmette şu değeri: `caller_id` doğrulanmış istek bağlamından alın ve
gerekli asgari izinlere sahip bir veritabanı hesabı kullanın.

### Sonuç ve hata sözleşmelerini açıkça tanımlayın

`SearchResult` şunları tanımlar: `matches` ve `returned_count`. SDK, bunun
çıktı şemasını oluşturur ve yapılandırılmış içeriğin yanı sıra JSON metin içerik
bloğu da üretir. `returned_count` tüm eşleşmelerin tahmini değil, bu sınırlandırılmış sayfanın
uzunluğudur.

Boş sonuç, eşleşen kayıt bulunmayan başarılı bir sorgudur. Veritabanı
hatası boş sonuç değildir: işleyici şu yere bir istisna kaydeder: `stderr`
ve SDK'nın şu hatasını oluşturur: `ToolError` . Bunu kontrollü ve işlem yapılabilir bir mesajla yapar.
İstemciye veritabanı yollarını veya istisna metnini döndürmez.

Şu kaynak: [araçlar hata sözleşmesi][tools] protokol hatalarını (bir isteğin
MCP mesajı olarak işlenememesi) araç hatalarından (istenen
işlemin başarısız olması):

| Hata | Beklenen işlem |
| --- | --- |
| Hatalı biçimlendirilmiş JSON-RPC veya bilinmeyen yöntem | Protokol hatası; kodunu inceleyin. |
| Desteklenmeyen protokol sürümü | Karşılıklı desteklenen bir sürüm seçin veya durun. |
| Araç doğrulama veya yürütme hatası | Şunu içeren bir araç sonucu: `isError: true`. |
| Bilinmeyen kaynak | Geçersiz Parametreler (`-32602`); eski olan şu değil: `-32002`. |
| Yazma işlemi gönderildikten sonra bağlantının kesilmesi | Sonuç bilinmiyor; önce durumu kontrol edip uzlaştırın. |

Desteklenmeyen bir sürüm şu sonucu üretir: `UnsupportedProtocolVersionError` (`-32022`).
Hata içeren bir araç sonucunu asla başarılı iş çıktısı olarak değerlendirmeyin.

İstemci şunu kontrol eder: `is_error` ve şunu doğrular: `structured_content` şuna göre:
`SearchResult` . Bunu kullanmadan önce yapar. Yalnızca HTTP 200 sonucuna bakarak aracın başarılı olduğunu varsaymayın.

## Test için en iyi uygulamalar

### Uygulama testleri

Örnekteki şu testler: `QueryTests` sahibe göre sınırlandırılmış sonuçları, belirlenimci sırayı,
sınırları, geçerli bir boş sayfayı, geçersiz girdiyi, tırnaklı değerleri ve veritabanının
bulunmaması durumundaki davranışı doğrular. Geçici test fikstürleri testleri yalıtır ve her çalıştırmadan sonra kaldırılır.
Bunlar bulut hesabı veya LLM gerektirmez.

Harici bir hizmeti yalnızca onu yalıtmanız gereken durumlarda bir test nesnesiyle
değiştirin. Örneğin, sahte bir MCP istemcisi iş akışının hata işlemesini test edebilir, ancak
gerçek mesajların, keşfin, şemaların veya taşıma katmanının çalıştığını kanıtlayamaz.

### SDK ve iletişim testleri

`ProtocolTests` gerçek sunucu sürecini başlatır ve yüklü MCP
istemcisini kullanır. Şunu gönderirler: `server/discover`, sunulan revizyonu kontrol ederler ve araçları listeleyip çağırmadan önce
yanıtı kullanırlar. Bu önemlidir, çünkü test edilen SDK keşif önbelleğini
şu kaynaktan doldurabilir: `Client(..., mode="2026-07-28")` sunucuya
sormadan. Tek başına sürüm ayarı, sunucu desteğinin kanıtı değildir.

SDK testi araç şemasını, yapılandırılmış ve JSON metin sonuçlarını ve
geçersiz çağrıları kontrol eder. Ayrı bir ham stdio testi mesajların kendisini inceler;
istek meta verileri, `resultType`, önbellek ipuçları, sunucu kimliği ve
desteklenmeyen sürüm hatası buna dahildir. Bu, SDK'nın gizlediği farklılıkları ortaya çıkarabilir.

Alt süreç testi, belgelenmiş istemci komutunu çalıştırır ve çıktısını ayrıştırır.
İş akışı başarısızlığı testi, zorunlu bir arama başarısız olduğunda bunun
başarılı bir kısmi okuma listesine dönüşmediğini denetler.

Bunlar odaklı regresyon testleridir, **eksiksiz bir MCP uyumluluk paketi değil**.
HTTP başlıklarını, Origin denetimlerini, OAuth'u, abonelikleri, MRTR'yi,
Görevleri veya üretim yükünü sınamazlar. Destek iddiasında bulunmadan önce kullandığınız özellikler ve dağıtım için testler ekleyin.
kullandığınız

### Test otomasyonu

Belgelenmiş `unittest` komutları, sabitlenmiş bağımlılık
yüklüyken CI'da çalıştırın. Sıfırdan farklı çıkış kodlarının işi başarısız kılmasını sağlayın ve çalışma zamanı sürümünü,
bağımlılık sürümlerini, komutları ve çıktıları kanıt olarak saklayın.

Üç kanıt türünü ayrı tutun:

1. Uygulama testleri, iş davranışını ve hata işleme biçimini ortaya koyar.
2. Protokol testleri, sınanan aktarım ve özellik davranışını ortaya koyar.
3. Dağıtım testleri; vekil sunucunuz, kimlik sağlayıcınız,
   veritabanınız, kaynak sınırlarınız ve gözlemlenebilirlik yapılandırmanızla davranışı ortaya koyar.

Model odaklı bir uçtan uca test; araç seçimi,
onay deneyimi ve sonuçların sunumu hakkında ek kanıt sağlar. Tekrarlanabilir
protokol testlerinin yerini tutmaz.
Sabit kodlanmış bir bearer token yerine kurgusal test verileri ve en az ayrıcalıklı test kimlikleri
kullanın.

## MCP iş akışı tasarım kalıpları

### Zincirleme ve bileşim

Şunu [istemcinin `reading_list`](../../../08-BestPractices/samples/python/client.py) küçük bir bileşim örneği olarak kullanın. İki bağımsız arama yapar, her iki sonucu da doğrular,
ardından kategoriye göre anahtarlanmış tek bir çıktı oluşturur. İş akışının
10 saniyelik bir zaman sınırı vardır ve tam olarak iki alt görev oluşturur.
10 saniyelik bir zaman sınırı vardır ve tam olarak iki alt görev oluşturur.

Örneğin, idempotent bir bilet oluşturma işlemini yeniden denemek ikinci bir
bilet oluşturmamalıdır. Salt okunur bir arama daha basittir, ancak yine de bir zaman sınırı ve hata
işleme gerektirir.

Bir belge işleme zincirinde her geçişi açıkça belirtin:

| Aşama | Sonraki aşamadan önce doğrulanacak sözleşme |
| --- | --- |
| Getir | Yetkilendirilmiş belge kimliği, sınırlandırılmış bayt sayısı ve desteklenen medya türü. |
| Çıkar | Metin ve çıkarma durumu; başarısız bir çıkarmanın özeti oluşturulmaz. |
| Sınıflandır | Kaynağı belirtilmiş, belgelenmiş kategori kümesinden bir değer. |
| Özetle | Kaynak kimliğine ve içerik sürümüne bağlı bir özet. |

Önceki araç sonucunun tamamını değil, yalnızca gerekli alanları aktarın. Gerekirse
çağrılar arası durumu açık bir tanıtıcı altında kalıcı hâle getirin ve bu tanıtıcının her
kullanımını yetkilendirin. Bir bağlantının önceki çağrıyı hatırlayacağına güvenmeyin.

### Yönlendirici ve paralel işleme

Bir yönlendirici çıkarıcılar arasında seçim yapıyorsa, izin verilen biçimden işleyiciye
eşlemesini kullanın. Kodu dinamik olarak içe aktarmak veya rastgele girdiden araç adı
oluşturmak yerine desteklenmeyen biçimleri reddedin. Hedefte izinleri yeniden
denetleyin; yönlendirme yetki devretmez.

Yalnızca bağımsız işleri paralelleştirin. Örnekteki `TaskGroup` gerekli bir dal başarısız olduğunda kardeş
işleri iptal eder ve iki dal da tamamlanana kadar başarı bildirmez. Girdi boyutuna bağlı dallanma için her belge başına bir görev oluşturmak yerine
sınırlı bir kuyruk ve çalışan sayısı kullanın. Kısmi sonuçlara izin verilip verilmediğini
tanımlayın ve bunları açıkça temsil edin.
Kısmi sonuçlara izin verilip verilmediğini tanımlayın ve bunları açıkça temsil edin.

### Hata kurtarma ve güvenli yeniden denemeler

Salt okunur bir bağımlılığı yalnızca belgelenmiş geçici hatalarda;
sınırlı deneme sayısı, genel bir zaman sınırı, bekleme süresi, rastgele sapma ve geçerli
`Retry-After` yönergelerle yeniden deneyin. Doğrulama veya izin hatalarını yeniden denemeyin.
Onaylanmış bir yedek seçeneğin kaynağını ve güncelliğini belirtin; farklı anlam taşıyan verileri sessizce
onun yerine koymayın.

Yazma işlemlerinde zaman aşımı veya iptal, işlemin
gerçekleşmediğini kanıtlamaz. Aynı sabit işlem anahtarını koruyun, bu anahtarı çağırana, araç sürümüne
ve etkiyi belirleyen girdilere bağlayın, ardından başka bir denemeden önce
yetkili durumu uzlaştırın. MRTR devamları da yan etkileri idempotent hâle getirmez.
Devam bütünlüğünü koruyun ve uygulamanın gerektirdiği durumlarda sunucu tarafında tek kullanım veya
yinelenenleri ayıklama uygulayın.

## Araç tasarımına eşlik eden ders

[Bir modelin seçebileceği ve istemcinin güvenebileceği araçlar tasarlama](./tool-design/README.md)
yapılandırılmış sonuçları, JSON Schema 2020-12 sınırlarını, çıktı şeması
ihlallerini, araç adı kurallarını, kararlı `tools/list` sırayı ve gözden geçirilmiş
tanımların sabitlenmesini daha ayrıntılı ele alır; böylece değişen bir açıklama kullanılmadan önce reddedilir. Testleri çevrimdışı olarak süreç içi bir istemciyle çalışır:
çevrimdışı olarak süreç içi bir istemciyle çalışır:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Güvenilirlik üzerine eşlik eden ders

[MCP araçları için güvenli yeniden denemeler: güvenilirlik yan-araç kalıbı][sidecar] şunları içerir:
kayıp yanıtları, yeniden başlatma sonrası kurtarmayı, değişen girdileri,
belirsiz iddiaları ve eşzamanlı kabulü kapsayan altı deterministik hata enjeksiyon testi.

Depo kök dizininden şunu çalıştırın:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Bu yardımcılar yalnızca Python ve SQLite kullanır. Bunlar **sıradan uygulama
kodudur, MCP kablo uç noktaları değildir**. Testlerin başarılı olması kurtarma algoritmasını
gösterir, protokol uyumluluğunu değil. Eşlik eden aracın önerilen araç tanımı bir bağdaştırıcı sözleşmesini
örnekler; yardımcı bu tanımı kaydetmez veya doğrulamaz.

İşlem kontrol noktası, uygulamanızın kaydettiği şeylerin kanıtıdır.
Hedef sistemden yetkili geri okuma, dış etkinin gerçekleştiğini ortaya koyar.
Bu kanıt yoksa veya çelişkiliyse, yeniden denemenin güvenli olduğunu tahmin etmek yerine
durun.

## Performans iyileştirmesi

### Önbelleğe alma ve kaynak sınırları

Önbelleğe almadan önce ölçüm yapın. Belge örneği en fazla 20 küçük kayıt döndürür,
sonuç önbelleği tutmaz ve SQLite kilidi bekleme zaman aşımını kullanır. Bu
zaman aşımı, **genel bir sorgu yürütme zaman sınırı** değildir. İstemcinin iş akışı
zaman sınırı bekleme süresini sınırlar; iptal, engelleyici
veritabanı işleminin hemen duracağını garanti etmez.

Üretimde kullanılacak bir sonuç önbelleği için yetkilendirme kapsamını, normalleştirilmiş
bağımsız değişkenleri, şema sürümünü ve ilgili veri sürümünü önbellek anahtarına ekleyin.
Önbellek erişimini yeniden yetkilendirin, sınırlı saklama süresi kullanın ve değişikliklerden sonra geçersiz kılın.
Bir kiracının önbelleğe alınmış sonucunu başka bir kiracı için asla yeniden kullanmayın.

Protokol önbelleği ipuçları farklı bir sözleşmedir. Keşif, listeler ve kaynaklar için `ttlMs` ve
`cacheScope` yönergelerine uyun; bunlar rastgele araç sonuçlarını otomatik olarak
önbelleğe alınabilir hâle getirmez. Araç listelerini deterministik sırada döndürün.

Eşzamanlılığı, kuyruk uzunluğunu, yük boyutunu, bağlantı havuzlarını ve alt sistem
zaman sınırlarını kısıtlayın. Uygun dağıtım sınırında atomik bir hız sınırlayıcı kullanın;
süreç içi bir sayaç, birden çok çoğaltma arasında paylaşılan bir kota değildir.

### Gözlemlenebilirlik ve yük testleri

MCP iletileri için stdio'yu `stdout` yalnızca kullanın. Tanılama bilgilerini şuraya gönderin: `stderr`
ve yapılandırılmış izleme için OpenTelemetry kullanın. Token'ları, belge
içeriklerini veya ham kullanıcı tanımlayıcılarını günlüğe kaydetmeyin. Metrik etiketleri olarak istek kimlikleri yerine araç
adı ve sonuç gibi sınırlı kardinaliteli etiketler kullanın.

Gecikme dağılımlarını kaydedin (örneğin p50, p95 ve p99); iş hacmini, hata
oranını, kuyruk süresini, belleği, CPU'yu ve alt sistem doygunluğunu ölçün. Uygulama
hatalarını aktarım hatalarından ayırın. Kabul eşiklerini açıklanmamış bir ortalamaya değil, belirtilen bir
iş yüküne ve hizmet hedefine göre belirleyin.

Gerçek MCP istekleri ve gerçekçi test verileriyle gerçek aktarım üzerinde yük testi yapın.
Isınma, kademeli artış, kararlı durum yükü ve kurtarma süreci ekleyin. Eşzamanlılık, hız sınırlama ve enjeksiyonla oluşturulan hatalar altında
sonuçların doğru kaldığını doğrulayın.
Özel bir `/execute` uç noktasına yönelik genel bir HTTP testi, MCP birlikte çalışabilirliğini
veya kapasitesini kanıtlamaz.

## Kaynak bağlantılı SDK uygulamaları

Diller arasında SDK kaydı ve aktarım kurulumunu karşılaştırırken [Modül 04'teki](../04-PracticalImplementation/README.md)
eksiksiz projeleri kullanın:

- [Python sunucusu](../../../04-PracticalImplementation/samples/python/server.py)
  ve [istemcisi](../../../04-PracticalImplementation/samples/python/client.py).
- [TypeScript sunucusu](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [JavaScript sunucusu](../../../04-PracticalImplementation/samples/javascript/index.js).
- [C# aracı](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  ve [ana makinesi](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Java uygulaması](../04-PracticalImplementation/samples/java/containerapp/README.md).

Bu projelerin kendilerine özgü bağımlılıkları ve doğrulama gereksinimleri vardır.
Modül 08 testleri bu projeleri derlemez veya sertifikalandırmaz. Çalıştırmadan önce her projenin
README dosyasında hedef revizyonu ve kurulumu kontrol edin.

Yerel Python örneği, Python projesiyle aynı gerçek `MCPServer`, `@server.tool()`,
`Client`ve `StdioServerParameters` API'lerini kullanır. Yerlerine başka bir
arayüz, uydurma araç yanıtı sınıfları veya `ITool` MCP SDK API'leriymiş gibi sunulan
özel REST uç noktaları koymaz.

## Alıştırma

Önce mevcut testleri kullanarak şu soruları yanıtlayın:

1. Zorunlu aramalardan biri başarısız olursa ne olur?
2. Başarılı bir yerel test, uzak bir kullanıcının yetkilendirildiğini neden kanıtlamaz?
3. Bilet oluşturma yanıtı kaybolursa bileti yeniden oluşturmak güvenli midir?

Yanıtlarınızı kontrol edin: iş akışı başarısız olur; örnek, uzak kimlik doğrulama yerine sabit bir tanıtım
kimliği kullanır ve yazma işleminin sonucu bilinmez;
bu nedenle yeniden denemeden önce sonucu uzlaştırın.

İsteğe bağlı bir geliştirme olarak, belge iş akışını TXT, PDF
ve DOCX biçimlerini açıkça belirtilmiş,
yetkilendirilmiş belge başvurularıyla kabul edecek şekilde genişletin. Önce bir biçimi uygulayın, ardından şunları ekleyin:

1. Sınırlandırılmış girdileri, belgelenmiş çıktıları ve desteklenmeyen biçim hatalarını içeren bir şema.
2. Kurgusal test verileriyle çıkarma ve sınıflandırma için birim testleri.
3. Gerçek keşfi ve yapılandırılmış sonuçları denetleyen bir SDK tümleştirme testi.
4. Çıkarma başarısız olduktan sonra özetlemeyi engelleyen bir hata testi.
5. Kısmi başarısızlık için açık bir ilkeyle sınırlandırılmış paralel bir toplu işlem.
6. Herhangi bir yazma işlemi eklemeden önce ayrı bir idempotency ve uzlaştırma tasarımı.

Kesin komutları ve gözlemlenen sonuçları kaydedin. Test ettiklerinizi,
test etmediklerinizden ayırın. Yerel bir test verisi, üretim
kimlik doğrulamasını, performansı veya bulut dağıtımını kanıtlamaz.

## Özet

Odaklı, sınırları belirlenmiş araçlar ve açık hatalar iş akışlarını test etmeyi kolaylaştırır.
Uygulama davranışını, gerçek MCP iletilerini ve dağıtım denetimlerini
ayrı ayrı test edin. Sonucu belirsiz bir yazma işlemini yeniden denemeden önce hedefi kontrol edin.

## Ek kaynaklar

- [MCP `2026-07-28` spesifikasyonu][spec]
- [Sürüm oluşturma ve uyumluluk][versioning]
- [Araçlar, şemalar, sonuçlar ve hatalar][tools]
- [Akışlı HTTP][http]
- [Çoklu gidiş-dönüş istekleri][mrtr]
- [Görevler uzantısı](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Kullanımdan kaldırılan özellikler][deprecated]
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Microsoft Foundry geliştirici topluluğu](https://aka.ms/foundrydevs)

## Sırada ne var?

Önceki: [Uygulamalı gerçekleştirim](../04-PracticalImplementation/README.md).
İsteğe bağlı: [Güvenli yeniden denemeler ve güvenilirlik yan-araçları][sidecar] konusunu
daha ayrıntılı inceler ve bu derse geri döner.
Sonraki: [Vaka incelemeleri](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->