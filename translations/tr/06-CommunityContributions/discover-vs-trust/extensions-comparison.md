# Skills, Server Cards ve Events'i karşılaştırma

> Bu ders şu hedefe yöneliktir: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards ve Events resmi MCP uzantılarıdır. Üçü de
şu anda **Beta**: "Gerçek kullanım memnuniyetle karşılanır. Geriye dönük uyumsuz değişiklikler belgelenir." Her biri
başka bir şeyle karıştırılmaya açıktır ve bunların hiçbiri herhangi bir şeyi yapma izni vermez.
Bu sayfa, her birinin neyi standartlaştırdığını, akışının nasıl
işlediğini ve neyi kanıtlamadığını açıklar.

Bir otel düşünün. Skill, resepsiyon görevlisinin size verdiği,
veren resepsiyonun damgasını taşıyan basılı bir prosedürdür. Server Card,
dışarıdaki tabeladır. Event ise bir paket geldiğinde odanızı arayan resepsiyon görevlisidir. Paketi almaya gitmeden önce
prosedürü okur, tabelayı resepsiyondaki kişiyle karşılaştırır ve yine de aşağıya inip
inmemeye kendiniz karar verirsiniz.

Uzantılar varsayılan olarak devre dışıdır. Bir sunucu, uzantıyı
`server/discover`alanında duyurur; istemci ise yalnızca etkinleştirmeyi seçtikten ve bu
duyuruyu gördükten sonra kullanır. Bu laboratuvarın sabitlediği `mcp==2.3.0`Python SDK'sında yerleşik
olarak bu üçünden hiçbirine destek yoktur: kaynak kodunda yapılan aramada ne `skills/list`,
`skills/get`, `events/list`, `events/poll`ne de `server-card`bulunur. Bu nedenle
bu sayfanın çalıştırılabilen tek bölümü, laboratuvarın
elle gerçekleştirdiği Server Card seçeneğidir.

## Genel bakış

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Uzantı** | `io.modelcontextprotocol/skills` | MCP Server Card, medya türü `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Aşama** | Beta; hedef henüz belirtilmedi | Beta; hedef henüz belirtilmedi | Beta; hedef henüz belirtilmedi |
| **Uzantılara genel bakış sayfasında Beta etiketi şu tarihten beri yer alıyor:** | 2026-10-29 (spesifikasyon da `specification/beta/` aynı gün taşındı) | 2026-10-29 | 2026-11-20 (spesifikasyon 2026-11-19'da Beta aşamasında eklendi) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), Final. 2026-04-23'te açıldı, 2026-09-13'te birleştirildi. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), Final. 2026-01-21'de açıldı, 2026-10-06'da birleştirildi. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), Final. 2026-10-05'te açıldı, 2026-11-19'da birleştirildi. |
| **Standartlaştırdığı şey** | Agent Skills'in MCP üzerinden sunulması: `skills/list`, `skills/get`, isteğe bağlı `resources/directory/read`ve önbilgiyle birlikte dosya özetlerinin manifestini içeren bir skill kaydı. Dosyalar şu yöntemle okunur: `resources/read`. | Bağlanmadan önce tek bir sunucunun kimliğini ve bağlantı ayrıntılarını açıklayan JSON belgesi; şu adresteki bir AI Catalog üzerinden bulunur: `/.well-known/ai-catalog.json` | Upstream olaylara şu argümanlarla abone olma: `events/list`, ardından yoklama (`events/poll`), gönderim (`events/stream`)veya webhook (`events/subscribe`) yeniden sürdürülebilir bir imleçle teslimat |
| **Kim sunar** | Bağlı bir MCP sunucusu, MCP bağlantınız üzerinden | HTTP origin'inde sunucu operatörü. Bir katalog, başka alan adlarındaki kartlara yönlendirebilir. | E-posta veya olaylar gibi bir upstream sistemi köprüleyen bağlı bir MCP sunucusu |
| **Ne zaman okuduğunuz** | Sunucu `server/discover` uzantıyı duyurduktan sonra; ana bilgisayar skill listesini oluştururken veya model ya da kullanıcı bir skill seçtiğinde | Uzak bir HTTP sunucusuna bağlanmadan önce; örneğin bağlantıyı yapılandırmak için | Sunucu `server/discover` uzantıyı duyurduktan sonra, abone olurken ve her olay geldiğinde |
| **Neyi kanıtlamadığı** | Skill'in güvenli olduğunu veya sandığınız kişi tarafından yazıldığını kanıtlamaz. Özetler dosyanın kayıtla eşleştiğini kanıtlar; ancak ikisinin de güvenilir olduğunu kanıtlamaz. Skill adı, yazarlık ya da onay bilgisi taşımaz. | Yetkili hiçbir şeyi kanıtlamaz. İstemciler, kart içeriğini güvenlik veya erişim denetimi kararlarında yetkili kaynak olarak KULLANMAMALIDIR. Uzantı desteği kullanıcıya göre değişebilir. Kartta araç listesi bulunmaz. | Yükün doğru veya güvenli olduğunu kanıtlamaz. Yükler, araç sonuçları gibi güvenilir değildir. Bir olayın alınması, aracı hiçbir zaman eyleme geçme yetkisi vermez. |
| **Şununla aynı değildir** | Satıcıya özgü beceriler; örneğin [Microsoft Foundry ajanlarındaki beceriler (önizleme)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills); bunları ilgili ürün içinde yazıp sürümlersiniz. Ana bilgisayarlar, yerel dosya sistemi becerilerinin MCP üzerinden sunulan bir beceriyi taklit etmesine İZİN VERMEMELİDİR. Modeli yönlendirmek yerine sunucuda çalışan bir araç da değildir. | Bir kayıt defteri `server.json`, yayıncının MCP Registry'ye kimliği doğrulanmış bir ad alanı altında gönderdiği. `server/discover`, canlı olan ve bağlantı başına değişen. Çağırmanıza izin verilen araçların kullanıcıya özel kataloğu. | `notifications/tools/list_changed` ve diğer `list_changed` ailesi; yalnızca bir listenin değiştiğini bildirir, argüman, yük veya imleç taşımaz. `notifications/resources/updated`. İstemcinin kendi başlattığı bir işlemi izleyen Tasks değildir. |
| **Bu laboratuvardaki destek `mcp==2.3.0`** | Yok | Yok. Bu laboratuvar kartları kendi koduyla getirip doğrular. | Yok |
| **Bu laboratuvarda** | Burada karşılaştırılıyor, çalıştırılmıyor | Beta [seçeneği](README.md#elective-check-a-server-card-against-serverdiscover) | Burada karşılaştırılıyor, çalıştırılmıyor |

Kayıt defteri listesi, Server Card, `server/discover`ve `tools/list`
yan yana karşılaştırması için bkz.
[Bir sunucuyu tanımanın dört yolu](README.md#four-ways-to-learn-about-a-server).

## Origin'e bağlı Skills keşfi

Bir skill'in kimliği, onu sunan sunucu için ana bilgisayarın kullandığı etiket ile skill'in URI'sinin birleşimidir.
İki sunucu da
`skill://refunds/SKILL.md`sunabilir; bunlar birbiriyle ilgisiz iki skill'dir.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. Sunucu şunları bildirir: `resources` ve `io.modelcontextprotocol/skills` içinde
   `server/discover`İstemciler, `skills/list` ve `skills/get` yalnızca
   bu bildirimi gördükten sonra çağırır.
