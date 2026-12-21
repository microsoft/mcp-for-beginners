# MCP Inspector로 디버깅하기

이 단원은 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 초급. **예상 소요 시간:** 30~45분(설정 시간 제외).
**선수 학습:** [첫 번째 서버](../01-first-server/README.md) 및
[Streamable HTTP](../06-http-streaming/README.md).

**학습 경로:** [이전: Streamable HTTP](../06-http-streaming/README.md) |
[다음: MCP 보안](../../02-Security/README.md).

> [!NOTE]
> 이 가이드의 네트워크 예제에서는 **Streamable HTTP** 전송 방식
> (`--transport http`) 과 서버의 `/mcp` 엔드포인트를 사용합니다. 이전 HTTP+SSE
> 전송 방식 (`/sse` 엔드포인트는 MCP 사양에서 더 이상 사용되지 않도록 지정되었습니다) MCP 사양에서 더 이상 사용되지 않도록 지정되었습니다 `2025-03-26`; 다음만 사용하세요
> `--transport sse` 아직 마이그레이션하지 않은 레거시 서버를 테스트할 때만 사용하세요.

MCP **Inspector** 는 전체 AI 호스트 애플리케이션 없이도 MCP 서버를 대화식으로 테스트하고 문제를 해결할 수 있는 필수 디버깅 도구입니다. "MCP용 Postman"이라고 생각하면 됩니다. 요청을 보내고 응답을 확인하며 서버의 동작을 이해할 수 있는 시각적 인터페이스를 제공합니다.

## 학습 내용

Inspector를 서버에 연결하고, 도구와 응답을 검사하며, 오류
세부 정보를 사용해 요청 문제를 해결합니다.

## MCP Inspector를 사용하는 이유

MCP 서버를 만들 때 다음과 같은 문제를 자주 마주하게 됩니다.

- **"서버가 실행 중이긴 한가?"** - Inspector에 연결 상태가 표시됩니다
- **"도구가 제대로 등록되었나?"** - Inspector에 사용 가능한 모든 도구가 표시됩니다
- **"응답 형식은 무엇인가?"** - Inspector에 전체 JSON 응답이 표시됩니다
- **"이 도구는 왜 작동하지 않나?"** - Inspector에 자세한 오류 메시지가 표시됩니다

## 선수 조건

- Node.js 26.14.0 LTS (명령줄 확인에 사용)
- npm (Node.js에 포함됨)
- 테스트할 MCP 서버 (참조 [모듈 3.1 - 첫 번째 서버](../01-first-server/README.md))

## 설치

