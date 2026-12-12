# 독립형 MCP 클라이언트 예제

이 강의는 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 독립형 예제는 다음을 보완합니다 [클라이언트 튜토리얼](./README.md).
언어 하나를 선택해 클라이언트가 서버를 검색하고 도구를 호출하는 방법을 확인하세요.
예제마다 제공하는 작업은 서로 다릅니다.

## 학습 내용

전송 방식을 파악하고, 클라이언트를 시작한 다음, 도구 결과를 살펴봅니다.

## 사전 요구 사항

다음 강의를 완료하세요 [첫 번째 서버](../01-first-server/README.md) 및
[첫 번째 클라이언트](./README.md) 강의. 언어 런타임과 다음을 설치하세요
선택한 예제에 나열된 종속 항목. Java는 이미 실행 중인 서버에 연결합니다.
다른 예제는 표준 입력과 출력을 통해 서버를 시작합니다.
출력 (stdio).

## 사용 가능한 클라이언트

### 1. Java 클라이언트 (`client_example_java.java`)

- **전송 방식**: Streamable HTTP
- **대상 서버**: `http://127.0.0.1:8080/mcp`
- <strong>기능</strong>:
  - 최신 검색 기능 및 서버 기능
  - 도구 목록
  - 계산기 작업 (더하기, 빼기, 곱하기, 나누기, 도움말)
  - 도구 결과를 출력합니다

**실행 방법::**

이 파일은 다음을 선언합니다 `SDKClient` 그리고 공식 최신 Java SDK 2.2.0을 사용합니다.
Java 첫 번째 서버를 시작한 다음, 이 디렉터리에서 Java 25와 Maven 3.9.16을 사용해 이 독립 실행형 복사본을 컴파일합니다.
이 PowerShell 예제는 임시 출력 디렉터리를 사용하며 솔루션 소스 파일은 바꾸지 않습니다.
다음과 같이 실행합니다:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

작업을 마치면 해당 임시 디렉터리만 삭제하세요.
출력에는 사용 가능한 도구와 계산기 작업 및 도움말 도구의 결과가 포함됩니다.
도구.

### 2. C# 클라이언트 (`client_example_csharp.cs`)

- **전송 방식**: Stdio (표준 입력/출력)
- **대상 서버**: 컴파일된 .NET 첫 번째 서버. 다음 명령으로 시작합니다 `dotnet`
- <strong>기능</strong>:
  - stdio 전송을 통한 서버 자동 시작
  - 도구 목록
  - 다음 `add` 도구 (C# SDK는 메서드를 게시합니다 `Add` 로 `add`)
  - 텍스트 결과 추출 `CallToolResult`

**실행 방법::** .NET SDK 10.0.404를 사용하세요. 이 디렉터리에서 서버를 빌드한 다음, 예제 옆에 콘솔 프로젝트를 만듭니다:
그런 다음 예제 옆에 콘솔 프로젝트를 만듭니다:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

도구 목록과 `Add 5 + 3 = Sum 8` 가 출력에 표시됩니다.
새 `csharp-example` 디렉터리를 선택해 기존 파일을 덮어쓰지 않도록 하세요.

### 3. TypeScript 클라이언트 (`client_example_typescript.ts`)

- **전송 방식**: Stdio (표준 입력/출력)
- **대상 서버**: 다음에 있는 TypeScript 서버 `01-first-server/solution/typescript`
- <strong>기능</strong>:
  - 도구 목록 및 `add` 도구
  - 리소스 템플릿 목록 및 읽기 `greeting://World`
  - 프롬프트 목록 및 `review-code` 프롬프트
  - 프로세스가 종료되도록 연결을 닫습니다

**실행 방법::** Node.js 26.14.0을 사용하면 클라이언트가 다음을 사용해 서버를 시작합니다
`node build/index.js`, 따라서 first-server TypeScript 프로젝트에서 실행하세요.
다음 항목이 `src/client_example_typescript.ts` 복사하기 전에 존재하지 않는지 확인하세요:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

출력에는 `Add 5 + 3 = 8`, 인사말 리소스와 리뷰 프롬프트가 포함됩니다.
복사본은 first-server 프로젝트의 `src` 디렉터리에 남습니다.

### 4. Python 클라이언트 (`client_example_python.py`)

- **전송 방식**: Stdio (표준 입력/출력)  
- **대상 서버**: 다음에 있는 Python 서버 `01-first-server/solution/python`
- <strong>기능</strong>:
  - 비동기/작업을 위한 await 패턴
  - 도구 검색 및 `add` 및 `subtract` 도구
  - 리소스 템플릿 목록 및 읽기 `greeting://World`

**실행 방법::** 이 디렉터리에서 CPython 3.13.17과 가상 환경을 사용하세요
MCP Python SDK를 설치해야 합니다. 자세한 내용은 다음을 참조하세요
[Python 첫 번째 서버 안내서](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

출력에는 도구 목록, 더하기와 빼기의 결과, 인사말이 표시됩니다.
구조화된 결과의 정확한 표현 방식은 SDK에 따라 다릅니다.

## 구현 간 주요 차이점

| 언어 | 전송 방식 | 서버 시작 | 실행 방식 | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | 외부 | 동기식 | Java MCP SDK |
| C# | Stdio | 자동 | 비동기/await | .NET MCP SDK |
| TypeScript | Stdio | 자동 | 비동기/await | Node MCP SDK |
| Python | Stdio | 자동 | AsyncIO | Python MCP SDK |

## 이해도 확인

서버를 별도로 시작해야 하는 예제는 무엇인가요? Java 클라이언트입니다. stdio
클라이언트는 서버를 직접 시작합니다.

## 요약

이 클라이언트들은 HTTP 또는 stdio를 사용한 검색과 도구 호출을 보여줍니다.

## 다음 단계

다음으로 이동하세요 [LLM 클라이언트 강의](../03-llm-client/README.md).

## 문제 해결

### 일반적인 문제

1. **연결이 거부됨**: Java의 경우 서버와 엔드포인트를 확인하세요.
2. **모듈을 찾을 수 없음**: 사용 중인 언어에 필요한 MCP SDK를 설치하세요
3. **권한 거부됨**: stdio 전송을 위한 파일 권한을 확인하세요
4. **도구를 찾을 수 없음**: 서버가 예상한 도구를 구현했는지 확인하세요

### 디버깅 팁

1. **상세 로깅을 활성화하세요** MCP SDK에서
2. **서버 로그를 확인하세요** 오류 메시지를 확인하세요
3. **도구 이름과 시그니처가** 클라이언트와 서버에서 일치하는지 확인하세요
4. **MCP Inspector로 테스트하세요** 먼저 서버 기능이 올바른지 검증하세요

## 관련 문서

- [기본 클라이언트 튜토리얼](./README.md)
- [MCP 서버 예제](../01-first-server/README.md)
- [LLM 통합 MCP](../03-llm-client/README.md)
- [공식 MCP 문서](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->