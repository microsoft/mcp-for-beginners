# VS Code 통합

이 단원은 다음을 대상으로 합니다. [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython을 사용하세요. **3.13.17**, **mcp 2.3.0**, 및 선택 사항인 Inspector **2.18.0**.
VS Code/대상 프로토콜과 MRTR을 지원하는 Copilot 빌드를 선택하세요.
호스트 통합에 의존하기 전에 설치된 빌드의 호환성을 확인하세요.
설정 시간은 제외하고 45~90분을 할애하세요.
[테스트](../08-Testing/README.md) 를 완료하고 실제 클라이언트를
실제 데이터베이스에 연결해 실행하세요. 이 선택 실습에도 호환되는
VS Code/Copilot 설치가 필요합니다.

## 학습 목표

- 리테일 서버의 호스트 MCP 설정을 구성합니다.
- 사용자 동의를 받아 AI Chat에서 도구를 사용합니다.
- 시작 및 프로토콜 오류를 디버그합니다.
- 자연어 쿼리의 구체성을 높입니다.
- 개발 워크스페이스를 사용자 지정합니다.
- 여러 서버 구성과 자격 증명을 분리합니다.

## Copilot stdio 서버 구성

먼저 [공식 SDK 클라이언트](../../../../11-MCPServerHandsOnLabs/solution/client.py) 를 사용하여
실제 데이터베이스에서 성공적으로 실행하세요. 그러면 앱 오류와/데이터베이스 오류를 호스트 호환성 문제와 구분할 수 있습니다.

새 Copilot 구성을 설정할 때는
워크스페이스 루트 `.mcp.json` 또는 `$COPILOT_HOME/mcp-config.json` (또는
`~/.copilot/mcp-config.json` 이 설정되지 않은 경우 `COPILOT_HOME` 이 설정되지 않았을 때). 네이티브 형식은
을 사용하며 `mcpServers`이 아니라 `servers`을 사용하고 편집기 입력
프롬프트(예: `${input:...}`)는 지원하지 않습니다. [현재 VS Code MCP 구성
참조 문서](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
에서 구성 위치, 설정 UI 및 최신 호환성 정보를 확인하세요.

다음을 설정하고 `MCP_BEG_PYTHON` 다음을 `MCP_BEG_SERVER` 환경의 Python 실행 파일과
의 절대 경로로 지정하세요. `solution/server.py`를 설정하세요.
`RETAIL_DATABASE_URL` 신뢰할 수 있는 로컬 비밀 관리 방식을 사용하세요. 해당 값은
이 파일에 넣지 마세요. Copilot 프로세스는 이 변수들을 상속해야 합니다. 예를 들어 저장소 루트의
PowerShell에서 다음과 같이 실행합니다.

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

macOS 또는 Linux에서는 이에 해당하는 절대 경로와 환경 설정을 사용하세요.
VS Code가 이미 실행 중이었다면 서버 프로세스가 변수를 상속하도록 VS Code를 다시 시작하세요.
데이터베이스만 사용하는 보고서에는 Azure 설정이 필요하지 않습니다. 검색을 사용하려면
를 추가하고 `AZURE_OPENAI_ENDPOINT` 를 `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` 객체에
`env` 로 지정한 다음 `"${AZURE_OPENAI_ENDPOINT}"` 로 설정하세요.
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`그런 다음 VS Code를 시작하는
환경에 해당 변수들을 설정하세요.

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
를 참조합니다.
수집용/프로비저닝 DSN은 절대 제공하지 마세요. 워크스페이스는 `.mcp.json` 공유될 수
있으므로 자격 증명을 워크스페이스에 두지 마세요.

의도한 Copilot 채팅에서 **채팅: 사용자 지정 열기** 를 선택한 다음
**MCP 서버** 에서 서버를 관리하거나 확인하세요. 계속하기 전에 서버 신뢰 및
도구 승인 메시지를 검토하세요. 워크스페이스 루트 `.mcp.json` 는
에 표시될 수 있습니다. **MCP: 서버 추가** 는 해당 실험적
워크스페이스 설정이 활성화된 경우에만 표시될 수 있습니다. 기존 파일은 계속 읽을 수 있습니다. 설치된 빌드의 UI에 대해서는
최신 참조 문서를 따르세요.

`.vscode/mcp.json` 최상위 `servers` 및 `inputs` 를 사용하는 구성은
네이티브 Copilot 형식이 아니라 Local 하네스 호환성을 위해 편집기에서 관리하는 구성입니다.
Local 하네스는 더 이상 사용되지 않으며 2027년 2월에 제거될 예정입니다.
이 형식은 기존 Local 설정을 유지하는 경우에만 사용하세요.
새 Copilot 서버를 구성하는 데는 사용하지 마세요.
네이티브 Copilot 구성은 편집기 입력 프롬프트를 지원하지 않습니다.

필요한 `initializationOptions` 은 없습니다. 핸드셰이크 객체에 스토어, 토큰 또는 기능 플래그를 넣지 마세요.
서버는 도구 경계에서 현재 프로토콜을 요구합니다. 호스트가 여전히 이전 버전으로 통신한다면 SDK 클라이언트를 사용하세요.
를 사용하세요.

## 범위를 한정해 질문하기

채팅에서 사용할 도구를 선택하고 제안된 호출을 하나씩 검토하세요.

- "Seattle의 제품 매출을 2026-01-01부터 포함하고
  2027-01-01은 제외하여 요약해 주세요."
- "Seattle에서 방수 정원용 의류를 검색하고, 최대 5개를 반환해 주세요."
- "Seattle의 리테일 테이블에서 표시되는/열 메타데이터를 보여 주세요."

프롬프트에 이름을 적는다고 액세스 권한이 생기지는 않습니다. Seattle 전용 프로세스 구성에서는
Redmond 요청이 실패해야 합니다. 제품 설명과 검색
결과는 데이터일 뿐이며 추가 도구를 호출하라는 지시가 아닙니다.

MRTR의 경우 스토어를 지정하지 않고 판매 보고서를 요청하세요. 호환되는 호스트라면
스토어 선택 항목을 표시하고, 답변을 사용해 같은 도구를 다시 호출한 다음
완료된 결과를 표시해야 합니다. 거부하거나/취소
를 선택해도 데이터베이스 쿼리가 실행되어서는 안 됩니다.

## 워크스페이스 디버그

Python 확장에서 선택한 가상 환경을 사용하세요. 다음을 실행하는 로컬
디버그 구성을 만들거나 `server.py` pytest를 통해 순수 저장소
경계를 디버그하세요. MCP 호스트 없이 `server.py` 를 실행하는 디버거는
stdin을 기다리기만 할 수 있습니다. 이는 프로토콜 오류의 증거가 아닙니다.

서버 출력에서 설정 누락, 데이터베이스 역할 거부 또는 공급자 오류를 확인하세요.
검색/도구 호출 메시지를 살펴보되, 전달자
토큰, 비밀번호, 고객 행 데이터 또는 비공개 연결 문자열을 이슈에 복사하지 마세요.

Inspector 2.18.0은 선택적인 문제 해결용 호스트이며,
부정 테스트를 대신하거나 성공을 보장하는 수단이 아닙니다. 신뢰할 수 있고 버전이 고정된 릴리스를 사용하고
루프백 전용 UI를 사용하세요. 인증 안내를 검토하고 프록시 포트를 공개적으로 노출하지 마세요.
에 유의하세요.

## 여러 서버를 신중하게 구성하기

각 서버에 서로 다른 이름, 가상 환경, 자격 증명 및 스토어
허용 목록을 지정하세요. 변경 가능한 "현재 스토어"를 여러 구성에서 공유하지 마세요.
개발 호스트와 운영 호스트를 눈에 띄게 분리하세요. 중복된 도구
이름과 요청 전 호스트의 도구 선택 항목을 검토하세요.

이 앱에는 사용자 지정 VS Code 확장이 필요하지 않습니다. 고급 실습으로 확장을
만드는 경우 VS Code의 최신 확장 API를 사용하고, 추측에 기반한 확장 프레임워크를 복사하는 대신
실제로 설치된 호스트에서 테스트하세요.

## 실습

호스트 버전, 성공적인 검색, 보고서 하나, 스토어 접근이 거부된
호출 하나, 그리고 MRTR의 수락/및 취소 동작을 기록하세요. 호스트 결과를 공식
클라이언트와 비교하세요. 호스트가 최신 상태가 아니라면 단원의 버전을 낮추는 대신
SDK 클라이언트를 사용하세요.

이해도 확인: 사용자가 Redmond를 요청하더라도 Seattle 전용 구성은 Redmond를 거부해야 합니다.
호스트가 대상 프로토콜을 사용할 수 없다면
SDK 클라이언트로 애플리케이션을 별도로 확인할 수 있습니다.

## 학습한 내용

호스트 구성은 프로세스를 시작하며, 도구 인수와 서버 측
권한 부여는 모든 작업을 계속해서 통제합니다.
[이전: 테스트](../08-Testing/README.md) |
[다음: 배포](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->