# MCP'nin temel kavramları: ana makineler, istemciler ve sunucular

**Önceki:** [MCP'ye Giriş](../00-Introduction/README.md) ·
**Sonraki:** [2026-07-28 revizyonu](./mcp-2026-07-28.md)

Bu ders şu sürümü temel alır: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![MCP'nin Temel Kavramları](../../../translated_images/tr/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

İsteğe bağlı ders videosunu izlemek için yukarıdaki görseli seçin. Video,
önceki bir protokol revizyonunu gösterebilir; mevcut istek modeli için bu dersi kullanın.

Model [Bağlam (MCP)](https://github.com/modelcontextprotocol)
Protokolü, uygulamaların harici araçlara ve verilere bağlanması için standart bir yol sağlar. Büyük bir dil modeli
(LLM) (LLM) bir araç kullanmayı önerebilir, ancak isteği gönderip göndermemeye ve nelerin paylaşılacağına
uygulama karar verir.

**Ön koşul:** Şunu okuyun: [giriş](../00-Introduction/README.md). Bu kavramsal çalışma için
bir programlama ortamı, hesap veya önceden MCP deneyimi
gerekmez.

**Tahmini süre:** Kurulum ve indirmeler hariç 20–40 dakika. Önce
mimarinin, sunucu temel öğelerinin, bilgi akışının ve önemli çıkarımların üzerinden geçin, ardından
çalışmayı tamamlayın. Protokol ayrıntıları ve dile özgü kodlar
isteğe bağlı başvuru materyalidir; ilk sunucu dersinden sonra bunlara geri dönebilirsiniz.

## Bilinmesi gereken terimler

- **Protokol:** mesaj alışverişi için üzerinde uzlaşılmış kurallar.
- **Ana makine:** kullandığınız uygulama. Uygulamanın **istemcisi** MCP mesajlarını bir
  **sunucusuna**, gönderir; sunucu, özellikler sağlayan bir programdır.
- **Aktarım:** mesajların nasıl iletildiğidir. Standart girdi/çıktı ((stdio)) yerel süreçleri birbirine
  bağlar; Akış Yapılabilir HTTP ise mesajları HTTP üzerinden gönderir.
- **JSON-RPC:** JSON ile yazılmış istek ve yanıtlar için bir biçim. Bir
  **şema** araç girdileri gibi verilerin yapısını ve kısıtlamalarını tanımlar.
- **Yetenek:** desteklenen bir özellik. **Keşif** istemcinin sunucunun neleri
  desteklediğini öğrenmesini sağlar; bir **URI** bir kaynağın tanımlayıcısıdır.
- **Birden çok gidiş-dönüş gerektiren istek (MRTR):** sunucunun bir
  girdi gerektiren sonuç döndürdüğü ve istemcinin istenen girdiyle yeniden deneyebildiği istektir.

## Temel öğrenme hedefleri

Bu dersin sonunda şunları yapabileceksiniz:

- MCP istemci-sunucu mimarisini anlamak.
- Ana makinelerin, istemcilerin ve sunucuların rollerini ve sorumluluklarını belirlemek.
- MCP'yi esnek bir entegrasyon katmanı yapan temel özellikleri incelemek.
- MCP ekosistemindeki bilgi akışını öğrenmek.
- Güvenli bir araç isteğini açıklamak ve bir örnekle anladıklarınızı sınamak.

## MCP mimarisi: daha yakından bakış

MCP ekosistemi istemci-sunucu modeli üzerine kuruludur. Bu modüler yapı, yapay zekâ uygulamalarının araçlar, veritabanları, API'ler ve bağlamsal kaynaklarla verimli şekilde etkileşim kurmasını sağlar. Bu mimariyi temel bileşenlerine ayıralım.

MCP, özünde bir ana makine uygulamasının birden çok sunucuya bağlanabildiği istemci-sunucu mimarisini izler:

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **MCP Ana Makineleri**: MCP aracılığıyla verilere erişmek isteyen VSCode, Claude Desktop, IDE'ler veya yapay zekâ araçları gibi programlar
- **MCP İstemcileri**: bir sunucuyla tek bir mantıksal ilişkiyi sürdüren protokol bileşenleri; MCP
  istekleri tek bir kalıcı `2026-07-28` bağlantıya veya oturuma
  bağlı değildir
- **MCP Sunucuları**: Her biri standartlaştırılmış Model Context Protocol aracılığıyla belirli yetenekleri sunan hafif programlar
- **Yerel Veri Kaynakları**: MCP sunucularının güvenli bir şekilde erişebildiği bilgisayarınızdaki dosyalar, veritabanları ve hizmetler
- **Uzak Hizmetler**: MCP sunucularının API'ler aracılığıyla bağlanabildiği, internet üzerinden kullanılabilir harici sistemler.

MCP belirtimi, tarih tabanlı sürümleme kullanan ve gelişmekte olan bir standarttır
(YYYY-MM-DD biçimi). Güncel kararlı protokol sürümü **2026-07-28**
(3 Aralık 2026'da kontrol edildi). Şuraya bakın:
[2026-07-28 protokol belirtimi](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Güncel sürüm:** MCP `2026-07-28` taşıma katmanını durum bilgisi tutmaz hâle getirir;
> el sıkışma ve protokol düzeyindeki `initialize` oturum kimliklerini kaldırır. Ayrıca bir Extensions çerçevesini resmileştirir ve
> Roots, Sampling ve Logging özelliklerini kullanımdan kaldırarak bunların yerine daha yeni yaklaşımlar getirir. Açıklama ve
> geçiş yönergeleri için şuraya bakın:
> [MCP'deki Yenilikler: 2026-07-28 Belirtimi](./mcp-2026-07-28.md)
> . Aşağıdaki isteğe bağlı kod örnekleri
> sürümünü hedefler `2026-07-28`; sürüm dersi, tarihsel karşılaştırmayı belirtir.

### 1. Ana makineler

Model Context Protocol'de ((MCP)), **ana makineler** kullanıcıların protokolle etkileşim kurduğu birincil arayüzü sunan yapay zekâ uygulamalarıdır. Ana makineler, sunucu başına bir mantıksal istemci ilişkisi olacak şekilde, özel istemciler aracılığıyla birden fazla MCP sunucusunu koordine eder. Ana makine örnekleri:

- **Yapay zekâ uygulamaları**: Claude Desktop, Visual Studio Code, Claude Code
- **Geliştirme ortamları**: MCP entegrasyonlu IDE'ler ve kod düzenleyicileri  
- **Özel uygulamalar**: Belirli amaçlar için geliştirilmiş yapay zekâ aracıları ve araçlar

**Ana makineler** yapay zekâ modeli etkileşimlerini koordine eden uygulamalardır. Bu uygulamalar:

- **Yapay zekâ modellerini düzenler**: Yanıt üretmek ve yapay zekâ iş akışlarını koordine etmek için LLM'leri çalıştırır veya onlarla etkileşim kurar
- **İstemci ilişkilerini yönetir**: Ana makinenin kullandığı her MCP
  sunucusu için bir MCP istemcisi oluşturur ve yönetir
- **Kullanıcı arayüzünü denetler**: Konuşma akışını, kullanıcı etkileşimlerini ve yanıtların sunumunu yönetir  
- **Güvenliği uygular**: İzinleri, güvenlik kısıtlamalarını ve kimlik doğrulamayı denetler
- **Kullanıcı onayını yönetir**: Veri paylaşımı ve araç yürütme için kullanıcı onayını yönetir

### 2. İstemciler

**İstemciler** ana makinenin belirli MCP sunucuları için oluşturduğu protokol bileşenleridir. Bu,
kalıcı bir ağ bağlantısı gerekliliği değil, mantıksal bire bir ilişkidir. MCP'de
her istek `2026-07-28`kendi içinde eksiksizdir
ve herhangi bir sunucu örneği tarafından işlenebilir.

**İstemciler** ana makine uygulamasındaki bağlayıcı bileşenlerdir. Bu bileşenler:

- **Protokol iletişimi**: Şu tür JSON-RPC 2.0 istekleri gönderir: `tools/call`, `resources/read`ve `prompts/get`; kullanıcının sohbet mesajı tek başına bir MCP isteği değildir
- **Yetenek keşfi**: Bir sunucunun desteklediği `server/discover` protokol sürümlerini, yetenekleri ve uzantıları öğrenmek için
  kullanır
- **Araç yürütme**: Ana makinenin yetkilendirdiği araç çağrılarını gönderir ve sonuçlarını ana makineye döndürür
- **Gerçek zamanlı güncellemeler**: Desteklenen değişiklik bildirimlerini almak için kaydolur `subscriptions/listen`
- **Yanıt işleme**: Protokol sonuçlarını çözümler; modele ve kullanıcı arayüzüne neyin ulaşacağına ana makine karar verir

### 3. Sunucular

**Sunucular** MCP istemcilerine bağlam, araçlar ve yetenekler sağlayan programlardır. Yerel olarak çalışabilirler ((ana makineyle aynı bilgisayarda)) veya uzaktan ((harici platformlarda)); istemci isteklerini işlemekten ve yapılandırılmış yanıtlar sağlamaktan sorumludurlar. Sunucular, standartlaştırılmış Model Context Protocol aracılığıyla belirli işlevler sunar.

**Sunucular** bağlam ve yetenek sağlayan hizmetlerdir. Bu hizmetler:

- **Özellik kaydı**: Kullanılabilir temel öğeleri kaydeder ve sunar ((kaynaklar, istemler, araçlar)) istemcilere
- **İstek işleme**: İstemcilerden gelen araç çağrılarını, kaynak isteklerini ve istem isteklerini alır ve yürütür
- **Bağlam sağlama**: Model yanıtlarını iyileştirmek için bağlamsal bilgiler ve veriler sunar
- **Durum yönetimi**: Gerektiğinde isteklere açık tutamaçlar
  ekleyerek uygulama durumunu korur; MCP `2026-07-28` protokol düzeyinde oturum kullanmaz
- **Gerçek zamanlı bildirimler**: Yalnızca şu yolla kaydolan istemcilere değişiklik bildirimleri gönderir: `subscriptions/listen`; istekle ilgili ilerleme, isteği başlatan yanıt akışında kalır

Sunucular, modellerin yeteneklerini özelleştirilmiş işlevlerle genişletmek için herkes tarafından geliştirilebilir ve hem yerel hem de uzak dağıtım senaryolarını destekler.

### 4. Sunucu temel öğeleri

Model Context Protocol'deki sunucular ((MCP)) zengin etkileşimler için temel yapı taşlarını tanımlayan üç temel **temel öğe** sağlar. Bu temel öğeler, protokol aracılığıyla kullanılabilen bağlamsal bilgi ve eylem türlerini belirtir.

MCP sunucuları aşağıdaki üç temel öğenin herhangi bir bileşimini sunabilir:

#### Kaynaklar

**Kaynaklar** yapay zekâ uygulamalarına bağlamsal bilgi sağlayan veri kaynaklarıdır. Modelin anlayışını ve karar verme yeteneğini geliştirebilecek statik veya dinamik içerikleri temsil ederler:

- **Bağlamsal veriler**: Yapay zekâ modeli tarafından kullanılabilecek yapılandırılmış bilgiler ve bağlam
- **Bilgi tabanları**: Belge depoları, makaleler, kılavuzlar ve araştırma yazıları
- **Yerel veri kaynakları**: Dosyalar, veritabanları ve yerel sistem bilgileri  
- **Harici veriler**: API yanıtları, web hizmetleri ve uzak sistem verileri
- **Dinamik içerik**: Harici koşullara göre güncellenen gerçek zamanlı veriler

Kaynaklar URI'lerle tanımlanır ve keşif için `resources/list` , alma işlemi içinse `resources/read` yöntemlerini destekler:

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Bu URI'ler örnek amaçlı tanımlayıcılardır; bu sistemlere erişim isteği değildir.
Parametreli kaynaklar şu yolla duyurulur: `resources/templates/list`.
Model bağlamına hangi kaynak içeriğinin ekleneceğini ana makine seçer.

#### İstemler

**İstemler** dil modelleriyle etkileşimleri yapılandırmaya yardımcı olan yeniden kullanılabilir şablonlardır. Standart etkileşim kalıpları ve şablonlaştırılmış iş akışları sağlarlar:

- **Şablon tabanlı etkileşimler**: Önceden yapılandırılmış mesajlar ve konuşma başlatıcıları
- **İş akışı şablonları**: Yaygın görevler ve etkileşimler için standartlaştırılmış diziler
- **Az örnekli örnekler**: Model talimatları için örnek tabanlı şablonlar
- **Ana makinenin seçtiği talimatlar**: Ana makinenin model bağlamına ekleyebileceği şablonlar; sunucunun ana makinenin sistem talimatlarını geçersiz kılma yolu değildir
- **Dinamik şablonlar**: Belirli bağlamlara uyum sağlayan parametreli istemler

İstemler değişken ikamesini destekler ve şu yolla keşfedilebilir: `prompts/list` ve şu yolla alınabilir: `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Bu, örnek amaçlı şablon metnidir; MCP tel mesajı ya da zorunlu bir
araya ekleme sözdizimi değildir. Bağımsız değişken ikamesini sunucu uygular; kullanıcı
genellikle ana makine aracılığıyla bir istem seçer.

#### Araçlar

**Araçlar** bir modelin kullanmayı önerebileceği yürütülebilir işlevlerdir. Ana makine politika ve onay denetimlerini uygular, ardından MCP istemcisi çağrıyı sunucuya gönderir. Araçlar, MCP ekosisteminin “fiillerini” temsil eder:

- **Yürütülebilir işlevler**: Modellerin belirli parametrelerle çağırabileceği ayrı işlemler
- **Harici sistem entegrasyonu**: API çağrıları, veritabanı sorguları, dosya işlemleri, hesaplamalar
- **Benzersiz kimlik**: Her aracın ayrı bir adı, açıklaması ve parametre şeması vardır
- **Yapılandırılmış G/Ç**: Araçlar doğrulanmış parametreleri kabul eder ve yapılandırılmış, türü belirli yanıtlar döndürür
- **Eylem yetenekleri**: Modellerin gerçek dünyada eylemler gerçekleştirmesini ve canlı verileri almasını sağlar

Araçlar, parametre doğrulaması için JSON Schema ile tanımlanır ve şu yolla keşfedilir: `tools/list` ve şu yolla yürütülür: `tools/call`. Araçlar ayrıca **simgeler** içerebilir; bunlar daha iyi bir kullanıcı arayüzü sunumu için ek meta veriler sağlar.

**Araç açıklamaları**: Araçlar davranış açıklamalarını destekler ((ör. `readOnlyHint`, `destructiveHint`) ); bunlar amaçlanan davranışı tanımlar. Bunlar güvenilmeyen ipuçlarıdır; izin vermez ve güvenli olduğunun kanıtı değildir.

Bu kavramsal araç tanımı protokol verisidir, SDK kayıt çağrısı değildir:

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

Sunucu, bağımsız değişkenleri doğrular ve atlanan bağımsız değişkenler için varsayılan değerleri kendi
uygulamasında belirler; bir JSON Schema `default` açıklama eklemesi değerleri doldurmaz.
MCP araçlarını bir model sağlayıcısına uyarlarken, eksiksiz
`inputSchema`şemayı koruyun; buna `$defs`başvurular ve bileşim anahtar sözcükleri de dahildir. Şemayı yalnızca
ve `properties` öğelerinden yeniden `required`oluşturmayın. Sağlayıcı bir şema özelliğini
desteklemiyorsa, kısıtlamaları sessizce kaldırmak yerine bu sınırlamayı bildirin.
Ana makine de doğrulama yapsa bile sunucu tarafındaki doğrulamayı koruyun.
Son bölümdeki [araç şeması kurallarına](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## İstemci temel öğeleri

Model Context Protocol'de ((MCP)), **istemciler** sunucuların ana makine uygulamasından ek yetenekler isteyebilmesini sağlayan temel öğeler sunabilir. İstemci tarafındaki bu temel öğeler, yapay zekâ modeli yeteneklerine ve kullanıcı etkileşimlerine erişebilen, daha zengin ve etkileşimli sunucu uygulamalarına olanak tanır.

### Sampling

> **MCP'de kullanımdan kaldırılmıştır `2026-07-28`:** Sampling,
> uyumluluk amacıyla kullanılabilir durumda kalır; ancak yeni uygulamalar doğrudan bir LLM sağlayıcısının API'siyle bütünleşmelidir.
> 28 Temmuz 2027'de veya sonrasında yayımlanan ilk belirtim revizyonunda kaldırılmaya uygun hâle gelir. Şuraya bakın:
> MCP'deki Yenilikler: 2026-07-28 Belirtimi
> [.](./mcp-2026-07-28.md).

**Sampling** sunucuların istemcinin yapay zekâ uygulamasından dil modeli tamamlama sonuçları istemesine olanak tanır. Bu temel öğe, sunucuların kendi model bağımlılıklarını eklemeden LLM yeteneklerine erişmesini sağlar:

- **Modelden bağımsız erişim**: Sunucular, LLM SDK'ları eklemeden veya modele erişimi yönetmeden tamamlama sonuçları isteyebilir
- **İstek kapsamlı yapay zekâ**: Sunucu, ana makinenin politikasına tabi olarak desteklenen bir istemci isteğini işlerken tamamlama sonucu isteyebilir
- **Özyinelemeli LLM etkileşimleri**: Sunucuların işleme için yapay zekâ desteğine ihtiyaç duyduğu karmaşık senaryoları destekler
- **Dinamik içerik üretimi**: Sunucuların ana makinenin modelini kullanarak bağlamsal yanıtlar oluşturmasına olanak tanır
- **Araç çağrısı desteği**: Sunucular şunları içerebilir: `tools` ve `toolChoice` Sampling sırasında istemcinin modelinin araç çağırmasını sağlayan parametreler

Bu revizyonda uyumluluk amaçlı Sampling, `sampling/createMessage` bir
mesajın içine gömülür `InputRequiredResult`; bağımsız bir sunucudan istemciye RPC değildir.

### Roots

> **MCP'de kullanımdan kaldırılmıştır `2026-07-28`:** Roots,
> uyumluluk amacıyla kullanılabilir durumda kalır; ancak yeni uygulamalar dizinleri veya dosyaları şu yolla iletmelidir:
> araç parametreleri, kaynak URI'leri veya sunucu yapılandırması. Kökler,
> 28 Temmuz 2027'de veya sonrasında yayımlanan ilk belirtim revizyonunda kaldırılabilir. Bkz.
> MCP'de Neler Değişti: 2026-07-28 Belirtimi
> [MCP'de Neler Değişti: 2026-07-28 Belirtimi](./mcp-2026-07-28.md).

**Kökler** istemcilerin dosya sistemiyle ilgili tanımlama yapması için standart bir yol sağlar;
sunucularla ilgili konumlar:

- **Dosya Sistemi İpuçları**: İstekle ilgili dizinleri ve dosyaları tanımlar
- **Yetkilendirmeden Ayrı**: Erişim izni vermez ve güvenlik sınırı uygulamaz
- **İstek Başına Yetenek**: İstemciler, istek meta verilerinde Kökler desteğini bildirir
- **URI Tabanlı Tanımlama**: Kökler, erişilebilir dizinleri ve dosyaları tanımlamak için `file://` URI'leri kullanır

MCP'de `2026-07-28`bir sunucu, desteklenen bir istemci isteği işlenirken `roots/list` üzerinden Kökler
`InputRequiredResult` ister. İstemci, ilk isteği yeniden denediğinde kökleri döndürür.
İstemci, ilk isteği yeniden denediğinde kökleri döndürür.

### Bilgi İsteme

**Bilgi isteme** sunucuların istemci arayüzü üzerinden kullanıcılardan ek bilgi veya onay istemesini sağlar:

- **Kullanıcı Girdisi İstekleri**: Sunucular, araç yürütme için gerektiğinde ek bilgi isteyebilir
- **Onay İletişim Kutuları**: Hassas veya önemli işlemler için kullanıcı onayı ister
- **Etkileşimli İş Akışları**: Sunucuların adım adım kullanıcı etkileşimleri oluşturmasını sağlar
- **Dinamik Parametre Toplama**: Araç yürütme sırasında eksik veya isteğe bağlı parametreleri toplar

Bilgi isteme, istemci arayüzü üzerinden kullanıcı girdisi toplamak için `elicitation/create` yöntemini, bir
`InputRequiredResult` içinde kullanır.
Ana makine, ilgili bilgi isteme yeteneğini bildirmelidir. İsteği reddedebilir
veya iptal edebilir; sunucu yeniden deneneceğini varsaymamalıdır. Form tabanlı bilgi isteme
parolaları, belirteçleri veya diğer hassas kimlik bilgilerini toplamamalıdır.

**URL Modunda Bilgi İsteme**: Sunucular, bant dışı bir web etkileşimi isteyebilir.
Ana makine, hedefi kullanıcının incelemesine sunar; bu etkileşimin tamamlanması
tek başına ilgisiz bir araç eylemini gerçekleştirme yetkisi vermez. Bu
revizyonda istemci, sonucu ilk isteği yeniden deneyerek öğrenir;
üzerinden değil `notifications/elicitation/complete`.

### Günlük Kaydı

> **MCP'de Kullanımdan Kaldırıldı `2026-07-28`:** Günlük kaydı, geriye dönük uyumluluk için
> kullanılabilir durumda kalır; ancak yeni uygulamalarda yapılandırılmış gözlemlenebilirlik için `stderr` stdio ile ve
> yeni uygulamalarda OpenTelemetry kullanılmalıdır. Günlük kaydı, 28 Temmuz 2027'de veya sonrasında yayımlanan ilk belirtim revizyonunda kaldırılabilir. Bkz.
> MCP'de Neler Değişti: 2026-07-28 Belirtimi
> [MCP'de Neler Değişti: 2026-07-28 Belirtimi](./mcp-2026-07-28.md).

**Günlük kaydı** sunucuların hata ayıklama, izleme ve operasyonel görünürlük için istemcilere yapılandırılmış günlük iletileri göndermesini sağlar:

- **Hata Ayıklama Desteği**: Sunucuların sorun gidermeye yönelik ayrıntılı yürütme günlükleri sunmasını sağlar
- **Operasyonel İzleme**: Durum güncellemelerini ve performans ölçümlerini istemcilere gönderir
- **Hata Bildirimi**: Ayrıntılı hata bağlamı ve tanılama bilgileri sağlar
- **Denetim İzleri**: Sunucu işlemlerinin ve kararlarının kapsamlı günlüklerini oluşturur

Geriye dönük uyumlu günlük kaydı, `io.modelcontextprotocol/logLevel` içindeki
kaynak istekte yer alan `_meta`gerektirir; bu yoksa sunucu
`notifications/message`. `logging/setLevel` kaldırıldı. Tanılama
günlüklerini, protokol iletileri için ayrılmış bir stdio sunucusunun stdout'una asla yazmayın.

## MCP'de bilgi akışı

Model Context Protocol (MCP) ana makineler, istemciler, sunucular ve modeller arasında yapılandırılmış bir bilgi akışı tanımlar. Bu akışı anlamak, kullanıcı isteklerinin nasıl işlendiğini ve harici araçlarla verilerin model yanıtlarına nasıl entegre edildiğini açıklığa kavuşturur.

- **Ana Makine İstemci Oluşturur**
  Ana makine, standart iki aktarım yöntemi olan stdio veya Streamable HTTP kullanarak bir sunucu için protokol istemcisi oluşturur. Özel aktarımlar açık bir anlaşma gerektirir; WebSocket standart bir MCP aktarımı değildir.

- **Sürüm ve Yetenek Keşfi**
  İstemci, sunucunun desteklediği sürüm ve yetenekleri öğrenmek için `server/discover` çağrısını yapabilir. Her istek, sürümünü ve istemci yeteneklerini `_meta`içinde taşır; hiçbir başlatma el sıkışması oturum oluşturmaz.

- **Kullanıcı İsteği**  
  Kullanıcı ana makineyle etkileşime girer ((ör. bir istem veya komut girer)). Ana makine model konuşmasını koordine eder; MCP istemcisi ana makinenin yerini almaz veya onun adına modeli çağırmaz.

- **Kaynak veya Araç Kullanımı**  
  - İstemci, sunucudan ek bağlam veya kaynak isteyebilir ((dosyalar, veritabanı girdileri veya bilgi bankası makaleleri gibi)) ve böylece modelin anlayışını zenginleştirebilir.
  - Model bir araç önerirse ((ör. veri getirmek veya hesaplama yapmak için)), istemci sunucuya adı ve bağımsız değişkenleri göndermeden önce ana makine izinleri ve gerekli onayı denetler.

- **Sunucu Yürütmesi**  
  Sunucu, kaynak veya araç isteğini alır, gerekli işlemleri yürütür ((ör. bir işlevi çalıştırır, veritabanını sorgular veya dosya getirir))ve sonuçları yapılandırılmış bir biçimde istemciye döndürür.

- **Yanıt Oluşturma**  
  İstemci protokol sonucunu ana makineye döndürür. Ana makine, sunucu içeriğini güvenilmeyen veri olarak ele alır ve model etkileşimine neleri dahil edeceğine karar verir.

- **Sonucun Sunulması**  
  Ana makine, modelin yanıtını ve ilgili araç veya kaynak sonuçlarını kullanıcıya sunar. MCP, model sağlayıcısının API'sini veya ana makinenin kullanıcı arayüzünü standartlaştırmaz.

Bu akış, modelleri harici araçlara ve veri kaynaklarına sorunsuzca bağlayarak MCP'nin gelişmiş, etkileşimli ve bağlama duyarlı yapay zekâ uygulamalarını desteklemesini sağlar.

## Protokol mimarisi ve katmanları

MCP, eksiksiz bir iletişim çerçevesi sağlamak üzere birlikte çalışan iki farklı mimari katmandan oluşur:

### Veri katmanı

Veri **Katmanı** temel MCP protokolünü, temel olarak **JSON-RPC 2.0'ı** kullanarak uygular. Bu katman, ileti yapısını, anlamlarını ve etkileşim kalıplarını tanımlar:

#### Temel bileşenler

- **JSON-RPC 2.0 Protokolü**: Tüm iletişimlerde yöntem çağrıları, yanıtlar ve bildirimler için standart JSON-RPC 2.0 ileti biçimi kullanılır
- **Sürümleme ve Keşif**: Protokol sürümünü ve istemci yeteneklerini istek başına bildirir; sunucu desteğini `server/discover` gösterir
- **Sunucu Temel Öğeleri**: Sunucuların araçlar, kaynaklar ve istemler aracılığıyla temel işlevler sunmasını sağlar
- **İstemci Girdisi**: Kullanıcıdan bilgi isteme için MRTR'yi kullanır (ek girdi isteme); Örnekleme ve Kökler, kullanımdan kaldırılmış geriye dönük uyumluluk özellikleri olarak kalır
- **Bildirimler**: İsteğe bağlı değişiklik aboneliklerini istekle ilgili ilerleme bildirimlerinden ayırır

#### Temel özellikler

- **Protokol Sürümü Uzlaşması**: Tarih tabanlı sürümleme kullanır (YYYY-MM-DD) uyumluluğu sağlamak için
- **Yetenek Keşfi**: İstemciler sunucu yeteneklerini keşfedebilir ve her istekte kendi yeteneklerini bildirebilir
- **Açık Uygulama Durumu**: Durum, gizli protokol oturumlarıyla değil, sunucunun oluşturduğu sepet tanıtıcısı gibi sıradan bağımsız değişkenlerle adreslenir; tanıtıcı hiçbir zaman yetkilendirmenin yerini almaz

### Aktarım katmanı

Aktarım **Katmanı** MCP katılımcıları arasındaki iletişim kanallarını, ileti çerçevelemesini ve kimlik doğrulamayı yönetir:

#### Desteklenen aktarım mekanizmaları

1. **STDIO Aktarımı**:
   - Doğrudan süreç iletişimi için standart girdide satır sonlarıyla ayrılmış JSON-RPC kullanır/ve standart çıktıda
   - HTTP dinleyicisi olmadan aynı makinedeki yerel süreçler için uygundur
   - Yerel MCP sunucusu uygulamalarında yaygın olarak kullanılır

2. **Streamable HTTP Aktarımı**:
   - İstemciden sunucuya iletiler için HTTP POST kullanır  
   - JSON veya istek kapsamlı Sunucu Tarafından Gönderilen Olaylar (SSE) yanıtı döndürür; HTTP üzerinden bir olay akışı. HTTP istemcileri her ikisini de desteklemelidir
   - Ağlar üzerinden uzak sunucu iletişimini sağlar
   - Korumalı uzak sunucular için MCP'nin OAuth yetkilendirme belirtimini kullanır
   - Bağımsız bir GET olay akışı yoktur; isteğe bağlı değişiklikler bir POST `subscriptions/listen` yanıt akışını kullanır

#### Aktarım soyutlaması

Aktarım katmanı, iletişim ayrıntılarını veri katmanından soyutlayarak tüm aktarım mekanizmalarında aynı JSON-RPC 2.0 ileti biçiminin kullanılmasını sağlar. Bu soyutlama, uygulamaların yerel ve uzak sunucular arasında sorunsuzca geçiş yapmasına olanak tanır.

### Güvenlik konuları

MCP uygulamaları, tüm protokol işlemlerinde güvenli ve emniyetli etkileşimler sağlamak için birkaç kritik güvenlik ilkesine uymalıdır:

- **Kullanıcı Onayı ve Denetimi**: Herhangi bir veriye erişilmeden veya işlem yapılmadan önce kullanıcılar açıkça onay vermelidir. Hangi verilerin paylaşıldığı ve hangi eylemlere izin verildiği üzerinde net denetimleri olmalı; etkinlikleri inceleyip onaylamaları için sezgisel kullanıcı arayüzleri sunulmalıdır.

- **Veri Gizliliği**: Kullanıcı verileri yalnızca açık onayla paylaşılmalı ve uygun erişim denetimleriyle korunmalıdır. MCP uygulamaları, yetkisiz veri aktarımına karşı önlem almalı ve tüm etkileşimler boyunca gizliliğin korunmasını sağlamalıdır.

- **Araç Güvenliği**: Kullanılabilir araçları ve bunların çağrılarını görünür kılın, kullanıcıların bunları reddedebilmesini sağlayın ve hassas ya da önemli işlemler için onay alın. MCP, her çağrı için ayrı bir onay iletişim kutusu açılmasını zorunlu kılmaz. Ana makine çağrıyı onaylamış olsa bile sunucu tarafında yetkilendirme gerekir.

Bunlar, yalnızca
MCP kullanmanın sağladığı garantiler değil, uygulama sorumluluklarıdır. HTTP için `Origin`doğrulayın, yerel geliştirme dinleyicilerini
loopback'e bağlayın ve korumalı isteklerin kimliğini doğrulayın. Bkz.
[aktarım güvenliği gereksinimleri](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Kod örnekleri: temel bileşenler

Bu eksiksiz stdio sunucuları bir `add` aracı sunar. Aritmetik örneği
deterministik tutar: hava durumu API'si, kimlik bilgileri veya model sağlayıcısı hesabı gerekmez.
Her SDK çerçevelemeyi, keşfi, istek başına meta verileri ve sonuç zarflarını yönetir.
MCP için yapılandırılmış bir istemci kullanın; `2026-07-28`yalnızca `initialize`- istemcisi kullanmayın.
Bunlar, kavramsal alıştırmanın ön koşulları değil, başvuru uygulamalarıdır.
Yönlendirmeli bir kurulum için bunun yerine
[ilk sunucu dersini](../03-GettingStarted/01-first-server/README.md) çalıştırın;
bu ders ortamı ve test iş akışını sağlar.

### .NET: öznitelikler ve bağımlılık ekleme

.NET SDK 10 ile bir konsol projesi oluşturun ve sabitlenmiş paketleri ekleyin:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Şunu `Program.cs` ile değiştirin:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

Şununla derleyin: `dotnet build`MCP istemcinizi `dotnet` öğesini
derlenmiş `ConceptsServer.dll` yolunu bağımsız değişken olarak kullanarak başlatacak şekilde yapılandırın. Derlenmiş DLL'yi
yerine kullanın; `dotnet run` böylece derleme çıktısı stdout'u bozamaz.
Öznitelikler aracı tanımlar; .NET genel ana bilgisayarı aracı kaydeder ve
sunucu sürecinin kapatılmasını yönetir. Bu .NET barındırma soyutlaması,
dersin önceki bölümlerinde açıklanan yapay zekâ ana makinesi değildir.
Açık protokol sürümü eski başlatmayı reddeder.

Kaynaklar: [C# SDK v2.4.0 hızlı başlangıç kılavuzu](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
ve [protokol sürümü seçeneği](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: modern sunucu özellikleri

Java SDK'sı modern protokolü şu parçalara ayırır:
`io.modelcontextprotocol.modern`. Bir araç özelliği hem listeleme işlemi
hem de ada göre arama sağlar; aktarım, başlatma el sıkışması olmadan
protokolü sunar.

JDK 25 ve Maven ile boş bir proje dizini oluşturun ve bu dosyayı içine
`pom.xml` yerleştirin:

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

Proje içinde `src/main/java` dizinlerini oluşturun, ardından bunu şu adla kaydedin:
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

Sınıfı derleyin ve çalışma zamanı bağımlılıklarını kopyalayın:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

İstemcinizi `java` bağımsız değişkenleriyle `-cp`,
`target/classes;target/dependency/*`ve `AddServer`kullanarak başlatacak şekilde yapılandırın; proje
dizinini çalışma dizini olarak kullanın. Linux ve macOS'ta sınıf yolu ayırıcı olarak `:` yerine
`;` kullanın. Özellik, işleyici çalışmadan önce bağımsız değişkenleri doğrular.
stdin kapanana kadar `start().block()` ile süreci çalışır durumda tutun.

Çerçeve tabanlı bir Java projesi ve derleme yönergeleri için
[ilk sunucu Java çözümünü](../03-GettingStarted/01-first-server/solution/java/README.md).
kullanın. Kaynaklar: [modern stdio sunucu fikstürü](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
ve [doğrulanmış araç özelliği](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: tür ipuçları ve dekoratörler

Python 3.13.17 ve resmi `mcp` paketi kullanın; ayrı olan
üçüncü taraf `fastmcp` paketini kullanmayın:

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Kurulum komutunu, `--python`desteği olan güncel bir pip sürümüyle çalıştırın veya
etkinleştirin `.venv` ve çalıştırın `python -m pip install "mcp==2.3.0"`.
Bunu şu adla kaydedin: `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

İstemcinizi sanal ortamın Python yorumlayıcısını başlatacak şekilde yapılandırın
mutlak `server.py` yoluyla. Tür ipuçları bağımsız değişken şemasını oluşturur;
dekoratör işlevi kaydeder. Bu sunucu modern istekleri destekler;
SDK eski istemcileri de desteklediğinden, bu dersi denetlerken istemcinizi açıkça
`2026-07-28` için yapılandırın.

Kaynak: [Python SDK v2.3.0 minimal sunucusu](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
ve [sunucu uygulaması](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: şemalar ve sunucu fabrikası

Node.js 26.14.0 kullanın. Boş bir dizinde modüler sunucu
paketini ve Zod'u yükleyin:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Bunu şu adla kaydedin: `server.mjs` (ES modüllerini etkinleştiren `.mjs` uzantı):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

İstemcinizi `node` mutlak `server.mjs` yoluyla başlatacak şekilde yapılandırın.
`registerTool` doğrulanmış bir şemayı uygulamasıyla ilişkilendirir.
`serveStdio` modern sunma davranışını seçer; bir sunucuyu doğrudan
`StdioServerTransport` bağlamak, bir sürüm
yapılandırılmış olsa bile bu SDK'daki eski yöntemdir. `legacy: "reject"` istenmeyen geri dönüşü önler.

Kaynaklar: [TypeScript SDK v2.4.0 kayıt örnekleri](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
ve [modern stdio giriş noktası](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Aynı işlemi farklı dillerde deneyin

Modern bir istemciyi zaten yapılandırdıysanız, şunu gönderin `server/discover`ardından `tools/list`ve çağırın `add`
ile `{"a": 2, "b": 3}`. Sonuç şunu temsil etmelidir `5`. SDK'lar bir
ilkel sonucu farklı biçimde sarabilir; bu nedenle inceleyin `content` ve varsa,
`structuredContent` her SDK'nın aynı metni döndürdüğünü varsaymak yerine.
Ayrıca sayısal olmayan bir bağımsız değişken gönderin ve başarılı bir toplam üretmek yerine başarısız olduğunu doğrulayın.
Keşif işleminin desteklenen sürümlerini ve gerçek istek
üst verilerini inceleyin: çalışan bir süreç tek başına hangi protokole hizmet ettiğini kanıtlamaz.

Dört satır içi sunucunun tümü stdio kullanır ve istemci girdisini bekler; bunlardan birini sıradan bir terminalde çalıştırmak
bir sohbet yanıtı yazdırmaz. stdout'u yalnızca MCP mesajları için kullanın, tanılama bilgileri için stderr'i kullanın. İstemci
sunucuyu başlatamıyorsa yürütülebilir dosyayı ve mutlak betik veya DLL yolunu, çalışma
dizinini ve yüklenmiş SDK sürümünü kontrol edin. Keşif başarısız olursa
istemcinin
şunu kullandığını kontrol edin `2026-07-28` daha eski başlatma el sıkışması yerine.
Çalışan bir sürecin yanıt verdiğini varsaymak yerine sunucunun stderr çıktısını inceleyin. Yönlendirmeli bir istemci için
şuraya bakın:
[istemci dersi](../03-GettingStarted/02-client/README.md).

## Güvenlik ve yetkilendirme

MCP, protokol genelinde güvenlik ve yetkilendirmeyi yönetmek için çeşitli yerleşik kavramlar ve mekanizmalar içerir:

1. **Araç İzni Denetimi**:  
  İstemciler, bir modelin her istek veya iş akışı için hangi araçları kullanabileceğini belirtebilir.
  Bu, modele yanlışlıkla bilgi açığa çıkma riskini azaltır ancak sunucu tarafında erişim
  denetimi sağlamaz. Sunucu, her istekte çağıranı bağımsız olarak yetkilendirmelidir.

2. **Kimlik Doğrulama**:  
  Korunan uzak sunucular MCP OAuth yetkilendirme belirtimini izler.
  Taşıyıcı belirteçleri hedeflenen kaynak için doğrulayın ve
  kimlik doğrulamayı (kimin çağrı yaptığı) yetkilendirmeden (ne yapabilecekleri).

3. **Doğrulama**:  
  Her araç beklenen türleri ve kısıtlamaları tanımlar; sunucu da yürütmeden önce
  bağımsız değişkenleri doğrulamalıdır. Tek başına şema doğrulaması enjeksiyonu önlemez:
  uygulamada parametreli veritabanı sorguları, güvenli alt süreç API'leri ve açık yol
  sınırları kullanın.

4. **Hız Sınırlama**:  
  Kötüye kullanımı önlemek ve sunucu kaynaklarının adil kullanımını sağlamak için MCP sunucuları
  araç çağrıları ve kaynak erişimi için hız sınırlaması uygulayabilir. Hız sınırları
  kullanıcı, kimlik bilgisi, işlem veya genel olarak uygulanabilir.

MCP, bu mekanizmaları bir araya getirerek dil modellerini harici araçlarla ve veri kaynaklarıyla bütünleştirmek için güvenli bir temel sağlar ve kullanıcılara ve geliştiricilere erişim ile kullanım üzerinde ayrıntılı denetim sunar.

## Protokol mesajları ve iletişim akışı

MCP iletişimi, ana bilgisayarlar, istemciler ve sunucular arasındaki açık ve güvenilir etkileşimleri kolaylaştırmak için yapılandırılmış **JSON-RPC 2.0** mesajlarını kullanır. Protokol, farklı işlem türleri için belirli mesaj kalıpları tanımlar:

### Temel mesaj türleri

#### İstek üst verileri ve keşif

- **İstek başına üst veriler**: Her `2026-07-28` istek kendi içinde tamamdır.
  İçindeki protokol sürümü ve istemci yetenekleri `_meta` gereklidir. İstemci
  kimliği (`clientInfo`) SHOULD düzeyinde bir gerekliliktir: Bu kurstaki örnekler bunu bir
  gelenek olarak gönderir ve içermeyen istekleri kabul eder. Üçü de kendiliğinden beyan edilen
  istemci iddialarıdır, kimlik doğrulama değildir; bir isteği bunlara dayanarak asla
  yetkilendirmeyin. Şuradaki `identity-is-optional` adımı
  [3.17 kablo dökümünde](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  bunu sınar.
- **`server/discover` İstek**: İstemcinin gerektiğinde desteklenen protokol sürümlerini, sunucu
  kimliğini, yeteneklerini ve uzantılarını alır.
- **Streamable HTTP üstbilgileri**: HTTP istekleri şunları içerir: `MCP-Protocol-Version` ve
  `Mcp-Method`; `tools/call`, `resources/read`, ayrıca şunu da içerir: `prompts/get` , bu da gövdedeki
  `Mcp-Name`veya kaynak `name` değeriyle eşleşir. Protokol üstbilgisi `uri`gövdenin sürüm üst verileriyle eşleşmelidir.
  üst bilgisi, gövdenin sürüm üst verileriyle eşleşmelidir.

El sıkışma ve protokol düzeyindeki oturum kimlikleri `initialize`/`notifications/initialized` önceki protokol revizyonlarına aittir ve MCP'nin parçası değildir
MCP'nin bir parçası değildir `2026-07-28`.

#### Keşif mesajları

- **`tools/list` İstek**: Sunucuda kullanılabilir araçları keşfeder
- **`resources/list` İstek**: Kullanılabilir kaynakları listeler (veri kaynakları)
- **`prompts/list` İstek**: Kullanılabilir istem şablonlarını alır

#### Yürütme mesajları

- **`tools/call` İstek**: Sağlanan parametrelerle belirli bir aracı yürütür
- **`resources/read` İstek**: Belirli bir kaynaktan içerik alır
- **`prompts/get` İstek**: İsteğe bağlı parametrelerle bir istem şablonunu getirir

#### İstemci tarafı girdi istekleri

- **`elicitation/create`**: Sunucu, istemci üzerinden kullanıcı girdisi ister
  istemci isteğini işlerken arayüz.
- **`sampling/createMessage`**: LLM tamamlama için kullanımdan kaldırılmış sunucu isteği.
- **`roots/list`**: İstemci dosya sistemi kökleri için kullanımdan kaldırılmış sunucu isteği.

altında `2026-07-28`, sunucudan istemciye girdi istekleri kalıcı bir oturuma dayanmak yerine çoklu gidiş-dönüş
`InputRequiredResult` kalıbını kullanır.

#### Bildirim mesajları

Değişiklik bildirimleri, desteklenen bir `subscriptions/listen` istek ve
ilgili açıkça izin veren filtre ile onay gerektirir. Bunlar her bağlı istemciye
yayınlanmaz:

- **`notifications/tools/list_changed`**: Sunucu, araç değişikliklerini istemciye bildirir
- **`notifications/resources/list_changed`**: Sunucu, kaynak değişikliklerini istemciye bildirir  
- **`notifications/prompts/list_changed`**: Sunucu, istem değişikliklerini istemciye bildirir

İstek kapsamlı ilerleme bildirimi `notifications/progress` istemciden bir ilerleme belirteci gerektirir ve
değişiklik aboneliği akışıyla değil, kaynak isteğiyle ilişkili kalır.
Önbelleğe alınabilir tamamlanmış keşif, listeleme ve kaynak okuma
sonuçları şunları gerektirir: `ttlMs` ve `cacheScope`; bildirilen
güncellik süresini kullanın ve özel önbellekleri yalnızca kullanıcıya göre değil, yetkilendirme bağlamına göre yalıtın. MRTR ara sonuçlarını veya
taşıyan yeniden denemelerin sonuçlarını önbelleğe almayın
`inputResponses` veya `requestState`. Bkz.
[abonelikler](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
ve [önbelleğe alma](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Mesaj yapısı

Tüm MCP mesajları şu öğeleri içeren JSON-RPC 2.0 biçimini izler:

- **İstek Mesajları**: Şunları içerir: `id` ve `method`; modern MCP istekleri ayrıca şunu da gerektirir: `params._meta`, temel JSON-RPC bunu `params` isteğe bağlı kılsa da
- **Yanıt Mesajları**: Şunları içerir: `id` ve bunlardan biri `result` veya `error`  
- **Bildirim Mesajları**: Şunları içerir: `method` ve isteğe bağlı `params` (yok `id` veya yanıt beklenir)

Başarılı sonuç nesneleri ayrıca bir `resultType`: `"complete"` nihai
sonucu için veya `"input_required"` MRTR ara sonucu için gerektirir. Eksik bir
`resultType` değerini `"complete"` yalnızca önceki bir protokol revizyonundaki sunucudan geldiğinde kabul edin; 2026-07-28 tarihli bir sunucu bunu göndermek ZORUNDADIR. İstemci, tanımadığı bir
değerini geçersiz saymak ZORUNDADIR. Protokol hataları
`resultType` kullanır; araç yürütme hatası bunun yerine tamamlanmış bir
JSON-RPC hatası `error`olabilir
içeren araç sonucu. Hiçbirini başarılı çıktı olarak değerlendirmeyin. `isError: true`olarak

Bu yapılandırılmış iletişim; gerçek zamanlı güncellemeler, araç zincirleme ve sağlam hata işleme gibi gelişmiş senaryoları destekleyen güvenilir, izlenebilir ve genişletilebilir etkileşimler sağlar.

### Tasks uzantısı

MCP'de `2026-07-28`, Tasks deneysel bir
temel özellik değil, resmî bir uzantıdır. Yeniden tasarlanmış bir `tasks/get`, `tasks/update`kullanır ve
`tasks/cancel` yaşam döngüsüne sahiptir; `tasks/list` kaldırılmıştır. Deneysel
`2025-11-25` Tasks API'si bu uzantıyla geriye dönük uyumlu değildir. Bkz.
[MCP'de Neler Değişti: 2026-07-28 Belirtimi](./mcp-2026-07-28.md).

**Tasks** ertelenmiş sonuç alma ve
durum takibi için kalıcı yürütme sarmalayıcıları sağlar:

- **Uzun Süreli İşlemler**: Maliyetli hesaplamaları, iş akışı otomasyonunu ve toplu işlemeyi izleyin
- **Ertelenmiş Sonuçlar**: Görev durumunu yoklayın ve işlemler tamamlandığında sonuçları alın
- **Durum Takibi**: Tanımlı yaşam döngüsü durumları aracılığıyla görev ilerlemesini izleyin
- **Çok Adımlı İşlemler**: Birden fazla etkileşime yayılan karmaşık iş akışlarını destekleyin

Tasks, hemen tamamlanamayan işlemler için eşzamansız yürütme kalıplarını etkinleştirmek üzere standart MCP isteklerini sarar.

## Önemli noktalar

- **Mimari**: MCP, ana bilgisayarların sunuculara birden çok istemci bağlantısını yönettiği istemci-sunucu mimarisini kullanır
- **Katılımcılar**: Ekosistemde ana bilgisayarlar (AI uygulamaları), istemciler (protokol bağlayıcıları)ve sunucular (yetenek sağlayıcıları)
- **Taşıma Mekanizmaları**: İletişim stdio'yu destekler (yerel) ve Streamable
  HTTP'yi (uzak); `2026-07-28` tek başına GET olay akışını kaldırır
- **Temel Yapı Taşları**: Sunucular araçları sunar (yürütülebilir işlevler), kaynakları (veri kaynakları)ve istemleri (şablonlar)
- **İstemci Yapı Taşları**: Elicitation kullanıcı girdisini destekler; Sampling ve
  Roots yalnızca kullanımdan kaldırılmış uyumluluk özellikleri olarak korunur
- **Uzantılar**: Resmî Tasks uzantısı kalıcı yürütme
  sarmalayıcılarıyla uzun süreli işlemleri sağlar
- **Protokol Temeli**: Tarihe dayalı sürümleme ile JSON-RPC 2.0 üzerine kuruludur
  (geçerli: `2026-07-28`)
- **Gerçek Zamanlı Yetenekler**: İsteğe bağlı değişiklik aboneliklerini ve istek kapsamlı ilerleme bildirimlerini destekler
- **Önce Güvenlik**: Açık kullanıcı onayı, veri gizliliğinin korunması ve güvenli taşıma temel gerekliliklerdir

## Alıştırma

Hiçbir şey yüklemeden pratik yapın:

1. Bir kullanıcı asistandan 2 ile 3'ü toplamasını ister. Bu senaryodaki ana bilgisayarı, istemciyi, sunucuyu,
   aracı, girdiyi ve sonucu belirleyin.
2. Önemli sonuçları olabilecek bir araç çağrısından önce ana bilgisayarın atması gereken bir adımı belirtin.
3. Alanınızda işe yarayacak bir araç tasarlayın. Adını, girdi parametrelerini,
   beklenen çıktıyı ve modelin aracı önerebileceği bir durumu yazın.

**Yanıtınızı kontrol edin:** Asistan uygulaması ana bilgisayardır, MCP bileşeni
istemcidir ve hesap makinesi programı sunucudur. Sunucunun `add` aracı
şunları alır: `2` ve `3` şunları döndürür: `5`. Ana bilgisayar, işlem hassas veya önemli sonuçlar doğurabilecek nitelikteyse eylemi göstermeli ve onay istemelidir
; sunucu yine de isteği yetkilendirmelidir. Kendi aracınızın yanıtı değişiklik gösterecektir.
Kendi aracınızın yanıtı değişiklik gösterecektir.

---

## Sırada ne var?

Şuraya geçin: [2026-07-28 revizyonu](./mcp-2026-07-28.md) anlamak için
mevcut istek modelini ve eski örnekleri ayırt etmeyi. Ardından bir
[ilk sunucu](../03-GettingStarted/01-first-server/README.md)oluşturun. Sonraki
[güvenlik dersi](../02-Security/README.md) giriş niteliğindeki uygulamalı
sırasını izler.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->