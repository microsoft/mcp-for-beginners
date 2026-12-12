# Python에서 도구 설계하기

> 이 강의는 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

모델이 선택할 수 있고 클라이언트가 신뢰하기 전에
검사할 수 있는 도구를 갖춘 주문 데스크를 만듭니다. 먼저 [강의 개요](../../README.md) 를 읽으세요.

## 사전 요구 사항 및 설정

Python 3.13.17을 사용하세요. 이 디렉터리에서:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS 또는/Linux에서는 다음 명령으로 활성화하고, `source .venv/bin/activate` 를 사용하세요.
`requirements.txt` MCP SDK 2.3.0과 Pydantic 및 `jsonschema`
이에 따라 확인되는 버전을 고정하여 생성된 스키마와
`tool_pins.json` 에 있는 해시가 안정적으로 유지되도록 합니다.

## 실행하기

```powershell
python -W error demo.py
python pin_tools.py --check
```

데모는 프로세스 내에서 `server.py` 및 `untrusted_server.py` 에 연결하고
JSON 보고서를 출력합니다. 이를 [예상 출력](../../README.md#run-the-lab).
과 비교하세요. 버전 고정 검사는 `All 4 tool definitions match their pins.` 을 출력하고
코드 0으로 종료합니다. 도구 정의나 도구 순서가 하나라도 변경되면 코드 1로 종료합니다.

예를 들어 MCP Inspector에서 사용할 수 있도록 주문 데스크를 stdio로 실행하려면 다음을 사용하세요:

```powershell
python server.py
```

도구의 이름, 제목, 설명, 스키마 또는 주석을 의도적으로
변경했다면 새 정의를 검토한 다음 `python pin_tools.py` 을 다시 작성하도록
`tool_pins.json`.

## 검증하기

```powershell
python -W error -m unittest -v test_tool_design
```

통과하는 테스트는 37개입니다. 대부분은 프로세스 내 서버에 직접 연결됩니다. 하나는
시작해 `server.py` stdio 하위 프로세스로 두 번 실행하여 도구 목록이
재시작 후에도 동일한지 확인합니다. 네트워크 테스트는 DNS 조회와 루프백이 아닌
소켓 연결 및 URL 가져오기를 차단하면서 원격 `$ref` 값을 확인합니다.

이 `pytest` 설치되어 있다면 같은 테스트 모음을 실행합니다:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->