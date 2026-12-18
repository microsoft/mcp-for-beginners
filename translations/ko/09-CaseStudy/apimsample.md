# 사례 연구: API Management에서 REST API를 MCP 서버로 노출하기

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 중급. **시간:** 계정 설정 및
클라우드 프로비저닝을 제외하고 20~40분. 먼저 [문서 사례를](./docs-mcp/README.md)
완료하고 [보안을](../02-Security/README.md) 검토하세요. 아래의 무료 실습에는 예제 시나리오만 필요하며, 선택적 포털 둘러보기에는 Azure 구독, API Management 인스턴스, 가져온 REST API, VS Code, Copilot 액세스가 필요합니다. Azure 리소스에는 요금이 부과될 수 있습니다.
아래의 무료 실습에는 예제 시나리오만 필요하며, 선택적 포털 둘러보기에는 Azure 구독, API Management 인스턴스, 가져온 REST API, VS Code, Copilot 액세스가 필요합니다. Azure 리소스에는 요금이 부과될 수 있습니다.
아래의 무료 실습에는 예제 시나리오만 필요하며, 선택적 포털 둘러보기에는 Azure 구독, API Management 인스턴스, 가져온 REST API, VS Code, Copilot 액세스가 필요합니다. Azure 리소스에는 요금이 부과될 수 있습니다.
아래의 무료 실습에는 예제 시나리오만 필요하며, 선택적 포털 둘러보기에는 Azure 구독, API Management 인스턴스, 가져온 REST API, VS Code, Copilot 액세스가 필요합니다. Azure 리소스에는 요금이 부과될 수 있습니다.

API 엔드포인트는 작업을 위한 주소입니다. 게이트웨이는 API 앞에 위치하며
요청에 구성된 규칙을 적용합니다. JSON Web Token( (JWT) )에는 권한 부여에 사용되는 클레임을 담을 수 있으며, 속도 제한은 일정 시간 동안 허용되는 요청 수를 제한합니다.
요청에 구성된 규칙을 적용합니다. JSON Web Token(JWT)에는 권한 부여에 사용되는 클레임을 담을 수 있으며, 속도 제한은 일정 시간 동안 허용되는 요청 수를 제한합니다.

## 학습 목표

- 게이트웨이를 통해 API 작업이 MCP 도구가 되는 방식을 설명합니다.
- 읽기 전용 작업을 선택하고 해당 작업의 액세스 및 속도 제한 요구 사항을 파악합니다.

