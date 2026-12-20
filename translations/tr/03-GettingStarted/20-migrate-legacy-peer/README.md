# Kasım tarihli bir eşle iletişim kurun ve hangi protokolün kullanıldığını kanıtlayın

> Bu dersin hedefi [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bir SDK'yı yükseltmek, bağlantınızın hangi protokolü kullandığını söylemez. 2026-07-28 için
oluşturulmuş bir istemci, eski bir sunucuyla hâlâ 2025-11-25 üzerinden iletişim kurabilir
ve hiçbir hata oluşmayabilir. Bu laboratuvarda eski ve yeni eşleri yoklar, yalnızca izin verdiğinizde
Kasım revizyonuna geri dönüş yapar ve hangi revizyonun kullanıldığını kanıtlayan bir tel izi
kaydedersiniz.

Bunu, "Yeni lehçeyi konuşuyor musun?" diye sorarak başladığınız bir telefon görüşmesi gibi düşünün.
Yanıtı evetse devam edersiniz. "Evet, ama yalnızca şu sürümlerle," derlerse
bunlardan birini seçer ve yeni lehçeyi kullanmayı sürdürürsünüz. Kafaları karışırsa
ya da yanıt vermezlerse, ancak izin verilmişse eski lehçeye geçersiniz.
"Bu numarayı aramanıza izin yok," derlerse
lehçe değiştirmezsiniz. Gidip izin alırsınız.

## Öğrenme hedefleri

- Tel üzerindeki 2025-11-25 ve 2026-07-28 bağlantılarını karşılaştırın.
- Şununla yoklama yapın: `server/discover` ve belirtimde tanımlanan her sonucu ele alın.
- 2026-07-28'i zorunlu kılan bir istemci oluşturun; sürüm düşürmek yerine açıkça hata versin.
- İzin hatalarını geri dönüş mantığınızın dışında tutun.
- Desteklenmeyen bir özelliği başarısız bir özellikten farklı şekilde bildirin.
- Python, TypeScript, C#, Java ve Rust için geçiş farklarını bulun ve
  her birini ortak bir tel dökümüyle karşılaştırın.

## Ön koşullar

Önce şunu tamamlayın: [durumsuz istekler ve açık tutamaçlar](../17-stateless-core/README.md)
. Bu, `server/discover`, istek başına `_meta`ve laboratuvarın yeniden kullandığı ortak
tel dökümünü tanıtır.

| Dil | Çalışma zamanı | Sabitlenmiş SDK | Yönergeler |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python çözümü](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript çözümü](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# çözümü](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust çözümü](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java çözümü](solution/java/README.md) |

Laboratuvar çevrimdışıdır. Tüm eşler yerel süreçlerdir; bulut kaynaklarına veya
kimlik bilgilerine gerek yoktur. Ana iz Python'dır ve dondurulmuş Python eşleri
şurada [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) tüm dilleri destekler. TypeScript,
C#, Rust ve Java çözümleri aynı eşleri kendi SDK'larıyla çalıştırır ve
kendi izlerini kaydeder. Java SDK 2.2.0'da otomatik geri dönüş yoktur; bu nedenle Java
çözümü sürüm düşürmeyi açık bir tercih hâline getirir. Her dil ayrıca bir
[geçiş kartı](#language-deltas)alır. Go yalnızca bir başvuru notudur.

## Revizyonlar arasında neler değişti?

Şu [2026-07-28 değişiklik günlüğü](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
şunları kaldırır: `initialize` el sıkışma ve oturumları (SEP-2575, SEP-2567). Bunlar
tel üzerinde görebileceğiniz değişikliklerdir:

| | 2025-11-25 (önce) | 2026-07-28 (sonra) |
| --- | --- | --- |
| Açılış | `initialize`, ardından `notifications/initialized` | İsteğe bağlı `server/discover` yoklama |
| Sürümün bulunduğu yer | El sıkışmada, bağlantı başına bir kez | Her istekte `_meta` içinde |
| Sunucu kimliği | `serverInfo` içinde `initialize` sonuçta | `io.modelcontextprotocol/serverInfo` sonuçta `_meta` |
| Durum | Bağlantı başına bir oturum (`Mcp-Session-Id` HTTP üzerinde) | Yok; her istek bağımsızdır ([yaşam döngüsü](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Sonuçlar | Düz sonuç nesneleri | Şunları içerir: `resultType`, örneğin `"complete"` (SEP-2322); liste sonuçları ayrıca şunları da içerir: `ttlMs` ve `cacheScope` (SEP-2549) |
| Sürüm uyuşmazlığı | Sunucu yanıtında bir sürüm seçer | `-32022` `UnsupportedProtocolVersionError` ile `data.supported` ([sürümleme](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Python'da sunucu değişikliği küçüktür. `MCPServer` yerine geçer `FastMCP`ve aynı
süreç eski bir istemcinin el sıkışmasını yine kabul eder. Bu nedenle tek bir sunucu
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)önceki ve sonraki izleri üretir:
İstemci değişikliği, sürüm düşürmenin gizlendiği yerdir. Elle oluşturulan katmanlar hâlâ

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

SDK 2.3.0'da 2025-11-25 üzerinden iletişim kurar.
varsayılan olarak yoklama yapar: `Client` Python kartında

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

önceki ve sonraki hâllerin tamamı, [mod tablosu ve yakalanan izler bulunur.](cards/python.md) Tel üzerinden okuyun: önce, sonra ve geri dönüş
Bu, laboratuvarın açıklamalı dökümüdür. Şurada kayıtlı üç izden oluşturulmuştur:

## . Her

veya
satır, alanları kısaltılmış tek bir JSON-RPC iletisidir; [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)kısaltılan alanlarda kullanılır. `→` istemciden sunucuya, `←`
ise sunucudan istemciye gider. `…` İz dosyaları ayrıca
`→` gibi kayıtlar da içerir: `←` ve

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

Bunlar tel iletileri değil, istemcinin notlarıdır. `event` bunları yok sayar ve dönemi yalnızca iletilerden belirler. `probe` Bu döküm okumak içindir. Makine tarafından denetlenen döküm `negotiated`.
şuradadır: `prove_revision()` durumsuz çekirdek dersinde.
Bunu, gösterildiği gibi, herhangi bir dilin sunucusuyla yeniden oynatır:

> [!TIP]
> Her dili tek bir döküme göre denetleyin
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) Geri dönüşün ne zaman yapılacağına karar verin
> stdio geriye dönük uyumluluk kuralları [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> her iki dönemi de destekleyen bir istemcinin
> [SHOULD](#check-every-language-against-one-transcript).

## başka bir istek göndermeden önce

ile yoklama yapmasını söyler. Sonuç, dönemi belirler: [Geri dönüş](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
tek bir belirli hata koduna bağlı OLMAMALIDIR; çünkü eski **sunucular, öncesi bilinmeyen bir** isteğe "uygulama tanımlı `server/discover`
hatalar

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

genellikle **veya** ya da hiç yanıt vermeyerek" karşılık verir
stdio`initialize` stdio sonuçları
Yoklama sonucu (Belirtimin kararı `-32601` Bu laboratuvarın `-32602`) SDK 2.3.0
([Deneme](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### a

| Modern. Şuradan bir sürüm seçin: | Modern | Modern `negotiate()` | b `mode="auto"` | karşılıklı desteklenen bir sürümle |
| --- | --- | --- | --- | --- |
| (Modern. Listelenen bir sürümü kullanın; geri dönüş yapmayın.) `DiscoverResult` | O sürümle bir kez daha dener `supportedVersions`. | Bir kez daha dener | , karşılıklı desteklenen sürüm yok | `test_discover_success_runs_modern` |
| (Modern. Geri dönüş yapmayın.) `-32022` Eğer | yalnızca modern sürümleri listeliyorsa hata verir; aksi durumda geri dönüş yapar | veya | Tanımlanmış modern hatalar, modern bir sunucuyu gösterir | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`Geri dönüş yapar | c | `NoMutualVersionError` | , başka bir hata veya `supported` olmayan bir sonuç | `test_no_mutual_version_never_falls_back` |
| `-32020` Eski. Geri dönüş yapın. `-32021` | Yalnızca izin verildiyse geri dönüş yapar | `ModernPeerError` | Geri dönüş yapar | `test_other_modern_errors_never_fall_back` |
| (d) `-32601`, `-32602`Zaman aşımı içinde yanıt yok `DiscoverResult` | Eski. Geri dönüş yapın. | Yalnızca izin verildiyse geri dönüş yapar; zaman aşımı yapılandırılabilir | 10 saniye sonra geri dönüş yapar | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (İzin hatası) , bu laboratuvarın kullandığı uygulama tanımlı bir kod | Harfiyen "başka herhangi bir hata" olduğundan eski | ; asla geri dönüş yapmaz | Geri dönüş yapar | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| SDK sütunundaki bilgiler şuradan alınmıştır: (`-32010`içinde) | L52-114 | `PermissionDeniedError`. SDK, karşılıklı desteklenen bir sürüm olduğunda yeniden dener: | L72-77 | `test_permission_error_on_the_probe_never_falls_back` |

ve diğer tüm JSON-RPC hatalarında `negotiate_auto` gönderir
`mcp/client/_probe.py` (L80-81). Yoklama `-32022` (zaman aşımı)
L68 `initialize` İzin satırı, bu laboratuvarın belirtimin lafzından kasıtlı olarak ayrıldığı tek noktadır. (Şu)sürümleme sayfası
tanınmış modern bir hata dışında her şeyin "eski bir sunucuyu tanımladığını" `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` söyler. Laboratuvar, izin hatasını iki yönde de kanıt saymaz ve).

durur. İstemci bu seçimi her zaman yapabilir: yalnızca modern sürümleri destekleyen bir istemci zaten burada
başarısız olur; izinsiz gönderilen bir
[de](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
izin sorununu çözmez.
Streamable HTTP sonuçları
HTTP'de, her iki dönemi destekleyen bir istemci
MAY `initialize` önce modern bir isteği deneyebilir. Şurada
,

### SHOULD

yanıt gövdesini incelemelidir: tanınmış bir modern hata **yeniden denemek veya isteği düzeltmek gerektiği anlamına gelir; boş ya da tanınmayan bir gövde ise** geri dönüş yapılacağı anlamına gelir
`400 Bad Request`Streamable HTTP **Yanıt** Bu laboratuvar
Deneme
Gövdesi boş 400
([Eski olasılığı. Yalnızca izin verilmişse geri dönüş yapar.](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| 401 veya 403 | , eski sürüme izin verilmiş olsa bile | 5xx, 405, 3xx veya zaman aşımı |
| --- | --- | --- |
| . Kesinti, dönem kanıtı değildir. | Politika kodunda ele alınır; dondurulmuş eş yoktur | `test_http_empty_400_falls_back_only_when_allowed` |
| HTTP kuralı | `PermissionDeniedError`gövdelerle ilgilidir. Bir | `test_http_401_and_403_never_trigger_downgrade` |
| veya | `PeerUnavailableError`şuradan kaynaklanır: | yetkilendirme |

sürümlemeden değil; bu nedenle laboratuvar bunu hiçbir zaman dönem göstergesi olarak değerlendirmez. TypeScript SDK'sının `400` yoklama politikası da aynı kararı verir. SDK 2.3.0'ın `401` bunu yapmaz: HTTP üzerinden, `403` yalın bir 401, JSON-RPC hatasına dönüşür ve istemci sürümü düşürür.
[bu davranışı kaydeder; böylece laboratuvarın onu neden sarmaladığını](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
görebilirsiniz.
Eksik belirtecin yol açtığı sürüm düşürme, asıl sorunu gizler. İstemci `mode="auto"` 2025-11-25 sürümüyle bağlanır, sonra başarısız olur veya daha az özellikle çalışır ve
kimse kimlik bilgilerini kontrol etmez. Dönemi değerlendirmeden önce izin hatalarını yükseltin.
`test_sdk_auto_mode_downgrades_on_a_bare_401` Sessiz sürüm düşürmeyi başarısız kılın
Belirtimin uyumluluk matrisi, yalnızca modern istemcinin eski bir sunucuda başarısız olacağını söyler; istemci

> [!IMPORTANT]
> SHOULD
> önce yoklama yapmalıdır; böylece
> belirlenimci biçimde başarısız olur ve "kullanıcıya eyleme geçirilebilir bir hata sunar"
> sürümleme

## Laboratuvar bunu iki kez uygular:

Bağlantı kurulurken
yoklama eski dönemi gösterdiğinde **hata verir.** İzde
tel üzerinde başarılı bir
([görünmediği ve sonraki her](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
isteğin

1. **içerdiği durum dışında.** `negotiate(allow_legacy=False)` hata verir
   `DowngradeRefusedError` içinde
2. **. Bunu bir CI denetimi olarak kullanın..** `require_modern(records)` Her ikisini de kapsar. `SilentDowngradeError`
   ikinci denetimin neden önemli olduğunu gösterir: `server/discover` yoklama göndermez; bu nedenle
   eski eş, SDK yanıtı reddetmeden önce `2026-07-28` çalıştırır. İz, çağrının çalıştığını `_meta`gösterir ve

`test_client_requiring_modern_fails_loudly_on_old_peer` bunu işaretler.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` Desteklenmiyor, başarısız demek değildir
Bir eş bir yeteneği duyurmadığında veya bir aracı listelemediğinde, laboratuvar `Client(mode="2026-07-28")` 257
258 `tools/call` 259
260 `require_modern` 261

## 262

Bir eş bir yeteneği duyurmadığında veya bir aracı listelemediğinde, laboratuvar
raporlar `unsupported` ve hiçbir şey göndermez. Bir `failed` sonucu, isteğin
gönderildiği ve bir şeylerin bozulduğu anlamına gelir: bir JSON-RPC hatası, `isError`ya da
aracı `outputSchema`bozan bir sonuç. İkisi için farklı düzeltmeler gerekir. Desteklenmiyor
başka bir yol seçmeniz gerektiği anlamına gelir. Başarısız olduysa sorunu araştırmanız gerekir.

tools [araç belirtimi](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
sunucuların **MUST** şemaya uygun yapılandırılmış sonuçlar döndürmesini söyler; istemciler ise
ise **SHOULD** bunları doğrulamalıdır. SDK 2.3.0, doğrulamayı
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) sırasında yapar ve "Invalid structured content returned by tool" hatasını yükseltir (L1154).
laboratuvar bunu `failed`olarak bildirir; her iki dönemde de.

| Durum | Sonuç | Test |
| --- | --- | --- |
| `structuredContent` eşleşiyor `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` bozuluyor `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| resources özelliği olmayan eski eş | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Dil farklılıkları

Her SDK varsayılan olarak 2025-11-25 sürümünü bir yerde kullanmaya devam eder; dolayısıyla tek başına yükseltme yapmak
sizi eski sürümde bırakabilir. Bu tabloda neleri değiştirmeniz gerektiği gösteriliyor. Her kartta ayrıntılar ve kaynak satırları bulunur.
ayrıntılar ve kaynak satırları bulunur.

| Dil | Önce (2025-11-25 tarzı) | Sonra (2026-07-28) | Sürüme düşürme tuzağı | Kaynak | Kart |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` ile `mode="auto"` veya `mode="2026-07-28"` | HTTP üzerinden, `mode="auto"` yalın bir 401 yanıtında sürümü düşürür; sabitleme yoklama göndermez | [v2'ye geçiş](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | İstemci, sunucu ve çekirdek 2.4.0 ile `@modelcontextprotocol/node` 2.1.2; `serveStdio()` veya `createMcpHandler()` ile `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Varsayılan `connect()` hâlâ 2025 el sıkışmasıdır | [2026-07-28 desteği](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Durum bilgili HTTP; `ProtocolVersion` daha eski bir sürümde kaldı | `ProtocolVersion = "2026-07-28"` sunucu ve istemci seçeneklerinde; `WithHttpTransport(o => o.Stateless = true)` | Sürüm sabitlenmemiş istemci, 5 saniyelik bir `DiscoverProbeTimeout`sonrasında geri döner; soğuk başlangıçta bu süre kaçabilir | [v2.0.0 sürümü](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` ve `.client`, eski durum bilgisiz sunucu da dâhil | `io.modelcontextprotocol.modern.server.McpServer` ve `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Eski durum bilgisiz seçenek 2026-07-28 değildir; ayar yapılmazsa Spring AI eski sürümde kalır | [v2.2.0 sürümü](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` ile `ClientLifecycleMode::Discover` veya `Auto`; `with_legacy_session_mode(false)` | `serve()` hâlâ çalışıyor `initialize` | [rmcp-v3.0.0 sürümü](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go ve Ruby bu kursta ele alınmıyor. Şu
[Go ve Ruby başvuru notları](cards/reference-go-ruby.md) Go 1.9.0'ın
`StreamableHTTPOptions.Stateless` ve Ruby 1.13.0'ın abonelik veri yolunu kapsıyor.

> [!NOTE]
> Sürüm farklılıkları, her SDK'nın etiketli sürüm notlarından ve kaynak kodundan alınmıştır.
> Aşağıdaki ortak konuşma dökümü, 2026-12-04 tarihinde her dilde çalıştırılmıştır. Her kartta, yazarının diğer hangi kod parçacıklarını çalıştırdığı belirtilir.
> Her kartta, yazarının diğer hangi kod parçacıklarını çalıştırdığı belirtilir.

### Her dili tek bir konuşma dökümüne göre kontrol edin

Her dilin durum bilgisiz çekirdek sunucusu aynı dokuz adımlı
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ile
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)konuşma dökümünü yeniden oynatır. Her birini şu konumdan çalıştırın:
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Dil | Klasör | Derleme | Konuşma dökümü testi | Buradan çalıştırın |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Evet: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` ardından `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Evet, stdio geçici çözümüyle (aşağıya bakın) |
| C# | `dotnet` | `dotnet restore` ardından `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Evet: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Evet: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Evet: `Ran 1 test`, `OK` |

Komutlarda Windows yolları kullanılır. macOS veya Linux'ta eğik çizgi kullanın.
Örnek CI, beş dilin tümünde aynı konuşma dökümünü çalıştırır.

Konuşma dökümü bir SDK sapması buldu. TypeScript SDK 2.4.0'ın `serveStdio`
ilk modern istekten sonra protokol sürümünü denetlemeyi bırakır; bu nedenle
desteklenmeyen bir sürüm, `-32022`döndürülmesi yerine sunucuya ulaştı. TypeScript
çözümü, her istek için etiketli bir denetim ekler. Sorun
[TypeScript kartında](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
açıklanıyor.

Özellik [matrisi](capability-matrix.md) her özellik ve dil için, bunu kanıtlayan testi, desteklenmesi beklenmeyen durumları
ve bir hücrenin neden DOĞRULANMAMIŞ olduğunu listeler.
ve bir hücrenin neden DOĞRULANMAMIŞ olduğunu listeler.

İsteğe bağlı [tarihli uzaktan gözlem](remote-observations/README.md) şunu gösteriyor:
bu ayrımın neden önemli olduğunu: 5 Aralık'ta Microsoft Learn modern keşfi reddederken, ayrıca seçilen eski bir bağlantı 2025-06-18 üzerinde anlaşmaya vardı.
ayrıca seçilen eski bir bağlantı 2025-06-18 üzerinde anlaşmaya vardı.
Kayıtlar, kursun Temmuz hedefini değiştirmez. Normal laboratuvar çevrimdışı kalır.

## Katmanlar ve araçlar farklı sorulara yanıt verir

- **SDK katmanları.** SDK [listesinde](https://modelcontextprotocol.io/docs/sdk),
  Rust ve Ruby Katman 1, Java ise Katman 2'dir. Bir katman,
  eklenti desteğini garanti etmez: [SDK katmanları sayfasında](https://modelcontextprotocol.io/community/sdk-tiers)
  Tasks gibi uzantıların "hiçbir katman için zorunlu olmadığı" belirtilir.
- **Üç kontrol, üç soru.** Bir paket geri yükleme işlemi, "Sabitlenmiş
  sürümler çözümleniyor mu?" sorusuna yanıt verir. Bir [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  başarısı, "Bu sunucu bu istemciye yanıt verdi mi?" sorusuna yanıt verir. Başarılı bir
  [üst akış uygunluk](https://github.com/modelcontextprotocol/conformance)
  senaryosu ise "Sunucu, senaryonun beklediği şekilde davranıyor mu?" sorusuna yanıt verir.
  Conformance v0.1.16, 2026-07-28 sürümünden önce, 2026-03-27'de yayımlandı; bu nedenle bir senaryonun hedeflediğiniz sürümü kapsadığını kontrol edin.
  Bu üç kontrolün hiçbiri, belirli bir bağlantının hangi sürümü kullandığını söylemez. Bunu
  izleme kaydı
  gösterir.

## Laboratuvarı çalıştırın

Şuradan [`solution/python`](solution/python/README.md)başlayarak sabitlenmiş SDK'yı yükleyin
ve önce modern, sonra eski bir eş deneyin:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Beklenen çıktı:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

İkinci komut, kasıtlı olarak 1 çıkış koduyla sonlanır.
[Python çözümü](solution/python/README.md) sessiz bir
eş, bozuk bir eş ve izin hatasıyla isteği reddeden bir eş daha listeler.

## Doğrulayın

Şuradan `solution/python`çalıştırın:

```powershell
python -W error -m unittest -v test_migration
```

Şunları bekleyin: `Ran 25 tests` ve `OK`. Paket, ağa ihtiyaç duymaz; testler
sessiz bir eşte beklerken uyumak yerine 0,5 saniyelik zaman aşımını kullanır. Ayrıca
şunları da denetler:

- Kaydedilmiş önceki, sonraki ve geri dönüş izleri sırasıyla 2025-11-25'i,
  2026-07-28'i ve kasıtlı bir geri dönüşü kanıtlar; yeni bir yakalama da bunlarla eşleşir
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0, bir `x-mcp-header` ek açıklamasını `float` parametrede
  aracı kaydederken (`test_x_mcp_header_is_validated_at_registration`).
  reddeder. [tools belirtimi](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  ek açıklamaya yalnızca tamsayı, dize ve boole parametrelerinde izin verir.

Python çözümünün [README dosyası](solution/python/README.md#verify) 25 testin tümünü
kanıtladıklarıyla eşleştirir.

## Kaynakların kökeni

- 2026-07-28 belirtimi:
  [stdio geriye dönük uyumluluğu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP geriye dönük uyumluluğu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [sürüm oluşturma](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [yaşam döngüsü](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [araçlar](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  ve [değişiklik günlüğü](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, ayrıca
  `src/mcp/server/mcpserver/tools/base.py`.
  [v2.3.0 sürüm notları](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  kayıt sırasındaki `x-mcp-header` doğrulamayı açıklar (#3620).
- TypeScript, C#, Java, Rust, Go ve Ruby kaynakları her
  [kartta listelenir](#language-deltas).
- Şu bölümdeki dondurulmuş eşler `solution/python` tel baytları için yalnızca standart kitaplığı kullanır; böylece bir SDK yükseltmesi
  gönderdiklerini değiştiremez.

Modülün [öğrenme yoluna dön](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->