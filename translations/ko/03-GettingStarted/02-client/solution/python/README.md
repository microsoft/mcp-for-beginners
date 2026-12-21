# Python MCP 클라이언트

이 강의의 대상은 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

로컬 MCP 서버를 시작하고 통신하는 클라이언트를 실행합니다.

## 학습 내용

서버 기능을 검색하고, 리소스를 읽고, 도구를 호출합니다.

## 사전 요구 사항

CPython **3.13.17** 및 **mcp==2.3.0**.

## 설정 및 실행

이 디렉터리에서:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

macOS 또는 Linux에서는 다음을 사용해 활성화합니다 `source .venv/bin/activate`.
클라이언트는 `server.py` stdio를 통해 `sys.executable`, 검색하고
서버를, 도구와 리소스를 나열하고, 읽고 `greeting://World`, 호출합니다
`add(1, 7)`. 도구 결과는 `{"result": 8}`.
Stdio란 프로세스가 표준 입력과 출력을 통해 메시지를 교환한다는 뜻입니다.
`sys.executable` 클라이언트를 실행하는 Python 인터프리터를 식별합니다.

## 학습 내용

`Client(..., mode="2026-07-28")` 레거시
핸드셰이크 (초기 프로토콜 협상 교환). 고정 모드는
합성 검색 결과, 즉 생성된 값
서버에서 받은 것이 아니라 로컬에서 생성된 것입니다. 따라서
`session.discover()` 서버에 접속하지 않고 반환될 수 있습니다. 클라이언트는
명시적으로 사용하고 `send_discover("2026-07-28")`을 검증하며 `DiscoverResult`, 그리고
이후 요청에 반환된 결과를 사용합니다.
형식화된 결과 객체는 `.tools`, `.resources`, 그리고 `.resource_templates`;
단순한 목록이 아닙니다.

저장소 루트에서 다음을 실행합니다
[공유 Python 테스트](../../../tests/python/README.md).
테스트는 다른 작업 디렉터리에서 클라이언트도 실행합니다.

선택 사항인 로컬 코드 조회 연습은 다음을 참조하세요
[stdio를 통한 코드 조회](./code-lookup/README.md). 이는 차이를 살펴봅니다
폴더 선택, 프로세스 권한, 모델 데이터 노출 간의

소스 패턴: [공식 SDK 클라이언트 전송](https://py.sdk.modelcontextprotocol.io/client/transports/).

## 문제 해결

클라이언트에서 가져오기를 할 수 없는 경우 `mcp`요구 사항을 설치한 환경을 활성화합니다. 검색에 실패하면 오류 출력을 확인하고
클라이언트와 서버 파일이 이 솔루션 디렉터리에 있는지 확인합니다.
이해도 확인

## 이해도 확인

이 클라이언트는 왜 명시적 검색 요청을 보내나요? 고정 모드만 사용하면
서버에 접속하는 대신 캐시된 합성 결과를 반환할 수 있습니다.

## 요약

클라이언트는 서버를 시작하고, 기능을 검색하며, 도구를 호출합니다.

## 다음 단계

계속해서 [LLM 클라이언트 강의](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->