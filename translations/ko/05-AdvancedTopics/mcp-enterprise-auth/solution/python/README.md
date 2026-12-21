# Python의 엔터프라이즈 인증

> 이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

사용자 위임, 클라이언트 자격 증명 확장, 엔터프라이즈 관리형
인증을 로컬 IdP, 로컬 MCP 인증 서버, 그리고 두 개의
로컬 MCP 서버에서 실행합니다. 먼저 [강의 개요](../../README.md) 를 읽으세요.

> [!CAUTION]
> 이 예제용 픽스처는 교육 목적이며 프로덕션 코드는 아닙니다. 메모리에서 생성한
> 일회용 ES256 키로 토큰에 서명하고, 고정된 시계를 사용하며,
> "HTTP" 요청을 함수 호출로 처리합니다. JWKS를 공개하거나 키를 교체하지
> 않고, 비밀 정보를 안전하게 저장하거나 소켓을 열지도 않습니다. 실제 배포에서는
> 사용 중인 ID 공급자와 MCP SDK의 OAuth 지원을 사용하세요.

## 사전 요구 사항 및 설정

Python 3.13.17을 사용하세요. 이 디렉터리에서 다음을 실행합니다:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS에서는/Linux에서는 `source .venv/bin/activate` 대신 활성화하세요.
고정된 버전은 MCP SDK 2.3.0뿐입니다. 이 패키지는 PyJWT와 `cryptography`도 설치하며,
이 예제용 픽스처는 이를 사용해 토큰에 서명합니다. pytest로 테스트를 실행하려면
`"pytest>=9.2.0,<10"`도 설치하세요. 표준 라이브러리의 `unittest` 실행기를 사용해도 됩니다.

## 실행

```powershell
python -W error demo.py
```

이 데모는 여덟 가지 시나리오를 실행하고 JSON 보고서 하나를 출력합니다. 보고서에는
토큰이 포함되지 않습니다. 다음과 비교해 보세요
[예상 출력](../../README.md#expected-output).

의 HTTP 트랜스크립트를 다시 생성하려면 `../../transcripts`다음 명령을 실행하세요:

```powershell
python -W error demo.py --write-transcripts
```

테스트에서 커밋된 트랜스크립트와 새로 생성된 출력을 비교하므로, 픽스처를 변경할
때마다 트랜스크립트를 다시 생성하세요.

## 검증

```powershell
python -W error -m pytest -q
```

또는 pytest 없이 다음을 실행하세요:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

테스트 33개가 모두 통과해야 합니다. 네트워크는 필요하지 않습니다. 한 테스트가 소켓을 비활성화하고
모든 시나리오를 실행합니다. 각 테스트는 발급되거나 승인된 모든 토큰을 설정에서 가져온 제한과
대조하는 감사로 끝납니다. 따라서 액세스 범위를 넓히는 흐름은 해당 흐름을 실행한
테스트에서 실패합니다. 자세한 내용은
[동작 검증](../../README.md#verify-the-behavior) 에서 각 테스트가 어떤 기준에 대응하는지
확인하세요.

## 이 디렉터리의 구성

| 파일 | 기능 |
| --- | --- |
| `idp.py` | 엔터프라이즈 IdP. 사용자를 로그인시킨 다음 ID 토큰을 ID-JAG로 교환합니다 (RFC 8693) 그룹 정책을 적용합니다. |
| `authorization_server.py` | 경로가 포함된 발급자를 사용하는 MCP 인증 서버입니다. 다음을 지원합니다 `authorization_code` PKCE를 사용하는 `refresh_token`, `client_credentials`와 ID-JAG용 JWT bearer grant입니다. 설정하지 않으면 refresh token을 거부합니다. |
| `resource_server.py` | MCP 서버의 HTTP 계층입니다. 다음을 확인합니다 `typ`, `iss`, `aud`와 scope, 그리고 `Mcp-Method` 및 `Mcp-Name` 헤더를 확인하고 보호된 리소스 메타데이터를 제공합니다. |
| `discovery.py` | SEP-2351 순서에 따라 메타데이터 URL을 구성하고 메타데이터를 확인합니다 `issuer`. |
| `client.py` | 세 가지 클라이언트: 사용자 위임, 서비스, EMA 에이전트입니다. RFC 9207 검사, 확장 협상, 대체 동작, 발급자별 자격 증명도 포함합니다. |
| `world.py` | 각 당사자를 하나의 메모리 내 환경에 연결하고, 호스트와 경로에 따라 요청을 라우팅하며, 소유하지 않은 호스트는 모두 거부합니다. |
| `tokens.py` | 교육용 JWT 서명 및 검증 도우미입니다. |
| `wire.py` | HTTP 형태의 간단한 요청 및 응답 타입입니다. |
| `asgi.py` | MCP SDK의 OAuth 제공자가 픽스처를 프로세스 내에서 호출할 수 있도록 하는 ASGI 어댑터입니다. |
| `demo.py` | 시나리오를 실행하고, 보고서를 출력하며, 트랜스크립트를 생성합니다. |
| `test_enterprise_auth.py` | 테스트입니다. |

## 다른 픽스처 설정 사용해 보기

`world.build_world()` 는 한 번에 한 가지 항목만 변경하는 키워드 인수를 받습니다.
예를 들어 인증 서버 메타데이터에서 ID-JAG 프로필을 끄고
EMA 에이전트에 대체 클라이언트를 지정해 보세요. 이 디렉터리에서 다음을 실행합니다:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

예상 출력:

```text
200 ['fallback:authorization_code']
```

가 없으면 `fallback=`에이전트는 `ExtensionUnavailable` 를 보내기 전에 예외를 발생시킵니다. 다른 설정은
에서 읽어 보세요 `build_world` 의 `world.py` 에 나와 있습니다. 예를 들면
와 `metadata_location`, `issue_refresh_tokens`, `include_iss`등이 있습니다,
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->