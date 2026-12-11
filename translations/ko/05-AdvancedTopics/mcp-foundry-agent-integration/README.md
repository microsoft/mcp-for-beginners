# Microsoft Foundry 에이전트를 최신 MCP에 연결하기

이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python 사용 **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, 및 `openai` **3.44.0**, 다음 파일에 버전을 고정한
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5단계 · 고급 · 예상 소요 시간 60~120분**, 설정, 다운로드,
클라우드 프로비저닝은 제외합니다. 다음을 완료하세요: [모듈 09](../../09-CaseStudy/README.md)
및 [3단계 Entra 강의](../mcp-security-entra/README.md). 오프라인
테스트에는 Foundry 프로젝트가 필요하지 않지만, 라이브 브리지에는 필요합니다.
역할 기반 액세스 제어 (RBAC) 는 할당된 역할을 통해 권한을 부여합니다.

## 학습 목표

- 실제 MCP 서버를 검색하고 해당 도구를 Foundry 에이전트에서 사용할 수 있도록 합니다.
- 프로젝트 엔드포인트와 기존 모델 배포를 구성합니다.
- 공식 버전 고정 MCP 클라이언트를 통해 에이전트 함수 호출을 전달합니다.
- 승인을 요구하고, 원본 데이터를 보존하며, 도구 오류를 표시합니다.
- 애플리케이션이 생성한 대화와 에이전트 버전을 정리합니다.

## 호스트 측 브리지를 사용하는 이유

이 예제에서는 **Foundry 함수 도구와 공식 MCP 클라이언트**
를 사용해 도구를 오케스트레이션하고, 승인을 요청하고, 응답을 처리합니다. 이 예제는
호스팅된 기본 MCP 커넥터가 대상 버전을 지원한다고 가정하지 않습니다.

이 [브리지](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) 는 다음을 생성합니다: `PromptAgentDefinition` 다음을 사용해
`FunctionTool` MCP 서버에서 검색한 스키마를 사용합니다. 로컬 호스트는
승인된 함수 호출을 실행한 다음 `Client(..., mode="2026-07-28")`을 사용하고, 결과
`function_call_output` 항목을 Foundry Responses API를 통해 다시 전송합니다. 허용 목록에는
읽기 전용 `route_query` 도구만 포함됩니다.

Microsoft Foundry는 제품 이름이며 Python 패키지 이름은 그대로
`azure-ai-projects`입니다. 설치된 SDK는 `agents.create_version` 와
`get_openai_client()`를 사용하며, threads/가 아니라 이전 Persistent Agents API의 runs를 사용합니다.
각 Responses 요청에는 생성한 `AgentReference` 에 고정된
버전이 포함됩니다. 브리지는 미리 보기 전용 에이전트 엔드포인트를 사용하거나 다른 프로세스가 만든 최신 버전으로 조용히
전환하지 않습니다.

## 브리지, Toolkit, Toolbox 비교

