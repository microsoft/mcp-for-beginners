# 무상태 MCP 애플리케이션의 프로토콜 기능

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
모든 실행 가능한 Python 예제는 다음을 사용합니다 **3.13.17** 그리고 공식 `mcp` SDK
**2.3.0**. 설치하려면 [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) 를 사용하세요. 여기에는
`pytest` **9.2.0** 및 고정된 종속성 집합이 포함되어 있습니다.

**5단계 · 고급 · 예상 소요 시간 60~120분**, 설정, 다운로드
및 클라우드 프로비저닝 시간은 제외합니다. 다음을 완료하세요 [모듈 09](../../09-CaseStudy/README.md),
그런 다음 준비하세요 [로컬 테스트 환경](../README.md#run-and-validate).
TTL(Time to live) (TTL) 은 캐시된 결과를 재사용할 수 있는 기간을 나타냅니다.
JSON-RPC는 요청, 응답 및 오류에 사용되는 메시지 형식입니다.
서버 전송 이벤트 (SSE) 는 서버 이벤트를 HTTP를 통해 전달합니다.

## 학습 목표

- 초기화 핸드셰이크 없이 서버 기능을 검색합니다.
- 도구, 리소스, 리소스 템플릿 및 프롬프트를 실행합니다.
- 요청 범위 진행 상황을 보고하고 취소된 작업을 정리합니다.
- 여러 번 왕복하는 요청을 완료합니다 (MRTR).
- 프로토콜 오류와 도구 실행 실패를 구분합니다.
- 최신 캐시 힌트, 로깅 규칙 및 확장 경계를 적용합니다.

## 실제 예제 실행

다음을 기준으로 `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

다음 [서버](../../../../05-AdvancedTopics/samples/advanced_server.py) 및
[클라이언트](../../../../05-AdvancedTopics/samples/advanced_client.py) 는 이 강의에서 실행할 수 있는 소스입니다. 클라이언트는 실제 stdio 하위 프로세스를 실행하며
이 강의에서는 클라이언트가 다음을 사용합니다 `sys.executable`,
다음을 사용하고 `Client(..., mode="2026-07-28")`검색, 도구 목록 조회,
리소스 읽기, 프롬프트 가져오기 및 정보 요청 도구를 호출합니다. 다음은 호출하거나
`initialize()` Roots, Sampling 또는 Logging을 알리지 않습니다.

클라이언트는 다음을 출력합니다 `Protocol: 2026-07-28 complete`도구 목록, 리소스,
그리고 브리프 및 관찰 도구의 결과를 출력합니다. 테스트 명령은
성공/실패 요약을 보고합니다. 만약 `mcp` 가져오기가 실패하면 다음에서 환경을 활성화하세요
모듈 [설정](../README.md#run-and-validate) 그런 다음 명령을 다시 실행하세요.

## 검색 및 요청 메타데이터

`server/discover` 지원되는 버전, 기능 및 서버
ID를 알립니다. 각 요청은 자체 버전과 클라이언트
기능을 `_meta`에 담습니다. 클라이언트를 식별하는 것이 권장됩니다. SDK는
이 필드에 값을 자동으로 기록합니다. 검색은 인증된 세션이나 권한
부여가 아닙니다. 클라이언트 ID 메타데이터를 호출자 증명의 근거로 신뢰하지 마세요.

클라이언트가 명시적으로 호출합니다 `client.session.send_discover("2026-07-28")`,
반환된 값을 검증하고 `DiscoverResult`이를 채택합니다. SDK 2.3.0에서는 최신 모드를 강제하면
가 합성 검색 데이터를 미리 채울 수 있습니다. 이후에 단순히 호출한다고 해서
`session.discover()` 실제 프로토콜 탐색이 이루어졌음을 증명하지는 않습니다.
실제 결과를 채택하면 프로토콜
세션을 만들지 않고 로컬 메타데이터가 갱신됩니다.

성공한 일반 결과에는 다음이 포함됩니다 `resultType: "complete"`。검색,
목록 조회, 리소스 읽기 및 리소스 템플릿 목록 조회에도 다음이 포함됩니다 `ttlMs`
및 `cacheScope`TTL이 0이면 최신성에 따른 재사용이 불가합니다. 비공개 캐시 데이터는
리소스 URI가 일치하더라도 권한이 있는 호출자의 범위 안에 유지되어야 합니다.
도구 순서는 결정적으로 반환하세요. 반드시 알파벳순일 필요는 없습니다.

## MRTR

다음 `prepare_brief` 도구에는 민감하지 않은 대상 선택이 필요합니다:

1. 클라이언트가 주제를 지정해 도구를 호출합니다.
2. 서버는 클라이언트의 정보 요청 기능을 확인하고 다음을 포함한
   `InputRequiredResult` 을 반환합니다. 여기에는 `elicitation/create` 요청과 객체 스키마가 포함됩니다.
3. 클라이언트는 대상 정보를 수집한 뒤 같은 도구를 다시 호출하며
   `inputResponses`를 사용하고, 새 JSON-RPC 요청 ID를 할당합니다.
4. 서버는 다음을 읽고 `ctx.input_responses`응답을 검증한 후
   완성된 브리프를 반환합니다.

상위 수준의 `Client` 는 콜백을 통해 재시도를 처리합니다. 테스트에서는 또한
를 사용하여 `client.session.call_tool(..., allow_input_required=True)` 를 확인하고
중간 결과를 살펴본 뒤 응답을 명시적으로 제공합니다. SDK 2.3.0의 레거시
`ctx.elicit()` 역방향 채널 도우미는 의도적으로 사용하지 <strong>않으며</strong> 최신
서버에서도 사용하지 않습니다. 응답을 검증하기 전에는 부작용이 있는 작업을 수행하지 않습니다.

불투명한 `requestState`값이 있다면 변경 없이 그대로 반향해야 합니다. 접근 또는 비즈니스 로직에 영향을 주는 서버 상태는 무결성, 주체,
요청 매개변수 및 만료 정보에 바인딩해 보호하세요. 일회성 작업에는 서버 측
재생 공격 방지도 필요합니다. 이 읽기 전용 대상 선택 예제에는 이어지는
상태가 필요하지 않으며, 정보 요청을 인증이나 작업 승인으로 취급하지 않습니다.
이 예제는 이어지는 상태를 사용하지 않습니다.

## 진행 상황 및 취소

`stream_observations` 는 제한된 합성 배치를 처리합니다. 완료된 각
레코드는 다음을 생성하며 `ctx.report_progress(...)`배치가 완료된 경우에만 결과를 반환합니다. 클라이언트는 콜백을 제공해
이 요청 범위 알림을 수신합니다.
클라이언트는 진행 상황을 받기 위해 콜백을 제공합니다.

취소를 고려한 await, 제한된 배치, 마감 시간 및 `finally`
정리 작업을 사용하세요. 다음을 잡아서 `BaseException` 취소를 무시하거나 억제하지 마세요. MCP
요청을 취소해도 다운스트림 쓰기가 롤백되지는 않습니다. 실패한
요청을 재시도하기 전에 애플리케이션에 멱등성 키가 필요한지 결정하세요.

장기 실행 변경 알림은 다음에 속합니다 `subscriptions/listen`이는 선택적으로 활성화하는
POST 응답 스트림이지, 독립적인 GET이나 세션 전체에 적용되는 SSE 채널이 아닙니다.
한 작업의 진행 상황은 해당 작업의 응답 스트림에 유지됩니다.

## 리소스, 프롬프트 및 오류

서버는 다음을 제공합니다 `lesson://catalog`와 템플릿
`lesson://documents/{document}`그리고 `review_evidence`。문서 매개변수는 허용 목록으로 제한하며 파일 시스템 경로로 해석하지 않습니다. 프롬프트는
모델에 입력할 내용을 제안하지만 실행 가능한 권한 정책은 아닙니다.
프롬프트는 권한 부여 정책으로 실행되지 않습니다.

| 실패 유형 | 현재 처리 방식 |
| --- | --- |
| 지원되지 않는 버전 | JSON-RPC `-32022`(지원되는 버전 포함) |
| HTTP 라우팅/헤더 불일치 | JSON-RPC `-32020` |
| 필수 기능 누락 | JSON-RPC `-32021` |
| 리소스 누락 또는 잘못된 매개변수 | JSON-RPC `-32602` |
| 알 수 없는 메서드 | JSON-RPC `-32601` |
| 도구 검증/공급자 오류 | 다음이 포함된 도구 결과 `isError: true` |

Streamable HTTP에서는 상태 코드가 응답의 일부를 전달합니다:

- 제거된 메서드와 같이 지원되지 않는 메서드는 `ping`HTTP `404` 를 반환하며,
  `-32601`가 포함됩니다. 이는 `404` 만 반환하는 경우와 다릅니다. 해당 엔드포인트가
  MCP 자체를 지원하지 않는 경우입니다.
- 수락된 알림 POST는 본문 없이 `202 Accepted` 를 반환합니다. 7월 코어 사양에는 HTTP 클라이언트가 보내야 하는 클라이언트 알림이 정의되어 있지 않습니다. HTTP 요청을 취소하려면
  응답을 닫으세요.
  HTTP 요청을 취소하려면 응답을 닫으세요.
- 호출이 완료되기 전에 진행 상황을 내보내면 서버는
  `text/event-stream` 응답을 확정합니다. 서버는 다음을 보내는 것이 좋습니다 `X-Accel-Buffering: no` 그래야
  프록시가 응답을 버퍼링하지 않습니다. 주기적인 SSE 주석은 연결을 유지합니다. 아무것도
  내보내지 않는 호출은 일반 JSON을 반환합니다.

`test_http_request_contract_and_boundary` 및
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
의 [테스트/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) 에서 각 사례를 확인합니다.

예상된 도구 실패에는 SDK의 `ToolError` 를 발생시키세요. "Error"로 시작하는 성공처럼 보이는 문자열을 반환하지 마세요. 공급자
URL에 키, 토큰 또는 원시 예외 페이로드가 포함되어 있다면 노출하지 마세요.
원시 예외 페이로드를 노출하지 마세요.

## 로깅 및 확장

stdio의 운영 로그는 stdout이 아니라 stderr에 기록하세요. 배포 환경의 원격 측정에는
OpenTelemetry를 우선 사용하세요. 프로토콜 Logging은 더 이상 사용되지 않습니다. 이를 유지 관리한다면
를 설정하고 `io.modelcontextprotocol/logLevel` 각 <strong>요청</strong> 에 대해
호출을 수행하며, 이를 생략한 호출에는 프로토콜 메시지를 내보내지 마세요. `logging/setLevel`
그리고 `ping` 는 제거되었습니다.

장기 실행 Tasks는 코어에서 분리되어
[Tasks 확장으로 이동했습니다](https://modelcontextprotocol.io/extensions/tasks).
확장 지원을 명시적으로 협상하세요. 이전의 실험적
`tasks/result` 또는 `tasks/list` 예제를 최신 구현에 복사하지 마세요. 이
제한된 코어 샘플은 Tasks를 알리지 않습니다.

## 실습

테스트에서 원시 MRTR 결과를 확인하세요. 정보 요청을 거부하고
브리프가 반환되지 않는지 확인하세요. 제어할 수 있는 공급자 작업을 대상으로 취소 테스트를 추가하고
리소스 정리도 포함하세요. 취소가 외부 작업을
되돌릴 것이라고 가정하지 마세요.

## 확인 및 정리

결과가 `input_required` 부작용을 승인하나요? 아닙니다. 이는
추가 입력을 요청할 뿐입니다. 권한 부여와 필요한 승인은 별개로 이루어져야 합니다.
검색은 기능을 설명하며, 현재 각 요청은 프로토콜 세션에 의존하는 대신 자체
메타데이터를 포함합니다.

## 참고 자료

- [개정 변경 기록](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [v2.3.0의 Python SDK 소스](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 다음 단계

**이전:** [사용자 지정 전송](../mcp-transport/README.md) ·
**다음:** [적대적 멀티 에이전트 추론](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->