Azure API Management는 API 앞에 게이트웨이를 배치합니다. 구성에 따라
자격 증명을 확인하고, 요청 속도를 제한하며, 요청을 백엔드 엔드포인트로
라우팅할 수 있습니다. 또한 다음 기능도 제공합니다.
[AI 게이트웨이 기능](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## MCP와 Azure API Management를 함께 사용하는 이유

MCP 도구는 기존 API 작업을 사용할 수 있습니다. API Management는 선택한
작업을 MCP 서버를 통해 노출하면서 구성된 게이트웨이 정책을 적용합니다.

## 개요

이 사례에서는 선택한 API 작업을 MCP 도구로 노출하는 방법을 살펴봅니다.

선택적 포털 워크플로는 다음을 따릅니다.
[API Management 지침](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
배포에서 대상 개정판을 지원하는지는 별도로 테스트해야 합니다.
Streamable HTTP 엔드포인트에서 MCP 2026-07-28을 지원하는지 확인하려면
최신 사양을 엄격하게 준수하는 SDK 클라이언트를
사용해 전송하고 `server/discover`검사한 다음 `supportedVersions`테스트하세요.
`tools/list` 그리고 읽기 전용 `tools/call`엔드포인트를 테스트하세요.
[문서의 클라이언트는](./docs-mcp/solution/python/README.md) 검색 경계를 보여줍니다.
APIM 배포에는 자체 인증 설정도 필요합니다.

## 주요 기능

- 도구로 노출할 작업을 선택합니다.
- 해당 작업에 속도 제한과 같은 정책을 구성합니다.

## 배포 없이 실습하기

다음과 같은 API가 있다고 가정해 보세요. `GET /orders/{id}` 그리고 `DELETE /orders/{id}`가 있습니다. 첫 번째 도구로
읽기 전용 `GET` 작업을 선택합니다. 필요한 주문 ID,
호출자에게 필요한 권한, 주문이 없을 때 수행해야 할 동작을
적어 둡니다. 속도 제한은 용량을 보호하지만 액세스 권한을 부여하지는 않습니다. 명시적인 비즈니스상의 필요와 승인이 없으면 삭제 작업을 노출하지 마세요.
적어 둡니다. 속도 제한은 용량을 보호하지만 액세스 권한을 부여하지는 않습니다. 명시적인 비즈니스상의 필요와 승인이 없으면 삭제 작업을 노출하지 마세요.

## 선택 사항: API 가져오기

API Management 인스턴스에 API가 없다면 다음을 따르세요.
[백엔드 API 가져오기 및 게시](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## 선택 사항: API를 MCP 서버로 노출하기

API 엔드포인트를 노출하려면 다음 단계를 따르세요.

1. Azure Portal에서 다음 주소로 이동합니다. <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
API Management 인스턴스로 이동합니다.

1. 왼쪽 메뉴에서 APIs를 선택합니다. > MCP Servers를 선택한 다음 > + Create new MCP Server를 선택합니다.

1. API에서 MCP 서버로 노출할 REST API를 선택합니다.

1. 도구로 노출할 API 작업을 하나 이상 선택합니다. 모든 작업을 선택하거나 특정 작업만 선택할 수 있습니다.

    ![노출할 메서드 선택](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. 선택 <strong>만들기</strong>.

1. 메뉴 옵션 **APIs** 및 **MCP Servers로**, 이동하면 다음과 같은 화면이 표시됩니다.

    ![기본 창에서 MCP 서버 보기](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    MCP 서버가 만들어지고 API 작업이 도구로 노출됩니다. MCP 서버는 MCP Servers 창에 표시됩니다. URL 열에는 테스트를 위해 또는 클라이언트 애플리케이션 내에서 호출할 수 있는 MCP 서버의 엔드포인트가 표시됩니다.

## 선택 사항: 정책 구성

정책은 요청에 적용되는 XML 규칙입니다. 다음 예제에서는 클라이언트 IP 주소를 기준으로 호출을 제한합니다.
속도 제한은 인증이나 권한 부여를 대신하지 않습니다.

MCP 서버의 속도 제한 정책을 설정하는 방법은 다음과 같습니다.

1. 포털의 APIs에서 **MCP Servers를 선택합니다.**.

1. 만든 MCP 서버를 선택합니다.

1. 왼쪽 메뉴의 MCP에서 **Policies를 선택합니다.**.

1. 정책 편집기에서 MCP 서버의 도구에 적용할 정책을 추가하거나 편집합니다. 정책은 XML 형식으로 정의됩니다. 예를 들어 MCP 서버 도구에 대한 호출을 제한하는 정책을 추가할 수 있습니다. (이 예제에서는 클라이언트 IP 주소별로 30초당 5회 호출)다음 XML을 사용하면 속도 제한이 적용됩니다.

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    다음은 정책 편집기의 이미지입니다.

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## 직접 사용해 보기

MCP 서버가 의도한 대로 작동하는지 확인해 보겠습니다.

> [!NOTE]
> 현재 Azure API Management는 이 서버를 Streamable
> HTTP `/mcp` 엔드포인트를 통해 노출합니다. 이전 HTTP+SSE `/sse` 전송 방식은 더 이상 사용되지 않으며
> 레거시 클라이언트에서만 사용해야 합니다.

호스트 애플리케이션은 GitHub Copilot이 포함된 VS Code이며, 구성된 각 서버마다 MCP 클라이언트를
만듭니다. 기본 방식으로 설정하려면 **MCP: Add Server를 사용하고** 서버를 다음 위치에 저장합니다.
서버를 다음 위치에 저장합니다. **Copilot Global** 또는 해당 옵션이 제공되면 작업 영역 루트에 저장합니다. `.mcp.json`.
이 기본 저장 위치는 다음 `mcpServers` 스키마를 사용합니다.

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp"
    }
  }
}
```

새 Copilot 설정에는 `.vscode/mcp.json` 을 사용하지 마세요. 이 편집기에서 관리하는 파일은
을 `servers` 사용하는데, 이는 더 이상 사용되지 않는 Local 하네스의 스키마입니다. 현재 저장 위치와 호환성 세부 정보는 다음을 참조하세요.
[VS Code의 MCP 구성 가이드](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
에서 현재 저장 위치와 호환성 세부 정보를 확인하세요.

APIM 제품에 구독 키가 필요한 경우 다음을 구성합니다.
**Ocp-Apim-Subscription-Key**. 이 APIM 전용 액세스 방식은
OAuth 전달자 토큰이 아닙니다. 키를 `Bearer` 접두사 없이 제공하고, 공유 구성 파일에 저장하지 마세요.
기본 구성에서는 환경 변수를 참조할 수 있습니다.
환경 변수는 다음과 같습니다.

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp",
      "headers": {
        "Ocp-Apim-Subscription-Key": "${APIM_KEY}"
      }
    }
  }
}
```

설정합니다. `APIM_KEY` Copilot 호스트에서 사용할 수 있는 환경 변수에 값을 설정합니다. OAuth로 보호되는
MCP 배포의 경우 다음을 따르세요.
[APIM의 MCP 보안 지침](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
및 [최신 MCP 권한 부여 사양](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
을 참조하세요. 구독 키는 사용자 권한 부여를 대신할 수 없습니다.

링크된 APIM 스크린샷은 이전 편집기 관리 방식의 설정을 보여 주므로 현재 Copilot UI와 다를 수 있습니다.
이 강의에서는 VS Code UI 단계와 원격 엔드포인트를 테스트하지 않았습니다.
이 강의에서는 VS Code UI 단계와 원격 엔드포인트를 테스트하지 않았습니다.

### Agent 모드 사용

Copilot의 기본 저장 위치를 통해 서버를 추가한 후 Agent 모드를 열고
도구가 나열되어 있는지 확인합니다. 현재 UI는
이전 설정 흐름을 보여 주는 링크된 스크린샷과 다를 수 있습니다.

서버에서 노출된 도구가 다음과 같이 나열되는 도구 아이콘이 표시됩니다.

![서버의 도구](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. 도구 아이콘을 클릭하면 다음과 같이 도구 목록이 표시됩니다.

    ![도구](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. 채팅에 프롬프트를 입력해 도구를 호출합니다. 예를 들어 주문 정보를 가져오는 도구를 선택했다면 에이전트에게 주문에 대해 질문할 수 있습니다. 다음은 프롬프트 예시입니다.

    ```text
    get information from order 2
    ```

    이제 도구 아이콘이 표시되고 도구 호출을 계속할지 묻는 메시지가 나타납니다. 계속을 선택해 도구를 실행하면 다음과 같은 출력이 표시됩니다.

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## 확인 및 문제 해결

읽기 전용 주문 도구는 호출자가 읽을 권한이 있는 주문에 대한 응답을
반환하거나, 주문이 존재하지 않는 경우 명시적인 오류를 반환해야 합니다. 정확한 응답은
백엔드에 따라 달라지며, 예시 주문 ID가 반드시 존재하는 것은 아닙니다.
VS Code에 서버가 표시되지 않으면 URL과 구성이 다음 문서에 맞는지 확인하세요.
[VS Code의 MCP 구성 가이드](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
요청이 거부되면 APIM 구독 및 권한 부여 정책을 확인하세요.
키를 소스 제어되는 파일에 붙여 넣지 마세요. 검색에 실패하면
HTTP 엔드포인트가 최신이라고 가정하지 말고 배포된 게이트웨이가 지원하는
프로토콜 버전을 확인하세요.

## 요약

게이트웨이는 선택한 API 작업을 도구로 노출하고 구성된 정책을 적용합니다.
선택, 권한 부여, 속도 제한은 각각 별개의 결정입니다.
더 이상 필요하지 않은 경우 이 실습에서 만든 리소스를 제거하고
조직의 정리 및 보존 정책을 따르세요.


## 참고 자료

자세한 내용은 다음을 참조하세요.

- [Azure API Management 및 MCP 자습서](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python 샘플: Azure API Management를 사용해 원격 MCP 서버 보호 (실험적)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [MCP 클라이언트 권한 부여 실습](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [VS Code용 Azure API Management 확장을 사용하여 API 가져오기 및 관리](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Azure API Center에서 원격 MCP 서버 등록 및 검색](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI 게이트웨이](https://github.com/Azure-Samples/AI-Gateway) Azure API Management의 다양한 AI 기능을 보여 주는 훌륭한 리포지토리
- [AI 게이트웨이 워크숍](https://azure-samples.github.io/AI-Gateway/)  Azure Portal을 사용하는 워크숍이 포함되어 있어 AI 기능을 평가하기 시작하기에 좋습니다.

## 다음 단계

- 이전 선택적 사례: [Azure DevOps 및 YouTube](./UpdateADOItemsFromYT.md)
- 다음 선택적 사례: [소셜 게시](./publora-social-publishing.md)
- 돌아가기: [사례 연구 개요](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->