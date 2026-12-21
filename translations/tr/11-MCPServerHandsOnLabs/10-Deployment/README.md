# Dağıtım stratejileri

Bu dersin hedefi [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython kullanın **3.13.17**, **mcp 2.3.0**, ve isteğe bağlı Inspector **2.18.0**.
Bu aşama [paylaşılan yerel uygulamayı](../solution/README.md)ardından
ayrı bir uzak dağıtım kabul alıştırması tanımlar.
Kurulum ve kaynak sağlama hariç 45–90 dakika ayırın. Önce
[testleri](../08-Testing/README.md) okuyun. İsteğe bağlı imajı oluşturmak için
Docker gerekir; gerçek veritabanı erişimi için lab 04 gerekir. Uzak dağıtım, ek uygulama geliştirme ve onaylanmış Azure kaynakları gerektiren bir tasarım
alıştırmasıdır.

## Öğrenme hedefleri

- Sunucuyu çok aşamalı bir kapsayıcı derlemesiyle paketleyin.
- Güvenli ağ bağlantısıyla Azure Container Apps dağıtımını planlayın.
- PostgreSQL kullanılabilirliğini ve kurtarmayı yapılandırın.
- Dağıtım ardışık düzenlerini ve yükseltme kapılarını tasarlayın.
- Ölçülen kaynak sınırlarına göre ölçeklendirin.
- Dağıtımları izleyin ve geri alma pratiği yapın.

## stdio uygulamasını paketleme

Şunları okuyun: [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) ve
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Derlemede CPython 3.13.17 kullanılır,
derleme aşamasındaki sanal ortama sürümü sabitlenmiş doğrudan bağımlılıklar yüklenir
ve son imaja yalnızca çalışma zamanı kaynak kodu kopyalanır. Şunlar hariç tutulur: `.env`,
test dosyaları, önbellekler ve yerel sanal ortam.

Şuradan `solution`, Docker'ı kurmayı seçtiğiniz bir makinede:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

İkinci komut, bir MCP istemcisini bekleyen bir stdio işlemidir. Bir bağlantı noktası
yayımlamaz veya HTTP hizmeti oluşturmaz. Ortam değişkenlerini aktararak uyumlu bir ana makineye işlemi başlatmasını sağlayın
`docker run --rm --interactive` ya da istekleri
bir test istemcisi üzerinden iletin. stdio çerçevelemesini bozabileceğinden sözde TTY kullanmayın.

Veritabanı rotasına **kapsayıcıdan**; kapsayıcı
`localhost` ana makinenin PostgreSQL dinleyicisi değildir. Onaylanmış özel bir
bağlantı ve uygun TLS yapılandırması kullanın. Örneğin bağlanmasını sağlamak için paylaşılan bir veritabanını
tüm arabirimlerde kullanıma açmayın.

Satış/şeması/sağlık araçları sağlayıcı kimlik bilgileri gerektirmez. Kapsayıcı
arama işlemi ayrıca onaylanmış, etkileşimsiz bir Entra kimlik bilgisi veya uygun bir ana makinede yönetilen kimlik
gerektirir. Geliştiricinin ana makinesindeki Azure CLI oturumu açma işlemi,
imaj içinde kendiliğinden mevcut olmaz. Kimlik bilgilerini asla imaj katmanlarına eklemeyin.

Kapsayıcıyı kendi ortamınızda derleyin, çalıştırın ve tarayın. Sözdizimi geçerli bir
Dockerfile, temel imajın, ikili wheel paketlerinin veya kapsayıcı ağının
her platformda çalışacağının kanıtı değildir.

## Uzak Container Apps dağıtımı tasarlama

Azure Container Apps, bir ingress/dinleyicisi iş yükü bekler; stdio işlemi
bir ağ sunucusu değildir. Bu imajı genel ingress arkasına dağıtıp
çalışan bir MCP uç noktası olarak adlandırmayın. **Ingress** ağ
isteklerinin bir hizmete girdiği rotadır; bir **dinleyici** bu istekleri bir bağlantı noktasında kabul eder.

Uzak uzantı alıştırması için önce
[HTTP yetkilendirme sınırını](../02-Security/README.md#design-a-remote-http-authorization-boundary).
uygulayıp test edin. İstek kapsamlı kimlik kullanan, SDK'nın güncel durum bilgisiz Streamable HTTP uygulamasını kullanın.
Yetkilendirme meta verilerini gerektiği gibi herkese açık tutun, araç rotalarını koruyun,
ve Host ile/Origin değerlerini uygun katmanda doğrulayın. Yetkiyi taşımak için bağlantı
bağlılığını, oturum çerezini veya örnek genelindeki kiracıyı kullanmayın.

Onaylanmış Azure araçlarını ve incelenmiş bir altyapı şablonunu kullanarak:

1. Hedef aboneliği/kaynak grubunu, bölgeyi, özel ağı,
   kayıt defterini ve bütçeyi seçin. Kaynak oluşturmadan önce önerilen değişiklikleri inceleyin.
1. Derleyin/kimliği doğrulanmış HTTP uzantısına ait bir imajı tarayın; değişmez
   özetini, bağımlılık çözümlemesini, kaynak revizyonunu ve protokol kanıtını kaydedin.
1. Özel bağlantı kullanarak PostgreSQL Flexible Server sağlayın,
   onaylanmış bir pgvector uzantı sürümünü etkinleştirin ve sağlama,
   veri alma ve salt okunur çalışma zamanı kimliklerini birbirinden ayırın.
1. Azure OpenAI erişimi için yönetilen kimliği ve
   kalan kimlik bilgileri için gizli dizi başvurularını yapılandırın. Bağlantı dizelerini kaynak denetiminde saklamayın.
1. Container Apps dinleyicisini/hedef bağlantı noktasını ve açık ingress politikasını yapılandırın,
   istek zaman aşımlarını, kaynak sınırlarını ve yetkilendirme sunucusu meta verilerini ayarlayın.
1. Kısıtlı bir hazırlık ortamına dağıtın ve protokol, belirteç,
   Origin,/Host, kiracı yalıtımı, iptal ve bağımlılık arızası testlerini çalıştırın.
1. Yalnızca bu kontroller başarılı olduktan sonra yükseltin; geri alma için önceki imajı/yapılandırmasıyla birlikte
   saklayın. Kullanılmayan alıştırma kaynaklarını onaylanmış süreci izleyerek kaldırın.

Bunlar, çalıştırılan kaynak sağlama komutları veya
üretime hazır bir altyapı şablonu değil, operatör eşliğinde yürütülen görevlerdir. Varsayılan laboratuvar testleriyle hiçbir Azure kaynağı veya ücretlendirilebilir
dağıtım oluşturulmaz.

## Ölçeklendirme ve kullanılabilirliği sınırlandırma

Toplam olası bağlantı sayısını, **çoğaltma sayısı ile havuz üst sınırının çarpımı olarak hesaplayın;**,
yönetim, geçişler ve veri alımı için pay bırakın. Yalnızca CPU
sayısına değil, ölçülen eşzamanlı işe, havuz bekleme süresine, gecikmeye ve sağlayıcı kotasına göre ölçeklendirin.
Sağlayıcı kısıtlaması veya veritabanı yük devretmesinden sonra yeniden deneme fırtınalarından kaçının.

Kuruluşun gerektirdiği PostgreSQL yüksek kullanılabilirliğini ((HA),),
belirli bir zamana geri yüklemeyi,
bakım aralığını ve yedek saklama süresini etkinleştirin. Geri yükleme ve yük devretmeyi gerçek hizmet katmanında test edin; HA kullanılabilirliği, uygulamanın
doğru çalışacağının garantisi değildir. Salt okunur uygulama işlemleri de güvenli yeniden deneme ve
iptal politikaları
gerektirir.

## Bir dağıtım ardışık düzeni tanımlama

Uygulamayı yüklemek/ve test etmek, SQL/yapılandırmasını ayrıştırmak,
imajı derleyip taramak ve değişmez bir yapıt yayımlamak için CI kullanın. Dağıtımı, açık ortam onayı, kapsamı sınırlı kimlik ve geri alma ölçütleriyle korumalı bir aşamada tutun.
Dağıtımı, açık ortam onayı, kapsamı sınırlı kimlik ve geri alma ölçütleriyle korumalı bir aşamada tutun.
Korunan gizli dizileri güvenilmeyen kod çalıştıran işlere aktarmayın.

Dağıtımdan sonra araç hata oranını, p95 gecikmesini, veritabanı havuzu bekleme süresini,
sağlayıcı kısıtlamasını ve depo yalıtımı reddetmelerini izleyin. Protokol revizyonunu
gerçek ingress üzerinde yeniden doğrulayın; yerel SDK testi ağ geçidi davranışını kanıtlamaz.

## Uygulama

Hazırlık ortamındaki bir dağıtım için kabul kaydı yazın: kaynak revizyonu, imaj
özeti, hizmet ayarları, kimlik doğrulama veren/hedef kitlesi/kapsamları, veritabanı rolü, çoğaltma
ve bağlantı sınırları, çalıştırılan olumsuz testler, geri yükleme kanıtı ve geri alma
sorumlusu. Gerekli
kontroller tamamlanana kadar dağıtımı üretime hazır olarak tanımlamayın.

Anlayıp anlamadığınızı kontrol edin: sağlanan imaj stdio kullanır ve HTTP
dinleyicisi yoktur. Tek başına genel ingress, onu kimliği doğrulanmış bir MCP sunucusuna dönüştüremez.

## Seçmeli: aynı çağrıyı iki gerçek çoğaltmada çalıştırın

[Aynı çağrıyı iki gerçek çoğaltmada çalıştırın](two-replicas/README.md) (45–60 dk)
yuvarlak sıralı bir proxy arkasında, paylaşılan tek bir depo kullanan iki ayrı sunucu işlemi başlatır.
Bir çoğaltmayı sıra sırasında yeniden başlatır, bir işlem anahtarıyla güvenli biçimde yeniden dener,
iki çoğaltmada tek bir W3C izini takip eder ve ölçülen
sayıları maliyet girdilerine dönüştürürsünüz. Azure Container Apps şablonu isteğe bağlıdır ve
bütçe sınırına tabidir; değerlendirilen kontroller yerel olarak çalışır.

## Öğrendikleriniz

Paketleme, ağ üzerinden hizmet sunma, kimlik doğrulama ve bulut operasyonları farklı
görevlerdir. [Önceki: VS Code tümleştirmesi](../09-VS-Code/README.md) |
[Sonraki: izleme](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->