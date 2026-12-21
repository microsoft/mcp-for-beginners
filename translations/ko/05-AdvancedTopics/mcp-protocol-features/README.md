# 상태 비저장 MCP 애플리케이션의 프로토콜 기능

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
실행 가능한 모든 Python 예제는 **3.13.17** 및 공식 `mcp` SDK
**2.3.0**. 설치하려면 [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) 를 사용하여
`pytest` **9.2.0** 고정된 종속 항목 집합을 설치합니다.

**5단계 · 고급 · 예상 소요 시간 60~120분**, 설정, 다운로드,
클라우드 프로비저닝 시간을 제외합니다. 먼저 완료하세요 [모듈 09](../../09-CaseStudy/README.md),
그런 다음 준비하세요 [로컬 테스트 환경](../README.md#run-and-validate).
유효 기간 (TTL) 은 캐시된 결과를 재사용할 수 있는 기간을 나타냅니다.
JSON-RPC는 요청, 응답, 오류에 사용되는 메시지 형식입니다.
서버 전송 이벤트 (SSE) 는 HTTP를 통해 서버 이벤트를 전달합니다.

## 학습 목표

- 초기화 핸드셰이크 없이 서버 기능을 검색합니다.
- 도구, 리소스, 리소스 템플릿, 프롬프트를 실행해 봅니다.
- 요청 범위 진행 상황을 보고하고 취소된 작업을 정리합니다.
- 왕복 요청을 여러 번 수행하는 요청 (MRTR).
- 프로토콜 오류와 도구 실행 실패를 구분합니다.
- 최신 캐시 힌트, 로깅 규칙, 확장 경계를 적용합니다.

## 실제 예제 실행

다음에서 `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

의 [서버](../../../../05-AdvancedTopics/samples/advanced_server.py) 와
[클라이언트](../../../../05-AdvancedTopics/samples/advanced_client.py) 강의에서 실행할 수 있는 소스입니다
강의. 클라이언트는 실제 stdio 하위 프로세스를 실행하며 `sys.executable`,
사용하고 `Client(..., mode="2026-07-28")`, 검색, 도구 목록 조회,
리소스 읽기, 프롬프트 가져오기, 사용자에게 정보를 요청하는 도구를 호출합니다. 다음은 호출하거나
`initialize()` Roots, Sampling, Logging을 알리지 않습니다.

클라이언트는 다음을 출력합니다 `Protocol: 2026-07-28 complete`, 도구 목록, 리소스,
그리고 요약 및 관찰 도구의 결과를 출력합니다. 테스트 명령은
성공/실패 요약을 보고합니다. 만약 `mcp` 가져오기에 실패하면 다음에서 환경을 활성화하세요
모듈 [설정](../README.md#run-and-validate) 그런 다음 명령을 다시 실행하세요.

## 검색 및 요청 메타데이터

`server/discover` 지원되는 버전, 기능, 서버
ID를 알립니다. 각 요청에는 버전과 클라이언트
기능이 각각 포함됩니다 `_meta`. 클라이언트 식별 정보도 포함하는 것이 좋습니다. SDK가
이 필드에 값을 채웁니다. 검색은 인증된 세션이나 권한
부여가 아닙니다. 클라이언트 식별 메타데이터를 호출자 증명의 근거로 신뢰하지 마세요.

클라이언트는 명시적으로 다음을 호출하고 `client.session.send_discover("2026-07-28")`,
반환된 값을 검증한 뒤 `DiscoverResult`이를 채택합니다. SDK 2.3.0에서는
최신 모드를 강제하면 합성 검색 정보가 미리 채워질 수 있습니다. 그 이후에 단순히
`session.discover()` 를 호출해도 실제 와이어 프로브가 발생했다는 증거는 되지 않습니다.
실제 결과를 채택하면 프로토콜
세션을 생성하지 않고 로컬 메타데이터를 갱신합니다.

성공한 일반 결과에는 다음이 포함됩니다 `resultType: "complete"`. 검색,
목록 조회, 리소스 읽기, 리소스 템플릿 목록 조회에도 다음이 포함됩니다 `ttlMs`
및 `cacheScope`. TTL이 0이면 최신 데이터로 간주하여 재사용하지 않습니다. 비공개 캐시 데이터는
리소스 URI가 일치하더라도 권한이 부여된 호출자에게만 계속 한정해야 합니다.
도구 순서는 결정적으로 반환하세요. 반드시 알파벳순일 필요는 없습니다.

## MRTR

다음 `prepare_brief` 도구에는 민감하지 않은 대상 선택이 필요합니다:

1. 클라이언트가 주제를 지정해 도구를 호출합니다.
2. 서버는 클라이언트의 사용자 입력 요청 기능을 확인하고 다음을 반환합니다
   `InputRequiredResult` 와 `elicitation/create` 요청 및 객체 스키마가 포함됩니다.
3. 클라이언트가 대상 정보를 수집한 후 같은 도구를 다시 호출하여
   `inputResponses`를 전달합니다. 이때 새로운 JSON-RPC 요청 ID를 사용합니다.
4. 서버는 다음을 읽고 `ctx.input_responses`응답을 검증한 뒤 반환합니다
   완성된 요약을 제공합니다.

상위 수준의 `Client` 콜백을 통해 재시도를 처리합니다. 테스트에서는 또한
를 사용하여 `client.session.call_tool(..., allow_input_required=True)` 중간 결과를 확인하고 응답을 명시적으로 제공합니다. SDK 2.3.0의 레거시
백채널 도우미는 의도적으로
`ctx.elicit()` 사용하지 않습니다 <strong>않고</strong> 최신
서버에서도 사용하지 않습니다. 응답을 검증하기 전에 부작용이 있는 작업은 수행되지 않습니다.

불투명한 `requestState`값이 있다면 변경하지 않고 그대로 에코해야 합니다. 액세스나 비즈니스 로직에 영향을 주는 서버 상태는 무결성, 주체,
요청 매개변수, 만료 시각에 묶어 보호하세요. 한 번만 수행되는 작업에는 서버 측
재생 방지도 필요합니다. 이 읽기 전용 대상 예제에는 이어지는
상태가 필요하지 않으며, 사용자 입력 요청을 인증이나 작업 승인으로 간주하지 않습니다.
상태

## 진행 상황 및 취소

`stream_observations` 제한된 크기의 합성 배치를 처리합니다. 완료된 각
레코드마다 `ctx.report_progress(...)`가 생성됩니다. 결과는 배치가
완료되었을 때만 반환됩니다. 클라이언트는 진행 상황 콜백을 제공해 이러한
요청 범위 알림을 받습니다.

취소를 고려하는 await, 제한된 배치 크기, 기한, `finally`
정리 작업을 사용하세요. 다음을 포착하거나 `BaseException` 취소를 억제하지 마세요. 취소된
MCP 요청은 하위 시스템에 기록된 내용을 롤백하지 않습니다. 실패한
요청을 재시도하기 전에 애플리케이션에 멱등성 키가 필요한지 판단하세요.

장기간 유지되는 변경 알림은 다음에 속합니다 `subscriptions/listen`, 명시적으로 선택한
POST 응답 스트림이지 독립적인 GET이나 세션 전체의 SSE 채널이 아닙니다.
한 작업의 진행 상황은 해당 작업의 응답 스트림에 유지됩니다.

## 리소스, 프롬프트, 오류

서버는 다음을 제공합니다 `lesson://catalog`, 템플릿
`lesson://documents/{document}`, 그리고 `review_evidence`. 문서 매개변수
는 파일 시스템 경로로 해석되는 대신 허용 목록에 따라 제한됩니다. 프롬프트는
모델에 제공할 입력을 제안하며, 실행 가능한 권한 부여 정책은 아닙니다.

| 실패 유형 | 현재 처리 방식 |
| --- | --- |
| 지원되지 않는 버전 | JSON-RPC 오류 `-32022`, 지원되는 버전 포함 |
| HTTP 라우팅/헤더 불일치 | JSON-RPC 오류 `-32020` |
| 필수 기능 누락 | JSON-RPC 오류 `-32021` |
| 리소스 없음 또는 잘못된 매개변수 | JSON-RPC 오류 `-32602` |
| 알 수 없는 메서드 | JSON-RPC 오류 `-32601` |
| 도구 검증/공급자 실패 | 다음을 포함한 도구 결과 `isError: true` |

Streamable HTTP에서는 상태 코드가 응답의 일부를 전달합니다:

- 제거된 메서드와 같이 지원되지 않는 메서드인 `ping`는 HTTP를 반환합니다 `404` 와 함께
  `-32601`. 이는 단순한 `404` 응답을 반환하는 엔드포인트와 다릅니다. 그런 엔드포인트는
  MCP 자체를 지원하지 않습니다.
- 수락된 알림 POST는 다음을 반환합니다 `202 Accepted` 본문은 없습니다. 7월 코어 사양
  에는 HTTP 클라이언트가 전송해야 하는 클라이언트 알림이 정의되어 있지 않습니다. HTTP
  요청을 취소하려면 응답을 닫으세요.
- 호출이 완료되기 전에 진행 상황을 보내면 서버는
  `text/event-stream` 응답을 확정합니다. 서버는 다음을 전송하는 것이 좋습니다 `X-Accel-Buffering: no` 이를 통해
  프록시가 응답을 버퍼링하지 않게 하고, 주기적인 SSE 주석으로 연결을 유지합니다. 아무 내용도
  보내지 않는 호출은 일반 JSON을 반환합니다.

`test_http_request_contract_and_boundary` 및
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
에서 [테스트/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) 각 사례를 확인합니다.

예상되는 도구 실패에는 SDK의 `ToolError` 를 발생시키세요. 성공한 것처럼 보이는 "Error"로 시작하는 문자열을 반환하지 마세요. 공급자
URL에 포함된 키, 토큰, 원시 예외 페이로드를 노출하지 마세요.
원시 예외 페이로드를 노출하지 마세요.

## 로깅 및 확장

stdio의 운영 로그는 stdout이 아니라 stderr에 기록하세요. 배포 환경의 텔레메트리에는
OpenTelemetry를 사용하는 것이 좋습니다. 프로토콜 Logging은 더 이상 사용되지 않습니다. 이를
계속 유지한다면 각 `io.modelcontextprotocol/logLevel` 요청에서 <strong>각</strong> 요청에 대해 다음을 설정하고
이를 생략한 호출에 대해서는 프로토콜 메시지를 보내지 마세요. `logging/setLevel`
와 `ping` 는 제거되었습니다.

장시간 실행되는 Tasks는 코어에서 빠져나와 다음으로 이동했습니다
[Tasks 확장](https://modelcontextprotocol.io/extensions/tasks).
확장 지원은 명시적으로 협상하세요. 이전의 실험적
`tasks/result` 또는 `tasks/list` 예제를 현재 구현에 복사하지 마세요. 이
제한된 코어 예제는 Tasks를 알리지 않습니다.

## 실습

테스트에서 원시 MRTR 결과를 확인하세요. 사용자 입력 요청을 거부하고
요약이 반환되지 않는지 확인하세요. 직접 제어하는 공급자 작업에 대해 리소스 정리를 포함한
취소 테스트를 추가하세요. 취소가 외부 동작을
되돌린다고 가정하지 마세요.

## 확인 및 정리

결과가 부작용을 허용하나요? 아니요. 이는 `input_required` 추가 입력을 요청합니다. 권한 부여 및 필요한 승인은 별개로 유지됩니다.
검색은 기능을 설명하고, 현재의 각 요청에는 프로토콜 세션에 의존하는 대신
자체 메타데이터가 포함됩니다.
요청 자체의 메타데이터가 포함됩니다.

## 참고 자료

- [개정 변경 기록](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [v2.3.0의 Python SDK 소스](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 다음 학습 내용

**이전:** [사용자 지정 전송 방식](../mcp-transport/README.md) ·
**다음:** [적대적 다중 에이전트 추론](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->