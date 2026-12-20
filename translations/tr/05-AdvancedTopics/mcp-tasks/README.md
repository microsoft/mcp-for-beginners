# Tasks uzantısı: promise değil, görev döndürme

Bu ders şunları hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bazı araç çağrıları, istemcinin beklemesi gerekenden uzun sürer. Tasks
uzantısıyla sunucu bir `tools/call` sonuç yerine görev tanıtıcısıyla yanıt verebilir
İstemciniz bu tanıtıcıyı kaydeder, bağlantıyı keser ve daha sonra tekrar sorar.
Yeniden başlattıktan sonra da tekrar sorabilir.

Bir görevi vestiyer fişi gibi düşünebilirsiniz. Paltonuzu verip gişede beklemek
yerine bir fiş alırsınız. Ayrılabilir, yalnızca fişle geri dönebilir ve
paltonuzun hazır olup olmadığını sorabilirsiniz. Ancak fiş paltonun size ait olduğunu
kanıtlamaz; görevli yine de kim olduğunuzu kontrol eder.

> [!IMPORTANT]
> Tasks resmî bir MCP **uzantısıdır**, çekirdek protokolün parçası değildir.
> [Uzantılara genel bakış](https://modelcontextprotocol.io/extensions/overview)
> onu **Beta**, olarak, Core aşamasına giden yolda listeler (2026-12-04 tarihinde kontrol edildi; sayfa
> aşamaya geçiş için tarih vermiyor). İstemciler ve sunucular bunu yalnızca
> üzerinde anlaştıktan sonra kullanır. Python SDK 2.3.0'da yerleşik bir Tasks uygulaması yoktur.
> Yalnızca 2025-11-25 tarihli eski deneysel görev türleri bulunur. Bu laboratuvar
> uzantının kablo protokolü sözleşmesini, SDK'nın uzantı
> kancalarını kullanarak kendisi uygular: `Extension` ve `MethodBinding` sunucu tarafında; `ClientExtension`
> ve `ResultClaim` istemci tarafında.

## Öğrenme hedefleri

- Her istek için `io.modelcontextprotocol/tasks` kullanımını etkinleştirin ve bir
  sunucunun, etkinleştirmemiş bir istemci için hiçbir zaman Tasks kullanmadığını gösterin.
- Tek bir araçtan gelen her iki sonuç biçimini de işleyin: anında dönen bir `CallToolResult` ve
  bir `CreateTaskResult` ile birlikte `resultType: "task"`.
- Bir görev tanıtıcısını kaydedin, istemciyi ve sunucuyu yeniden başlatın, ardından aynı
  tanıtıcıyı kullanarak görevi `tasks/get`.
- sunucunun önerdiği `pollIntervalMs`aralığa uyup sunucu bir aralık önermediğinde jitter içeren
  bekleme süreli artan geri çekilmeye geçerek tamamlanana kadar yoklayın.
- Görevin devam ederken istediği girdiyi `tasks/update`.
- Terminal sonuçları ve hataları okuyun; `tasks/cancel` değerini bir istek
  garantisi değil, talep olarak değerlendirin.
- Görev tanıtıcısına farklı bir çağıranın erişimini engelleyin.
- Yalnızca Tasks için değil, tüm
  uzantılar için SEP-2133'teki genel uzantı anlaşma kurallarını uygulayın.

## Ön koşullar

Şunları tamamlayın: [durumsuz istekler](../../03-GettingStarted/17-stateless-core/README.md),
[çok turlu istekler](../../03-GettingStarted/18-multi-round-trip/README.md),
ve [gelişmiş protokol özellikleri](../mcp-protocol-features/README.md).
Çok turlu istekler dersi, `inputRequests` ve `inputResponses`kavramlarını açıklar;
Tasks bunları yeniden kullanır.

| Dil | Çalışma zamanı | Sabitlenmiş SDK | Talimatlar |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python çözümü](solution/python/README.md) |

Bulut kaynaklarına veya model kimlik bilgilerine gerek yoktur. Demo,
stdio aktarımını kullanır. Testler ayrıca sunucuyu Streamable HTTP üzerinden,
bellekte ve iki demo çağıranla çalıştırır. Yaklaşık 60-75 dakika ayırın.

