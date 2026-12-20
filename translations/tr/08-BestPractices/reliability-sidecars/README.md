# MCP araçları için güvenli yeniden denemeler: Güvenilirlik yan katmanı kalıbı

Yanıtın gelmemesi, eylemin gerçekleşmediği anlamına gelmez. Bir destek bileti aracı
bir bilet oluşturabilir `T-0001` ve ardından istemci
sonucu görmeden bağlantısı kesilebilir. İstemci düşünmeden yeniden denerse yeni bir bilet oluşturabilir `T-0002`.

Bu derste, sonucu belirsiz olan bu durumu nasıl tanıyacağınızı, amaçlanan eylem için tek ve değişmeyen bir kimlik bilgisini nasıl koruyacağınızı ve yeniden denemeden önce bilet sistemini nasıl kontrol edeceğinizi göreceksiniz.
Ekteki Python alıştırması, standart kitaplık ve SQLite kullanılarak yerel olarak çalışır.
ve SQLite.
ve SQLite.

> Bu ders şu sürümü hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Seviye:** Orta. **Süre:** Kurulum ve indirmeler hariç 60–120 dakika.
Bu isteğe bağlı bölüm, [MCP geliştirme en iyi uygulamaları](../README.md);
belge aramasını önce tamamlamayı izler. Python kodu okuyabilmeli, komut çalıştırabilmeli ve MCP araçlarıyla JSON nesnelerini tanıyabilmelisiniz. Herhangi bir bulut hesabı
veya model API anahtarı gerekmez.
veya model API anahtarı gerekmez.

## Öğrenme hedefleri

Bu dersin sonunda şunları yapabileceksiniz:

- Kaybolan bir yanıtın yazma işleminin başarısız olduğunu neden kanıtlamadığını açıklamak.
- İşlem anahtarını istek, görev veya bilet kimliğinden ayırt etmek.
- Körlemesine yeniden denemeyi korumalı yeniden denemeyle karşılaştırmak için sağlanan testleri kullanmak.
- Sonucun ne zaman uzlaştırılacağına ve yeniden denemek yerine ne zaman durulacağına karar vermek.
- Görevler, abonelikler ve ilerleme için protokol kurtarma yöntemlerini kendi yan katmanınızın kurtarma yöntemlerinden
  ayırt etmek.

## Zaman aşımı neden "sonuç bilinmiyor" demektir?

İstemcinin şunu çağırdığını varsayalım: `create_support_ticket` işlem anahtarıyla
`op-login-ticket-0001`. İşlem anahtarı, tek bir amaçlanan eylem için kullanılan ve bu eylemin yeniden denenmesi gerektiğinde tekrar kullanılan sabit bir tanımlayıcıdır:
amaçlanan eylem:

```mermaid
sequenceDiagram
    participant Client
    participant Tool as MCP tool
    participant Store as Operation store
    participant Tickets as Ticket system

    Client->>Tool: Create (op-login-ticket-0001)
    Tool->>Store: Claim key
    Store-->>Tool: Claimed
    Tool->>Tickets: Create ticket
    Tickets-->>Tool: Committed T-0001
    Tool--xClient: Reply lost
    Client->>Tool: Retry same key
    Tool->>Store: Read claim
    Tool->>Tickets: Find by key
    Tickets-->>Tool: Found T-0001
    Tool->>Store: Save verified result
    Tool-->>Client: Return T-0001
```

Bilet kaydedildikten sonra, ancak sonuç gelmeden önce bağlantı kesilir.
İstemci yalnızca yanıtın gelmediğini bilir. Biletin oluşturulup oluşturulmadığını bilmez. İşlem anahtarının yeniden kullanılması, aracın bileti bulup geri döndürmesini sağlar
İstemci yalnızca yanıtın gelmediğini bilir. Biletin oluşturulup oluşturulmadığını bilmez. İşlem anahtarının yeniden kullanılması, aracın bileti bulup geri döndürmesini sağlar
`T-0001` yeni bir bilet oluşturmak yerine `T-0002`.

