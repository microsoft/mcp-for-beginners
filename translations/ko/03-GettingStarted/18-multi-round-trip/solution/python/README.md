# Python에서 여러 차례 왕복하는 입력

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

반환하는 방법을 배우고 `input_required`, 상태를 보호하고, 사용자 결정을 얻은 다음
정확한 상태 에코와 함께 다시 시도합니다. 강의의
[정체성과 재생 경계](../../README.md#protect-continuation-state).

## 사전 요구 사항 및 설정

Python 3.13.17을 사용하세요. 이 디렉터리에서 다음을 실행합니다:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS에서/Linux에서 활성화하려면 `source .venv/bin/activate` 대신 사용하세요.
버전은 MCP SDK 2.3.0, Uvicorn 0.54.0, httpx2 2.17.0으로 고정되어 있습니다.
SDK 지원 최소 버전은 2.0.0이며, 이 샘플은 저장소의 최신 대상 버전을 사용합니다.

## 실행

```powershell
python -W error client.py
```

다음을 확인하세요 `input_required: original request has ended`. 다음을 입력하세요 `brief` 을
메시지가 표시되면 입력한 다음 `complete: brief note about MCP`이 표시되는지 확인하세요. 다음으로 `decline`
또는 `cancel`을 사용해 반복하세요. 알림이 표시되지 않아야 합니다. 클라이언트는 동의를 자동으로 제공하지 않습니다.

HTTP의 경우 이 서버를 계속 실행해 두세요:

```powershell
python -W error server.py --http
```

같은 환경의 다른 터미널에서 다음을 실행하세요:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

상호작용은 동일합니다. Ctrl+C를 눌러 서버를 중지하세요.

## URL 모드 실습 실행

`url_server.py` 을 노출하며 `demo_forecast`루프백 페이지에서 임의의 API 키를 입력받습니다.
자체적으로 `url_client.py` 정확한 URL을 표시하고, URL을
열기 전에 묻습니다. URL을 직접 가져오지 않고, 결과를 확인하기 위해 원래 호출을
다시 시도합니다. 먼저
[강의 안내](../../README.md#ask-in-the-browser-without-exposing-credentials)
를 읽으세요.

```powershell
python -W error url_client.py
```

입력하세요 `open`, 페이지에 로그인할 때 다음 이름을 사용하세요: `local-process`, 예를 들어 다음과 같은 키를 입력하세요:
`demo-key-12345`, 그런 다음 터미널에서 Enter 키를 누르세요. 다음을 확인하세요
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
입력하세요 `decline` 대신 사용하면 다음이 표시됩니다
`error: decline: the demo service isn't connected, so no forecast was fetched`.
추가 `--no-browser` 를 사용하면 브라우저를 여는 대신 URL을 출력합니다.

HTTP의 경우 `python -W error url_server.py --http` 를 실행 상태로 둔 다음 다음을 실행하세요:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

페이지에 로그인할 때 다음 이름을 사용하세요: `local-alice`, 이 이름은 클라이언트가 전송하는 ID입니다.

두 클라이언트 모두 `resultType` 인식하지 못하는 항목은 거부하고, 이를
완료된 것으로 간주하지 않습니다. 다음을 참조하세요:
[조치를 취하기 전에 resultType 확인](../../README.md#check-resulttype-before-you-act).

## 검증

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

프로토콜 테스트 5개가 모두 통과하는지 확인하세요. `Ran 27 tests` 다음 결과와 함께 `OK` URL 모드용
및 `resultType` 테스트와 `preview_note` 도구가 표시됩니다.
테스트는 자체 서버를 시작하고 중지하며, 각 HTTP 서버가 응답할 때까지 기다린 후 시작합니다.
Inspector는 검색 기능을 확인하고, SDK 클라이언트 테스트는 전체 왕복 과정을 검증합니다.
다음을 참조하세요 [API 소스 및 근거 자료](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->