## Görevi ne zaman kullanmalı?

Çeşitli MCP özellikleri “bu biraz zaman alacak” durumuyla ilgilenir. Ancak farklı
soruları yanıtlarlar.

| Mekanizma | Yanıtladığı soru | Ne kadar sürer? |
| --- | --- | --- |
| İlerleme bildirimleri | “Bu istek nasıl gidiyor?” | Yalnızca isteğin yanıt akışı açıkken. Bkz. [gelişmiş protokol özellikleri](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Abonelikler | “Katalog değiştiğinde bana haber ver.” | Yalnızca bir `subscriptions/listen` akış açıkken. Bkz. [abonelikler](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | “Daha sonra tekrar soracağım.” | Sunucu görevin durumunu saklar; bu nedenle görev, TTL süresi dolana kadar bağlantı kesilse bile devam eder. |
| İdempotensi anahtarı veya işlem anahtarı | “Bunu zaten yaptın mı?” | Uygulamanız anahtarı sakladığı sürece. Bu, MCP özelliği değil, uygulama tasarımı tercihidir. |

İdempotensi anahtarı, yeniden denenen bir çağrının yan etkinin tekrarlanmasını önler. Bir aracın
metin olarak döndürdüğü iş kimliği, sıradan bir sonuçtaki içerikten ibarettir. Her iki
durumda da genel bir MCP istemcisi sonucu yoklayamaz ve sunucu hiçbir zaman
döndürmez `resultType: "task"`. Tasks ile protokolün kendisi
tanıtıcıyı, yoklama yöntemini, girdi alışverişini ve terminal durumları tanımlar; böylece
uzantıyı destekleyen her istemci görevi takip edebilir.

## Bir uzantı üzerinde anlaşma

Hangi uzantıyı kullanırsanız kullanın, uzantılar aynı kurallara uyar.
[Sürüm oluşturma sayfası](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
şöyle der:

- Uzantı tanımlayıcıları **MUST** şu `_meta` anahtar adlandırma kurallarına uymalı ve
  zorunlu bir öneke sahip olmalıdır. Tek başına kullanılan `tasks` gibi bir tanımlayıcı geçerli değildir.
- Taraflardan biri bir uzantıyı destekliyor, diğeri desteklemiyorsa, destekleyen
  taraf **MUST** ya çekirdek protokol davranışına geri dönmeli ya da isteği uygun bir hatayla
  reddetmelidir.
- Uzantılar **SHOULD** beklenen geri dönüş davranışlarını belgelendirmelidir.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) şunu da ekler:
satıcı öneki **SHOULD** tersine çevrilmiş bir alan adı olmalıdır; örneğin
`io.modelcontextprotocol` veya `com.example`. Resmî uzantılar
`io.modelcontextprotocol` öneki kullanır.

2026-07-28 sürümünde el sıkışma yoktur; bu nedenle anlaşma her istekte gerçekleşir.
İstemci, uzantıyı isteğin `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

bölümünde bildirir. Sunucu aynı tanımlayıcıyı `capabilities.extensions` altında
sonuç `server/discover` bölümünde duyurur. Değer `{}` “destekleniyor, ayar yok” anlamına gelir.

Bu laboratuvar geri dönüş davranışını şöyle belgelendirir:

| İstemci Tasks'ı bildirmez ve ... çağrısı yapar | Sunucu... | Nedeni |
| --- | --- | --- |
| `generate_report` | Raporu eşzamanlı olarak çalıştırır ve sıradan, tamamlanmış bir sonuç döndürür. | Çekirdek davranışa geri dönmek işe yarar; dolayısıyla sunucu sorunsuz biçimde basitleştirilmiş davranışa geçer. |
| `generate_report` ile `require_approval: true` | hatası döndürür `-32021` ile `data.requiredCapabilities.extensions`. | Devam ederken onay almak için görev gerekir; bu nedenle sunucu isteği reddetmelidir. |
| `tasks/get`, `tasks/update`, veya `tasks/cancel` | hatası döndürür `-32021`. | Tasks belirtimi, uzantıyı bildirmemiş istemciler için bunu zorunlu kılar. |

SDK önek kuralını da uygular. Bir `Extension` alt sınıfını
önek içermeyen bir tanımlayıcıyla tanımlamak, Python `TypeError` sınıfı okur okumaz
hatası verir.

## Bir görev nasıl çalışır?

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

Görev her zaman beş durumdan birindedir.

| Durum | Terminal mi? | İçerdiği `tasks/get` şey |
| --- | --- | --- |
| `working` | Hayır | `pollIntervalMs` sunucu bir tane önerdiğinde |
| `input_required` | Hayır | `inputRequests`, bekleyen tüm istekleri tutar |
| `completed` | Evet | `result`, özgün isteğin sonucu; `isError: true` |
| `failed` | Evet | `error`, görevi sonlandıran JSON-RPC hatası |
| `cancelled` | Evet | Ek bir şey yok |

## Laboratuvarı çalıştırın

Şunu kurun: [Python çözümü](solution/python/README.md); ardından bunu şu konumdan çalıştırın:
`solution/python`:

```powershell
python -W error client.py
```

İstemci, stdio üzerinden üç ayrı sunucu süreci başlatır. Üçü de
aynı SQLite dosyasını kullanır. Şuna benzer bir çıktı görürsünüz:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| Çıktı | Gösterdiği şey |
| --- | --- |
| `protocolVersion` | İstemci ve sunucu 2026-07-28 sürümünü kullandı. |
| `withoutExtension` | Etkinleştirme olmadan aynı araç sıradan bir sonuç döndürdü. Görev oluşturulmadı. |
| `approvalWithoutExtension` | Görev olmadan tamamlanamayacak bir çağrı şu yanıtla reddedildi: `-32021`. |
| `handle` | Etkinleştirme sonrasında sunucu bir görev tanıtıcısı döndürdü. İstemci bunu kaydedip bağlantıyı kesti. |
| `input requested` | Yeni bir sunucu süreciyle iletişim kuran yeni bir istemci, kaydedilmiş tanıtıcıyı yokladı ve görevin onay beklediğini gördü. |
| `resumed` | Onaydan sonra görev aynı rapor metniyle tamamlandı. |

### Kablo izini inceleyin

Streamable HTTP üzerinden yapılan bir çalıştırmanın kaydı şurada bulunur:
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Kayıt sekiz alışveriş gösterir: `server/discover`, bir `tools/call` döndüren
görev, dört `tasks/get` yoklama, bir `tasks/update`ve son `tasks/get`.
Her istek şunu taşır: `io.modelcontextprotocol/protocolVersion: 2026-07-28`
içinde `_meta`. Görev kimlikleri `<taskId>`ile değiştirilmiştir. İşte görevin girdi beklediğini bulan yoklama:
girdi bekliyor:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

Bu alıntıda birkaç alan, örneğin `createdAt`, `ttlMs`,
elicitation'ın `requestedSchema`ve sunucunun `_meta`gibi alanları gösterilmemiştir. Şuna dikkat edin:
`tasks/get` sonuç şunu kullanır: `resultType: "complete"`. Yalnızca `CreateTaskResult`
öğesinden gelen `tools/call` şunu kullanır: `"task"`.

Kaydedilmiş izi denetlemek için şunu çalıştırın: `python -W error wire_trace.py --check`
şuradan `solution/python`.

## Kuralları öğrenin

Bu kurallar, tabloda aksi belirtilmedikçe
[Tasks belirtiminden](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
alınmıştır. Anahtar sözcükler belirtimdekiyle birebir aynıdır.

| Kural | Anahtar sözcük | Laboratuvarda görüldüğü yer | Kaynak |
| --- | --- | --- | --- |
| Sunucu, istekte uzantıyı belirtmemiş bir istemciye `CreateTaskResult` döndürür | **MUST NOT** | `intercept_tool_call` önce istekte bildirilen uzantıları denetler. | [Yetenek anlaşması][spec-negotiation] |
| Sunucu, kendi takdirine bağlı olarak istek başına `CreateTaskResult` döndürür | **MAY** | `word_count` her zaman hemen yanıt verir. `generate_report` bir görev döndürür. | [Yetenek anlaşması][spec-negotiation] |
| Uzantıyı bildiren istemci, her iki biçimi de işlemeye hazırdır: `CallToolResult` veya `CreateTaskResult` | **MUST** | `TasksClientExtension` iddiasında bulunur `resultType: "task"`. | [Yetenek anlaşması][spec-negotiation] |
| Görev kullanmadan, uzantıyı bildirmeyen bir istemciye hizmet veremeyen sunucu `-32021` döndürür ve uzantının adını belirtir | **MUST** | `require_approval` etkinleştirme olmadan | [Yetenek anlaşması][spec-negotiation] |
| `resultType` şurada bulunur: `"task"` üzerinde `CreateTaskResult` ve başka hiçbir sonuçta bulunmaz | **MUST**, **MUST NOT** | Tanıtıcılar şunu kullanır: `"task"`. `tasks/*` sonuçlar şunu kullanır: `"complete"`. | [Polimorfik sonuçlar][spec-polymorphic] |
| Sunucu, `CreateTaskResult` yalnızca görev kalıcı olarak oluşturulduktan sonra döndürür | **MUST NOT** | Tanıtıcı döndürülmeden önce SQLite ekleme işlemi tamamlanır. | [Görev oluşturma][spec-creation] |
| İstemciler, görev sırasında değişebilen `pollIntervalMs`değerine uyar | **SHOULD**, **MAY** | `TaskClient.wait` en güncel aralığı kullanır: çalışma sırasında 250 ms, girdi beklerken 1000 ms. | [Görev yoklama][spec-polling] |
| İstemciler, yeniden başlatmanın ardından yoklamaya devam edebilmek için görev kimliklerini kalıcı olarak saklar | **SHOULD** | `save_handle` ve `load_handle` | [Görev yoklama][spec-polling] |
| İçin `input_required`, `inputRequests` bekleyen tüm istekleri içerir | **MUST** | `tasks/get` şunu döndürür: `approval-1` yanıtlanana kadar | [Görev yoklama][spec-polling] |
| İstemciler her `inputRequests` girdisini, karşılık gelen bağımsız isteğe eşdeğer olarak ele alır | **MUST** | Varsayılan yanıt politikası olan `decline_all`, bir kişinin incelemediği her şeyi reddeder. | [Görev güncelleme istekleri][spec-update] |
| Her `inputRequests` anahtarı görev süresi boyunca benzersizdir | **MUST** | `approval-1` yalnızca bir kez gönderilir. İstemci her anahtarı bir kez yanıtlar. | [Görev güncelleme istekleri][spec-update] |
| Bir sunucu onaylar `tasks/update` boş bir sonuçla ve bekleyen olmayan anahtarları yok sayar | **ZORUNLUDUR**, **ÖNERİLİR** | Bilinmeyen ve yinelenen anahtarlar onaylanır ancak hiçbir etkileri olmaz. | [Görev güncelleme istekleri][spec-update] |
| İptal işlemi `tasks/cancel`ile yapılır, asla `notifications/cancelled` | **YAPILMAMALIDIR** | `TaskClient.cancel` | [Görev iptali][spec-cancel] |
| İptal onayından sonra durum `working` olarak kalabilir ve şu durumdan farklı bir durumda sona erebilir: `cancelled` | **OLABİLİR** | Çalışan bir görev bir sonraki adımında durur. Tamamlanmış bir görev `completed`. | [Görev iptali][spec-cancel] |
| `failed` bir araç sonucu için asla kullanılmaz; araç sonucu `isError: true`içerir. Başarısız bir görev `error`içerir ve şunu içermelidir: `statusMessage` | **YAPILMAMALIDIR**, **ZORUNLUDUR**, **ÖNERİLİR** | Reddedilen bir onay isteği `completed` ile birlikte `isError`içerir. Oluşturucu hatası `failed` ile birlikte `-32603`. | [Görev yürütme hataları][spec-exec-errors] |
| Streamable HTTP üzerinde istemci `Mcp-Name` olarak ayarlar `params.taskId` için `tasks/get`, `tasks/update`ve `tasks/cancel` | **ZORUNLUDUR** | İstek modelleri `name_param = "taskId"`olarak ayarlar; bu nedenle SDK üst bilgiyi doldurur. | [Yönlendirme üst bilgileri][spec-routing] |
| Geçersiz veya bilinmeyen bir `taskId` şunu döndürür `-32602` | **ZORUNLUDUR** için `tasks/get`, **ÖNERİLİR** güncelleme ve iptal için | Üç yöntemin tümü şunu döndürür: `-32602` "Failed to retrieve task: Task not found". | [Protokol hataları][spec-protocol-errors] |
| Uzantıyı bildirmeyen bir istemci `tasks/get`, `tasks/update`veya `tasks/cancel` alırsa `-32021` | **ZORUNLUDUR** | `_load` SDK'nin `require_client_extension`. | [Protokol hataları][spec-protocol-errors] |
| Görev kimliklerinde, üçüncü bir tarafın bunları tahmin edemeyeceği kadar entropi vardır | **ZORUNLUDUR** | `secrets.token_urlsafe(32)` | [Güvenlik konuları][spec-security] |
| Bir sunucu her görev isteğinin kimliğini doğrular ve yetkilendirir | **ZORUNLUDUR** | Her görev, sahibiyle birlikte saklanır ve yalnızca o sahibin görevleri yüklenir. | [Güvenlik konuları][spec-security] |
| TTL süresinden sonra bir sunucu görevi `failed` olarak işaretleyebilir ve silebilir | **OLABİLİR** | Laboratuvar, süresi dolmuş bir görevi siler ve şunu döndürür: `-32602` "Task has expired". | [Görev sorgulama][spec-polling] |
| HTTP üzerinde bir sunucu, gövdeyle eşleşmeyen bir `Mcp-Name` üst bilgisini HTTP 400 ile reddeder ve `-32020` | **ZORUNLUDUR** (çekirdek) | `check_routing_header` | [Streamable HTTP sunucu doğrulaması](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Bu laboratuvarda uygulama

Bu tercihler spesifikasyon gereksinimleri değildir. Bunlar, mühendislik uygulamalarıdır ve
laboratuvarı daha güvenli hâle getirir veya izlemeyi kolaylaştırır.

- **Başka bir çağıranın görevi için aynı hata.** Spesifikasyon, her görev isteğinde bir
  yetkilendirme denetimi yapılmasını gerektirir ancak yanlış çağıran için bir hata tanımlamaz. Laboratuvar,
  eksik bir görev için verilenle aynı `-32602` "Task not found" hatasını döndürür; böylece bir çağıran, başka birinin görevinin
  var olup olmadığını
  öğrenemez.
- **Rastgele sapmalı bekleme.** Sunucu bir aralık önerdiğinde istemci
  bu süreye ek olarak %10'a kadar rastgele bir sapma kadar bekler; bu, çok sayıda
  istemcinin isteklerini zamana yayar. Öneri yoksa bekleme süresi 1 saniyeden başlar ve en fazla 30
  saniyeye çıkar.
- **`Mcp-Name` için doğrulama `tasks/*`.** Çekirdek üst bilgi tablosu şunu listeler:
  `Mcp-Name` yalnızca `tools/call`, `resources/read`ve `prompts/get`için; SDK de yalnızca bu yöntemleri denetler. Tasks spesifikasyonu istemcilerin
  göndermesini gerektirdiğinden
  yönlendirme için `Mcp-Name` laboratuvar, çekirdek Sunucu Doğrulama
  kuralını `tasks/*` için de uygular; böylece yönlendiriciyle sunucu, isteğin
  hangi görev için olduğu konusunda hiçbir zaman uyuşmazlığa düşmez.
- **Tembel bir işçi.** Simüle edilen rapor, görevin her
  yüklenişinde saate bağlı olarak bir adım ilerler. Bu, testlerin belirleyici olmasını sağlar.
  Gerçek bir sunucu işi arka planda veya bir kuyrukta yürütür.
- **SQLite depolaması.** Bir görevin yeniden başlatma sonrasında da varlığını sürdürdüğünü kanıtlamak için SQLite yeterlidir.
  Birden fazla sunucu örneği içeren bir dağıtım, paylaşımlı depolamaya
  veya görevi tutan örneğe göre `Mcp-Name` yönlendirmeye ihtiyaç duyar.
- **stdio üzerinde yerel bir asıl.** stdio'da kimlik doğrulama yoktur; bu nedenle her
  stdio görevi yerel kullanıcıya aittir. HTTP üzerinden görevler, kimliği doğrulanmış
  çağırana aittir.
- **Sabit demo belirteçleri.** HTTP testleri şunları kabul eder: `alice-token` ve
  `bob-token`. Gerçek bir sunucu, yetkilendirme sunucusunun
  verdiği belirteçleri doğrular.

> [!WARNING]
> Görev kimliği, çağıranın görevi görme iznine sahip olduğunun kanıtı değildir. Spesifikasyon,
> sunucunun kendi depoladığı durum için görev kimliklerini taşıyıcı belirteçler olarak kullanmasına izin verir ancak
> yine de her görev isteğinde kimlik doğrulama ve yetkilendirme denetimi
> yapılmasını gerektirir. Her görevi oluşturan çağırana bağlayın.

## Sunucuyu anlama

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) tek bir uzantı sınıfı tanımlar.
`intercept_tool_call` SDK'nin olağan araç işleme adımından önce çalışır; böylece
sonuç biçimini seçebilir:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` kaydeder `tasks/get`, `tasks/update`ve `tasks/cancel` olarak
`MethodBinding` SDK'nin yalnızca protokol sürümünde sunduğu nesneler
2026-07-28. Her görev yöntemi görevi aynı sırayla yükler:

1. Şunun `Mcp-Name` ile eşleştiğini denetle `params.taskId` HTTP üzerinde.
2. Bu isteğin uzantıyı bildirdiğini denetle.
3. Görevi yalnızca sahibi olan çağıran için yükle.
4. TTL süresi dolmuşsa görevi sil ve bir hata döndür.
5. Simüle edilen işi geçerli zamana kadar ilerlet.

`tasks/cancel` yalnızca niyeti kaydeder. Çalışan bir görev bir sonraki
adım sınırında durur. Girdi bekleyen bir görevde devam eden iş yoktur; bu nedenle hemen
iptal edilir. Zaten sona ermiş bir görev, terminal durumunu korur.

Laboratuvar, `tasks/result` veya `tasks/list`uygulamaz. Bunlar
eski deneysel görevler API'sine aittir ve uzantıda bulunmaz.

## İstemciyi anlama

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) bir görevi kullanmanın iki yolunu sunar.

- **Şeffaf.** `TasksClientExtension` uzantıyı bildirir ve
  sonuçları `resultType: "task"`. `Client.call_tool` kullanarak talep eder, ardından görev için
  yoklama yapar ve nihai `CallToolResult`sonucu döndürür; böylece kodunuz,
  görev kullanılmayan bir çağrıdakiyle aynı görünür.
- **Açık.** `session.call_tool(..., allow_claimed=True)` ham
  tanıtıcıyı döndürür. Bunu kaydedin ve daha sonra `TaskClient.wait`yöntemine iletin; bu yöntem yoklama yapar,
  her girdi isteğini bir kez yanıtlar ve terminal durumu döndürür.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` terminal bir görevi şuna dönüştürür: `tools/call` şunu
döndürmüş olur. Şunu yükseltir: `MCPError` için `failed` ve `TaskCancelledError` için
`cancelled`.

> [!NOTE]
> Demo, kullanıcı olmadan çalışabilmesi için girdi isteğini otomatik olarak onaylar.
> Gerçek bir ana bilgisayarda, doğrudan bir
> istekte yapacağınız gibi bilgi istemeyi kullanıcıya gösterin. Bir görev, `elicitation/create` daha yüksek güven düzeyine sahip bir kanal değildir.

## Davranışı doğrulama

Şu dizinden [`solution/python`](solution/python/README.md)21 testi çalıştırın:
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Testlerin çoğu olumsuz bir durumu da denetler; bu nedenle davranış bozulursa doğru nedenle başarısız olurlar.
şekilde başarısız olur.

| Test | Kanıtladığı şey |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Açık izin verilmediğinde çağrı eksiksiz bir sonuç döndürür ve görev deposu boş kalır. Aynı çağrı, açık izinle bir görev oluşturur. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`ve `tasks/cancel` bildirmeyen bir istemciden gelenler `-32021` döndürür ve uzantının adını belirtir. Reddedilen iptal isteğinin etkisi olmaz. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Görev olmadan çalışamayan bir çağrı reddedilir ve görev oluşturulmaz. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` uzantıyı 2026-07-28 tarihinde duyurur. Öneksiz bir tanımlayıcı reddedilir. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | İzin veren bir istemci, şundan anında sonuç alır: `word_count` ve şundan bir görev alır: `generate_report`. Geçersiz bağımsız değişkenler görev olarak değil, araç hatası olarak döndürülür. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` bir görevin nihai sonucunu döndürür. |
| `test_task_survives_client_and_server_restart` | Aynı SQLite dosyasını kullanan yeni bir sunucu ve yeni bir istemci, kaydedilmiş tanıtıcıyı tamamlanana kadar sürdürür. Kaydedilmiş tanıtıcıda sahip bilgisi bulunmaz. Boş bir depo "Task not found" döndürür. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Sapma kapalı ve sahte saat kullanıldığında istemci, önerilen aralıklar kadar tam süre bekler (girdi beklerken önce 250 ms, ardından 1000 ms). Her `tasks/*` isteği görev kimliğini `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | içinde taşır. Uygulama: sapma yalnızca bekleme süresini artırır ve %10'un altında kalır. Öneri yoksa gecikme iki katına çıkarak 30 saniyeye kadar yükselir. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Yanlış veya eksik bir `Mcp-Name` HTTP 400 döndürür ve `-32020`. Doğru olan görev döndürür. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` yanıtlar `approval-1`ve görev sürdürülerek tamamlanır. Bilinmeyen ve yinelenen anahtarlar yok sayılır. |
| `test_declined_input_completes_with_tool_error_not_failed` | Reddedilen bir onay isteği şu durumda sona erer: `completed` ile `isError: true`ile değil `failed`. |
| `test_completed_task_carries_the_tool_result` | Tamamlanmış bir görev araç sonucunu taşır. Çalışan bir görevde henüz sonuç yoktur. |
| `test_failed_task_carries_the_json_rpc_error` | Başarısız bir görev şunları taşır: `-32603` ve bir durum iletisi. `final_result` bu hatayı yükseltir. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | İptal onayından sonra görev hâlâ `working`durumundadır. Yalnızca `cancelled` bir sonraki adımından sonra sona erer. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Tamamlanmış bir görevi iptal etmek onu `completed`durumunda bırakır. Girdi bekleyen bir görev hemen iptal edilir. |
| `test_different_principal_is_denied_the_handle` | Doğru görev kimliğine sahip başka bir çağıran, üç görev yönteminin tümünden "Task not found" yanıtını alır. Görevin sahibi olan çağıranın görevi yine de tamamlanır. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Bilinmeyen ve süresi dolmuş görev kimlikleri `-32602`döndürür ve süresi dolmuş bir görev silinir. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Kaydedilmiş izde her istekte 2026-07-28 gönderilmiştir. Sürümü düşürme veya eksik bir `Mcp-Name` algılanır. |
| `test_fresh_capture_matches_the_committed_trace` | Yeni bir yakalama, kaydedilmiş iz ile eşleşir. |
| `test_documented_client_resumes_in_new_processes` | `client.py` gerçek alt süreçlerde çalışır, daha önce gösterilen raporu yazdırır ve durum dizinini kaldırır. |

## Sorun giderme

| Belirti | Neden ve çözüm |
| --- | --- |
| `-32021` "Client did not declare required extension" | İstek şunu bildirmedi: `io.modelcontextprotocol/tasks`. Şunu iletin: `extensions=[TasksClientExtension()]` şuna `Client`. Bildirim istek başına yapılır; bu nedenle her görev isteğine eklenmelidir. |
| `-32602` "Failed to retrieve task: Task not found" | Kimlik yanlış, görev başka bir çağırana ait veya sunucu farklı bir `--db` dosyayla başlatılmış. |
| `-32602` "Failed to retrieve task: Task has expired" | Görevin 15 dakikalık TTL süresi doldu. Yeni bir görev başlatın. |
| HTTP 400 ve `-32020` | `Mcp-Name` eşleşmiyor `params.taskId`. Üst bilgiyi sizin için ayarlayan görev isteği modellerini şuradan gönderin: `client.py`. |
| `UnexpectedClaimedResult` | Şunu çağırdınız: `session.call_tool` bir görev sonucu üzerinde, ancak `allow_claimed=True`yok. Şunu kullanın: `Client.call_tool`veya `allow_claimed=True` iletip tanıtıcıyı kendiniz yönetin. |
| `test_fresh_capture_matches_the_committed_trace` SDK yükseltmesinden sonra başarısız oluyor | İz, SDK'nın istemci adını ve sürümünü kaydeder. Şununla yeniden oluşturun `python -W error wire_trace.py` ve farkı inceleyin. |

## Bunun yerine ne geçiyor

2025-11-25 spesifikasyonunda deneysel bir
[görev yardımcı programı](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
temel protokolde. İstek üzerinde bir `task` parametresi, engelleyici bir
`tasks/result` yöntem ve `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) taşıdı
görevleri bu uzantıya taşıdı ve tasarımı değiştirdi:

- Sunucu, her istek için bir görev döndürüp döndürmeyeceğine karar verir. İstemci yalnızca
  bir görevi işleyebileceğini belirtir.
- `tasks/get` nihai sonucu doğrudan döndürür; bu nedenle `tasks/result`.
- Bir `tasks/list`, dolayısıyla bir çağıran başka bir çağıranın
  görevlerini keşfedemez.
- Ara aşamadaki girdi `inputRequests` ve `tasks/update`, çok turlu isteklerle aynı biçimleri
  kullanır.

Uzantı, deneysel sürümle kablo düzeyinde uyumlu değildir. Eski
örnekleri `tasks/result` veya `tasks/list` güncel bir uygulamaya kopyalamayın. Bu laboratuvarın sunucusu her iki yönteme de
Yöntem `-32601` bulunamadı
.

Bu laboratuvar, Tasks paragrafının uygulamalı devamıdır;
[gelişmiş protokol özellikleri](../mcp-protocol-features/README.md#logging-and-extensions),
sayfası Tasks özelliğini özellikle duyurmaz. Diğer Beta uzantıları için bkz.
[Beta uzantıları](../mcp-beta-extensions/README.md).

## Sınırlamalar

Bu bölümler denenmedi. Bunları **DOĞRULANMAMIŞ**.

- Diğer diller. Burada yalnızca Python çözümü belgelenmiştir.
- Gerçek OAuth, TLS ve ağ dinleyicileri. HTTP testleri bellek içi bir
  ASGI aktarımı ve sabit demo belirteçleri kullanır.
- `notifications/tasks` üzerinden `subscriptions/listen`Bir sunucu **YAPABİLİR** iletmeyi
  görev durumunu bu şekilde iletebilir, ancak bu laboratuvar yalnızca sorgulama yapar.
- Şundan daha hızlı sorgulama yapan istemciler için sunucu tarafı hız sınırlaması:
  `pollIntervalMs`.
- Şuna göre yönlendirme `Mcp-Name` birden çok sunucu örneğinde.
- Şu `-32601` yanıtları `tasks/result` ve `tasks/list` kontrol edildi
  bir testle değil, elle gönderilen bir istekle.

## Kaynak bilgileri

- [Tasks uzantısına genel bakış](https://modelcontextprotocol.io/extensions/tasks/overview)
  ve [uzantılara genel bakış](https://modelcontextprotocol.io/extensions/overview),
  Beta aşamasını açıklar. Aşamalar şu belgede tanımlanır:
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks spesifikasyonu ve şeması, şu commit'e sabitlenmiştir: `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  ve
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks uzantısı](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  ve [SEP-2133: Uzantılar](https://modelcontextprotocol.io/seps/2133-extensions).
- Core 2026-07-28 sayfaları:
  [uzantı anlaşması](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [hata kodları](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  ve [Streamable HTTP sunucusu doğrulaması](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (yüklenmiş wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` işleme),
  `mcp/server/request_state.py` (`authenticated_principal`)ve
  `mcp_types/_types.py` (yalnızca 2025-11-25 sürümündeki görev türleri).

Geri dön: [modül öğrenme yolu](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->