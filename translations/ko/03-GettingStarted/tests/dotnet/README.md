# .NET 샘플 로컬에서 테스트하기

이 레슨은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
공식 C# SDK 2.4.1을 사용합니다.

## 학습할 내용

이 선택적 중급 참고 자료를
[테스트 및 디버깅](../../08-testing/README.md).
설정 시간은 제외한 해당 레슨의 예상 소요 시간 45~90분에 포함됩니다.
샘플을 빌드하고, 서버 5개에서 로컬 검사를 한 번 실행한 다음,
실제 모델을 테스트한 결과와 도구 결과를 구분하게 됩니다.

## 사전 요건

다음을 완료하세요: [.NET 첫 번째 서버](../../01-first-server/solution/dotnet/README.md).
클라이언트, 도구 및 전송에 대한 복습이 필요하다면 다음을 참조하세요:
[핵심 개념](../../../01-CoreConcepts/README.md).
저장소 전체를 복제하고 PowerShell 7 및
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(런타임 10.0.15). 런타임만으로는 샘플을 빌드할 수 없습니다.

SDK가 `PATH`에 없다면, `DOTNET_HOST_PATH` 를 해당 `dotnet`
실행 파일로 설정하고 `DOTNET_ROOT` 를 설치 디렉터리로 설정하세요.

## 검사 작동 방식

하나의 *스모크 테스트* 는 몇 가지 필수 작업을 처음부터 끝까지 확인합니다. 이 테스트는
컴파일된 Debug 어셈블리 (DLL)를 시작하고 각 서버의 기능을 검색한 다음
도구를 호출합니다. 로컬 대체 구현이 모델 요청에 응답하므로 클라우드
자격 증명이 필요하지 않습니다.

## 빌드 및 실행

### 1단계: 샘플 빌드

저장소 루트에서 다음 PowerShell 블록을 실행합니다:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### 2단계: 스모크 테스트 실행

같은 터미널에서 다음을 실행합니다:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

실행이 성공하면 마지막 두 줄은 다음과 같습니다:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

PowerShell에서 SDK를 찾을 수 없다면 다음을 실행하고 `& $dotnet --list-sdks` 다음을 확인하세요:
`10.0.404`. DLL이 없다면 저장소 루트에서 1단계를 다시 실행하세요:
실행기는 `bin/Debug/net10.0`을 찾으며 Release 빌드는 찾지 않습니다.

## 테스트 범위

클라이언트는 `2026-07-28` 를 요청하며 이전 버전으로 대체하지 않습니다.
를 사용해 `server/discover` 각 서버가 지원하는 기능을 알아보고, `tools/list`
도구를 나열하며, `tools/call` 각 도구를 호출합니다. 테스트는 또한
결과 유형, 캐시 정보, 반복 가능한 순서 및 지원되지 않는
버전 오류 (`-32022`)를 확인합니다. HTTP 요청에는 자체 라우팅 정보가 포함되므로
레거시 초기화 핸드셰이크나 세션 헤더가 필요하지 않습니다.

산술 단위 테스트는 소수를 포함해 계산기를 직접 검사하고
0으로 나누는 경우도 확인합니다. 기본 클라이언트는 다음을 출력해야 합니다: `Result: Sum 4`.
모델 클라이언트에서는 대체 구현이 다음을 호출하도록 요청합니다: `add`; 대화형 승인이 없으면
클라이언트는 MCP 서버에 보내기 전에 호출을 거부합니다.

실행기는 실제 `02-client/client_example_csharp.cs`
를 임시 프로젝트에서 컴파일한 다음 실제 stdio 서버를 대상으로 실행합니다.

세 가지 계약 검사는 SDK 버전 변경으로 달라질 수 있는 동작을 고정합니다.
각 검사는 프로세스 내 서버와 클라이언트를 실행하고 전송된 JSON을 읽습니다:

