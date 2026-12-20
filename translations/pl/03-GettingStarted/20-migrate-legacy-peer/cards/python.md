# Karta migracji Pythona

> Ta lekcja jest zgodna z [specyfikacją MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj tej karty, aby przenieść serwer i klienta MCP w Pythonie z SDK 1.x
(z 2025-11-25 lub wcześniejszej wersji) do MCP Python SDK 2.3.0 (2026-07-28). Python to
ścieżka wykonywalna w laboratorium. Każdy fragment kodu i ślad pokazany tutaj został uruchomiony w `mcp==2.3.0`
Pythonie 3.13. Oficjalny przewodnik to
[Migracja do v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Serwer: `FastMCP` zostaje zastąpiony przez `MCPServer`

Sekcja
[FastMcp przemianowano na MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
w przewodniku opisuje zmianę nazwy. Pakiet `mcp.server.fastmcp` już nie istnieje w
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

Wewnątrz narzędzia `ctx.fastmcp` to teraz `ctx.mcp_server`. Poza tym Twoje `@server.tool()`
funkcje nie ulegają zmianie. W przypadku stdio `server.run()` zwraca
`server/discover` oraz dla każdego żądania `_meta` dla wersji 2026-07-28, a nadal akceptuje
uzgadnianie `initialize` ze starszym klientem. Dlatego jeden proces może
wygenerować oba poniższe ślady: przed zmianą i po niej.

## Klient: jawne warstwowanie zastępuje `Client(target)`

W wersji 1.x samodzielnie tworzono trzy warstwy: transport, sesję i
`initialize` uzgadnianie. Ten układ warstw nadal działa w wersji 2.3.0 i nadal obsługuje
wersję 2025-11-25. W ten sposób laboratorium przechwytuje ślad sprzed zmian (`capture_before` w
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

W wersji 2.3.0 `Client` zarządza wszystkimi trzema warstwami i wybiera protokół za pomocą `mode`
([Klient domyślnie używa trybu mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Co najpierw jest przesyłane przez sieć | W przypadku `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (domyślnego ustawienia) | `server/discover`. W przypadku odpowiedzi ze starszej wersji następuje powrót do `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Nic. Klient przyjmuje wersję bez sondowania. | `2026-07-28` |
| `"legacy"` | `initialize`, bajt po bajcie tak jak w wersji 1.x. | `2025-11-25` |

Trzecia kolumna zawiera wypisane `client.protocol_version` uzyskane przez uruchomienie
fragmentu kodu w każdym trybie. Pole `mode` i jego docstring znajdują się w
`mcp/client/client.py` wierszach L335-342, a `Client.__aenter__` (wierszach L452-475) gałęziach
na tej podstawie: `"legacy"` wywołuje `initialize`, `"auto"` wywołuje `negotiate_auto`, a
wymuszenie wywołuje `adopt` bez sondowania (wierszu L467).

### Dwa ustawienia domyślne, które warto znać, zanim zaczniesz na nich polegać

- **`mode="auto"` wraca do poprzedniego trybu przy niemal każdym błędzie.** `negotiate_auto`
  (`mcp/client/_probe.py` wierszach L52-114) wywołuje `initialize()` w przypadku każdego błędu JSON-RPC
  z wyjątkiem błędu -32022, gdy nie ma wspólnej wersji (wierszach L71-81). W przypadku HTTP
  transport zamienia zwykły błąd 401 na błąd JSON-RPC, więc brak tokenu
  powoduje obniżenie wersji połączenia. Test
  `test_sdk_auto_mode_downgrades_on_a_bare_401` to odnotowuje. Laboratorium ma bardziej restrykcyjne
  `negotiate()` ustawienie: błąd uprawnień lub HTTP 401/ani 403 nie wybierają
  wersji.
- **Wymuszone ustawienie `mode` nie wysyła sondowania.** W przypadku starego serwera, który nie sprawdza
  wersji `initialize`, pierwsze żądanie jest rzeczywistym `tools/call`, a stary
  serwer je wykonuje. SDK odrzuca odpowiedź później, ponieważ wynik nie zawiera
  wersji `resultType`. Test
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` pokazuje,
  że wywołanie nastąpiło, zanim klient to zauważył. Jeśli skutki uboczne mają znaczenie, najpierw wykonaj sondowanie
  za pomocą `negotiate()` w tym laboratorium albo użyj `mode="auto"` własnej obsługi
  uwierzytelniania.

Limit czasu sondowania w `mode="auto"` wynosi `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` wiersz L68). Nie jest to `Client` argument, więc laboratorium
`negotiate()` zamiast tego używa `probe_timeout` , a testy przekazują 0,5 sekundy.

## Przechwycony ślad

Oto to samo wywołanie `get_forecast` wobec tego samego `modern_peer.py`, z
zatwierdzonych śladów. Wiersze są skrócone za pomocą `…`.

**Przed zmianą** (`traces/before-2025-11-25.jsonl`): uzgadnianie, a następnie zwykłe żądania.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Po zmianie** (`traces/after-2026-07-28.jsonl`): jedna sonda, a następnie każde żądanie
zawiera własną `_meta`, a każdy wynik ma `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Zmiany nazw importów tego nie pokazują. Ślad tak: brak `initialize`, brak
`notifications/initialized`, a wersja w każdym żądaniu. `prove_revision()`
w `probe_client.py` odczytuje ślad i zwraca `legacy 2025-11-25` dla
pierwszego pliku oraz `modern 2026-07-28` dla drugiego.
`test_committed_traces_prove_old_and_new` sprawdza to, a
`test_fresh_captures_match_the_committed_traces` kończy się niepowodzeniem, jeśli nowy przechwycony ślad
różni się od zatwierdzonych plików.

## Kontrole SDK 2.3 `x-mcp-header` podczas rejestrowania narzędzia

Strona narzędzi z 2026-07-28 stwierdza, że `x-mcp-header` „MUSI być stosowane wyłącznie do
parametrów o typach prostych (integer, string, boolean). Parametry typu
number są niedozwolone”
([Definicje narzędzi](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Od wersji 2.3.0 SDK sprawdza to podczas rejestrowania narzędzia, a nie wtedy, gdy klient
je wywołuje. Informacje o wydaniu
[wersji 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
podają `@mcp.tool()`, `add_tool`, a `Tool.from_function` zgłaszają
`InvalidSignature` (PR #3620). W zainstalowanym SDK wyjątek jest zgłaszany w
`mcp/server/mcpserver/tools/base.py` wierszu L109, a reguły znajdują się w
`mcp/shared/inbound.py` wierszach L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` dowodzi tego: `float`
parametr powoduje wyjątek przy dekoratorze, a ta sama adnotacja parametru `str`
powoduje jego rejestrację. Jeśli serwer w wersji 1.x miał adnotację nagłówka dla parametru `float`,
`str | None`, listy lub wyliczenia, teraz kończy się to błędem w czasie importu. W przypadku
opcjonalnego nagłówka informacje o wydaniu podają
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Inne zmiany nazw, na które możesz trafić

Zgodnie z [przewodnikiem migracji](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` zostaje zastąpione przez `MCPError`
  ([McpError przemianowano](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` zostało usunięte. Użyj `streamable_http_client`albo przekaż ciąg URL do
  usuniętego `Client`
  ([streamablehttp_client klienta streamablehttp_client](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` i `httpx-sse` zastąpiono przez `httpx2`
  ([zamianę httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Jeśli przepływ pracy stdio polega na inicjowanym przez serwer próbkowaniu, wywoływaniu lub
  korzeniach, przewodnik zaleca przekazanie `mode="legacy"`. Połączenie z 2026-07-28
  odrzuca je za pomocą `NoBackChannelError`.

## Uruchom wspólny zapis przebiegu

Lekcja dotycząca [bezstanowego rdzenia](../../17-stateless-core/README.md) zawiera jeden
[zapis komunikacji sieciowej,](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) który musi odtworzyć serwer każdego
języka. Od
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Oczekiwane wyniki: `Ran 1 test` oraz `OK`. Taki wynik zaobserwowano w przypadku tej karty.

Następnie uruchom zestaw testów tego laboratorium z katalogu
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (zobacz plik
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Oczekiwane wyniki: `Ran 20 tests` oraz `OK`.

Wróć do [przeglądu lekcji](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->