# 브라우저 에이전트 샘플

CPython 사용 **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, 및 선택 사항인 debugpy **1.8.22**.
이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
서버는 고정되지 않은 외부
MCP 서버를 시작하는 대신 Playwright를 직접 래핑합니다.

이 자료는 다음의 실행 가능한 실습 동반 자료입니다: [실습 2](../README.md)입니다. 이 자료는 번들 페이지용 MCP
서버와 해당 서버의 읽기 전용 도구 하나를 호출하는 클라이언트를 시작합니다.
아래 명령을 실행하기 전에 Python 3.13.17을 설치하세요.

## 설치 및 실행

PowerShell에서 이 디렉터리로 이동하여 실행합니다:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

자격 증명이 필요 없는 기본 설정은 stdio를 사용합니다. 서버를 명시적으로 검색하고,
프로토콜 `2026-07-28`을 출력하고 제목
`MCP browser lesson` 과 제목 세 개가 포함된 페이지 요약을 반환합니다. Chromium은
`https://lesson.invalid/`으로 이동하지만, Playwright는 해당 요청을
`lesson.html`에서 처리하며 다른 모든 네트워크 요청은 중단합니다.

uv를 사용하는 경우 `UV_PROJECT_ENVIRONMENT` 짧은 전용 경로로
`$env:TEMP\mcp10-browser-uv` 설정한 후 동기화합니다. 다음 명령을 실행하세요:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

다음을 참조하세요:
[모듈의 설정 및 플랫폼 참고 사항](../../README.md#install-and-test-the-complete-module).

## Streamable HTTP 사용

한 터미널에서 이 샘플 디렉터리로 돌아가 다음을 설정합니다: `$python` 생성한 환경의
인터프리터입니다. pip를 사용하는 경우:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv를 사용하는 경우 프로젝트 환경을 다음에 사용한 경로와 동일하게 설정합니다: `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

서버를 시작합니다:

```powershell
& $python .\browser_server.py http
```

두 번째 터미널에서 이 샘플 디렉터리로 돌아가 다음을 설정합니다: `$python` 생성한 환경의
인터프리터입니다. pip를 사용하는 경우:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv를 사용하는 경우 프로젝트 환경을 다음에 사용한 경로와 동일하게 설정합니다: `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

그런 다음 두 환경 중 하나로 클라이언트를 시작합니다:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` 는 리스너와 Host/및
허용 목록을 함께 변경합니다. 클라이언트 URL도 업데이트하세요. 서버는 루프백에만 바인딩되므로 인증되지 않은 교육용 서버를 공개적으로 노출하지 마세요. 작업이 끝나면 Ctrl+C로 서버를 중지하세요.
작업이 끝나면 Ctrl+C로 서버를 중지하세요.

## 선택 사항: Microsoft Foundry 추론

도구 호출을 지원하는 기존 배포를 사용하세요. 엔드포인트는 HTTPS
리소스 기본 URL이어야 하며, 프로젝트 URL이나 끝에 이미 `/openai/v1/`.
가 붙은 URL이어서는 안 됩니다. 자격 증명은 소스 코드가 아닌 터미널이나 승인된 비밀 관리자에 설정하세요
제어합니다. 예:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

이 설정을 사용하면 유료 추론이 활성화됩니다. 클라이언트는
[v1 채팅 완성 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
를 배포 이름과 함께 호출하고, 비동기 호출 및 자동 추론 재시도 비활성화를 사용하며, 도구 루프 횟수를 제한합니다.
MCP Sampling이나 더 이상 사용되지 않는 GitHub Models 엔드포인트는 사용하지 않습니다.
자격 증명이 없거나 배포를 사용할 수 없는 경우 하드코딩된 모델로 대체하지 말고 제공자 오류를 보고하세요.
자격 증명이 없거나 배포를 사용할 수 없는 경우 하드코딩된 모델로 대체하지 말고 제공자 오류를 보고하세요.

## 검사, 디버그 및 테스트

다음을 사용하세요: [공유 Inspector 안내](../../inspector/README.md) 와
`browser_server.py stdio` 또는 HTTP 엔드포인트를 사용합니다. 다음을 호출하세요: `inspect_lesson_page`
다음 인수로 `{}`를 호출합니다. Chromium이 없으면 도구 오류가 발생합니다. 시스템 브라우저가 호환된다고 가정하지 말고 브라우저 설치 명령을 실행하세요.
시스템 브라우저가 호환된다고 가정하지 말고 브라우저 설치 명령을 실행하세요.

Python 중단점을 사용하려면 VS Code에서 이 가상 환경을 선택하고 Python Debugger를 통해 스크립트를 시작하거나 다음을 실행하세요:
다음을 실행하세요:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

디버거를 포트 5678에 연결하고 클라이언트는 별도로 연결합니다.
미리 구성된 Toolkit 디버그 프로필은 포함되어 있지 않습니다.

모든 테스트에서 다음을 생성하고 [모듈 루트 유효성 검사 환경](../../README.md#install-and-test-the-complete-module),
모듈 디렉터리에서 다음을 실행합니다:

```powershell
& $python -m pytest -q tests
```

여기에는 실제 브라우저 실행, 최신 stdio/HTTP 검색 및 전선
메타데이터, 형식이 지정된 제공자 도구 메시지, 잘못된 제공자 호출이 포함됩니다. 실시간
Foundry 추론 및 시각적 호스트는 별도의 대화형 유효성 검사가 필요합니다.

## 문제 해결

- 브라우저 도구에서 Chromium이 없다고 표시되면 다음을 실행하세요:
  `& $python -m playwright install chromium` 같은 환경에서
- HTTP 연결에 실패하면 먼저 서버를 시작하고 URL과 포트를 확인한 다음,
  해당 포트를 사용하는 다른 서버를 중지하세요.
- 다음이 `server/discover` 시간 초과되면 선택한 Python 버전과
  환경을 확인하고 서버 오류가 있는지 살펴보세요. 시간 초과는 검색이 완료되지 않았다는 뜻입니다.
  성공적으로 실행된 것으로 간주하거나 이전
  프로토콜을 묵시적으로 사용하지 마세요. stdio를 사용할 수 없으면 로컬
  [Streamable HTTP 단계](#use-streamable-http) 를 대신 시도하세요.
- 다음에서 `--model` 환경 변수가 없다고 보고하면 위에 설명된 세 가지
  `AZURE_OPENAI_...` 값을 설정하세요. 배포 액세스와
  제공자 오류 세부 정보를 확인하고 소스 파일에 자격 증명을 넣지 마세요.

돌아가기: [실습 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->