# Vaka Çalışması: Uzak MCP Sunucusuna Sahip Bir Aracı Kullanarak Sosyal Ağlarda Yayınlama

> **Sorumluluk Reddi:** Sosyal ağlarda yayınlama yapabilen çeşitli hizmetler ve açık kaynaklı projeler vardır; ayrıca bir ekip her ağın API'sini doğrudan entegre edebilir. Aşağıdaki senaryo, **yazma yetkisine sahip bir uzak MCP sunucusunun** nasıl tasarlanıp kullanılabileceğine ilişkin adım adım bir örnek olarak sunulmuştur. Publora, ücretsiz bir katmanı olan ticari bir hizmettir; burada açıklanan örüntüler, bir kullanıcının adına geri alınamaz işlemler gerçekleştiren tüm MCP sunucuları için geçerlidir.

## Genel Bakış

Bu ders [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Düzey:** Orta. **Süre:** Hesap kurulum süresi hariç 20–40 dakika.
Tamamlayın: [belgelendirme vakası](./docs-mcp/README.md) ve gözden geçirin:
[güvenlik](../02-Security/README.md). Bu, kâğıt üzerinde yapılan bir alıştırmadır;
Publora hesabı veya bir sosyal ağa erişim gerektirmez.

Bir *yazma yetkisine sahip* araç, verileri değiştirir veya harici bir işlem gerçekleştirir. Taslak,
sunucu tarafından uygulanan bir onay kapısıyla *aynı şey değildir. İdempotentlik,* aynı isteğin yinelenmesinin, belgelenmiş bir sözleşme kapsamında
istenen etkiyi yalnızca bir kez yaratması demektir.
OAuth, kullanıcının parola
paylaşmadan bir uygulamaya sınırlı erişim izni vermesinin bir yoludur. PKCE (Proof Key for Code Exchange (Kod Değişimi için Kanıt Anahtarı)) OAuth
yetkilendirme kodunun ele geçirilmesine karşı koruma sağlamaya yardımcı olur.

## Öğrenme Hedefleri

- Taslak ile sunucu tarafından uygulanan onay sınırını birbirinden ayırt etmek.
- Yayınlama isteğinin sonucu belirsiz olduğunda güvenli davranışı belirlemek.

Aşağıdaki ürün özellikleri, sağlayıcının
[baa17aa7 revizyonundaki README dosyasında](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
belirtilmiştir. Kaynak anlık görüntüsü ile barındırılan hizmet birbirinden farklıdır. Barındırılan hizmetin protokolü, yayınlama,
yeniden deneme ve test davranışları burada doğrulanmamıştır; ayrıca bu sürümlerin hiçbiri
burada MCP 2026-07-28 uygulaması olarak doğrulanmamıştır.

Bir aracı, her birinin kendi API'si ve
medya kuralları olan birkaç ağ için gönderi taslağı hazırlayabilir. Yayınlama aracı bir sonraki adımı gerçekleştirebilir, ancak yanlış bir çağrı
içeriği herkese açık hâle getirebilir. Bu vaka, söz konusu yazma işlemi için alınacak önlemlere odaklanır.

## Senaryo

Küçük bir geliştirici ilişkileri ekibi, gönderi taslaklarını bir aracının içinde hazırlar ((Claude, VS Code, Cursor — istemcinin önemi yoktur)). Ekip, aracının şunları yapmasını ister:

- ekibin hangi sosyal hesapları bağladığını görmesini,
- bir gönderi taslağı hazırlayıp insanın onaylaması için taslak olarak tutmasını,
- bir görsel eklemesini,
- seçilen bir zamanda gönderiyi birkaç ağa zamanlamasını
- ve daha sonra performansını raporlamasını.

Önemlisi, ekip denemeler yaparken aracının yanlışlıkla *yayınlama* yapamamasını ister.

## Kullanılan Araçlar

- [Publora MCP Server](https://github.com/publora/mcp-server) — sağlayıcı
  yayınlama, zamanlama, medya ve hesap araçları sunan, barındırılan bir Streamable HTTP hizmetini
  belgeliyor. Güncel README dosyasında, LinkedIn analizlerinin
  barındırılan MCP üzerinden değil, REST API'si aracılığıyla **sunulduğu** belirtiliyor. Kayıt defteri listeleri ve
  araç adları, protokol uyumluluğunun veya yetkilendirme güvenliğinin kanıtı değildir.

## Kavramsal İş Akışı

Aşağıdaki sıra, doğrulanmış barındırılan bir yürütmeyi değil, amaçlanan bir iş akışını
açıklar. Herhangi bir işleme güvenmeden önce geçerli araç şemalarını ve izinleri
kontrol edin. Bu ders için hesap bağlamayın veya gönderi yayınlamayın.

1. **Sunucuyu bağlayın.** Sağlayıcı, desteklenen OAuth istemcileri için tarayıcı üzerinden oturum açmayı,
   diğer ortamlar içinse API anahtarlarını belgeliyor. Başsız yürütme, OAuth'un desteklenmediği
   anlamına kendiliğinden gelmez. İstemcinin ve
   sunucunun gerçek yeteneklerini doğrulayın; kimlik bilgilerini kaydedilen yapılandırmalardan uzak tutun.
2. **Bağlantıları listeleyin.** Araç `list_connections` çağrısını yapar ve bağlı hesapları tanımlayıcılarıyla birlikte alır.
3. **Taslak hazırlayın.** Araç `create_post` *zamanlanmış bir saat* belirtmeden çağrılır. Gönderi taslak olarak kaydedilir; hiçbir şey yayınlanmaz.
4. **Medya ekleyin.** Herkese açık görsel URL'leri aynı çağrıda iletilir; sunucu bunları indirip doğrular.
5. **Zamanlayın.** Bir insan onayladıktan sonra, `update_post` durumu ISO 8601 biçiminde bir saatle zamanlandı olarak ayarlar.
6. **Ölçün.** Ağınız için kullanılabilir istatistik araçlarını keşfedin.
   Sağlayıcı, `post_stats` desteklenen Mastodon ve Bluesky hesapları için
   araçlarını belgeliyor; LinkedIn analizleri için eski
   MCP aracının barındırılan hizmette hâlâ mevcut olduğunu varsaymak yerine `linkedin_post_stats` REST API belgelerini kullanın.

## Örnek İstem

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Mermaid Akış Şeması

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Teknik Uygulama

Aşağıdaki dersler, yazma yetkisine sahip bir
entegrasyonda değerlendirilmesi gereken tasarım gereksinimleridir; yürütülmemiş sağlayıcı davranışının doğrulandığına dair iddialar değildir.

### Açık keşif, kimliği doğrulanmış yürütme

Bir uygulama, araç şemalarını herkese açık hâle getirirken yürütme için yetkilendirme
isteyebilir veya her ikisini de korumaya alabilir. Publora'nın
anonim `tools/list`erişime izin verdiğini varsaymayın: yayımlanan kaynak anlık görüntüsü,
MCP isteklerini işlemeden önce bir API anahtarını kontrol ediyor
([kaynak](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Güncel protokolü temel alan bir uygulama için istek başına meta verileri kullanın ve
`server/discover`, bir el sıkışması değil `initialize` . OAuth korumalı işlemlerde
güncel belirtimin `401` meydan okuma, korumalı kaynak meta verileri
ve yetkilendirme sunucusu keşfi gerekliliklerini izleyin. Açık keşif bir dağıtım
tercihidir; araç çağırma izni değildir.

### Kayıt: dinamik istemci kaydı ve onun yerini alan yöntem

Sağlayıcı, tarayıcı üzerinden OAuth ile oturum açmayı belgeliyor; ancak barındırılan meta veriler, PKCE,
yenileme belirteci davranışı ve kayıt mekanizmaları burada doğrulanmamıştır.
Bir kayıt akışı seçmeden önce gerçek korumalı kaynak meta verilerini ve ilgili
yetkilendirme sunucusunu inceleyin.

Dinamik istemci kaydı ((DCR)) bir istemcinin bir yetkilendirme
sunucusuna kaydolmasını sağlar. MCP 2026-07-28'de bunu kullanımdan kaldırılmış bir uyumluluk davranışı olarak değerlendirin.
Önerilen alternatif, İstemci Kimliği Meta Veri Belgesi'dir ((CIMD)): istemci
meta verilerini, kendi `client_id`adresini belirten HTTPS URL'sinde barındırır. Ön kayıt da desteklenir.
İstemciler, yetkilendirme yanıtındaki veren bilgisini doğrular, PKCE kullanır
ve hedeflenen kaynak için belirteç ister. CIMD desteği olduğunu varsaymadan önce
gerçek sunucuyu kontrol edin.

### Araç açıklamaları süs değildir

Uygulamanızda araçlara anlamlı başlıklar ve uygun ipuçları verin:
`readOnlyHint`, `destructiveHint`, `idempotentHint`ve `openWorldHint`.

İstemciler, onay seçeneklerini sunarken bu ipuçlarından yararlanabilir. Bunlar
yetkilendirme veya onay uygulaması değil, güvenilmeyen ipuçlarıdır; sunucu kendi kurallarını
uygulamalıdır. Evrensel bir politika olduğunu varsaymak yerine her bağlayıcı dizininin güncel inceleme
gerekliliklerini kontrol edin.

### Tanımlayıcıların tahmin edilememesini sağlayın

Platform tanımlayıcılarını tahmin etmek yerine `list_connections` kopyalayın.
Sunucunuzda, gönderiyi değiştirmeden
veya yayınlamadan önce bu tanımlayıcıları ve sahipliklerini doğrulayın. Sağlayıcı tarafındaki ret davranışı burada doğrulanmamıştır.

Tahmin edilen bir değere göre işlem yapmak yerine bilinmeyen veya yetkisiz tanımlayıcıları reddedin.

### Yayınlamadan önce, uygulanabilir bir mesajla başarısız olun

Bazı ağlar medya gerektirir. Zamanlamadan önce platforma özgü gereklilikleri
doğrulayın ve eksik gerekliliği belirten bir hata döndürün.

Örneğin, "Instagram medya gerektiriyor — bir görsel veya video ekleyin" ifadesi
genel bir `400` hata mesajından daha açıklayıcıdır.

### Yeniden denemeleri güvenli hâle getirin

Bunların `create_post` veya `update_post` bir idempotency anahtarını kabul ettiğini ya da uyguladığını
varsaymayın: barındırılan hizmetteki davranışları doğrulanmamıştır. Güncel
şemaları keşfedin ve sağlayıcının yeniden deneme sözleşmesini okuyun. Zaman aşımı, yayınlama
sonucunu belirsiz bırakırsa, yeniden denemeden önce mevcut gönderiyi inceleyin;
ikinci bir gönderi oluşturmayın.

Kontrol ettiğiniz bir sunucu için idempotency anahtarı kabul edin, anahtarı çağırana ve
isteğe bağlayın, çakışan yeniden kullanımları reddedin ve aynı isteklerin
yeniden denenmesinde kaydedilmiş sonucu döndürün. Bu güvenceye dayanmadan önce, eklenmiş bir yayınlama
sağlayıcısıyla yinelenen ve eşzamanlı istekleri test edin.

### Hiçbir şey yayınlamadan test etmenin bir yolunu sağlayın

Yazma yollarını test ederken sağlayıcı tarafından belgelenmiş bir sanal ortam veya eklenmiş bir yayınlayıcı
kullanın. Uydurma bir hedef dizesi güvenlik sınırı değildir; yayınlamayı
önlediğini varsaymayın.

Kontrol ettiğiniz bir sunucuda test kimlik bilgilerini ve hedeflerini
üretim ortamından ayırın, onay ve yinelenen istek işlemlerini test edin ve
yayınlayıcının gerçek hesap için hiçbir istek almadığını doğrulayın. Belgelenmemiş bir etkisiz işlemin olup olmadığını
keşfetmek için değişiklik yapan deneme çağrıları yapmayın.

## Alıştırma ve Kontrol

Yukarıdaki senaryoyu kullanarak üç adımlı bir öneri yazın: taslağı ve
hedefi bir insana gösterin, onayı kaydedin, ardından onaylanan içeriği zamanlayın.
Şimdi zamanlama çağrısının zaman aşımına uğradığını varsayın. İkinci bir yazma isteğini düşünmeden göndermeyin:
önce mevcut gönderiyi ve sağlayıcının yeniden deneme sözleşmesini inceleyin. Bir istem
tek başına onayı uygulamaz; bunu bir politika katmanı veya ayrı kimlik bilgileri
uygulamalıdır.

Salt okunur bir keşif isteği başarısız olursa sağlayıcının kimlik doğrulama ve
protokol belgelerini kontrol edin. Gerçek bir hesapta yayınlama yaparak izinleri
sınamayın. Belgelenmiş bir sanal ortam yoksa bu alıştırmayı kâğıt üzerinde yapın.

## Özet

- Yayınlama adımı, tarayıcıdan içeriğin yazıldığı aynı konuşmaya taşındı ve önce taslak hazırlama alışkanlığı, bir insanın sürece dâhil olmasını sağlıyor. Bunun ne olduğunu doğru tanımlayın: taslak, bir sınır değil, bir uzlaşımdır. Aynı kimlik bilgisiyle zamanlama veya yayınlama yapılabilir; dolayısıyla gerçek bir onay kapısına ihtiyaç duyan herkes bunu araç arayüzünün dışında uygulamalıdır — ayrı kimlik bilgileriyle ya da sunucunun önündeki bir politika katmanıyla.
- Medya gereklilikleri, konu dizileri ve yanıt kontrolleri gibi ağlar arasındaki farklılıklar, ağa bağlanan her araçta değil, sunucuda bir kez ele alınır.
- Sağlayıcı birden fazla istemci entegrasyonunu belgeliyor. Belirli bir
  entegrasyonun güncel protokolle keşfi veya CIMD'yi destekleyip desteklemediği
  ayrıca kontrol edilmelidir; ikisi de burada doğrulanmamıştır.

## Kaynaklar

- [Publora MCP Server (kaynağı)](https://github.com/publora/mcp-server)
- [Publora API ve MCP belgeleri](https://docs.publora.com)
- [MCP Registry kaydı: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [MCP belirtimi — Yetkilendirme](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP belirtimi — Araçlar ve açıklamalar](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Sırada Ne Var?

- Önceki isteğe bağlı vaka: [API Management](./apimsample.md)
- Geri dön: [Vaka çalışmaları genel görünümü](./README.md)
- Vakaların ardından: [İleri konular](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->