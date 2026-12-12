# HTTP를 통한 Stream MCP 진행 상황

이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

도구 호출 중 진행 상황을 보고하는 로컬 HTTP 서버와 클라이언트를 실행합니다.

## 학습 내용

Streamable HTTP를 통해 요청 범위 진행 상황 알림을 받습니다.
이러한 알림은 알림을 발생시킨 도구 요청에 속합니다.

## 사전 요구 사항

CPython을 사용하고 **3.13.17** 및 **mcp==2.3.0**.

## 설정 및 실행

이 디렉터리에서:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

macOS 또는 Linux에서는 다음 명령으로 활성화합니다 `source .venv/bin/activate`.
같은 환경을 사용하는 두 번째 터미널에서 다음을 실행합니다 `python client.py`.
엔드포인트는 `http://127.0.0.1:8000/mcp`.
점점 증가하는 진행 상황 보고를 확인하세요 `1.0/3.0`, `2.0/3.0`, `3.0/3.0`가 이어지고
처리된 파일 이름과 메시지가 표시됩니다 `hello`.

## 학습 내용

`process_files` 작업을 시뮬레이션하며 디스크에서 파일을 읽지는 않습니다.
`ctx.report_progress` 알림을 Server-Sent Events로 전송합니다 (SSE) 의
HTTP POST 응답입니다. 일반적인 FastAPI `/stream` 라우트는 MCP 구현이
아니며 여기서는 사용하지 않습니다. 이전의 `welcome.html` 는 제공되지 않습니다
이 샘플에서는.

서버는 상태 비저장 방식입니다. 각 요청에는 자체 프로토콜 컨텍스트가 포함됩니다. 서버는
루프백 인터페이스에만 바인딩되며 ((로컬 머신)) Host 및 Origin을 검증하여
허용하는 주소와 브라우저 출처를 제한합니다.
클라이언트는 최신 디스커버리와 요청별 메타데이터를 사용합니다. 다음을 전송하지 않습니다
`initialize`, 세션 헤더를 사용하지 않으며 독립적인 GET 스트림도 열지 않습니다.
활성화하지 마세요 `json_response=True` 스트리밍 진행 상황이 필요할 때는
이 인증되지 않은 로컬 강의는 인터넷에 배포하기 위한 것이 아닙니다. 다른 사용자에게 엔드포인트를 공개하기 전에
인증 강의를 이어서 학습하세요.

다음 테스트를 실행합니다: [공유 Python 테스트](../../../tests/python/README.md) 저장소 루트에서
를 실행합니다. 이 테스트는 실제 HTTP 진행 상황, 라우팅 헤더, 버전
오류 및 거부된 Host/Origin 값을 검증합니다.

소스 패턴: [SDK 진행 상황](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
및 [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## 문제 해결

클라이언트가 연결할 수 없으면 첫 번째 터미널에서 서버가 계속 실행 중인지,
그리고 포트 8000이 이미 사용 중이 아닌지 확인하세요. 가져오기에 실패하면,
필수 패키지를 설치한 환경을 활성화하세요.

## 이해도 확인

이 코드가 `process_files` 디스크에서 파일을 읽나요? 아닙니다. 작업을 시뮬레이션하고 제공된 이름에 대한
진행 상황을 보고합니다.

## 요약

로컬 HTTP 서버가 실행되는 동안 클라이언트는 요청 범위 진행 상황을 받습니다.

## 다음 단계

다음 내용을 학습하세요: [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->