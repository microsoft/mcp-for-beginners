# 로컬 bearer 인증

이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

bearer 자격 증명으로 보호되는 로컬 서버를 실행합니다.

## 학습 내용

요청에 학습용 토큰을 보내고 잘못된 토큰이 거부되는 것을 확인합니다.

## 사전 준비

Node.js 26.14.0 LTS를 사용하세요. 이 토큰은 로컬 학습용 자격 증명이며 OAuth
인증 서버나 프로덕션 인증 설계가 아닙니다. 원격 배포에는
HTTPS와 사양의 인증 흐름이 필요합니다.
먼저 [인증 강의](../../../README.md) 를 살펴보세요.

## 설정 및 실행

이 디렉터리에서 종속성을 설치하고 샘플을 빌드하세요:

```sh
npm ci
npm run build
```

PowerShell에서 무작위 학습용 토큰을 생성하고 서버를 시작하세요:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

표시된 토큰을 안전하게 복사하세요. 커밋하거나 터미널 출력을 공유하지 마세요.
이 디렉터리의 두 번째 PowerShell 터미널에서 다음 명령으로
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` 를 설정한 뒤 실행하세요
`npm run client`.
고정된 클라이언트는 서버를 검색하고 호출합니다 `get-current-time`.
출력에는 해당 도구와 현재 UTC 시간이 표시됩니다. 시간은 달라질 수 있습니다.
서버는 다음 주소에만 바인딩하고 `127.0.0.1:8000`Host와 Origin을 확인하며
모든 요청에서 bearer 자격 증명을 검증합니다. MCP 세션은 생성하지 않습니다.

확인하려면 클라이언트의 환경 변수 값을 다음과 같이 변경하세요 `401 Unauthorized`. 누락된
자격 증명과 `Bearer` 접두사가 없는 자격 증명도 거부됩니다.

## 개념

bearer 자격 증명은 이를 제시하는 누구에게나 접근 권한을 부여합니다. 안전하게 보관하세요.
이 샘플은 로컬 토큰을 비교합니다. OAuth 토큰을 발급하거나 검증하지는 않습니다.

## 문제 해결

클라이언트가 연결되지 않으면 서버가 계속 실행 중인지, 두
터미널에서 같은 토큰을 사용하는지, 포트 8000을 다른 프로세스가 사용 중이지 않은지 확인하세요.

## 이해도 확인

학습용 토큰은 프로덕션 OAuth 구현인가요? 아닙니다. 이 예제는
로컬 bearer 자격 증명을 사용하며 인증 서버를 구현하지 않습니다.

## 요약

클라이언트는 각 요청에 로컬 학습용 토큰을 포함해 서버로 보냅니다.

## 다음 단계

계속해서 [인증 솔루션](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->