# 워크숍 서버 살펴보기

이 수업의 대상 사양은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector는 서버의
기능을 나열하고 호출하는 선택적 클라이언트입니다. 다음 실습과 함께 사용하세요: [실습 2~4](../README.md#learning-path) 사용하기 전에
모듈의 Python 환경을 설치하세요. 필요한 항목은 Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git, 그리고 소스 저장소 및 npm에 대한 접근 권한입니다.
Inspector는 Python 서버의 런타임 종속성과 분리해 두세요.
이 절차는 변경 불가능한 리비전의 공식 소스를 사용하며,
`20660ba5501e9a2637f46301782fdb4c595cad7e`에는 다음 태그가 지정되어 있습니다: `2.18.0`.

이 소스 빌드는 일치하는 Inspector 패키지를 레지스트리에서
사용할 수 있는지에 의존하지 않습니다. 종속성 검토 또는 설치에 실패하면
이전 버전의 Inspector로 대체하지 말고 문제를 해결한 후 계속하세요.

## 공식 CLI 빌드

PowerShell에서 Module 10 디렉터리를 기준으로 실행하세요. Windows 체크아웃 경로가
최대 경로 길이 제한에 가까우면 더 짧은 체크아웃 경로를 사용하세요:

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

예상 결과는 `2.18.0`입니다. 소스 리비전은 고정된 상태로 유지됩니다. 명시적인 로컬
종속성 재정의는 워크숍에서 지정한 변경 불가능한 공식 cross-spawn
7.1.1 소스 고정과 shell-quote 고정을 유지하고 minimatch를 업데이트합니다. 범위를 최소화한
잠금 파일 업데이트는 다음 명령 전에 해당 아티팩트의 무결성 정보를 기록합니다: `npm ci`; 생성된
로컬 잠금 파일을 보관하세요. 설치 시 라이프사이클 스크립트는 실행되지 않으며 빌드는
명시적으로 검토된 단계입니다. 설정을 통과시키기 위해 `npm audit fix` 을 실행하거나 무결성 검사를 완화하지 마세요.
감사에 실패하거나 감사를 사용할 수 없는 경우 검토가 필요하며, 문제가 없다고 주장해서는 안 됩니다.
공식 레지스트리에 접근할 수 없다면 승인된 npm 레지스트리를
사용하세요.

## stdio로 세 실습 모두 실행하기

다음을 설정하세요: `$python` 설정할 값은 다음 환경입니다: [모듈 검증 환경](../README.md#install-and-test-the-complete-module).
다음 문서 디렉터리가 아닌 Module 10에서 `inspector` 실행하세요:

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

최신 방식에서는 `server/discover`를 사용하며, `initialize`는 사용하지 않습니다. 브라우저
결과에는 `MCP browser lesson`가 포함되고 날씨 결과에는
시애틀의 합성 날씨가 표시됩니다. Inspector는 CLI 결과를 정규화하며 전송 엔벨로프의
`resultType: "complete"`을 생략할 수 있습니다. 실제 SDK 테스트는 해당 원시 필드를 검증합니다.
Git/에디터 예제는
의도적으로 부작용을 허용하지 않고 도구만 나열합니다. 해당
[격리된 테스트는](../lab4/code/github_mcp_server/README.md#debug-and-test)
임시 픽스처의 실제 복제를 수행하고 에디터 실행을 캡처합니다.

## Streamable HTTP 사용해 보기

문서화된 `http` 명령을 사용하여 서버를 한 번에 하나씩 시작하세요. 다른
터미널에서 Module 10으로 돌아가 `$inspector` 및 `$modern` 을 다시 설정한 다음
실행하세요:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

브라우저, 날씨, Git/에디터 서버에 대해 반복하세요. 포트를 재사용하기 전에 각 리스너를
중지하세요. 다음 테스트에서 라우팅 헤더와 메타데이터를 확인하세요:
[실제 SDK HTTP 테스트](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); HTTP 200 응답만으로는
프로토콜 준수 여부를 확인할 수 없습니다.

## 선택 사항: 웹 UI 및 시각적 디버깅

위의 CLI 전용 빌드에는 웹 UI나 실행기가 포함되어 있지 않습니다. 동일한 검증된
소스에서 이를 빌드하려면 해당 하위 프로젝트를 설치하고 업스트림
빌드 스크립트를 실행하세요:

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

토큰을 포함하여 Inspector가 출력한 전체 로컬 URL을 여세요.
토큰과 프록시를 비공개로 유지하고 루프백
엔드포인트에 연결한 다음 기능을 나열하고 픽스처 도구를 호출하세요.
Inspector 인증을 비활성화하거나 프록시를 공개하지 마세요.

npm은 해당 디렉터리를 별도의 프로젝트로 취급하므로 웹 재정의는
루트 재정의와 독립적입니다. 선택 사항인 UI를 사용할 수 없다면
위의 CLI 명령을 사용하세요. 작업을 마치면 실행기와 서버를 중지하세요.

## 문제 해결

- 소스 리비전이 다르면 중지하고 태그와 네트워크 소스를 확인하세요.
- 설치 또는 감사에 실패하면 보고된 종속성 또는 레지스트리
  오류를 검토하세요. 검사를 우회하지 마세요.
- 클라이언트가 HTTP로 연결할 수 없다면 서버가 표시된
  URL에서 실행 중이고 다른 프로세스가 해당 포트를 점유하고 있지 않은지 확인하세요.

다음으로 돌아가기: [실습 2](../lab2/README.md), [실습 3](../lab3/README.md)또는
[실습 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->