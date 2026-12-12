# Python MCP 클라이언트

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

로컬 MCP 서버를 시작하고 통신하는 클라이언트를 실행합니다.

## 학습 내용

서버 기능을 탐색하고, 리소스를 읽고, 도구를 호출합니다.

## 사전 요구 사항

CPython을 사용하고 **3.13.17** 그리고 **mcp==2.3.0**.

## 설정 및 실행

이 디렉터리에서 다음을 실행합니다:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

macOS 또는 Linux에서는 다음 명령으로 활성화합니다 `source .venv/bin/activate`.
클라이언트는 다음을 시작합니다 `server.py` stdio를 통해 다음과 통신하고 `sys.executable`, 탐색합니다
서버를 탐색하고, 도구와 리소스를 나열하고, 다음을 읽은 다음 `greeting://World`, 그리고 호출합니다
`add(1, 7)`. 도구의 결과는 다음과 같습니다 `{"result": 8}`.
Stdio는 프로세스가 표준 입력과 출력을 통해 메시지를 주고받는다는 뜻이며,
`sys.executable` 클라이언트를 실행하는 Python 인터프리터를 지정합니다.

## 학습 내용

`Client(..., mode="2026-07-28")` 레거시 방식으로 자동 대체되는 것을 방지합니다
핸드셰이크 (초기 프로토콜 협상 교환)합니다. 고정 모드는 다음을 캐시합니다
합성 탐색 결과: 생성된 값으로
서버에서 받은 것이 아니라 로컬에서 생성됩니다. 따라서,
`session.discover()` 서버에 연결하지 않고도 결과를 반환할 수 있습니다. 클라이언트는
명시적으로 `send_discover("2026-07-28")`를 사용하고 검증하며 `DiscoverResult`를 통해
반환된 결과를 이후 요청에 사용합니다.
형식이 지정된 결과 객체는 `.tools`, `.resources`및 `.resource_templates`;
를 노출하며, 단순한 목록이 아닙니다.

저장소 루트에서 다음을 실행합니다:
[공유 Python 테스트](../../../tests/python/README.md).
이 테스트는 다른 작업 디렉터리에서 클라이언트도 실행합니다.

선택 사항인 로컬 코드 조회 연습은 다음을 참조하세요:
[stdio를 통한 코드 조회](./code-lookup/README.md). 여기서는 차이를 살펴봅니다
폴더 선택, 프로세스 권한, 모델 데이터 노출 사이의

소스 패턴: [공식 SDK 클라이언트 전송 방식](https://py.sdk.modelcontextprotocol.io/client/transports/).

## 문제 해결

클라이언트에서 다음을 가져올 수 없는 경우 `mcp`요구 사항을 설치한 환경을 활성화하세요. 탐색이 실패하면 오류 출력을 확인하고
클라이언트와 서버 파일이 이 솔루션 디렉터리에 있는지 확인하세요.
요구 사항을 설치한 환경을 활성화하세요. 탐색이 실패하면 오류 출력을 확인하고

## 이해도 확인

이 클라이언트는 왜 명시적인 탐색 요청을 보내나요? 고정 모드만으로는
서버에 연결하는 대신 캐시된 합성 결과를 반환할 수 있습니다.

## 요약

클라이언트는 서버를 시작하고, 기능을 탐색한 뒤, 도구를 호출합니다.

## 다음 단계

다음 강의인 [LLM 클라이언트 강의](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->