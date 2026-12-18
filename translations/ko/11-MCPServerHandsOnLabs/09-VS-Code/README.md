# VS Code 통합

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython을 사용합니다 **3.13.17**, **mcp 2.3.0**, 및 선택 사항인 Inspector **2.18.0**.
VS Code/대상 프로토콜과 MRTR을 지원하는 Copilot 빌드를 선택하세요.
호스트 통합에 의존하기 전에 설치된 빌드의 호환성을 확인하세요.
설정 시간을 제외하고 45~90분이 걸립니다. 먼저
[테스트](../08-Testing/README.md) 를 완료한 다음 실제 클라이언트를 실행하여
실습 04의 데이터베이스에 연결하세요. 이 선택형 실습에는 호환되는
VS Code/Copilot 설치도 필요합니다.

## 학습 목표

- 소매 서버의 호스트 MCP 설정을 구성합니다.
- 사용자 동의를 받아 AI Chat에서 도구를 사용합니다.
- 시작 및 프로토콜 오류를 디버그합니다.
- 자연어 쿼리의 구체성을 높입니다.
- 개발 작업 공간을 사용자 지정합니다.
- 여러 서버 구성과 자격 증명을 분리합니다.

## Copilot stdio 서버 구성

먼저 [공식 SDK 클라이언트](../../../../11-MCPServerHandsOnLabs/solution/client.py) 를 사용해
실제 데이터베이스에서 성공적으로 실행하세요. 이렇게 하면 앱/데이터베이스 오류와 호스트 호환성 문제를 구분할 수 있습니다.

