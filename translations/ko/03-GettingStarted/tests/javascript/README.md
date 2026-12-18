# JavaScript 및 TypeScript 프로토콜 검사

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 학습할 내용

이 선택적 중급 참고 자료를 다음과 함께 사용하세요
[테스트 및 디버깅](../../08-testing/README.md).
설정 시간은 제외되며, 이 강의의 예상 소요 시간인 45~90분에 포함됩니다.
샘플 테스트를 실행한 다음 서버가 올바르게 응답하는지 확인합니다
실제 MCP 클라이언트에 연결해서 확인합니다.

## 사전 요구 사항

다음을 완료하세요 [TypeScript 첫 번째 서버](../../01-first-server/solution/typescript/README.md).
도구, 리소스, 프롬프트를 복습하려면 다음을 참조하세요
[핵심 개념](../../../01-CoreConcepts/README.md).
Node.js 26.14.0 LTS와 npm을 사용하세요. 아래 명령은 Bash를 사용합니다 (Windows의
Git Bash) 저장소 루트에서 실행합니다. 다음을 읽으세요 [모듈 02](../../../02-Security/README.md)
인증 샘플을 다루기 전에 확인하세요. 이 테스트에는 실제 자격 증명이 필요하지 않습니다.

## 검사 작동 방식

각 샘플에는 자체 종속성이 있습니다. 공용 실행기는 SDK 2.4.0을 가져옵니다
다른 사본을 설치하는 대신 first-server 샘플에서 가져옵니다. Node
어댑터는 2.1.2이며, MCP Apps 확장을 사용하는 샘플은 2.0.4로 고정되어 있습니다.

## 1단계: 설치 및 빌드

빌드하기 전에 각 잠금 파일에 지정된 정확한 패키지를 설치하세요. 상위
[MCP Apps](../../15-mcp-apps/README.md) 런처도 빌드하므로 `my-app` 이 역시 두 패키지 모두
먼저 필요합니다. Bash에서 다음 블록을 실행하세요:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## 2단계: 개별 샘플 테스트

저장소 루트에서 각 샘플 자체의 테스트를 실행하세요:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## 3단계: 서버 통합 테스트

저장소 루트에서 공용 프로토콜 테스트 모음을 한 번 실행하세요:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Node의 최종 테스트 요약에서 실패가 0건인지 확인하세요. 실행기가
SDK 패키지가 없다고 보고하거나 `build/index.js`어떤 샘플이 오류에 표시되는지 확인하세요.
3단계를 다시 실행하기 전에 1단계의 두 반복 작업을 모두 마치세요.

실행기는 표준 입력과 출력을 사용하는 서버 9개를 시작합니다 (stdio),
개의 HTTP 대상과 MCP Apps용 테스트 호스트도 시작합니다. 클라이언트는 다음을 사용합니다
`2026-07-28` 이전 버전으로 대체하지 않고 해당 버전을 사용합니다. 클라이언트는 기능을 검색하고
도구를 나열하고 호출하며, 사용 가능한 경우 리소스, 템플릿, 프롬프트를 읽습니다
지원 여부를 확인합니다. 그 밖의 검사에서는 메시지를 직접 살펴봅니다. 예를 들어
지원되지 않는 버전은 다음을 반환하고 `-32022` 누락된 리소스는 다음을 반환합니다 `-32602`.

동일한 테스트 모음은 실제 독립 실행형
`02-client/client_example_typescript.ts`도 변환 및 실행하고, 빌드된 기본
클라이언트도 실행합니다.

HTTP 검사는 라우팅 헤더, 로컬 Host 및 Origin 검사,
인증 실패와 다음 항목의 토큰 검사도 다룹니다
[간단한 인증](../../11-simple-auth/README.md):
범위, 사용자, 발급자, 대상, 만료 시간. 또한
프로토콜 세션 헤더가 없는지 확인하고 독립 실행형
GET 스트림이 없는지 검증합니다.
JWT 연습은 연결 상태가 아닌, 명시적으로 지정한 파일 이름을 사용합니다.
독립 실행형 JWT 실습은 토큰 서명 연습이며 MCP 서버가 아닙니다.

모델 클라이언트 테스트는 실제 MCP 서버를 실행하면서 제공자를 시뮬레이션합니다.
클라우드 자격 증명, 배포 또는 요금이 부과되는 서비스를 사용할 필요가 없습니다.
브라우저 렌더링, 실제 제공자 호출, 외부 편집기 통합 및
컨테이너/클라우드 배포는 별도로 검증해야 합니다.

## Inspector

Inspector 2.18.0을 다음과 함께 사용하세요 `--protocol-era modern`레지스트리에서 이 버전에 대해 404를 반환하면
다음을 빌드하세요
[공식 릴리스](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
더 오래된 패키지로 대체하지 마세요. SDK 테스트는 Inspector 실행이 아닙니다.

Inspector는 표시되는 출력을 단순화합니다. 공용 테스트에서는
원본 프로토콜 메시지의 필드도 확인합니다.

## 이해도 확인

모델 클라이언트 테스트를 통과하면 실제 제공자가 구성되었다는 뜻인가요?
아닙니다. 모델 응답은 시뮬레이션되며, 클라이언트는 실제 로컬 MCP 서버를
호출합니다.

## 요약 및 다음 단계

집중 테스트는 개별 샘플을 확인합니다. 공용 테스트 모음은 클라이언트와 서버가 주고받는
메시지를 확인합니다. 다음으로 돌아가세요
[테스트 및 디버깅](../../08-testing/README.md) 직접 테스트를 계획하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->