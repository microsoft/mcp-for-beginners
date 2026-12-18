# 범위가 지정된 OAuth 액세스 토큰 검증

이 실습의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

신뢰할 수 있는 발급자가 발급한 범위 지정 토큰을 수락하는 로컬 MCP 서버를 실행합니다.

## 학습 내용

토큰의 서명과 클레임을 검증하고 특정 스코프를 요구합니다.

## 사전 요구 사항

CPython 사용 **3.13.17**, **mcp==2.3.0**, 및 **PyJWT==2.15.1**.
이 로컬 리소스용 액세스 토큰을 발급할 수 있는 신뢰할 수 있는 발급자가 필요합니다.
JWT, RS256 및 JWKS 용어는 다음을 참조하세요.
[JWT 실습](../../code/jwt-lab/python/README.md).

## 설정 및 실행

이 디렉터리에서:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOS 또는 Linux에서는 `source .venv/bin/activate` 및
`[ -e .env ] || cp .env.example .env`를 사용하세요. 복사 단계에서는 기존
`.env` 파일을 보존합니다.
설정 `OAUTH_ISSUER`, `OAUTH_JWKS_URL`하고 `MCP_RESOURCE` 신뢰할 수 있는
인증 서버와 로컬 엔드포인트에 맞게 설정합니다. 리소스는 이 실행 명령에 사용할 수 있도록
`http://127.0.0.1:8000/mcp` 설정되어 있어야 합니다.
해당 리소스를 대상으로 하는 액세스 토큰을 발급받고/대상(audience)과 정확한 스코프를 지정한 다음
`Admin.Write`을 설정합니다. `MCP_ACCESS_TOKEN`입니다. 검증기는 `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`과 공백으로 구분된 `scope` 문자열을 요구합니다.
발급자 설정이 토큰의 정확한 발급자 URL과 일치하도록 유지하세요.
로컬 개발 환경이 아니라면 발급자 및 JWKS에 HTTPS를 사용하세요.

```powershell
python server.py
```

동일한 환경을 사용하는 다른 터미널에서 다음을 실행합니다. `python client.py`.
결과에는 현재 시각이 포함되며, 시간대 오프셋은 `+00:00` UTC입니다.
다음을 커밋하지 마세요. `.env`. `util.py` 는 토큰을 검증하며, 더 이상 토큰을 생성하거나
자격 증명을 다음 위치에 기록하지 않습니다. `.env`.

## 학습하고 검증하는 내용

서버는 구성된 JWKS URL을 통해 RS256 서명을 검증하고,
발급자, 대상, 만료, ID 클레임 및 정확한 스코프 포함 여부도 검증합니다.
SDK는 `AuthSettings(validate_token_resource=True)` 리소스 바인딩을 추가합니다.
SDK는 RFC 9728 보호 리소스 메타데이터와 401 챌린지를 제공합니다.
RFC 8707은 발급된 토큰을 이 리소스에 바인딩합니다.
서버는 액세스 토큰을 다른 서비스로 전달하지 않습니다.

이 [기본 단계는](../../code/basic/python/README.md) 이 검증기를 공유하지만
다음을 요구합니다. `mcp:read`이 단계에서는 다른 인증 정책을 보여 줍니다.
이 [JWT 실습은](../../code/jwt-lab/python/README.md) 서명을 설명하지만
OAuth 발급은 설명하지 않습니다. 어느 단계도 실제 인증 서버를 대체하지 않습니다.

다음에서 [공유 Python 테스트를](../../../tests/python/README.md) 실행하세요:
저장소 루트에서 실행하면 실제 HTTP 리스너와 테스트 전용 JWKS를 테스트합니다.
발급자, 잘못된 Bearer 헤더, 유효하지 않은 서명, 발급자/대상,/만료
오류, 정확한 스코프 검사, 메타데이터, UTC 타임스탬프, Host/Origin 검사를 테스트합니다.
이 오프라인 테스트로는 외부 발급자 통합이나 대화형
로그인을/확인할 수 없습니다. 이를 위해서는 별도로 구성한 인증 서버가 필요합니다.

참고 패턴: [공식 SDK 인증](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## 이해도 확인

이 서버가 토큰을 발급하나요? 아니요. 구성된 인증 서버에서 발급한 액세스 토큰을
검증합니다.

## 문제 해결

클라이언트가 연결할 수 없으면 서버가 포트 8000에서 실행 중인지 확인하세요.
401 또는 403 오류가 발생하면 토큰의 발급자, 대상, 만료 시간과
`Admin.Write` 스코프가 설정과 일치하는지 확인하세요. 토큰이나 토큰이 포함된 로그를 공유하지 마세요.
토큰을 공유하지 마세요.

## 요약

서버는 발급자가 제공한 토큰을 검증하고 필수 스코프를 적용합니다.

## 다음 단계

다음으로 진행하세요: [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->