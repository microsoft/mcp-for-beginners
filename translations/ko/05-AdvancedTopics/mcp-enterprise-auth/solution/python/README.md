# Python의 엔터프라이즈 인증

> 이 강의는 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

사용자 위임, 클라이언트 자격 증명 확장 및 엔터프라이즈 관리형
권한 부여를 로컬 IdP, 로컬 MCP 권한 부여 서버 및 두 개의
로컬 MCP 서버를 다룹니다. 먼저 [강의 개요를](../../README.md) 읽으세요.

> [!CAUTION]
> 이 예제는 학습용 픽스처이며 프로덕션 코드는 아닙니다. 메모리에서 생성한
> 일회용 ES256 키로 토큰에 서명하고, 고정된 시계를 사용하며
> "HTTP" 요청을 함수 호출로 처리합니다. JWKS를 게시하거나 키를 교체하거나
> 비밀 정보를 안전하게 저장하거나 소켓을 열지 않습니다. 실제 배포에서는 ID 공급자와
> MCP SDK의 OAuth 지원을 사용하세요.

## 사전 요구 사항 및 설정

Python 3.13.17을 사용하세요. 이 디렉터리에서 다음을 실행합니다:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux `source .venv/bin/activate` 대신 활성화하세요.
고정된 버전은 MCP SDK 2.3.0뿐입니다. 이 패키지는 PyJWT와 `cryptography`, 그리고
픽스처에서 토큰 서명에 사용하는 패키지도 설치합니다. pytest로 테스트를 실행하려면 다음도 설치하세요:
`"pytest>=9.2.0,<10"`. 표준 라이브러리의 `unittest` 실행기도 사용할 수 있습니다.

## 실행

```powershell
python -W error demo.py
```

데모는 여덟 가지 시나리오를 실행하고 JSON 보고서 하나를 출력합니다. 보고서에는 토큰이
포함되지 않습니다. 다음과
[예상 출력](../../README.md#expected-output).

HTTP 트랜스크립트를 다시 생성하려면 `../../transcripts`다음을 실행하세요:

```powershell
python -W error demo.py --write-transcripts
```

테스트에서는 저장소에 포함된 트랜스크립트와 새로 생성한 출력을 비교하므로, 픽스처를 변경할 때마다
트랜스크립트를 다시 생성하세요.

## 검증

```powershell
python -W error -m pytest -q
```

또는 pytest 없이 다음을 실행하세요:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

테스트 33개가 모두 통과해야 합니다. 네트워크는 필요하지 않습니다. 테스트 하나가 소켓을 비활성화한 뒤
모든 시나리오를 실행합니다. 각 테스트는 발급되거나 승인된 모든 토큰을
설정에서 가져온 제한 사항과 비교하는 감사로 끝납니다. 따라서 접근 권한을 넓히는 흐름은
해당 흐름을 실행한 테스트에서 실패합니다. 자세한 내용은
[동작 검증](../../README.md#verify-the-behavior) 각 기준에 대응하는 테스트를
확인하세요.

## 이 디렉터리의 구성

| 파일 | 기능 |
| --- | --- |
| `idp.py` | 엔터프라이즈 IdP입니다. 사용자를 로그인시킨 다음 ID 토큰을 ID-JAG로 교환하며, (RFC 8693) 그룹 정책을 적용합니다. |
| `authorization_server.py` | 경로가 포함된 발급자를 사용하는 MCP 권한 부여 서버입니다. 다음을 지원합니다: `authorization_code` PKCE를 사용한 `refresh_token`, `client_credentials`및 ID-JAG용 JWT bearer grant를 지원합니다. 설정하지 않으면 refresh token 발급을 거부합니다. |
| `resource_server.py` | MCP 서버의 HTTP 계층입니다. 다음을 확인합니다: `typ`, `iss`, `aud`범위 및 `Mcp-Method` 헤더를 확인하고 `Mcp-Name` 보호된 리소스 메타데이터를 제공합니다. |
| `discovery.py` | SEP-2351 순서로 메타데이터 URL을 만들고 메타데이터를 확인합니다. `issuer`. |
| `client.py` | 세 클라이언트, 즉 사용자 위임, 서비스 및 EMA 에이전트입니다. RFC 9207 검사, 확장 협상, 대체 동작 및 발급자별 자격 증명도 포함합니다. |
| `world.py` | 구성 요소를 하나의 메모리 내 환경에 연결하고, 호스트와 경로에 따라 요청을 처리하며, 소유하지 않은 호스트는 모두 거부합니다. |
| `tokens.py` | 학습용 JWT 서명 및 검증 도우미입니다. |
| `wire.py` | HTTP 요청 및 응답을 흉내 내는 간단한 형식입니다. |
| `asgi.py` | MCP SDK의 OAuth 공급자가 프로세스 내에서 픽스처를 호출할 수 있도록 하는 ASGI 어댑터입니다. |
| `demo.py` | 시나리오를 실행하고 보고서를 출력하며 트랜스크립트를 렌더링합니다. |
| `test_enterprise_auth.py` | 테스트입니다. |

## 다른 픽스처 설정 사용해 보기

`world.build_world()` 키워드 인수를 받아 한 번에 한 가지 설정을 변경합니다.
예를 들어, 권한 부여 서버 메타데이터에서 ID-JAG 프로필을 끄고
EMA 에이전트에 대체 클라이언트를 지정해 보세요. 이 디렉터리에서 다음을 실행합니다:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

예상 출력:

```text
200 ['fallback:authorization_code']
```

옵션 `fallback=`이 없으면 에이전트는 `ExtensionUnavailable` 토큰 요청을 보내기 전에
다른 설정에 대한 내용은 `build_world` 에 있는 `world.py` 를 참조하세요. 예를 들어
다음과 같은 설정이 있습니다: `metadata_location`, `issue_refresh_tokens`, `include_iss`등,
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->