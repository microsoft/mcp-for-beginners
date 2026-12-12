# Foundry Toolbox로 호스팅 에이전트 만들기

**선택 사항 – 클라우드 필요.** 이 강의는 무료 초급 트랙에 포함되지 않습니다.

**5단계 · 고급 · 선택 사항.** **예상 소요 시간:** 60~90분,
클라우드 프로비저닝 시간 제외. **선수 조건:**
[Foundry Toolbox란?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(강의 3.16) 및
[Foundry 에이전트에 MCP 통합하기](../mcp-foundry-agent-integration/README.md)
(강의 5.13).

> [!WARNING]
> **Azure (유료 리소스 필요).** Azure 구독과
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> 툴박스가 포함된 프로젝트, 그리고 배포된 모델이 필요합니다. 이 리소스는 존재하는 동안 비용이 발생할 수 있습니다
> 있습니다. 무료 초급 트랙을 진행 중이라면 이 강의는 건너뛰세요.
> 이후 과정에서 이 강의에 의존하는 내용은 없습니다. 완료한 뒤에는
> [완료 후 정리](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> 이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**호스팅 엔드포인트 관련 참고 사항:** 이 목표는 이 과정의 로컬 코드 및
도구에 적용되며 Microsoft의 호스팅 서비스에는 적용되지 않습니다. 이 강의에서는 호스팅 Foundry Toolbox 엔드포인트가 어떤 MCP
개정판을 사용하는지 확인하지 않았으며, 이 과정에서 해당 엔드포인트를
대상으로 테스트하지도 않았습니다 `2026-07-28`. 여기의 샘플은 툴박스를
Microsoft 에이전트 라이브러리를 통해 호출하므로 프로토콜 버전을 출력하지 않습니다.
어떤 `2026-07-28` 동작에 의존하기 전에
[Foundry Toolbox 설명서](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
를 확인하고
[강의 3.16의 목록 스크립트](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
를 실행해 툴박스가 협상하는 버전을 출력하세요. 진행 상황은 다음에서 확인하세요
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 학습 내용

이 강의를 마치면 다음을 할 수 있습니다.

- Foundry 툴박스에서 도구를 가져오는 호스팅 에이전트를 Python 또는 .NET에서
  실행합니다.
- 이 `require_approval=always` 만으로는 도구 호출이 중단되지 않는다는 점을 보여 주고,
  호출자 측 승인 확인을 추가해 사용자에게 먼저 묻습니다.
- 에이전트를 하나의 툴박스 버전에 고정하고 승격이 어떻게 이루어지는지 설명합니다.
- 대규모 툴박스에서 도구 검색을 언제 활성화해야 하는지 설명합니다.
- 툴박스가 사용자를 대신해 다운스트림 도구에 로그인하는 방식을 설명합니다.

## Toolkit, Toolbox, bridge는 서로 다릅니다

**Foundry Toolkit** 은 다음을 위한 시작 코드를 생성할 수 있는 VS Code 확장입니다:
툴박스. **Foundry Toolbox** 는 이 강의에서 사용하는 관리형 MCP 엔드포인트입니다.
**MCP bridge** 는 [강의 5.13](../mcp-foundry-agent-integration/README.md) 에서 소개하는
사용자 코드가 에이전트에 MCP 도구를 전달하는 과정 패턴입니다. 다음을 참조하세요
[비교 표](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
와 용어집의 다음 항목:
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) 및
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## 샘플의 구성 방식

각 샘플에는 두 개의 프로그램이 있습니다.

- 에이전트 **호스팅 에이전트** 에서 Responses 프로토콜을 제공하는
  `http://localhost:8088`. MCP를 통해 툴박스에 연결하고
  Microsoft Entra 토큰을 사용하며 모델이 도구를 선택하게 합니다.
- 간단한 <strong>호출자</strong> 가 에이전트에 질문을 보냅니다. 에이전트가 실행 승인이 필요한
  도구를 실행하려 하면 호출자는 도구 이름과
  인수를 표시하고 실행 전에 `y/N` 사용자에게 묻습니다.

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*텍스트 대체 설명:* 사용자가 호출자에게 질문하면 호출자는 이를
호스팅 에이전트에 보냅니다. 에이전트는 툴박스의 도구를 나열합니다. 모델이 승인이 필요한
도구를 선택하면 에이전트는 도구를 호출하는 대신 승인 요청을 반환합니다.
호출자는 도구 이름과 인수를 표시하고 사용자에게 `y`.
승인 여부를 묻습니다. 사용자의 답변은 같은 대화로 다시 전송됩니다. 승인한 경우에만 에이전트가 도구를 호출하고, 그렇지 않으면 도구 없이 응답합니다.
그렇지 않으면 도구 없이 응답합니다.

| 언어 | 호스팅 에이전트 | 호출자 | 승인 확인 |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

설정 및 실행 단계는 다음에 있습니다: [Python README](python/README.md) 및
[.NET README](dotnet/README.md).

## 승인은 사용자 코드의 책임입니다

툴박스에서 도구를 `require_approval=always`
([구성 require_approval 으로 표시할 수 있습니다](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
이 설정은 <strong>메타데이터</strong>. 툴박스 MCP 엔드포인트는 <strong>차단하지</strong>
`tools/call` 않으므로 에이전트는 아무에게도 묻지 않고 해당 도구를 호출할 수 있습니다.
시스템 프롬프트에 "항상 먼저 물어보세요" 같은 문장을 넣어도
이를 강제할 수 없습니다. 에이전트를 실행하는 코드가 멈춰서 사용자에게 묻고
승인을 받은 경우에만 재개해야 합니다. 다음을 참조하세요
[도구 승인 강제](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

에이전트 프레임워크가 도움이 되지만, 승인 확인 자체를 수행하지는 않습니다.

- Python에서는 `FoundryToolbox` 을 설정하지 않으면 도구의 `require_approval` 메타데이터
  를 읽고 `approval_mode`값을 기준으로 해당 도구 호출을
  `mcp_approval_request`.
- .NET에서는 `AddFoundryToolboxes` 이 `always` 도구를 래핑하여 실행하는 대신
  승인 요청을 생성합니다.

두 프레임워크 모두 요청만 <strong>생성합니다</strong> . 여전히 누군가가 이를 사용자에게 보여 주고
응답을 보내야 합니다. 이 샘플에서는 호출자가 그 역할을 하며, 승인 여부는 테스트할 수 있는 작은 함수 하나에서 결정됩니다.
그 함수는 다음과 같습니다.

- 입력한 경우에만 승인합니다 `y` 또는 `yes`.
- 그 외에는 모두 <strong>거부합니다</strong> . 빈 줄도 포함됩니다.
- 다음의 경우 <strong>거부합니다</strong> 사용자에게 물을 사람이 없는 경우 (예를 들어 입력이 파이프로 전달되거나
  프로그램이 CI에서 실행되는 경우입니다).
- 또한 <strong>거부합니다</strong> 받지 않은 요청이나 도구 이름이 누락된 요청, 또는
  인수가 JSON 개체가 아닌 요청을 거부합니다.
- 응답은 일치하는 `mcp_approval_response` 와 함께
  `approval_request_id`같은 대화에서 전송됩니다. (`previous_response_id`).

Python (`approval.py`, 축약본; 전체 버전은 거부한 이유도 출력합니다):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) 도 동일한 규칙을 따릅니다. `ApprovalGate.Decide`.

> [!IMPORTANT]
> **응답 저장을 끄지 마세요.** 호스팅 에이전트는 각 대기 중인 승인 요청을 보관해 사용자의 응답과 연결할 수 있도록 합니다. 호출자가
> 를 보내면 Python 호스트는 해당 상태를 저장하지 않으므로 사용자의
> `"store": false`를 요청과 연결할 수 없습니다. 샘플에서는
> `mcp_approval_response` 을 설정하지 않습니다. `store`.

Learn에서는 `require_approval: never` 을 사용하도록 권장합니다. 단, 런타임이 일시 중지하고
응답을 수집한 뒤 재개할 수 있어야 합니다. 이 샘플은 그렇게 할 수 있으므로
`always`을 유지합니다. 이를 과정의 다른 승인 자료와 비교해 보세요.

- 다음의 승인 지침: [클라이언트에 LLM 추가하기](../../03-GettingStarted/03-llm-client/README.md).
- 형식이 지정된`yes` 승인: [강의 5.13](../mcp-foundry-agent-integration/README.md).
- [승인은 에이전트의 책임입니다](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  강의 3.16에서 설명합니다.
- 다음 [보안 모듈](../../02-Security/README.md).

## 툴박스 버전 고정하기

툴박스를 변경할 때마다 새로운 불변 <strong>버전</strong>
([툴박스 버전 관리](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
첫 번째 버전이 툴박스의 `default_version`가 됩니다. 이후 버전은
해당 버전을
[기본값으로 승격할 때까지 에이전트에 적용되지 않습니다](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

툴박스에는 엔드포인트가 두 개 있습니다
([툴박스 MCP 엔드포인트 가져오기](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| 역할 | 엔드포인트 | 동작 |
| --- | --- | --- |
| 사용자 | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | 항상 현재 버전을 제공합니다 `default_version` |
| 개발자 | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | 해당 버전만 제공합니다 |

용도에 맞는 엔드포인트 선택하기
([툴박스 엔드포인트 선택하기](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **기본 버전 따르기** (사용자 엔드포인트). 새 버전으로 승격하면
  재배포 없이 에이전트의 도구가 변경됩니다. 두 샘플 모두 기본적으로 이 방식을 사용합니다.
- **버전 고정하기** (개발자 엔드포인트). 에이전트의 도구는 설정을
  변경할 때까지 동일하게 유지됩니다. 버전을 승격하기 전에 테스트하거나
  에이전트별로 변경 사항을 순차적으로 배포할 때 사용하세요.

Python 샘플에서는 다음을 설정해 버전을 고정합니다. `TOOLBOX_ENDPOINT` 을
개발자 엔드포인트로 지정합니다. 이 값은 `TOOLBOX_NAME`보다 우선합니다. .NET 샘플은
을 `AddFoundryToolboxes` 툴박스 이름과 함께 사용합니다. 이 설정은 사용자 엔드포인트에 연결되어
기본 버전을 따릅니다.

## 대규모 툴박스에서 도구 찾기

툴박스에 도구가 많으면 모든 도구 설명을 모델에 전달하는 것은
컨텍스트를 낭비하고 잘못된 선택의 가능성을 높입니다.
[도구 검색](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
으로 이 문제를 해결할 수 있습니다. 툴박스에 `{"type": "toolbox_search"}` 를 추가하거나 Foundry Toolkit에서 **도구
검색** 을 선택하세요. 그러면 `tools/list` 툴박스의 도구를 숨기고
대신 두 개의 도우미 도구를 반환합니다
([도구 검색의 작동 방식](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` 은 자연어 `query` 와 선택적 `limit`
  (기본값 5, 최댓값 10) 을 받아 BM25로 순위를 매긴 가장 적합한 도구 정의를 반환합니다.
  BM25로 순위를 매깁니다.
- `call_tool` 은 검색된 도구를 이름으로 실행합니다.

Learn에서는 툴박스에 도구가 10~15개를 넘으면 도구 검색을 권장합니다. 중요한 도구를 쉽게 찾을 수 있도록
또는 `pin` 를 설정하거나 `additional_search_text` 도구에 설정하세요
([도구 검색 세부 조정](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

승인 절차는 계속 적용됩니다. 호출자의 확인 과정에서는 승인 요청의 <strong>실제</strong> 도구 이름과
인수를 확인할 수 있으므로 승인하기 전에 주의 깊게 살펴보세요.
`call_tool` 샘플은 도구 검색을 사용하기 위해 코드를 변경할 필요가 없습니다.

## 사용자를 대신해 로그인하기

에이전트는 항상 자체 Entra ID를 사용해 툴박스에 로그인합니다 (사용자의
개발자 자격 증명은 로컬에서 실행할 때 사용됩니다). 일부 다운스트림 도구는 또한
다음을 알아야 합니다 **어떤 사용자가** 요청하는지 말입니다. 예를 들어 해당 사용자의 메일이나
파일만 읽도록 하려는 경우입니다. 이 설정은 도구의 **프로젝트 연결에서**, 구성하며 에이전트
코드에서 구성하지 않습니다 ([Microsoft Entra 사용자 위임 구성](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

연결에 사용할 인증 유형 선택하기
([인증 유형 선택](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| 인증 유형 | 요청을 수행하는 주체 | 참고 사항 |
| --- | --- | --- |
| `UserEntraToken` | 사용자를 대신하는 Foundry 또는 에이전트 ID | 수신 에이전트 요청의 사용자 컨텍스트를 사용합니다 |
| `AgentOnBehalfOfUser` (**미리 보기**) | 사용자를 대신하는 에이전트 ID | 다음이 필요합니다 `AgentBlueprint` 엔드포인트 스키마 |
| `OAuth2` | 대화 중에 사용자가 도구에 로그인합니다 | 사용자가 별도의 OAuth 동의를 완료합니다 |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*텍스트 대체 설명:* 사용자가 클라이언트 앱에 로그인하면 앱이
요청을 호스팅 에이전트에 보냅니다. 에이전트는 자체 토큰과 요청의 호출 ID를 사용해 툴박스를 호출합니다.
툴박스는 도구의 연결을 조회하고 해당 사용자를 위한 위임 토큰을 받아
다운스트림 도구를 호출합니다. 도구는
해당 사용자가 볼 수 있는 데이터만 반환합니다.

다음 규칙을 기억하세요.

- 호스팅 에이전트 통합은 요청의 호출 ID를 툴박스에 전달해
  사용자가 (다음 `x-agent-foundry-call-id` 헤더를 사용할 수 있게 합니다). 호출 ID를 코드에 직접 넣거나 재사용하지 마세요
  다른 요청에서 가져온 값을 사용하지 마세요.
- [OpenAPI 도구는 OAuth ID 전달을 지원하지 않습니다](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  툴박스 안에서도 마찬가지입니다. 해당 도구에는 익명 인증, 키 기반 인증 또는 관리 ID
  인증을 사용하세요.
- 서로 다른 두 사용자로 테스트하여 각 사용자가 자신의 데이터만 볼 수 있는지 확인하세요.
  토큰이나 동의 링크를 로그에 기록하지 마세요.

관련 개념은 다음을 참조하세요
[사용자 위임 옵션](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
및
[에이전트를 툴박스에 연결하기](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## 미리 보기 기능

이러한 툴박스 기능은 **미리 보기**. 상태입니다. 변경될 수 있으며
일부 지역에서는 제공되지 않을 수 있습니다:

- <strong>스킬</strong> (**미리 보기**):
  [스킬](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **관리형 커넥터** (**미리 보기**): 기반 관리형 MCP 서버
  [커넥터 네임스페이스](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **장기 실행 작업** (**미리 보기**):
  [장기 실행 작업](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn에서는 이 기능을 MCP 사양과 연결합니다 `2025-11-25`. 이 과정에서는
  이를 대상으로 테스트하지 않았습니다 `2026-07-28`; 자세한 내용은
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** 인증 (**미리 보기**): 참조
  [사용자를 대신해 로그인](#sign-in-on-the-users-behalf).

샘플은 미리 보기 기능에 의존하지 않습니다.

## 샘플 실행

1. 도구를 하나 이상 포함하는 도구 상자를 만들거나 재사용합니다. 승인 검사가
   작동하는지 확인하려면 도구 하나를 표시하세요 `require_approval=always`. 다음을 따르세요
   [도구 상자 엔드포인트 가져오기](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   3.16과의 레슨에서.
2. 다음을 따르세요 [Python README](python/README.md) 또는
   [.NET README](dotnet/README.md) 설정하려면 `.env`, 에이전트를 시작하고 실행하세요
   호출자를.
3. 승인 도구가 필요한 질문을 합니다. 답변 `n` 먼저 한 뒤 도구가 실행되지 않는지 확인합니다. 그런 다음 다시 질문하고 답변하세요
   도구는 실행되지 않습니다. 그런 다음 다시 질문하고 답변하세요 `y`.
4. 오프라인 테스트를 실행합니다. Azure 없이 승인 규칙을 확인합니다.

## 다른 언어

Microsoft는 다음 언어용 도구 상자 통합만 유지 관리하므로 **Python 및 .NET** 만 지원합니다. 따라서 이
레슨에는 TypeScript, Java 또는 Rust 샘플이 포함되지 않습니다. 다른 언어를 사용하려면
일반 MCP Streamable HTTP 클라이언트, 자체 Entra 로그인 구현
`https://ai.azure.com/.default`및 호스팅 에이전트의 자체 구현이 필요합니다
런타임 계약
([호스팅 에이전트가 있는 도구 상자 사용](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
다른 언어용 샘플도 계획되어 있습니다. 현재
MCP 사양 `2026-07-28`을 대상으로 하는 테스트를 기다리고 있으며, 진행 상황은
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 완료 후 정리

만든 리소스를 삭제해 비용이 발생하지 않도록 합니다. 다음을 사용하세요
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 이상과 `microsoft.foundry` 확장):

1. 로컬 에이전트 중지 (Ctrl+C) 하고 파일을 삭제합니다. Python 호스트를 실행했다면 로컬 상태 폴더도 삭제할 수 있습니다 `.env`
   파일. Python 호스트를 실행했다면 로컬 상태 폴더도 삭제할 수 있습니다
   (`~/.agentserver/state_stores`또는 `AGENTSERVER_STATE_ROOT`).
2. 도구 상자를 삭제합니다. 삭제한 뒤에는 엔드포인트가 작동하지 않습니다:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   도구 상자가 다음 항목에 선언되어 있으면 `azure.yaml`, `azd deploy --all`
   다시 만들기 때문에 다음 항목에서도 제거하세요 `azure.yaml` 도.
3. 이 레슨만을 위해 만든 연결도 삭제합니다:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. 다음과 같은 경우 `azd` 이 레슨을 위해 Foundry 프로젝트를 만들었다면 다음을 실행하세요 `azd down` 에서
   해당 폴더. 프로젝트의 리소스 그룹과 그 안의 모든 항목이 영구적으로 삭제됩니다
   따라서 공유 프로젝트에서는 실행하지 마세요. 기존 프로젝트를 선택했다면
   기존 <strong>프로젝트를</strong> 선택한 경우, `azd down` 프로젝트와 해당 리소스 그룹은 그대로 유지하며
   배포한 호스팅 에이전트도 남겨 둡니다. 더 이상 필요하지 않은 리소스는 삭제하세요
   별도로 (예를 들어 Foundry 포털에서).
5. 이 레슨만을 위해 리소스 그룹을 만들었다면 대신
   Azure 포털에서 삭제할 수 있습니다.

참조 [리소스 정리](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## 문제 해결

| 증상 | 확인할 사항 |
| --- | --- |
| 설정 누락 오류와 함께 에이전트가 종료됨 | 복사 `.env.example` 를 `.env` 에 복사하고 모든 값을 입력합니다. |
| 도구 상자에서 HTTP 401 또는 403 오류 발생 | 다시 로그인하고 `az login`프로젝트에서 역할을 확인하세요. 자세한 내용은 다음을 참조하세요 [에이전트를 도구 상자에 인증](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| 에이전트가 시작되지만 도구가 없음 | 을 확인하고 기본 버전에 도구가 있는지 확인합니다. 자세한 내용은 다음을 참조하세요 `TOOLBOX_NAME` 및 기본 버전에 도구가 있는지 확인합니다. 자세한 내용은 다음을 참조하세요 [연결 문제 해결](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| 승인 프롬프트가 표시되지 않음 | 에이전트가 사용하는 버전에서 도구가 `require_approval=always` 로 표시되어 있지 않습니다. 버전을 확인하거나 고정하세요. |
| 승인 응답이 거부됨 | 호출자가 새 대화에서 응답을 보냈거나 저장소가 비활성화되어 있었습니다. 다음을 사용해 응답을 보내고 `previous_response_id` 를 `store` 로 설정하지 마세요. `false`. |
| 호출자가 묻지 않고 거부함 | 입력은 대화형이 아닙니다 (파이프 또는 CI)). 호출자를 터미널에서 실행하세요. |
| 그 외의 문제 | 참조 [레슨 3.16의 문제 해결](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) 및 [문제 해결](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). 지원 요청에 토큰을 절대 포함하지 마세요. |

## 이해도 확인

1. 도구가 `require_approval=always`로 표시되어 있습니다. 승인되지 않은 호출은 무엇으로 차단하나요?
   *코드입니다. 호출자가 사용자에게 묻고 명시적으로 예라고 답한 경우에만 승인합니다.
   도구 상자 엔드포인트는 호출을 차단하지 않습니다.*
2. 호출자가 터미널이 없는 CI에서 실행됩니다. 승인 검사는 어떻게 해야 하나요?
   *호출을 거부합니다.*
3. 도구 상자의 버전 3을 만들었지만 에이전트는 여전히 버전 2를 사용합니다. 이유는 무엇인가요?
   *버전 3이 기본 버전으로 승격되지 않았습니다. 버전을 승격하거나 에이전트가
   버전 3 개발자 엔드포인트를 사용하도록 고정하세요.*
4. 도구 검색은 언제 사용 설정해야 하나요? *도구 상자에 도구가 많을 때 (학습 내용에 따르면
   10~15개를 초과하면 권장됩니다).*

## 요약 및 다음 단계

Foundry 도구 상자에서 도구를 가져오는 호스팅 에이전트를 실행했고,
도구 상자가 이를 적용하지 않으므로 자체 코드에 승인 검사를 추가했습니다
`require_approval`. 또한 버전 고정, 대규모 도구 상자 검색,
사용자를 대신해 로그인하는 방법도 살펴봤습니다. 잊지 말고 [정리한 다음](#clean-up-when-you-finish),
다시 [고급 항목 개요로 돌아가세요](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->