- **프로토콜 고정.** 다음이 설정된 클라이언트는 `McpClientOptions.ProtocolVersion` 로 설정되어 있으면
  `2026-07-28` 각 요청의 `_meta`에 해당 버전을 전송합니다. 다음 서버를 대상으로 하면
  만 지원하는 `2025-11-25`클라이언트는 이전 버전인
  `initialize`.
- **으로 대체하지 않고 실패합니다..** Nullable 구조화 출력 `null` 도구 출력의
  스키마에서 필수로 지정된 멤버는 `null`로 작성되며, 스칼라 `null` 결과는
  허용됩니다. 이를 허용하지 않는 스키마는 `null` 이를 거부합니다.
- **주석이 달린 콘텐츠.** 콘텐츠 `annotations` (대상 및 우선순위) 와
  리소스 링크 `icons` 가 왕복 처리됩니다. 알 수 없는 대상 역할은 거부됩니다.

Nullable 및 주석 검사는 C# SDK 2.4.0에서 실패합니다. 해당 버전은
필수 `null` 멤버를 삭제하고 주석이 달린 콘텐츠에 대해 `-32603` 를 반환했습니다. 버전
2.4.1에서 두 문제가 모두 해결되었습니다.

이 서버들은 리소스나 프롬프트가 아닌 도구를 광고합니다. 테스트 모음은 다음을
확인하지 않습니다: 실제 클라우드 호출, Docker, 배포, 대화형 편집기 또는 네이티브
AOT 게시 (독립 실행형 실행 파일 빌드).
에는 자격 증명이나 유료 서비스가 필요하지 않습니다.

## Inspector CLI 검사

개별 결과를 직접 검사하려면 Node.js 26.14.0 LTS와
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
을 사용하세요. 이 선택적 단계는 SDK 테스트와 별개입니다.

다음을 전달하여 `--protocol-era modern` 이 레슨의 프로토콜을 테스트하세요. 다음을 실행합니다:
컴파일된 DLL을 사용하고 `dotnet run` 는 사용하지 마세요. 그래야 빌드 출력이
연결에 나타나지 않습니다. 레지스트리에 고정된 Inspector 버전이 없다면 이전 버전 대신 일치하는 소스 릴리스를 사용하세요.
버전이 일치하는 소스 릴리스를 사용하세요.

다음 안내를 따르세요: [Inspector 소스 빌드 가이드](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
의 버전 확인 단계까지 진행합니다. 해당 PowerShell 세션에서 `$inspector` 에는
빌드된 CLI 파일의 절대 경로가 저장됩니다. 이 저장소의 루트로 돌아와
첫 번째 서버의 도구를 나열하고 다음을 호출합니다: `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

목록에는 `add`이 포함되며, 호출은 텍스트를 반환합니다: `Sum 6`. HTTP의 경우 먼저
HTTP 샘플을 시작하고 실행 파일 및 DLL 인수를
`http://127.0.0.1:3001/mcp --transport http`로 바꾸세요. 도구 이름은 `add_numbers`;
이고 결과 텍스트는 `6`입니다. CLI의 JSON 출력에서 도구 데이터는 `result`.
이 명령은 대화형 Inspector UI를 검사하지 않습니다.

## 네이티브 종속성 검사

프로젝트와 프로젝트가 의존하는 패키지를 확인하려면 1단계와 동일한
PowerShell 세션을 사용하세요:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

스캐너의 종료 코드뿐 아니라 출력도 확인하세요. 명령이 성공하더라도
취약한 패키지가 보고될 수 있으며, 권고 소스를 사용할 수 없다고 해서
검사가 깨끗하다는 뜻은 아닙니다.

## 이해도 확인

모의 모델 호출이 도구를 실행하지 않는 이유는 무엇인가요? 테스트는
대화형 승인 없이 실행되므로 클라이언트가 제안된 호출을 거부합니다.

## 요약 및 다음 단계

로컬 검사는 실제 모델을 호출하지 않고 실제 클라이언트를 샘플에 연결합니다.
다음으로 돌아가 [테스트 및 디버깅](../../08-testing/README.md) 에서
자체 서버에 사용할 검사를 선택하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->