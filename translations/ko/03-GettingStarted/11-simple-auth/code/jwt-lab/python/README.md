# 서명된 JWT 클레임 알아보기

이 강의의 대상 버전은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP 서버를 시작하지 않고 로컬 교육용 토큰에 서명하고 검증합니다.

## 배울 내용

일반적인 JWT 클레임을 식별하고 서명이 무엇을 검증하는지 설명합니다.

## 사전 요구 사항

CPython을 사용합니다 **3.13.17** 및 **PyJWT==2.15.1[crypto]==2.15.1**.
주변 MCP 예제에서는 **mcp==2.3.0**; 을 사용하지만 이 사전 요구 사항 실습은
MCP 엔드포인트를 제공하지 않습니다.

## 설정 및 실행

이 디렉터리에서 실행합니다:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

macOS 또는 Linux에서는 다음 명령으로 활성화합니다 `source .venv/bin/activate`.
프로그램은 임시 RSA 키를 생성하고 5분 유효한 RS256 JWT에 서명한 다음,
클레임을 출력하기 전에 서명, 발급자, 대상 및 만료 시간을 검증합니다.
키와 토큰은 디스크에 저장되지 않습니다.

출력은 다음 항목을 포함하는 Python 딕셔너리입니다 `iss` (발급자), `aud` (의도된
대상), `sub` (주체), `client_id`, `scope`, `iat` (발급 시간)및
`exp` (만료)시간은 실행할 때마다 바뀝니다.

## 배우는 내용

JSON 웹 토큰 (JWT) 에는 클레임이 담깁니다. 토큰을 발급한 사람과
토큰의 대상이 누구인지에 대한 진술 등이 그 예입니다. RS256은 개인 키로 서명하고
공개 키로 검증하는 서명 알고리즘입니다. JWKS는 검증자가 서명을 확인하는 데
사용할 수 있도록 공개된 공개 키 집합입니다.

JWT 서명은 무결성을 보여 주는 것이지, OAuth 로그인이나 권한 부여
서버를 구현하는 것이 아닙니다. 예제에서 생성한 키는 학습용일 뿐입니다. 이 실습으로
보호된 서버용 토큰을 발급하지 마세요.
대신 [기본 MCP 서버는](../../basic/python/README.md) 다음을 신뢰합니다:
외부 발급자의 JWKS를 사용하며 리소스에 바인딩된 액세스 토큰을 요구합니다.

실습과 실제 HTTP 검증기 오류 사례를 확인하려면 [공유 Python 테스트를](../../../../tests/python/README.md) 저장소 루트에서
실행하세요.
이 실습에서는 대화형 로그인과 PKCE를 구현하지 않습니다.

참조: [PyJWT 사용법](https://pyjwt.readthedocs.io/en/stable/usage.html).

## 문제 해결

Python에서 `jwt` 또는 `cryptography`을 가져올 수 없다면 가상 환경을 활성화한 다음
다시 실행하세요 `python -m pip install -r requirements.txt` 이 디렉터리에서.

## 이해도 확인

JWT에 서명하면 OAuth 로그인이 구현되나요? 아닙니다. 서명은 무결성을 보여 줄 뿐이며,
로그인과 권한 부여에는 추가 메커니즘이 필요합니다.

## 요약

JWT 서명은 클레임이 감지되지 않은 채 수정되는 것을 막지만,
로그인을 구현하지는 않습니다.

## 다음 단계

계속해서 [기본 MCP 서버를 살펴보세요.](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->