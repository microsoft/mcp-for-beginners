# 브라우저 에이전트 예제

CPython 사용 **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, 및 선택 사항인 debugpy **1.8.22**.
이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
고정되지 않은 외부
MCP 서버를 시작하는 대신 Playwright를 직접 래핑합니다.

다음의 실행 가능한 동반 자료입니다: [Lab 2](../README.md). 이 자료는 MCP
서버와 번들 페이지용 클라이언트를 시작하며, 클라이언트는 읽기 전용 도구 하나를 호출합니다.
아래 명령을 실행하기 전에 Python 3.13.17을 설치하세요.

## 설치 및 실행

PowerShell에서 이 디렉터리로 이동한 후:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

자격 증명이 필요 없는 기본 설정은 stdio를 사용합니다. 서버를 명시적으로 검색하고
프로토콜 `2026-07-28`을 출력한 다음, 제목과
`MCP browser lesson` 세 개의 제목이 포함된 페이지 요약을 반환합니다. Chromium은
`https://lesson.invalid/`으로 이동하지만, Playwright는 해당 요청을
`lesson.html`에서 처리하고 그 외 모든 네트워크 요청은 중단합니다.

uv를 사용하는 경우 동기화하기 전에 `UV_PROJECT_ENVIRONMENT` 짧은 전용 경로로 설정하세요
`$env:TEMP\mcp10-browser-uv` . 다음 명령을 실행하세요:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

다음에서
[모듈의 설정 및 플랫폼 관련 참고 사항을 확인하세요](../../README.md#install-and-test-the-complete-module).

## Streamable HTTP 사용

한 터미널에서 이 예제 디렉터리로 돌아가 다음을 설정하세요 `$python` 다음으로
생성한 환경의 인터프리터를 지정합니다. pip를 사용하는 경우:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv를 사용하는 경우 프로젝트 환경을 다음에 사용한 것과 동일한 경로로 설정하세요 `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

서버를 시작합니다:

```powershell
& $python .\browser_server.py http
```

두 번째 터미널에서 이 예제 디렉터리로 돌아가 다음을 설정하세요 `$python` 다음으로
생성한 환경의 인터프리터를 지정합니다. pip를 사용하는 경우:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv를 사용하는 경우 프로젝트 환경을 다음에 사용한 것과 동일한 경로로 설정하세요 `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

그런 다음 두 환경 중 하나로 클라이언트를 시작하세요:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` 는 리스너와 Host/Origin 허용 목록을 함께 변경합니다. 또한
클라이언트 URL도 업데이트하세요. 서버는 루프백 인터페이스에만 바인딩됩니다. 인증되지 않은 교육용 서버를 공개적으로 노출하지 마세요. 사용을 마치면 Ctrl+C를 눌러 중지하세요.
사용을 마치면 Ctrl+C를 눌러 중지하세요.

## 선택적 Microsoft Foundry 추론

도구를 사용할 수 있는 기존 배포를 사용하세요. 엔드포인트는 HTTPS
리소스 기본 URL이어야 하며, 프로젝트 URL이나 이미 `/openai/v1/`.
로 끝나는 URL이어서는 안 됩니다. 자격 증명은 소스 코드가 아닌 터미널이나 승인된 비밀 관리자에 설정하세요
. 예:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

이 설정을 사용하면 유료 추론이 활성화됩니다. 클라이언트는
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
를 배포 이름과 함께 사용하며, 비동기 호출, 자동 추론 재시도 없음, 제한된 도구 루프를 적용합니다.
MCP Sampling이나 지원이 종료된 GitHub Models 엔드포인트는 사용하지 않습니다.
자격 증명이 없거나 배포를 사용할 수 없는 경우 하드코딩된 모델로 대체하지 말고 공급자 오류를 보고하세요.
자격 증명이 없거나 배포를 사용할 수 없는 경우 하드코딩된 모델로 대체하지 마세요.

## 검사, 디버그 및 테스트

다음의 [공유 Inspector 안내](../../inspector/README.md) 를
`browser_server.py stdio` 또는 HTTP 엔드포인트와 함께 사용하세요. 다음을 호출하세요 `inspect_lesson_page`
를 사용합니다 `{}`. Chromium이 없으면 도구 오류가 발생합니다. 시스템 브라우저가 호환된다고 가정하지 말고 브라우저 설치
명령을 실행하세요.

Python 중단점을 사용하려면 VS Code에서 이 가상 환경을 선택하고
Python Debugger로 스크립트를 실행하거나 다음을 실행하세요:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

디버거를 포트 5678에 연결하고 클라이언트는 별도로 연결하세요.
사전 구성된 Toolkit 디버그 프로필은 포함되어 있지 않습니다.

모든 테스트를 수행하려면 [모듈 루트 검증 환경](../../README.md#install-and-test-the-complete-module),
을 만든 다음 모듈 디렉터리에서 실행하세요:

```powershell
& $python -m pytest -q tests
```

이 테스트는 실제 브라우저 실행, 최신 stdio/및 HTTP 검색, 와이어
메타데이터, 유형이 지정된 공급자 도구 메시지, 잘못된 공급자 호출을 다룹니다. 실제
Foundry 추론과 시각적 호스트는 별도로 대화형 검증을 해야 합니다.

## 문제 해결

- 브라우저 도구에서 Chromium이 없다고 표시되면
  `& $python -m playwright install chromium` 같은 환경에서 실행하세요.
- HTTP 연결에 실패하면 먼저 서버를 시작하고 URL과 포트를 확인한 다음, 해당 포트를 사용하는 다른 서버가 있으면 중지하세요.
  해당 포트를 사용하는 다른 서버가 있으면 중지하세요.
- 시간이 초과되면 `server/discover` 선택한 Python 버전과 환경을 확인하고
  서버 오류가 있는지 살펴보세요. 시간 초과는 검색이 완료되지 않았다는 뜻입니다.
  성공적으로 실행된 것으로 간주하거나 이전 버전으로 조용히 대체하지 마세요.
  프로토콜을 사용하세요. stdio를 계속 사용할 수 없다면 로컬
  [Streamable HTTP 절차](#use-streamable-http) 를 대신 사용하세요.
- 에서 `--model` 필수 환경 변수가 없다고 보고하면 위에서 설명한 세 가지
  `AZURE_OPENAI_...` 값을 설정하세요. 배포 액세스 권한과
  공급자 오류 세부 정보를 확인하고, 소스 파일에 자격 증명을 입력하지 마세요.

다음으로 돌아가기: [Lab 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->