2. `skills/list` her becerinin ön bilgisini ve eksiksiz bir
   dosya manifestini; SHA-256 özetleri ve boyutlarıyla birlikte döndürür. Ana bilgisayarda yalnızca bir URI varsa,
   `skills/get` yalnızca o girdiyi döndürür. Bilinmeyen bir URI şu yanıtı döndürür: `-32602`.
3. Ana bilgisayar listelenen bir dosyayı okuduğunda boyutu ve özeti DOĞRULAMALI ve
   eşleşmeyen içeriği KULLANMAMALIDIR. Ayrıca
   `SKILL.md` ön bilgiyi girdiyle karşılaştırmalıdır.
4. Ana bilgisayarlar, beceri içeriğini model bağlamına girdiği anda kaynak sunucusuyla etiketlemeli ve sunucuları
   ana bilgisayar tarafından atanmış bir etiketle tanımlamalı;
   şu şekilde değil: `serverInfo.name`.
5. Bir ana bilgisayar bir onayı kalıcı olarak saklarsa, bunu girdideki her bir `uri` ve
   `digest` ile ilişkilendirmelidir. Farklı bir küme, onayın iptal edildiği anlamına gelir ve
   ana bilgisayar yüklemeden veya yürütmeden önce yeniden sormalıdır.

Keşif, izin anlamına gelmez. Ana bilgisayarlar beceri içeriğini güvenilmeyen girdi olarak ele almalı
ve onu diğer bağlamlardan daha yetkili sayMAMALIDIR. Ana bilgisayar tarafındaki kod
yürütme ve `allowed-tools` alanı, beceri başına açık onay gerektirir. Bu
belirtim, ana bilgisayarların yüklemenin kendisini onaya bağlamasına izin verir; bu laboratuvardaki uygulama
bunu yapmak ve manifest her değiştiğinde yeniden sormaktır.

