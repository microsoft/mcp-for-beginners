# .NET 예제: Foundry Toolbox를 사용하는 호스팅 에이전트

**선택 사항 – 클라우드 필요.** 이 예제는
[5.18과](../README.md)에 해당하며, 무료 초급 트랙에는 포함되지 않습니다.

> [!WARNING]
> **Azure (유료 리소스 필요).** Azure 구독과
> toolbox가 있는 Microsoft Foundry 프로젝트, 배포된 모델이 필요합니다. 이러한
> 리소스는 사용 중인 동안 비용이 발생할 수 있습니다. 완료한 후
> [정리](#clean-up) 하세요.

<!-- Separate callouts. -->

> 이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**호스팅 엔드포인트 관련 주의 사항:** 이 사양은 이 과정의 로컬 코드
와 도구에 적용되며, 호스팅된 Foundry Toolbox 엔드포인트에는 적용되지 않습니다. 이 예제는 해당 엔드포인트가 어떤 MCP 버전을 사용하는지
검증하지 않습니다. 어떤
[5.18과](../README.md) 동작을 신뢰하기 전에 `2026-07-28` 의 주의 사항을 읽고,
에서 진행 상황을 확인하세요. [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 포함된 내용

| 프로젝트 | 용도 |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | 호스팅 에이전트: `http://localhost:8088`에서 실행됩니다. 도구는 다음을 포함하는 toolbox에서 가져옵니다: `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | 에이전트에 질문을 보내고, 승인이 필요한 도구를 실행하기 전에 확인을 요청합니다. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | 승인 확인 기능입니다. 패키지 종속성이 없어 테스트하기 쉽습니다. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | 승인 확인 기능을 오프라인에서 간단히 테스트합니다. Azure는 필요하지 않습니다. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | 설정 템플릿입니다. 다음 위치에 복사하세요: `.env`; 절대 커밋하지 마세요 `.env`. |

`HostedAgent` 다음을 사용합니다: `Microsoft.Agents.AI.Foundry` 및
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, 이는
시험판 패키지입니다.

## 사전 요구 사항

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Azure 구독, Foundry 프로젝트, 배포된 채팅 모델, 그리고
  toolbox가 필요합니다. 승인 데모를 위해 toolbox 도구 하나를 다음과 같이 표시하세요:
  `require_approval=always`. 자세한 내용은
  [toolbox 엔드포인트 가져오기](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- 다음 [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  다음 계정으로 로그인해야 합니다: `az login`, 그리고 프로젝트에 대한 액세스 권한이 있어야 합니다.

## 설정

다음 명령을 이 `dotnet` 폴더에서 실행하세요:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

다음을 편집하고 `.env` 다음 값을 설정하세요:

- `FOUNDRY_PROJECT_ENDPOINT`: 프로젝트 엔드포인트
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: 모델 배포 이름
- `TOOLBOX_NAME`: toolbox 이름

이 중 하나라도 누락되면 에이전트는 오류와 함께 중지됩니다. `AddFoundryToolboxes`
는 toolbox의 소비자 엔드포인트에 연결하므로 이 예제는 항상
toolbox의 기본 버전을 사용합니다. 새 버전을 사용하려면 승격하세요. 자세한 내용은
[toolbox 버전 고정](../README.md#pin-a-toolbox-version).

## 오프라인 테스트 실행

```bash
dotnet run --project tests
```

실행 결과에는 각 확인 항목마다 `PASS` 이 출력되며, 하나라도
확인에 실패하면 0이 아닌 코드를 반환하고 종료합니다.

## 에이전트와 호출자 실행

1. 터미널 하나에서 호스팅 에이전트를 시작합니다:

   ```bash
   dotnet run --project HostedAgent
   ```

2. 두 번째 터미널에서 승인이 필요한 도구를 사용하는 질문을 합니다:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. 에이전트가 승인이 필요한 도구를 사용하려 하면 호출자가 도구
   이름과 인수를 표시하고 다음을 묻습니다: `Approve this MCP tool call? (y/N):`. 다음을 입력하세요: `n`
   (또는 Enter 키를 누르고) 도구가 실행되지 않는지 확인하세요. 호출자를
   다시 실행한 다음 다음을 입력하세요: `y` 도구를 실행하도록 허용합니다.

호출자에 입력을 리디렉션하면 호출자는 묻지 않고 모든 승인 요청을 거부합니다.
호출자는 다음을 전송하지 않습니다: `"store": false`. 호스트가
저장된 상태를 사용해 사용자의 응답을 요청과 일치시켜야 하기 때문입니다. 자세한 내용은
[승인 처리는 사용자 코드의 책임](../README.md#approval-is-your-codes-job).

## 정리

1. Ctrl+C로 에이전트를 중지하고 다음을 삭제하세요: `.env`.
2. toolbox와 생성한 다른 리소스도 삭제하세요. 완료한 후
   [정리](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->