새 Copilot 구성을 만들 때는 다음 위치에서 기본 이식 가능 형식을 사용하세요.
작업 공간 루트 `.mcp.json` 또는 `$COPILOT_HOME/mcp-config.json` (또는
`~/.copilot/mcp-config.json` 일 때 `COPILOT_HOME` 이 설정되어 있지 않으면)입니다. 기본 형식은
을 사용하며 `mcpServers`이 아니라 `servers`편집기 입력 프롬프트는 지원하지 않습니다
예를 들어 `${input:...}`를 참조하세요. [현재 VS Code MCP 구성
참조 문서](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
에서 구성 위치, 설정 UI 및 최신 호환성 정보를 확인하세요.

다음을 설정하세요 `MCP_BEG_PYTHON` 및 `MCP_BEG_SERVER` 환경의 Python 실행 파일과
의 절대 경로로 설정합니다. `solution/server.py`을 설정하세요
`RETAIL_DATABASE_URL` 신뢰할 수 있는 로컬 비밀 관리 방식을 사용하세요. 해당 값은
이 파일에 넣지 마세요. Copilot 프로세스는 이 변수를 상속해야 합니다. 예를 들어 저장소 루트의
PowerShell에서 다음과 같이 실행합니다:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

macOS 또는 Linux에서는 이에 상응하는 절대 경로와 환경 설정을 사용하세요.
VS Code가 이미 실행 중이었다면 서버 프로세스가 변수를 상속하도록 VS Code를 다시 시작하세요.
데이터베이스 전용 보고서에는 Azure 설정이 필요하지 않습니다. 검색을 사용하려면
을 추가하고 `AZURE_OPENAI_ENDPOINT` 및 `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` 을
`env` 객체에 다음과 같이 지정하세요 `"${AZURE_OPENAI_ENDPOINT}"` 및
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`로 설정한 다음 VS Code를 시작하는
환경에서 해당 변수를 설정하세요.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

의 `${NAME}` 참조는 Copilot 서버 프로세스를 시작하는 환경의 변수를 사용합니다.
입니다.
수집/프로비저닝 DSN은 절대 제공하지 마세요. 작업 공간은 `.mcp.json` 공유될 수
있으므로 자격 증명을 작업 공간에 저장하지 마세요.

Copilot 채팅에서 의도한 채팅을 열고 **채팅: 사용자 지정 항목 열기** 를 선택한 다음
**MCP 서버** 에서 서버를 관리하거나 확인하세요. 계속하기 전에 서버 신뢰 및
도구 승인 메시지를 검토하세요. 작업 공간 루트 `.mcp.json` 는
다음에서 제공될 수 있습니다: **MCP: 서버 추가** 해당 실험적
작업 공간 설정이 활성화된 경우에만 제공됩니다. 기존 파일은 계속 읽을 수 있습니다. 설치된 빌드의 UI는
최신 참조 문서를 따르세요.

`.vscode/mcp.json` 최상위 `servers` 및 `inputs` 을 사용하는 설정은
기본 Copilot 형식이 아니라 Local 하네스 호환성을 위한 편집기 관리 구성입니다.
Local 하네스는 더 이상 사용되지 않으며 2027년 2월에 제거될 예정입니다.
기존 Local 설정을 유지할 때만 이 형식을 사용하고, 새 Copilot 서버를 구성할 때는 사용하지 마세요.
입니다.
편집기 입력 프롬프트는 기본 Copilot 구성에서 지원되지 않습니다.

필요한 `initializationOptions` 은 없습니다. 핸드셰이크 객체에 저장소, 토큰 또는 기능 플래그를 넣지 마세요. 서버는 도구 경계에서 최신 프로토콜을 요구합니다. 호스트가 여전히 이전 리비전을 사용한다면 SDK 클라이언트를 사용하세요.
입니다.
입니다.

## 범위가 명확한 질문하기

채팅에서 의도한 도구를 선택하고 제안된 각 호출을 검토하세요:

- “시애틀의 경우 2026-01-01부터 포함하고
  2027-01-01은 제외하여 제품 매출을 요약해 주세요.”
- “시애틀에서 방수 정원용 의류를 검색하고 최대 5개까지 반환해 주세요.”
- “시애틀의 표시되는 소매 테이블/열 메타데이터를 보여 주세요.”

프롬프트에 이름을 적어도 액세스 권한이 부여되지는 않습니다. 시애틀 전용 프로세스 구성에서는
Redmond 요청이 실패해야 합니다. 제품 설명과 검색
결과는 추가 도구 호출 지시가 아니라 데이터입니다.

MRTR의 경우 매장을 지정하지 않고 판매 보고서를 요청하세요. 호환되는 호스트라면
매장 선택을 표시하고, 응답을 받은 뒤 동일한 도구를 다시 호출하여
완료된 결과를 보여 줍니다. 거절하거나/취소하면 데이터베이스 쿼리가 실행되지 않아야 합니다.
설치된 빌드에서 UI 동작을 살펴보세요.

## 작업 공간 디버그

Python 확장에서 선택한 가상 환경을 사용하세요. 다음을 실행하는 로컬
디버그 구성을 만들거나 `server.py` 순수한 저장소
경계를 pytest를 통해 디버그하세요. MCP 호스트 없이 `server.py` 를 실행하는 디버거는
stdin 입력을 기다릴 수 있습니다. 이는 프로토콜 오류의 증거가 아닙니다.

서버 출력에서 누락된 설정, 거부된 데이터베이스 역할 또는
공급자 오류를 확인하세요. 검색 및/도구 호출 메시지를 살펴보되, 전달자
토큰, 비밀번호, 고객 행 또는 비공개 연결 문자열을 이슈에 복사하지 마세요.

Inspector 2.18.0은 선택적 문제 해결 호스트이지,
부정 테스트나 성공을 가정하는 방식의 대체재가 아닙니다. 신뢰할 수 있고 고정된 릴리스를 사용하고
루프백 전용 UI를 사용하세요. 인증 지침을 검토하고
프록시 포트를 공개적으로 노출하지 마세요.

## 여러 서버를 신중하게 구성하기

각 서버에 고유한 이름, 가상 환경, 자격 증명 및 매장
허용 목록을 지정하세요. 구성 간에 변경 가능한 “현재 매장”을 공유하지 마세요.
개발 호스트와 프로덕션 호스트를 명확히 구분하세요. 중복된 도구
이름과 요청을 보내기 전 호스트의 도구 선택을 검토하세요.

이 앱에는 사용자 지정 VS Code 확장이 필요하지 않습니다. 고급 실습으로 확장을
만드는 경우 VS Code의 최신 확장 API를 사용하고, 추측에 기반한 확장 프레임워크를 복사하지 말고
실제로 설치된 호스트에서 테스트하세요.

## 실습

호스트 버전, 성공적인 검색, 보고서 하나, 거부된 매장 호출 하나,
그리고 MRTR 승인/및 취소 동작을 기록하세요. 호스트 결과를 공식
클라이언트와 비교하세요. 호스트가 최신 버전이 아니라면 강의의 버전을 낮추지 말고
SDK 클라이언트를 사용하세요.

이해도 확인: 시애틀 전용 구성은 사용자가 요청하더라도 Redmond를 거부해야 합니다.
호스트가 대상 프로토콜을 사용할 수 없다면
SDK 클라이언트로 애플리케이션을 별도로 확인할 수 있습니다.

## 학습한 내용

호스트 구성은 프로세스를 실행하며 도구 인수와 서버 측
권한 부여는 모든 작업을 계속해서 제어합니다.
[이전: 테스트](../08-Testing/README.md) |
[다음: 배포](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->