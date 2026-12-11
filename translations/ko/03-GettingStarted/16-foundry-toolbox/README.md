# Foundry Toolbox란 무엇인가요?

**선택 사항 – 클라우드 필요.** 이 강의는 무료 초급 과정에 포함되지 않습니다.

**수준:** 중급; 선택 사항. **예상 소요 시간:** 실습 단계는
도구 상자가 이미 있다면 15분, 읽기까지 포함하면 30~45분
입니다. **선수 학습:** [클라이언트 만들기](../02-client/README.md),
[서버 검사 및 디버그](../13-mcp-inspector/README.md)를 완료한 뒤
[Toolkit, Toolbox, bridge 비교](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**선택 학습 경로:** 이후 [서버 검사 및 디버그](../13-mcp-inspector/README.md);
학습 경로로 [돌아오세요](../README.md#your-learning-path).

> [!WARNING]
> **Azure 필요 (유료 리소스).** Azure 구독,
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> 프로젝트와 도구 상자, 배포된 모델이 필요합니다. 이러한 리소스가 존재하는 동안 비용이 발생할 수 있습니다
> 무료 초급 과정을 진행 중이라면 이 강의를 건너뛰세요
> 과정의 이후 내용은 이 강의에 의존하지 않습니다.

<!-- Separate callouts. -->

> 이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**호스팅 엔드포인트 관련 주의사항:** 이 기준은 이 과정의 로컬 코드와
도구에 적용되며, Microsoft의 호스팅 서비스에는 적용되지 않습니다. 이 강의에서는 호스팅 Foundry Toolbox 엔드포인트가 어떤 MCP
리비전을 사용하는지 확인하지 않으며, 과정에서도 해당 엔드포인트를
기준으로 테스트하지 않았습니다 `2026-07-28`. 어떤 `2026-07-28`
동작에 의존하기 전에
[Foundry Toolbox 설명서](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
와 클라이언트가 실제로 협상하는 프로토콜 버전을 확인하세요. 또한
[3단계 스크립트](#step-3-list-tools-with-python) 에서 해당 버전을 출력합니다. 진행 상황은
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 완료 후 정리하기

이 강의에서는 도구 상자에서 정보를 읽기만 하므로 리소스를 만들지 않습니다. 이 강의만을 위해
도구 상자나 프로젝트를 만들었다면 비용이 계속 발생하지 않도록 나중에 삭제하세요
다음 단계를 따르세요:

1. 셸에서 액세스 토큰 지우기 (참조: [1단계](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` PowerShell에서, 또는 `unset TOKEN` bash에서 실행합니다.
2. 다음 명령으로 도구 상자를 삭제하세요:
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 이상과 `microsoft.foundry` 확장)을 사용하거나,
   Foundry Toolkit의 Toolboxes 탭에서 삭제하세요:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   도구 상자를 삭제하면 해당 엔드포인트의 작동이 중지됩니다.
3. 이 강의만을 위해 리소스 그룹을 만들었다면 Azure 포털에서 리소스 그룹을 삭제하거나,
   프로젝트 폴더에서 다음 명령을 실행하세요 `azd down` 이 명령은 프로젝트 폴더에서 실행해야 합니다. 해당 폴더에서
   리소스 그룹을 만들었습니다. `azd down` 이 명령은 리소스 그룹의 모든 항목을 영구적으로 삭제하므로
   공유 프로젝트나 기존 프로젝트에는 실행하지 마세요. 자세한 내용은
   [리소스 정리](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## 학습 내용

이 강의를 마치면 다음을 할 수 있습니다:

- Foundry 도구 상자가 무엇인지, 어떤 유형의 도구를 묶을 수 있는지 설명합니다.
- 에이전트가 도구 상자에 연결되는 방식을 설명합니다.
- Microsoft Entra ID로 로그인하고 MCP Inspector와 Python MCP 클라이언트로 도구 상자의 도구를 나열합니다
  및 Python MCP 클라이언트를 사용합니다.
- 왜 `require_approval=always` 만으로는 도구 호출을 막을 수 없는지 설명합니다.

## Toolkit, Toolbox, bridge는 서로 다릅니다

**Foundry Toolkit** 은 VS Code 확장입니다. **Foundry Toolbox** 는 관리형
Foundry 프로젝트의 MCP 엔드포인트이며, 이 강의에서 다루는 내용입니다.
**MCP bridge** 는 [5.13강](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
에서 다루는 과정 패턴으로, 직접 작성한 코드가 MCP 도구를 에이전트에 전달합니다. 자세한 내용은
다음 [비교 표](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) 와
용어집 [을 참조하세요.](../../00-Introduction/glossary.md#foundry-toolbox).

## 도구 상자란 무엇인가요?

도구 상자 [은 Foundry가](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
하나의 MCP 호환 **엔드포인트
를 통해 제공하는 엄선된 도구 모음입니다.**. Foundry 프로젝트에서 한 번 만들면, 액세스 권한이 있는 모든 에이전트나 MCP 클라이언트가 해당 도구를 검색하고 사용할 수 있습니다. 각 도구의 자격 증명은
에이전트 코드가 아니라 프로젝트 연결에 저장됩니다.
입니다.

도구 상자를 변경할 때마다 변경할 수 없는 <strong>버전</strong>. 이 생성됩니다. 첫 번째 버전은
이 됩니다 `default_version`이후 버전은 에이전트에 표시되기 전에 승격해야 합니다
에 표시됩니다.

### 도구 상자에 포함할 수 있는 도구 유형

지원되는 도구 목록 [에 따르면](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
하나의 도구 상자에 다음을 조합할 수 있습니다:

- [MCP 서버](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  다음 포함: [커넥터 네임스페이스를 기반으로 하는 관리형 MCP 서버](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**미리 보기**)
- [OpenAPI 도구](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [에이전트 간 (A2A) 도구](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [웹 검색](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search)및 코드 인터프리터, 파일 검색, 브라우저
  자동화, Fabric IQ, Work IQ, 미리 알림 도구
- [도구 검색](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  다음 항목을 추가합니다: `tool_search` 및 `call_tool` 대규모 도구 상자를 위한 도우미
- [기술](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**미리 보기**)

다음과 같이 도구 상자에 포함할 수 없는 에이전트 도구도 있습니다:
[함수 호출](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
모든 도구 유형을 모든 지역이나 모든 모델에서 사용할 수 있는 것은 아닙니다.

## 도구 상자가 에이전트에 연결되는 방식

도구 상자는 Streamable HTTP를 통해 연결되는 MCP 서버입니다. 호출자는
범위에 대한 Microsoft Entra 전달자 토큰을 전송합니다 `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*텍스트 대체 설명:* 에이전트나 MCP 클라이언트가 Entra 토큰을 사용해 MCP 요청을 하나의 도구 상자 엔드포인트로 보냅니다. 도구 상자는 프로젝트 연결에 저장된 자격 증명을 사용하여 각 호출을 해당 MCP 서버, OpenAPI 도구, A2A 에이전트 또는 기본 제공 도구로 전달합니다.
합니다.
에이전트나 MCP 클라이언트가 Entra 토큰을 사용해 MCP 요청을 하나의 도구 상자 엔드포인트로 보냅니다. 도구 상자는 프로젝트 연결에 저장된 자격 증명을 사용하여 각 호출을 해당 MCP 서버, OpenAPI 도구, A2A 에이전트 또는 기본 제공 도구로 전달합니다.
합니다.

일반적인 연결 방법:

- **호스팅 에이전트** Microsoft에서 유지 관리하는
  [Python 및 .NET 통합](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (을 참조하세요. [호스팅 에이전트](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** 의 경우 [Foundry Toolbox를 LangChain과 함께 사용](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **모든 MCP 클라이언트**, 예: MCP Inspector 또는 이 강의의 Python 클라이언트
  로 도구 상자에서 제공하는 도구를 확인할 수 있습니다.

도구 상자에는 두 가지 [엔드포인트 패턴이 있습니다](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| 역할 | 엔드포인트 | 용도 |
| --- | --- | --- |
| 사용자 | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | 에이전트를 연결합니다. 항상 `default_version` |
| 개발자 | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | 승격 전에 특정 버전을 테스트합니다 |

`{project_endpoint}` 의 형태는 다음과 같습니다
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### 승인은 에이전트가 처리해야 합니다

도구 상자에서 도구를 `require_approval=always`로 표시할 수 있습니다. 엔드포인트는 **해당 도구에 대해
차단하지** `tools/call` 않습니다. 누군가의 승인을 요청하지 않고도 에이전트가 도구를 호출할 수 있습니다. 에이전트의 자체 코드에서 사용자에게 도구 이름과 인수를 보여 주고, 사용자의 승인을 기다린 다음에만 호출해야 합니다. 시스템 프롬프트만으로는 이를 강제할 수 없습니다. 자세한 내용은
해당 도구에 대해 누군가의 승인을 요청하지 않고도 에이전트가 도구를 호출할 수 있습니다. 에이전트의 자체 코드에서 사용자에게 도구 이름과 인수를 보여 주고, 사용자의 승인을 기다린 다음에만 호출해야 합니다. 시스템 프롬프트만으로는 이를 강제할 수 없습니다. 자세한 내용은
에이전트의 자체 코드에서 사용자에게 도구 이름과 인수를 보여 주고, 사용자의 승인을 기다린 다음에만 호출해야 합니다. 시스템 프롬프트만으로는 이를 강제할 수 없습니다. 자세한 내용은
에이전트의 자체 코드에서 사용자에게 도구 이름과 인수를 보여 주고, 사용자의 승인을 기다린 다음에만 호출해야 합니다. 시스템 프롬프트만으로는 이를 강제할 수 없습니다. 자세한 내용은
[도구 승인 강제](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
의 승인 안내와 [클라이언트에 LLM 추가](../03-llm-client/README.md),
및 형식이 지정된`yes` 승인에 관한
[5.13강](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

도구를 나열해도 도구가 실행되지는 않습니다. 이 강의의 예제는 도구를 나열하기만 합니다.

## 시작하기 전에

필요한 항목:

- 도구 상자가 이미 있는 기존 Foundry 프로젝트. 도구 상자를 만들려면 다음을 따르세요:
  [도구 상자 만들기 및 관리](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  또는 [도구 상자 빠른 시작](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- 프로젝트에 대한 **Foundry 사용자** 역할
  ([필수 조건](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- 다음 [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  가 설치되어 있고 `az login` 프로젝트가 속한 테넌트에 로그인되어 있어야 합니다.
- MCP Inspector용 Node.js 26.14.0 LTS와 Python 클라이언트용 Python 3.13.

### 도구 상자 엔드포인트 가져오기

다음 <strong>사용자</strong> 엔드포인트를 사용합니다. 다음 중 하나를 선택하세요:

- VS Code에서 **Foundry Toolkit** 을 활동 표시줄에서 선택합니다. My Resources에서
  **프로젝트를 펼친 다음**, 도구 **를 펼칩니다.**. Toolboxes <strong>탭에서</strong>
  Endpoint URL **열의 값을 복사합니다.** 를 복사합니다.
- 또는 다음을 실행하고 `azd ai toolbox show <toolbox-name>` 위의 사용자 패턴을 바탕으로 URL을 구성합니다.
  위의 사용자 패턴을 바탕으로 URL을 구성합니다.

환경 변수에 저장합니다. PowerShell의 경우:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

bash의 경우:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## 1단계: 로그인하고 토큰 가져오기

Inspector에는 전달자 토큰이 필요합니다. Foundry용 단기 Entra 토큰을 가져와 환경 변수에 저장하세요.
URL에 토큰을 절대 넣지 마세요.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> 토큰은 비밀번호처럼 취급하세요. 토큰을 출력하거나 공유하거나 커밋하지 마세요.
> 명령줄에 입력한 토큰은 셸 기록이나 프로세스
> 목록에 남을 수 있으므로 작업을 마치면 변수를 지우세요 (참조:
> [정리](#clean-up-when-you-finish)).

## 2단계: MCP Inspector로 도구 나열하기

고정된 Inspector CLI를 도구 상자에 실행합니다. 이 명령은 `tools/list` 을 전송하고
결과를 출력합니다.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

결과의 각 도구에는 `name`, `description`, `inputSchema`가 포함되며,
도구 상자 도구의 경우 `_meta.tool_configuration.require_approval` 값도 포함됩니다.
Inspector는 출력할 때 민감한 헤더를 숨깁니다. Inspector 옵션에 대한 자세한 내용은
다음을 참조하세요: [서버 검사 및 디버그](../13-mcp-inspector/README.md).

## 3단계: Python으로 도구 나열하기

스크립트는 [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) 로 로그인하며
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
을 재사용합니다. `az login` 세션에 연결합니다. 이 스크립트는 도구 상자에 연결해 모든 도구를 나열하고 각 도구의 이름, 승인 설정, 설명을 출력합니다.
도구를 호출하지 않으며 토큰도 출력하지 않습니다.
토큰도 출력하지 않습니다.

폴더에서 `16-foundry-toolbox/python` 다음을 실행합니다:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

스크립트는 `TOOLBOX_ENDPOINT` 을 환경 변수에서 읽습니다. 대신
`.env.example` 에 복사하고 `.env` 엔드포인트를 거기에 붙여 넣을 수도 있습니다. `.env` 는
Git에서 무시됩니다. 변수가 없으면 스크립트는 로그인하기 전에 중지됩니다.

스크립트의 핵심 부분은 토큰을 헤더로 보내고 도구를 요청합니다:

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` 서버에 필요한 경우 클라이언트가 이전 연결 핸드셰이크 방식으로 대체할 수 있게 합니다.
스크립트는 클라이언트가 실제로 협상한 프로토콜 버전을 출력하므로
도구 상자가 어떤 버전을 사용했는지 확인할 수 있습니다.

출력 예 (설명용 예시일 뿐이며, 도구 이름과 버전, 설명은
다를 수 있습니다):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

를 `send_email` 에이전트가 사용한다면, 에이전트 코드에서 도구를 호출하기 전에
사용자에게 확인을 요청해야 합니다.

## 다른 언어

Microsoft는 도구 상자 통합을 **Python과 .NET** 에 대해서만 유지 관리하므로 이
강의에는 TypeScript, Java 또는 Rust 예제가 없습니다. 다른 언어에서 도구 상자를 호출하려면 일반 MCP Streamable HTTP 클라이언트를 사용해
자체적으로
Entra 토큰을 가져와 `https://ai.azure.com/.default`호스팅 에이전트
런타임 계약을 직접 구현해야 합니다
([호스팅 에이전트에서 도구 상자 사용](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
사용자 지정 로그인 코드를 작성하지 않고도 구현할 수 있게 되면 다른 언어의 예제를 추가할 예정입니다.
다른 언어의 예제는 사용자 지정 로그인 코드 없이 구현할 수 있게 된 후 제공할 예정입니다.

## 문제 해결

| 증상 | 확인할 항목 |
| --- | --- |
| HTTP 401 | 토큰이 만료되었거나 범위가 잘못되었습니다. 다음을 대상으로 새 토큰을 가져오세요: `https://ai.azure.com/.default`. |
| HTTP 403 | 액세스 검사는 두 단계로 이루어집니다. 도구 상자를 호출하는 사용자 ID와 각 다운스트림 도구를 호출하는 도구 상자입니다. 먼저 프로젝트, 버전, 역할을 확인하세요. 자세한 내용은 [도구 상자 인증](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| 도구가 없거나 예상보다 적음 | 도구 상자 이름과 기본 버전에 도구가 포함되어 있는지 확인하세요. MCP, A2A 또는 OpenAPI 도구의 경우 연결과 권한을 확인하세요. 기본 제공 도구는 아직 프로비저닝 중일 수 있으니 몇 초 기다렸다가 다시 시도하세요. |
| 새 버전의 도구가 표시되지 않음 | consumer endpoint는 기본 버전만 제공합니다. [버전을 승격하세요](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), 또는 developer endpoint로 테스트하세요. |
| 그 밖의 문제는 | 다음을 따르세요 [문제 해결](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) 및 [검색 실패 진단](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). 지원 요청에 토큰을 절대 포함하지 마세요. |

## 이해도 확인

1. 관리형 MCP 엔드포인트는 Foundry Toolkit과 Foundry Toolbox 중 무엇인가요?
   *Foundry Toolbox입니다. Foundry Toolkit은 VS Code 확장 프로그램입니다.*
2. 도구가 다음과 같이 표시되어 있습니다 `require_approval=always`. 도구 상자는 승인되지 않은 도구를 거부할까요?
   `tools/call` 아무도 승인하지 않은 도구인가요? *아니요. 에이전트 코드는 사용자에게 물어봐야 합니다
   먼저.*
3. 에이전트에서 consumer endpoint를 사용하는 이유는 무엇인가요? *항상 기본 버전을 제공합니다
   버전이므로 에이전트 코드를 변경하지 않고 새 버전을 승격할 수 있습니다.*

## 요약 및 다음 단계

Foundry toolbox는 Microsoft Entra ID로 로그인한 상태에서 다양한 종류의 도구를 하나의 MCP 엔드포인트 뒤에 둡니다.
Microsoft Entra ID를 사용합니다. Inspector와 Python으로 해당 도구를 나열했습니다
어떤 도구도 실행하지 않았습니다. 잊지 말고 [정리하세요](#clean-up-when-you-finish),
그런 다음 돌아가세요 [학습 경로](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->