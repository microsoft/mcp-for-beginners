# MCP를 변경하지 않고 전송 방식을 바꾸기

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python을 사용하고 **3.13.17** 공식 `mcp` SDK **2.3.0**, 에 고정된
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5단계 · 고급 · 예상 소요 시간 60~120분**, 설정, 다운로드,
클라우드 프로비저닝 제외. 먼저 [모듈 09](../../09-CaseStudy/README.md)
을 완료하고 [로컬 테스트 환경](../README.md#run-and-validate).
전송 방식은 클라이언트와 서버 사이에서 MCP 메시지를 전달합니다.
독성 메시지는 처리가 반복적으로 실패하므로 무한 재시도 루프 대신
명시적인 처리 정책이 필요합니다.
멱등 작업은 추가 효과를 일으키지 않고 반복 실행할 수 있습니다.
서버 전송 이벤트 (SSE) 는 서버가 HTTP를 통해 이벤트를 보내는 방식입니다.
JSON-RPC는 요청과 응답에 사용되는 메시지 형식입니다.
다중 왕복 요청 (MRTR) 을 사용하면 서버가 입력을 요청하고 클라이언트는 응답과 함께 작업을
재시도할 수 있습니다.

## 학습 목표

- JSON-RPC와/MCP 의미 체계를 전송 방식의 전달 메커니즘과 구분합니다.
- 대기열 크기 제한, 응답 상관관계, 취소 정리를 구현합니다.
- 요청별 메타데이터와 현재 검색 동작을 유지합니다.
- Event Grid와/Event Hubs 설계를 SDK 인터페이스를 지어내지 않고 평가합니다.
- 상호 운용 가능한 클라이언트가 연결되어야 한다면 표준 전송 방식을 우선합니다.

## 예제 실행

이 [대기열 전송 예제](../../../../05-AdvancedTopics/samples/queue_transport.py) 에서는
어댑터 경계를 보여 줍니다. 공개된 저수준 `Server` 콜백,
공식 SDK 메모리 스트림 및 `ClientSession`.

다음에서 `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

대기열 예제는 도구 하나를 나열하고 `echo` 출력을 표시합니다. `Bounded queue transport`.
테스트는 통과 및/실패 요약을 보고합니다. 만약 `mcp` 가져오기에 실패하면
모듈 설정에서 [환경을 활성화하세요.](../README.md#run-and-validate).

용량이 제한된 메시지 하나짜리 대기열 두 개가 `SessionMessage` 클라이언트와 서버 사이에서 객체를 전달합니다. SDK는 요청 ID, 검색, 버전 메타데이터,
스키마 및 응답 엔벨로프를 처리합니다. 어댑터는 서버를 태스크 그룹에서 시작하고
연결이 닫히면 서버를 취소하고
조인합니다. 페이로드 검증은/에코 입력을 1,000자로 제한합니다.
이것은

프로세스 내 교육용 전송 방식이지 **브로커 와이어 형식,**, 영구 대기열 또는 분산 인증 메커니즘이 아닙니다.
Event Grid, Event Hubs, Kafka 또는 Pulsar 연결을 지원한다고 주장하지 않습니다. 실제 네트워크 어댑터는
프레임을 직렬화하고 검증하며 피어를 독립적으로 인증해야 합니다.
현재 계약 유지

## 모든 요청은 독립적이며, 검색은 세션을 생성하지 않습니다.

다음을 사용합니다:
각 요청의 버전 및 클라이언트 기능, 그리고 `server/discover`결과에 포함되는 정보입니다. 안정적인 목록에는 현재 캐시 힌트가 포함됩니다. 전송 방식의
`resultType` 메시지 ID를 JSON-RPC 요청 ID와 구분하세요.
요청 범위의 진행 상황 및 진단 알림을

해당 작업과 함께 전달합니다. MRTR
결과를 반환하고 `input_required` 클라이언트의 재시도를 처리하세요. 요청하지 않은 역방향 RPC를 만들지 마세요. 모든
연속 상태를 검증하고 대기열 파티션을 근거로 권한을 추론하지 마세요.
영구 브로커의 최소 한 번 전달 방식이 부작용이 있는 도구의 정확히 한 번 실행을 보장하지는 않습니다.

애플리케이션 멱등성, 중복 억제, 보존 기간 제한, 기한, 취소 및 독성 메시지 처리를 정의하세요. 결과가 불확실한 상태에서 메시지가 재전달되더라도
유료 작업이 자신도 모르게 두 번 실행되어서는 안 됩니다.
표준 HTTP 대안
이

## HTTP 예제

는 공식 Streamable HTTP [전송 방식과 루프백 Host](../../../../05-AdvancedTopics/samples/http_server.py) Origin 검사를 사용합니다. 모듈 디렉터리에서 실행하세요:
현재 POST 요청에는/및

```powershell
python samples\http_server.py
```

필요한 경우 `Mcp-Method` 가 포함됩니다. `Mcp-Name` 요청 및 본문 메타데이터가 일치해야 합니다. GET 스트림, SSE 이벤트
`MCP-Protocol-Version` ID,
재전달 및 프로토콜 세션 헤더는 `Last-Event-ID` 현재 전송 방식에 포함되지 않습니다. 장기간 지속되는 변경 알림에는 명시적으로 활성화한
POST 스트림을 사용합니다.
`subscriptions/listen` 로컬 산술 서버는 의도적으로 인증을 사용하지 않으며 보호된 데이터를 포함하지 않습니다. 보호된 원격 배포를 설계하기 전에

OAuth 예제
를 사용하세요. [Event Grid 및 Event Hubs 설계 연습](../mcp-oauth2-demo/README.md) 표준 MCP 엔드포인트를 가장자리에 두고 브로커는 도구 뒤에서 사용하세요. 양쪽 클라이언트와 서버가 동일한 사용자 지정 전송 방식을 의도적으로 구현하는 경우는 예외입니다.
이렇게 하면 클라이언트 상호 운용성을 유지하고 브로커의 전달 의미 체계를 프로토콜 동작과 분리할 수 있습니다.

## Event Grid에서는 웹훅이 수신 확인을 도구 완료와 별도로 처리하는 방식, 중복 이벤트를 감지하는 방식, 응답을 가져올 위치를 결정하세요.

Event Hubs에서는 파티션 키, 소비자 체크포인트, 순서 지정 및 보존 기간을 정의하세요. 두 설계 모두 관리형 자격 증명, 최소 권한, 암호화, 안전한 원격 측정 및 작업별 권한 부여를 사용하세요.
순서가 바뀐 전달, 중복 전달, 크기를 초과한 메시지, 취소, 만료된 요청 및 응답 손실을 테스트하세요. 제한된 작업 부하에서 지연 시간과 대기열 깊이를 측정하세요.
대기열 예제의 테스트만으로는 실제 Azure 브로커 전달, 배포 또는 성능을 입증할 수 없습니다. 이를 검증하려면 프로비저닝된 리소스와 별도의 테스트가 필요합니다.
확인 및 요약

프로세스 내 대기열 예제는 영구 전달을 제공하나요? 아닙니다. 용량이 제한된 대기열은 단일 프로세스 내에서 메시지 교환과 정리를 보여 줍니다.
분산 어댑터는 MCP 요청 및 응답 계약을 유지하면서 인증, 전달 및 재생 동작을 독립적으로 검증해야 합니다.
참고 자료
전송 요구 사항
Streamable HTTP

Python SDK v2.3.0
다음 내용
이전
컨텍스트 엔지니어링
다음

## 프로토콜 기능

프로토콜 기능
프로토콜 기능
프로토콜 기능
프로토콜 기능

## 프로토콜 기능

- [프로토콜 기능](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [프로토콜 기능](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [프로토콜 기능](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 프로토콜 기능

**프로토콜 기능:** [프로토콜 기능](../mcp-contextengineering/README.md) ·
**프로토콜 기능:** [프로토콜 기능](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->