# Microsoft Foundry Toolkit으로 MCP 워크플로 빌드하기

이전 여정의 학습 내용: [모듈 07: 초기 도입에서 얻은 교훈](../07-LessonsfromEarlyAdoption/README.md).
MCP 개념을 브라우저 에이전트, 날씨 서버,
승인된 Git/편집기 워크플로에 적용합니다.
이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 강의는 <strong>중급</strong> 학습 경로를 확장한 내용입니다. 먼저
MCP 클라이언트, 서버, 도구에 관한 이전 강의를 완료하세요. 각 실습에는
**45~90분**, 이 걸리며, 소프트웨어 설정, 다운로드, 클라우드
프로비저닝 시간은 제외됩니다. 실습은 서로 이어집니다. Inspector 페이지는
실습 2~4에서 참고용으로 선택적으로 사용할 수 있습니다.

에이전트 <strong>에이전트</strong> 는 모델과 도구를 사용해
작업을 수행하는 애플리케이션입니다. MCP <strong>호스트</strong> 가 에이전트를 실행하고 MCP <strong>클라이언트</strong> 가 에이전트를
<strong>서버</strong>, 에 연결합니다. 서버는 도구와 같은 기능을 제공합니다. 도구는
작업을 수행하고, 리소스는 데이터를 제공하며, 프롬프트는 재사용 가능한 메시지
템플릿을 제공합니다. 배포 <strong>배포</strong> 는 공급자에서 모델에 지정한 인스턴스 이름입니다.
예를 들어 브라우저 실습에서는 Python 에이전트가 호스트이고, `mcp.Client` 는
클라이언트이며, 브라우저 어댑터는 서버입니다.
**stdio** 는 표준 입력과 출력을 통해 로컬 클라이언트와 서버를 연결합니다.
Streamable HTTP는 대신 HTTP 요청을 사용합니다. `127.0.0.1` 은 현재
컴퓨터의 루프백 주소이지, 공용 네트워크 주소가 아닙니다.

## 학습 경로

| 실습 | 학습 내용 | 실행 가능한 샘플 |
| --- | --- | --- |
| [1: 모델과 에이전트 살펴보기](lab1/README.md) | 배포를 비교하고, 프롬프트를 설계하고, 호스트와/클라이언트/서버 경계를 파악합니다 | UI만 사용하는 이 연습에는 MCP 서버가 없습니다 |
| [2: 브라우저 에이전트 연결하기](lab2/README.md) | 도구를 검색하고, Chromium을 자동화하고, 도구 호출을 모델 공급자에 전달합니다 | [브라우저 어댑터 및 에이전트](lab2/code/README.md) |
| [3: 날씨 서버 빌드하기](lab3/README.md) | 형식이 지정된 도구, 리소스, 프롬프트를 게시하고 stdio와 HTTP를 디버깅합니다 | [날씨 샘플](lab3/code/weather_mcp/README.md) |
| [4: 개발 워크플로 자동화하기](lab4/README.md) | GitHub 복제와 편집기 실행을 승인하고, 외부에 변경 사항을 적용하지 않고 테스트합니다 | [Git/편집기 샘플](lab4/code/github_mcp_server/README.md) |

