# Python 예제: Foundry Toolbox를 사용하는 호스팅 에이전트

**선택 사항 — 클라우드 필요.** 이 샘플은 다음에 속합니다
[수업 5.18](../README.md). 무료 초급 트랙에는 포함되지 않습니다.

> [!WARNING]
> **Azure 필요 (유료 리소스).** Azure 구독과
> 툴박스가 포함된 Microsoft Foundry 프로젝트, 배포된 모델이 필요합니다. 이러한
> 리소스를 사용하는 동안 요금이 발생할 수 있습니다. 완료한 후
> [정리](#clean-up) 를 진행하세요.

<!-- Separate callouts. -->

> 이 수업의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**호스팅 엔드포인트 관련 주의 사항:** 이 대상 사양은 이 과정의 로컬 코드
와 도구에 적용되며, 호스팅된 Foundry Toolbox 엔드포인트에는 적용되지 않습니다. 이 샘플은 해당 엔드포인트가 어떤 MCP 버전을 사용하는지
확인해 주지 않습니다. 의존하기 전에
[수업 5.18](../README.md) 에서 주의 사항을 읽고, 어떤 `2026-07-28` 동작이든 확인하세요. 그리고
에서 진행 상황을 추적하세요 [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 포함된 내용

| 파일 | 용도 |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | 호스팅 에이전트 `http://localhost:8088`에서 실행됩니다. 도구는 다음이 포함된 툴박스에서 가져옵니다 `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | 에이전트에 질문을 보내고, 승인이 필요한 도구를 실행하기 전에 확인을 요청합니다. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | 승인 확인 기능입니다. 표준 라이브러리만 사용하므로 테스트하기 쉽습니다. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | 승인 확인 기능을 오프라인으로 테스트합니다. Azure는 필요하지 않습니다. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | 설정 템플릿입니다. 다음 위치에 복사하세요 `.env`; 커밋하지 마세요 `.env`. |

## 필수 조건

- Python 3.13 이상.
- Azure 구독, Foundry 프로젝트, 배포된 채팅 모델, 그리고
  툴박스가 필요합니다. 승인 데모를 위해 툴박스 도구 하나를
  `require_approval=always`로 표시하세요. 자세한 내용은
  [툴박스 엔드포인트 가져오기](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- 필요한 항목: [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  에서 `az login`로 로그인되어 있고 프로젝트에 액세스할 수 있어야 합니다.

## 설정

다음 명령을 이 `python` 폴더에서 실행하세요:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

을 편집하고 다음을 설정하세요: `.env` 및 다음 값을 설정하세요:

- `FOUNDRY_PROJECT_ENDPOINT`: 프로젝트 엔드포인트,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: 모델 배포 이름.
- `TOOLBOX_NAME`: 툴박스 이름입니다. 에이전트는 툴박스의 기본
  버전을 따릅니다.
- 선택 사항 `TOOLBOX_ENDPOINT`: 버전이 지정된 엔드포인트로 설정하세요
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) 특정
  버전을 고정합니다. 이 설정은 다음보다 우선합니다 `TOOLBOX_NAME`.

## 오프라인 테스트 실행

이 테스트는 Azure 없이 승인 규칙을 확인합니다:

```bash
python -m pytest -q
```

## 에이전트와 호출자 실행

1. 한 터미널에서 호스팅 에이전트를 시작하세요:

   ```bash
   python main.py
   ```

2. 두 번째 터미널에서 (동일한 가상 환경을 활성화한 상태로), 다음과 같은
   승인이 필요한 도구를 사용하는 질문을 하세요:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. 에이전트가 승인이 필요한 도구를 사용하려고 하면 호출자는 도구
   이름과 인수를 표시하고 다음을 묻습니다 `Approve this MCP tool call? (y/N):`승인하려면 `n`
   (또는 Enter 키를 누르면) 도구가 실행되지 않는지 확인하세요. 호출자를
   다시 실행하고 `y` 도구를 실행하려면 입력하세요.

호출자에 입력을 파이프로 전달하거나 터미널 없이 실행하면, 모든
승인 요청을 묻지 않고 거부합니다. 호출자는 `"store": false`,
호스트가 답변을 요청과 일치시키려면 저장된 상태가 필요하기 때문입니다. 자세한 내용은
[승인은 코드에서 처리해야 합니다](../README.md#approval-is-your-codes-job).

## 정리

1. Ctrl+C로 에이전트를 중지하고 `.env`를 삭제한 다음,
   필요하지 않다면 `.venv` 을 비활성화하고 삭제하세요.
2. 툴박스와 생성한 다른 리소스도 삭제하세요. 완료한 후
   [정리하세요](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->