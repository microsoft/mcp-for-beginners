# C# HTTP를 통한 계산기

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 및 공식 C# SDK 2.4.1을 대상으로 합니다.

다음 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(런타임 10.0.15) 과 전체 저장소 복제본을 사용하세요. SDK는 소프트웨어를 빌드하는 도구와
라이브러리의 집합입니다. 자동화된 테스트는
Module 03과 도우미를 공유하므로 이 디렉터리만 복사해서는 충분하지 않습니다.

이는 [실용적인 구현 강의](../../README.md),
중 하나이며, 설정과 다운로드를 제외하고 60~120분이 걸립니다. 먼저
[첫 번째 서버](../../../03-GettingStarted/01-first-server/README.md) 강의
를 완료하고 .NET 프로젝트를 실행하는 방법을 익히세요.
HTTP를 통한 계산기를 실행하고, 도구를 호출하며, 원격 액세스에
필요한 추가 제어 기능을 확인합니다.

표준 입력/출력 (`stdio`)을 통해 실행되는 서버와 달리, 이 예제는
HTTP를 통해 로컬에서 수신 대기합니다. 네트워크 전송 방식을 사용한다고 해서 서버가
원격으로 노출해도 안전해지는 것은 아닙니다.

이 `src/Calculator` 프로젝트는 앞서 나온 샘플의 산술 도구를 재사용하고
을 추가합니다 `next_five_prime_numbers`를 사용해 `ModelContextProtocol.AspNetCore`
HTTP 요청을 처리합니다. 소수 판별 도우미는 도구로
노출되지 않고 비공개로 유지됩니다.