기존 [워크숍 동영상](https://youtu.be/r34Csn3rkeQ) 과 스크린샷은
이번 마이그레이션 이전 자료입니다. 오래된 Toolkit 템플릿 파일을
다시 구성하기보다는 저장소에 포함된 코드와 명령을 사용하세요.

## 버전 및 사전 요구 사항

재현 가능한 기준 버전은 CPython **3.13.17**, MCP Python SDK는 **2.3.0**,
OpenAI Python SDK는 **3.65.0**, Playwright는 **1.65.2**, debugpy는 **1.8.22**,
pytest는 **9.2.0**, 이며, Inspector는 선택 사항입니다. Inspector는 **2.18.0** Node.js **26.14.0 LTS**.
와 함께 사용합니다. 모델 공급자 및 브라우저 라이브러리의 버전 고정은 테스트를 거쳐 사용 가능한 버전이지,
현재 게시된 최신 패키지라는 의미는 아닙니다.

먼저 Python과 Git을 설치하세요. 시각적 실습을 하려면 VS Code,
Python 및 Python Debugger 확장도 설치하세요. 그리고
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
을 설치하세요. GitHub Copilot은 선택 사항입니다. 기본 브라우저
와 날씨/워크플로 또는 자동화된 테스트에는 Azure 리소스나 자격 증명이 필요하지 않습니다.

**Microsoft Foundry** 는 현재 제품 이름입니다. Toolkit UI의 레이블과
공급자 사용 가능 여부는 확장 버전과 계정에 따라 달라집니다. 모델
배포 이름은 사용자의 리소스에 속합니다. 오래된 스크린샷에 나온 모델 이름으로
대체하지 마세요. 선택 사항인 에이전트는
[Microsoft Foundry Models의 v1 API에서 Azure OpenAI를 사용하며](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
주소는 `/openai/v1/`입니다. 폐기된 GitHub Models 엔드포인트나 오래된 프리뷰 API를 사용하지 않습니다.

## 전체 모듈 설치 및 테스트

이 디렉터리에서 다음 PowerShell 명령을 실행하세요. 가상 환경 경로를 짧게 하면 Windows의
레거시 최대 경로 길이 제한을 피할 수 있습니다. `pywin32` 종속성을 설치할 때는
다른 프로젝트의 인터프리터를 재사용하지 말고 새 환경을 사용하세요.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

테스트가 여러 개 실행되고 실패는 없어야 합니다. 에이전트를 기본 설정으로 실행하면
Chromium을 시작하고, 번들 페이지로 이동한 뒤 `resultType: "complete"` 를 출력합니다. 여기서
`structuredContent.title` 값은 `MCP browser lesson`와 같습니다. 모델은 호출하지 않습니다.
macOS/또는 Linux에서는 `python3`를 사용하고, `/tmp/mcp10-env`와 같은 짧은 경로를 지정하세요. 그리고 해당
환경의 `bin/python`를 사용하세요. Linux에서 Playwright를 실행하기 위한 시스템 사전 요구 사항을 설치해야 할 수도 있습니다.
`python -m playwright install --with-deps chromium`.

커밋된 잠금 파일에는 정확한 종속성 버전과 해시가 기록되어 있습니다. pip 대신
uv를 설치하고 **0.13.10** 다음 명령을 실행할 수도 있습니다.

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

이 강의는 설치된 Python 배포판이 아니라 소스 코드로 실행합니다. 패키지 호스트를
사용할 수 없는 경우 승인된 미러를 사용하거나 TLS
문제를 해결하세요. 인증서 검증을 비활성화하지 마세요. 자세한 내용은
[Inspector 설정](inspector/README.md) 에서 선택 사항인 소스 빌드 방법을 확인하세요.

### 종속성 변경

다음을 `pyproject.toml`, `uv.lock`및 `requirements.lock` 와 동기화된 상태로 유지하세요. 의도적으로 종속성을 변경한 후에는
문서에 명시된 uv 버전을 사용해 이 디렉터리에서 두 잠금 파일을 모두 다시 생성하세요.
두 파일을 모두 이 디렉터리에서 생성합니다.

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

필요하면 위의 버전 기준을 업데이트하세요. Sample 검증 워크플로는
매니페스트가 `uv.lock` 와 일치하는지, 해시가 검증된 requirements가 고정된 내보내기 결과와 일치하는지
확인합니다. 그런 다음 별도의 깨끗한 환경에서 문서에 설명된 두 설치
경로를 모두 테스트합니다. 여기에는 로컬 HTTP 클라이언트와/서버
테스트, 브라우저 에이전트의 기본 로컬 페이지 흐름이 포함됩니다. 이 검사는
선택적인 라이브 모델 액세스, Azure 로그인, 외부 GitHub 쓰기를 검증하지 않습니다.

## 연결 방식 이해하기

이 예제에서 검색 기능을 사용하면 클라이언트가 서버의 ID,
지원되는 버전, 기능을 알아낼 수 있습니다. 클라이언트는
`Client(..., mode="2026-07-28")` 를 사용한 다음
`client.session.send_discover("2026-07-28")`형식이 지정된 응답을 검증하고
이를 채택합니다. 이 방식은 명시적 버전 모드에서 채워지는 가상 검색 캐시를
우회합니다. 알린 버전을 확인하고, 절대로
로 `initialize`대체하지 않습니다. SDK 2.3.0은 요청별 버전, 클라이언트 기능,
ID 메타데이터, HTTP `Mcp-Method`/`Mcp-Name` 헤더, 서버 ID,
캐시 힌트 및 `resultType`를 처리합니다. 각 HTTP 요청은 자체적으로 완결되며,
예제에서는 `Mcp-Session-Id`나 재개 가능한 SSE, 암시적 연결 상태를 사용하지 않습니다.

테스트에서는 도구, 리소스, 프롬프트를 위한 SDK 경로를 실행합니다. 테스트에는
가상 날씨 데이터, 임시 로컬 Git 저장소, 캡처된 편집기
호출, 시뮬레이션된 공급자 응답이 사용됩니다. GitHub
저장소를 만들거나, 편집기를 열거나, Azure에 배포하거나, 모델 비용을 발생시키지 않습니다.

## 안전하게 연결하고 배포하기

데스크톱 도구에는 stdio를 우선 사용하세요. HTTP는 `127.0.0.1`에만 바인딩되며 Host/및 Origin
허용 목록이 활성화되어 있습니다. 클라우드에서 호스팅되는 에이전트는 로컬 루프백
주소에 연결할 수 없습니다. 실습용 HTTP 서버에는 인증 기능이 없으며 프로덕션
서비스가 아닙니다. 공개 터널을 통해 노출하거나 바인딩 주소를
로 `0.0.0.0` 변경하는 간편한 방법을 사용하지 마세요.

프로덕션 환경에서는 TLS, 대상이 제한된 토큰을 사용하는 MCP 권한 부여,
사용자별 도구 권한, 명시적인 Origin 허용 목록, 사용량 제한, 시간 제한,
격리된 작업자를 구현하세요. 공급자 자격 증명을 MCP 서버로 전달하거나
서버가 제공하는/페이지 텍스트를 변경 작업의 권한 근거로 받아들이지 마세요. 배포 전에
[MCP 보안 모범 사례](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
를 검토하세요.

## 문제 해결

- 값이 `python --version` 3.13.17이 아니라면 해당 버전을 설치하고 잠금 파일을 설치하기 전에
  환경을 다시 만드세요.
- Chromium이 설치되어 있지 않으면 에이전트 실행에 사용한 것과 동일한 `playwright install chromium` 인터프리터로
  명령을 `$python` 다시 실행하세요.
- 포트 3001이 이미 사용 중이면 다음 서버를 시작하기 전에 다른 서버를 중지하거나
  를 설정하고 `PORT` 클라이언트 URL을 업데이트하세요.
- 값이 `server/discover` 시간 초과되면 Python 버전, 환경,
  서버 오류를 확인하세요. 검색이 완료되어야 실행에 성공한 것입니다.
- 픽스처를 사용하는 테스트만으로 라이브 공급자, GitHub 복제,
  또는 데스크톱 호스트가 작동한다고 입증되지는 않습니다. 각 실습의 선택적 라이브 단계를 별도로 따르세요.

## 다음 단계

부터 [실습 1](lab1/README.md)을 시작하세요. 실습 4를 마친 다음에는
[모듈 11: MCP 서버 실습](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->