# Abonelikler ve değişiklik olayları

Bu ders şunları hedefler: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Yoklama yapmak yerine değişikliklerden haberdar olmayı öğrenin. Bir istemci bir
`subscriptions/listen` akış açar, hangi değişiklikleri önemsediğini belirtir ve
verileri yalnızca sunucu bir değişiklik bildirdiğinde yeniden getirir. Ayrıca
akış sona erdiğinde ne yapacağınızı öğrenirsiniz; çünkü kaçırdığınız olaylar asla yeniden oynatılmaz.

Aboneliği teslimat bildirimi gibi düşünün. Kapınızı sürekli kontrol etmezsiniz.
Mesajı beklersiniz, sonra gidip paketi alırsınız. Telefonunuz kapalıysa,
açıldığında kapınızı bir kez kontrol edersiniz.

## Öğrenme hedefleri

- Bir `subscriptions/listen` bildirim filtresiyle akış açın.
- Onaylanan filtreyi ve abonelik kimliğini kontrol edin.
- Bir `ResourceUpdated` olay geldiğinde kaynağı yeniden getirin ve
  SDK'nın önbelleğe alınmış kopyayı önce neden geçersiz kıldığını anlayın.
- Düzgün bir kapanışı kesilen akıştan ayırt edin.
- Akış sona erdiğinde yeniden dinleyin ve verileri yeniden getirin.
- Dinleme akışını, ilerleme bildiren ayrı bir çağrıdan
  kaydedilmiş bir iletişim izi kullanarak ayırt edin.
- Yanıtı kaybolan bir yazma isteğini, iki kez uygulamadan,
  uygulama düzeyinde bir işlem anahtarı kullanarak yeniden deneyin.

## Ön koşullar

Şunları tamamlayın: [istemci dersi](../02-client/README.md) ve
[durumsuz istekler](../17-stateless-core/README.md).
[Önbellekleme laboratuvarı](../../04-PracticalImplementation/caching/README.md) bu derste kullanılan
`ttlMs` ve `cache_mode`kavramlarını açıklar.

| Dil | Çalışma zamanı | Sabitlenmiş SDK | Talimatlar |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python çözümü](solution/python/README.md) |

Bulut kaynaklarına veya model kimlik bilgilerine gerek yoktur. Laboratuvar yalnızca
stdio aktarımını kullanır. TypeScript ve C# sürümleri burada uygulanmamıştır; bunların
bulunmaması, SDK sınırlaması olduğunun kanıtı değildir.

