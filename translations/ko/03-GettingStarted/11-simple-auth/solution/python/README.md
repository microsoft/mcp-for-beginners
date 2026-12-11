# 범위가 지정된 OAuth 액세스 토큰 확인

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

신뢰할 수 있는 발급자의 범위 지정 토큰을 허용하는 로컬 MCP 서버를 실행합니다.

## 학습 내용

토큰의 서명과 클레임을 확인하고 특정 범위를 요구합니다.

## 사전 요구 사항

CPython 사용 **3.13.17**, **mcp==2.3.0**, 및 **PyJWT==2.15.1**.
이 로컬 리소스에 사용할 액세스 토큰을 발급할 수 있는 신뢰할 수 있는 발급자가 필요합니다.
JWT, RS256 및 JWKS 용어에 대해서는
[JWT 실습](../../code/jwt-lab/python/README.md).

## 설정 및 실행

이 디렉터리에서 다음을 실행합니다:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOS 또는 Linux에서는 다음을 사용합니다 `source .venv/bin/activate` 및
`[ -e .env ] || cp .env.example .env`. 복사 단계는 기존
`.env` 파일을 보존합니다.
설정 `OAUTH_ISSUER`, `OAUTH_JWKS_URL`, 그리고 `MCP_RESOURCE` 신뢰할 수 있는
권한 부여 서버와 로컬 엔드포인트에 사용할 값을 지정합니다. 리소스는
`http://127.0.0.1:8000/mcp` 이 실행 명령에 사용할 값이어야 합니다.
해당 리소스/대상 및 정확한 범위
`Admin.Write`을 사용해 액세스 토큰을 얻고 `MCP_ACCESS_TOKEN`로 설정합니다. 검증기는 `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`을 요구하며, 공백으로 구분된 `scope` 문자열이어야 합니다.
발급자 설정이 토큰의 정확한 발급자 URL과 일치하도록 유지합니다.
로컬 개발 환경이 아니라면 발급자와 JWKS에 HTTPS를 사용합니다.

```powershell
python server.py
```

같은 환경의 다른 터미널에서 다음을 실행합니다 `python client.py`.
결과에는 현재 시간이 포함되며 `+00:00` UTC 오프셋이 표시됩니다.
커밋하지 마세요 `.env`. `util.py` 은 토큰을 검증하며 더 이상 토큰을 생성하거나
자격 증명을 기록하지 않습니다 `.env`.

## 학습 및 확인 내용

서버는 구성된 JWKS URL을 통해 RS256 서명과
발급자, 대상, 만료, ID 클레임 및 정확한 범위 일치를 검증합니다.
SDK는 `AuthSettings(validate_token_resource=True)` 리소스 바인딩을 추가합니다.
SDK는 RFC 9728 보호 리소스 메타데이터와 401 챌린지를 제공하며,
RFC 8707은 발급된 토큰을 이 리소스에 바인딩합니다.
서버는 액세스 토큰을 다른 서비스로 전달하지 않습니다.

이 [기본 단계](../../code/basic/python/README.md) 도 이 검증기를 공유하지만
을 요구합니다 `mcp:read`; 이 단계에서는 다른 권한 부여 정책을 보여 줍니다.
이 [JWT 실습](../../code/jwt-lab/python/README.md) 에서는 서명을 설명하지만
OAuth 발급은 다루지 않습니다. 어느 단계도 실제 권한 부여 서버를 대체하지 않습니다.

공유 [Python 테스트](../../../tests/python/README.md) 를
저장소 루트에서 실행하세요. 테스트에서는 실제 HTTP 리스너와 테스트 전용 JWKS
발급자, 잘못된 Bearer 헤더, 유효하지 않은 서명, 발급자/대상/만료
실패, 정확한 범위 확인, 메타데이터, UTC 타임스탬프, Host/Origin 검사를 테스트합니다.
이 오프라인 테스트로는 외부 발급자 통합이나 대화형
로그인/및 PKCE를 검증할 수 없습니다. 이를 위해서는 별도로 구성된 권한 부여 서버가 필요합니다.

소스 패턴: [공식 SDK 권한 부여](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## 이해도 확인

이 서버가 토큰을 발급하나요? 아닙니다. 구성된
권한 부여 서버의 액세스 토큰을 검증합니다.

## 문제 해결

클라이언트가 연결할 수 없다면 서버가 포트 8000에서 실행 중인지 확인하세요.
401 또는 403 오류가 발생하면 토큰의 발급자, 대상, 만료 및
`Admin.Write` 범위가 설정과 일치하는지 확인하세요. 토큰이나 토큰이 포함된 로그를 공유하지 마세요
세요.

## 요약

서버는 발급자가 제공한 토큰을 검증하고 필수 범위를 적용합니다.

## 다음 단계

계속해서 [OAuth를 살펴보세요.](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->