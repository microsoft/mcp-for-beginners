# Gerçek zamanlı verileri MCP üzerinden işleyin

> Bu ders şunları hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Çalıştırılabilir örneklerde Python **3.13.17** ve `mcp` **2.3.0** dosyasındaki
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Aşama 5 · İleri Düzey · Tahmini 60–120 dakika**, kurulum, indirmeler
ve bulut hazırlığı hariç. Önce tamamlayın [Module 09](../../09-CaseStudy/README.md)
ve hazırlayın [yerel test ortamını](../README.md#run-and-validate).
Broker, uygulamalar arasında olayları alan ve dağıtan bir hizmettir.
Pulsar aboneliği, tüketicilerin iletileri nasıl paylaşacağını ve onaylayacağını tanımlar.
Sunucu tarafından gönderilen olaylar (SSE) sunucunun HTTP üzerinden olay göndermesinin bir yoludur.

## Öğrenme hedefleri

- Broker veri akışını MCP yanıt akışından ayırt etmek.
- İstek kapsamındaki ilerleme bildirimleriyle sınırlı bir olay grubunu işlemek.
- Geri basınç, iptal, sıralama ve yeniden oynatma ilkelerini uygulamak.
- Görev tanıtıcısı, abonelik ve istek ilerleme bildirimi arasından seçim yapmak ve
  her birinin hatasından kurtulmak.
- Kafka/Pulsar entegrasyonunu birlikte çalışabilir bir MCP uç noktası arkasında tasarlamak.

## Örneği çalıştırın

Şununla başlayın: `stream_observations` şu dosyada
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). 1-10 arası
sentetik gözlemi işler, her birinden sonra ilerleme bildirir ve nihai bir
yapılandırılmış sonuç döndürür. Sentetik değerler açıkça tanımlanmış test verileridir;
broker arızalandığında kullanılacak bir üretim yedeği değildir.

