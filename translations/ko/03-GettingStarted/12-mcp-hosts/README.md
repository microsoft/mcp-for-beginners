# 인기 MCP 호스트 클라이언트 설정하기

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 초급; 선택 사항. **예상 소요 시간:** 45~90분,
설정 시간 제외. **선행 조건:** [첫 번째 서버](../01-first-server/README.md).

**선택 경로:** 에서 시작해 [첫 번째 서버](../01-first-server/README.md);
그런 다음 [학습 경로](../README.md#your-learning-path).

> [!NOTE]
> 이 가이드의 HTTP 예제는 **Streamable HTTP** 전송을 사용하며, 다음 주소에서 제공됩니다:
> 서버의 `/mcp` 엔드포인트 (예: `http://localhost:8080/mcp`).
> 이전 HTTP+SSE 전송 (`/sse` 엔드포인트) 는 MCP 사양에서 더 이상 사용되지 않으며
> `2025-03-26`; 아직 마이그레이션하지 않은 레거시 서버에만 사용하세요.
> 이 `localhost` 예제는 로컬 환경 전용입니다. 원격 서버에는 HTTPS와
> 적절한 인증 및 권한 부여가 필요합니다.

이 가이드에서는 널리 사용되는 AI 호스트
애플리케이션에서 MCP 서버를 구성하고 사용하는 방법을 다룹니다. 호스트마다 고유한 구성 방식이 있으므로
서버의 프로토콜 개정판과 기능을 지원하는지 문서를 확인하세요.

## 학습 내용

호스트와 해당 MCP 클라이언트를 파악하고, 로컬 또는 HTTP 연결을 선택하며,
연결하기 전에 서버에 필요한 권한을 검토합니다.

## MCP 호스트란?

MCP <strong>호스트</strong> 는 연결하는 각 서버에 대해 MCP 클라이언트를 생성하는 AI 애플리케이션입니다.
호스트는 사용자가 이용하는 인터페이스이고, 클라이언트는
도구와 데이터를 제공하는 서버와 메시지를 주고받습니다.

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## 선행 조건

- 연결할 MCP 서버 (참고: [모듈 3.1 - 첫 번째 서버](../01-first-server/README.md))
- 시스템에 설치된 호스트 애플리케이션
- JSON 구성 파일에 대한 기본 지식

---

## 1. Claude Desktop

**Claude Desktop** 은 MCP를 기본 지원하는 Anthropic의 공식 데스크톱 애플리케이션입니다.

### Claude Desktop 설치

1. 다음에서 Claude Desktop을 다운로드하세요: [claude.ai/download](https://claude.ai/download)
2. Anthropic 계정으로 설치하고 로그인하세요

### Claude Desktop 구성

Claude Desktop은 MCP 서버를 정의하는 JSON 구성 파일을 사용합니다.
아래 경로와 서버 이름 예시는 자리 표시자입니다. 설치한 서버에 해당하는
명령으로 바꾸세요. 실행하기 전에 각 명령을 검토하세요.

**구성 파일 위치:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**구성 예시:**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### 구성 옵션

| 필드 | 설명 | 예시 |
|-------|-------------|---------|
| `command` | 실행할 실행 파일 | `"python"`, `"node"`, `"npx"` |
| `args` | 명령줄 인수 | `["-m", "my_server"]` |
| `env` | 환경 변수 | `{"API_KEY": "xxx"}` |
| `cwd` | 작업 디렉터리 | `"/path/to/server"` |

> **원격 서버:** `claude_desktop_config.json` 는 로컬 (stdio)
> 서버를 실행합니다. Claude Desktop을 원격 Streamable HTTP 서버에 연결하려면
> **설정 → 커넥터 → 사용자 지정 커넥터 추가** 를 열고 서버의
> `https://.../mcp` URL을 입력하세요. 자세한 내용은 [원격 MCP 서버에 연결](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### 을 참고하세요.

1. 구성 파일을 저장합니다
2. Claude Desktop을 완전히 재시작합니다 (종료한 다음 다시 엽니다)
3. 새 대화를 엽니다
4. 연결된 서버를 나타내는 🔌 아이콘을 확인합니다
5. Claude에게 도구 중 하나를 사용해 보라고 요청합니다

### Claude Desktop 문제 해결

**서버가 표시되지 않음:**
- JSON 검사기로 구성 파일 구문을 확인합니다
- 명령 경로가 올바른지 확인합니다
- Claude Desktop 로그를 확인합니다: 도움말 → 로그 보기

**시작할 때 서버가 비정상 종료됨:**
- 먼저 터미널에서 서버를 직접 테스트합니다
- 환경 변수가 올바르게 설정되었는지 확인합니다
- 모든 종속 항목이 설치되었는지 확인합니다

---

## 2. GitHub Copilot을 사용하는 VS Code

VS Code는 GitHub Copilot Chat 확장을 통해 MCP를 지원합니다.

### VS Code 선행 조건

1. VS Code 1.99 이상 설치
2. GitHub Copilot 확장 설치
3. GitHub Copilot Chat 확장 설치

### VS Code 구성

새 Copilot 세션의 경우 [VS Code 강의](../04-vscode/README.md)
를 따라 기본 Copilot 구성을 사용하세요. 아래 예시는 더 이상 사용되지 않는 Local harness의
이전 편집기 관리 형식을 사용합니다. 적격한 기존 항목은 Copilot으로 전달할 수 있습니다.
서로 다른 형식과 제한 사항은 [구성 참조](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
를 참고하세요.

**레거시 작업 영역 구성** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

다음을 사용하세요: `"type": "http"` Streamable HTTP 전송을 사용하는 서버에는 `"type": "sse"` 를, 레거시 HTTP+SSE 전송을 계속 사용하는 서버에만 사용하세요.

**레거시 사용자 구성:** 편집기 관리 사용자 항목은 동일한
`servers` 형식을 사용합니다. 예:

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

모든 옵션은 [VS Code에서 MCP 서버 사용](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) 을 참고하세요.

### VS Code에서 MCP 사용

1. 채팅 세션을 열고 **Copilot** 을 세션 대상으로 선택합니다.
2. 채팅 입력창에서 **도구 구성** 을 선택해 MCP 도구를 확인하고 활성화하거나 비활성화합니다
3. 자연어로 도구를 호출합니다: "계산기를 사용해 25 * 48을 계산해 줘"

### VS Code 문제 해결

**MCP 서버가 로드되지 않음:**
- 출력 패널 → "MCP"에서 오류 로그를 확인합니다
- 창 다시 로드: Ctrl+Shift+P → "Developer: Reload Window"
- 먼저 서버를 독립 실행할 수 있는지 확인합니다

---

## 3. Cursor

**Cursor** 는 MCP를 기본 지원하는 AI 중심 코드 편집기입니다.

### Cursor 설치

1. 다음에서 Cursor를 다운로드하세요: [cursor.com](https://cursor.com)
2. 설치하고 로그인합니다

### Cursor 구성

Cursor는 Claude Desktop과 유사한 구성 형식을 사용합니다.

**구성 파일 위치:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**구성 예시:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

항목은 `github` GitHub의 공식 원격 MCP 서버를 사용합니다: ([github/github-mcp-server](https://github.com/github/github-mcp-server)); 이전 `@modelcontextprotocol/server-github` npm 패키지는 보관 처리되어 유지 관리되지 않습니다. `${env:GITHUB_PAT}` 는 환경 변수에서 GitHub 개인 액세스 토큰을 읽으므로 토큰이 파일에 저장되지 않습니다.

### Cursor에서 MCP 사용

1. Cursor의 AI 채팅을 엽니다 (Ctrl+L / Cmd+L)
2. MCP 도구가 제안에 자동으로 표시됩니다
3. 연결된 서버를 사용해 작업을 수행하도록 AI에 요청합니다

---

## 4. Cline

**Cline** 은 VS Code 확장, JetBrains 플러그인, 명령줄 도구로 실행되는 오픈 소스 코딩 에이전트입니다. 세 가지 모두 동일한 MCP 지원을 공유합니다. 아래 섹션에서는 CLI를 사용합니다.

### Cline 설치

```bash
npm install -g cline
```

### Cline 구성

먼저 로그인하거나 모델 제공자를 구성하세요:

```bash
cline auth
```

대화형 마법사를 사용해 MCP 서버를 추가합니다. stdio 서버의 경우 `--` 뒤의 모든 내용이 명령과 인수이며, 원격 서버에는 전송 방식과 URL을 지정합니다:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

마법사를 사용하려면 대화형 터미널이 필요합니다 (TTY).

### Cline 사용

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

모든 옵션은 `cline --help` 및 [cline.bot](https://cline.bot) 을 참고하세요.

---

## 5. Windsurf

**Windsurf** 는 MCP를 지원하는 또 다른 AI 기반 코드 편집기입니다.

### Windsurf 구성

Windsurf는 이제 Devin Desktop의 일부이며 MCP 설정 방식이 변경되었습니다. MCP 서버는 `mcp_config.json` 파일에서 구성하며, 프로젝트별로는 (저장소에 커밋할 수 있고) 사용자별로도 구성할 수 있습니다. 파일 위치와 형식은 [MCP 문서](https://docs.windsurf.com/windsurf/cascade/mcp)에 설명되어 있습니다. stdio, Streamable HTTP, SSE 전송을 지원합니다.

---

## 전송 유형 비교

지원되는 전송 방식과 프로토콜
버전은 호스트의 최신 문서를 확인하세요. MCP는 두 가지 표준 전송 방식을 정의합니다:

- **stdio** (표준 입력/및 출력) 은 호스트를 호스트가 시작하는 로컬 프로세스에 연결합니다.
- **Streamable HTTP** 는 로컬 또는 원격 서버에 연결할 수 있습니다. 엔드포인트는 보통 (입니다.
  `/mcp`).

레거시 HTTP+SSE (`/sse`) 는 더 이상 사용되지 않습니다. 일부 호스트는 이전
서버를 위해 계속 지원하지만, 새 서버는 Streamable HTTP를 사용해야 합니다.

---

## 일반적인 문제 해결

### 서버가 시작되지 않음

1. **먼저 서버를 직접 테스트합니다:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **명령 경로를 확인합니다:**
   - 가능하면 절대 경로를 사용합니다
   - 실행 파일이 PATH에 있는지 확인합니다

3. **종속 항목을 확인합니다:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### 서버에 연결되지만 도구가 작동하지 않음

1. **서버 로그를 확인합니다** - 대부분의 호스트에는 로깅 옵션이 있습니다
2. **도구 등록을 확인합니다** - MCP Inspector로 테스트합니다
3. **권한을 확인합니다** - 일부 도구에는 파일/및 네트워크 액세스 권한이 필요합니다

### 환경 변수가 전달되지 않음

- 일부 호스트는 환경 변수를 필터링합니다
- 다음 `env` 구성 필드를 명시적으로 사용합니다
- 구성 파일에 민감한 데이터를 넣지 않습니다 (비밀 정보 관리 기능을 사용합니다)

---

## 보안 모범 사례

1. **API 키를 절대 커밋하지 마세요** 구성 파일에
2. **민감한 데이터에는 환경 변수를 사용하세요** 서버 권한을
3. **필요한 범위로만 제한하세요** 서버 코드를 검토하세요
4. **시스템에 대한 액세스 권한을 부여하기 전에** 허용 목록을 사용하세요
5. **파일 시스템 및 네트워크 액세스에** 대한 허용 목록을 사용하세요

## 이해도 확인

호스트에 서버를 추가하기 전에 검토해야 하는 이유는 무엇인가요? 서버 도구는
사용자 시스템에서 부여된 권한으로 파일이나 네트워크에 액세스할 수 있습니다.

## 요약

MCP 호스트는 클라이언트를 통해 각 서버에 연결합니다. 양쪽에서 모두 지원하는 전송 방식을 선택하고
연결하기 전에 서버 권한을 검토하세요.

---

## 다음 단계

다음으로 돌아가기: [학습 경로](../README.md#your-learning-path). 관련
자료는 [MCP Inspector](../13-mcp-inspector/README.md),
[첫 번째 서버](../01-first-server/README.md)또는
[고급 주제](../../05-AdvancedTopics/README.md).

---

## 추가 자료

- [Claude Desktop MCP 문서](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [VS Code에서 MCP 서버 사용](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP 사양 - 전송 방식](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Cursor MCP 문서](https://cursor.com/docs/context/mcp)
- [공식 MCP 서버 레지스트리](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->