## Güvenilirlik yan katmanı ne yapar?

Güvenilirlik yan katmanı, bir aracın çevresinde kurtarma durumunu tutan uygulama kodudur.
Bu bir kitaplık, ara katman yazılımı, veritabanı destekli bir hizmet veya basitçe
aracın uygulamasının bir parçası olabilir. Ayrı bir süreç olması gerekmez
ve MCP protokolünün bir özelliği değildir.

Yan katmanın dört görevi vardır:

1. harici sistemi çağırmadan önce amaçlanan eylemi kaydetmek;
2. bu eylemi yalnızca bir çalışanın üstlenmesini sağlamak;
3. çökme sonrasında kurtarmaya yetecek kadar durumu hatırlamak; ve
4. sonuç belirsiz olduğunda harici sistemi kontrol etmek.

MCP'de `2026-07-28`MCP'nin protokol düzeyinde bir oturumu yoktur; bu nedenle
işlem anahtarı, kalıcı uygulama durumu tarafından desteklenen sıradan bir araç bağımsız değişkenidir
Aynı kalıp MCP'nin önceki sürümleriyle de çalışır.
Aynı kalıp MCP'nin önceki sürümleriyle de çalışır.

## Farklı sorunları çözen dört kimlik

Bu tanımlayıcılar birbiriyle ilişkilidir, ancak birbirlerinin yerine kullanılamaz:

| Tanımlayıcı | Tanımladığı şey | Yeniden denemede korunur mu? |
| --- | --- | --- |
| JSON-RPC kimliği | Tek bir istek ve yanıt | Hayır; yeni bir istek kimliği kullanın |
| MCP Görev Kimliği | Uzun süren tek bir görev | Evet; yoklama için aynı kimliği kullanın |
| İşlem anahtarı | Tek bir amaçlanan eylem | Evet; bu eylem için yeniden kullanın |
| Bilet kimliği | Kaydedilen sonuç | Evet; doğrulamadan sonra geri döndürün |

İlerleme bildirimleri ve izleme bağlamı, bir isteği gözlemlemenize yardımcı olur.
İptal, işin durmasını ister. Bunların hiçbiri yinelenen bir bilet oluşturulmasını önlemez.

## Koruma mekanizmasını oluşturun

İlk araç çağrısından önce işlem anahtarını oluşturun ve iş akışıyla birlikte kaydedin.
Aynı amaçlanan bileti oluşturmaya yönelik her girişim aynı anahtarı kullanır:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Farklı bir amaçlanan bilet için yeni bir anahtar kullanılır. Üretim ortamında, müşteri verilerini anahtara koymak yerine tahmin edilemeyen, opak bir değer oluşturun.
Farklı bir amaçlanan bilet için yeni bir anahtar kullanılır. Üretim ortamında, müşteri verilerini anahtara koymak yerine tahmin edilemeyen, opak bir değer oluşturun.

Aşağıda, yardımcı işlevin çevresindeki bir bağdaştırıcı için önerilen bir MCP araç tanımı yer alıyor.
Aşağıdaki alıştırma sıradan Python yöntemlerini çağırır: bu tanımı kaydetmez, şemaları doğrulamaz veya bir MCP kablo uç noktası sunmaz.
Aşağıdaki alıştırma sıradan Python yöntemlerini çağırır: bu tanımı kaydetmez, şemaları doğrulamaz veya bir MCP kablo uç noktası sunmaz.

```json
{
  "name": "create_support_ticket",
  "title": "Create support ticket",
  "description": "Creates or recovers one support ticket for an operation key.",
  "inputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "operation_key": {
        "type": "string",
        "minLength": 16,
        "maxLength": 128,
        "description": "Stable key reused for the same intended action."
      },
      "title": {
        "type": "string",
        "minLength": 1,
        "maxLength": 200
      }
    },
    "required": ["operation_key", "title"],
    "additionalProperties": false
  },
  "outputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "ticket_id": {
        "type": "string"
      },
      "operation_key": {
        "type": "string"
      },
      "status": {
        "type": "string",
        "const": "verified"
      }
    },
    "required": ["ticket_id", "operation_key", "status"],
    "additionalProperties": false
  }
}
```

