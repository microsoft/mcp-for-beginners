# Python의 게이트웨이 정책

> 이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

정책 게이트웨이, MCP 서버, 제공자 스텁을 루프백에서 실행한 다음
호스트 클라이언트가 헤더를 복제하고, 범위를 상향 조정하고, 추적 정보를 전달하고,
손실된 쓰기 요청을 안전하게 재시도하는 과정을 살펴봅니다. 먼저 [강의 개요를](../../README.md) 읽으세요.

## 사전 요구 사항 및 설정

Python 3.13.17을 사용하세요. 이 디렉터리에서 다음을 실행합니다:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS에서는/Linux에서는 다음 명령으로 활성화합니다 `source .venv/bin/activate` 대신.
고정된 유일한 버전은 MCP SDK 2.3.0입니다. 실습에서는 `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, 그리고 `opentelemetry-api`,도 가져오는데,
해당 SDK 릴리스가 이를 설치합니다.

## 실행

```powershell
python -W error client.py
```

클라이언트는 제공자, MCP 서버, 게이트웨이를 사용 가능한
루프백 포트에서 시작하고, 안내 과정을 한 번 실행한 뒤 JSON 행 5개를 출력합니다. 결과를
다음과 [예상 출력](../../README.md#run-the-lab).

스택을 계속 실행해 직접 요청을 보내려면 다음을 실행하세요
`python gateway.py --port 8765`. 게이트웨이 URL과 실습 발급자를 출력하고,
Ctrl+C를 누를 때까지 실행됩니다. 이 디렉터리의 다른 터미널에서 해당 게이트웨이용
실습 토큰을 발급합니다:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

다음과 같이 전송하세요 `Authorization: Bearer <token>` 강의에서 설명하는 라우팅 헤더와 함께 전송합니다. 게이트웨이는
요청에 `Origin` 헤더가 있으면 거부하므로,
같은 브라우저가 아닌 클라이언트를 사용하세요. 예를 들면 `curl`.

## 파일

| 파일 | 포함 내용 |
| --- | --- |
| `gateway.py` | 정책 게이트웨이, `running_stack()` 헬퍼, 그리고 응답 유실 장애. |
| `server.py` | `MCPServer` 와 함께 `get_forecast` 그리고 `book_slot`, 멱등성 `BookingStore`, 그리고 `ProviderStub`. |
| `client.py` | `HostClient`: 헤더 복제, 제한된 범위 상향 조정, 추적 컨텍스트, 안전한 재시도. |
| `tokens.py` | 실습 발급자: HS256 토큰, 범위 계층 구조, 동의, 그리고 다음을 사용한 코드 교환 `iss`. |
| `tracing.py` | W3C `traceparent` 파싱, baggage 필터링, 메모리 내 스팬 로그. |
| `test_gateway.py` | 기준별로 분류된 테스트 44개. |

## 검증

```powershell
python -W error -m unittest -v test_gateway
```

테스트 44개가 통과해야 합니다. 테스트는 오프라인으로 실행되며 다음에만 바인딩됩니다 `127.0.0.1` 의
임시 포트. `python -m pytest -q` 동일한 테스트를 실행합니다.

| 테스트 클래스 | 기준 |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, 프로토콜 버전이 본문과 일치합니다; `tools/list` 없이 `Mcp-Name` 통과합니다. |
| `McpParamTests` | 유효한 `Region` 주석, 잘못된 주석, 헤더/본문 불일치. |
| `AuthorizationTests` | 발급자, 대상, 만료, 서명 실패는 (401) 범위 실패와 별도로 처리됩니다 (403); 헤더는 권한을 부여하지 않습니다. |
| `StepUpTests` | 챌린지, 동의, 범위의 합집합, 한 번의 재시도, 거부, 제한된 재시도, RFC 9207 `iss`. |
| `TraceTests` | 동일한 추적 ID와 부모 링크가 제공자를 거쳐 전달되며, `tracestate`민감한 baggage는 제거됩니다. |
| `DroppedResponseTests` | 동일한 작업 키로 새 요청 ID를 보내면 예약이 하나만 생성됩니다. |
| `DemoTests` | `client.py` 강의에 설명된 출력을 출력합니다. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->