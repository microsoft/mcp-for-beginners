# 모델을 MCP 도구에 연결하기

이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Python 클라이언트를 통해 모델을 로컬 MCP 계산기에 연결합니다.

## 학습 내용

모델이 도구를 선택하고 그 결과를 최종 답변에 사용하도록 합니다.

## 사전 요구 사항

CPython 사용 **3.13.17**, **mcp==2.3.0**, 및 **openai==3.44.0**.
OpenAI 호환 공급자와 구성된 모델이 필요합니다.
다음 [Python 클라이언트 예제](../../../02-client/solution/python/README.md)
검색 및 stdio (표준 입력 및 출력).

## 설정 및 실행

이 디렉터리에서:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOS 또는 Linux에서는 다음 명령을 사용하세요: `source .venv/bin/activate` 그런 다음
`[ -e .env ] || cp .env.example .env`를 실행하세요. 복사 단계에서는 기존
`.env` 파일을 보존합니다.
다음 값을 `OPENAI_BASE_URL`, `OPENAI_API_KEY`와 `OPENAI_MODEL` 에 입력하세요 `.env`.
Azure OpenAI 리소스의
`https://<resource>.openai.azure.com/openai/v1/`와 배포된 모델 이름을 사용하세요.
커밋하지 마세요 `.env` 또는 공급자 인증 정보를 MCP 서버로 보내지 마세요.
파일을 비공개로 유지하세요. 공급자 요청에는 요금이 부과될 수 있습니다.
공급자는 프롬프트, 도구 설명 및 도구 결과를 받습니다. 다음을 사용하세요:
민감하지 않은 예제를 사용하고 공급자의 데이터 처리 정책을 확인하세요.

```powershell
python client.py
```

제안된 도구 이름과 인수를 확인한 다음 `y` 를 입력해
호출을 승인하세요. 거부하거나 비대화형 입력인 경우 도구를 호출하지 않고 안전하게 실패합니다.
도구. 클라이언트는 모델의 최종 답변을 `Add 2 to 20`에 출력합니다. 올바른
산술 결과는 `22`이지만 모델의 표현과 동작은 달라질 수 있습니다.

클라이언트는 `server.py` 를 통해 실행되고 최신
서버를 명시적으로 검색하며, 모델에 도구 스키마를 제공하고 선택한 MCP
도구를 실행하기 전에 확인을 요청한 다음 최종 답변을 위해 도구 결과를 공급자에게 반환합니다.
알 수 없는 도구 이름과 형식이 잘못된 JSON 인수는 명시적으로 오류를 발생시킵니다.

## 문제 해결

필수 `OPENAI_` 환경 변수가 누락된 경우 `.env` 가 이
디렉터리에 있고 엔드포인트, API 키, 배포된 모델 이름이 포함되어 있는지 확인하세요. 공급자가 요청을 거부하면
해당 값과 배포의 사용
가능 여부를 확인하되 키를 공유하지 마세요.

## 학습 및 확인 내용

모델이 도구를 선택하고 MCP 클라이언트가 이를 실행합니다. 도구 스키마는
입력 매개변수를 설명합니다. 원래 어시스턴트 도구 호출과 그
`tool_call_id` (호출과 결과를 연결하는) 공급자
대화에 식별자를 유지하면 모델이 추측하는 대신 결과를 사용할 수 있습니다.

다음 [공유 Python 테스트](../../../tests/python/README.md) 저장소 루트에서 실행하세요. 오프라인 공급자 모의 객체는
요청을 보냅니다 `add(2, 20)` 실제 SDK 클라이언트를
통해 요청하고 `22` 이 공급자에게 반환되는지 확인합니다.
실시간 클라우드 실행에는 공급자 인증 정보와 배포된 모델이 필요합니다.

소스 패턴: [공식 SDK 클라이언트](https://py.sdk.modelcontextprotocol.io/client/).

## 이해도 확인

모델이 선택한 도구는 누가 실행하나요? MCP 클라이언트가 MCP 서버를 호출한
다음 결과를 모델에 반환합니다.

## 요약

클라이언트는 모델이 선택한 도구를 실행하고 그 결과를 모델에 반환합니다.

## 다음 단계

다음 내용을 이어서 진행하세요: [VS Code에서 서버 사용하기](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->