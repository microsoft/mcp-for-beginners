# C로 11월 피어 마이그레이션하기# SDK

> 이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

동일하게 고정된 구형 및 신형 MCP 피어를
[Python 솔루션](../python/README.md) 과 동일하게 실행하되, 공식 C# SDK,
`ModelContextProtocol` 2.4.1을 사용하고 실제 통신을 통해 어떤 버전이 실행됐는지 입증합니다. 먼저
강의 [개요](../../README.md) 와 [C# 카드](../../cards/csharp.md)
를 읽으세요.

자체 테스트는 C에 대해# Python 테스트가 Python에 대해 답하는
것과 같은 질문에 답합니다.

- 클라이언트가 핸드셰이크 없이 2026-07-28에 도달하는가 `initialize` ?
- 허용했을 때만 2025-11-25로 대체되는가?
- 조용한 다운그레이드가 명확한 오류로 실패하는가?
- "지원되지 않음"과 "실패"를 구분하는가?

## 사전 요구 사항

- **..NET SDK 10.0.404.** 프로젝트의 대상은 `net10.0`.
- **Python 3.10 이상** 입니다. 사용 중인 `PATH` 은 `python`입니다. CI는 3.13.17을 사용합니다. 피어는 Python 표준 라이브러리만 사용하므로 설치할 것이 없습니다
  pip으로
  다른 인터프리터를 사용하려면 `PYTHON` 환경 변수
  를 설정하세요. 예를 들면 `$env:PYTHON = "py"`.

유일한 NuGet 패키지는 `ModelContextProtocol` 2.4.1입니다. 그 후에는 `dotnet restore`,
자체 테스트에 네트워크가 필요 없습니다. 모든 피어는 로컬 컴퓨터에서 실행되고 HTTP
피어는 다음 포트에서 수신 대기합니다 `127.0.0.1`.

## 이 폴더의 구성

| 파일 | 역할 |
| --- | --- |
| `MigrationLab.csproj` | 콘솔 앱. 경고를 오류로 처리합니다. |
| `Program.cs` | 진입점. 자체 테스트를 실행합니다. `--trace-dir <folder>` 또한 시나리오별 JSON Lines 추적 파일을 하나씩 기록합니다. |
| `SelfTest.cs` | 일곱 가지 검사를 수행합니다. 각 검사에 대해 `PASS` 또는 `FAIL` 를 출력하고, 검사 하나라도 실패하면 코드 1로 종료합니다. |
| `LabPolicy.cs` | SDK 위에 적용되는 랩의 규칙: `ProveRevision`, 추적 보호기, `RequireModern` 및 `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`작은 `outputSchema` 검사기입니다. |
| `Wire.cs` | 기록기와 피어 실행기입니다. |

피어는 복사되지 않습니다. 자체 테스트는 고정된 피어를 다음 위치에서 시작합니다
[`../python`](../python/README.md) 안의 `python`를 사용하므로 모든 언어가
동일한 바이트를 주고받습니다:

| 피어 | 용도 |
| --- | --- |
| `auth_error_peer.py` | 최신 피어: 엄격한 2026-07-28 서버입니다. `WEATHER_TOKEN=let-me-in`, `get_forecast` 가 있으면 작동합니다. 없으면 호출은 다음 오류로 실패합니다 `-32010`. `--guard-discover` 도 프로브를 거부합니다. |
| `legacy_peer.py` | 고정된 2025-11-25 서버입니다. `--discover-error` 응답 방식을 선택합니다 `server/discover`. |
| `broken_peer.py` | 응답하지 않는 종료된 피어 (`--mode silent`) 또는 JSON이 아닌 데이터를 씁니다 (`--mode garbage`). |
| `http_peer.py` | 400, 401 또는 403으로 응답하는 고정된 2025-11-25 Streamable HTTP 서버입니다. `server/discover` 400, 401 또는 403으로 응답합니다. |

## 실행

저장소 루트에서 실행합니다:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

예상 출력입니다. 첫 번째 줄에는 컴퓨터의 전체 경로가 표시되며,
시간은 달라질 수 있습니다:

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

실행에는 약 10초가 걸리며, 대부분은 Python 프로세스 시작에 소요됩니다. 모든 대기 시간에는 제한이 있습니다.
응답 없는 피어의 프로브 시간 초과는 0.5초이고, 종료된 피어는 6초 이내에 실패하며, 각 시나리오의 제한 시간은 30초입니다.
각 시나리오의 제한 시간은 30초입니다.

통신 추적을 보관하려면 폴더를 전달하세요:

```powershell
dotnet run --no-build -- --trace-dir traces
```

각 파일에는 메시지마다 JSON 객체 하나가 들어 있으며, `seq`, `dir`
(`client->server` 또는 `server->client`)HTTP 시나리오의 HTTP 상태 코드가 포함됩니다.
그리고 JSON-RPC `message`가 포함됩니다. C# 추적 파일은 커밋되지 않습니다. 매 실행마다
동일한 사실을 확인하기 때문입니다. 작업을 마치면 폴더를 삭제하세요.

## 통신 기록 방식

SDK는 통신을 직접 기록하지 않으므로, 랩은 클라이언트 아래에서 통신을 기록합니다:

- **stdio.** `RecordingClientTransport` 를 래핑합니다 `StdioClientTransport`. 이 래퍼는
  클라이언트가 보내는 모든 `JsonRpcMessage` 내용과 SDK가
  읽어 들이는 모든 메시지를 기록합니다.
- **HTTP.** `RecordingHandler`, 즉 `DelegatingHandler` 를 `HttpClient` 사용하는
  `HttpClientTransport` 클라이언트는 각 요청 본문과 응답
  상태 및 본문을 기록합니다.

`ProveRevision` 그런 다음 해당 메시지만으로 버전을 판별합니다. 성공한
`initialize` 응답은 레거시임을 입증합니다. 성공한 `server/discover`응답 뒤에
가 포함된 `io.modelcontextprotocol/protocolVersion` 요청만 이어지면 `_meta`,
최신 버전임을 입증합니다. 그 외에는 입증되지 않은 것입니다.

축약한 최신 버전 추적입니다. `initialize` 는 전송되지 않고, 각 요청에는 버전이
포함됩니다:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

다음을 대상으로 한 대체 추적 `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## 각 검사가 입증하는 내용

의 규칙 **굵게 표시된** 부분은 사양을 인용합니다. 다음으로 표시된 행은 <em>실무</em> 에 해당하며, 사양 요구 사항이 아니라 이
랩의 엔지니어링 선택입니다.

| 검사 | 입증하는 내용 | 규칙 |
| --- | --- | --- |
| 1. 최신 피어, `initialize` | 없이 `ProtocolVersion` 가 남아 있으면 `null`클라이언트는 2026-07-28을 다음과 협상합니다 `auth_error_peer.py`. 통신은 정확히 `server/discover`, `tools/list`, `tools/call`입니다. 모든 요청은 버전을 `_meta`. `structuredContent` 에 포함합니다. 응답은 `outputSchema`와 일치하며 `RequireModern` 검사를 통과합니다. | 두 버전을 모두 지원하는 클라이언트는 **SHOULD** 를 사용해 `server/discover` 다른 요청보다 먼저 프로브해야 합니다 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. 구형 피어로 대체 | `-32601`, `-32602`및 `-32000` 프로브에서 발생하면 각각 `initialize`. `NegotiatedProtocolVersion` 는 `2025-11-25`, `get_forecast` 계속 작동하고, `ProveRevision` 는 레거시라고 표시하며 `RequireModern` 를 발생시킵니다 `SilentDowngradeException`빈 `{}` 검색 결과는 `JsonException` 를 전송하지 않고 `initialize`. | 대체 동작은 **MUST NOT** 특정 오류 코드 하나를 기준으로 해서는 안 됩니다 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. 고정된 클라이언트는 다운그레이드를 거부 | 가 설정되면 `ProtocolVersion = "2026-07-28"`클라이언트는 다음을 발생시킵니다 `McpException` ("요청된 프로토콜 버전 '2026-07-28'을 지원하지 않습니다") 프로브 후, 그리고 `initialize`전에 발생합니다. 통신에는 `server/discover`만 남고, 입증되지 않은 상태입니다. | 최신 버전만 지원하는 클라이언트는 **SHOULD** 결정적으로 실패하고 "사용자에게 실행 가능한 오류를 표시"할 수 있도록 먼저 프로브해야 합니다 ([버전 관리](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. 응답 없는 피어와 종료된 피어에 시간 제한 적용 | 프로브를 무시하는 피어는 `notifications/cancelled` 0.5초 `DiscoverProbeTimeout`후 시간 초과되고, 그런 다음 `initialize`이후 2025-11-25로 끝납니다. 고정된 버전에서는 동일한 피어가 다음 오류로 실패합니다 `McpException`. 응답이 없거나 잘못된 데이터를 쓰는 종료된 피어는 다음 오류로 실패합니다 `TimeoutException` 6초 이내에 실패하며 추적은 입증되지 않은 상태로 유지됩니다. | 레거시 서버는 "구현에 따라 정의된 오류를 반환하며, (일반적으로 `-32601` 또는 `-32602`) 아무 응답도 반환하지 않을 수 있습니다" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). 6초 제한은 <em>실무</em>. |
| 에 해당합니다. | 5. 인증은 버전을 선택하지 않음 `HttpRequestException`HTTP에서 프로브에 대한 401 및 403 응답은 다음을 발생시키고 `server/discover` 만 전송됩니다. 빈 400 응답은 2025-11-25로 대체되며, 고정된 클라이언트는 이를 거부합니다. stdio에서 SDK는 `-32010` 프로브에 응답해 `initialize`. `LabPolicy.ConnectAsync` 를 전송하지만, 이 응답은 통신에 도달하기 전에 차단됩니다. 그래도 `initialize` 피어는 대체 버전을 사용할 수 있습니다. `-32601` 피어는 대체 버전을 사용할 수 있습니다. | 두 버전을 지원하는 클라이언트는 **MAY** 먼저 최신 요청을 시도한 다음, `400 Bad Request` 이 발생하면 **SHOULD** 본문을 검사해야 합니다 ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). 401과 403은 [인증](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)에서 비롯되며 버전 관리와는 관계가 없습니다. 다음 이후에도 대체하지 않는 것은 `-32010` 에 해당합니다 <em>실무</em>: 이며, 사양의 문구에서 의도적으로 벗어난 이 랩의 선택입니다. |
| 6. 지원되지 않음과 실패는 다름 | 구형 피어를 대상으로 할 때, `resources` 은 지원되지 않음입니다. 왜냐하면 `ServerCapabilities.Resources` 이기 때문이며 `null`는 전송되지 않습니다. `resources/list` 는 지원되지 않음입니다. 왜냐하면 `get_alerts` 에 포함되지 않기 때문이며 `tools/list` 는 전송되지 않습니다. 토큰을 사용하지 않는 `tools/call` 호출은 다음 오류로 실패하며 `get_forecast` , 클라이언트는 `-32010`를 전송하지 않고 2026-07-28을 유지합니다. `initialize`. | *실무.* 지원되지 않음은 다른 경로를 선택하라는 뜻입니다. 실패는 원인을 조사하라는 뜻입니다. |
| 7. 출력 스키마 부정 사례 | 가 설정되면 `--bad-output`두 피어 모두 `"temperature_c": "warm"` 를 반환하고 `conditions`. `CallToolAsync` 오류 없이 두 버전 모두에서 해당 결과를 반환합니다. `TryToolAsync` 는 결과를 `outputSchema` 와 대조해 검사하고 `failed`. | 를 보고합니다. <strong>서버는</strong> 출력 스키마에 부합하는 구조화된 결과를 반환해야 하며, 클라이언트는 **SHOULD** 이를 검증해야 합니다 ([도구](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

각 검사는 올바른 이유로 실패합니다.
`RefusePermissionDowngrade` 의 권한 검사와 스키마 검사를 비활성화했을 때 검사 5와 7은
실패했고 실행은 코드 1로 종료됐습니다:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1의 동작

이러한 동작은 위 실행 결과와
[`McpClientImpl.cs` v2.4.1의](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
내용에 근거합니다. 자체 테스트는 각 동작을 단언하므로, 동작을 바꾸는 SDK 변경 사항이 있으면
실행이 실패합니다.

- **프로브에서 발생한 모든 JSON-RPC 오류는 대체로 이어집니다,** 단 `-32020`, `-32021`,
  과 `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  여기에는 다음도 포함됩니다 `-32010`. SDK는 권한 오류를 특별하게 처리하지 않으므로
  랩이 `ConnectAsync`.
- **HTTP 400과 404는 대체로 이어집니다. 다른 상태 코드는 그렇지 않습니다**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 또는 403은 다음 오류로 표시되므로 `HttpRequestException`, HTTP에서 SDK는
  이미 권한 오류를 버전 오류로 처리하지 않습니다.
- **프로브 시간 초과는 대체로 이어집니다**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  클라이언트는 프로브에 `notifications/cancelled` 도 전송합니다.
- **고정된 클라이언트도 여전히 프로브한 다음,** 을 발생시킵니다 `McpException` 보다 먼저
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  메시지는 프로브가
  로 거부됐더라도 서버가 "initialize 핸드셰이크를 요구하는 것 같습니다"라고 말합니다. `-32010`실제
  원인을 찾으려면 추적을 확인하세요.
- **빈 검색 결과는 대체 신호가 아닙니다.** `{}` 을 발생시킵니다
  `JsonException` 필수 `DiscoverResult` 구성원이 누락됐기 때문입니다.
  강의의 stdio 표는 "다음이 아닌 결과"를 `DiscoverResult`로 간주하지만
  레거시로 보고 Python 랩은 대체합니다. C# 클라이언트는 대신 명확하게 실패합니다.
- **클라이언트는 검증하지 않습니다 `structuredContent`.** `CallToolAsync`
  는 오류 없이 다음을 깨뜨리는 콘텐츠를 반환합니다 `outputSchema` 스키마
  직접 검증하세요. `TryToolAsync` 가 하듯이
- **stdio 리더는 JSON이 아닌 줄을 버립니다**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  쓰레기 데이터를 쓰는 피어는 아무 응답도 없는 피어와 똑같아 보이며, 레코더는
  파서 위에 있기 때문에 해당 줄을 볼 수 없습니다.

`SchemaCheck` 에서 `LabPolicy.cs` 실습의 스키마에서 사용하는 키워드만 다룹니다:
`type`, `enum`, `required`, `properties`, `items`, 그리고 `false` 스키마입니다.
프로덕션에서는 전체 JSON Schema 2020-12 검증기를 사용하세요.

## 검증되지 않음

이 사례들은 테스트되지 않았으므로, 이 README는 이에 대해 다음을 넘어서는 주장을 하지 않습니다
SDK 소스에 명시된 내용 외에는:

- **`-32022` 상호 지원되는 버전이 있는 경우와 상호 지원되는 버전이 없는 경우.** 고정된
  피어는 최신 버전 하나만 지원하므로 SDK의
  재시도 경로
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` 및 `-32021` 프로브에서.** 고정된 피어는 이를 보내지 않습니다.
  소스는 대체 처리 없이 두 오류를 다시 던집니다
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, 리디렉션 및 HTTP 시간 초과.** `http_peer.py` 만
  400, 401, 403에 응답합니다.
- **Linux 및 macOS.** 자가 테스트는 Windows에서만 통과했습니다. CI는 다음에서 이를 실행합니다
  `ubuntu-24.04`, 이 프로젝트에서는 아직 관찰되지 않았습니다.
- **콜드 스타트.** 응답하는 피어에는 10초의
  `DiscoverProbeTimeout`이 적용되며, [C# 카드](../../cards/csharp.md) 에서 시사하듯이.
  부하가 걸린 빌드 에이전트에서는 자가 테스트를 측정한 적이 없습니다.
- **OAuth 및 `subscriptions/listen`.** 실습에서는 둘 다 다루지 않습니다.

돌아가기: [강의 개요](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->