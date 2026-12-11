# Python 마이그레이션 안내서

> 이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 안내서를 사용해 Python MCP 서버와 클라이언트를 SDK 1.x에서
(2025-11-25 및 그 이전) MCP Python SDK 2.3.0으로 (2026-07-28)로 옮기세요. Python은
실행 가능한 실습 트랙입니다. 여기에 있는 모든 스니펫과 추적 기록은 `mcp==2.3.0`
Python 3.13에서 실행했습니다. 공식 가이드는
[v2로 마이그레이션](https://py.sdk.modelcontextprotocol.io/migration/).

## 서버: `FastMCP` 로 바뀝니다 `MCPServer`

가이드의
[FastMCP가 MCPServer로 이름 변경](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
섹션에 이름 변경이 설명되어 있습니다. 이제 `mcp.server.fastmcp` 패키지는 더 이상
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

도구 내부에서 `ctx.fastmcp` 은 이제 `ctx.mcp_server`. 그 외에는 함수가 달라지지 않습니다. stdio에서는 `@server.tool()`
이 응답합니다 `server.run()` 와 요청별
`server/discover` 은 2026-07-28용이며, 여전히 `_meta` 을 허용합니다
이전 클라이언트와의 핸드셰이크. 따라서 하나의 프로세스에서 아래의 이전 및 이후 추적 기록을 모두 `initialize` 생성할 수 있습니다.
아래의 이전 및 이후 추적 기록을 모두 생성할 수 있습니다.

## 클라이언트: 명시적 계층화에서 `Client(target)`

1.x에서는 전송, 세션,
`initialize` 핸드셰이크라는 세 계층을 직접 구성했습니다. 이러한 계층화는 2.3.0에서도 계속 작동하며, 여전히
2025-11-25를 사용합니다. 실습에서는 이를 통해 이전 추적 기록을 캡처합니다 (`capture_before` 에서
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

2.3.0에서는 `Client` 세 계층을 모두 담당하며 다음을 사용해 프로토콜을 선택합니다 `mode`
([클라이언트 기본 모드는 mode='auto'입니다](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | 먼저 전송되는 내용 | 대상 서버가 `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (기본값) | `server/discover`입니다. 이전 버전의 응답에서는 다음으로 대체됩니다 `initialize`. | `2026-07-28` |
| `"2026-07-28"` | 아무것도 없습니다. 클라이언트는 탐색 과정 없이 버전을 채택합니다. | `2026-07-28` |
| `"legacy"` | `initialize`, 1.x와 바이트 단위까지 동일합니다. | `2025-11-25` |

세 번째 열은 실행 시 출력되는 `client.protocol_version` 입니다. 각 모드로
스니펫을 실행한 결과입니다. 해당 `mode` 필드와 독스트링은 다음 위치에 있습니다
`mcp/client/client.py` L335-342에, 그리고 `Client.__aenter__` (L452-475에는) 분기가 있습니다
이에 따라 `"legacy"` 호출하고 `initialize`, `"auto"` 호출하며 `negotiate_auto`그리고 고정 버전은
탐색 없이 `adopt` 을 호출합니다 (L467).

### 의존하기 전에 알아둘 두 가지 기본 동작

- **`mode="auto"` 은 거의 모든 오류에서 대체 동작을 합니다.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) 을 호출합니다 `initialize()` 모든 JSON-RPC
  오류에 대해, 상호 지원 버전이 없는 -32022는 예외입니다 (L71-81). HTTP에서는
  전송 계층이 인증 토큰이 없는 상태에서 발생한 401 응답을 JSON-RPC 오류로 변환하므로, 토큰이 없으면
  연결이 다운그레이드됩니다. 테스트에서 이를
  `test_sdk_auto_mode_downgrades_on_a_bare_401` 기록합니다. 실습의
  `negotiate()` 은 더 엄격합니다. 권한 오류 또는 HTTP 401/403 응답이 발생해도
  구버전으로 전환되지 않습니다.
- **고정된 버전은 `mode` 탐색 요청을 보내지 않습니다.** 을 확인하지 않는 이전 서버에서는
  을 `initialize`처음 보낸 요청이 실제 `tools/call`요청이 되고, 이전
  서버가 이를 실행합니다. SDK는 결과에
  이 없기 때문에 `resultType`그 후 응답을 거부합니다. 테스트에서
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` 보여 주듯이
  클라이언트가 알아차리기 전에 호출이 실행됩니다. 부수 효과가 중요하다면 먼저 탐색하세요
  을 사용해 `negotiate()` 이 실습에서는 `mode="auto"` 자체 인증
  처리와 함께 사용하세요.

의 탐색 제한 시간은 `mode="auto"` 입니다 `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). 이는 `Client` 인수가 아니므로 실습에서는
`negotiate()` 대신 `probe_timeout` 을 사용하며, 테스트에서는 0.5초를 전달합니다.

## 캡처된 추적 기록

다음은 동일한 `get_forecast` 호출을 동일한 `modern_peer.py`대상으로 실행한 결과이며,
커밋된 추적 기록에서 가져왔습니다. 줄은 다음을 사용해 잘라 냈습니다 `…`.

<strong>이전</strong> (`traces/before-2025-11-25.jsonl`): 핸드셰이크 후 본문 없는 요청이 이어집니다.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

<strong>이후</strong> (`traces/after-2026-07-28.jsonl`): 탐색 요청 한 번 후 모든 요청에
자체 `_meta`가 포함되고, 모든 결과에는 `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

이름이 바뀐 import만으로는 이런 차이가 드러나지 않습니다. 추적 기록에는 다음이 나타납니다. `initialize`도 없고,
`notifications/initialized`도 없으며, 모든 요청에 버전이 포함됩니다. `prove_revision()`
은 `probe_client.py` 추적 기록을 읽고 `legacy 2025-11-25` 을 반환합니다
첫 번째 파일에 대해, `modern 2026-07-28` 는 두 번째 파일에 대해 반환합니다.
`test_committed_traces_prove_old_and_new` 이를 확인하고,
`test_fresh_captures_match_the_committed_traces` 새 캡처 내용이
커밋된 파일과 다르면 실패합니다.

## SDK 2.3의 검사 `x-mcp-header` 도구를 등록할 때

2026-07-28 도구 페이지에는 다음과 같이 나와 있습니다 `x-mcp-header` “다음에만 적용해야 합니다
원시 타입의 매개변수 (정수, 문자열, 불리언)을 가진 매개변수입니다.
number 타입은 허용되지 않습니다”
([도구 정의](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
2.3.0부터 SDK는 클라이언트가 도구를 호출할 때가 아니라 도구를 등록할 때 이를 적용합니다.
2.3.0
[릴리스 노트에는](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
라고 나와 있습니다 `@mcp.tool()`, `add_tool`, 그리고 `Tool.from_function` 을 발생시킵니다
`InvalidSignature` (PR #3620). 설치된 SDK에서 예외 발생 지점은
`mcp/server/mcpserver/tools/base.py` L109에 있으며, 규칙은
`mcp/shared/inbound.py` L191-232에 있습니다.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` 에서 이를 확인할 수 있습니다. `float`
매개변수는 데코레이터에서 예외를 발생시키지만, 동일한 주석을 `str`
매개변수에 사용하면 등록됩니다. 1.x 서버에서 헤더 주석을 사용한 매개변수가 `float`,
`str | None`, 목록 또는 열거형이었다면 이제 import 시점에 실패합니다. 선택적 헤더의 경우
릴리스 노트에 다음이 나와 있습니다
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## 그 밖에 마주칠 이름 변경

다음 [마이그레이션 가이드](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` 은 이제 `MCPError`
  ([McpError 이름 변경](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` 은 제거되었습니다. 다음을 사용하거나 `streamable_http_client`, 또는 다음에
  URL 문자열을 전달하세요 `Client`
  ([streamablehttp_client 제거됨](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` 과 `httpx-sse` 은 다음으로 대체됩니다 `httpx2`
  ([httpx2 교체](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- stdio 워크플로에서 서버가 시작하는 샘플링, 정보 요청 또는
  루트에 의존한다면 가이드에 따라 다음을 전달하세요 `mode="legacy"`. 2026-07-28 연결은
  을 사용해 이를 거부합니다 `NoBackChannelError`.

## 공유 트랜스크립트 실행

의 [상태 비저장 코어 강의](../../17-stateless-core/README.md) 에는 하나의
[와이어 트랜스크립트](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 가 있으며, 모든
언어의 서버가 이를 재생해야 합니다. 다음 위치에서
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

다음을 예상합니다 `Ran 1 test` 및 `OK`. 이 안내서에서 해당 결과를 확인했습니다.

그런 다음 다음 위치에서 이 실습의 테스트 모음을 실행합니다
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (그 안의
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

다음을 예상합니다 `Ran 20 tests` 및 `OK`.

다음으로 돌아가기: [강의 개요](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->