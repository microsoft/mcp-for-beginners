# C# geçiş kartı

> Bu ders şu hedefi ele alır: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu kartı, bir C# MCP eşini 2025-11-25 sürümünden
resmî C# SDK 2.4.1 ile 2026-07-28'e taşımak için kullanın. Kart, 2.4.0'dan 2.4.1'e yapılan
yamayı, durumsuz HTTP'yi, keşif öncelikli istemcileri, kullanımdan kaldırılan API'leri ve
Tasks uzantısının nerede bulunduğunu kapsar.

## Kitaplığı seçin

- **Resmî SDK.** C# SDK 2.4.1'i .NET SDK 10.0.404 üzerinde kullanın (çalışma zamanı 10.0.15),
  hedefleyerek `net10.0`. C# SDK listesinde 1. Katmandadır
  [SDK listesi](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: barındırma, bağımlılık ekleme ve stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP sunucuları
    (`WithHttpTransport` ve `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 her iki paketle birlikte gelir.
- **Tek paket, her iki sürüm.** Java'nın aksine ayrı bir "modern"
  paket yoktur. Sürümü şu seçenekle belirlersiniz: `ProtocolVersion` sunucuda ve
  istemci seçeneklerinde.

## 2.4.0'dan 2.4.1'e

[2.4.1 sürümü](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
2026-12-04'te yayımlandı. Bu bir serileştirme yamasıdır, protokol değişikliği değildir. Şu
[karşılaştırma görünümü](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
istemcinin keşif veya anlaşma koduna dokunmaz. Üç değişiklik şunlardır:

- **Açıklamalı içerik
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  2.4.0'da, şu öğeyi içeren içerik: `annotations` ve şu öğeyi içeren kaynak bağlantıları: `icons`
  serileştirilemiyordu. İstemci şu yanıtı alıyordu: `-32603` "Bir hata oluştu." 2.4.1
  bu sorunu giderir.
- **Null özellikler
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Varsayılan serileştirici seçenekleri artık şunları yazar: `null` kullanıcı tanımlı özellikleri,
  içinde `structuredContent` ve istemcilerin gönderdiği araç bağımsız değişkenlerinde. Protokol
  türleri null üyeleri yine dışarıda bırakır. Bir Tasks sunucusu artık her zaman şunu yazar: `ttlMs`
  (`null` sınırsız anlamına gelir), ve 2.4.0 Tasks istemcisi şunu okuyamaz:
  `"ttlMs": null`. Önce Tasks istemcilerini yükseltin veya depoya sonlu bir değer verin
  `DefaultTimeToLive`.
- **Örnekleme medyası
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Örnekleme görüntüsü ve ses verileri artık iki kez base64 kodlanmıyor.

Bu değişikliklerin hiçbiri dersin örneklediği çağrıları etkilemez. Her C# örneği
ile oluşturuldu `0 Warning(s)` ve `0 Error(s)` ile derlendi; her iki
sürümde de test takımını geçti. Şuradaki sözleşme kontrolleri
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) iki
düzeltmeyi kanıtlar. 2.4.0'da doğru nedenle başarısız olurlar:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Sunucu: durumsuz HTTP varsayılandır

`HttpServerTransportOptions.SessionMode` varsayılan olarak
`HttpServerSessionMode.Stateless` 2026-07-28 itibarıyla (SEP-2567). `Stateless` şudur:
üzerinden sunulan bir kolaylık özelliği `SessionMode`: `Stateless = true` seçer
`HttpServerSessionMode.Stateless`. Ders örnekleri bunu açıkça ayarlar, böylece
niyet anlaşılır:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28 istekleri | `initialize` istemciler |
| --- | --- | --- |
| `Stateless` (varsayılan) | Her istek ayrı ayrı sunulur. Yok `Mcp-Session-Id`; GET, DELETE ve `/sse` kapalıdır. | Oturum yoktur; her istek tek başına ele alınır. |
| `Stateful` | Şu yanıtla reddedilir: `-32022`, böylece çift yollu bir istemci daha düşük sürüme geçer. | Bir oturum açar. |
| `StatefulForInitializeClients` | Aynı uç noktada her istek için sunulur. | Bir oturum açar. İstemcileri kademeli olarak taşımak için bunu kullanın. |

Durumsuz mod, sunucudan istemciye istek gönderemez. Bunun yerine çok turlu
istekleri (`input_required`) kullanın; bkz.
[18. ders](../../18-multi-round-trip/README.md). Yalnızca oturumlarla
anlamlı olan seçenekler (örneğin `IdleTimeout`, `MaxIdleSessionCount`ve
`EventStreamStore`), artık şu nedenle eskidir: `MCP9006`.

`McpServerOptions.ProtocolVersion` sunucunun neyi kabul edeceğini belirler:

- `null`: beş sürümün tümü. İstemciler istedikleri sürümü `initialize` alır
  ya da `2025-11-25`. Keşif yapan istemciler şu sürümü alır: `2026-07-28`.
- `"2026-07-28"`: sunucu şu isteği reddeder: `initialize`.
- Daha eski bir değer: sunucu, istek başına metadata için 2026-07-28'i reddeder.

## İstemci: önce keşif, ardından geri dönüş

`McpClientOptions.ProtocolVersion` anlaşmayı denetler:

- **`null` (varsayılan).** İstemci 2026-07-28'i tercih eder ve şu şekilde yoklama yapar:
  `server/discover`. Yoklama hata verirse veya zaman aşımına uğrarsa şu sürüme geri döner:
  `initialize` el sıkışma ve sunucunun sunduğu bir sürüme geçer.
- **`"2026-07-28"`.** Bu, hem istenen hem de en düşük sürümdür.
  İstemci hiçbir zaman geri dönüş yapmaz; bunun yerine şunu fırlatır: `McpException` . Her
  istek şunu taşır: `io.modelcontextprotocol/protocolVersion` içinde `_meta`.
- **Şu gibi daha eski bir sürüm: `"2025-11-25"`.** İstemci yoklamayı atlar
  ve şunu kullanır: `initialize`.

Yoklama şu kadar bekler: `DiscoverProbeTimeout`, varsayılan olarak 5 saniye. Soğuk başlatılan bir
stdio alt süreci (örneğin `dotnet` yoğun bir derleme aracısında DLL yüklenmesi) bu süreyi aşabilir
. Ardından sabitlenmiş bir istemci "Sunucu istenen
protokol sürümü '2026-07-28'i desteklemiyor" hatasını fırlatır; sabitlenmemiş bir istemciyse sessizce şu sürüme döner:
`initialize`. Soğuk başlatılan eşler için zaman aşımını artırın:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Bu, 2.4.1 doğrulanırken yaşandı. Aynı anda birkaç test takımı çalışırken,
17. ve 18. derslerdeki stdio SDK istemci testleri bu hatayla başarısız oldu. Tek
başlarına çalıştırıldıklarında her iki test takımı da iki kez geçti.

## Kullanımdan kaldırılan API'ler derleme zamanında uyarı verir

Roots, sampling ve logging aynı tanılama `MCP9005`mesajını paylaşır. Mesaj şöyledir:
"The *özelliği* özelliği 2026-07-28 belirtim sürümü itibarıyla kullanımdan kaldırılmıştır
ve gelecekteki bir sürümde kaldırılabilir. Daha fazla bilgi için SEP-2577'ye bakın."
Etkilenen üyeler:

- Roots: `McpClientHandlers.RootsHandler` ve `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, ikisi de `McpServer.SampleAsync`
  aşırı yüklemeleri, `McpServer.AsSamplingChatClient`ve
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Her uyarıyı bir geçiş görevi olarak ele alın. Uyarıyı bastırmak yerine sunucudan istemciye istekleri
çok turlu isteklere taşıyın. Eski eşler için bir çağrıyı
korumanız gerekiyorsa, yalnızca o çağrının çevresinde `MCP9005` bastırın. Aranacak diğer
kullanımdan kaldırılmış API'ler: `MCP9004` (eski SSE), `MCP9006` (yalnızca oturumlara özgü
HTTP seçenekleri)ve `MCP9007` (`AuthorizationRedirectDelegate`; şunu kullanın:
`AuthorizationCallbackHandler`). Tanılama
[listesine bakın](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Bu depodaki C# örnekleri uyarı olmadan derlenir; dolayısıyla hiçbiri
bu API'leri çağırmaz.

## Tasks ayrı bir pakettir

Tasks uzantısı şu şekilde yayımlanır:
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Paketinin tam olarak şu bağımlılığı vardır: `ModelContextProtocol [2.4.1]`, bu nedenle ikisini de
birlikte yükseltin. Deneysel olarak işaretlenmemiştir.

- Sunucu: `WithTasks(store)` şunu duyurur: `io.modelcontextprotocol/tasks` ve
  şunu sunar: `tasks/get`, `tasks/update`, ve `tasks/cancel`.
- İstemci: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, ve
  `CallToolWithPollingAsync`.

Kendiniz kapatmanız gereken iki boşluk:

- `InMemoryMcpTaskStore` bir görevi çağıranına bağlamaz.
- Şu `tasks/cancel` işleyici, depo
  isteği reddetse bile isteği onaylar. Bir iptal isteğini reddetmek için deponun hata fırlatması gerekir.

Şu [C# Tasks örneği](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
isteğe bağlı kullanımı, yoklamayı, iptali ve her görevi çağıranına bağlayan bir depoyu gösterir.

## Çalıştırın

.NET SDK 10.0.404 ve Python 3.13.17 kullanın. Python testleri yalnızca
standart kitaplığı kullanır. Her kod bloğu depo kökünden başlar.

Durumsuz çekirdek
([17. ders](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Çok turlu
([18. ders](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Modül 03 duman testleri ve SDK sözleşme kontrolleri: şu listede belirtilen yedi projeyi derleyin:
şu belgedeki [.NET test kılavuzu](../../tests/dotnet/README.md), ardından şunu çalıştırın:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

2.4.1'de şu sonuçları bekleyin:

- **Her proje için:** `0 Warning(s)` ve `0 Error(s)` derlenir.
- **17. ders protokol testi:** `Ran 5 tests` ve `OK`.
- **17. ders transkript testi:** `Ran 1 test` ve `OK`. Test, paylaşılan kablolu iletişim transkriptinin dokuz adımının tümünü yeniden oynatır; şu adımdan
  başlayarak
  `first-request-without-discovery` adımına kadar. `missing-envelope`.
- **18. ders protokol testi:** `Ran 5 tests` ve `OK`.
- **Duman testleri:** üç `PASS contract` satırı (protokol sabitlemesi, null değer alabilen
  yapılandırılmış çıktı ve açıklamalı içerik), ardından
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** beş `PASS` kontrolünü, ardından
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Bu kontroller keşfi, istek başına zarfı ve sürüm hatalarını,
önbellek ipuçlarını, çağırana bağlı tanıtıcıları, çok turlu istekleri ve Tasks
uzantısını kapsar. Şunları kapsamaz: `subscriptions/listen` veya yetkilendirme.

## Eski eş alıştırmasını çalıştırın

Şu [C# geçiş öz testi](../solution/csharp/README.md) dondurulmuş şu eşleri çalıştırır:
içindeki Python eşleri [`solution/python`](../solution/python/README.md) SDK
2.4.1 ile. Kablodaki iletişimi kaydeder ve hangi sürümün çalıştığını kanıtlar. Python
3.10 veya üzeri bir sürüm, kendi `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

ortamınızda yedi `PASS` kontrol bekleyin; ardından
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Çalıştırma, yukarıda açıklanan istemci davranışını doğrular ve bu
kartın başka yerde ele almadığı ayrıntıları gösterir:

- **Yoklamadaki her JSON-RPC hatası, şu hatalar da dahil olmak üzere geri dönüşü tetikler:,** ve `-32601`,
  `-32602`, `-32000`izin hatası `-32010`. stdio üzerinden
  sabitlenmemiş istemci şunu gönderir: `initialize` şunun ardından `-32010`. Laboratuvarın
  `ConnectAsync` sarmalayıcısı bunu `initialize` kabloya ulaşmadan önce durdurur.
- **HTTP 401 ve 403 geri dönüşü tetiklemez.** Bu hatalar doğrudan
  `HttpRequestException`olarak iletilir ve yalnızca `server/discover` gönderilir. Boş bir
  HTTP 400 geri dönüşü tetikler.
- **Yoklama zaman aşımında şu gönderilir: `notifications/cancelled`,** ardından `initialize`.
- **Sabitlenmiş bir istemci yine de yoklama yapar,** ve ardından şunu fırlatır: `McpException` önce
  `initialize`. Bir `-32010`sonrasında, ileti hâlâ sunucunun "initialize el sıkışmasını gerektiriyor gibi göründüğünü" söyler; bu nedenle gerçek nedeni görmek için izlemeyi inceleyin.
  gerçek nedeni görmek için izlemeyi inceleyin.
- **Boş bir `{}` keşif sonucu, şu hatayı fırlatır: `JsonException`** geri dönmek yerine
  başarısız olur.
- **İstemci şunu doğrulamaz: `structuredContent` şuna göre `outputSchema`.**
  Kendiniz doğrulayın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->