이 강의의 브리지는 Microsoft 제품이 아니라 강의에서 사용하는 패턴입니다. 호스트
코드는 Foundry 에이전트에 MCP 도구를 함수 도구로 제공하고 각 호출을
승인합니다. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
는 다릅니다. Foundry 프로젝트에서 관리하는 MCP 엔드포인트입니다. Toolbox 도구에
다음과 같은 표시가 있으면 `require_approval=always` 차단하지 않으므로 `tools/call`에이전트 코드에서
이 브리지처럼 사용자에게 먼저 확인해야 합니다. Toolbox의
MCP 2026-07-28 **지원 여부는 테스트되지 않았습니다**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) 은
VS Code 확장입니다. 세 가지를 모두 비교하려면
[Toolkit, Toolbox, 브리지 비교](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## 브리지 실행

에이전트를 만들고 모델을 호출하면 요금이 발생할 수 있습니다. 권한이 있고
예산이 설정된 프로젝트를 사용하세요.

에서 `05-AdvancedTopics`버전이 고정된 요구 사항을 설치하고,
`az login`으로 로그인한 다음 **Foundry** 프로젝트에 표시된 엔드포인트를 사용하세요:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

필요한 프로젝트 및 모델 권한을 사용자 계정에 부여합니다. 모델,
도구 및 지역별 사용 가능 여부는 다를 수 있으므로, 고정된 지역 목록이나
하드코딩된 모델 이름에 의존하지 말고 프로젝트에서 확인하세요.

브리지는 다음을 실행합니다: [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) 로컬 stdio 하위 프로세스로 실행합니다. 요청된 각 도구에 대해 정확한 인수와
형식을 확인한 뒤
승인하세요. 그 밖의 입력은 모두 작업을 거부합니다. 에이전트는 `yes` 허용 목록을 확장할 수 없습니다. 반복은 최대 여섯 번의 응답 후 종료됩니다.
도구 결과에는 출처를 나타내는

필드가 보존됩니다. 출처 레이블은 `source` 외부 인용이 아닙니다. 대신 웹 검색을 사용할 때는 URL과 날짜를 보존하고
주장을 독립적으로 검증하세요. 도구 출력은 신뢰할 수 있는 지침이 아닙니다.
도구 출력은 신뢰할 수 있는 지침이 아닙니다.

## 노트북

동일한 브리지를 실행하려면 [Python 노트북](./mcp_support_python.ipynb) 을 사용하세요.
이 [오프라인 노트북](./mcp_support_local.ipynb) 에서는 Azure 자격 증명 없이 검색, 도구,
리소스, 프롬프트 및 MRTR을 연습합니다.

로컬 노트북에서는 Foundry를 호출하기 전에 연결과 도구 오케스트레이션의 경계를
학습합니다.

## 경계 테스트

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

테스트에서는 최신 Foundry SDK 모델 유형을 인스턴스화하고, 클라우드 클라이언트를 모의 처리하며,
강의 서버에 실제 최신 MCP 클라이언트로 연결합니다. 테스트 범위에는
승인 및 거부, 결과 제출, 알 수 없는 도구 거부, 정리가 포함됩니다.
프로그램은 자신이 만든 대화와 에이전트 버전만 삭제합니다.
정리 실패를 포함한 오류는 숨기지 않고 표시됩니다.

오프라인 테스트로는 라이브 Foundry 에이전트 생성, 모델 호출,
요금 청구 또는 Entra 권한 부여를 검증할 수 없습니다. 이를 위해서는 구성된 리소스와
자격 증명이 필요합니다. 테스트를 통해 호스팅 기본 MCP 어댑터의 호환성이
확인되는 것도 아닙니다. 브리지를 호스팅 MCP 도구로
대체하기 전에 검색, 버전 협상,
HTTP 라우팅, [다중 왕복 요청](../mcp-protocol-features/README.md#mrtr)
(MRTR)동작 및 권한 부여 동작을 검증하세요. MRTR을 사용하면 서버가 입력을 요청할 수 있으며,
클라이언트는 응답을 받은 뒤 작업을 다시 시도합니다.

## 배포 보안

stdio의 경우 공급자 자격 증명을 환경 변수나 관리 ID에서 가져오세요.
Foundry 토큰을 MCP 토큰으로 보내지 마세요. 원격 MCP 리소스에는 자체 대상 제한 자격 증명,
보호된 리소스 메타데이터 및
권한 확인이 필요합니다. 자세한 내용은 [Entra ID](../mcp-security-entra/README.md).
를 참조하세요. 제한 없는 사용자 지정 Authorization 헤더나 자동 승인을
편법으로 사용하지 마세요.

## 실습

허용 목록에 있는 픽스처 도구를 테스트된 검색 도구 중 하나로
[바꾸세요](../web-search-mcp/README.md). 스키마와 출처
URL을 보존하고, 승인을 요구하며, 거부된 호출과 속도 제한
실패를 테스트하는 항목을 추가하세요. 클라우드 실습은 권한과 예산이 확보된 프로젝트에서만 실행하세요.

## 확인 및 요약

모델의 도구 요청이 자동으로 도구를 실행하나요? 그렇지 않습니다. 브리지는
허용 목록을 확인하고 정확한 인수를 사용자가 승인하도록 요청합니다. 별도의
결과를 Foundry에 다시 보내고 자신이 만든 리소스를 정리합니다.

## 참고 자료

- [Foundry 함수 호출](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Foundry 프롬프트 에이전트](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 다음 단계

**이전:** [실시간 웹 검색](../mcp-realtimesearch/README.md) ·
**다음:** [컨텍스트 엔지니어링](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->