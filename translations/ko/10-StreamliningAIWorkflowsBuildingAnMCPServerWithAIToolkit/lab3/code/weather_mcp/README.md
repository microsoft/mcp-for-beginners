# 날씨 MCP 서버

형식이 지정된 도구, 리소스, 프롬프트를 알아보세요.
이 실습의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython을 사용하세요 **3.13.17**, MCP SDK **2.3.0**, 선택 사항인 debugpy **1.8.22**,
및 선택 사항인 Inspector **2.18.0**. 날씨 데이터는 결정론적 픽스처이며
실시간 예보가 아닙니다. 외부 날씨 계정은 필요하지 않습니다.

이 실습은 다음의 실행 가능한 동반 자료입니다. [실습 3](../../README.md). 도구는
날씨 조회를 실행하고, 리소스는 픽스처를 설명하며, 프롬프트는 모델에 제공할
재사용 가능한 요청을 제공합니다.

## 설치 및 실행

PowerShell에서 이 디렉터리로 이동한 뒤 다음을 실행하세요:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

서버를 계속 실행 상태로 두세요. 엔드포인트는 `http://127.0.0.1:3001/mcp`.
대신 stdio를 사용하려면 `& $python .\src\__init__.py stdio` 을 통해 실행하세요. MCP
클라이언트를 사용하세요. stdout은 프로토콜 메시지 전용입니다. HTTP 서버를 종료하려면
작업을 마쳤을 때 Ctrl+C를 누르세요.

uv를 사용하려면 `UV_PROJECT_ENVIRONMENT` 다음과 같이 짧고 전용인 경로로 설정하세요:
`$env:TEMP\mcp10-weather-uv`. 커밋된 전이적 종속성 해결 결과를 사용하려면 다음을 실행하세요:
`uv sync --frozen --extra dev
--python 3.13.17`, 그런 다음 `uv run --frozen python src/__init__.py http`.
다음을 참조하세요: [모듈의 설정 및 플랫폼 참고 사항](../../../README.md#install-and-test-the-complete-module).

## 모든 기능 연습하기

다음 안내를 따르세요: [공유 Inspector 설정](../../../inspector/README.md) 대신
이전 Inspector 2.0 종속성 번들을 설치하지 마세요. 이는 선택 사항이며
서버의 런타임 종속성에 포함되지 않습니다.

| 작업 | 입력 | 예상 결과 |
| --- | --- | --- |
| `server/discover` | 인수 없음 | 다음을 포함합니다: `2026-07-28` 및 서버 ID |
| `tools/list` | 인수 없음 | `get_weather` 입력 및 출력 스키마 포함 |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`, 합성 데이터 출처 |
| `resources/read` | `weather://guide` | 픽스처 데이터 설명 |
| `prompts/get` | `weather_report`, Seattle | 합성 데이터 관련 주의 사항 |

읽기 전에 리소스와 프롬프트를 나열하세요. 위치가 비어 있으면 다음을 반환합니다:
도구 결과에 `isError: true`가 포함됩니다. 리소스가 없으면 JSON-RPC 오류
`-32602`가 발생합니다. SDK는 필수 `resultType`, ID 메타데이터 및
캐시 힌트를 사용자 지정 프로토콜 직렬화 없이 제공합니다.

Agent Builder의 경우 로컬 Streamable HTTP 엔드포인트를 수동으로 추가하고
사용 가능한 배포를 직접 선택하세요. 별도의 `.aitk` 구성이나 자동
연결은 제공되지 않습니다. 클라우드에서 호스팅되는 에이전트는 루프백 서버에 접근할 수 없습니다.

## 디버그 및 테스트

기존 리스너를 중지하고 VS Code에서 이 환경을 선택한 다음 시작하세요:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

다음에 Python 디버거 연결: `127.0.0.1:5678`, 다음에 중단점을 설정하세요: `get_weather`,
그리고 Inspector를 별도로 연결하세요. 미리 구성된 복합 시작
프로필은 없습니다. 자동 검증을 수행하려면
[모듈 루트 테스트 환경](../../../README.md#install-and-test-the-complete-module),
을 설치한 다음 모듈 디렉터리에서 실행하세요:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

테스트는 실제 SDK를 통해 날씨 도구, 리소스, 프롬프트를 검증합니다.
시각적 디버깅 및 Agent Builder 연결은 대화형 확인이 필요합니다.

## HTTP를 안전하게 구성하기

설정하세요: `PORT` 시작 전에 다른 포트를 선택하려면 설정하고, 클라이언트 URL을 업데이트하세요.
서버는 해당 루프백 Host/Origin만 허용합니다. 서버에는
인증이 없습니다. 터널을 통해 공개하거나 공개 주소에 바인딩하지 마세요.
프로덕션 환경의 권한 부여, TLS, 격리 및 사용자별 권한은 다음을 참조하세요:
다음 [배포 경계](../../../README.md#connect-and-deploy-safely).

## 문제 해결

- 포트 3001이 사용 중이어서 리스너를 시작할 수 없다면 다른
  서버를 중지하거나 다음을 설정하고 `PORT` 클라이언트 URL을 업데이트하세요.
- Inspector가 연결되지 않으면 서버가 실행 중인지, 그리고
  루프백 URL에는 HTTP를, Python 명령에는 stdio를 선택했는지 확인하세요.
- 도구에서 유효하지 않은 위치라고 보고하면 비어 있지 않고 최대
  120자 이하인 문자열을 제공하세요. 리소스가 없으면 날씨 데이터가 아니라 프로토콜 오류가 발생합니다.

다음으로 돌아가기: [실습 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->