## Abonelik nasıl çalışır?

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: subscriptions/listen (id: listen-1, resourceSubscriptions: [board://tasks])
    S-->>C: notifications/subscriptions/acknowledged (subscriptionId: listen-1)
    C->>S: tools/call add_task
    S-->>C: notifications/resources/updated (subscriptionId: listen-1)
    S-->>C: tools/call result
    C->>S: resources/read board://tasks
    S-->>C: fresh board
    Note over S: Server shuts down or drains
    S-->>C: subscriptions/listen result (resultType: complete)
```

İstemci, bu filtre alanlarıyla istediği olayları seçer. Hepsi
isteğe bağlıdır; bir alanı belirtmezseniz o olayı almazsınız.

| Filtre alanı | İstemcinin aldığı olay |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` belirtilen URI'ler için |

Abonelikler [belirtimi](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
şu kuralları belirler:

- Sunucu **göndermemelidir** istemcinin istemediği bir bildirim türünü.
- Sunucu **göndermelidir** önce `notifications/subscriptions/acknowledged` .
  Filtre, sunucunun uygulamayı kabul ettiği alt kümedir. İstemci **karşılaştırmalıdır**
  bunu istediği filtreyle.
- Akıştaki her ileti şunu içerir:
  `io.modelcontextprotocol/subscriptionId` içinde `_meta`. Değeri,
  isteğin JSON-RPC kimliğidir. stdio üzerinde istemciler `subscriptions/listen` isteğin JSON-RPC kimliğini kullanarak bildirimleri abonelikleriyle
  **eşleştirmelidir** .
- Bir istemci **birden fazla aboneliği aynı anda** tutabilir.
- Bir aboneliği kendi sonlandıran sunucu **yanıtlamalıdır** özgün
  `subscriptions/listen` isteği bir `complete` sonuçla. Bu, düzgün bir
  kapanıştır.
- stdio üzerinde, yeniden bağlandıktan sonra istemci **yeniden** göndermelidir
  `subscriptions/listen` . Sunucu abonelik durumunu saklamaz.

## Laboratuvarı çalıştırın

Şuradaki [Python çözümü README dosyasını](solution/python/README.md)izleyin. İstemci
sunucuyu bir alt süreç olarak başlatır, ardından:

1. Boş panoyu okur.
2. Şuradaki güncellemeleri dinler: `board://tasks`.
3. Bir görev ekler, olayı bekler ve panoyu yeniden okur.
4. Şunu çağırır: `import_tasks` dinleme akışı
   açık kalırken ilerleme geri çağırmasıyla. İlerleme çağrıyla birlikte gelir; bir değişiklik olayı ise
   dinleme akışına gelir.
5. Şunu çağırır: `drain_subscriptions`; bu, sunucunun tüm
   açık akışları, örneğin bir dağıtım sırasında olabileceği gibi, düzgünce kapatmasını sağlar.
6. Kimse dinlemezken başka bir görev ekler.
7. Yeniden dinler, sonra panoyu iki kez okur: bir kez önbelleğinden, bir kez de
   kullanarak `cache_mode="refresh"`.

Beklenen çıktı; boşluklar daraltılmıştır. Bir panonun `revision` değeri görev
sayısıdır:

```json
{
  "initial_board": {"revision": 0, "tasks": []},
  "first_listen": {
    "subscription_id": "listen-1",
    "honored": {"resourceSubscriptions": ["board://tasks"]}
  },
  "event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_event": {"revision": 1, "tasks": ["Draft the lesson"]},
  "import_progress": [[1.0, 2.0], [2.0, 2.0]],
  "import_event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_import": 3,
  "events_after_close": [],
  "first_stream_end": "graceful",
  "second_listen": {"subscription_id": "listen-2"},
  "cached_board_revision": 3,
  "refetched_board": {
    "revision": 4,
    "tasks": ["Draft the lesson", "Edit", "Publish", "Review the lesson"]
  }
}
```

| Çıktı | Gösterdiği şey |
| --- | --- |
| `honored` | Sunucu filtrenin tamamını kabul etti. İsteğinizle karşılaştırın. |
| `board_after_event` | Panonun `ttlMs` değeri 60 saniyedir, ancak okuma güncel verileri döndürdü. SDK, olayı size iletmeden önce önbelleğe alınmış panoyu geçersiz kıldı. |
| `import_progress` | `[done, total]` şunlardan gelen çiftler `notifications/progress`. Bunlar `import_tasks` çağrıya aittir, aboneliğe değil. |
| `import_event` | Toplu işlem, dinleme akışında tek bir değişiklik olayı üretti. |
| `first_stream_end` | Döngü hatasız sona erdi; yani sunucu akışı bilerek kapattı. |
| `cached_board_revision` | Dördüncü görev, kimse dinlemezken eklendi. Olay gelmediği için önbellek hâlâ 3. sürümü tutuyor. |
| `refetched_board` | Yeniden dinlemeye başladıktan sonra verileri yeniden getirmek, kaçırdığınız değişikliği döndürür. |

## Dinleme akışını çağrı akışından ayırt edin

Abonelik ve ilerleme bildiren bir çağrı ayrı isteklerdir ve her birinin
kendi iletileri vardır. Bunları karıştırmayın:

| Öğrenmek istediğiniz şey | Şununla isteyin | İletiler şunu taşır |
| --- | --- | --- |
| “Pano değiştiğinde bana bildir” | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`; dinleme isteğinin kimliğine eşit |
| “Bu isteğin nasıl ilerlediğini bana bildir” | Şu türdeki herhangi bir istek `_meta.progressToken` | `params.progressToken`; o isteğin gönderdiği belirtece eşit |

Gerçek trafiği görmek için kaydedin. `--record` sunucuyu şunun arkasında çalıştırır:
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py)stdio proxy'si olan; bu proxy
her ileti için bir JSON nesnesi yazar:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Kaydedilmiş bir çalıştırmadan alınan bu alıntı, tek bir
stdio bağlantısında iç içe geçen iki akışı, her ileti tek satıra indirgenmiş olarak gösterir:

```text
client  id=listen-1  subscriptions/listen                      resourceSubscriptions=[board://tasks]
server               notifications/subscriptions/acknowledged  subscriptionId=listen-1
client  id=3         tools/call add_task
server               notifications/resources/updated           subscriptionId=listen-1
server  id=3         result
client  id=6         tools/call import_tasks                   progressToken=6
server               notifications/progress (1 of 2)           progressToken=6
server               notifications/progress (2 of 2)           progressToken=6
server               notifications/resources/updated           subscriptionId=listen-1
server  id=6         result
```

Denetleyici, şu istek dışındaki bir istekte `server/discover` bulunmuyorsa iletişim izini başarısız sayar:
protokol sürümü `2026-07-28`; ayrıca onayda abonelik kimliği yoksa,
bir güncelleme dinleme isteğiyle ilişkilendirilmemişse, ilerleme bildiren
çağrı dinleme kimliğini yeniden kullanıyorsa, ilerleme abonelik kimliği taşıyorsa veya
çağrı hiçbir zaman sonuç döndürmüyorsa da başarısız sayar. Tam bir iletişim izinin son satırı genellikle
açık `listen-2` istek için bir hata olur: `-32000 Connection closed`istemci
dinlemeyi önce sonlandırmadan bağlantıyı kapattı.

Kaydedici her dille çalışır. İstemcinizin başlattığı sunucu komutunun önüne
yerleştirin:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Kaybolan bir yazma isteğini çoğaltmadan yeniden deneyin

2026-07-28 aktarım yöntemleri kaybolan bir yanıtı devam ettirmez. Yanıt hiç
gelmezse istemci isteği yalnızca yeniden gönderebilir ve yeniden deneme, **yeni bir
JSON-RPC kimliğine sahip istektir**. Protokol, istemciye
ilk denemenin zaten çalışıp çalışmadığını bildiremez. Okuma isteğinde bu sorun yaratmaz. Yazma isteğinde ise
değişikliği iki kez uygulayabilir.

`add_task` isteğe bağlı bir `operation_key` 8 ila 128 karakterlik değer kabul eder.
İstemci, yapmayı amaçladığı her değişiklik için bir anahtar oluşturur ve
o değişikliğin her yeniden denemesinde aynı anahtarı gönderir. Sunucu her anahtarın sonucunu kaydeder. Aynı anahtar tekrarlandığında
sonuç döndürülür `Already applied: <original message>` ve yeniden yazma veya
yeniden yayımlama yapılmaz.

Testler kaybolan bir yanıtı taklit eder: kayıt yapan aktarıcı ilk
`add_task` yanıtı düşürür; bu nedenle istemci bir saniye sonra zaman aşımına uğrar ve
`MCPError(-32001, "Request 'tools/call' timed out")`SDK şunu gönderir:
`notifications/cancelled`. Yazma işlemi zaten gerçekleşmiştir. Ardından istemci yeniden dener:

| Yeniden deneme | Sonraki pano | İletişim hattındaki güncellemeler | Yeniden denemenin yanıtı |
| --- | --- | --- | --- |
| Şununla `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Anahtar olmadan | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Python SDK'sı, henüz okumadığınız aynı olayları birleştirir; bu nedenle
> dinleme akışı her iki çalıştırmada da **aynı** tek olayı verdi, ancak sunucu anahtar olmadan iki olay gönderdi.
> Bir olayı değişiklik günlüğü olarak değil, verileri yeniden getirme ipucu olarak değerlendirin.
> Değişiklikleri verilen olaylardan değil, verilerden veya iletişim trafiğinden sayın.

Bunlar protokol kuralları değil, mühendislik uygulamalarıdır:

- Zaman aşımı ve kesilen bağlantılar için aynı anahtarla yeniden deneyin. Kimlik doğrulama veya yetkilendirme hatalarını sessizce yeniden
  denemeyin. Şunu içeren bir araç sonucu,
  `isError: true` çağrının çalıştığı anlamına gelir; körü körüne yeniden denemeyin.
- İptal bir istektir, garanti değildir. Sunucu,
  iptal isteğini görmeden önce yazma işlemini tamamlayabilir. `notifications/cancelled`.
- Bu panonun tek kullanıcısı olduğundan anahtarları pano genelindedir. Gerçek bir hizmet, anahtarları çağırana ve araca göre kapsamlandırır,
  bir saklama süresi sonunda geçerliliklerini sona erdirir ve
  her anahtarı yazma işlemiyle aynı işlem içinde saklar.

## Bir akışın sona ermesinin her yolunu ele alın

Olaylar asla yeniden oynatılmaz; bu nedenle akış nasıl sona ererse ersin kurtarma adımları aynıdır: yeniden dinleyin,
ardından bağımlı olduğunuz her şeyi önbellekteki kopyayı kullanmadan yeniden getirin. Farklı olan tek şey,
akışın sona erdiğini nasıl öğrendiğinizdir.

| Sona erme biçimi | Python SDK'sının yaptığı | Sizin yapmanız gereken |
| --- | --- | --- |
| Düzgün kapanış: sunucu bir `complete` sonuç gönderir | Döngü `async for` normal şekilde sona erer | Hazır olduğunuzda yeniden dinleyin, sonra verileri yeniden getirin |
| Kesilen akış: bağlantı sonuç dönmeden başarısız olur | Döngü bir hata yükseltir `SubscriptionLost` | Gerekirse yeniden bağlanın, yeniden dinleyin, sonra verileri yeniden getirin |
| Kodunuz `async with` bloğundan çıkar | SDK, `subscriptions/listen` isteğini iptal eder | Olaylara hâlâ ihtiyacınız yoksa hiçbir şey yapmayın |
| 1.024'ten fazla okunmamış olay | SDK akışı kaybolmuş olarak sonlandırır ve hata yükseltir `SubscriptionLost` | Olayları zamanında okuyun; yeniden dinleyin ve verileri yeniden getirin |

Bağlantısı kesilmiş bir istemcide `listen()` işlemini tekrar tekrar çağırmayın. Şu
[kesilen bağlantı testi](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) kurtarma sırasını gösterir:
şunu:

1. gözlemleyin `SubscriptionLost` sunucunun aktarım çıktısı son bir
   sonuç `subscriptions/listen` olmadan kapandığında.
2. Görevlerinin temizlenmesi için eski abonelik ve istemci bağlamlarını sonlandırın.
3. Yeni bir **aktarım ve istemci açın.**. Paylaşılan bir yanıt önbelleği hâlâ
   güncel görünen ama aslında eski bir pano içerebilir; yeniden bağlanmak onu güncel hâle getirmez.
4. Yeniden `subscriptions/listen` gönderin ve yeni onayı ve filtreyi kontrol edin.
5. Panoyu `cache_mode="refresh"` kullanarak okuyup kaçırılan değişiklikleri eşitleyin.
6. Sonraki olayları normal şekilde işleyin. SDK her olayı size iletmeden önce eşleşen girdiyi geçersiz kılar; bu nedenle bu okumaların
   gerekmesi gerekmez. `refresh`.

Test, bağlantıyı değiştirirken panoyu bellekte tutar. EOF oluşturmak için
bir SDK bellek akışı aktarımını kapatır; ilk akışa
`SubscriptionLost` eklemez ve düzgün sonlandırma aracını çağırmaz.
Ardından bağlantı kesikken bir değişiklik yapar, kaçırılan olayların yeniden oynatılmadığını
kanıtlar ve kurtarma sonrasında yeni bir güncelleme alır. Bu, deterministik bir
aktarım kaybı testidir; TCP hatası veya alt süreç yeniden başlatma testi değildir.

Üretim ortamındaki bir kurtarma döngüsü bağlantı kesilmesini bildirmeli, sınırlı
bir sapmalı geri çekilme uygulamalı ve iptal isteklerine uymalıdır. Kimlik doğrulama
veya yetkilendirme hatalarını sessizce yeniden denemeyin. Paylaşılan bir önbelleği yeniden kullanmadan önce yetkilendirme bağlamını
yeniden doğrulayın; [önbellek bölümleme](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
yeniden bağlandıktan sonra da geçerlidir.

> [!TIP]
> Yeniden getirme işlemini *yeni* akış onaylandıktan sonra yapın, önce değil. Aksi hâlde yeniden getirme ile onay arasında yapılan bir değişiklik
> kaçırılır.

## Sunucuyu anlayın

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) düşük seviyeli `Server` yapısını kullanır; böylece
dinleme işleyicisine başvuruyu saklayabilir:

- `InMemorySubscriptionBus` olayları tek bir süreç içinde taşır. `add_task`
  bir değişiklik yaptıktan sonra `ResourceUpdated(uri="board://tasks")` üzerinde olaylar yayımlar
  panosunda.
- `ListenHandler(bus)` şunu sunar: `subscriptions/listen`. Şunu gönderir:
  onaylar, olayları her akış için filtreler ve her çerçeveyi
  abonelik kimliğiyle etiketler. `drain_subscriptions` şunun `close()` yöntemini çağırır; bu yöntem
  her akışın düzgünce kapatılmasını başlatır ve bunların tamamlanmasını beklemez.
- Pano sonucu şunları içerir `ttlMs: 60000`. Teslim edilen güncelleme olayları, istemcinin
  önbellekteki kopyasını süresi dolmadan önce geçersiz kılar, ancak kaçırılan olaylar bunu yapamaz. Yeniden dinlemeye başladıktan sonra yenileyin.

`MCPServer` sizin için bir veri yolu ve işleyici oluşturur. Şunlarla bir araçtan yayın yapın:
`await ctx.notify_resource_updated(uri)` veya
`await ctx.notify_tools_changed()`. Şunu ileterek `subscriptions=False` kapatın
`subscriptions/listen` .

Pano ve veri yolu bellektedir: örnek alt sürecini yeniden başlatmak, onun
görevlerini kaybettirir. Bir sunucu yeniden başlatıldıktan sonra durumu kurtarmanız gerekiyorsa kalıcı uygulama depolaması kullanın;
tek başına yeniden bağlanmak verileri kalıcı hâle getirmez.

Bellek içi bir veri yolu yalnızca aynı sürece bağlı istemcilere ulaşır. Yük dengeleyici arkasında
birden çok çoğaltma çalıştırıyorsanız şunu iletin: `MCPServer` veya
`ListenHandler` paylaşılan bir yayınla-abone olma `SubscriptionBus` hizmetiyle desteklenen bir
böylece her çoğaltma her olayı görür.

## Davranışı doğrulayın

Şuradan [`solution/python`](solution/python/README.md), içindeki 14 testi çalıştırın
`test_subscriptions.py`. Gerçek SDK istemcileri kullanırlar ve şunları doğrularlar:

- Onay, bir abonelik kimliği ve istenen filtreyi içerir.
- Bir güncelleme olayı önbelleğe alınmış panoyu geçersiz kılar; böylece sonraki okuma sunucuya ulaşır.
- Abonelik yoksa önbelleğe alınmış pano, TTL süresi dolana
  veya siz yenileyene kadar güncelliğini yitirir.
- Bir olay yalnızca filtresi olayla eşleşen akışlara ulaşır.
- Düzgün bir kapatma döngüyü hatasız bitirir; ikinci bir dinleme yeni bir
  kimlik alır ve yeniden getirme kaçırılan değişikliği döndürür.
- Bir aktarım EOF'u `SubscriptionLost`hatasına yol açar. Yeni bir istemci ve aktarım
  yeni bir kimlikle yeniden dinler, hâlâ önbellekte olan panoyu yeniler, kaçırılan olayların tekrarını almaz
  ve sonraki güncellemeleri normal biçimde alır.
- Şuradaki ilerleme `import_tasks` çağrının ilerleme belirtecini taşır ve hiçbir
  abonelik kimliği taşımaz; değişiklik olayı ise dinleme akışına ulaşır.
- Kaybolan bir yanıttan sonra yapılan yeniden deneme yeni bir JSON-RPC kimliği kullanır. Bir işlem anahtarıyla pano tek bir görev içerir ve aktarımda tek bir güncelleme bulunur. İşlem anahtarı olmadan pano
  iki görev içerir ve aktarımda iki güncelleme bulunur.
  olur.
- İz denetleyici, ilişkilendirilmemiş bir güncellemeyi,
  abonelik kimliği taşıyan ilerlemeyi ve şunu bildiren bir isteği reddeder: `2025-11-25`.
- `add_task` boş bir başlığı ve sekizden kısa bir işlem anahtarını reddeder;
  karakter; `import_tasks` boş bir toplu isteği reddeder.
- Belgelenen istemci, daha önce gösterilen çıktıyı yazdırır ve kaydedilen
  stdio izi denetleyiciden geçer.

## Bunun yerini ne alıyor

`subscriptions/listen` yerini alır `resources/subscribe`,
`resources/unsubscribe`ve bağımsız HTTP GET olay akışının. HTTP'de,
her dinleme isteği kendi yanıt akışını alır ve istemci, bu akışı
kapatarak iptal eder. Daha eski bir protokol sürümünü görüştüğü bir bağlantıda
Python SDK'sı `ListenNotSupportedError` hatasını verir ve sizi eski
`subscribe_resource()` API'sine yönlendirir. Bkz.
[2026-07-28 değişiklik günlüğü](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ve [2026-07-28'de nelerin değiştiği](../../01-CoreConcepts/mcp-2026-07-28.md).

## Kaynak bilgileri

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`ve
  `src/mcp/server/mcpserver/context.py`.
- Aktarım kaybı fikstürü şunu kullanır:
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Abonelikler belirtimi](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Şuraya dön: [modül öğrenme yolu](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->