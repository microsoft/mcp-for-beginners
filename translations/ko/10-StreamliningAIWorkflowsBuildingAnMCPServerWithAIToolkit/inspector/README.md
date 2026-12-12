# 워크숍 서버 검사하기

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector는 서버의 기능을 나열하고 호출하기 위한 선택적 클라이언트입니다. 이를
다음과 함께 사용하세요: [랩 2–4](../README.md#learning-path) 후
모듈의 Python 환경을 설치하세요. Inspector를 사용하려면 **2.18.0**,
Node.js <strong>버전</strong>, 26.14.0 LTS
Git, 그리고 소스 저장소와 npm에 대한 접근 권한이 필요합니다.
Inspector를 Python 서버의 런타임 종속 항목과 분리해 두세요.
`20660ba5501e9a2637f46301782fdb4c595cad7e`이 절차에서는 공식 소스의 변경 불가 리비전을 `2.18.0`.

사용합니다. 이 소스 빌드를 사용하면 일치하는
Inspector 패키지를 레지스트리에서 이용할 수 있어야 한다는 의존성을 피할 수 있습니다. 종속 항목 검토나 설치에 실패하면
이전 Inspector 버전으로 대체하지 말고 계속 진행하기 전에 문제를 해결하세요.

## 공식 CLI 빌드하기

PowerShell에서 Module 10 디렉터리로 이동해 실행하세요. Windows 체크아웃 경로가
최대 경로 길이 제한에 가까워지면 대신 짧은 경로에 체크아웃하세요:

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

예상 버전은 `2.18.0`입니다. 소스 리비전은 고정되어 있습니다. 명시적인 로컬
종속 항목 재정의는 워크숍의 변경 불가 공식 cross-spawn
7.1.1 소스 고정 버전과 shell-quote 고정 버전을 유지하고 minimatch를 업데이트합니다. 범위를 좁힌
잠금 파일 업데이트는 다음 작업 전에 해당 아티팩트의 무결성을 기록합니다: `npm ci`; 생성된
로컬 잠금 파일을 유지하세요. 설치 시 라이프사이클 스크립트를 억제하고, 빌드는 검토 후 명시적으로
수행합니다. 설정을 통과시키기 위해 `npm audit fix` 를 실행하거나 무결성 검사를 완화하지 마세요.
감사에 실패하거나 감사를 이용할 수 없다면, 검토 없이 문제가 없다는 결과를 주장해서는 안 됩니다.
공식 레지스트리에 연결할 수 없는 경우 승인된 npm 레지스트리를
사용하세요.

## stdio를 통해 세 가지 랩 모두 실행하기

환경 변수 `$python` 를 [모듈 검증 환경으로 설정하세요](../README.md#install-and-test-the-complete-module).
이 문서 `inspector` 디렉터리가 아니라 Module 10에서 실행하세요:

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

최신 버전에서는 `server/discover`을 사용하며 `initialize`는 사용하지 않습니다. 브라우저
결과에는 `MCP browser lesson`가 포함되고, 날씨 결과에는
시애틀의 합성 날씨 데이터가 표시됩니다. Inspector는 CLI 결과를 정규화하므로 와이어 봉투의
`resultType: "complete"`를 생략할 수 있습니다. 실제 SDK 테스트는 이 원시 필드를 검증합니다.
Git/편집기 예시는
부작용을 허용하지 않고 도구만 의도적으로 나열합니다. 해당 예시의
[격리 테스트](../lab4/code/github_mcp_server/README.md#debug-and-test)
는 임시 픽스처를 실제로 복제하고 편집기 실행을 캡처합니다.

## Streamable HTTP 실행하기

문서화된 `http` 명령을 사용해 서버를 한 번에 하나씩 시작하세요. 다른
터미널에서 Module 10으로 돌아가 다음을 설정하고 `$inspector` 및 `$modern` 를 다시 설정한 다음
실행하세요:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

브라우저, 날씨, Git/편집기 서버에서도 반복하세요. 포트를 다시 사용하기 전에 각 리스너를 중지하세요.
라우팅 헤더와 메타데이터는
[실제 SDK HTTP 테스트에서 확인하세요](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py). HTTP 200 응답만으로는
프로토콜을 준수한다고 볼 수 없습니다.

## 선택 사항인 웹 UI 및 시각적 디버깅

위의 CLI 전용 빌드에는 웹 UI나 실행기가 포함되지 않습니다. 검증된 동일한 소스에서 이를
빌드하려면 각 하위 프로젝트를 설치하고 업스트림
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

Inspector가 출력한 전체 로컬 URL을 토큰까지 포함해 여세요. 토큰과 프록시는 비공개로 유지하고, 루프백
엔드포인트에 연결한 다음 기능을 나열하고 픽스처 도구를 호출하세요.
Inspector 인증을 비활성화하거나 프록시를 공개적으로 노출하지 마세요.
웹 재정의는 별도의 프로젝트로 취급되는 디렉터리에 있으므로 루트 재정의와는 독립적입니다.

선택 사항인 UI를 사용할 수 없는 경우에는
위의 CLI 명령을 사용하세요. 작업을 마치면 실행기와 서버를 중지하세요.
문제 해결

## 소스 리비전이 다르면 중단하고 태그와 네트워크 소스를 확인하세요.

- 설치나 감사에 실패하면 보고된 종속 항목 또는 레지스트리
- 오류를 검토하고 검사를 우회하지 마세요.
  클라이언트가 HTTP로 연결할 수 없으면 표시된 URL에서 서버가 실행 중인지, 다른 프로세스가 포트를 점유하고 있지 않은지 확인하세요.
- 다음으로 돌아가기:
  랩 2

랩 3 [또는](../lab2/README.md), [랩 4](../lab3/README.md)랩 4로 돌아가기
[랩 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->