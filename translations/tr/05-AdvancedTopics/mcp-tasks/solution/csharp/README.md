# C'deki Görevler# (.NET)

Bu ders [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu varyant resmi
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
paketi kullanır; uzantıyı elle yazmak yerine. Önce
[dersin genel görünümünü](../../README.md) okuyun. [Python çözümü](../python/README.md)
tam laboratuvar çalışmasıdır. Bu, daha küçük bir örnektir. İsteğe bağlı etkinleştirmeyi, görev
tanıtıcısını, yoklamayı, iptali ve her görevin onu oluşturan çağırana nasıl bağlanacağını
gösterir.

## Ön koşullar

| Araç veya paket | Sürüm |
| --- | --- |
| .NET SDK | 10.0.404 (hedefi `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Görevler bir uzantıdır, bu nedenle kendi paketinde sunulur. Temel
`ModelContextProtocol` pakette bu uzantı bulunmaz.

## Dosyalar

| Dosya | Ne işe yarar |
| --- | --- |
| `TasksReport.csproj` | Proje ve paket sabitlemeleri. |
| `ReportTools.cs` | Yavaş `generate_report` araç. Görevlerden haberi yoktur. |
| `OwnedTaskStore.cs` | Görevleri oluşturan çağırana bağlayan bir `IMcpTaskStore` sarmalayıcı. |
| `Program.cs` | stdio sunucusu. `AddReportServer` aracı kaydeder ve çağırır `WithTasks(store)`. |
| `SelfTest.cs` | Gerçek SDK'ye karşı, şununla çalıştırılan beş kabul testi: `--self-test`. |

## Kendi kendine testi çalıştırma

Bu dizinde:

```powershell
dotnet run -- --self-test
```

Çıkış kodu `0` yalnızca tüm kontroller başarılı olduğunda olur. Şu çıktıyı bekleyin. Görev kimlikleri
her çalıştırmada farklıdır.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

İlk dört kontrol, Alice ve Bob adlı iki çağıranı bellek içi akışlar üzerinden
bağlar. Her çağıran kendi sunucu örneğini alır, ancak ikisi de tek bir görev
deposunu paylaşır; tıpkı tek bir dağıtımın oturum açmış iki kullanıcısı gibi. Son kontrol bu
programı bir alt süreçte stdio sunucusu olarak başlatır.

Her istemci, `McpClientOptions.ProtocolVersion` sürümüne sabitlenir `2026-07-28`; dolayısıyla
yalnızca daha eski bir sürümü konuşan sunucu çalıştırmayı başarısız kılar. Daha eski bir sürüme
geri dönmez.

## Sunucuyu çalıştırma

olmadan `--self-test`program bir stdio MCP sunucusudur. Bir MCP ana bilgisayarını
ona yönlendirin:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Günlükler stderr'e yazılır; çünkü stdout JSON-RPC mesajlarını taşır.

## Nasıl çalışır

Sunucu, uzantıyı bir kez etkinleştirir:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` uzantıyı duyurur ve `io.modelcontextprotocol/tasks` uzantıyı ve
şunları sunar `tasks/get`, `tasks/update`ve `tasks/cancel`. Varsayılan olarak her araç
görev olarak çalışabilir. Bir çağrı, yalnızca istek bunu etkinleştirdiğinde göreve dönüşür:

- `CallToolAsync` etkinleştirmez; bu nedenle sonuç
  `resultType: "complete"`.
- `CallToolAsTaskAsync` isteğe uzantıyı ekler. Sunucu şunları döndürür:
  bir `CreateTaskResult` içeren `resultType: "task"`, görev kimliği ve yoklama
  aralığı; ardından aracı arka planda çalıştırır.
- `GetTaskAsync(taskId)` şunu döndürür: `working` görev şu duruma ulaşana
  `completed`, `failed`veya `cancelled`kadar. Çağrılar arasında `PollIntervalMs` bekleyin.
- `CancelTaskAsync(taskId)` yalnızca görevin durdurulmasını istediğinizi belirtir. Nihai durumu görmek için
  yoklamaya devam edin. Zaten tamamlanmış bir görev, durumunu korur.
  durumunu korur.

## Görevleri çağırana bağlama

`InMemoryMcpTaskStore` bir görevi kimin oluşturduğunu izlemez. Tek başına, herhangi bir
görev kimliğini öğrenen istemci bu görevi okuyabilir veya iptal edebilir. `OwnedTaskStore`
paylaşılan depoyu her çağıran için bir kez sarmalar:

- `CreateTaskAsync` çağıranı sahip olarak kaydeder.
- `GetTaskAsync` döndürür `null` başka bir çağıranın görevi için. SDK ardından
  şu yanıtı verir: `-32602 Unknown task`, eksik bir kimlik için verilen hatanın aynısı; böylece
  hiç kimse başka çağıranların görev kimliklerini yoklayamaz.
- `SetCancelledAsync` ve `ResolveInputRequestsAsync` aynı hatayı fırlatır
  başka bir çağıranın görevi için.

İptal reddi **bir hata fırlatmalıdır**. SDK 2.4.1'de, `tasks/cancel` işleyicisi
döndürdüğü `bool` yanıtını yok sayar. Ardından `SetCancelledAsync` aynı sunucu örneğinde bulunuyorsa
çalışan işi iptal eder ve her zaman
onaylar. `different caller denied` kontrol, depo çağıranı yok sayarsa veya
fırlatmak yerine `false` döndürürse başarısız olur.

## Sınırlamalar

- **Bellek içi depo.** Görevler yeniden başlatma sonrasında korunmaz.
  [Python çözümü](../python/README.md) yeni bir süreçten görevi
  sürdüren kalıcı bir SQLite deposu gösterir.
- **Çağıran kimliği sabit bir dizedir.** stdio'nun tek bir yerel kullanıcısı vardır; bu nedenle
  sunucu `local:stdio`kullanır. HTTP üzerinden, çağıranı
  kimliği doğrulanmış asıl öğeden türetin. Bu HTTP bağlaması **DOĞRULANMAMIŞ**: bu örnek
  bunu ne uygular ne de test eder.
- **Her iki paketi birlikte yükseltin.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 tam olarak `ModelContextProtocol` 2.4.1 (`[2.4.1]`)bağlıdır; bu nedenle ikisini de aynı sürüme sabitleyin. Yükseltmeden önce
  sürüm notlarını okuyun.
  [Sürüm notlarını](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  yükseltmeden önce okuyun.
- **Önce istemcileri yükseltin.** 2.4.1'den başlayarak Görev sonuçları her zaman
  `ttlMs`içerir ve sınırsız bir yaşam süresi `"ttlMs": null`olarak gönderilir. Görev istemcileri
  2.4.0'da bunu okuyamaz. `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Bu sunucu `DefaultTimeToLive` değerini 15 dakikaya ayarlar, bu nedenle bir sayı gönderir.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->