Inspector 2.17.0은 다음의 영향을 받습니다 [상위 프로젝트의 보안 권고](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
대신 패치가 적용된 2.18.0 릴리스를 사용하세요.

이 명령을 실행하려면 npm 레지스트리에서 Inspector 2.18.0을 사용할 수 있어야 합니다.
레지스트리에서 해당 버전을 찾을 수 없다면
[소스 빌드 안내](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
를 사용해 CLI만 사용할 수 있는 대안을 선택하고, 이전 버전으로 대체하지 마세요.

### 옵션 1: npx로 실행 (빠른 테스트에 권장)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### 옵션 2: 전역 설치

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### 옵션 3: 프로젝트에 추가

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

다음에 추가 `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## 서버에 연결하기

프로토콜 시대 선택 <strong>최신</strong> 을 UI에서 선택합니다. CLI 명령에는 다음이 포함되어야 합니다
`--protocol-era modern`; 임시 대상으로 실행할 때 기본값은 레거시일 수 있습니다.
위의 소스 빌드 대안은 CLI용이며 웹 UI용이 아닙니다.

완전한 로컬 예제를 보려면 다음을 따라 하세요
[TypeScript 첫 번째 서버 가이드](../01-first-server/solution/typescript/README.md):
를 설치하고 빌드한 다음, Inspector CLI 명령을 사용해 `add`
도구를 나열합니다. 아래 명령은 서버 경로를 자리 표시자로 사용합니다. 해당 경로를
자신의 서버 경로로 바꾸세요.

### stdio 서버 (로컬 프로세스)

표준 입력과/출력으로 통신하는 서버의 경우:

Inspector는 최소한의 환경으로 서버를 시작하므로 셸 변수가
자동으로 전달되지 않습니다. 다음을 사용하세요 `-e` 민감하지 않은 값에만 사용하세요.
자격 증명이 필요한 서버에는 인수에 비밀 정보를 넣지 말고
환경에 적합한 안전한 자격 증명 방식을 사용하세요.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

명령 인수는 프로세스 목록과 셸 기록에 표시될 수 있습니다. 실제 자격 증명을
명령줄에 넣지 마세요.

### Streamable HTTP 서버 (네트워크)

HTTP 서비스로 실행 중인 서버의 경우:

1. 먼저 서버를 시작합니다:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Inspector를 실행하고 연결합니다:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Inspector 인터페이스 개요

다음 개념도는 Inspector 세션을 보여 줍니다. 현재 UI의
정확한 스크린샷은 아닙니다:

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 도구 테스트하기

### 사용 가능한 도구 나열

입력 스키마는 도구가 허용하는 매개변수를 설명합니다.

1. 다음을 클릭합니다 <strong>도구</strong> 탭
2. Inspector가 자동으로 호출합니다 `tools/list`
3. 등록된 모든 도구와 다음 정보를 확인할 수 있습니다:
   - 도구 이름
   - 설명
   - 입력 스키마 (매개변수)

### 도구 호출하기

1. 목록에서 도구를 선택합니다
2. 양식에 필요한 매개변수를 입력합니다
3. 다음을 클릭합니다 **도구 실행**
4. 결과 패널에서 응답을 확인합니다

**예: 계산기 도구 테스트**

이 결과는 설명을 위한 예시이며 정확한 텍스트는 서버에 따라 다릅니다.

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### 도구 오류 디버깅

도구가 실패하면 Inspector에 다음이 표시됩니다:

다음은 설명을 위한 프로토콜 오류입니다. 일부 도구 실패는 대신
도구 결과를 반환합니다. 여기에는 `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

일반적인 오류 코드:
| 코드 | 의미 |
|------|---------|
| -32700 | 구문 분석 오류 (잘못된 JSON) |
| -32600 | 잘못된 요청 |
| -32601 | 메서드를 찾을 수 없음 |
| -32602 | 잘못된 매개변수 |
| -32603 | 내부 오류 |

---

## 리소스 테스트

### 리소스 나열

URI는 리소스를 식별하고 MIME 형식은 리소스 콘텐츠의 종류를 설명합니다. 리소스가
반환하는 콘텐츠의 종류(예: `application/json`.

1. 다음을 클릭합니다 <strong>리소스</strong> 탭
2. Inspector가 호출합니다 `resources/list`
3. 다음 항목이 표시됩니다:
   - 리소스 URI
   - 이름 및 설명
   - MIME 형식

### 리소스 읽기

1. 리소스를 선택합니다
2. 다음을 클릭합니다 **리소스 읽기**
3. 반환된 콘텐츠를 확인합니다

**설명용 출력:** 서버의 리소스와 콘텐츠는 다를 수 있습니다.

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## 프롬프트 테스트

### 프롬프트 나열

1. 다음을 클릭합니다 <strong>프롬프트</strong> 탭
2. Inspector가 호출합니다 `prompts/list`
3. 사용 가능한 프롬프트 템플릿을 확인합니다

### 프롬프트 가져오기

1. 프롬프트를 선택합니다
2. 필요한 인수를 입력합니다
3. 다음을 클릭합니다 **프롬프트 가져오기**
4. 렌더링된 프롬프트 메시지를 확인합니다

---

## 메시지 로그 분석

메시지 로그에는 MCP 프로토콜 메시지가 표시됩니다. `2026-07-28` 에는 다음이 없습니다
`initialize` 핸드셰이크가 필요하지 않으며, 먼저 요청을 보낼 필요도 없습니다. 모든 서버는 반드시
구현해야 합니다 `server/discover`; 클라이언트는 이를 호출할 수도 있고, 일반
요청을 먼저 보낼 수도 있습니다. 각 요청에는 자체 버전과 기능이 포함되기 때문입니다
에 `_meta`.

아래 두 트랜스크립트는 **유효한 두 가지 순서의 예시이지**, 규칙이 아닙니다
Inspector나 다른 클라이언트가 반드시 따르는 규칙은 아닙니다. 가독성을 위해 필수
요청 메타데이터와 콘텐츠를 생략한 축약본입니다. 원시 요청은 완전한
[수동 HTTP 예제](../08-testing/README.md#manual-testing) 를 사용하세요.

**예 A: 이 클라이언트는 먼저 검색합니다.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**예 B: 이 클라이언트는 검색을 건너뜁니다.** `tools/list` 가 첫 번째 최신
요청이며 성공합니다:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

공유된 `first-request-without-discovery` 단계는
[3.17 와이어 트랜스크립트](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 에서 확인합니다
예 B를 실제 서버에서 확인합니다. 다음 명령으로 실행하세요
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### 확인할 사항

- **요청/응답 쌍**: 각 `→` 에는 일치하는 항목이 있어야 합니다 `←`
- **오류 메시지**: 다음을 확인하세요 `"error"` 응답에서
- <strong>타이밍</strong>: 시간 간격이 크면 성능 문제가 있을 수 있습니다
- **프로토콜 버전**: 각 요청의 `_meta` 는 서버의 다음 버전 중 하나를 선언합니다 `supportedVersions`; 지원되지 않는 버전이면 오류가 반환됩니다 `-32022`

---

## VS Code 통합

VS Code에서 직접 Inspector를 실행할 수 있습니다:

### launch.json 사용

빌드된 [TypeScript 첫 번째 서버 샘플](../01-first-server/solution/typescript/README.md)
을 VS Code 작업 영역으로 엽니다. 다음 구성에서는 샘플의
`build/index.js`을 사용합니다. 먼저 샘플을 빌드하세요.

먼저 새 무작위 `MCP_INSPECTOR_API_TOKEN` 값을 환경 변수로 설정합니다
VS Code를 시작하는 데 사용합니다. 예를 들어 Node.js를 사용할 수 있는 셸에서 실행합니다:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

해당 환경에서 VS Code를 시작하면 작업과 시작 구성이
동일한 값을 상속합니다. 토큰을 공유하지 마세요.

다음에 추가 `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### 작업 사용

다음에 추가 `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

작업과 브라우저는 환경에서 제공된 동일한 토큰을 사용합니다. 작업은
Inspector 자체 브라우저 창을 끄고 `endsPattern` 웹 서비스가 준비되었다는 메시지를 기다립니다. 토큰과 로컬 URL을 비공개로 유지하세요.
를 기다립니다. 토큰과 로컬 URL을 비공개로 유지하세요.

---

## 일반적인 디버깅 시나리오

### 시나리오 1: 서버가 연결되지 않음

**증상:** Inspector에 "연결 끊김"이 표시되거나 "연결 중..." 상태에서 멈춥니다

**확인 목록:**
1. ✅ 서버 명령이 올바른가요?
2. ✅ 모든 종속 항목이 설치되어 있나요?
3. ✅ 서버 경로가 절대 경로이거나 현재 디렉터리를 기준으로 한 상대 경로인가요?
4. ✅ 필요한 환경 변수가 설정되어 있나요?

**디버깅 단계:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### 시나리오 2: 도구가 표시되지 않음

**증상:** 도구 탭에 목록이 비어 있습니다

**가능한 원인:**
1. 서버 초기화 중 도구가 등록되지 않음
2. 서버가 시작 후 충돌함
3. `tools/list` 처리기가 빈 배열을 반환함

**디버깅 단계:**
1. 메시지 로그에서 다음 응답을 확인합니다 `tools/list` 응답
2. 도구 등록 코드에 로깅을 추가합니다
3. 다음이 있는지 확인합니다 `@mcp.tool()` 데코레이터가 존재하는지 확인합니다 (Python)

### 시나리오 3: 도구에서 오류 반환

**증상:** 도구 호출에서 오류 응답이 반환됩니다

**디버깅 방법:**
1. 오류 메시지를 주의 깊게 읽습니다
2. 매개변수 유형이 스키마와 일치하는지 확인합니다
3. try/catch를 추가하고 자세한 오류 메시지를 표시합니다
4. 서버 로그에서 스택 추적을 확인합니다

**개선된 오류 처리 예제:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### 시나리오 4: 리소스 콘텐츠가 비어 있음

**증상:** 리소스는 반환되지만 콘텐츠가 비어 있거나 null입니다

**확인 목록:**
1. ✅ 파일 경로 또는 URI가 올바름
2. ✅ 서버에 리소스를 읽을 권한이 있음
3. ✅ 리소스 콘텐츠가 올바르게 반환됨

---

## Inspector 고급 기능

### 사용자 지정 헤더 (HTTP 및 SSE)

이 명령은 자리 표시자 토큰을 사용합니다. 실제 자격 증명을
명령줄에 전달하지 마세요. 다른 프로세스나 셸 기록에 노출될 수 있습니다.

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Inspector 오류의 스택 추적

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (또는 `DEBUG`) 는 실패할 때 Inspector에서 전체 스택 추적을 출력합니다. 서버 동작을 확인하려면 stderr 출력을 살펴보세요. Inspector는 이를 웹 UI에 표시하며 기록 패널의 메시지도 확인할 수 있습니다.

### 세션 기록

Inspector는 나중에 분석할 수 있도록 메시지 로그를 내보낼 수 있습니다:
1. 다음을 클릭합니다 **로그 내보내기** 메시지 패널에서
2. JSON 파일을 저장합니다
3. 공유하기 전에 로그에서 자격 증명, 토큰, 개인 데이터 및 기타
   민감한 정보를 제거하세요.

---

## 모범 사례

1. **일찍, 자주 테스트하기** - 문제가 발생했을 때뿐 아니라 개발 중에도 Inspector를 사용하세요
2. **간단하게 시작하기** - 복잡한 도구 호출 전에 기본 연결부터 테스트하세요
3. **스키마 확인하기** - 많은 오류는 매개변수 유형 불일치에서 발생합니다
4. **오류 메시지 읽기** - MCP 오류는 대개 설명이 구체적입니다
5. **Inspector를 열어 두기** - 개발 중에 문제를 발견하는 데 도움이 됩니다

---

## 요약

Inspector를 사용하면 서버 기능을 검색하고 호출하며
응답을 조사할 수 있습니다. 이 단원의 예제에는 최신 프로토콜 모드를 사용하세요.

## 이해도 확인

1. 도구를 나열할 때 Inspector에는 무엇이 표시되나요?
2. 로컬 도구 호출이 성공하면 원격 배포가 안전하다는 것을 증명하나요?

도구 목록에는 서버에서 사용할 수 있는 도구가 나열됩니다. 호출이 성공하면 동작을 확인하는 데 도움이 되지만
원격 배포의 보안까지 입증하지는 않습니다.

## 다음 단계

계속해서 [MCP 보안](../../02-Security/README.md)을 학습하세요. 그런 다음
[간단한 인증](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md)및
[Microsoft Entra 보안](../../05-AdvancedTopics/mcp-security-entra/README.md).
을 다룹니다. 그 후 [테스트](../08-testing/README.md) 및
[배포](../09-deployment/README.md).

---

## 추가 자료

- [MCP Inspector GitHub 저장소](https://github.com/modelcontextprotocol/inspector)
- [MCP 사양 - 프로토콜 메시지](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0 사양](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->