Şununla `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

test, resmi SDK üzerinden çağrı yapar; gözlem sırasını ve üç
ilerleme güncellemesini doğrular ve nihai `resultType: "complete"`.
İstemci çıktısında, şu değerleri içeren bir sonuç arayın: üç gözlem,
sıra değerleri `0`, `1`ve `2`. Python içe aktarma işlemi başarısız olursa, etkinleştirin
şuradaki ortamı [modül kurulumundan](../README.md#run-and-validate).
Kuyruk [bağdaştırıcısı](../../../../05-AdvancedTopics/samples/queue_transport.py) sınırlı
tek iletili kuyrukları ve belirleyici aktarım temizliğini gösterir.

## Üç farklı akış

| Akış | Amaç | Ömür |
| --- | --- | --- |
| Broker konusu | Kalıcı olaylar ve denetim noktaları | MCP'den bağımsız |
| Araç yanıtı/ilerleme bildirimi | Tek bir işlem için çalışmayı bildirme | O istek |
| `subscriptions/listen` | İsteğe bağlı değişiklik bildirimleri | Tek bir POST akışı |

Rastgele telemetriyi MCP kaynak değişikliği bildirimleri olarak göndermeyin veya
genel bir broker aboneliği olarak araç isteğini sonsuza dek açık tutmayın. Uygulamaya uygun
sınırlı sorgular, anlık görüntüler veya sunucu tarafından oluşturulan imleç tanıtıcıları sunun.
Tanıtıcıların süresi dolmalı, iptal edilebilir olmalı ve her kullanımda yetkilendirilmelidir.

MCP'de bağlantı genelinde bir başlatma ya da protokol oturumu yoktur. Bozulan bir
yanıt akışı, sürmekte olan isteğini kaybeder; mevcut Streamable HTTP, SSE olay kimlikleri veya
üzerinden devam etmez `Last-Event-ID`. Bir uygulama imleci, bilinçli olarak yeniden oynatmayı
destekleyebilir ancak bu, aktarımın kaldığı yerden devam etmesi değildir.

## Daha sonra yeniden sor, değiştiğinde bana bildir veya nasıl gittiğini söyle

Bir istemci yanıtı bekleyemediğinde, üç sorudan birini
soruyordur. MCP 2026-07-28 her birini farklı bir mekanizmayla yanıtlar ve bunların
her biri farklı biçimde başarısız olur. "Akış" sözcüğüne göre değil,
sorduğunuz soruya göre seçim yapın:

| Desen | MCP mekanizması | Kullandığı akış | Başlatan | Hata durumunda ne olur | İstemci bundan sonra ne yapar | Laboratuvar |
| --- | --- | --- | --- | --- | --- | --- |
| **Daha sonra yeniden sor** | Tasks uzantısı, `io.modelcontextprotocol/tasks`. Bu, etkinleştirmeyi seçtiğiniz bir Beta uzantısıdır; temel protokolün parçası değildir. Çağrı bir görev tanıtıcısı döndürür; sonra `tasks/get`, `tasks/update`ve `tasks/cancel`. | kullanırsınız. Açık tutulan bir akış yoktur. Her yoklama, kendine ait yanıtı olan kısa bir istektir. | İstemci uzantıyı bildirir. Sunucu, her istek için tanıtıcı döndürüp döndürmeyeceğine karar verir. | Başka bir çağrının `tasks/get` şu yanıtı alır: `-32602`. Bir `tasks/cancel` görev hâlâ `working`. | durumundayken onaylanır. `pollIntervalMs` Görev kimliğini kalıcı depolamada tutun ve görev son duruma ulaşana kadar | [aralıklarla yoklayın.](../mcp-tasks/README.md#run-the-lab) |
| **Görevler laboratuvarı** | Katalog değiştiğinde bana bildir `subscriptions/listen`Çekirdek `toolsListChanged` ; örneğin `resourceSubscriptions`veya | gibi filtrelerle, bir onay ve abonelik kimliğiyle etiketlenmiş bildirimler. | Dinleme isteğinin kendisine ait uzun süreli yanıt akışı. | İstemci, istediği bildirim türlerini belirterek başlatır. `subscriptions/listen` Akış, bir | sonuç olmadan sona erer. İstemci çevrimdışıyken gerçekleşen bir değişiklik yeniden oynatılmaz. | [İstemci, yeni bir istek kimliğiyle yeniden dinler, yeni onayı bekler ve ardından bağımlı olduğu verileri yeniden okur.](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Abonelikler laboratuvarı** | Bu isteğin nasıl gittiğini söyle `notifications/progress`Çekirdek `progressToken` isteğin gönderdiği `_meta`. | ile eşleşir | Yalnızca o isteğin yanıt akışı. `progressToken`İstemci, bir | göndererek başlatır. Bildirim yapıp yapmayacağına sunucu karar verir. | İlerleme 2/2'ye ulaştıktan sonra yanıt kaybolur. Akışı sürdüren ya da yanıtı yeniden ileten hiçbir şey yoktur. | [Sonucu öğrenmek için yeniden okuyun veya yeni bir istek kimliğiyle yeni bir istek gönderin. Yazma işleminde bir işlem anahtarı gönderin.](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Abonelikler laboratuvarı, akış çağrısı
Bunları birlikte kullanabilirsiniz. Abonelikler laboratuvarı bir dinleme akışını açık tutarken
istemci, ilerleme bildiren bir aracı çağırır ve istemci ikisini `subscriptionId` ve `progressToken`.

### izleri yakalama ve denetleme

Aşağıdaki her hata izi, laboratuvarların kendi sunucu kodunun gerçek bir çalıştırmasından
gelir; elle yazılmış bir örnek değildir. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) her senaryoyu ayrı bir Python sürecinde çalıştırır, her iletiyi kaydeder ve
bir hata oluşturur. Şuradan
, çalıştırın: `05-AdvancedTopics/mcp-realtimestreaming/traces`şunu yeniden çalıştırır:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` iki laboratuvarı da çalıştırır ve yeni bir kaydı kaydedilmiş
test verileriyle karşılaştırır. Şunları yazdırır: `Checked 3 fixtures: a fresh capture of each lab matches.`
Betik çalıştırılırken `--check` belirtmeyin; laboratuvar değiştikten sonra test verilerini yeniden yazmak için kullanılır.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) yalnızca kaydedilmiş test verilerini okur, bu nedenle
ağ gerektirmez. Şunlarla sona erer: `Ran 19 tests` ve `OK`, her test de
denetlediği iddiaya göre adlandırılır; örneğin
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Her alıntı, ileti başına bir satır olacak şekilde kısaltılmıştır:

- `->` istemciden sunucuya iletiyi, `<-` sunucudan istemciye iletiyi, `XX` ise test aktarıcısının düşürdüğü bir sunucu
  iletisini gösterir.
- `#` satırları, istemci uygulamasının gördüklerini veya laboratuvarın gerçekleştirdiği bir adımı gösterir.
- Alıntılar şunları içermez: `jsonrpc`, istek başına kullanılan `_meta` (protokol sürümünü,
  istemci bilgilerini ve yeteneklerini), önbellek ipuçlarını, TTL'leri, görev zaman damgalarını,
  `isError: false`, içeriği `type`ve bir kaynağın `uri` ve `mimeType` okuma sonuçlarındaki
  değerini. Ayrıca `server/discover` ve `tools/list`
  alışverişlerini de içermezler. Şunları korurlar: `progressToken` ve abonelik kimliğini. Test verilerinde
  her ileti bulunur ve `test_readme_excerpts_come_from_the_fixtures`
  her alıntı satırını bunlarla karşılaştırır.

### Hata izi: daha sonra yeniden sor

Kaynak: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
şuradan yakalanmıştır: [Python Tasks laboratuvarı](../mcp-tasks/solution/python/README.md)
bellek içindeki Streamable HTTP üzerinden. Her `->` ve `<-` çifti bir POST isteği ve onun
HTTP yanıtından oluşur. Alice ve Bob, kendi bearer belirteçlerine sahip ayrı istemcilerdir;
bu nedenle her biri istek kimliği 1'den başlar. Şu `server/discover`. `<taskId>`
rastgele görev kimliğinin yerini alır ve test verilerinde `Authorization`
üstbilgi asla kaydedilmez.

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**Gösterdikleri:** görev tanıtıcısının bir kimlik bilgisi olmadığını ve iptal
onayının işin sona erdiği anlamına gelmediğini. Bob'un isteği reddedilir, Alice'in görevi ise
şu durumda kalır: `working` daha sonraki bir yoklama `cancelled`.

durumunu gösterene kadar. `tasks/get` yanıtında, `resultType: "complete"` yanıtın kendisini tanımlar,
ve `status` görevi tanımlar. Bu kurallar
[Tasks specification](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Görevin iptali](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  "Başarılı olduğunda sunucu, isteği boş bir sonuçla **ZORUNLUDUR** onaylamalıdır." Görevin gözlemlenebilir durumu
  "KALABİLİR" "**olarak** veya başka bir `working` (durumda
  kalabilir; bu durumlar son durum değildir." "İptal) eşgüdümlüdür.
  **İstek, iptal niyetini bildirir; sunucu ise**: bunu kabul edip etmeyeceğine
  ve ne zaman kabul edeceğine karar verir."
