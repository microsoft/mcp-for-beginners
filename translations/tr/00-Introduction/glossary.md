# MCP sözlüğü

Bir terimi anlamadığınızda bu sözlüğe başvurun, ardından
[çalışma kılavuzuna](../study_guide.md) veya [girişe](./README.md).
Ders bu terimleri, herhangi bir ana uygulamanın arayüzünden ziyade MCP'yi açıklamak için kullanır.
Son üç madde Microsoft Foundry ürünlerini ve bir kurs modelini adlandırır.

Bu ders şu hedefi ele alır: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Aşağıdaki protokol referansları 3 Aralık 2026 tarihinde kontrol edilmiştir.

## Bir terim bul

[MCP](#model-context-protocol-mcp), [Ana makine](#host), [İstemci](#client),
[Sunucu](#server), [LLM](#large-language-model-llm), [Aracı](#agent),
[Araç](#tool), [Kaynak](#resource), [İstem](#prompt),
[Bağlam](#context), [Taşıma](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Şema](#schema), [SDK](#software-development-kit-sdk),
[Keşif](#discovery), [Yetenek](#capability),
[İstek meta verileri](#request-metadata), [Sonuç türü](#result-type),
[Durumsuz](#stateless), [Bilgi isteme](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Uzantı](#extension),
[Görev](#task), [Kimlik doğrulama](#authentication),
[Yetkilendirme](#authorization), [OAuth](#oauth), [Belirteç](#access-token),
[Kapsam](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[İstem enjeksiyonu](#prompt-injection), [Araç açıklaması](#tool-annotation),
[Sayfalandırma](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Gömme](#embedding), [Kökler](#roots), [Örnekleme](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[MCP köprüsü](#mcp-bridge)

## Model Bağlam Protokolü (MCP)

Aralarında bağlam alışverişi yapmak ve yetenekleri çağırmak için açık bir protokol:
uygulamalar ve sunucular. MCP, istemci/sunucu sınırını standartlaştırır;
bir modeli çağırmak için kullanılan API'yi değil. Şununla başlayın: [giriş](./README.md).

## Ana makine

Kullanıcı arayüzünü, model erişimini, izinleri
ve MCP istemcilerini koordine eden uygulama. Örneğin bir düzenleyici ana makine olabilir. Ana makine,
modelin önerdiği araç çağrısını gönderip göndermeyeceğine karar verir; modelin kendisi MCP istemcisi değildir.

## İstemci

Bir MCP sunucusuyla iletişim kurmak için ana makinenin oluşturduğu protokol bileşeni.
Bir ana makine, her biri farklı bir sunucuyla ilişkili birden fazla istemciyi yönetebilir.
Aradaki farkı [temel kavramlar](../01-CoreConcepts/README.md).

## Sunucu

Araçlar, kaynaklar
ve istemler gibi MCP yeteneklerini kullanıma sunan yerel bir süreç veya uzak hizmet. Bir hesap makinesi sunucusu `add` çalıştırmadan bir
araç sunabilir. Şunu deneyin: [ilk sunucu](../03-GettingStarted/01-first-server/README.md).

## Büyük dil modeli (LLM)

Dili işleyen ve üreten bir model. Bir uygulama, LLM'ye araç açıklamaları verebilir
ve çağrı önermesini isteyebilir. Yürütmeyi ve sonuçların modelle paylaşılmasını
yine uygulama denetler.

## Aracı

Bir hedefe yönelik eylemlerin seçilmesine yardımcı olması için model kullanan uygulama iş akışı.
Bir aracı MCP araçlarını kullanabilir, ancak MCP aracının planlama döngüsünü tanımlamaz veya
ona otomatik olarak eylemde bulunma izni vermez.

## Araç

İstemcinin, örneğin yapılandırılmış bağımsız değişkenlerle çağırabileceği adlandırılmış bir işlem; örneğin
`add(a, b)` veya belge araması. Araçların yan etkileri olabilir. Girdi şeması
geçerli bağımsız değişkenleri tanımlar; bunların yürütülmesine izin vermez.

## Kaynak

Sunucunun bir URI aracılığıyla sunduğu veriler; örneğin bir belge veya veritabanı şeması.
Kaynak şablonu, parametrelerle birlikte URI ailesini tanımlar. Bir kaynak URI'sini bilmek,
içeriğine erişim izni vermez.

## İstem

Yapay zekânın genel kullanımında, bir modele verilen girdi veya talimatlar. Bir **MCP istemi**
sunucunun sağladığı ve istemcinin alabileceği, yeniden kullanılabilir bir ileti şablonudur;
isteğe bağlı olarak bağımsız değişkenlerle birlikte alınır. Bir istemi almak, tek başına bir modeli çağırmaz.
Şunları karşılaştırın: [araçlar, kaynaklar ve istemler](../04-PracticalImplementation/README.md).

## Bağlam

Bir modelin veya uygulamanın bir görevi gerçekleştirmesine yardımcı olmak için sağlanan bilgiler; örneğin bir
belge alıntısı veya araç sonucu. Bağlam otomatik olarak güvenilir değildir ve
izinleri geçersiz kılmaz. Şunu keşfedin:
[açık bağlam](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Taşıma

Protokol iletilerini taşıyan mekanizma. MCP, stdio ve Streamable
HTTP bağlamalarını tanımlar; ikisi de aynı temel ileti anlamlarını taşır. Resmî
[taşıma genel bakışına](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

İstemcinin başlattığı bir alt süreçle ileti alışverişi için kullanılan standart girdi ve standart çıktı.
Tanılama günlüklerini standart hataya gönderin; (`stderr`),
protokolün standart çıktısına değil (`stdout`). Şunu deneyin:
[stdio dersi](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

MCP için standart HTTP taşıması. Her ileti, bir MCP uç noktasına gönderilen HTTP POST isteğidir;
yanıt JSON veya istek kapsamlı bir SSE akışı olabilir. MCP protokol oturumu
gerektirmez. Şunu deneyin:
[HTTP akışı](../03-GettingStarted/06-http-streaming/README.md).

## Sunucu tarafından gönderilen olaylar (SSE)

Sunucudan olayları akış hâlinde ileten bir HTTP yanıt biçimi. Streamable HTTP
SSE çerçevelemesini kullanabilir; bu, kullanım dışı bırakılmış HTTP+SSE taşımasıyla aynı şey değildir.
Bir SSE yanıtı, modelin oluşturulmuş metni akış hâlinde ilettiğini kanıtlamaz.

## JSON-RPC

İstekler, yanıtlar, hatalar ve bildirimler için yapılandırılmış ileti biçimi.
MCP, JSON-RPC 2.0 kullanır. Bir isteğin, yanıtının eşleştirilebilmesi için kimliği vardır;
bildirim ise yanıt beklemez.

## Şema

Bir veri yapısının makine tarafından okunabilir açıklaması. Araç girdi şemaları,
gerekli özellikler ve sayı türleri gibi bağımsız değişkenleri açıklamak için JSON Schema kullanır.
Doğrulama, biçimi denetler; bir işlemin yetkilendirilip yetkilendirilmediğini değil.

## Yazılım geliştirme kiti (SDK)

Bir istemciyi veya sunucuyu bir programlama dilinde uygulamak için kullanılan
kitaplık ve yardımcı araçlar. SDK paket sürümleriyle MCP belirtim revizyonları
farklı tanımlayıcılardır. Örneğin bağımlılıklarını ve desteklediği
protokol revizyonunu ayrı ayrı kontrol edin: [Başlarken](../03-GettingStarted/README.md).

## Keşif

Bir sunucunun duyurduğu sürümleri ve yetenekleri bulma:
`server/discover`. Keşif, kimlik doğrulama değildir ve duyurulan destek,
bir aracı çağırma izni vermez. Şuraya bakın:
[sunucu keşfi](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Yetenek

Bir istemcinin veya sunucunun bir özelliği desteklediğine dair bildirim. İstemciler,
her istekte yeteneklerini belirtir; sunucular ise bunları keşif aracılığıyla duyurur.
İsteğe bağlı bir özellik, her iki tarafın da gerekli desteğe sahip olmasını gerektirir.
Resmî [mimariye](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## İstek meta verileri

İsteğin `_meta` alanlarında taşınan protokol bilgileri; bunlara
sürüm ve istemci yetenekleri dahildir. Streamable HTTP, seçili alanları
başlıklarda da yansıtır. Meta veriler, çağrıyı yapanın kimliğinin kanıtı değildir.

## Sonuç türü

Başarılı protokol sonucunun türünü belirten `resultType` alanı;
örneğin `complete` veya `input_required`. JSON-RPC hatası ayrı bir hata
yanıtıdır, başarılı bir sonuç değildir. Daha fazla bilgi için
[protokol özellikleri dersine](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Durumsuz

Her protokol isteği, önceki bir başlatma el sıkışmasına veya protokol oturumuna
dayanmak yerine kendi başına tamamlanır. Uygulamalar yine de, örneğin yetkilendirilmiş tanıtıcılar aracılığıyla
durumu açıkça yönetebilir. Durumsuz olması, her işlemin
yinelenebilir veya yeniden denenmesinin güvenli olduğu anlamına gelmez.

## Bilgi isteme

Sunucunun yanıtın parçası olarak kullanıcıdan ek girdi isteme yöntemi.
Ana makine isteği kullanıcıya sunar ve onaylanan girdiyi toplar. Geçerli
protokolde bu, istenmeyen bir sunucu geri çağrısı değil, MRTR modelini kullanır.

## Çoklu gidiş-dönüş istekleri (MRTR)

Sunucunun `input_required`döndürdüğü, istemcinin istenen girdiyi
aldığı ve istemcinin girdi yanıtlarıyla ve opak istek durumuyla
işlemi yeniden denediği bir model. Yeni isteğin yine de yetkilendirilmesi gerekir.
Resmî [MRTR tanımına](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Uzantı

Açıkça yetenek desteği gerektiren, isteğe bağlı bir MCP eklentisi.
Uzantılar her ana makinede veya sunucuda otomatik olarak kullanılamaz.
Örnekler arasında Tasks ve MCP Apps bulunur; bkz.
[belirtim genel bakışı](https://modelcontextprotocol.io/specification/2026-07-28).

## Görev

İsteğe bağlı Tasks uzantısında, istemcinin ilerlemeyi kontrol etmek ve sonucu almak için
kullanabileceği bir tanıtıcıyla temsil edilen uzun süreli işlem.
Bu, sıradan bir araç çağrısıyla veya kurs alıştırmasıyla aynı şey değildir.
Uzantıyı kullanmadan önce [temel kavramları](../01-CoreConcepts/README.md) okuyun.

## Kimlik doğrulama

İsteği kimin veya neyin yaptığını belirleme. Örneğin bir kimlik bilgisini doğrulamak,
çağrıyı yapanın kimliğini ortaya koyabilir. Bu, söz konusu kimliğin hangi
işlemi gerçekleştirebileceğine karar vermekten farklıdır.

## Yetkilendirme

Kimliği doğrulanmış bir çağrıyı yapanın nelere erişebileceğine veya neler yapabileceğine karar verme. Bunu yalnızca
bağlantı kurulduğunda değil, her işlem ve istenen kaynak için uygulayın.
Şununla başlayın: [MCP güvenliği](../02-Security/README.md).

## OAuth

Erişim belirteçleri kullanan, yetkilendirilmiş erişim çerçevesi. MCP'nin HTTP
yetkilendirme akışında MCP sunucusu, korunan bir kaynak sunucusudur ve MCP
istemcisi, belirteçleri bir yetkilendirme sunucusundan alır. OAuth tek başına bir kullanıcı
oturum açma protokolü değildir; OpenID Connect bir kimlik katmanı ekler.
Şuraya bakın: [MCP yetkilendirmesi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ve [OAuth alıştırması](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Erişim belirteci

Korunan bir hizmete sunulan kimlik bilgisi. Sunucu, belirteci; veren,
hedef kitle, son kullanma tarihi ve geçerli izinler dahil olmak üzere doğrulamalıdır.
Belirteçleri asla günlüklere yazmayın veya bir hizmet için tasarlanmış belirteci kestirme olarak
başka bir hizmete iletmeyin.

## Kapsam

Yetkilendirme akışı aracılığıyla istenen veya verilen adlandırılmış bir izin.
Kapsam erişimi sınırlar; belirli verilere veya işlemlere yönelik denetimlerin
yerini tutmaz. Yalnızca gereken izinleri isteyin.

## Kod değişimi için kanıt anahtarı (PKCE)

Yetkilendirme kodu değişimini,
istemci tarafından oluşturulan ve kod doğrulayıcı adı verilen bir gizli anahtara bağlayan OAuth koruması. Yetkilendirme isteği,
türetilmiş bir sorgulama değeri gönderir; belirteç isteği ise doğrulayıcıya sahip olunduğunu kanıtlar.
MCP yetkilendirmesi S256 sorgulama yöntemini kullanır.

## JSON Web Token (JWT)

Genellikle erişim belirteçleri için kullanılan, talepleri temsil etme biçimi. İmzalı bir JWT
yalnızca çözümlenebildiği için güvenilir değildir: kabul etmeden önce imzasını, verenini,
hedef kitlesini, son kullanma tarihini ve geçerli izinleri doğrulayın.
Şuraya bakın: [basit kimlik doğrulama](../03-GettingStarted/11-simple-auth/README.md).

## İstemci Kimliği Meta Veri Belgesi (CIMD)

İstemci kimliği olarak bir HTTPS URL'si kullanılarak alınan OAuth istemci meta veri belgesi.
Yetkilendirme sunucusu, belgeyi ve kayıtlı yönlendirme
konumlarını doğrular. Belge istemciyi tanımlar; verilere erişim izni vermez.
Şuraya bakın: [MCP yetkilendirmesi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Dinamik İstemci Kaydı (DCR)

Bir istemciyi program aracılığıyla kaydetmeye yönelik OAuth mekanizması. DCR,
MCP 2026-07-28'de kullanım dışı bırakılmıştır; yeni tümleştirmelerde uygun olduğunda İstemci Kimliği Meta Veri Belgeleri
veya önceden kayıt kullanılmalıdır. Şu
[karşılaştırma örneği](../02-Security/samples/cimd-dcr-auth/README.md)
yeni çalışmalar için varsayılan seçenek olarak değil, öğrenme amacıyla eski bir yolu korur.

## İstem enjeksiyonu

Bir modeli veya uygulamayı amaçlanan talimatlarından uzaklaştırmaya çalışan güvenilmeyen içerik.
Alınan bir sayfa veya araç sonucu bu tür içerikler barındırabilir.
Harici metni veri olarak ele alın ve izinleri modelin dışında uygulayın.
Şunları keşfedin: [güvenlik denetimleri](../02-Security/mcp-security-controls.md).

## Araç açıklaması

Bir araçla ilgili meta veri ipuçları; örneğin `readOnlyHint`, `destructiveHint`veya
`idempotentHint`. İpuçları, istemcinin çağrıları açıklamasına veya işlemesine yardımcı olur; ancak
güvenlik denetimi veya aracın güvenli olduğunun kanıtı değildir.

## Sayfalandırma

Bir listenin sınırlı bölümünü, sonraki sayfada kullanılacak bir imleçle döndürme.
Yanıt boyutunu sınırlar ve istemcilerin listenin geri kalanını gerektiğinde almasını sağlar.
Deneyin: [sayfalandırmayı](../04-PracticalImplementation/pagination/README.md).

## Getirme destekli üretim (RAG)

Yanıt oluşturmadan önce ilgili bilgileri alıp
bir modele sunan bir uygulama kalıbıdır. MCP, getirme araçları veya verileri sunabilir,
ancak bir RAG ardışık düzeninin kalitesini tanımlamaz ya da garanti etmez.
Şunları keşfedin: [veritabanı ve RAG laboratuvarları](../11-MCPServerHandsOnLabs/README.md).

## Gömme

Benzerlik araması gibi işlemlerde kullanılan içeriğin sayısal bir temsilidir.
Benzerlik, sonucun doğru olduğunu veya ona erişme izniniz bulunduğunu kanıtlamaz.
Deneyin: [anlamsal arama](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

İlgili dosya sistemi konumlarını açıklamaya yönelik, kullanımdan kaldırılmış bir MCP özelliği.
Roots, erişim denetimi sınırı değil, bilgilendirme amaçlıydı. Yeni çalışmalar için
onaylanmış yolları araç bağımsız değişkenleri, kaynak URI'leri veya sunucu yapılandırması üzerinden iletin
ve erişimi ayrıca denetleyin.

## Örnekleme

Bir sunucunun istemciden model üretimi isteyebildiği, kullanımdan kaldırılmış bir MCP özelliği.
Bu, normal model üretiminin kullanımdan kaldırıldığı anlamına gelmez.
Sunucu tarafındaki yeni entegrasyonlarda, açıkça yetkilendirilmiş bir model sağlayıcısı
API'sini kullanın; bkz. [doğrudan sağlayıcı üzerinden üretim](../05-AdvancedTopics/mcp-sampling/README.md).
Resmî [kullanımdan kaldırma kaydı](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
kullanımdan kaldırılmış özelliklerle kaldırılmış özellikleri birbirinden ayırır.

## Foundry Toolkit

Visual Studio Code için Microsoft Foundry Toolkit: düzenleyicinizde aracıları, modelleri ve MCP sunucularını oluşturup
test etmeye yönelik bir uzantıdır. Bu bir
geliştirme aracıdır; bir MCP uç noktası değildir, ancak başlangıç kodu oluşturabilir
bir [Foundry Toolbox](#foundry-toolbox). Bir [MCP köprüsü](#mcp-bridge).
değildir. Şunu deneyin: [Foundry Toolkit dersi](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
veya şu genel bakışı okuyun: [Learn genel bakışı](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Microsoft Foundry projesindeki yönetilen bir MCP uç noktasıdır. Aracılara MCP sunucuları, OpenAPI, A2A ve web araması gibi birçok araç için tek bir
uç nokta sunar
ve Azure'ın (ücretli kaynaklarını)gerektirir. Bir araç `require_approval=always`
engellemez `tools/call`; aracının kodu önce kullanıcıdan izin istemelidir.
MCP 2026-07-28 ile uyumluluğu test edilmemiştir
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Karşılaştırın: [Foundry Toolkit](#foundry-toolkit) ve [MCP köprüsü](#mcp-bridge)ya da
şu genel bakışı okuyun: [Toolbox genel bakışı](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP köprüsü

Bu kursta, bir MCP sunucusunun araçlarını Foundry aracısına işlev araçları olarak sunan ana makine kodu
ele alınır. Ana makine izin verilenler listesini denetler, her çağrı için onayınızı ister, çağrıyı bir MCP istemcisiyle yürütür ve sonucu döndürür. Bu, kursa özgü bir
kalıptır; bir Microsoft ürünü değildir ve
şunlardan farklıdır:
[Foundry Toolbox](#foundry-toolbox) ve [Foundry Toolkit](#foundry-toolkit).
Şunlara bakın: [5.13. ders](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
ve [Foundry işlev çağırma](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Öğrenmeye devam edin

Şuraya dönün: [beş aşamalı öğrenme yolu](../study_guide.md#five-stage-learning-path)
veya [temel kavramlar](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->