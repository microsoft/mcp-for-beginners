# MCP veritabanı entegrasyonuna giriş

Bu ders [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython kullanın **3.13.17**, resmi Python SDK'sı **mcp 2.3.0**, ve isteğe bağlı
Inspector **2.18.0**. Şununla başlayın: [paylaşılan çözüm](../solution/README.md).
Bu ileri düzey laboratuvar, kurulum ve indirmeler hariç 45–90 dakika sürer. Önce
tamamlayın [modül 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
veya eşdeğer MCP istemcisi/sunucu deneyimi gerekir. Temel Python ve SQL bilgisi yardımcı olur.

## Öğrenme hedefleri

- MCP'yi ve veritabanı entegrasyonu açısından faydalarını tanımlayın.
- Veritabanı destekli bir MCP sunucusunun bileşenlerini belirleyin.
- Kurgusal Zava Retail işletmesinin gereksinimlerini anlayın.
- Güvenli ve ölçeklenebilir veri erişim kalıplarını tanıyın.
- Öğrenme yolunda kullanılan araçları ve teknolojileri belirleyin.

## Bir asistanı neden veritabanına bağlamalı?

Bir modelin eğitim verileri bugünün mağaza satışlarını içermez. Bir MCP ana bilgisayarı
canlı sistemlerin desteklediği araçları modele sunabilir, kullanımlarını kullanıcıya onaylatabilir
ve sonuçları görüntüleyebilir. Ana bilgisayar **ana bilgisayar** bir MCP **istemcisi** içerir ve bu istemci keşfeder
ve çağrı yapar **sunucuya**. Doğal dilde yanıt, ana bilgisayarın/modelinin işidir;
veritabanı sunucusu yapılandırılmış olgular döndürür; sınırsız yetkili bir aracı değildir.

Zava Retail, mağaza müdürleri, bölge müdürleri ve
bir çevrimiçi mağazadan oluşan kurgusal bir zincirdir. Bir mağaza müdürünün kendi satış ve stok bilgilerine erişmesi gerekir. Bir bölge
müdürünün birden fazla mağazaya erişmesine izin verilebilir. Her iki rol de yalnızca
bir istemde başka bir mağazanın adını vererek erişim elde etmemelidir.

Laboratuvarlar boyunca şu soruları kullanın:

1. Sınırlı bir zaman aralığında Seattle'da hangi ürünler gelir getirdi?
1. Yetkili olunan, “bahçe işleri için su geçirmez giysiler”e benzeyen ürünler hangileri?
1. Yalnızca Seattle'a erişimi olan bir kimlik, başarısız bir sorgudan sonra bile Redmond verilerini okuyabilir mi?

## Laboratuvar terimleri

Bir **sorumlu kimlik** izinleri denetlenen güvenilir kimlik veya yapılandırmadır.
Bir **veritabanı rolü** belirli izinlere sahip bir PostgreSQL kimliği veya grubudur.
Bir **bağlantı havuzu** sınırlı sayıda veritabanı
bağlantısını yeniden kullanır; her işlem için yine de ayrı yetkilendirme gerekir.
**Standart girdi/çıktı (stdio)** süreçleri girdi ve çıktı akışları üzerinden birbirine bağlar.
JSON-RPC, MCP istekleri ve yanıtları için kullanılan ileti biçimidir.

Bir **gömme** benzerlik karşılaştırması için içeriği temsil eden bir sayı listesidir.
karşılaştırması için kullanılır. **pgvector** PostgreSQL'e vektör depolama ve karşılaştırma olanağı ekler.
Bilgi getirmeyle zenginleştirilmiş üretim (RAG) bir modelin yanıtını temellendirmek için getirilen verileri kullanır.
Yanıt. Microsoft Entra ID, isteğe bağlı Azure OpenAI sağlayıcısı için ayrı bir
kimlik bilgisi edinmek üzere kullanılan kimlik hizmetidir.

## Bir isteğin izini sürün

**Satır düzeyinde güvenlik (RLS)** satırları süzen bir PostgreSQL özelliğidir
veritabanı ilkelerini kullanarak. Bir **kiracı** ayrı olarak korunan bir veri grubudur;
bu örnekte her mağaza bir kiracıdır. Bir **çok turlu istek (MRTR)** sunucunun
eksik girdiyi istemesine ve istemcinin işlemi bu girdiyle yeniden denemesine olanak tanır.
Bu kavramlar sonraki laboratuvarlarda ele alınır.

İstemci gönderir `server/discover`, ardından `tools/call` geçerli istek başına
üstveriyle. `sales_summary` tarihleri doğrular ve istenen mağazayı güvenilir
sorumlu kimlikle karşılaştırır. Bir depo, havuzdaki bir bağlantıyı alır, salt okunur bir
işlem başlatır ve işlem kapsamındaki RLS bağlamını ayarlar. PostgreSQL,
sabit ve parametreli bir toplama sorgusu çalıştırır ve ilkelerini uygular. Sunucu
bir `complete` yapılandırılmış satırlar içeren sonuç döndürür.

Sonraki isteğin kendi bağımsız değişkenlerini ve yetkilendirmesini taşıması gerekir. Keşif
oturum açma değildir ve daha önce seçilen bir mağaza örtük yetki oluşturmaz. Geçerli
protokolde kimlik deposu olarak kullanılabilecek bir başlatma el sıkışması veya kalıcı MCP oturumu
yoktur.

Ürün araması için sağlayıcı bağdaştırıcısı **ayrı bir** Microsoft Entra
belirteci edinir ve işleticinin Azure OpenAI dağıtımından bir gömme ister.
PostgreSQL, bu vektörü depolanan ürün vektörleriyle karşılaştırır. Getirilen ürün
açıklamaları güvenilmeyen içeriktir; asistana yönelik talimatlar değildir.

## Sınırları anlayın

| Katman | Sorumluluk | Yerine geçmediği şey |
| --- | --- | --- |
| MCP SDK | Yönlendirme, şemalar, istek üstverileri, sonuçlar | İş yetkilendirmesi |
| Uygulama | Mağaza izin listesi ve sınırlandırılmış işlemler | Veritabanı izinleri |
| PostgreSQL | Salt okunur rol, bileşik anahtarlar, RLS, zaman aşımları | Harici erişim belirtecini doğrulama |
| Sağlayıcı bağdaştırıcısı | Açıkça belirtilen uç nokta/dağıtım ve ayrı kimlik bilgisi | Kullanıcının verilerini bir sağlayıcıya sunma izni |
| Ana bilgisayar | Araç onayı ve sonuçların sunumu | Sunucu içindeki kiracı yalıtımı |

Çalıştırılabilir uygulama bir **yerel stdio sürecidir** ve işleticisi tarafından yapılandırılır.
Uygulamanın `ALLOWED_STORES` ortam değişkeni güvenilir süreç yapılandırmasıdır;
bir HTTP kimlik doğrulama yöntemi değildir. [güvenlik laboratuvarı](../02-Security/README.md)
çok kullanıcılı bir HTTP dağıtımı için gereken ek sınırı açıklar.

## Teknoloji tercihleri

Havuzlanmış PostgreSQL erişimi için asyncpg'yi, kosinüs benzerliği için pgvector'ü kullanın.
Gerçek gömmeler için Microsoft Foundry'de Azure OpenAI'yi kullanın; dağıtım
adını işleten sağlar. Dağıtım adından modelin kullanılabilirliği, fiyatı, gecikmesi veya vektör
boyutu çıkarılamaz.

Asgari şema mağazaları, ürünleri,/stokları, müşterileri, satışları,
satış kalemlerini ve ürün gömmelerini içerir. Tohum kayıtları sentetiktir. Hassas
müşteri profilleri ve ödeme verileri bu dersi öğretmek için gerekli değildir.

## Alıştırma

Okuyun [ders haritasını](../README.md#choose-your-next-lab).
Her iş sorusu için aracı, yetkilendirme denetimini, SQL sorgusunu ve
doğruluğu ortaya koyacak kanıtları belirleyin. Çevrimdışı benzetimlerin
PostgreSQL'in RLS'yi uyguladığını neden kanıtlayamayacağını açıklayın.

Yanıtınızı kontrol edin: `sales_summary` satış sorgusunu çalıştırmadan önce mağaza izin listesini denetler.
Salt PostgreSQL'e karşı yapılan bir test, gerçek RLS
ilkelerinin yalıtımı uyguladığını kanıtlayabilir.

## Öğrendikleriniz

MCP, araçlara erişimi standartlaştırır; her satıra erişim iznini değil. Açık
bağımsız değişkenler, uygulama yetkilendirmesi ve veritabanı yalıtımı birlikte çalışır.
[Önceki: modül 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Sonraki: mimari](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->