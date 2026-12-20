# C ile bir Kasım eşini# SDK ile

> Bu dersin hedefi [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aynı dondurulmuş eski ve yeni MCP eşlerini
[Python çözümündekiyle](../python/README.md) resmî C# SDK'si,
`ModelContextProtocol` 2.4.1 sürümüyle çalıştırın ve hangi sürümün kullanıldığını kablodan kanıtlayın. Önce
dersin [genel bakışını](../../README.md) ve [C# kartını](../../cards/csharp.md)
okuyun.

Kendi kendine test, C için# Python testlerinin yanıtladığı
soruların aynısını yanıtlıyor:

- İstemci, el sıkışma olmadan 2026-07-28'e ulaşabiliyor mu? `initialize` el sıkışma olmadan?
- Yalnızca izin verdiğinizde 2025-11-25'e geri dönüyor mu?
- Sessiz bir sürüm düşürme açıkça hata veriyor mu?
- “desteklenmiyor” ile “başarısız” birbirinden ayrı tutuluyor mu?

## Ön koşullar

- **..NET SDK 10.0.404.** Proje şu sürümü hedefliyor: `net10.0`.
- **Python 3.10 veya üzeri** sisteminizde `PATH` olarak `python`. CI'da 3.13.17 kullanılır. Eşler yalnızca Python standart kitaplığını kullanır; dolayısıyla
  pip ile yüklenecek bir şey yoktur. Başka bir yorumlayıcı kullanmak için
  ortam değişkenini `PYTHON` ayarlayın;
  örneğin `$env:PYTHON = "py"`.

Tek NuGet paketi `ModelContextProtocol` 2.4.1'dir. Ardından `dotnet restore`,
kendi kendine test için ağa gerek yoktur: tüm eşler makinenizde çalışır ve HTTP
eşi şu adreste dinler: `127.0.0.1`.

## Bu klasörde neler var?

| Dosya | Görevi |
| --- | --- |
| `MigrationLab.csproj` | Konsol uygulaması. Uyarıları hata olarak ele alır. |
| `Program.cs` | Giriş noktası. Kendi kendine testi çalıştırır. `--trace-dir <folder>` ayrıca her senaryo için bir JSON Lines izi yazar. |
| `SelfTest.cs` | Yedi denetim. Her biri için `PASS` veya `FAIL` yazdırır; herhangi bir denetim başarısız olursa 1 çıkış koduyla çıkar. |
| `LabPolicy.cs` | Laboratuvarın SDK üzerine koyduğu kurallar: `ProveRevision`, iz koruması `RequireModern` ve `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`ile küçük bir `outputSchema` denetleyici. |
| `Wire.cs` | Kaydediciler ve eş başlatıcıları. |

Eşler kopyalanmaz. Kendi kendine test, dondurulmuş eşleri
[`../python`](../python/README.md) içinde `python`ile başlatır; böylece her dil
aynı baytlarla konuşur:

| Eş | Kullanım amacı |
| --- | --- |
| `auth_error_peer.py` | Modern eş: katı bir 2026-07-28 sunucusu. Şu varsa `WEATHER_TOKEN=let-me-in`, `get_forecast` çalışır. Yoksa çağrı şu hatayla başarısız olur: `-32010`. `--guard-discover` yoklama isteğini de reddeder. |
| `legacy_peer.py` | Dondurulmuş bir 2025-11-25 sunucusu. `--discover-error` nasıl yanıt vereceğini seçer `server/discover`. |
| `broken_peer.py` | Hiç yanıt vermeyen ölü bir eş (`--mode silent`) veya JSON olmayan veri yazar (`--mode garbage`). |
| `http_peer.py` | 400, 401 ya da 403 yanıtı veren, dondurulmuş bir 2025-11-25 Streamable HTTP sunucusu. `server/discover` ile |

## Çalıştırma

Depo kök dizininden:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Beklenen çıktı. İlk satır makinenizdeki tam yolu gösterir;
süreler değişebilir:

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

Çalıştırma yaklaşık 10 saniye sürer; bunun çoğu Python süreçlerinin başlatılmasıdır. Her bekleme
sınırlıdır: sessiz eşler 0,5 saniyelik yoklama zaman aşımına uğrar, ölü eşler
6 saniye içinde başarısız olur ve her senaryonun 30 saniyelik bir süresi vardır.

Kablo izlerini saklamak için bir klasör belirtin:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Her dosyada, her ileti için bir JSON nesnesi bulunur; `seq`, `dir`
(`client->server` veya `server->client`)HTTP senaryoları için HTTP durum kodu,
ve JSON-RPC `message`. C# izleri depoya alınmaz; çünkü her çalıştırma
aynı olguları denetler. İşiniz bitince klasörü silin.

## Kablonun kaydedilmesi

SDK kablo trafiğini sizin için kaydetmez; bu nedenle laboratuvar bunu istemcinin altında kaydeder:

- **stdio için.** `RecordingClientTransport` sarmalar `StdioClientTransport`. Bu
  her `JsonRpcMessage` istemcinin gönderdiği iletiyi ve SDK'nin
  geri okuduğu her iletiyi kaydeder.
- **HTTP için.** `RecordingHandler`, bir `DelegatingHandler` üzerinde `HttpClient` kullandığı
  `HttpClientTransport` her isteğin gövdesini ve yanıtın
  durum kodu ile gövdesini kaydeder.

`ProveRevision` ardından dönemi yalnızca bu iletilere bakarak belirler. Başarılı bir
`initialize` eski sürümü kanıtlar. Başarılı bir `server/discover`, ardından yalnızca
taşıyan istekler `io.modelcontextprotocol/protocolVersion` içinde `_meta`,
modern sürümü kanıtlar. Diğer her şey kanıtlanmamış sayılır.

Kısaltılmış modern iz. Hiçbir `initialize` gönderilmez ve her istek
sürümü taşır:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Karşı `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## her denetimin kanıtladıkları

içindeki kurallar **kalın** alıntılanmıştır. Şu şekilde işaretlenen satırlar *uygulama* bu
laboratuvarın mühendislik tercihidir; belirtim gereksinimi değildir.

| Denetim | Kanıtladığı şey | Kural |
| --- | --- | --- |
| 1. Modern eş, `initialize` | olmadan `ProtocolVersion` bırakıldığında `null`, istemci 2026-07-28 sürümünü şu sürümle görüşür: `auth_error_peer.py`. Kablodaki veri tam olarak `server/discover`, `tools/list`, `tools/call`'dir. Her istek sürümü `_meta`. `structuredContent` ile eşleşir ve `outputSchema`, `RequireModern` başarılı olur. | Her iki dönemi de destekleyen bir istemci **SHOULD** şununla yoklama yapmalı: `server/discover` başka herhangi bir istekten önce ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Eski eşe geri dönüş | `-32601`, `-32602`, ve yoklamada `-32000` her biri `initialize`. `NegotiatedProtocolVersion` üzerinde `2025-11-25`, `get_forecast` yine çalışır, `ProveRevision` eski sürümü belirtir ve `RequireModern` fırlatır `SilentDowngradeException`. Boş bir `{}` bulma sonucu `JsonException` fırlatır ve hiçbir `initialize`. | göndermez. **Geri dönüş** tek bir belirli hata koduna ([bağlı OLMAMALIDIR](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. Sabitlenmiş istemci sürüm düşürmeyi reddeder | ile `ProtocolVersion = "2026-07-28"`, istemci şu hatayı fırlatır: `McpException` (“istenen '2026-07-28' protokol sürümünü desteklemiyor”) yoklamadan sonra ve `initialize`'den önce. Kabloda yalnızca `server/discover`bulunur ve kanıt kanıtlanmamıştır. | Yalnızca modern sürümü destekleyen bir istemci **SHOULD** önce yoklama yapmalı; böylece belirleyici biçimde başarısız olur ve “kullanıcıya uygulanabilir bir hata sunar” ([sürümleme](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. Sessiz ve ölü eşler için süre sınırı vardır | Yoklamayı yok sayan bir eş, 0,5 saniyelik `notifications/cancelled` süreden sonra `DiscoverProbeTimeout`alır; ardından `initialize`devam eder ve 2025-11-25 sürümünde sonlanır. Sürüm sabitlenmişse aynı eş şu hatayla başarısız olur: `McpException`. Sessiz kalan veya bozuk veri yazan ölü bir eş, `TimeoutException` 6 saniye içinde başarısız olur ve izi kanıtlanmamış kalır. | Eski sunucular “uygulamaya bağlı hatalarla yanıt verir; (genellikle `-32601` ya da `-32602`) hiç yanıt vermezler” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). 6 saniyelik sınır *uygulamadır*. |
| 5. Kimlik doğrulama hiçbir zaman bir dönem seçmez | HTTP üzerinden yoklamadaki 401 ve 403, `HttpRequestException`hatasını fırlatır ve yalnızca `server/discover` gönderilir. Boş bir 400, 2025-11-25'e geri dönülmesine neden olur; sürümü sabitlenmiş istemci ise bunu reddeder. stdio üzerinden SDK, bir `-32010` yoklama isteğine `initialize`. `LabPolicy.ConnectAsync` yanıt verir; bu, istek `initialize` kabloya ulaşmadan engeller ve yine de bir `-32601` eşin eski sürüme dönmesine izin verir. | Her iki dönemi de destekleyen bir istemci **MAY** önce modern bir istek deneyebilir ve `400 Bad Request` durumunda **SHOULD** gövdeyi incelemelidir ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). 401 ve 403, [yetkilendirmeden](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)kaynaklanır; sürümlemeden değil. Şu durumda geri dönmeyi reddetmek: `-32010` , *uygulamadır*: laboratuvarın, belirtimin lafzından bilinçli olarak ayrılmasıdır. |
| 6. Desteklenmiyor, başarısız demek değildir | Eski eşe karşı `resources` desteklenmiyor sayılır; çünkü `ServerCapabilities.Resources` şudur: `null`ve hiçbir `resources/list` gönderilmez. `get_alerts` desteklenmiyor sayılır; çünkü `tools/list` bunu içermez ve hiçbir `tools/call` gönderilmez. Belirteç olmadan yapılan bir `get_forecast` çağrı şu hatayla başarısız olur: `-32010`, istemci ise hiçbir `initialize`. | *olmadan 2026-07-28'de kalır..* Uygulama |
| Desteklenmiyor, başka bir yol seçmek demektir. Başarısız, sorunu araştırmak demektir. | 7. Çıktı şeması için olumsuz durum `--bad-output`ile `"temperature_c": "warm"` , her iki eş de `conditions`. `CallToolAsync` döndürür ve her iki dönemde de bu sonucu hatasız döndürür. `TryToolAsync` sonucu şuna göre denetler: `outputSchema` ve `failed`. | Sunucular **MUST** çıktı şemasına uyan yapılandırılmış sonuçlar döndürmeli; istemciler de **SHOULD** bunları doğrulamalıdır ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Her denetim doğru nedenle başarısız olur. Şu bölümdeki izin denetimi
`RefusePermissionDowngrade` ve şema denetimi devre dışı bırakıldığında 5. ve 7. denetimler
başarısız oldu ve çalıştırma 1 çıkış koduyla sonlandı:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1'in davranışı

Bu davranışlar yukarıdaki çalıştırmalardan ve
[`McpClientImpl.cs` v2.4.1 sürümündeki](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
kaynak kodundan gelir. Kendi kendine test her birini doğrular; dolayısıyla bunları değiştiren bir SDK değişikliği
çalıştırmanın başarısız olmasına neden olur.

- **Yoklamadaki tüm JSON-RPC hataları geri dönüşe neden olur;,** şunlar hariç: `-32020`, `-32021`,
  ve `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Buna `-32010`da dahildir. SDK, izin hatalarını özel olarak ele almaz;
  bu nedenle laboratuvar `ConnectAsync`.
- **ile sarmalar. HTTP 400 ve 404 geri dönüşe neden olur. Diğer durum kodları olmaz**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 veya 403, `HttpRequestException`olarak görünür; dolayısıyla HTTP üzerinden SDK
  bir izin hatasını dönem olarak değerlendirmeyi zaten reddeder.
- **Yoklama zaman aşımı geri dönüşe neden olur**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  İstemci yoklama için ayrıca `notifications/cancelled` de gönderir.
- **Sürümü sabitlenmiş istemci yine de yoklama yapar,,** ardından `McpException` önce
  `initialize`
  ([fırlatır](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  L437-L449
  İleti, sunucunun “initialize el sıkışmasını gerektiriyor gibi göründüğünü” söyler; `-32010`yoklama şu hatayla reddedilmiş olsa bile:
  . Gerçek nedeni bulmak için
- **izi inceleyin..** `{}` Boş bir bulma sonucu, geri dönüş sinyali değildir
  `JsonException` gereken `DiscoverResult` üyeler eksik olduğundan
  fırlatır. Dersin stdio tablosu, “şöyle bir sonuç: `DiscoverResult`” ifadesini eski sürüm olarak
  ele alır ve Python laboratuvarı geri dönüş yapar. C# istemcisi ise açıkça hata verir.
- **İstemci doğrulamaz `structuredContent`.** `CallToolAsync`
  öğesini bozan içerik döndürür `outputSchema` hata vermeden. Bunu doğrulayın
  kendiniz, `TryToolAsync` doğruladığı gibi.
- **stdio okuyucusu JSON olmayan satırları atar**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  saçma içerik yazan bir eş, sessiz kalan bir eşten farksız görünür ve kaydedici
  ayrıştırıcının üstünde yer aldığı için bu satırları göremez.

`SchemaCheck` içinde `LabPolicy.cs` yalnızca laboratuvarın şemalarının kullandığı anahtar sözcükleri kapsar:
`type`, `enum`, `required`, `properties`, `items`, ve `false` şeması. Üretimde
tam kapsamlı bir JSON Schema 2020-12 doğrulayıcısı kullanın.

## DOĞRULANMAMIŞ

Bu durumlar test edilmediğinden, bu README bunlar hakkında
SDK kaynak kodunun söylediklerinin ötesinde bir iddiada bulunmuyor:

- **`-32022` ortak bir sürüm varken ya da ortak bir sürüm yokken.** Dondurulmuş
  eşler yalnızca tek bir modern sürümü destekler; bu nedenle SDK'nin
  yeniden deneme yolunu
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` ve `-32021` yoklamada.** Hiçbir dondurulmuş eş bunları göndermez. Kaynak kodu
  her ikisini de yedek bir seçenek olmadan yeniden fırlatır
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx yanıtları, yönlendirmeler ve HTTP zaman aşımları.** `http_peer.py` yalnızca
  400, 401 ve 403 yanıtlarını verir.
- **Linux ve macOS.** Öz sınama yalnızca Windows'ta başarılı oldu. CI bunu şu sistemlerde çalıştırıyor:
  `ubuntu-24.04`, ancak bu proje için henüz gözlemlenmedi.
- **Soğuk başlangıçlar.** Yanıt veren eşlere 10 saniyelik
  `DiscoverProbeTimeout`, [C# kartının](../../cards/csharp.md) önerdiği gibi.
  Öz sınama, yoğun yük altındaki bir derleme aracısında henüz ölçülmedi.
- **OAuth ve `subscriptions/listen`.** Laboratuvar bunların hiçbirini kapsamıyor.

Geri dön: [dersin genel görünümüne](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->