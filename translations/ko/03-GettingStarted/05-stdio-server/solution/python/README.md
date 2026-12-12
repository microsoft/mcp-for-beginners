# 저수준 Python stdio 서버

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

표준 입력과 출력을 통해 MCP 도구 요청을 처리하는 서버를 살펴봅니다.
호스트는 서버를 하위 프로세스로 시작하고 JSON-RPC 메시지를 주고받습니다
(구조화된 요청과 응답을) 해당 스트림을 통해 주고받습니다.

## 학습 내용

저수준 핸들러를 사용해 도구를 나열하고 호출을 검증합니다.

## 사전 요구 사항

CPython 버전 **3.13.17** 및 **mcp==2.3.0**.

## 설정 및 실행

이 디렉터리에서 다음을 실행합니다:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

macOS 또는 Linux에서는 다음 명령으로 활성화합니다 `source .venv/bin/activate`.
서버는 stdin에서 대기합니다. 최신 MCP 호스트에 연결할 때 이 환경의
Python 실행 파일과 절대 경로를 사용합니다 `server.py`.
진단 출력은 stderr로 보내세요. stdout에는 JSON-RPC만 출력됩니다.
서버는 전달된 이름과 숫자를 stderr에 기록합니다. 민감하지 않은
예시 값을 사용하고 로그를 공유하기 전에 검토하세요.

## 학습 내용

저수준 `Server` 은 `on_list_tools` 및 `on_call_tool` 핸들러를 사용하며,
레거시 데코레이터는 사용하지 않습니다. 다음을 노출합니다 `add`, `multiply`, `get_greeting`및
`get_server_info`와 달리, `MCPServer`저수준 핸들러는 다음을 검증해야 합니다
인수. 이 예제에서는 각 호출을 도구에 공지된 JSON Schema에 따라 검증합니다.
스키마는 예상되는 인수 이름과 유형을 설명합니다.
잘못된 인수와 알 수 없는 도구에는 명시적인 오류 결과가 반환됩니다.
예를 들어, `add` 인수와 함께 `{"a": 5, "b": 3}` 호출하면 텍스트를 반환합니다 `8`.

다음을 실행하세요: [공유 Python 테스트](../../../tests/python/README.md) 를
저장소 루트에서 실행합니다. 테스트는 실제 하위 프로세스를 찾아 모든 도구를 호출하고,
최신 결과 메타데이터와 지원되지 않는 버전 오류를 확인합니다.

소스 패턴: [공식 저수준 서버 가이드](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## 서버 사용해 보기

공유 테스트 요구 사항을 설치한 뒤, 저장소
루트에서 같은 Python 환경으로 다음 명령을 실행합니다:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

선택한 테스트가 통과해야 합니다. 테스트는 자체 서버 하위 프로세스를 시작하므로,
작업을 마치면 첫 번째 터미널에서 서버를 중지하세요.

## 문제 해결

가져오기에 실패하면 샘플과 공유 테스트 요구 사항이 포함된 환경을 활성화하세요.
Windows에서 검색 시간이 초과되면 테스트 터미널에서
`PYTHONUNBUFFERED=1` 변수를 설정한 다음 명령을 다시 실행해 보세요.
PowerShell에서는 다음 명령으로 설정합니다 `$env:PYTHONUNBUFFERED = "1"`.

## 이해도 확인

이 저수준 핸들러는 도구 인수를 어떻게 처리해야 하나요? 도구를 실행하기 전에
공표된 스키마에 따라 인수를 검증해야 합니다.

## 요약

서버는 도구 입력을 검증하고 stdio를 통해 MCP 메시지를 주고받습니다.

## 다음 단계

다음 내용을 이어서 살펴보세요: [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->