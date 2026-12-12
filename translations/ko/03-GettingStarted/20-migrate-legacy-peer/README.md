# 11월 버전 피어를 마이그레이션하고 실행된 프로토콜을 입증하기

> 이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

SDK를 업그레이드해도 연결에서 어떤 프로토콜을 사용하는지는 알 수 없습니다.
2026-07-28용으로 빌드된 클라이언트도 구형
서버와는 2025-11-25로 통신할 수 있으며, 아무 문제도 발생하지 않습니다. 이 실습에서는 구형 및 신형 피어를 조사하고, 허용한 경우에만
11월 개정판으로 폴백한 다음, 어떤 개정판이 실행되었는지 입증하는 와이어 추적을
기록합니다.

전화 통화라고 생각해 보세요. 처음에 “새 방언을 할 줄 아세요?”라고 묻습니다.
상대가 새 방언으로 답하면 계속 대화합니다. “네, 하지만 이 버전들만 됩니다”라고
답하면 그중 하나를 선택해 새 방언을 유지합니다. 상대가
혼란스러워하거나 대답하지 않으면, 허용된 경우에만 구형 방언으로 전환합니다.
그리고 “이 번호로 전화할 권한이 없습니다”라고 하면
방언을 바꾸지 않습니다. 먼저 허가를 받으러 갑니다.

## 학습 목표

- 와이어에서 2025-11-25 연결과 2026-07-28 연결을 비교합니다.
- 다음으로 프로브하고 `server/discover` 사양에 정의된 모든 결과를 처리합니다.
- 2026-07-28을 요구하는 클라이언트를 만들어 폴백하지 않고 명확히 실패하도록 합니다.
- 권한 오류가 폴백 로직에 들어가지 않도록 합니다.
- 지원되지 않는 기능과 실패한 기능을 구분해 보고합니다.
- Python, TypeScript, C#, Java, Rust의 마이그레이션 차이를 찾고
  각 언어를 하나의 공통 와이어 기록과 대조합니다.

## 사전 요구 사항

먼저 [상태 비저장 요청과 명시적 핸들](../17-stateless-core/README.md)
을 완료하세요. 여기서는 `server/discover`, 요청별 `_meta`, 그리고 이 실습에서 재사용하는 공통
와이어 기록을 소개합니다.

