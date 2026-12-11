# 로컬에서 .NET 샘플 테스트하기

이 강의는 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
공식 C# SDK 2.4.1을 사용합니다.

## 학습할 내용

이 선택형 중급 참고 자료를
[테스트 및 디버깅](../../08-testing/README.md).
이는 설정 시간을 제외한 해당 강의의 45~90분 예상 시간에 포함됩니다.
샘플을 빌드하고, 다섯 서버를 대상으로 로컬 검사를 한 번 실행한 뒤, 라이브 모델의 테스트와
도구 결과를 구별하는 방법을 알아봅니다.

## 사전 요구 사항

다음 과정을 완료하세요: [.NET 첫 번째 서버](../../01-first-server/solution/dotnet/README.md).
클라이언트, 도구 및 전송에 대한 복습은
[핵심 개념](../../../01-CoreConcepts/README.md).
저장소 전체를 복제하고 PowerShell 7과
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(런타임 10.0.15)을 사용하세요. 런타임만으로는 샘플을 빌드할 수 없습니다.

SDK가 `PATH`에 없으면 `DOTNET_HOST_PATH` 해당 `dotnet`
실행 파일로 설정하고 `DOTNET_ROOT` 설치 디렉터리로 설정하세요.

## 검사 작동 방식

간단한 *스모크 테스트* 몇 가지 필수 작업을 처음부터 끝까지 확인합니다. 이 테스트는
컴파일된 Debug 어셈블리 (DLL)을 시작하고, 각 서버의 기능을 검색한 다음
해당 도구를 호출합니다. 로컬 대체 모델이 모델 요청에 응답하므로 클라우드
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

성공적으로 실행되면 마지막 두 줄은 다음과 같습니다:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

PowerShell에서 SDK를 찾지 못하면 다음을 실행하고 `& $dotnet --list-sdks` 을 찾아보세요
`10.0.404`. DLL이 누락된 경우 저장소 루트에서 1단계를 다시 실행하세요:
실행기는 `bin/Debug/net10.0`를 찾으며, Release 빌드는 찾지 않습니다.

## 테스트 범위

클라이언트는 `2026-07-28` 이전 버전으로 대체하지 않고 요청합니다.
클라이언트는 `server/discover` 를 사용해 각 서버가 지원하는 항목을 확인하고, `tools/list`
를 사용해 도구를 나열하며, `tools/call` 를 사용해 각 도구를 호출합니다. 테스트는 또한
결과 유형, 캐시 정보, 반복 가능한 정렬 순서 및 지원되지 않는
버전 오류를 확인합니다 (`-32022`). HTTP 요청에는 자체 라우팅 정보가 포함되므로,
레거시 초기화 핸드셰이크나 세션 헤더가 필요하지 않습니다.

산술 단위 테스트는 소수와 0으로 나누기를 포함해 계산기를 직접 확인합니다. 기본 클라이언트는
을 출력해야 합니다. `Result: Sum 4`모델 클라이언트에서 대체 모델은
호출을 요청합니다. 대화형 승인이 없으면 `add`클라이언트가 MCP 서버로 전송하기 전에 해당 호출을 거부합니다.
실행기는 실제

를 임시 프로젝트에서 컴파일하고 실제 stdio 서버를 대상으로 실행합니다. `02-client/client_example_csharp.cs`
세 가지 계약 검사는 SDK 버전 업그레이드로 바뀔 수 있는 동작을 고정합니다.

각 검사는 프로세스 내 서버와 클라이언트를 실행하고 전송 중인 JSON을 읽습니다:
프로토콜 고정

- **클라이언트에서.** 로 설정하면 `McpClientOptions.ProtocolVersion` 각 요청의
  `2026-07-28` 에 해당 버전을 전송합니다. `_meta`만 지원하는 서버에서는
  로 대체하지 않고 실패합니다 `2025-11-25`Nullable 구조화 출력
  `initialize`.
- **도구의 출력.** 멤버가 `null` 로 기록되며, 스칼라
  결과는 `null`로 허용됩니다. `null` 를 허용하지 않는 스키마는
  해당 결과를 거부합니다. `null` 주석이 포함된 콘텐츠
- **콘텐츠의.** audience 및 priority `annotations` (와) resource-link
  가 왕복 변환됩니다. 알 수 없는 audience 역할은 거부됩니다. `icons` nullable 및 주석 검사는 C

SDK 2.4.0에서 실패하며, 이 버전은# 필수
멤버를 삭제하고 주석이 포함된 콘텐츠에 대해 `null` 을 반환했습니다. 버전 `-32603` 2.4.1에서 두 문제를 해결했습니다.
이 서버들은 도구를 광고하지만 리소스나 프롬프트는 광고하지 않습니다. 테스트 모음은

라이브 클라우드 호출, Docker, 배포, 대화형 편집기 또는 네이티브
사전 컴파일 게시를
독립 실행형 실행 파일 빌드 (확인하지 않습니다. 자격 증명이나 요금이 발생하는 서비스는 필요하지 않습니다.).
Inspector CLI 검사

## 개별 결과를 직접 검사하려면 Node.js 26.14.0 LTS와

Inspector 2.18.0
[을 사용하세요. 이 선택 단계는 SDK 테스트와 별개입니다.](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
전달하세요

이 강의의 프로토콜을 테스트하려면. 다음을 실행하세요 `--protocol-era modern` 컴파일된 DLL을 실행하고
는 실행하지 마세요 `dotnet run` 그래야 빌드 출력이 연결에 나타나지 않습니다. 레지스트리에 고정된 Inspector 버전이 없다면
이전 버전 대신 일치하는 소스 릴리스를 사용하세요.
를 따라

Inspector 소스 빌드 가이드 [버전 확인까지 진행합니다. 해당 PowerShell 세션에서](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
에는 `$inspector` 빌드된 CLI 파일의 절대 경로가 저장됩니다. 이 저장소의 루트로 돌아가
첫 번째 서버의 도구를 나열하고 다음을 호출합니다
목록에는 `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

이 포함되고, 호출은 텍스트를 반환합니다 `add`. HTTP의 경우 먼저 `Sum 6`HTTP 샘플을 시작하고 실행 파일 및 DLL 인수를
로 바꾸세요. 도구 이름은
`http://127.0.0.1:3001/mcp --transport http`이며 결과 텍스트는 `add_numbers`;
입니다. CLI의 JSON 출력은 도구 데이터를 `6`로 감쌉니다. 이 명령은 대화형 Inspector UI를 확인하지 않습니다. `result`.
네이티브 종속성 검사

## 프로젝트와 해당 프로젝트가 의존하는 패키지를 확인하려면 1단계와 동일한

PowerShell 세션을 사용합니다:
스캐너 출력과 종료 코드도 읽으세요. 명령이 성공해도

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

취약한 패키지가 보고될 수 있으며, 권고 데이터 원본을 사용할 수 없다는 것은
검사가 깨끗하다는 뜻이 아닙니다.
이해도 확인

## 모의 모델 호출은 왜 도구를 실행하지 않을까요? 이 테스트는

대화형 승인 없이 실행되므로 클라이언트가 제안된 호출을 거부합니다.
요약 및 다음 단계

## 로컬 검사는 라이브 모델을 호출하지 않고 실제 클라이언트를 샘플에 연결합니다. 다음으로

테스트 및 디버깅
으로 돌아가 [자체 서버에 사용할 검사를 선택하세요.](../../08-testing/README.md) 실행할
것을

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->