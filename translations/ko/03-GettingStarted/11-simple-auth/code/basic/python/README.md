# MCP 엔드포인트 보호하기

이 학습에서는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

발급자가 제공한 토큰으로 보호되는 서버에 로컬 MCP 클라이언트를 연결합니다.

## 학습 내용

토큰 검증을 구성하고 인증과 토큰 발급을 구분합니다.

## 사전 요구 사항

CPython 사용 **3.13.17**, **mcp==2.3.0**, 및 **PyJWT==2.15.1**.
이 로컬 리소스용 액세스 토큰을 발급할 수 있는 신뢰할 수 있는 발급자가 필요합니다.
JWT, RS256 및 JWKS 용어는 다음을 참조하세요: [JWT 실습](../../jwt-lab/python/README.md).

## 설정 및 실행

이 디렉터리에서 다음을 실행합니다:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOS 또는 Linux에서는 다음을 사용합니다 `source .venv/bin/activate` 및
`[ -e .env ] || cp .env.example .env`. 복사 단계에서는 기존
`.env` 파일
설정 `OAUTH_ISSUER` 및 `OAUTH_JWKS_URL` 신뢰할 수 있는 발급자와 해당 발급자의 공개
키 세트 URL을 지정하고 다음을 설정합니다
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
해당 발급자에게서 RS256 액세스 토큰을 발급받습니다. 대상은/리소스가
와 같고 `MCP_RESOURCE` 정확한 범위는 `mcp:read`입니다. 이를 `MCP_ACCESS_TOKEN`.
로컬 개발 환경이 아니라면 발급자와 JWKS에 HTTPS를 사용하세요.

```powershell
python server.py
```

실행합니다 `python client.py` 같은 환경을 사용하는 두 번째 터미널에서
클라이언트는 최신 서버를 검색하고 다음을 호출합니다 `get_time`. 그러면 다음을 반환합니다
시간대 정보가 있는 UTC 타임스탬프입니다. 다음을 커밋하지 마세요 `.env` 또는 공급자 API 키를
MCP 액세스 토큰으로 사용하지 마세요.

## 학습 내용

공식 SDK의 `TokenVerifier` 및 `AuthSettings` 는 인증을 강제하고,
정확한 범위와 리소스 바인딩을 적용합니다. 이 단계에서는 공유된
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py)를 사용하며, 이는 RS256
서명, 발급자, 대상, 필수 신원 클레임 및 만료를 JWKS와 대조해 확인합니다. 솔루션 단계에서는
대신 `Admin.Write` 을 사용해야 합니다 `mcp:read`.
고정 토큰이나 사용자 지정 헤더 구문 분석 미들웨어는 남아 있지 않습니다.

SDK는 다음을 게시합니다 `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
인증되지 않은 호출은 401 응답과 함께 다음을 받습니다 `WWW-Authenticate` 및 메타데이터
포인터를 받습니다. 유효한 토큰이라도 필수 범위가 없으면 403 응답을 받습니다.
정확한 리소스에 대한 토큰 요청은 RFC 8707을 따릅니다.
이 샘플은 기존 토큰을 사용하며, 대화형 로그인이나 동의 또는
PKCE를 보여 주지는 않습니다.

다음을 실행하세요: [공유 Python 테스트](../../../../tests/python/README.md) 저장소
루트에서 실행합니다. 테스트에서는 우회 검증기가 아니라 실제 RSA 서명을 사용하는 로컬 테스트 전용 JWKS 발급자를 사용합니다. 외부 발급자와 통합하려면
자격 증명과 신뢰할 수 있는 발급자가 필요합니다.
자격 증명과 신뢰할 수 있는 발급자가 필요합니다.

소스 패턴: [공식 SDK 인증](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## 이해도 확인

이 샘플은 액세스 토큰을 발급하나요? 아니요. 신뢰할 수 있는 발급자가 제공한 토큰을 검증합니다
발급자.

## 문제 해결

클라이언트가 연결할 수 없다면 서버가 포트 8000에서 실행 중인지 확인하세요.
401 또는 403 응답이 나타나면 토큰의 발급자, 대상, 만료 시간 및 `mcp:read`
범위가 설정과 일치하는지 확인하세요. 토큰이나 토큰이 포함된 로그를 공유하지 마세요.

## 요약

서버는 요청을 처리하기 전에 발급자가 제공한 토큰을 검증합니다.

## 다음 단계

다음 내용을 이어서 학습하세요: [인증 솔루션](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->