Kimliği doğrulanmış çağıranın kimliği, model tarafından sağlanan araç girdisinden değil, sunucu bağlamından gelir. Kaydedilen her işlemi şu öğelere göre kapsamlandırın:
Kimliği doğrulanmış çağıranın kimliği, model tarafından sağlanan araç girdisinden değil, sunucu bağlamından gelir. Kaydedilen her işlemi şu öğelere göre kapsamlandırın:

- bu çağıran, kiracı veya hizmet hesabı;
- araç adı ve sürümü; ve
- harici eylemi tanımlayan normalleştirilmiş girdilerin karması.

Girdi karması basit bir soruyu yanıtlar: "Bu yeniden deneme aynı bileti mi istiyor?" Anahtar zaten farklı bir başlığa aitse çağrıyı reddedin.
Anahtar zaten farklı bir başlığa aitse çağrıyı reddedin.
Değiştirilmiş girdi için önceki bir sonucu döndürmek, sözleşme hatasını gizler.

Üstlenme kaydını tek bir atomik veritabanı işlemiyle kaydedin. "Atomik", iki çalışanın boş bir kayıt görüp ikisinin de sahip olamayacağı anlamına gelir. Başka bir sunucu örneği yeniden denemeyi alabiliyorsa süreç içi bir kilit yeterli değildir.
Üstlenme kaydını tek bir atomik veritabanı işlemiyle kaydedin. "Atomik", iki çalışanın boş bir kayıt görüp ikisinin de sahip olamayacağı anlamına gelir. Başka bir sunucu örneği yeniden denemeyi alabiliyorsa süreç içi bir kilit yeterli değildir.
Üstlenme kaydını tek bir atomik veritabanı işlemiyle kaydedin. "Atomik", iki çalışanın boş bir kayıt görüp ikisinin de sahip olamayacağı anlamına gelir. Başka bir sunucu örneği yeniden denemeyi alabiliyorsa süreç içi bir kilit yeterli değildir.

İş akışı, eylem `planned`sırasında
anahtarı oluşturur. Örnek daha sonra şu durumları kalıcı olarak kaydeder:

- `claimed`: bir çalışan işlemi ayırmıştır;
- `completed`: bilet sistemi bir sonuç döndürmüştür; ve
- `verified`: bilet sisteminden yapılan bir okuma sonucu doğrulamıştır.

Bir çökme, bilet `claimed` oluşturulduktan
sonra bile kaydedilen durumu bu halde bırakabilir. Harici kanıtlar durumu netleştirene kadar, sonlanmamış her üstlenme kaydını belirsiz kabul edin. Şunu varsaymayın:
Bir çökme, bilet oluşturulduktan sonra bile kaydedilen durumu bu halde bırakabilir. Harici kanıtlar durumu netleştirene kadar, sonlanmamış her üstlenme kaydını belirsiz kabul edin. Şunu varsaymayın: `claimed` "hiçbir şey olmadı" anlamına gelir.

## Yeniden denemeden önce kurtarın

Bir araç çağrısı başarısız olduğunda, başka bir harici yazma göndermeden önce neyin bilindiğine karar verin:
başka bir harici yazma göndermeden önce:

```mermaid
flowchart TD
    A[Tool call failed] --> B{Before the external call?}
    B -- Yes --> C[Fix the cause; retry only when appropriate]
    B -- No or unsure --> D[Check the ticket system]
    D --> E{What was found?}
    E -- One match --> F[Verify and return it]
    E -- Proven absent --> G{Is another attempt safe?}
    G -- Yes --> H[Retry with the same key]
    G -- No --> I[Stop for review]
    E -- Unknown/conflict --> I
```

