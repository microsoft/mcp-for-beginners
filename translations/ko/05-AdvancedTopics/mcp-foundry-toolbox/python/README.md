# Python 샘플: Foundry Toolbox를 사용하는 호스팅 에이전트

**선택 사항 – 클라우드 필요.** 이 샘플은 다음에 포함됩니다
[5.18강](../README.md)이며, 무료 초급 과정에는 포함되지 않습니다.

> [!WARNING]
> **Azure (유료 리소스가).** 필요합니다. Azure 구독과
> 툴박스가 포함된 Microsoft Foundry 프로젝트, 그리고 배포된 모델이 필요합니다. 이러한
> 리소스는 존재하는 동안 비용이 발생할 수 있습니다. 완료한 후
> [정리](#clean-up) 를 따르세요.

<!-- Separate callouts. -->

> 이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**호스팅 엔드포인트 관련 주의 사항:** 이 대상 사양은 이 과정의 로컬 코드
와 도구에 적용되며, 호스팅된 Foundry Toolbox 엔드포인트에는 적용되지 않습니다. 이 샘플은 해당 엔드포인트가 어떤 MCP 버전을 사용하는지
보증하지 않습니다. 동작에 의존하기 전에
[5.18강](../README.md) 의 주의 사항을 읽고, 어떤 `2026-07-28` 동작이든 확인하세요. 그리고
다음에서 진행 상황을 확인하세요 [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 구성 내용

| 파일 | 용도 |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | 호스팅 에이전트 `http://localhost:8088`. 도구는 다음이 포함된 툴박스에서 가져옵니다 `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | 에이전트에 질문을 보내고, 승인이 필요한 도구를 실행하기 전에 확인을 요청합니다. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | 승인 확인 기능입니다. 표준 라이브러리만 사용하므로 테스트하기 쉽습니다. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | 승인 확인 기능에 대한 오프라인 테스트입니다. Azure가 필요하지 않습니다. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | 설정용 템플릿입니다. 다음 위치에 복사하세요 `.env`; 절대로 커밋하지 마세요 `.env`. |

## 사전 요구 사항

- Python 3.13 이상.
- Azure 구독, Foundry 프로젝트, 배포된 채팅 모델 및
  툴박스가 필요합니다. 승인 데모에서는 툴박스 도구 하나를 다음과 같이 표시하세요
  `require_approval=always`. 다음을 참조하세요
  [툴박스 엔드포인트 가져오기](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- 다음을 사용하세요 [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  다음 계정으로 로그인한 `az login`상태여야 하며, 프로젝트에 액세스할 수 있어야 합니다.

## 설정

다음 명령을 이 `python` 폴더에서 실행하세요:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

다음을 편집하세요 `.env` 그리고 다음을 설정하세요:

- `FOUNDRY_PROJECT_ENDPOINT`: 프로젝트 엔드포인트,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: 모델 배포 이름.
- `TOOLBOX_NAME`: 툴박스 이름. 에이전트는 툴박스의 기본
  버전을 따릅니다.
- 선택 사항 `TOOLBOX_ENDPOINT`: 버전이 지정된 엔드포인트로 설정하여
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) 특정 버전을
  고정합니다. 이 설정은 `TOOLBOX_NAME`.

## 오프라인 테스트 실행

이 테스트는 Azure 없이 승인 규칙을 확인합니다:

```bash
python -m pytest -q
```

## 에이전트와 호출자 실행

1. 터미널 하나에서 호스팅 에이전트를 시작하세요:

   ```bash
   python main.py
   ```

2. 두 번째 터미널에서 (동일한 가상 환경을 활성화한)상태로, 다음과 같이
   승인 도구가 필요한 질문을 하세요:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. 에이전트가 승인이 필요한 도구를 사용하려고 하면 호출자는 도구
   이름과 인수를 표시하고 다음과 같이 묻습니다. `Approve this MCP tool call? (y/N):`허용하려면 `n`
   (거부하려면) 또는 Enter 키를 눌러 거부하고, 도구가 실행되지 않는지 확인하세요. 호출자를
   다시 실행하고 `y` 을 입력하면 도구가 실행됩니다.

호출자에 입력을 파이프로 전달하거나 터미널 없이 실행하면 모든
승인 요청을 묻지 않고 거부합니다. 호출자는 절대로 전송하지 않습니다 `"store": false`,
호스트가 저장된 상태를 사용해 사용자의 응답을 요청에 연결해야 하기 때문입니다. 다음을 참조하세요
[승인은 코드의 책임입니다](../README.md#approval-is-your-codes-job).

## 정리

1. Ctrl+C로 에이전트를 중지하고, `.env`를 삭제한 다음
   필요하지 않으면 `.venv` 비활성화하고 삭제하세요.
2. 툴박스와 생성한 다른 리소스도 모두 삭제하세요. 완료한 후
   [정리를 따르세요](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->