| 언어 | 런타임 | 고정된 SDK | 안내 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 솔루션](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript 솔루션](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# 솔루션](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust 솔루션](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java 솔루션](solution/java/README.md) |

실습은 오프라인으로 진행됩니다. 모든 피어는 로컬 프로세스이며, 클라우드 리소스나
자격 증명이 필요하지 않습니다. 기본 트랙은 Python이며, 고정된 Python 피어는
의 [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) 에서 모든 언어를 지원합니다. TypeScript,
C#, Rust, Java 솔루션은 각자의 SDK로 동일한 피어를 구동하고 자체 추적을
기록합니다. Java SDK 2.2.0에는 자동 폴백이 없으므로 Java
솔루션에서는 다운그레이드를 명시적으로 선택합니다. 각 언어에는
[마이그레이션 카드](#language-deltas)도 제공됩니다. Go는 참고 자료만 제공합니다.

## 개정판 간 변경 사항

의 [2026-07-28 변경 로그](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
에서는 `initialize` 핸드셰이크와 세션 (SEP-2575, SEP-2567)을 제거합니다. 이
행들은 와이어에서 확인할 수 있는 변경 사항입니다.

| | 2025-11-25 (이전) | 2026-07-28 (이후) |
| --- | --- | --- |
| 시작 | `initialize`, 그다음 `notifications/initialized` | 선택 사항인 `server/discover` 프로브 |
| 버전이 저장되는 위치 | 핸드셰이크에서, 연결당 한 번 | 모든 요청의 `_meta` 에 |
| 서버 ID | `serverInfo` 의 `initialize` 결과에 | `io.modelcontextprotocol/serverInfo` 결과에 `_meta` |
| 상태 | 연결당 하나의 세션 (`Mcp-Session-Id` HTTP에서) | 없음. 각 요청은 독립적으로 처리 ([수명 주기](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| 결과 | 일반 결과 객체 | 다음을 포함합니다: `resultType`, 예를 들어 `"complete"` (SEP-2322). 목록 결과에는 다음도 포함됩니다: `ttlMs` 및 `cacheScope` (SEP-2549) |
| 버전 불일치 | 서버가 응답에서 버전을 선택 | `-32022` `UnsupportedProtocolVersionError` 을 사용한 `data.supported` ([버전 관리](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Python에서 서버 변경은 작습니다. `MCPServer` 이 `FastMCP`을 대체하며,
동일한 프로세스가 여전히 구형 클라이언트의 핸드셰이크를 받아들입니다. 그래서 하나의 서버에서
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)을 생성해 이전 버전과
이후 버전의 추적을 아래에 제시합니다.

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

다운그레이드가 숨어 있는 곳은 클라이언트 변경입니다. 직접 만든 계층은 여전히
SDK 2.3.0에서 2025-11-25를 사용합니다. `Client` 은 기본적으로 프로브를 수행합니다.

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

에는 [Python 카드](cards/python.md) 에 이전 버전과 이후 버전의 전체 내용과
모드 표 및 캡처한 추적이 있습니다.

## 와이어 읽기: 이전 버전, 이후 버전, 폴백

이것은 주석이 달린 실습용 기록입니다. 커밋된 세 가지 추적을 바탕으로
만들었습니다. [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)에서 확인할 수 있습니다. 각 `→` 또는 `←`
행은 JSON-RPC 메시지 하나를 나타내며, 필드는 축약되어 있고 `…` 는 필드가 생략된 위치를 표시합니다.
`→` 은 클라이언트에서 서버로, `←` 은 서버에서 클라이언트로 보내는 메시지입니다.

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

추적 파일에는 `event` 과 같은 `probe` 기록도 포함됩니다. `negotiated`.
이는 클라이언트의 메모이지 와이어 메시지가 아닙니다. `prove_revision()` 은 이를
무시하고 메시지만으로 시대를 판단합니다.

> [!TIP]
> 이 기록은 읽기 위한 것입니다. 기계 검증용 기록은
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 에
> 있는 상태 비저장 핵심 강의에서 확인할 수 있습니다. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> 은 모든 언어의 서버에 이 기록을 재생합니다. 예시는
> [모든 언어를 하나의 기록과 대조하기](#check-every-language-against-one-transcript).

## 폴백 시점 결정

의 [stdio 하위 호환성 규칙](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
에 따르면 두 시대를 모두 지원하는 클라이언트는 **해야 합니다** 을 사용해 `server/discover`
다른 요청을 보내기 전에 프로브해야 합니다. 결과에 따라 사용할 시대가 결정됩니다.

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

폴백은 **해서는 안 됩니다** 특정 오류 코드 하나에 따라 결정되어서는 안 됩니다. 구형
서버는 알 수 없는 사전`initialize` 요청에 대해 “구현에 따라 정의된
오류 ((일반적으로 `-32601` 또는 `-32602`) 아예 응답하지 않음)”을 반환하기 때문입니다
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio 결과

| 프로브 결과 | 사양의 판정 | 이 실습의 `negotiate()` | SDK 2.3.0 `mode="auto"` | 테스트 |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | 최신 버전입니다. 다음에서 버전을 선택합니다: `supportedVersions`. | 최신 | 최신 | `test_discover_success_runs_modern` |
| (b) `-32022` 상호 지원 버전을 | 최신 버전입니다. 목록에 있는 버전을 사용하고 폴백하지 않습니다. | 해당 버전으로 한 번 재시도 | 한 번 재시도 | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, 상호 지원 버전이 없음 | 최신 버전입니다. 폴백하지 않습니다. | `NoMutualVersionError` | 다음의 경우 예외 발생 `supported` 최신 버전만 나열합니다. 그렇지 않으면 폴백합니다 | `test_no_mutual_version_never_falls_back` |
| `-32020` 또는 `-32021` | 인식된 최신 오류는 최신 서버임을 나타냅니다 | `ModernPeerError` | 폴백 | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, 그 밖의 오류, 또는 `DiscoverResult` | 구형 버전입니다. 폴백합니다. | 허용된 경우에만 폴백 | 폴백 | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) 시간 초과 내에 응답 없음 | 구형 버전입니다. 폴백합니다. | 허용된 경우에만 폴백하며, 시간 초과는 주입할 수 있습니다 | 10초 후 폴백 | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| 권한 오류 (`-32010`, 이 실습에서 사용하는 구현 정의 코드) | 문자 그대로 해석하면 “그 밖의 모든 오류”이므로 구형 버전입니다 | `PermissionDeniedError`; 폴백하지 않습니다 | 폴백 | `test_permission_error_on_the_probe_never_falls_back` |

SDK 열의 내용은 `negotiate_auto` 의
`mcp/client/_probe.py` (L52-114)에서 가져왔습니다. SDK는 상호 지원 버전일 때 재시도하고 `-32022` (L72-77)
을 보내며 `initialize` 그 밖의 모든 JSON-RPC 오류에 대해 (L80-81)를 보냅니다. 프로브
시간 초과는 `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

권한 행은 사양의 문언에서 실습이 의도적으로 벗어난 한 가지 부분입니다.
의
[버전 관리 페이지](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
에서는 인식된 최신 오류가 아닌 모든 경우가 “구형
서버임을 나타낸다”고 합니다. 실습에서는 권한 오류를 어느 쪽의 증거도 되지 않는 것으로 보고
중단합니다. 클라이언트는 언제든 이렇게 할 수 있습니다. 최신 버전만 지원하는 클라이언트는 여기서 어차피 실패하며,
권한 없이 전송한 `initialize` 으로는
권한 문제가 해결되지 않습니다.

### Streamable HTTP 결과

HTTP에서는 두 시대를 모두 지원하는 클라이언트가 **할 수 있습니다** 먼저 최신 요청을 시도합니다.
`400 Bad Request`에서 **해야 합니다** 본문을 검사해야 합니다. 인식된 최신 오류라면 요청을 재시도하거나 수정하고, 본문이 비어 있거나 인식할 수 없는 경우에는
폴백합니다
Streamable HTTP
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| 응답 | 이 실습의 | 테스트 |
| --- | --- | --- |
| 빈 본문을 포함한 400 | 구형 후보입니다. 허용된 경우에만 폴백합니다. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 또는 403 | `PermissionDeniedError`구형 버전이 허용된 경우에도 | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx 또는 시간 초과 | `PeerUnavailableError`입니다. 서비스 중단은 시대를 판단할 근거가 아닙니다. | 정책 코드로 다룹니다. 고정된 피어는 없습니다 |

HTTP 규칙은 `400` 본문을 기준으로 합니다. `401` 또는 `403` 은
[인증](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
에서 비롯되는 것이지 버전 관리가 아니므로, 실습에서는 이를 시대를 판단하는 근거로 절대 읽지 않습니다. TypeScript SDK의
프로브 정책도 같은 판단을 합니다. SDK 2.3.0의 `mode="auto"` 은 그렇지 않습니다. HTTP에서는
단순한 401 응답이 JSON-RPC 오류가 되어 클라이언트가 다운그레이드합니다.
`test_sdk_auto_mode_downgrades_on_a_bare_401` 은 그 동작을 기록하므로
실습이 왜 이를 감싸는지 확인할 수 있습니다.

> [!IMPORTANT]
> 토큰이 없어서 발생한 다운그레이드는 실제 문제를 감춥니다. 클라이언트는
> 2025-11-25로 연결한 다음 나중에 실패하거나, 기능이 줄어든 상태로 작동하며
> 아무도 자격 증명을 확인하지 않습니다. 시대를 고려하기 전에
> 권한 오류를 발생시키세요.

## 조용한 다운그레이드를 실패 처리하기

사양의 호환성 행렬에 따르면 최신 전용 클라이언트가 구형
서버에 연결하면 실패하며, 클라이언트는 **해야 합니다** 먼저 프로브해
결정적으로 실패하고 “사용자에게 실행 가능한 오류를 표시”해야 합니다
([버전 관리](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
실습에서는 이를 두 번 적용합니다.

1. **연결 시.** `negotiate(allow_legacy=False)` 은
   `DowngradeRefusedError` 프로브 결과가 구형이라고 나오면 예외를 발생시킵니다.
2. **추적으로.** `require_modern(records)` 은 `SilentDowngradeError`
   와이어에 성공적인 `server/discover` 이 있고 이후 모든
   요청에 `2026-07-28` 이 포함되었음을 확인하지 않으면 예외를 발생시킵니다 `_meta`. CI 가드로 사용하세요.

`test_client_requiring_modern_fails_loudly_on_old_peer` 은 두 경우를 모두 검사합니다.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` 은
두 번째 가드가 중요한 이유를 보여 줍니다. `Client(mode="2026-07-28")` 은 프로브를 보내지 않으므로
구형 피어가 실행되고 나서야 SDK가 응답을 거부합니다. 추적은 `tools/call` 호출이 실행되었음을 보여 주며,
은 `require_modern` 이를 표시합니다.

## 지원되지 않음과 실패는 다릅니다

피어가 기능을 광고하지 않거나 도구를 목록에 표시하지 않는 경우, 실습에서는
보고하고 `unsupported` 아무것도 보내지 않습니다. `failed` 결과는 요청이
전송되었지만 문제가 발생했음을 뜻합니다. JSON-RPC 오류, `isError`또는 결과가
도구의 `outputSchema`을(를) 위반하는 경우입니다. 두 경우에는 서로 다른 해결 방법이 필요합니다. 지원되지 않음은 다른 경로를 선택해야 한다는 뜻입니다. 실패는 원인을 조사해야 한다는 뜻입니다.
는 다른 경로를 선택해야 한다는 뜻입니다. 실패는 원인을 조사해야 한다는 뜻입니다.

은 [도구 명세](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
에 따르면 서버는 <strong>반드시</strong> 출력
를 준수하는 구조화된 결과를 반환해야 하며, 클라이언트는 **하는 것이 좋습니다.** 검증합니다. SDK 2.3.0은
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) 에서 검증하고 "도구가 반환한 구조화된 콘텐츠가 유효하지 않습니다"라는 오류를 발생시킵니다. (L1154)입니다. 실습 보고서는 두 시대 모두에서 이를
으로 기록합니다. `failed`로 기록합니다.

| 사례 | 결과 | 테스트 |
| --- | --- | --- |
| `structuredContent` 일치함 `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` 위반함 `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| resources 기능이 없는 레거시 피어 | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## 언어별 차이

각 SDK에는 어딘가에 2025-11-25가 기본값으로 남아 있으므로, 업그레이드만으로는
이전 리비전을 계속 사용하게 될 수 있습니다. 이 표에는 변경할 항목이 나와 있습니다. 각 카드에
세부 정보와 소스 줄이 있습니다.

| 언어 | 이전 (2025-11-25 스타일) | 이후 (2026-07-28) | 다운그레이드 시 주의 사항 | 소스 | 카드 |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` 과 함께 `mode="auto"` 또는 `mode="2026-07-28"` | HTTP를 통한 연결에서는 `mode="auto"` 일반적인 401 응답에서 다운그레이드되며, 버전을 고정하면 탐색 요청을 보내지 않습니다 | [v2로 마이그레이션](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | 클라이언트, 서버 및 코어는 2.4.0이며 `@modelcontextprotocol/node` 2.1.2; `serveStdio()` 또는 `createMcpHandler()` 과 함께 `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | 기본값은 `connect()` 여전히 2025 핸드셰이크입니다 | [2026-07-28 지원](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | 상태 유지 HTTP; `ProtocolVersion` 이전 리비전으로 설정됨 | `ProtocolVersion = "2026-07-28"` 서버 및 클라이언트 옵션에서; `WithHttpTransport(o => o.Stateless = true)` | 버전을 고정하지 않은 클라이언트는 5초 후 대체 동작으로 넘어가며 `DiscoverProbeTimeout`콜드 스타트에서는 이를 놓칠 수 있습니다 | [v2.0.0 릴리스](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` 및 `.client`레거시 무상태 서버 포함 | `io.modelcontextprotocol.modern.server.McpServer` 및 `.modern.client.McpClient`; Spring AI `protocol=MODERN` | 레거시 무상태 방식은 2026-07-28 방식이 아닙니다. 설정하지 않으면 Spring AI는 레거시 방식으로 유지됩니다 | [v2.2.0 릴리스](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` 과 함께 `ClientLifecycleMode::Discover` 또는 `Auto`; `with_legacy_session_mode(false)` | `serve()` 여전히 실행됩니다 `initialize` | [rmcp-v3.0.0 릴리스](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go와 Ruby는 이 과정에서 다루지 않습니다. 다음 자료인
[Go 및 Ruby 참고 사항](cards/reference-go-ruby.md) 에서는 Go 1.9.0의
`StreamableHTTPOptions.Stateless` 와 Ruby 1.13.0의 구독 버스를 다룹니다.

> [!NOTE]
> 차이점이 정리된 각 SDK의 태그된 릴리스 노트와 소스를 바탕으로 작성했습니다. 아래의
> 공유 트랜스크립트는 2026-12-04에 모든 언어에서 실행했습니다. 각 카드에는 작성자가 실행한 다른 스니펫이
> 표시되어 있습니다.

### 하나의 트랜스크립트로 모든 언어 확인하기

각 언어의 무상태 코어 서버는 동일한 9단계
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 를 재생합니다
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). 각 항목을 다음에서 실행하세요.
`03-GettingStarted/17-stateless-core/solution/<language>`:

| 언어 | 폴더 | 빌드 | 트랜스크립트 테스트 | 여기서 실행 |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | 예: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` 그 다음 `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | 예, stdio 우회 방법 사용 (아래 참조) |
| C# | `dotnet` | `dotnet restore` 그 다음 `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | 예: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | 예: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | 예: `Ran 1 test`, `OK` |

명령은 Windows 경로를 사용합니다. macOS 또는 Linux에서는 슬래시(/)를 사용하세요.
샘플 CI는 다섯 언어 모두에서 동일한 트랜스크립트를 실행합니다.

트랜스크립트에서 SDK의 차이점 하나가 발견되었습니다. TypeScript SDK 2.4.0의 `serveStdio`
은 첫 번째 최신 요청 이후 프로토콜 버전 확인을 중단하므로,
지원되지 않는 버전이 반환되는 대신 서버에 도달했습니다 `-32022`. TypeScript 해결 방법은 요청별로 라벨이 지정된 검사를 추가합니다. 자세한 내용은
TypeScript 카드
[를 참조하세요.](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
에서 설명합니다.

의 [기능 지원 매트릭스](capability-matrix.md) 에는 각 기능 및
언어별로 이를 입증하는 테스트, 지원되지 않을 것으로 예상되는 사례, 그리고 셀이 UNVERIFIED인 이유가
나와 있습니다.

선택 사항인 [날짜가 표시된 원격 관찰](remote-observations/README.md) 은
이 차이가 왜 중요한지 보여줍니다. 12월 5일 Microsoft Learn은 최신 탐색을 거부했지만, 별도로 선택한 레거시 연결은 2025-06-18로 협상했습니다.
캡처 결과는 과정의 7월 목표를 바꾸지 않습니다. 일반 실습은 계속 오프라인으로 진행됩니다.
캡처 결과는 과정의 7월 목표를 바꾸지 않습니다. 일반 실습은 계속 오프라인으로 진행됩니다.

## 등급과 도구는 서로 다른 질문에 답합니다

- **SDK 등급.** 의 [SDK 목록](https://modelcontextprotocol.io/docs/sdk),
  에서 Rust와 Ruby는 Tier 1이고 Java는 Tier 2입니다. 등급이 확장 기능 지원을 보장하지는 않습니다.
  SDK 등급 페이지 [에는 Tasks 같은 확장 기능은 "어떤 등급에서도 필수 사항이 아닙니다"라고](https://modelcontextprotocol.io/community/sdk-tiers)
  나와 있습니다.
- **세 가지 검사, 세 가지 질문.** 패키지 복원은 "고정된
  버전이 해결되는가?"에 답합니다. [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  의 성공은 "이 서버가 이 클라이언트 하나에 응답했는가?"에 답합니다. 통과한
  [업스트림 적합성](https://github.com/modelcontextprotocol/conformance)
  시나리오는 "서버가 해당 시나리오의 예상대로 동작하는가?"에 답합니다.
  Conformance v0.1.16은 2026-07-28 리비전보다 앞선 2026-03-27에 게시되었으므로, 시나리오가 대상 리비전을 다루는지 확인하세요. 이 세 가지 중 어느 것도 특정 연결에서 어떤 리비전이 사용되었는지는 알려주지 않습니다. 이를 알려주는 것은
  트레이스입니다.
  트레이스가 알려줍니다.
  트레이스가 알려줍니다.

## 실습 실행

에서 [`solution/python`](solution/python/README.md)고정된 SDK를 설치하고
최신 피어와 레거시 피어를 차례로 실행해 보세요:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

예상 출력:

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

두 번째 명령은 의도적으로 종료 코드 1을 반환합니다.
[Python 해결 방법](solution/python/README.md) 에는 응답하지 않는 피어, 잘못된 데이터를 보내는 피어, 권한 오류로 거부하는 피어 등 다른 피어도 나와 있습니다.
권한 오류로 거부하는 피어도 나와 있습니다.

## 검증

에서 `solution/python`을 실행하세요:

```powershell
python -W error -m unittest -v test_migration
```

다음을 예상하세요. `Ran 25 tests` 와 `OK`입니다. 테스트 모음에는 네트워크가 필요하지 않으며, 응답하지 않는 피어를 기다리는 테스트는 대기하지 않고 0.5초 시간 초과로 통과합니다. 또한 다음을 확인합니다.
응답하지 않는 피어를 기다리는 테스트는 대기하지 않고 0.5초 시간 초과로 통과합니다. 또한 다음을 확인합니다.
또한 다음을 확인합니다.

- 커밋된 이전 버전, 이후 버전 및 대체 동작 트레이스는 2025-11-25,
  2026-07-28 및 의도적인 대체 동작을 입증하며, 새로 캡처한 결과도 이들과 일치합니다
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0은 `x-mcp-header` 주석을 `float` 매개변수에 지정한 경우
  도구 등록 시 (`test_x_mcp_header_is_validated_at_registration`).
  도구 등록 시 [도구 명세](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  에 따르면 이 주석은 정수, 문자열 및 불리언 매개변수에만 사용할 수 있습니다.

의 [Python 해결 방법 README](solution/python/README.md#verify) 에는 25개
테스트가 각각 무엇을 입증하는지 정리되어 있습니다.

## 출처 정보

- 명세 2026-07-28:
  [stdio 하위 호환성](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP 하위 호환성](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [버전 관리](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [수명 주기](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [도구](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  및 [변경 로그](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`및
  `src/mcp/server/mcpserver/tools/base.py`을 참조하세요.
  [v2.3.0 릴리스 노트](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  에는 등록 시 `x-mcp-header` 검증 (#3620).
- TypeScript, C#및 Java, Rust, Go, Ruby의 소스는 각
  [카드](#language-deltas).
- 에 나와 있습니다. `solution/python` 의 고정 피어는
  전송 바이트를 만드는 데 표준 라이브러리만 사용하므로 SDK를 업그레이드해도 피어가 보내는 내용은 바뀌지 않습니다.

로 돌아가기: [모듈 학습 경로](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->