Bu [Beceriler seçmeli modülü](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
her numaralı adımı,
`SkillsElectiveTests` içindeki kaydedilmiş anlık görüntülerle karşılaştırır.
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
Bu laboratuvarda çalışan bir `skills/list` sunucu yoktur.

## Genel erişime açık Sunucu Kartı'nı alma

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. Alan düzeyinde keşif yapan istemciler
   `/.well-known/ai-catalog.json`.
2. Bir Sunucu Kartı girdisinde bir `identifier`, bir `type` ve
   `application/mcp-server-card+json`ya da `url` öğesinden tam olarak biri bulunur. `data`.
3. İstemci kartı alırken `Accept: application/mcp-server-card+json` göndermelidir.
   Kartı barındıran bir sunucu, kartını şurada barındırABİLİR:
   `<streamable-http-url>/server-card`.
4. Üretim ortamında barındırılan kartlar HTTPS kullanMALIDIR. HTTP yalnızca yerel geliştirme içindir;
   bu nedenle seçmeli modül `127.0.0.1`.
5. üzerinde kalır.
   İstemciler, karttaki iddiaları canlı bağlantıya göre doğrulAMALI ve uyuşmazlık durumunda çalışma zamanı değerlerini
   tercih etmelidir. İstemciler, kart içeriğini güvenlik veya erişim denetimi kararları için yetkili kaynak olarak KULLANMAMALIDIR.

Keşif, izin anlamına gelmez. Kart, önceden sunulan ve herkese açık bir açıklamadır.
Araçları listelemez, kullanıcıya özel değildir ve uzantı desteği
içinde anlaşmaya bağlanır. `server/discover`.

## Yukarı akış Olaylarının iletimi

Bu sıra, yoklama yoluyla iletimi gösterir. İtme ve web kancası da aynı
olay yapısını iletir.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. İstemci, `events/*` uzantıyı duyurmamış bir sunucuya istek
   GÖNDERMEMELİDİR.
2. `events/list` her olay türünü tanımlar. İstemci, bir adla
   ve bağımsız değişkenlerle abone olur; `null` imleci, "şimdiden itibaren başla" anlamına gelir.
3. Her olay `{eventId, name, timestamp, data, cursor}`şeklindedir. İstemci
   imleci saklar ve kaldığı yerden devam eder.
4. `truncated: true` olayların atlanmış olabileceği anlamına gelir. İstemciler bunu
   bir boşluk olarak ele almalı ve yeni imleci kalıcı olarak saklamalıdır.
5. Yük içerikleri de araç sonuçlarıyla aynı dikkatle ele alınMALIDIR ve
   istemciler bunlar bir modele ulaşmadan önce içeriği temizlemeli veya yalıtılmış bir ortamda çalıştırmalıdır.

Keşif, izin anlamına gelmez. Bir olayın alınması, aracının
harekete geçmesine izin vermez. Takip eden araç çağrıları normal MCP yetkilendirme sürecinden,
bu laboratuvardaki gibi bir ana bilgisayarda ise aynı araç onayı kapısından geçer.

> [!NOTE]
> Bu üç akış Beta aşamasındadır ve seçmelidir. Laboratuvarı tamamlamak için bunlara ihtiyacınız yoktur.
> Bunlardan herhangi birini temel almadan önce mevcut aşama için [uzantılara genel bakış](https://modelcontextprotocol.io/extensions/overview)
> sayfasını kontrol edin.

## Kaynak kökeni

Aşamalar ve aşama tarihleri:

- [Uzantılara genel bakış](https://modelcontextprotocol.io/extensions/overview),
  her aşama etiketinin ve Beta açıklamasının kaynağıdır. Geçmişindeki
  `modelcontextprotocol/modelcontextprotocol` tarihler etiketleri gösterir:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (Beceriler ve Sunucu Kartları,
  29.10.2026) ve `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (Olaylar, 20.11.2026.).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  "Beceriler belirtimini beta belirtim düzeyine taşıma/beta"/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  "Olaylar uzantısı belirtimini Beta aşamasında ekleme", 19.11.2026.
- SEP çekme isteği tarihleri GitHub'dan alınmıştır:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  ve [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Akışlar ve kurallar:

- Beceriler:
  [genel bakış](https://modelcontextprotocol.io/extensions/skills/overview) ve
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (yetenek anlaşması L35-67, beceri URI'leri L196-205, bütünlük L476-512,
  güvenlik konuları L921-958).
- Sunucu Kartları:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) ve
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (iyi bilinen URI L20-31, katalog girdileri L33-43, istemci akışı L102-126,
  tutarlılık L146-179, barındırılan konum L181-200, aktarım güvenliği
  L287-290).
- Olaylar:
  [genel bakış](https://modelcontextprotocol.io/extensions/events/overview) ve
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (giriş L11-17, geri dönüş L78, yoklama imleci L281, boşluklar L689,
  güvenilmeyen yük içerikleri L823-831, yetkilendirme L837-843).
- Satıcı becerileri:
  [Microsoft Foundry aracılarıyla becerileri kullanma (önizleme)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  Bu özelliğin MCP tarafından sunulan becerileri kullanıp kullanamadığı DOĞRULANMAMIŞTIR.
- SDK desteği: yüklü `mcp==2.3.0` paketinde yukarıdaki yöntem
  adları ve uzantı tanımlayıcıları arandı, ancak eşleşme bulunamadı.

Şuraya dön: [laboratuvara](README.md) veya [Topluluk katkıları](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->