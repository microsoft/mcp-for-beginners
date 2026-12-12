# GitHub 워크플로 MCP 서버

Git 복제와 편집기 실행에 필요한 명시적 승인을 알아봅니다.
이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython 사용 **3.13.17**, MCP SDK **2.3.0**, 선택적 debugpy **1.8.22**,
및 선택적 Inspector **2.18.0**. 이러한 로컬 교육용 도구는
인증된 프로덕션 서비스가 아닙니다.

이 자료는 다음의 실행 가능한 동반 자료입니다 [실습 4](../../README.md). 서버는
두 가지 도구를 제공하지만, 운영자가 부작용을 명시적으로 승인해야 합니다.
허용 목록은 운영자가 허용하는 저장소 URL의 집합입니다.

## 설치 및 실행

이 디렉터리에서 PowerShell을 사용해 실행합니다:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

엔드포인트는 `http://127.0.0.1:3001/mcp`입니다. stdio 클라이언트는 동일한
인터프리터와 `src\__init__.py stdio`을 사용합니다. 두 도구가 즉시 나열되지만,
운영자가 권한을 구성하기 전까지 부작용은 거부됩니다.
작업을 마치면 Ctrl+C를 눌러 HTTP 서버를 중지합니다.

uv를 사용할 때는 `UV_PROJECT_ENVIRONMENT` 다음과 같이 짧은 전용 경로로 설정합니다
`$env:TEMP\mcp10-github-uv`. 커밋된 전이적 의존성 해결 결과를 사용하려면
`uv sync --frozen --extra dev
--python 3.13.17`을 실행한 다음 `uv run --frozen python src/__init__.py http`.
참고하세요 [모듈의 설정 및 플랫폼 참고 사항](../../../README.md#install-and-test-the-complete-module).

## 특정 워크플로 승인하기

환경을 변경하기 전에 리스너를 중지합니다. 자신의 터미널에서
교육 과정 체크아웃이 아닌, 이미 존재하는 전용 작업 공간을 선택합니다.
읽기 권한이 있는 HTTPS GitHub 저장소를 사용합니다:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

먼저 직접 만듭니다 `C:\mcp-workshop` ; 서버가 작업 공간을 대신 선택해 주지는 않습니다
macOS/Linux에서는 기본 VS Code 실행 파일의 절대 경로를 사용하고,
은 셸 래퍼입니다. Insiders는 `MCP_VSCODE_INSIDERS_EXE` 을 사용하고
`use_insiders: true` 도구 인수를 사용합니다.

| 도구 | 인수 | 성공 시 반환되는 구조화된 결과 |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | 폴더 및 URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | 폴더 및 편집기 |

복제할 때는 허용 목록에 정확히 등록된 URL과 새 상대 대상 폴더를 사용합니다.
편집기를 실행하려면 기존 상대 폴더와 선택적 `use_insiders`.
승인된 저장소 URL은 여러 개를 쉼표로 구분해 지정할 수 있습니다. 와일드카드,
URL에 포함된 자격 증명, 로컬 Git URL 또는 임의 호스트는 허용되지 않습니다.
하위 모듈은 재귀적으로 복제되지 않습니다. 폴더 인수는 작업 공간 내부로 엄격하게
확인되어야 합니다. 신뢰할 수 없는 로컬 사용자에게 해당 작업 공간에 대한 쓰기 권한을 부여하지 마세요
. 경로 검사는 동시 파일 시스템 변경으로부터 보호하는 샌드박스가 아닙니다.

먼저
[공유 Inspector 안내](../../../inspector/README.md)를 사용해 도구 검색 및 거부 동작을 테스트합니다. 실제 복제에는
운영자 승인과 네트워크 액세스가 필요합니다. 편집기
실행을 확인하는 도구 결과만으로 GUI가 표시되었거나 프로젝트를 신뢰할 수 있다는 뜻은 아닙니다.
복제한 코드를 검토하고 VS Code 작업 영역 신뢰를 사용한 후 확장 프로그램을 활성화하고,
작업 또는 프로젝트 스크립트를 실행하세요.

## 디버그 및 테스트

리스너를 중지한 후 debugpy로 서버를 실행합니다:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

VS Code에서 환경을 선택하고 Python Debugger를 포트 5678에 연결합니다.
MCP 클라이언트를 별도로 연결합니다. 자동 Toolkit 실행 프로필은 없습니다.

외부 GitHub 또는 데스크톱 작업 없이 도구를 실행해 보려면
[모듈 루트 검증 환경](../../../README.md#install-and-test-the-complete-module).
모듈 디렉터리에서 실행합니다:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

테스트에서는 임시 Git 저장소, 캡처된 편집기 프로세스, 실제 MCP 도구
디스패치를 사용합니다. GitHub에서 복제하거나 교육 과정 체크아웃을 수정하거나
실제 편집기를 실행하지 않습니다.

## 배포 경계

HTTP는 loopback 주소에 바인딩되며 정확한 Host/및 Origin 허용 목록을 사용합니다. 변경하려면 `PORT` 로 설정하고
모든 클라이언트 URL을 업데이트합니다. 인증되지 않은 리스너를 공개하지 마세요.
데스크톱 애플리케이션에는 stdio를 우선 사용하세요. 프로덕션 환경에서 사용하려면
[승인 및 격리 제어가 필요합니다](../../../README.md#connect-and-deploy-safely)
. 이러한 제어는 모듈 개요에 설명되어 있습니다.

## 문제 해결

- 복제가 거부되면 URL이 다음 항목과 정확히 일치하는지 확인하세요
  `MCP_ALLOWED_REPOSITORIES`, 그리고 `MCP_WORKSPACE` 이 존재하는지 확인하세요. 환경 변수를 변경한 후
  서버를 다시 시작하세요.
- 대상이 이미 있으면 다른 상대 폴더를 선택하세요. 시간 초과가 발생하면
  부분적으로 생성된 대상이 있는지 살펴본 후 다시 시도하세요.
- 편집기 실행이 거부되면 승인을 확인하고, `MCP_ALLOW_EDITOR`,
  기본 실행 파일 경로와 폴더가 존재하는지 확인하세요. 실행을 시도했다는 사실만으로
  편집기 창이 열렸다고 볼 수는 없습니다.
- 포트 3001이 사용 중이면 다른 리스너를 중지하거나 `PORT` 로 설정한 후
  클라이언트 URL을 업데이트하세요.

돌아가기: [실습 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->