- [Güvenlikle ilgili hususlar](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  "Sunucuların **ZORUNLUDUR** görevle ilgili her istekte kimlik doğrulama ve yetkilendirme denetimleri
  yaparak istemcinin bir göreve erişme izni olduğunu doğrulaması
  gerekir."
- [Görev yoklama](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  "İstemcilerin **ÖNERİLİR** çökme veya yeniden başlatma sonrasında yoklamaya
  devam edebilmek için görev kimliklerini kalıcı depolamaya kaydetmesi."

"Geçersiz veya mevcut olmayan `taskId`" hatası için belirtimdeki
[protokol hataları](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
"Sunucuların bu hatayı **ZORUNLUDUR** şu durumlarda `tasks/get`döndürmesi gerekir" der: `-32602`. Bu,
başka bir çağrının görevine ilişkin bir hatayı belirtimde tanımlamaz. Aynı
`-32602` yanıtı döndürmek laboratuvarın
[uygulamasıdır](../mcp-tasks/README.md#practice-in-this-lab), böylece bir çağrı başka birinin görevinin var olup olmadığını
öğrenemez. Belirtim, istemcinin
çağrısını yaptıktan sonra yoklamayı durdurmasına da izin verir. Sonuç sizin için önemliyse `tasks/cancel`yoklamaya devam edin: iş,
olarak tamamlanabilir. `completed`.

### Hata izi: katalog değiştiğinde bana bildir

Kaynak:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
şuradan yakalanmıştır: [abonelikler laboratuvarı](../../03-GettingStarted/19-subscriptions/README.md)
resmi SDK'nın bellek içi akışları üzerinden; bu akışlar
stdio ile aynı iletileri taşır. `A`, `writer`, ve `B` aynı sunucuya ve
aynı panoya bağlı üç istemci bağlantısıdır. İstek kimlikleri SDK'nın kendi kimlikleridir; hiçbirinin üzeri maskelenmemiştir.

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Gösterdikleri:** yeni dinleme akışına yeni bir kimlik ve yeni bir onay gelir,
ancak kaçırdığı değişiklik gelmez. İstemci, değişikliği
`Missed during disconnect` yalnızca panoyu yeniden okuyarak öğrenir; pano
0. sürümden 1. sürüme geçmiştir.

Bu kurallar
[Abonelikler](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
sayfasından alınmıştır:

- [Onay](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  "Sunucu **ZORUNLUDUR** göndermelidir `notifications/subscriptions/acknowledged` abonelik kimliğini taşıyan ilk ileti olarak
  altında `_meta` ."
  `io.modelcontextprotocol/subscriptionId`".
- [Zarif kapatma](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  tamamlama sonucu olmadan kapanan aktarım, "beklenmedik bir bağlantı kesilmesine işaret eder; istemci
  bunu **tetikleyici olarak görebilir:** yeniden bağlanma." stdio üzerinde, "istemcinin
  aboneliklerini yeniden kurmak için **ZORUNLUDUR** yeniden göndermesi `subscriptions/listen` gerekir
  — sunucu, yeniden bağlantılar arasında abonelik durumu tutmaz."
  "

Yeni akışta kaçırılan değişiklik yeniden iletilmez; bu nedenle yeni
onaydan sonra verileri yeniden okumak, istemcinin gelişmeleri yakalamasını sağlar. Laboratuvar tek bir
kaynağın güncellemelerine abone olur. Şu `toolsListChanged`, `promptsListChanged`ve
`resourcesListChanged` filtreler aynı dinleme akışını, onayı ve
kurtarma yöntemini kullanır; ancak bu iz bunları sınamaz.

### Hata izi: bu isteğin nasıl gittiğini söyle

Kaynak: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
abonelikler laboratuvarından yakalanmıştır; `import_tasks` ve `add_task` araçları
aynı bellek içi akışlar üzerinden çalıştırılmıştır. Bağlantı `C` zaten açık bir dinleme akışına
`listen-1` sahiptir. Aktarıcı iki yanıtı düşürür: `import_tasks` ardından gelen sonuç
iki ilerleme bildiriminden sonra ve anahtarlı bir `add_task`isteğine verilen yanıt. SDK'nın
bir saniyelik zaman aşımı daha sonra şunu bildirir: `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Gösterdikleri:** ilerleme 2/2'ye ulaşmıştır, ancak yanıt hiç gelmemiştir; bu yüzden
ilerleme, istemciye işin sürdüğünü bildiriyordu, nasıl sonuçlandığını değil. İstemci
içe aktarma işleminin sonucunu okuyarak öğrenir ve yazma işlemini yeni bir istek olarak yeniden dener
(3 değil, 4 numaralı istek kimliğiyle) sunucunun iki kez uygulamadığı aynı işlem anahtarıyla
iki kez.

Bu kurallar belirtimden geliyor:

- [Değişiklik günlüğü, büyük değişiklik 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  “İstek kapsamındaki bildirimler; örneğin `notifications/progress` ve
  `notifications/message` yanıt akışında iletilmeye devam eder; akış,
  ilişkili oldukları isteğin yanıt akışıdır, başka bir `subscriptions/listen` akış değil.”
- [Değişiklik günlüğü, büyük değişiklik 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  “Yanıt akışı bozulursa devam eden istek kaybolur; istemciler **MUTLAKA**
  isteği yeni bir istek kimliğiyle yeni bir istek olarak yeniden göndermelidir.”
- [İlerleme](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  “İlerleme bildirimleri **MUTLAKA** tamamlanmanın ardından durmalıdır.”
- [İptal](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdio’da, “İstemci **MUTLAKA** istek kimliğine atıfta bulunan bir `notifications/cancelled`
  bildirim göndermelidir.” Streamable HTTP’de, “SSE yanıt akışının kapatılması
  iptal sinyalidir.”

Bu bellek içi akışlarda, stdio’da olduğu gibi, dinleme güncellemesi ve ilerleme
aynı kanalı paylaşır; `subscriptionId` ve `progressToken` bunları ayrı tutar. Streamable HTTP’de
ilerleme, ilgili `tools/call` POST isteğinin kendi SSE
yanıt akışında taşınır. `-32001` Python SDK’sinin zaman aşımı kodudur, belirtim hatası değildir:
değişiklik günlüğü `-32000` için tanımlamayı `-32019` uygulamaya bırakır. Bu
`operation_key` argümanı laboratuvarın mühendislik uygulamasıdır, protokolün
bir özelliği değildir; bkz. [güvenilirlik yan araçları](../../08-BestPractices/reliability-sidecars/README.md).

## Bir aracın arkasına Kafka veya Pulsar bağlayın

Standart MCP sunucusunu herkese açık arayüz olarak tutun ve içeride bir ileti aracısı
tüketicisi kullanın. Kafka için konu/bölümü yetkilendirmesini,
tüketici grubu sahipliğini, ofset onaylarını ve yinelenen iletilerin işlenmesini tanımlayın. Pulsar için
abonelik türünü, onayları, olumsuz onayları ve
yeniden teslim politikasını tanımlayın. İzin verilenler listesini aşmak için modelin sağladığı bir konu veya aboneliği
kullanmayın.

Dahili kuyrukları sınırlandırın ve belleğin sınırsız büyümesine izin vermek yerine geri basınç kullanın.
Son tarihleri ve iptali iletin; yaşam döngüsü
temizliği sırasında tüketicileri kapatın. Teslim alındı onayını başarılı işlemeden ayırın.
Güvenli bir kontrol noktasını yalnızca uygulama değişmezi sağlandıktan sonra kaydedin.
MCP de bir ileti aracısı da yan etkinin tam olarak bir kez gerçekleşmesini kendiliğinden garanti etmez.

IoT için olay zamanını kullanın ve geç gelen ölçümlere tolerans gösterin. Finansal veya operasyonel
kararlarda düşük gecikmeyi doğrulukla eş tutmayın; eski veriler ve
sırası bozulmuş veriler için politikalar tanımlayın. Analitik için yeniden oynatma/ve geçmiş verileri doldurma iş yüklerini
etkileşimli isteklerden ayırın ve paylaşılan kotaları koruyun.

## Sınırları sınama ve kanıt

Sentetik gözlem üreticisini denetiminizdeki bir ileti aracısıyla değiştirin, ancak
sınırlandırılmış araç arayüzünü koruyun. Yinelenen ve sırası bozulmuş olayları, tüketici
arızasını, süresi dolmuş bir imleci, iptali ve dolu bir dahili kuyruğu sınayın. Uçtan uca olay yaşını
ve istek gecikmesini ölçün.

Yerel örnek MCP sınırını sınar; canlı
Kafka/veya Pulsar bağlantısını, kalıcı yeniden oynatmayı, bulut dağıtımını, verimi ya da
eksiksiz bir olay işleme platformunu kanıtlamaz. Bunları sağlanan ileti aracılarıyla sınayın.

Hata izleri bellek içi aktarımlar ve sahte bir saat kullanır. Bunlar gerçek bir ağ kesintisini, Streamable HTTP yanıt akışının
ilerleme sırasında yarıda kesilmesini veya C
Tasks laboratuvarını göstermez.# Tasks laboratuvarı.

## Kontrol ve özet

Bir araç çağrısının ilerleme akışı, kalıcı bir ileti aracısı aboneliği midir?
Hayır. Bu akış ilgili isteğe aittir; kalıcı yeniden oynatma ve kontrol noktaları ayrı
uygulama ve ileti aracısı konularıdır. Yerel örnek, sınırlandırılmış bir
sentetik toplu iş işler; canlı olayları değil.

Bir sunucu sizin `tasks/cancel`isteğinizi onayladı. İş durdu mu? Mutlaka
değil. İptal iş birliğine dayalıdır; dolayısıyla sonuç önemliyse yoklamaya devam edin. Dinleme akışınız kesilirse yeniden dinleyin ve tekrar okuyun: yeni
akış kaçırdığınız olayları yeniden oynatmaz.
akış kaçırdığınız olayları yeniden oynatmaz.

## Sırada ne var

**Önceki:** [web araması](../web-search-mcp/README.md) ·
**Sonraki:** [gerçek zamanlı web araması](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->