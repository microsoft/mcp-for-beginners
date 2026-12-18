# 인기 MCP 호스트 클라이언트 설정

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 초급; 선택 사항. **예상 소요 시간:** 45~90분, 제외
설정 시간. **선수 조건:** [첫 번째 서버](../01-first-server/README.md).

**선택 경로:** 다음에서 [첫 번째 서버](../01-first-server/README.md);
그런 다음 돌아가기 [학습 경로](../README.md#your-learning-path).

> [!NOTE]
> 이 가이드의 HTTP 예제는 **Streamable HTTP** 전송 방식을 사용하며, 다음 주소에서 제공됩니다
> 서버의 `/mcp` 엔드포인트 (예를 들어 `http://localhost:8080/mcp`).
> 이전 HTTP+SSE 전송 방식의 (`/sse` 엔드포인트) 는 MCP 사양에서 더 이상 사용되지 않으므로
> `2025-03-26`아직 마이그레이션하지 않은 레거시 서버에서만 사용하세요.
> 예제는 `localhost` 로컬에서만 사용됩니다. 원격 서버에는 HTTPS와
> 적절한 인증 및 권한 부여가 필요합니다.

이 가이드에서는 널리 사용되는 AI 호스트
애플리케이션에서 MCP 서버를 구성하고 사용하는 방법을 다룹니다. 각 호스트에는 고유한 구성 방식이 있습니다. 해당 호스트의
문서에서 서버 프로토콜 개정판과 기능을 지원하는지 확인하세요.

## 학습 내용

호스트와 해당 MCP 클라이언트를 파악하고, 로컬 또는 HTTP 연결을 선택하고,
연결 전에 서버에 필요한 권한을 검토합니다.

## MCP 호스트란?

MCP <strong>호스트</strong> 는 연결하는 각 서버마다 MCP 클라이언트를 생성하는 AI 애플리케이션입니다.
호스트는 사용자가 사용하는 인터페이스이며, 클라이언트는
서버와 메시지를 주고받습니다. 서버는 도구와 데이터를 제공합니다.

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

## 선수 조건

- 연결할 MCP 서버 (참조 [모듈 3.1 - 첫 번째 서버](../01-first-server/README.md))
- 시스템에 호스트 애플리케이션 설치
- JSON 구성 파일에 대한 기본적인 이해

---

## 1. Claude Desktop

**Claude Desktop** 은 MCP를 기본 지원하는 Anthropic의 공식 데스크톱 애플리케이션입니다.

### Claude Desktop 설치

1. 다음에서 Claude Desktop을 다운로드합니다 [claude.ai/다운로드](https://claude.ai/download)
2. Anthropic 계정으로 설치하고 로그인합니다

### Claude Desktop 구성

Claude Desktop은 MCP 서버를 정의하는 JSON 구성 파일을 사용합니다.
아래의 경로와 서버 이름 예제는 자리 표시자입니다. 설치한 서버의
명령으로 바꾸세요. 각 명령은 실행하기 전에 검토하세요.

**구성 파일 위치:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**구성 예제:**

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

| 필드 | 설명 | 예제 |
|-------|-------------|---------|
| `command` | 실행할 실행 파일 | `"python"`, `"node"`, `"npx"` |
| `args` | 명령줄 인수 | `["-m", "my_server"]` |
| `env` | 환경 변수 | `{"API_KEY": "xxx"}` |
| `cwd` | 작업 디렉터리 | `"/path/to/server"` |

> **원격 서버:** `claude_desktop_config.json` 는 로컬 (stdio)
> 서버를 실행합니다. Claude Desktop을 원격 Streamable HTTP 서버에 연결하려면
> **설정 → 커넥터 → 사용자 지정 커넥터 추가** 를 열고 서버의
> `https://.../mcp` URL을 입력하세요. 자세한 내용은 [원격 MCP 서버에 연결](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### 설정 테스트

1. 구성 파일을 저장합니다
2. Claude Desktop을 완전히 다시 시작합니다 (종료한 다음 다시 엽니다)
3. 새 대화를 엽니다
4. 연결된 서버를 나타내는 🔌 아이콘이 있는지 확인합니다
5. Claude에게 도구 중 하나를 사용해 보라고 요청합니다

### Claude Desktop 문제 해결

**서버가 표시되지 않음:**
- JSON 유효성 검사기로 구성 파일 구문을 확인합니다
- 명령 경로가 올바른지 확인합니다
- Claude Desktop 로그를 확인합니다: 도움말 → 로그 표시

**서버가 시작할 때 충돌함:**
- 먼저 터미널에서 서버를 직접 테스트합니다
- 환경 변수가 올바르게 설정되었는지 확인합니다
- 모든 종속성이 설치되었는지 확인합니다

---

## 2. GitHub Copilot을 사용하는 VS Code

VS Code는 GitHub Copilot Chat 확장을 통해 MCP를 지원합니다.

### VS Code 선수 조건

1. VS Code 1.99 이상 설치
2. GitHub Copilot 확장 설치
3. GitHub Copilot Chat 확장 설치

### VS Code 구성

새 Copilot 세션을 시작하려면 다음을 따르세요 [VS Code 강의](../04-vscode/README.md)
와 네이티브 Copilot 구성을 사용하세요. 아래 예제는 더 이상 사용되지 않는 Local 하네스용
이전 편집기 관리 형식을 사용합니다. 사용 자격이 있는 기존
항목은 Copilot으로 전달할 수 있습니다. 자세한 내용은 [구성 참조](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
에서 형식과 제한 사항을 확인하세요.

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

다음은 `"type": "http"` 을 Streamable HTTP 전송 방식으로 사용하는 서버에 사용하고, `"type": "sse"` 은 레거시 HTTP+SSE 전송 방식을 여전히 사용하는 서버에만 사용하세요.

**레거시 사용자 구성:** 편집기 관리 사용자 항목은 동일한
`servers` 형식을 사용합니다. 예를 들면 다음과 같습니다:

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

참조 [VS Code에서 MCP 서버 사용](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) 에서 모든 옵션을 확인하세요.

### VS Code에서 MCP 사용

1. 채팅 세션을 열고 **Copilot** 을 세션 대상으로 선택합니다.
2. 선택 **도구 구성** 을 채팅 입력란에서 선택하면 MCP 도구를 확인하고 활성화하거나 비활성화할 수 있습니다
3. 자연어로 도구를 호출합니다. "계산기를 사용해 25 * 에 48을 곱해"

### VS Code 문제 해결

**MCP 서버가 로드되지 않음:**
- 출력 패널 → "MCP"에서 오류 로그를 확인합니다
- 창을 다시 로드합니다: Ctrl+Shift+P → "개발자: 창 다시 로드"
- 먼저 서버가 독립적으로 실행되는지 확인합니다

---

## 3. Cursor

**Cursor** 는 MCP를 기본 지원하는 AI 중심 코드 편집기입니다.

### Cursor 설치

1. 다음에서 Cursor를 다운로드합니다 [cursor.com](https://cursor.com)
2. 설치하고 로그인합니다

### Cursor 구성

Cursor는 Claude Desktop과 유사한 구성 형식을 사용합니다.

**구성 파일 위치:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**구성 예제:**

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

항목은 `github` GitHub의 공식 원격 MCP 서버를 사용합니다 ([github/github-mcp-server](https://github.com/github/github-mcp-server)); 이전 `@modelcontextprotocol/server-github` npm 패키지는 보관 처리되었으며 유지 관리되지 않습니다. `${env:GITHUB_PAT}` 는 환경 변수에서 GitHub 개인용 액세스 토큰을 읽으므로 토큰이 파일에 저장되지 않습니다.

### Cursor에서 MCP 사용

1. Cursor의 AI 채팅을 엽니다 (Ctrl+L / Cmd+L)
2. MCP 도구가 제안에 자동으로 표시됩니다
3. AI에게 연결된 서버를 사용해 작업을 수행하도록 요청합니다

---

## 4. Cline

**Cline** 은 VS Code 확장, JetBrains 플러그인, 명령줄 도구로 실행되는 오픈 소스 코딩 에이전트입니다. 이들 모두 동일한 MCP 지원을 공유합니다. 아래 섹션에서는 CLI를 사용합니다.

### Cline 설치

```bash
npm install -g cline
```

### Cline 구성

먼저 로그인하거나 모델 제공자를 구성합니다:

```bash
cline auth
```

대화형 마법사를 사용해 MCP 서버를 추가합니다. stdio 서버의 경우 `--` 뒤의 모든 내용이 명령과 인수입니다. 원격 서버에는 전송 방식과 URL을 지정합니다:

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

참조 `cline --help` 및 [cline.bot](https://cline.bot) 에서 모든 옵션을 확인하세요.

---

## 5. Windsurf

**Windsurf** 는 MCP를 지원하는 또 다른 AI 기반 코드 편집기입니다.

### Windsurf 구성

Windsurf는 이제 Devin Desktop의 일부이며 MCP 설정 방식이 변경되었습니다. MCP 서버는 `mcp_config.json` 파일에서 구성하며, 프로젝트용으로 (저장소에 포함하거나) 사용자용으로 구성할 수 있습니다. 파일 위치와 형식은 [MCP 문서](https://docs.windsurf.com/windsurf/cascade/mcp)에 설명되어 있습니다. stdio, Streamable HTTP, SSE 전송 방식을 지원합니다.

---

## 전송 유형 비교

지원되는 전송 방식과 프로토콜
버전은 호스트의 최신 문서를 확인하세요. MCP는 두 가지 표준 전송 방식을 정의합니다:

- **stdio** (표준 입력/및 출력) 은 호스트와 호스트가 시작하는 로컬 프로세스를 연결합니다.
- **Streamable HTTP** 는 로컬 또는 원격 서버에 연결할 수 있습니다 (엔드포인트는 일반적으로
  `/mcp`).

레거시 HTTP+SSE (`/sse`) 는 더 이상 사용되지 않습니다. 일부 호스트는 이전
서버를 위해 여전히 이를 허용하지만, 새 서버는 Streamable HTTP를 사용해야 합니다.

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

3. **종속성을 확인합니다:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### 서버는 연결되지만 도구가 작동하지 않음

1. **서버 로그를 확인합니다** - 대부분의 호스트에는 로깅 옵션이 있습니다
2. **도구 등록을 확인합니다** - MCP Inspector를 사용해 테스트합니다
3. **권한을 확인합니다** - 일부 도구에는 파일/및 네트워크 액세스가 필요합니다

### 환경 변수가 전달되지 않음

- 일부 호스트는 환경 변수를 필터링합니다
- 사용 `env` 구성 필드를 명시적으로 지정합니다
- 구성 파일에 민감한 데이터를 저장하지 않습니다 (비밀 정보 관리 기능을 사용합니다)

---

## 보안 모범 사례

1. **API 키를 절대 커밋하지 마세요** 구성 파일에
2. **환경 변수를 사용하세요** 민감한 데이터에
3. **서버 권한을 제한하세요** 필요한 항목으로만
4. **서버 코드를 검토하세요** 시스템 액세스 권한을 부여하기 전에
5. **허용 목록을 사용하세요** 파일 시스템 및 네트워크 액세스에

## 이해도 확인

호스트에 서버를 추가하기 전에 검토해야 하는 이유는 무엇인가요? 서버의 도구는
컴퓨터에서 부여된 권한을 사용해 파일이나 네트워크에 액세스할 수 있습니다.

## 요약

MCP 호스트는 클라이언트를 통해 각 서버에 연결합니다. 양쪽에서 모두 지원하는 전송 방식을 선택하고
연결하기 전에 서버의 권한을 검토하세요.

---

## 다음 단계

돌아가기 [학습 경로](../README.md#your-learning-path). 관련
자료는 다음을 참조하세요 [MCP Inspector](../13-mcp-inspector/README.md),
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