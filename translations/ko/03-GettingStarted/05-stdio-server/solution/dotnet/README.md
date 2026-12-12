# MCP stdio 서버 - .NET 솔루션

이 레슨은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 공식 C## SDK 2.4.1을 대상으로 합니다.

## 개요

이 솔루션은 HTTP 리스너를 열지 않고 표준 입력과 출력을 통해 통신합니다. SDK는 탐색, 요청별 버전 및 기능 메타데이터, 그리고 `resultType` 필드를 구현합니다.

## 학습 내용

stdio 서버를 시작하고 네 가지 도구를 살펴봅니다.

## 필수 조건

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (런타임 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) Inspector 2.18.0용
- .NET 종속성 주입에 대한 기본적인 이해
- 다음 내용을 검토하세요. [stdio 레슨](../../README.md).

## 설정 안내

이 디렉터리에서 다음 명령을 실행하세요.

### 1단계: 종속성 복원

```bash
dotnet restore
```

### 2단계: 프로젝트 빌드

```bash
dotnet build
```

## 서버 실행

stdio 서버는 이전 HTTP 기반 서버와 다르게 실행됩니다. 웹 서버를 시작하는 대신 stdin/stdout을 통해 통신합니다:

```bash
dotnet run
```

<strong>중요</strong>: 서버가 멈춘 것처럼 보이지만 정상입니다! stdin에서 JSON-RPC 메시지를 기다리고 있습니다.
서버는 제공된 이름과 숫자를 stderr에 기록합니다. 민감하지 않은
예제를 사용하고 로그를 공유하기 전에 검토하세요.

## 서버 테스트

자동화된 검사를 위해서는 전체 저장소를 클론한 뒤 [.NET 테스트 안내](../../../tests/dotnet/README.md) 를 따르세요. 여기서는 프로토콜 버전을 고정하고 `2026-07-28` 탐색과 네 가지 도구를 모두 테스트합니다.

### 방법 1: MCP Inspector 사용 (권장)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

이 방법으로 다음을 수행할 수 있습니다.
1. 서버를 하위 프로세스로 실행
2. 테스트용 웹 인터페이스 열기
3. 모든 서버 도구를 대화형으로 테스트

### 방법 2: 명령줄에서 직접 테스트

대화형 UI를 열지 않고 도구를 나열합니다.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

npm 레지스트리에 고정된 Inspector 릴리스가 없다면,
[.NET 테스트 안내](../../../tests/dotnet/README.md) 에서 이를
소스에서 빌드하는 방법을 설명합니다. CLI의 레거시 `--protocol-era modern` 기본값을 피하려면
을 유지하세요.

### 사용 가능한 도구

서버는 다음 도구를 제공합니다.

- **add_numbers(a, b)**: 두 숫자를 더합니다
- **multiply_numbers(a, b)**: 두 숫자를 곱합니다
- **get_greeting(name)**: 개인화된 인사말을 생성합니다
- **get_server_info()**: 서버 정보를 가져옵니다

C## 메서드는 다음과 같이 호출되며 `AddNumbers`, `MultiplyNumbers`등이 있습니다. MCP C# SDK는 이를 snake_case로 공개하므로 도구를 호출할 때 이 이름을 사용하세요.

### Claude Desktop에서 테스트

이 서버를 Claude Desktop에서 사용하려면 다음 구성을 `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

먼저 빌드하고 컴파일된 DLL의 절대 경로를 사용하세요. Claude
Desktop은 이 폴더에서 서버를 시작하지 않기 때문입니다. 이렇게 하면 빌드 출력도
stdio 프로토콜 스트림에 섞이지 않습니다.

## 프로젝트 구조

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## 전송 방식 선택

이 콘솔 애플리케이션은 `Host.CreateApplicationBuilder()` 및 `WithStdioServerTransport()`를 사용합니다. 네트워크 서비스에는 별도의 [Streamable HTTP 샘플](../../../06-http-streaming/solution/dotnet/README.md)을 사용하세요. 이 샘플은 ASP.NET Core와 `app.MapMcp()`.

**레거시 관련 참고 사항:** HTTP+SSE는 더 이상 사용되지 않습니다. Streamable HTTP는 계속 지원되며, 사용이 중단된 HTTP+SSE 방식과 같은 전송 방식이 아닙니다.

## 개발 기능

- **종속성 주입**: 서비스 및 로깅에 대한 완전한 DI 지원
- **구조화된 로깅**: 를 사용해 stderr에 적절하게 로깅 `ILogger<T>`
- **도구 특성**: 를 사용한 깔끔한 도구 정의 `[McpServerTool]` 특성
- **비동기 지원**: 모든 도구에서 비동기 작업 지원
- **오류 처리**: 안정적인 오류 처리 및 로깅

## 개발 팁

- 로깅에는 `ILogger` 를 사용하세요. (stdout에 직접 쓰면 안 됩니다.)
- 테스트하기 전에 `dotnet build` 를 사용해 빌드하세요.
- 시각적 디버깅을 위해 Inspector로 테스트하세요.
- 모든 로그는 stderr로 출력됩니다. `Program.cs` 은 콘솔 로거에서 `LogToStandardErrorThreshold = LogLevel.Trace` 를 설정하며, 기본 대상은 stdout입니다.
- 서버는 정상적인 종료 신호를 처리합니다.

이 솔루션은 .NET과 현재 MCP 사양을 사용한 stdio 전송을 보여 줍니다.
을 따릅니다.

## 문제 해결

Inspector에서 서버를 시작할 수 없다면 `dotnet build` 이 완료되었는지 확인하고
위에 표시된 경로에 컴파일된 DLL이 있는지 확인하세요.

## 이해도 확인

서버 로그를 stderr로 보내야 하는 이유는 무엇인가요? stdout은 클라이언트로 전달되는 MCP 메시지에 사용됩니다.

## 요약

서버는 HTTP 포트를 열지 않고 stdio를 통해 도구 호출을 처리합니다.

## 다음 단계

이어서 [Streamable HTTP를 살펴보세요.](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->