Bilet API'si çağrılmadan önce başarısız olan doğrulama, bilinen bir hatadır.
Aynı geçersiz girdiyi yeniden denemeyin: önce düzeltin. Düzeltme amaçlanan bileti değiştiriyorsa bu yeni eylem için yeni bir anahtar oluşturun.
Düzeltme amaçlanan bileti değiştiriyorsa bu yeni eylem için yeni bir anahtar oluşturun.

İstek bilet sistemine ulaşmış olabilecekse önce sonucu uzlaştırın.
Uzlaştırma, kaydedilen üstlenme kaydını yetkili bilet kaydıyla karşılaştırmak demektir.
Tam olarak eşleşen tek bir kayıt bulunursa mevcut bileti döndürün.
Yalnızca biletin kesin olarak bulunmadığı ve aşağı akış sözleşmesinin başka bir girişimi güvenli kıldığı durumda yeniden deneyin.
Yalnızca biletin kesin olarak bulunmadığı ve aşağı akış sözleşmesinin başka bir girişimi güvenli kıldığı durumda yeniden deneyin.

"Bulunamadı" sonucu her zaman kesin değildir. Sonunda tutarlılık sağlayan araması olan bir sağlayıcı, sınırlı bir bekleme ve ardından başka bir kontrol gerektirebilir.
"Bulunamadı" sonucu her zaman kesin değildir. Sonunda tutarlılık sağlayan araması olan bir sağlayıcı, sınırlı bir bekleme ve ardından başka bir kontrol gerektirebilir. Sistem aranamazsa, çelişkili sonuçlar verirse veya başka bir girişimin yinelenmesini güvenli biçimde önleyemezse, durun ve şunu bildirin
Sistem aranamazsa, çelişkili sonuçlar verirse veya başka bir girişimin yinelenmesini güvenli biçimde önleyemezse, durun ve şunu bildirin
ve bildirin `outcome unknown`Durma yaklaşımına bazen
"kapalı durumda başarısız olma" denir: iş akışı tahminde bulunmayı reddeder.

## Kanıtlar, Görevler ve iptal

Bir araç yanıtı, aracın ne bildirdiğini söyler. Kaydedilmiş bir kontrol noktası, iş akışının ne kaydettiğini söyler.
En güçlü kanıt, sonucu yöneten sistemden gelir: bu örnekte, bilet sisteminden tam olarak eşleşen tek bir bilet bulan bir okuma.
En güçlü kanıt, sonucu yöneten sistemden gelir: bu örnekte, bilet sisteminden tam olarak eşleşen tek bir bilet bulan bir okuma.
En güçlü kanıt, sonucu yöneten sistemden gelir: bu örnekte, bilet sisteminden tam olarak eşleşen tek bir bilet bulan bir okuma.

Kanıtı riske göre seçin. Düşük riskli bir bildirim için sağlayıcı mesaj kimliği yeterli olabilir.
Ödemeler, dağıtımlar ve yıkıcı eylemler için sağlayıcı durumu, defter veya manuel inceleme kanıtı gerekebilir.
Ödemeler, dağıtımlar ve yıkıcı eylemler için sağlayıcı durumu, defter veya manuel inceleme kanıtı gerekebilir.

MCP Görevler uzantısı, uzun süren işler için bu kalıbı tamamlar. Bir Görev Kimliği, istemcinin bağlantı kesildikten sonra yoklamaya devam etmesini sağlar; ancak biletin kimliğini belirlemez
veya yinelenmesini önlemez. Görevler kullanıldığında kimlikler şöyle bağlanır:
Görevler kullanıldığında kimlikler şöyle bağlanır:
Görevler kullanıldığında kimlikler şöyle bağlanır:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

İptal, geri alma değil işbirliğine dayalı bir süreçtir. İptal onaylandıktan sonra bile bilet oluşturulabilir
bu nedenle sonucu belirsiz bir işlem yine de uzlaştırılmalıdır.
bu nedenle sonucu belirsiz bir işlem yine de uzlaştırılmalıdır.

