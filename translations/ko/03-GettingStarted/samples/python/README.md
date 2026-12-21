# Python 계산기 MCP 샘플

이 강의는 다음 사양을 대상으로 합니다: [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython **3.13.17** 및 **mcp==2.3.0**.

이 선택 사항인 샘플은 [첫 번째 서버](../../01-first-server/README.md).
로컬 stdio 연결을 통해 네 가지 산술 도구를 제공하며, AI 서비스나 API 키를 필요로 하지
않습니다.

## 배울 내용

로컬 계산기를 실행하고 잘못된 나눗셈을 어떻게 보고하는지 확인합니다.

## 사전 요구 사항

위의 첫 번째 서버 강의를 복습하고 CPython 3.13.17 및 MCP
Python SDK를 사용하세요.

## 설정 및 실행

이 디렉터리에서:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

macOS 또는 Linux에서는 다음 명령으로 활성화하세요 `source .venv/bin/activate`.
서버는 stdin에서 JSON-RPC를 기다립니다. 최신 MCP 호스트에서
이 환경의 Python 실행 파일과 스크립트의 절대 경로를 사용하도록 구성하세요.
프로세스가 웹 페이지를 표시하는 대신 클라이언트를 기다리는 것은 정상입니다.
Ctrl+C를 눌러 중지하세요.

## 배우고 확인할 내용

SDK는 다음 도구의 스키마를 생성합니다: `add`, `subtract`, `multiply`, 그리고 `divide`.
각 스키마는 도구에 필요한 입력을 설명합니다. Stdio에서는 클라이언트와
서버가 표준 입력과 출력을 통해 통신합니다.
0으로 나누면 `isError: true`; 성공 결과처럼 보이는 문자열은 아닙니다.
이 샘플은 SDK 자체의 검색 및 메타데이터를 사용하며, 버전을 주입하거나 오류 응답을 재작성하는 사용자 지정 스트림
래퍼는 사용하지 않습니다.

저장소 루트에서:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

전송 수준 테스트 범위와 제한 사항은 [공유 테스트 매트릭스](../../tests/python/README.md) 에서 확인할 수 있습니다
또한 pytest로 독립적으로 실행됩니다. `test_calculator.py` 또한 pytest로 독립적으로 실행됩니다.

## 문제 해결

Python에서 `mcp`을 가져올 수 없다면 가상 환경을 활성화하고 이 샘플 디렉터리에서 설치하세요.
`requirements.txt` 이 누락되었다면, `pytest` 위에 표시된 테스트 요구 사항을 설치하세요.
호스트는 HTTP 포트에 연결하는 대신 stdio 하위 프로세스로 서버를 시작해야 합니다.
HTTP 포트에 연결해서는 안 됩니다.

소스 패턴: [공식 SDK 도구](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## 이해도 확인

제수가 0이면 어떻게 되나요? 도구는 오류 결과를 반환합니다.

## 요약

로컬 서버는 네 가지 산술 도구를 제공하며 0으로 나누는 것을 거부합니다.

## 다음 단계

다음으로 [첫 번째 클라이언트](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->