# HTTP를 통해 MCP 진행 상황 스트리밍하기

이 강의에서는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

도구 호출 중 진행 상황을 보고하는 로컬 HTTP 서버와 클라이언트를 실행합니다.

## 배울 내용

Streamable HTTP를 통해 요청 범위의 진행 알림을 받습니다.
이 알림은 이를 트리거한 도구 요청에 속합니다.

## 사전 요구 사항

CPython **3.13.17** 및 **mcp==2.3.0**.

## 설정 및 실행

이 디렉터리에서 다음을 수행합니다.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

macOS 또는 Linux에서는 다음 명령으로 활성화합니다 `source .venv/bin/activate`.
같은 환경을 사용하는 두 번째 터미널에서 다음을 실행합니다 `python client.py`.
엔드포인트는 `http://127.0.0.1:8000/mcp`.
진행 상황 보고가 점차 증가하는 것을 확인할 수 있습니다 `1.0/3.0`, `2.0/3.0`, `3.0/3.0`이어서
처리된 파일 이름과 메시지가 표시됩니다 `hello`.

## 배우는 내용

`process_files` 작업을 시뮬레이션하며 디스크에서 파일을 읽지는 않습니다.
`ctx.report_progress` Server-Sent Events로 알림을 전송합니다 (SSE) 를
HTTP POST 응답에서 전송합니다. 일반 FastAPI `/stream` 경로는 MCP 구현이
이전 `welcome.html` 은 이 샘플에서 제공하지 않습니다.
이 샘플에서는 사용하지 않습니다.

서버는 상태 비저장 방식입니다. 각 요청에 자체 프로토콜 컨텍스트가 포함됩니다. 서버는
루프백 주소에만 바인딩하며 (로컬 컴퓨터) 그리고 Host 및 Origin 헤더를 검증하여 허용하는 주소와 브라우저 오리진을 제한합니다.
헤더를 검증하여 허용하는 주소와 브라우저 오리진을 제한합니다.
클라이언트는 최신 검색 기능과 요청별 메타데이터를 사용합니다. 다음을 전송하지 않으며
`initialize`세션 헤더를 사용하거나 독립형 GET 스트림을 열지도 않습니다.
다음이 필요한 경우 `json_response=True` 을 활성화하지 마세요.
이 인증 없는 로컬 강의는 인터넷에 배포하기 위한 것이 아닙니다. 엔드포인트를 다른 사용자에게 공개하기 전에
인증 강의를 이어서 살펴보세요.

실행 [공유 Python 테스트](../../../tests/python/README.md) 를
저장소 루트에서 실행합니다. 실제 HTTP 진행 상황, 라우팅 헤더, 버전 오류, 거부된
Host/Origin 값

소스 패턴: [SDK 진행 상황](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
및 [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## 문제 해결

클라이언트가 연결할 수 없다면 첫 번째 터미널에서 서버가 계속 실행 중인지, 포트 8000이 이미 사용 중은 아닌지 확인하세요. 가져오기에 실패하면
요구 사항을 설치한 환경을 활성화하세요.
요구 사항을 설치한 환경을 활성화하세요.

## 이해도 확인

이것은 `process_files` 디스크에서 파일을 읽나요? 아닙니다. 작업을 시뮬레이션하고 전달된 이름에 대한
진행 상황을 보고합니다.

## 요약

클라이언트는 로컬 HTTP 서버가 실행되는 동안 요청 범위의 진행 상황을 받습니다.

## 다음 단계

다음 내용을 살펴보세요: [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->