## Her bekleme biçiminden kurtarma

Yan katman tek bir soruyu yanıtlar: yazma işlemim gerçekleşti mi? MCP 2026-07-28, istemciye işin bitmesini beklemenin üç başka yolunu sunar ve bunların her biri farklı biçimde başarısız olur.
Bunların hiçbiri bu soruyu sizin yerinize yanıtlamaz:
Bunların hiçbiri bu soruyu sizin yerinize yanıtlamaz:

| Kalıp | MCP mekanizması | Kullandığı akış | Kim başlatır | Başarısızlıkta ne olur | İstemci bundan sonra ne yapar | Alıştırma |
| --- | --- | --- | --- | --- | --- | --- |
| **Daha sonra tekrar sor** | Görevler uzantısı, `io.modelcontextprotocol/tasks`: etkinleştirmeyi sizin seçtiğiniz bir Beta uzantısıdır, temel protokolün parçası değildir. Bir çağrı, yoklama için bir görev kimliği döndürür `tasks/get`. | Açık tutulan akış yok. Her yoklama ayrı bir istektir. | İstemci uzantıyı belirtir. Sunucu, her istek için görev döndürüp döndürmeyeceğine karar verir. | Bir `tasks/cancel` görev hâlâ `working`. | durumundayken kabul edilir | [Görev kimliğini işlem anahtarının yanında tutun. İptalden sonra yeniden yazma işlemi yapmadan önce sonucu uzlaştırın.](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Katalog değiştiğinde bana bildir** | Çekirdek `subscriptions/listen`. | Dinleme isteğinin uzun ömürlü yanıt akışı. | İstemci, istediği bildirim türlerini belirterek başlatır. | Akış sonuç alınmadan sona erer. Akış kapalıyken yapılan bir değişiklik yeniden oynatılmaz. | Yeni bir istek kimliğiyle yeniden dinlemeye başlayın, ardından bağlı olduğunuz kaydı yeniden okuyun. | [Abonelikler alıştırması](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Bu isteğin nasıl ilerlediğini bana bildir** | Çekirdek `notifications/progress` isteğin `progressToken`. | yanıt akışı. | İstemci bir `progressToken`göndererek başlatır. Sunucu bildirim yapıp yapmayacağını seçer. | Yazma işlemi çalıştıktan sonra yanıt kaybolur. | Yeni bir istek kimliğiyle yeni bir istek gönderin ve **aynı** işlem anahtarını kullanın. | [Abonelikler alıştırması](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

İki katmanı birbirinden ayrı tutun:

- **Protokol mekanizmaları** bundan sonra hangi isteği, akışı veya tanıtıcıyı kullanacağınızı belirler.
  Kaybolan bir yanıt devam ettirilemez: "Yanıt akışının kopması, sürmekte olan
  isteği kaybettirir; istemciler **ZORUNLUDUR** isteği yeni bir istek olarak yeniden göndermek
  ID" ([değişiklik günlüğü](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Dinleme akışı kesildikten sonra değişiklikleri almaya devam etmek için yeni bir akış açarsınız;
  görev kimliği ise yeniden yoklama yapmanızı sağlar.
- **Yerel yan katman kurtarması** bir mühendislik uygulamasıdır: işlem anahtarı,
  atomik üstlenme, kayıt sistemiyle uzlaştırma ve sonuç bilinmediğinde durma. Yalnızca bu katman, yeniden denemenin yeni bir kayıt oluşturmasını
  önler
  `T-0002`Bu, protokol ne yaparsa yapsın kodunuzda çalışır.

Aşağıdaki izler, laboratuvarların bellek içi aktarımlar üzerinden yapılan gerçek çalıştırmalarından alınmıştır; dolayısıyla gerçek bir ağ kesintisini göstermezler.
Gerçek zamanlı akış dersi
[her birini, bunları yakalayıp kontrol eden komutlarla birlikte tam olarak gösterir.](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
her birini, bunları yakalayıp kontrol eden komutlarla birlikte tam olarak gösterir.
Her alıntıda her ileti için bir satır bulunur; `->` istemciden sunucuya gidenler için, `<-`
sunucudan istemciye gidenler için, `XX` test geçişinin düşürdüğü bir yanıt için ve `#` istemci uygulamasının gördükleri için
kullanılır. Alıntılarda `jsonrpc`, istek meta verileri ve
bazı sonuç alanları gösterilmez; bu ders tüm eksikleri listeler.

### İptal onayı geri alma değildir

Şuradan: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
burada `<taskId>` rastgele bir kimlik maskelenir:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Gösterdiği şey:** sunucu iptali onayladı ve sonraki yoklama yine
durumunu `working`gösterdi. Görevler
[spesifikasyonu](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
durumun "**OLABİLECEĞİNİ** belirtir `working` (veya onaydan sonra sonlanmamış başka bir durumda kalabileceğini; ayrıca iş, iptal yürürlüğe girmeden önce tamamlandıysa sonunda)
sonlanmış bir duruma **ulaşabileceğini** belirtir."
`cancelled` Eğer
bu iş bir bilet yazma işlemi olsaydı yine de sonucu uzlaştırmanız gerekirdi.

### Kaçırılan bir değişiklik yeniden oynatılmaz

Şuradan: [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
bağlantı kesildikten sonra `A`dinleme akışının `listen-1` düştüğü durum:

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Gösterdiği şey:** yeni akışın yeni bir kimliği ve yeni bir onayı var, ancak
akış açık değilken gerçekleşen yazma işlemi yalnızca okuma yoluyla alınabilir.
Bildirimi, değişiklik günlüğü olarak değil, kayıt sistemini okumaya yönelik bir ipucu olarak değerlendirin.
Bildirimi, kayıt sistemini okumaya yönelik bir ipucu olarak değerlendirin; değişiklik günlüğü olarak değil.

### Kaybolan yanıt için aynı işlem anahtarı gerekir

Şuradan: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
test geçişinin, anahtarlı bir isteğin yanıtını düşürdüğü durum: `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Gösterdiği şey:** bu, `T-0001` hikâyesinin gerçek MCP iletilerindeki hâlidir. Yazma işlemi
yanıt kaybolmadan önce gerçekleşti. Yeniden deneme, yeni bir istek (kimliği 4) ile aynı
işlem anahtarını kullanır; bu nedenle sunucu ikinci bir görev eklemek yerine ilk sonucu döndürür.
işlem anahtarını kullanır; bu nedenle sunucu ikinci bir görev eklemek yerine ilk sonucu döndürür. `-32001` Python SDK'sının kendi zaman aşımı kodudur, belirtim hatası değildir.

## Hata enjeksiyonu alıştırmasını çalıştırın

Örnek iki SQLite dosyası kullanır: biri işlem deposunu, diğeri harici bilet sistemini temsil eder.
İki dosyanın tamamını kapsayan bir işlem yoktur.
Hata, bilet kaydedildikten sonra ancak yan katman tamamlanma durumunu kaydetmeden önce enjekte edilir.
Hata, bilet kaydedildikten sonra ancak yan katman tamamlanma durumunu kaydetmeden önce enjekte edilir.

Doğrudan Python yöntemi, `caller_id` kimliği doğrulanmış sunucu bağlamını temsil etmek için
parametresini kabul eder. Şunu eklemeyin: `caller_id` model denetimindeki MCP girdi şemasına
eklemeyin.

Testleri çalıştırmadan önce sonucu tahmin edin:

| Yol | Yeniden denemeden sonraki sonuç | Bilet sayısı |
| --- | --- | --- |
| Körlemesine yeniden deneme | Yanıt kaybolduktan sonra `T-0002` oluşturur `T-0001` | 2 |
| Korumalı yeniden deneme | Bulur ve döndürür `T-0001` | 1 |

Python 3.13'ü standart `sqlite3` modülüyle birlikte yükleyin. Depo
kök dizininde şu komutu çalıştırın:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

Windows'ta aynı komutlar PowerShell'de de çalışır; gerekirse
`python` yerine `py -3.13`. Komut şu ifadeyle biter: `Ran 6 tests` ve `OK`.
Geçici SQLite dosyaları oluşturur ve testlerden sonra bunları siler.

Python bulunamazsa Python 3.13'ü yükleyip terminali yeniden açın. Eğer
komutu `No module named 'sqlite3'`bildirimini verirse SQLite içeren bir Python kurulumu kullanın. Hiç test bulunamazsa geçerli dizininizin
SQLite içerdiğinden emin olun. Hiç test bulunamazsa geçerli dizininizin
`08-BestPractices/reliability-sidecars/python` olduğunu kontrol edip komutu yeniden çalıştırın.

Altı test şunları gösterir:

1. körlemesine yapılan bir yeniden deneme yinelenen bir kayıt oluşturur;
2. yanıt kaybının ardından yeniden başlatma, kalıcı bir talep üzerinden tek bir bileti kurtarır;
3. doğrulanmış bir yeniden deneme, kaydedilmiş sonucu yeniden kullanır;
4. değiştirilen girdi veya çelişen harici kanıt reddedilir;
5. harici kanıtı olmayan mevcut bir talepte güvenli biçimde durulur; ve
6. eşzamanlı talepler, doğrulanmış bir sonucu geriletmeden tek bir sahibin atanmasını sağlar.

Örneği açın:

- [Python uygulaması](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Deterministik testler](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Test dosyasındaki `test_guarded_retry_reconciles_after_response_loss` izini sürün:
ilk çağrının yanıtını nerede kaybettiğini, yeniden başlatılan sidecar'ın anahtarı nerede
yeniden kullandığını ve bilet sayısı ile son duruma ilişkin doğrulamaları bulun. Bunu
ile karşılaştırın `test_naive_retry_repeats_a_committed_effect`. Ardından yeni bir
anahtarın aynı eylem için kullanılması korumayı neden etkisiz kılar, açıklayın.

Açıklamanızı kontrol edin: ilk çağrı, bilet oluşturulduktan `claimed` sonra kalıcı bir
kayıt bırakır. Yeniden başlatılan sidecar bileti
aynı anahtarla bulur, `T-0001`döndürür ve `verified`kaydeder; bilet sayısı
bir olarak kalır. Yeni bir anahtar farklı bir işlemi tanımlar ve bu talebin kurtarılmasını sağlayamaz.

Şimdi şu durumların izini sürün: `test_existing_claim_without_evidence_does_not_repeat_effect` ve
`test_same_key_with_different_input_is_rejected`. Her biri için
kaydedilen durumu veya değiştirilen girdiyi, oluşturulan hatayı ve ikinci bir biletin
oluşturulup oluşturulmadığını not edin. Notlarınızı doğrulamalarla karşılaştırın: belirsiz bir talep
hatasına yol açar; `OperationInProgress`değiştirilen girdi ise `OperationKeyConflict`,
hatasına yol açar ve bu iki durumun hiçbiri başka bir bilet oluşturmayı haklı çıkarmaz. Çakışma testi ayrıca
eşleşmeyen harici kanıtın şu hataya yol açtığını denetler: `ReconciliationConflict`.

Son olarak, kendi yazma işleminizin hedefteki kaydı bir işlem anahtarıyla nasıl bulabileceğini taslak hâlinde gösterin. Hedef, eylemi gerçekleştirip gerçekleştirmediğini belirleyemiyorsa tahminde bulunmak yerine belirsiz sonucu bir operatöre nasıl bildireceğinizi açıklayın.
Örnek, eski talepler için süreli kiralamaları bilerek içermez. Üretimde devralma
politikası sınırlı süreli bir kira, atomik sahiplik aktarımı ve yürütmeden önce başka bir harici
denetim gerektirir.

İsteğe bağlı topluluk uygulaması
Agent Enhancer Utilities, bu uygulama düzeyindeki kalıbın topluluk tarafından geliştirilmiş bir uygulamasıdır. Planlayıcısı bir kurtarma yaklaşımı seçerken
denetim noktası talep ve belirsiz sonuç durumlarını kaydeder. Alan aracı veya MCP

## sunucusu gerçek eylemi gerçekleştirmeye ve doğrulamaya devam eder. Bu hizmet MCP belirtiminin bir parçası değildir ve bu ders için gerekli değildir.

Ders kavramı
Agent Enhancer bileşeni
Önemli sınır
Kurtarma planı
Alan aracını çağırmaz

| Talep ve kurtarma | devam eder | Sidecar'ın tam olarak yeniden oynatılması |
| --- | --- | --- |
| Ayrı bir idempotency anahtarı kullanır | `workflow-guard-planner` | Gerçek eylemi doğrula |
| Hedefte arama | `workflow-checkpoint` | `external_proof` geri okuma `false` |
| Bunu alan MCP'si yönetir | `lab.invoke_tool` | Tek bir sidecar çağrısının tam olarak yeniden denenmesi için |
| harici bir | anahtarı kabul eder. Bu anahtar sidecar çağrısını tanımlar; bilet için kullanılan/iş | anahtarı değildir. |

Etiketlenmiş herkese açık sözleşme ve isteğe bağlı ağ bağlantılı örnek `lab.invoke_tool` burada mevcut:
`idempotency_key`Güvenilirlik Sidecar Sözleşmesi v1
Planlayıcı ve sahte alan örneği `operation_key` Bu bağlantılar uygulama kalıbını gösterir. Barındırılan hizmetin MCP'ye

uygun olduğunu iddia etmezler
ve denetim noktası durumu hiçbir zaman

- [bilet için harici kanıt sayılmaz.](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Üretim kontrol listesi](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

İlk harici denemeden önce işlem anahtarını oluşturup kaydedin.
Anahtarı çağırana, araç sürümüne ve normalleştirilmiş girdi özetine bağlayın. `2026-07-28`Mevcut bir anahtar altında değiştirilen girdiyi reddedin.
Paylaşılan depoda atomik bir işlemle tek bir sahibin atanmasını sağlayın.

## Idempotency desteği varsa anahtarı aşağı akış sağlayıcısına iletin.

- [ ] Başka bir yazma işlemi yapmadan önce belirsiz sonuçları uzlaştırın.
- [ ] Doğrulanmış sonuçları ve kanıtları tüm yeniden deneme süresi boyunca saklayın.
- [ ] Harici sonuç güvenli biçimde belirlenemediğinde inceleme için durun.
- [ ] Özet ve sonraki adımlar
- [ ] Zaman aşımı, bir yazma işleminin sonucunu belirsiz bırakır. İşlem anahtarını değiştirmeyin,
- [ ] hedefteki kaydı doğrulayın ve kanıt eksikse veya
- [ ] çelişiyorsa durun. Yerel örnek, MCP uç noktası veya eksiksiz bir üretim uygulaması değil, uygulama düzeyinde kurtarmayı gösterir.
- [ ] Önceki:

## MCP geliştirme en iyi uygulamaları

Sonraki:
Örnek olay incelemeleri
Kaynaklar
MCP Belirtimi

MCP [araç yönergeleri](../README.md).
MCP Tasks uzantısı [MCP](../../09-CaseStudy/README.md).

## abonelikler

- [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [iptal `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [değişiklik günlüğü](https://modelcontextprotocol.io/extensions/tasks/overview)
- [JSON-RPC 2.0 belirtimi `2026-07-28` Korumalı yeniden deneme](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [Bulur ve döndürür `2026-07-28` Python 3.13'ü standart](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [modülüyle birlikte yükleyin. Depo `2026-07-28` kök dizininde şu komutu çalıştırın:](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Altı test şunları gösterir:](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->