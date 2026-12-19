# Microsoft Foundry Toolkit으로 MCP 워크플로 구축하기

이전 여정 강의: [모듈 07: 초기 도입에서 얻은 교훈](../07-LessonsfromEarlyAdoption/README.md).
이 MCP 개념을 브라우저 에이전트, 날씨 서버, 그리고
승인된 Git/편집기 워크플로에 적용합니다.
이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 강의는 <strong>중급</strong> 초급 학습 경로의 확장 과정입니다. 먼저
MCP 클라이언트, 서버, 도구에 관한 이전 강의를 완료하세요. 각 실습은
**45~90분**, 소프트웨어 설정, 다운로드, 클라우드
프로비저닝 시간은 제외합니다. 실습은 서로 이어집니다. Inspector 페이지는
실습 2~4에서 선택적으로 참고할 수 있습니다.

에이전트 <strong>에이전트</strong> 는 모델과 도구를 사용해
작업을 수행하는 애플리케이션입니다. MCP <strong>호스트</strong> 는 에이전트를 실행하고, MCP <strong>클라이언트</strong> 는 에이전트를
<strong>서버</strong>, 에 연결합니다. 서버는 도구 같은 기능을 제공합니다. 도구는
작업을 수행하고, 리소스는 데이터를 제공하며, 프롬프트는 재사용 가능한 메시지 템플릿을 제공합니다.
배포 <strong>배포</strong> 는 공급자에서 모델에 부여한 인스턴스 이름입니다.
예를 들어, 브라우저 실습의 Python 에이전트는 호스트이고, `mcp.Client` 는
클라이언트이며, 브라우저 어댑터는 서버입니다.
**stdio** 는 표준 입력과 출력을 통해 로컬 클라이언트와 서버를 연결합니다.
Streamable HTTP는 대신 HTTP 요청을 사용합니다. `127.0.0.1` 는 현재
컴퓨터의 루프백 주소이지, 공용 네트워크 주소가 아닙니다.

## 학습 경로

| 실습 | 학습 내용 | 실행 가능한 샘플 |
| --- | --- | --- |
| [1: 모델 및 에이전트 살펴보기](lab1/README.md) | 배포를 비교하고, 프롬프트를 설계하며, 호스트와/클라이언트/서버의 경계를 파악합니다. | UI만 사용하는 이 연습에는 MCP 서버가 없습니다 |
| [2: 브라우저 에이전트 연결하기](lab2/README.md) | 도구를 검색하고, Chromium을 자동화하며, 도구 호출을 모델 공급자 형식으로 변환합니다. | [브라우저 어댑터 및 에이전트](lab2/code/README.md) |
| [3: 날씨 서버 구축하기](lab3/README.md) | 형식이 지정된 도구, 리소스, 프롬프트를 제공하고 stdio 및 HTTP를 디버그합니다. | [날씨 샘플](lab3/code/weather_mcp/README.md) |
| [4: 개발 워크플로 자동화하기](lab4/README.md) | GitHub 복제 및 편집기 실행을 승인하고, 외부 쓰기 없이 테스트합니다. | [Git/편집기 샘플](lab4/code/github_mcp_server/README.md) |

