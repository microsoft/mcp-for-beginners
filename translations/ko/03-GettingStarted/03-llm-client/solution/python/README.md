# 모델을 MCP 도구에 연결하기

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Python 클라이언트를 통해 모델을 로컬 MCP 계산기에 연결합니다.

## 학습 내용

모델이 도구를 선택하고 최종 답변을 위해 결과를 반환하도록 합니다.

## 사전 요구 사항

CPython 사용 **3.13.17**, **mcp==2.3.0**, 및 **openai==3.44.0**.
OpenAI 호환 공급자와 구성된 모델이 필요합니다.
다음을 확인하세요 [Python 클라이언트 예제](../../../02-client/solution/python/README.md)
검색 및 표준 입출력 (표준 입력 및 출력).

## 설정 및 실행

이 디렉터리에서 다음을 실행합니다:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOS 또는 Linux에서는 `source .venv/bin/activate` 그리고
`[ -e .env ] || cp .env.example .env`. 복사 단계에서는 기존
`.env` 파일을 보존합니다.
다음을 입력하세요 `OPENAI_BASE_URL`, `OPENAI_API_KEY`, 그리고 `OPENAI_MODEL` 에 `.env`.
Azure OpenAI 리소스의 다음 항목과 같은 OpenAI 호환 엔드포인트를 사용하세요
`https://<resource>.openai.azure.com/openai/v1/`, 그리고 배포된 모델 이름을 사용하세요.
커밋하거나 `.env` 공급자 인증 정보를 MCP 서버에 보내지 마세요.
파일을 비공개로 유지하세요. 공급자 요청에는 요금이 발생할 수 있습니다.
공급자는 프롬프트, 도구 설명 및 도구 결과를 받습니다. 다음을 사용하세요
민감하지 않은 예제를 사용하고 공급자의 데이터 처리 정책을 확인하세요.

```powershell
python client.py
```

제안된 도구 이름과 인수를 확인한 다음, `y` 를 입력하여
호출을 승인하세요. 거부하거나 대화형이 아닌 입력을 제공하면 도구를 호출하지 않고 안전하게 실패합니다.
도구. 클라이언트는 모델의 최종 답변을 다음에 출력합니다 `Add 2 to 20`. 올바른
산술 결과는 `22`이지만 모델의 표현과 동작은 달라질 수 있습니다.

클라이언트는 다음을 시작합니다 `server.py` 표준 입출력을 통해 실행하고, 최신
서버를 명시적으로 검색하고, 모델에 도구 스키마를 제공하고, 선택된 MCP 도구를 실행하기 전에 확인을 요청한 다음,
최종 답변을 위해 도구 결과를 공급자에게 반환합니다.
알 수 없는 도구 이름과 형식이 잘못된 JSON 인수는 명시적으로 오류 처리됩니다.

## 문제 해결

필수 `OPENAI_` 변수가 누락되었다면 `.env` 이
디렉터리에 있고 엔드포인트, API 키 및 배포된 모델 이름이 들어 있는지 확인하세요. 만약
공급자가 요청을 거부한다면 해당 값과 배포의
가용성을 확인하되 API 키는 공유하지 마세요.

## 학습 및 확인 내용

모델이 도구를 선택하고 MCP 클라이언트가 이를 실행합니다. 도구 스키마는
입력 매개변수를 설명합니다. 원래의 assistant 도구 호출과 해당 호출의
`tool_call_id` (결과를 호출에 연결하는 식별자) 를 공급자
대화에 그대로 유지하면 모델이 추측하지 않고 결과를 사용할 수 있습니다.

다음 항목을 실행하세요 [공유 Python 테스트](../../../tests/python/README.md) 에서
리포지토리 루트. 오프라인 공급자 모의 객체는 `add(2, 20)` 을 요청하고
실제 SDK 클라이언트를 통해 `22` 공급자에게 반환되는지 확인합니다.
실시간 클라우드 실행에는 공급자 인증 정보와 배포된 모델이 필요합니다.

소스 패턴: [공식 SDK 클라이언트](https://py.sdk.modelcontextprotocol.io/client/).

## 이해도 확인

모델이 선택한 도구는 누가 실행하나요? MCP 클라이언트가 MCP 서버를 호출한
다음 결과를 모델에 반환합니다.

## 요약

클라이언트는 모델이 선택한 도구를 실행하고 그 결과를 모델에 반환합니다.

## 다음 단계

다음 내용으로 계속 진행하세요 [VS Code에서 서버 사용하기](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->