# 파이썬 도구 설계

> 이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

모델이 선택할 수 있고 클라이언트가 신뢰하기 전에
확인할 수 있는 도구를 갖춘 주문 데스크를 만듭니다. 먼저 [강의 개요를](../../README.md) 읽으세요.

## 사전 요구 사항 및 설정

Python 3.13.17을 사용하세요. 이 디렉터리에서:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS에서는/Linux에서는 다음 명령으로 활성화하고 `source .venv/bin/activate` 대신 사용하세요.
`requirements.txt` MCP SDK 2.3.0과 Pydantic 및 `jsonschema`
이에 따라 해결되는 버전도 고정하므로, 생성된 스키마와
`tool_pins.json` 의 해시는 안정적으로 유지됩니다.

## 실행

```powershell
python -W error demo.py
python pin_tools.py --check
```

데모는 `server.py` 와 `untrusted_server.py` 프로세스 내에서 연결하고
JSON 보고서를 출력합니다. 이를 다음과 비교하세요: [예상 출력](../../README.md#run-the-lab).
버전 고정 검사는 `All 4 tool definitions match their pins.` 을 출력하고 종료합니다.
코드는 0입니다. 도구 정의나 도구 순서가 바뀌면 종료 코드는 1입니다.

예를 들어 MCP Inspector로 주문 데스크를 stdio를 통해 실행하려면 다음을 사용하세요:

```powershell
python server.py
```

도구의 이름, 제목, 설명, 스키마 또는 주석을 의도적으로
변경했다면 새 정의를 검토한 다음, 다음을 실행해 `python pin_tools.py` 다시 작성하세요
`tool_pins.json`.

## 검증

```powershell
python -W error -m unittest -v test_tool_design
```

테스트 37개가 모두 통과해야 합니다. 대부분은 프로세스 내 서버에 직접 연결합니다. 하나는
다음 명령을 실행해 `server.py` stdio 하위 프로세스로 두 번 실행하여 도구 목록이
재시작 후에도 동일한지 확인합니다. 네트워크 테스트에서는 원격
값을 확인하는 동안 DNS 조회, 루프백이 아닌 소켓 연결, URL 가져오기를 차단합니다. `$ref` 값을 확인합니다.

다음 도구가 `pytest` 설치되어 있다면 동일한 테스트 모음을 실행합니다:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->