이 [Aspire](https://aspire.dev/get-started/what-is-aspire/) 프로젝트는
로컬 서버를 오케스트레이션하고 대시보드를 제공합니다. 계산기를 직접 실행하는 데 Aspire는
필요하지 않습니다.

검색 기능을 통해 클라이언트는 서버가 지원하는 기능을 알아낼 수 있습니다. SDK는
검색과 개별 요청을 처리합니다. 각 요청에는 프로토콜 세부 정보와 필요한
HTTP `Mcp-Method`/`Mcp-Name` 헤더가 포함됩니다. 헤더는
HTTP 요청에 첨부되는 정보입니다. 현재 프로토콜은
연결 수준 세션을 설정하지 않습니다.

## Azure 없이 빌드 및 테스트하기

저장소 루트에서 다음을 실행하세요:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

테스트는 산술 연산을 확인하고 루프백 HTTP를 통해 공식 SDK 클라이언트를 사용합니다.
루프백 HTTP 연결은 사용자 컴퓨터 안에서만 유지됩니다. 테스트에서는 서버를 검색하고 모든
도구를 나열 및 호출하며, 오류와 HTTP 헤더를 확인합니다. 또한 클라이언트가 결과를 재사용할 수 있는지
설명하는 캐시 필드도 확인합니다. 서버는 리소스나 프롬프트를
노출하지 않습니다.

테스트 모음은 `Calculator` 을 직접 실행한 다음 Aspire AppHost를 시작하고
할당된 HTTP 주소를 통해 검사를 반복합니다.

이식 가능한 SDK를 사용하는 경우, `DOTNET_HOST_PATH` 에는 실행 파일을, `DOTNET_ROOT` 에는 설치 디렉터리를 지정하고 해당 디렉터리를 현재 프로세스의 `PATH`앞에 추가하세요. Aspire의 자식 프로세스는 `dotnet`; `DOTNET_ROOT` 만으로는 SDK 실행 파일을 선택하지 않습니다. 시스템 전체 설정은 변경하지 마세요. `PATH`.

예상 요약:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Aspire 없이 계산기만 실행하려면 이 디렉터리에서 다음 명령을 사용하세요:

```shell
dotnet run --project src/Calculator --launch-profile http
```

기본 주소는 `http://127.0.0.1:5058/mcp`입니다. 서버는 설정된 로컬 Host 이름과 주소만 허용합니다.
Origin `Origin` 헤더는 브라우저 요청을 시작한 페이지의
스킴, 호스트, 포트를 식별합니다. 요청에서 이 헤더를
생략할 수도 있습니다 `Origin`. 제공하는 경우 요청의 스킴 및
주소와 일치해야 합니다. 이 서버는 인증되지 않은 로컬 데모입니다. 원격으로 배포하기 전에
인증과
적절한 Origin 정책을 추가하세요. 배포 호스트 이름으로 `AllowedHosts` 을 설정하고
대신 사용하세요. `*`.

테스트하는 동안 터미널을 열어 두고 Ctrl+C를 눌러 서버를 중지하세요. 포트가
사용 중이면 다른 프로세스를 중지하거나 다른
루프백 포트를 설정한 다음 클라이언트에서도 같은 포트를 사용하세요. 빌드에서
SDK 오류가 보고되면 `dotnet --list-sdks` 필요한 SDK가 있는지 확인하세요.

## 서버를 로컬에서 시작하기

1. 터미널에서 `04-PracticalImplementation/samples/csharp` 디렉터리로 이동하세요.
1. 다음 명령을 실행해 서버를 시작하세요:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   이 `http` 프로필에는 HTTPS 인증서가 필요하지 않습니다. 기본 `https` 프로필을 사용하려면 먼저 다음 명령으로 .NET 개발 인증서를 신뢰하세요: `dotnet dev-certs https --trust`.

1. 터미널에 출력된 로그인 링크를 사용해 Aspire 대시보드를 여세요.
   의 **Resources** 목록에서 `calc-mcp`의 엔드포인트 URL을 확인하세요. 포트는
   독립 실행형 서버의 포트와 다를 수 있습니다.

   ![실행 중인 계산기와 해당 엔드포인트를 보여 주는 Aspire 대시보드의 스크린샷.](../../../../../translated_images/ko/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## MCP Inspector로 Streamable HTTP 테스트하기

다음 버전의 [Node.js 26.14.0](https://nodejs.org/) 및
[소스 빌드된 Inspector CLI](../../README.md#inspector-cli-setup)를 사용하세요. 독립 실행형 계산기가 실행 중인 상태에서
두 번째 PowerShell 터미널을 열고,
`INSPECTOR_CLI` 해당 설정 안내에 따라 설정한 후 다음을 실행하세요:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

도구 목록에는 도구가 5개 있으며, 소수 호출은 다음을 반환합니다: `[11,13,17,19,23]`.
실제 대시보드 엔드포인트를 사용하고 `/mcp` Aspire를 테스트하는 경우 이를 덧붙이세요. 연결에 실패하면 서버가 실행 중인지,
포트가 일치하는지 확인하세요.
입니다.

## VS Code의 GitHub Copilot Chat으로 테스트하기

독립 실행형 서버가 실행 중인 상태에서 VS Code에서 Copilot 하네스를 선택하세요.
다음을 실행하세요: **Chat: Open Customizations**, 를 선택하고 **MCP Servers**, 를 선택한 다음 **Add Server**.
를 선택하세요. HTTP 서버를 선택하고 `http://127.0.0.1:5058/mcp`를 입력하세요.
workspace-root `.mcp.json` 대상 위치가 제시되면 이를 선택하고, 그렇지 않으면 **Global** >
**Copilot Global** 을 개인 설정으로 선택하세요.

또는 다음 항목을 `mcpServers` 객체의 workspace-root
`.mcp.json` 또는 Copilot 사용자 설정에 추가하세요. 기존 항목은 유지하세요.
파일 위치 및 설정에 대해서는 [설정 참조](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
를 확인하세요:

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

이전 `.vscode/mcp.json` 은 편집기에서 관리하는 `servers` 형식을 사용합니다.
로컬 호환성의 경우, 적격한 정의를 Copilot으로 전달할 수 있지만
Copilot 하네스는 해당 파일을 직접 읽지 않습니다.

채팅에서 "6780 다음의 소수 3개"를 요청하고, 메시지가 표시되면 도구 호출을 승인하세요.
반환된 값을 확인하세요. 도구는 소수 5개를 반환하므로
어시스턴트는 처음 3개를 선택해야 합니다. 도구를 사용할 수 없다면
서버가 실행 중인지 확인하고 **MCP Servers**.
에서 서버 상태를 살펴보세요. 설정만 추가했다고 도구 호출이 작동하는 것은 아닙니다.
또는 111 다음의 소수 7개를 요청하거나, 롤리 24개를 어린이 3명에게
똑같이 나누는 방법을 물어보고 어시스턴트가 어떤 도구를 사용하는지 확인할 수 있습니다.

## Azure 배포 고려하기

로컬 테스트에서는 Azure에 배포하거나 실제 클라우드 호출을 수행하지 않습니다. 배포 시
요금이 발생할 수 있습니다. 이 데모를 공개적으로 접근 가능하게 만들기 전에
인증을 설정하고 클라우드 동작을 별도로 검증하세요.

포함된 `azure.yaml` 은 Azure Container Apps 배포를 설명하지만,
로컬 샘플은 원격 인증 또는 권한 부여를 제공하지 않습니다.
그대로 게시하거나 예시 배포 URL을 자신의 URL로 사용하지 마세요. 다음
을 따르세요: [원격 배포 체크리스트](../../README.md#secure-a-remote-deployment),
에 따라 액세스 제어를 구성하고 검증하며, 리소스를 프로비저닝하기 전에
정리 절차를 마련하세요.

## 다음 단계는 무엇인가요?

**확인해 보세요:** HTTP 주소만으로 호출자가 이 도구들을 사용할 권한이 생기나요? 아닙니다.
HTTP는 요청을 전달합니다. 원격으로 접근 가능한 서버에는 호출자를 인증하고
요청을 수행할 권한을 부여하는 기능도 필요합니다.

HTTP 서버는 산술 도구를 로컬에 노출합니다. HTTP만으로는 원격 사용자를 위해
도구를 보호할 수 없습니다. 다시 [강의 연습](../../README.md#exercise)
으로 돌아가거나 [모범 사례](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->