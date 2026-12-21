# Python의 게이트웨이 정책

> 이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

정책 게이트웨이, MCP 서버, 프로바이더 스텁을 루프백에서 실행한 다음
호스트 클라이언트가 헤더를 미러링하고, 스코프를 단계적으로 높이며, 트레이스를 전달하고,
손실된 쓰기 요청을 안전하게 재시도하는 과정을 확인합니다. 먼저 [강의 개요를](../../README.md) 읽으세요.

## 사전 요구 사항 및 설정

Python 3.13.17을 사용합니다. 이 디렉터리에서:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS에서는/Linux에서는 다음으로 활성화합니다 `source .venv/bin/activate` 대신.
고정 버전은 MCP SDK 2.3.0뿐입니다. 실습에서는 다음도 가져옵니다 `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, 그리고 `opentelemetry-api`, 이 항목들은
해당 SDK 릴리스가 설치합니다.

## 실행

```powershell
python -W error client.py
```

클라이언트는 사용 가능한 루프백 포트에서 프로바이더, MCP 서버, 게이트웨이를 시작하고
한 차례 안내 과정을 실행한 뒤 JSON 줄 다섯 개를 출력합니다. 이를
다음과 [예상 출력](../../README.md#run-the-lab).

비교하세요. 직접 요청을 보내도록 스택을 계속 실행해 두려면 다음을 실행합니다
`python gateway.py --port 8765`. 게이트웨이 URL과 실습용 발급자를 출력하고,
Ctrl+C를 누를 때까지 실행됩니다. 같은 디렉터리의 다른 터미널에서
해당 게이트웨이용 실습 토큰을 발급합니다:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

이를 다음과 같이 전송하고 `Authorization: Bearer <token>` 강의에서 설명하는 라우팅 헤더를 함께 사용합니다.
게이트웨이는 다음이 포함된 모든 요청을 거부하므로 `Origin` 헤더가 있는
브라우저가 아닌 클라이언트(예: `curl`.

## 파일

| 파일 | 포함된 내용 |
| --- | --- |
| `gateway.py` | 정책 게이트웨이, `running_stack()` 헬퍼, 그리고 응답이 누락되는 장애입니다. |
| `server.py` | `MCPServer` 와 `get_forecast` 및 `book_slot`, 멱등성 `BookingStore`, 그리고 `ProviderStub`. |
| `client.py` | `HostClient`: 헤더 미러링, 제한된 단계적 권한 상승, 트레이스 컨텍스트, 안전한 재시도. |
| `tokens.py` | 실습용 발급자: HS256 토큰, 스코프 계층 구조, 동의, 그리고 다음을 이용한 코드 교환 `iss`. |
| `tracing.py` | W3C `traceparent` 파싱, baggage 필터링, 메모리 내 스팬 로그. |
| `test_gateway.py` | 기준별로 묶은 테스트 44개. |

## 검증

```powershell
python -W error -m unittest -v test_gateway
```

테스트 44개가 모두 통과해야 합니다. 오프라인에서 실행되며 다음 주소에만 바인딩됩니다 `127.0.0.1` 의
임시 포트에서 실행됩니다. `python -m pytest -q` 동일한 테스트를 실행합니다.

| 테스트 클래스 | 기준 |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, 프로토콜 버전이 본문과 일치하며, `tools/list` 없이도 `Mcp-Name` 통과합니다. |
| `McpParamTests` | 유효한 `Region` 주석, 유효하지 않은 주석, 헤더/본문 불일치. |
| `AuthorizationTests` | 발급자, 대상, 만료, 서명 오류는 (401) 스코프 오류와 별도로 처리되며 (403); 헤더는 권한을 부여하지 않습니다. |
| `StepUpTests` | 챌린지, 동의, 스코프 통합, 재시도 한 번, 거부, 횟수가 제한된 재시도, RFC 9207 `iss`. |
| `TraceTests` | 프로바이더를 거치는 동안 동일한 트레이스 ID와 부모 링크가 유지되고 `tracestate`, 민감한 baggage는 제거됩니다. |
| `DroppedResponseTests` | 동일한 작업 키로 새 요청 ID를 사용하면 예약은 한 번만 이루어집니다. |
| `DemoTests` | `client.py` 강의에 설명된 출력을 출력합니다. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->