기존 [워크숍 동영상](https://youtu.be/r34Csn3rkeQ) 과 스크린샷은
이 마이그레이션 이전 자료입니다. 오래된 Toolkit 템플릿 파일을
재구성하지 말고, 체크인된 코드와 명령을 사용하세요.

## 버전 및 사전 요구 사항

재현 가능한 기준 버전은 CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, 이며 Inspector는 선택 사항입니다. **2.18.0** Node.js **26.14.0 LTS**.
모델 공급자 및 브라우저 라이브러리의 고정 버전은 사용 가능한 것으로 테스트한 버전이지,
현재 공개된 최신 패키지라는 뜻은 아닙니다.

먼저 Python과 Git을 설치하세요. 시각적 실습을 위해 VS Code,
Python 및 Python Debugger 확장도 설치하고
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
을 설치하세요. GitHub Copilot은 선택 사항입니다. 기본 브라우저 및
날씨/흐름이나 자동화된 테스트에는 Azure 리소스나 자격 증명이 필요하지 않습니다.

**Microsoft Foundry** 가 현재 제품 이름입니다. Toolkit UI의 레이블과
공급자 사용 가능 여부는 확장 버전과 계정에 따라 다릅니다. 모델
배포 이름은 사용자의 리소스에 속합니다. 오래된 스크린샷에 나온 모델 이름으로
대체하지 마세요. 선택 사항인 에이전트는 다음을 사용합니다.
[Microsoft Foundry Models의 Azure OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
를 `/openai/v1/`사용하며, 사용 중단된 GitHub Models 엔드포인트나 오래된 프리뷰 API는 사용하지 않습니다.

## 전체 모듈 설치 및 테스트

이 디렉터리에서 다음 PowerShell 명령을 실행하세요. 가상 환경 경로를 짧게 지정하면
Windows의 기존 최대 경로 길이 제한을 피할 수 있습니다. `pywin32` 종속성을 설치합니다.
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

테스트가 실행되고 실패 항목은 없어야 합니다. 에이전트를 기본 설정으로 실행하면
Chromium이 시작되어 포함된 페이지로 이동하고 `resultType: "complete"` 를 출력합니다. 값은
`structuredContent.title` 와 동일합니다. `MCP browser lesson`모델을 호출하지는 않습니다.
macOS 및/Linux에서는 `python3`를 사용하고, `/tmp/mcp10-env`같은 짧은 경로를 지정하며,
해당 `bin/python`환경에서 실행하세요. Playwright의 Linux 시스템 사전 요구 사항을 설치해야 할 수도 있습니다.
`python -m playwright install --with-deps chromium`.

커밋된 잠금 파일에는 종속성의 정확한 버전과 해시가 기록되어 있습니다. pip 대신
uv를 설치할 수도 있습니다. **0.13.10** 그런 다음 다음 명령을 실행하세요:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

이 강의는 설치된 Python 배포 패키지가 아니라 소스에서 실행하는 강의입니다. 패키지
호스트를 사용할 수 없으면 승인된 미러를 사용하거나 TLS
문제를 해결하세요. 인증서 검증을 비활성화하지 마세요. 자세한 내용은
[Inspector 설정](inspector/README.md) 에서 선택적 소스 빌드 경로를 확인하세요.

### 종속성 변경

다음을 `pyproject.toml`, `uv.lock`및 `requirements.lock` 와 함께 동기화하세요. 의도적으로
종속성을 변경한 뒤에는 문서에 지정된 uv 버전을 사용해 이 디렉터리에서
두 잠금 파일을 다시 생성하세요:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

필요한 경우 위의 버전 기준을 업데이트하세요. Sample 검증 워크플로는 매니페스트가
및 `uv.lock` 와 일치하고 해시 검증된
요구 사항이 고정된 내보내기 파일과 일치하는지 확인합니다. 그런 다음 문서화된 두 설치
경로를 각각 별도의 깨끗한 환경에서 테스트합니다. 여기에는 로컬 HTTP 클라이언트/서버
테스트와 브라우저 에이전트의 기본 로컬 페이지 흐름도 포함됩니다. 이러한 검사는
선택적 라이브 모델 액세스, Azure 로그인 또는 외부 GitHub 쓰기를 검증하지 않습니다.

## 연결 방식 이해하기

이 예시에서 검색을 통해 클라이언트는 서버의 ID, 지원되는 버전, 기능을 알아낼 수 있습니다.
클라이언트는
`Client(..., mode="2026-07-28")` 를 사용한 다음
`client.session.send_discover("2026-07-28")`을 수행하고, 형식이 지정된 응답을 검증한
후 이를 채택합니다. 이렇게 하면 명시적 버전 모드에서 채워지는 합성 검색 캐시를 우회합니다.
광고된 버전을 확인하며, 절대로
로 대체하지 않습니다. `initialize`SDK 2.3.0은 요청별 버전, 클라이언트 기능, ID
메타데이터, HTTP `Mcp-Method`/`Mcp-Name` 헤더, 서버 ID,
캐시 힌트 및 `resultType`를 처리합니다. 각 HTTP 요청은 독립적이며,
예시에서는 `Mcp-Session-Id`, 재개 가능한 SSE 또는 암묵적인 연결 상태를 사용하지 않습니다.

테스트는 도구, 리소스, 프롬프트에 대한 SDK 경로를 실행합니다. 테스트에는
합성 날씨 데이터, 임시 로컬 Git 저장소, 캡처된 편집기
호출 및 시뮬레이션된 공급자 응답이 사용됩니다. GitHub
저장소를 만들거나, 편집기를 열거나, Azure에 배포하거나, 모델 비용이 발생하지 않습니다.

## 안전하게 연결하고 배포하기

데스크톱 도구에는 stdio를 우선 사용하세요. HTTP는 다음 주소에만 바인딩됩니다: `127.0.0.1`; Host/Origin
허용 목록이 활성화되어 있습니다. 클라우드에서 호스팅되는 에이전트는 로컬 루프백
주소에 접근할 수 없습니다. 실습의 HTTP 서버에는 인증이 없으므로 프로덕션
서비스로 사용할 수 없습니다. 공개 터널을 통해 노출하거나 바인딩 주소를
로 `0.0.0.0` 바꾸는 식으로 편법을 쓰지 마세요.

프로덕션 환경에서는 TLS, 대상이 제한된 토큰을 사용하는 MCP 인증,
사용자별 도구 권한, 명시적인 Origin 허용 목록, 할당량, 시간 초과,
격리된 작업자를 구현하세요. 공급자 자격 증명을 MCP 서버에 전달하거나
서버/페이지의 텍스트를 변경 작업을 수행할 권한으로 받아들이지 마세요. 배포 전에
[MCP 보안 모범 사례](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
를 검토하세요.

## 문제 해결

- 이 `python --version` 3.13.17이 아니면 해당 버전을 설치하고 잠금 파일을 설치하기 전에
  환경을 다시 만드세요.
- Chromium이 설치되지 않았다면 `playwright install chromium` 명령을
  에이전트 실행에 사용한 것과 동일한 `$python` 인터프리터로 다시 실행하세요.
- 포트 3001이 이미 사용 중이면 다음 서버를 시작하기 전에 다른 서버를 중지하거나
  를 설정하고 `PORT` 클라이언트 URL을 업데이트하세요.
- 가 `server/discover` 시간 초과되면 Python 버전, 환경,
  서버 오류를 확인하세요. 검색이 완료되기 전까지 실행은 성공한 것이 아닙니다.
- 픽스처를 사용하는 테스트만으로 실제 공급자, GitHub 복제 또는
  데스크톱 호스트가 작동한다고 볼 수는 없습니다. 각 실습의 선택적 라이브 단계를 별도로 따르세요.

## 다음 단계

다음부터 시작하세요: [실습 1](lab1/README.md). 실습 4를 마친 다음에는
[모듈 11: MCP 서버 실습](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->