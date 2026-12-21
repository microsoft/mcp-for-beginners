# Java'da Eski Eş Alıştırması

> Bu dersin hedefi [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu, dersin eski eşli/modern eşli alıştırmasının Java sürümüdür. Siz
resmî
[MCP Java SDK 2.2.0'ı](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
aynı dondurulmuş eşlere bağlayın; bunlar [Python çözümünün](../python/README.md) kullandığı eşlerdir;
ardından hangi protokol sürümünün çalıştığını tel üzerinden kanıtlayın. Yalnızca temel özellikleri kapsar
Java için uzantı alıştırmaları yoktur.

Java SDK 2.2.0'ın otomatik geri dönüşü yoktur. Modern istemcisi
(`io.modelcontextprotocol.modern.client`) yalnızca 2026-07-28 sürümüyle konuşur ve hiçbir zaman
göndermez `initialize`. Eski istemcisi (`io.modelcontextprotocol.client`)
2025 sürümleriyle konuşur ve her zaman şununla başlar: `initialize`. İkisinden hiçbiri
diğerine geçiş yapmaz. Bu nedenle bu çözüm, sürüm düşürmeyi açıkça
isteğe bağlı bir tercih hâline getirir ve testler, 2026-07-28'i zorunlu tutan bir istemcinin
2025-11-25'i sessizce çalıştırmak yerine eski bir eşte açıkça başarısız olduğunu gösterir.

Önce [dersi](../../README.md) ve
[Java geçiş kartını](../../cards/java.md) okuyun. Bunlar bu
paketin denetlediği kuralları açıklar.

## Ön koşullar

- Temurin JDK 25 (25.0.5.1+2 ile denetlendi) ve Maven 3.9.x (ile denetlendi
  3.9.11).
- Python 3.10 veya üzeri `PATH` üzerinde `python`olarak. Eşler yalnızca
  Python standart kütüphanesini kullanır; bu nedenle onlar için hiçbir şey yüklemeniz gerekmez. Sizin
  yorumlayıcınızın adı farklıysa `PYTHON` ortam değişkenini ayarlayın; örneğin
  şöyle `$env:PYTHON = "python3"`.

Proje, günlükler için `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20'yi, JUnit için de 6.1.3'ü sabitler.

## Testleri çalıştırma

Bu klasörden:

```powershell
mvn -B -ntp verify
```

Şunları bekleyin: `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` ve
`BUILD SUCCESS` yaklaşık 20 saniye içinde. Her test kendi eş sürecini başlatır
ve test bittiğinde durdurur. Tek bir sınıfı çalıştırmak için şunu ekleyin:
`-Dtest=SilentDowngradeTest`.

Çalıştırma ayrıca bilerek bazı SDK günlük satırları da yazdırır. Bunlar beklenen çıktılardır:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: eski bir eş yoklamaya şu yanıtı verdi: `{}`.
- `Ignoring a malformed message from the server` ve
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  modern, ardından eski aktarım tarafından görülen bozuk eş.
- `Tool call result validation failed`: eski istemcinin reddetmesi
  `--bad-output`.
- `MCP server process failed with code 1`: Windows bu çıkış kodunu bildirir
  eski istemci bir eşi durdurduğunda.

## Paketin işleyişi

Paket bir MCP sunucusu içermez. Testler Python eşlerini başlatır
şuradan `../python` kullanarak `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Eş | Açıklama |
| --- | --- |
| `auth_error_peer.py` | Katı bir 2026-07-28 stdio sunucusu. `get_forecast` şunu gerektirir: `WEATHER_TOKEN=let-me-in`, yoksa `-32010`döndürür. Şu yanıtı verir: `initialize` şununla `-32022`. Token ile modern eştir. |
| `legacy_peer.py` | Dondurulmuş bir 2025-11-25 stdio sunucusu. `--discover-error` yanıt biçimini seçer `server/discover`: `-32601`, `-32602`, `-32000`, `{}`ya da sessiz kalır. |
| `broken_peer.py` | Sessiz kalan veya bozuk veri yazan ölü bir eş. |
| `http_peer.py` | 400, 401 veya 403 ile yanıt veren dondurulmuş bir 2025-11-25 Streamable HTTP sunucusu. `server/discover` şununla yanıt verir: |
<!-- markdownlint-enable MD013 -->

içindeki sınıflar `src/main/java/com/microsoft/mcp/sample/migration` laboratuvarın işini yapar:
şöyle:

- `Negotiator` bağlantı politikasıdır. Şununla yoklama yapar: `server/discover`
  modern istemci aracılığıyla ve dönüte göre dönemi belirler. Yalnızca şu durumda
  eski istemciye geri döner: `Options.allowLegacy()` doğruysa.
  `Options.strict()` hiçbir zaman geri dönüş yapmaz.
- `RecordingTransport` ve `RecordingLegacyTransport` SDK'nin kendi
  aktarıcılarını sarmalar ve her JSON-RPC iletisini tek bir `WireTrace`.
- `RevisionProof.prove()` yalnızca iz kaydına bakarak hangi sürümün çalıştığını belirler.
  `requireModern()` şu durumda hata verir: `SilentDowngrade` iz kaydı bir
  başarılı `server/discover` ve sonraki her isteğin şunu taşıdığını göstermiyorsa: `2026-07-28`
  şurada `_meta`. Bunu CI denetimi olarak kullanın.
- `Exercise.tryTool()` ve `tryResources()` bir `Outcome`:
  `unsupported` eş bir özelliği duyurmadığında veya bir aracı listelemediğinde döndürür
  (hiçbir şey gönderilmez), `failed` bir istek gönderilip başarısız olduğunda veya `ok`.
- `NegotiationException` politikanın her sonucu için bir alt sınıfı vardır:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, ve `SilentDowngrade`. Testler yalnızca
  bir şeylerin başarısız olduğunu değil, türü doğrular.

### Tel üzerinden iletilenlerin kaydedilmesi

Her iki SDK istemcisi de oluşturup kendilerine verdiğiniz bir aktarımı alır. Modern
`McpClientTransport` tek bir yönteme sahiptir: `exchange()`; bu nedenle `RecordingTransport`
isteği gerçek aktarıma vermeden önce her isteği kaydeder ve
geri gelen her iletiyi kaydeder. `RecordingLegacyTransport` eski istemci için de
aynısını `sendMessage()` ve `connect()` yöntemlerinde yapar.

Bir istemcinin gönderdiği her ileti sarmalayıcıdan geçer; dolayısıyla gönderilen
yöntemlerin listesi eksiksizdir. Bir test, istemcinin tam olarak şunları gönderdiğini doğruladığında:
`server/discover`, `tools/list`, ve `tools/call`, hiçbir
`initialize` gönderilmediğini kanıtlar. Eşin iş birliği yapması gerekmez.

## Her testin kanıtladıkları

Test adları şu biçimde gösterilir: `Class.method`. Her sınıf, Python sınıfının
şuradaki [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) adı yerine şu ifadeyle biten
`Tests` sürümünü yansıtır: `Test`. Örneğin, `StdioCompatibilityTest` şunu yansıtır:
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Test | Kanıtladığı şey | Kural |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Modern eşe karşı, katı bir istemci şu sürümü belirler: `2026-07-28`. İstemci tam olarak şunu gönderir: `server/discover`, `tools/list`, `tools/call`; bu nedenle hiçbir `initialize`. `structuredContent` şunlarla eşleşmez: `outputSchema`, ve `requireModern()` başarılı olur. | İki dönemi de destekleyen bir istemci "**GEREKMELİDİR** başka herhangi bir istek göndermeden önce şununla yoklama yapmaya: `server/discover` "stdio" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Bir `-32022` şunları listeleyen `2026-07-28` SDK'nin yeniden denemesine `server/discover` neden olur. Eski sürüme geri dönüşe izin verilse bile sonuç, geri dönüş olmaksızın moderndir. Bir stub aktarımı kullanır. | "İstemci **GEREKMELİDİR** şu listeden karşılıklı olarak desteklenen bir sürümü `supported` seçmeli ve isteği yeniden denemelidir" ([sürüm belirleme](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Yalnızca `-32022` listeleyen bir `2099-01-01` hata verir `NoMutualVersion`, eski sürüme geri dönüşe izin verilse bile. Bir stub kullanır. | Sürüm belirleme: "uyumlu bir sürüm yoksa kullanıcıya hata bildirin"; stdio: " **geri** dönüş yapmayın `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` ve `-32021` hata verir `ModernPeer`. Bir stub kullanır. | "tanınan bir modern JSON-RPC hatası ... modern bir sunucuyu tanımlar" ([sürüm belirleme](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, ve `{}` tümü şu sürüme geri döner: `initialize` şu durumda `2025-11-25` eski sürüme geri dönüşe izin verildiğinde. İz kaydı `server/discover`, `initialize`, `notifications/initialized`, `tools/list`ve `requireModern()` bunu şu şekilde reddeder: `legacy`. | "Geri dönüş **BELİRLENMEMELİDİR** tek bir hata koduna bağlı olmamalıdır" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 1 saniyelik yoklama zaman aşımı içinde yanıt gelmezse, izin verildiğinde eski sürüme geri dönülür. Katı bir istemci şu hatayı verir: `DowngradeRefused` ("sunucuyu keşfetme isteğine 1 saniye içinde yanıt gelmedi"/söz konusu olur) yerine. | "makul bir zaman aşımı içinde yanıt vermiyor: sunucu eskidir" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Sessiz kalan veya bozuk veri gönderen bir eş `PeerUnavailable` geri dönüşten sonra bile 7 saniye içinde hata verir. İz kaydı `unproven`. | Uygulama: her beklemeyi sınırlandırın |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Karşısında katı bir istemci `legacy_peer` (`-32601` ve `-32000`) hata verir `DowngradeRefused` "sunucu/keşfi -32601 hatasıyla başarısız oldu (Yöntem bulunamadı)" mesajıyla. Eş bir 2025-11-25 sunucusu olabilir, ancak bu istemci 2026-07-28'i gerektirir ve başlatma işlemine geri dönmez." Yalnızca `server/discover` gönderildi. | Eski sunucuya karşı modern istemci: "stdio'da istemciler **GÖNDERMELİDİR** belirleyici biçimde başarısız olmak için önce `server/discover` ; ardından istemci kullanıcıya eyleme dönüştürülebilir bir hata sunar" ([sürüm belirleme](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Yoklama yapmayan yalın bir modern istemci şunu gönderir: `tools/call` şuraya `legacy_peer`. Eş bunu 2025 kurallarına göre çalıştırır ve SDK tahmini hatasız döndürür. Yalnızca `requireModern()` şunu fark eder: "iz kaydı doğrulanmamış olduğunu gösteriyor: isteklere yanıt verilmiş, ancak el sıkışma veya keşif başarılı olmamış". | "yoklama yapmak hâlâ **ÖNERİLİR**: bazı eski sunucular ... dönemi belirsiz bir yöntemi işleyebilir (örneğin `tools/call`) eski sürüm anlambilimine göre" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK'nin eski istemcisi şunları gönderir: `initialize` ve `notifications/initialized` ve şunu alır: `2025-11-25`. 2025 sonucunu yalnızca bu paketi seçerek elde edersiniz. `requireModern()` yine de iz kaydını şu şekilde reddeder: `legacy`. | Uygulama: sürüm düşürmeyi görünür bir tercih hâline getirin |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Hem `server/discover` hem de `initialize` başarılı olan bir iz kaydı şunu kanıtlar: `conflict`, ve `requireModern()` bunu reddeder. | Uygulama: laboratuvarın iz kaydı denetimi |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` yoklama sırasında (`--guard-discover`) hata verir `PermissionDenied`, eski sürüme geri dönüşe izin verilse bile. | Laboratuvarın spesifikasyonun lafzından kasıtlı olarak ayrıldığı nokta; bkz. [Geri dönüşün ne zaman yapılacağına karar verme](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Token olmadan dönem modern kalır ve `get_forecast` şudur: `failed` "JSON-RPC hatası -32010: İzin reddedildi: şunu ayarlayın: WEATHER_TOKEN". `requireModern()` yine de başarılı olur. | Uygulama: kimlik bilgilerini düzeltin, sürümü asla düşürmeyin |
| `PermissionTest.http401And403NeverTriggerDowngrade` | Yoklamada HTTP 401 ve 403 hataları `PermissionDenied`verir; yalnızca `server/discover` gönderildi. SDK'nin `McpHttpStatusException` şu öğeyi korur: `WWW-Authenticate` meydan okuma (`resource_metadata=` veya `insufficient_scope`). | Uygulama: 401 ve 403, şuradan kaynaklanır: [yetkilendirme](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), sürüm belirlemeden değil. |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Boş bir 400, katı bir istemcinin hata vermesine neden olur `DowngradeRefused`. Eski sürüme izin verildiğinde eski HTTP istemcisi aynı URL'de yedek yönteme geçer ve `get_forecast` hiç kimlik bilgisi olmadan çalışır. Yedek yöntemin isteğe bağlı olmasının nedeni budur. | " `400 Bad Request`, istemci **SHOULD** yedek yönteme geçmeden önce yanıt gövdesini incelemelidir"; "Gövde boşsa veya tanınan bir modern JSON-RPC hatası değilse, şu sürüme geri dönün: `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Geçerli `structuredContent` her `ok` iki dönemde de geçerlidir. | "Sunucular **MUST** bu şemaya uygun yapılandırılmış sonuçlar sağlamalıdır" ([araçlar](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | ile `--bad-output`, modern istemci hatalı içeriği denetlemeden döndürür; bu nedenle `Exercise` onu doğrular ve şu hatayı bildirir: `failed` ("Geçersiz yapılandırılmış içerik: ..."). Eski istemci bunu kendisi reddeder ("Araç çağrısı sonucu doğrulaması başarısız oldu"). Hatalı içerik kablo üzerinden iletilir; yani araç çalıştırılmıştır. | "İstemciler **SHOULD** yapılandırılmış sonuçları bu şemaya göre doğrulamalıdır" (araçlar) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | Her iki dönemde de, `resources` ve `get_alerts` araç `unsupported`bağlandıktan sonra gönderilen tek istek olur: `tools/list`; ne `resources/list` ne de `tools/call` gönderilir. | Uygulama: desteklenmeyen ve başarısız durumlar farklı çözümler gerektirir; bkz. [Desteklenmiyor, başarısız demek değildir](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Java iz koruması, şu konumdaki transkriptlerde Python'dakiyle aynı sonuçları verir: `../python/traces`: `before` şu konumdadır: `legacy` şurada `2025-11-25`, `after` başarılı olur `requireModern()` hiç `initialize`olmadan ve `fallback` şuradadır `legacy` bir `-32601` yoklama yanıtından sonra. | Uygulama: her dili aynı transkriptle denetleyin |
<!-- markdownlint-enable MD013 -->

## Gözlemlenen SDK davranışı

Bunlar, Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 ve Python 3.13.14 kullanılarak Windows'ta 2026-12-05 tarihinde yapılan test çalıştırmalarından elde edilmiştir.

- **Otomatik yedek yönteme geçiş yok.** Modern istemci hiçbir zaman `initialize`göndermez ve
  sürüm listesini değiştiremezsiniz: `protocolVersions()` oluşturucu yöntemi
  package-private (`McpClient.java` L165)ve liste varsayılan olarak şunu içerir:
  `[2026-07-28]` (L91). Eski istemci her zaman `initialize`gönderir. Her iki dönemi de
  desteklemek için istemciyi kodunuz seçer; tıpkı `Negotiator` yaptığı gibi.
- **Otomatik yoklama yok.** Modern istemci, `server/discover` yalnızca siz çağırdığınızda çağırır:
  çağırdığınızda `discover()`. Bu olmadan, eski bir eşe yapılan çağrı
  sessizce başarılı olabilir; bunu `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` gösteriyor.
- **Eksik bir `resultType` olarak sayılır `complete`.** 2025 yanıtında
  `resultType`yoktur ve modern istemci bunu kabul eder. Şu
  [18. dersin Java README dosyası](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  aynı boşluğu açıklıyor.
- **Bir `{}` yanıtı, bir `DiscoverResult`.** olarak çözümlenir. SDK varsayılan değerleri ekler
  ve bir uyarı günlüğe kaydeder. `Negotiator` ham yanıtı şunun için denetler:
  `supportedVersions`; bu nedenle `{}` eski sürüm olarak sayılır.
- **Modern istemci denetlemez `outputSchema`.** `Exercise` şunu SDK'nın kendi
  `structuredContent` kullanarak doğrular `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Eski istemci şunu denetler: `outputSchema`** etkinleştirdiğinizde
  `enableCallToolSchemaCaching(true)`. Ardından şu hatayı verir:
  `IllegalArgumentException` ("Araç çağrısı sonucu doğrulaması başarısız oldu").
  Önbelleğe alma açıkken ayrıca `tools/list` şunun içine gönderir: `initialize()`; bu nedenle
  yedek yönteme geçiş izi şu öğeyle biter: `tools/list`.
- **`-32022` bir kez yeniden denenir** istemcinin,
  hata listesindeki ilk sürümüyle `supported` bulunur. Aksi hâlde istemci şu hatayı verir:
  `McpException`. `-32021` olarak gelir `McpMissingClientCapabilityException`,
  şunun alt sınıfı: `McpException`.
- **HTTP hataları ayrıntılarını korur.** `McpHttpStatusException` şuna sahiptir:
  `statusCode()`, `headers()`ve `body()`; böylece
  `WWW-Authenticate` kimlik doğrulama sorgusunu okuyabilir ve kimlik doğrulama akışını başlatabilirsiniz.
- **Modern stdio aktarımı, JSON-RPC olmayan satırları atar**, bu nedenle
  bozuk bir eş sessiz bir eş gibi görünür: yoklama şu sonuçla biter:
  `McpTimeoutException`.
- **Stdio yedek yöntemi eş sürecini yeniden başlatır.** İki istemci aynı
  aktarımı paylaşmaz; bu nedenle eski istemci yeni bir süreç başlatır. HTTP üzerinden URL'yi
  yeniden kullanır.

## Beklenen desteklenmeyen özellikler

Bunlar Java SDK 2.2.0'ın sunmadığı özelliklerdir. Testler bunları
başarısızlık değil, beklenen durumlar olarak ele alır:

- **Otomatik çift dönem modu.** Python'daki `mode="auto"` ve TypeScript'teki
  `versionNegotiation: { mode: 'auto' }` özelliklerin Java karşılığı yoktur;
  kanıt şurada: [Gözlemlenen SDK davranışı](#observed-sdk-behavior). Dolayısıyla
  Python'daki `test_sdk_auto_mode_downgrades_on_a_bare_401` özelliğinin Java
  karşılığı yoktur: eski sürüme geçecek otomatik bir mod bulunmaz.
- **Modern istemcide protokol sürümü seçme.**
- **Modern istemcide çıktı şeması doğrulaması.** `Exercise` bunu yapar.
- **Eksik bir öğeyi reddetme `resultType`.** Çözümlenen sonuçta
  alanın eksik olup olmadığı belirtilmez; bu nedenle tek denetim iz korumasıdır.
- **Görevler dâhil uzantılar.** Şu
  [karta bakın](../../cards/java.md#tier-and-extensions).

## LangChain4j değil, resmî SDK

Bu paket `io.modelcontextprotocol.sdk:mcp`resmî Java SDK'sı olan
üzerindeki [SDK listesini](https://modelcontextprotocol.io/docs/sdk)kullanır. LangChain4j
resmî MCP SDK'sı değildir ve bir LangChain4j örneği 2026-07-28 uyumluluğunu göstermez.
Spring AI 2.1.0 resmî SDK'yı temel alır, ancak
ayarlamadığınız sürece eski protokolü kullanır `protocol: MODERN`; şu
[karta bakın](../../cards/java.md#choose-the-library).

## DOĞRULANMADI

- **Örnek CI.** Klasör `.github/samples.json`içinde kayıtlıdır ve
  `python .github/scripts/samples_ci.py --run` yerel olarak geçti (19 test).
  Henüz GitHub Actions'ta çalıştırılmadı. Maven işinin eşleri başlatmak için
  çalıştırıcıda Python'a ihtiyacı var.
- **macOS ve Linux.** Yalnızca Windows'ta çalıştırıldı. Eşler ve zaman aşımları
  işletim sistemine bağlı değildir, ancak günlük satırları farklılık gösterebilir.
- **Spring AI `protocol: MODERN`.** paketi doğrudan SDK'yı kullanır.
- **`-32022`, `-32020`ve `-32021` gerçek bir eşten.** Bunları gönderen dondurulmuş bir eş yoktur
  ; bu nedenle bu testler bir sahte aktarım kullanır.
- **HTTP 5xx, 405, 3xx ve HTTP zaman aşımları.** `Negotiator` bunları bir
  kesinti (`PeerUnavailable`)olarak ele alır; ancak bunları gönderen dondurulmuş bir eş yoktur, bu nedenle hiçbir test
  bunları kapsamaz.
- **İzdeki bozuk satır.** Modern stdio aktarımı bu satırı
  şunu görmeden önce `RecordingTransport` atar; bu nedenle iz bunu gösteremez.
- **`modern_peer.py`.** Python SDK'sı gerekir. Bu paket
  token modern eş olarak kullanılan standart kitaplıktaki `auth_error_peer.py` özelliğini kullanır; böylece
  Python için herhangi bir şey yüklemeniz gerekmez.
- **Python'daki diğer denetimler.** `RegistrationTests` bir Python sunucusunun
  `x-mcp-header` kaydedilmesini denetler ve
  `test_fresh_captures_match_the_committed_traces` transkriptleri yeniden kaydeder
  Python SDK'sıyla. Bu paket yalnızca istemci taraflıdır ve bunların ikisini de içermez.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->