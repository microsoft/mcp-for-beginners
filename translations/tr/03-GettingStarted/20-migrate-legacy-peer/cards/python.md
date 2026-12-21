# Python geçiş kartı

> Bu ders [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu kartı, bir Python MCP sunucusunu ve istemcisini SDK 1.x sürümünden
(2025-11-25 ve öncesinden) MCP Python SDK 2.3.0'a taşımak için kullanın (2026-07-28). Python,
laboratuvarın çalıştırılabilir izidir. Buradaki her kod parçası ve iz, `mcp==2.3.0`
Python 3.13 üzerinde çalıştırıldı. Resmî kılavuz
[v2'ye geçiş](https://py.sdk.modelcontextprotocol.io/migration/).

## Sunucu: `FastMCP` şuna dönüşür `MCPServer`

Kılavuzun
[FastMCP adı MCPServer olarak değiştirildi](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
bölümünde bu ad değişikliği açıklanıyor. Artık `mcp.server.fastmcp` paket mevcut değil
2.3.0.

```python
# Before: SDK 1.x
from mcp.server.fastmcp import FastMCP

server = FastMCP("modern-weather")
```

```python
# After: SDK 2.3.0 (solution/python/modern_peer.py)
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Bir araç içinde, `ctx.fastmcp` artık `ctx.mcp_server`. İşlevleriniz bunun dışında değişmez. stdio üzerinde, `@server.tool()`
İşlevleriniz bunun dışında değişmez. stdio üzerinde, `server.run()` yanıt verir
`server/discover` ve istek başına `_meta` 2026-07-28 için, ayrıca şunu kabul etmeyi sürdürür
bir `initialize` eski bir istemciden gelen el sıkışmayı. Bu nedenle tek bir süreç
aşağıdaki önceki ve sonraki izlerin ikisini de üretebilir.

## İstemci: katmanları açıkça kurma yöntemi `Client(target)`

1.x'te üç katmanı kendiniz kuruyordunuz: bir taşıma katmanı, bir oturum ve bir
`initialize` el sıkışma. Bu katmanlama 2.3.0'da da çalışır ve hâlâ şu protokolü konuşur
2025-11-25. Laboratuvarın önceki izi bu şekilde yakalaması (`capture_before` içinde
`probe_client.py`).

```python
# Before: explicit transport, session, and handshake
from mcp import ClientSession, StdioServerParameters, stdio_client

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        init = await session.initialize()  # always 2025-11-25 here
        result = await session.call_tool("get_forecast", {"city": "Seattle"})
```

2.3.0'da, `Client` üç katmanın tümünü yönetir ve protokolü şu ayarla seçer `mode`
([İstemci varsayılan olarak mode='auto' değerini kullanır](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Önce kablo üzerinden gönderilen | Şu sürüme karşı `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (varsayılan) | `server/discover`. Eski bir yanıt gelirse, şu sürüme geri döner `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Hiçbir şey. İstemci, yoklama yapmadan sürümü benimser. | `2026-07-28` |
| `"legacy"` | `initialize`, 1.x'tekiyle bayt bayt aynıdır. | `2025-11-25` |

Üçüncü sütun, çalıştırıldığında yazdırılan `client.protocol_version` şeydir;
her modla kod parçacığını çalıştırmanın. Şu `mode` alanı ve docstring'i burada bulunur
`mcp/client/client.py` L335-342'de, ve `Client.__aenter__` (L452-475) dallar
buna göre işlem yapar: `"legacy"` çağırır `initialize`, `"auto"` çağırır `negotiate_auto`, ve
sabit sürüm çağrıları `adopt` yoklama yapmadan (L467).

### Güvenmeden önce bilmeniz gereken iki varsayılan

- **`mode="auto"` neredeyse tüm hatalarda geri dönüş yapar.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) çağrılar `initialize()` her JSON-RPC
  hatası için; karşılıklı bir sürüm yoksa -32022 bunun dışındadır (L71-81). HTTP üzerinden,
  taşıma katmanı yalın bir 401'i JSON-RPC hatasına dönüştürür; bu nedenle eksik bir belirteç
  bağlantının daha eski sürüme düşmesine neden olur. Test
  `test_sdk_auto_mode_downgrades_on_a_bare_401` bunu kaydeder. Laboratuvarın
  `negotiate()` daha katıdır: izin hatası veya HTTP 401/403 hiçbir zaman bir dönemi seçmez
  bir dönemi.
- **Sabitlenmiş bir sürüm `mode` yoklama göndermez.** Kontrol etmeyen eski bir sunucuya karşı
  şunu `initialize`gönderilen ilk istek gerçek `tools/call`olur ve eski
  sunucu bunu çalıştırır. SDK yanıtı sonradan reddeder; çünkü sonuçta
  bulunmaz `resultType`. Test
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` çağrının istemci farkına varmadan önce çalıştığını gösterir. Yan etkiler önemliyse, önce yoklama yapın
  çağrının istemci farkına varmadan önce çalıştığını gösterir. Yan etkiler önemliyse, önce yoklama yapın
  şununla `negotiate()` bu laboratuvarda veya şunu kullanın `mode="auto"` kendi kimlik doğrulama
  işleme mantığınızla.

Şu dosyadaki yoklama zaman aşımı `mode="auto"` şudur `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Bu bir `Client` bağımsız değişken değildir; bu nedenle laboratuvarın
`negotiate()` bunun yerine şunu kullanır `probe_timeout` ve testler 0,5 saniye geçirir.

## Yakalanan iz

İşte aynı `get_forecast` aynı `modern_peer.py`karşı yapılan çağrı;
kaydedilmiş izlerden. Satırlar şu araçla kısaltılmıştır `…`.

**Önce** (`traces/before-2025-11-25.jsonl`): bir el sıkışma, ardından yalın istekler.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Sonra** (`traces/after-2026-07-28.jsonl`): bir yoklama, ardından her istek
kendi `_meta`değerini taşır ve her sonuçta bir `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Yeniden adlandırılan içe aktarımlar bunların hiçbirini göstermez. İz ise gösterir: ne `initialize`ne de
`notifications/initialized`ve her istekte bir sürüm var. `prove_revision()`
şu dosyadaki `probe_client.py` bir izi okur ve şunu döndürür `legacy 2025-11-25` şunu
ilk dosya için, `modern 2026-07-28` ikincisi için.
`test_committed_traces_prove_old_and_new` bunu denetler ve
`test_fresh_captures_match_the_committed_traces` yeni bir yakalama
kaydedilmiş dosyalardan farklıysa başarısız olur.

## SDK 2.3 denetimleri `x-mcp-header` bir aracı kaydederken

2026-07-28 araçlar sayfası şöyle diyor: `x-mcp-header` "YALNIZCA şu türdeki
parametrelere uygulanmalıdır: ilkel türler (tamsayı, dize, boole). Şu türdeki parametrelere
number türüne izin verilmez"
([Araç tanımları](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
2.3.0'dan itibaren SDK, bunu bir istemci aracı çağırdığında değil, aracı kaydettiğinizde uygular. Şu
2.3.0
[sürüm notları](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
şunu söylüyor: `@mcp.tool()`, `add_tool`, ve `Tool.from_function` şunu yükseltir
`InvalidSignature` (PR #3620). Yüklü SDK'da yükseltme şurada yapılır
`mcp/server/mcpserver/tools/base.py` L109'da, kurallar ise şuradadır
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` bunu kanıtlar: `float`
parametresi dekoratörde hata verir; aynı açıklama bir `str`
parametresi için kaydedilir. 1.x sunucusunda bir `float`,
`str | None`parametresi, liste veya enum parametresi üzerinde başlık açıklaması varsa artık içe aktarma sırasında hata verir. İsteğe bağlı bir
başlık için sürüm notlarında şu öneriliyor:
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Karşılaşacağınız diğer yeniden adlandırmalar

Şuradaki [geçiş kılavuzuna göre](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` artık şudur `MCPError`
  ([McpError yeniden adlandırıldı](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` kaldırıldı. Şunu kullanın `streamable_http_client`, ya da bir
  URL dizesini şuna aktarın `Client`
  ([streamablehttp_client kaldırıldı](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` ve `httpx-sse` şunlarla değiştirildi `httpx2`
  ([httpx2 değişimi](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- stdio iş akışınız sunucu tarafından başlatılan örnekleme, bilgi isteme veya
  kökler özelliklerine dayanıyorsa kılavuz şunu aktarmanızı söylüyor `mode="legacy"`. 2026-07-28 bağlantısı
  bunları şu hatayla reddeder `NoBackChannelError`.

## Paylaşılan transkripti çalıştırın

Şu [durumsuz çekirdek dersi](../../17-stateless-core/README.md) tek bir
[kablo transkriptine](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) sahiptir; her
dilin sunucusu bunu yeniden oynatmalıdır. Şuradan
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Şunları bekleyin: `Ran 1 test` ve `OK`. Bu sonuç bu kart için gözlemlendi.

Ardından bu laboratuvarın test paketini şuradan çalıştırın:
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (README dosyasına bakın
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Şunları bekleyin: `Ran 20 tests` ve `OK`.

Şuraya dönün: [dersin genel görünümü](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->