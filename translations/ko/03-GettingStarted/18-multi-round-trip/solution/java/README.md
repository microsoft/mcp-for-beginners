# Java의 URL 모드 elicitation 클라이언트

> 이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이는 `url_client.py`, 강의의
[URL 모드 실습](../../README.md#run-the-url-mode-lab)에서 사용한 클라이언트를 Java로 포팅한 것입니다. 공식
API (`io.modelcontextprotocol.modern`) 의 최신 버전인
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
만 사용하며 Python `url_server.py`와 통신합니다. 이 실습에는 Java 서버가 없습니다.

클라이언트는 서버 이름, 전체 URL, 대상 호스트를 표시한 다음
무엇이든 열기 전에 확인을 요청합니다. URL 자체로 요청을 보내지 않으며,
원래 호출을 다시 시도해야만 결과를 알 수 있습니다. `tools/call`.

## 필수 조건

- Temurin JDK 25 (25.0.5.1+2에서 확인됨) 및 Maven 3.9.x.
- 실행되는 [Python 솔루션](../python/README.md) 환경과
  `url_server.py` 동등성 검사도 실행합니다.

## 빌드 및 테스트

다음 명령으로 `solution/java`:

```powershell
mvn -B -ntp verify
```

예상 결과는 `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` 및
`BUILD SUCCESS`입니다. 빌드 결과는 `target/url-client.jar`.

## 실행

STDIO에서는 클라이언트가 `../python/url_server.py` 다음 명령으로 `python` 시작합니다. 여기서
사용자의 `PATH`입니다. Python 환경을 활성화한 뒤 `solution/java`:

```powershell
java -jar target/url-client.jar
```

다음 옵션을 추가하세요 `--python <path>` 다른 인터프리터를 사용하려면, `--no-browser` 다음을 출력하려면
브라우저를 여는 대신 URL을 출력하거나, `--city` 도시를 변경하려면 사용합니다.

다음을 입력하세요 `open`그러면 기본 브라우저에서 페이지가 열립니다. 다음 계정으로 로그인하고 `local-process`,
예를 들어 가짜 키인 `demo-key-12345`를 입력한 다음 **Connect를 선택하세요**. 다시
터미널로 돌아와 Enter 키를 누르세요.

HTTP의 경우, 서버를 다음 위치에서 시작하세요 `solution/python` 환경을 활성화한 상태로 실행합니다.

```powershell
python -W error url_server.py --http
```

그런 다음 다른 터미널에서 `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

클라이언트가 다음을 전송합니다 `Bearer local-alice`. 그러면 페이지에 다음 계정으로 로그인하세요 `local-alice`.
이번 실행에서는 `--no-browser`를 사용했고, 브라우저
단계가 끝나기 전에 Enter 키를 한 번 눌렀습니다. 포트와 링크 ID는 실행할 때마다 달라집니다:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

서버를 다시 시작하고 클라이언트를 다시 실행한 다음 다음을 입력하세요 `decline` 명확한
실패 결과를 확인하려면:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Python 클라이언트와 동등한지 확인

Python 환경을 활성화한 상태에서 `solution/java`빌드한 뒤 다음을 실행합니다:

```powershell
python -W error parity_check.py
```

다음이 예상됩니다 `Ran 6 tests` 및 `OK`입니다. 각 시나리오는 새로운 `url_server.py`,
서버가 연결된 키를 기억하기 때문입니다. 스크립트는 사용자가 입력할
답변을 입력하고 브라우저 역할을 합니다. 페이지를 불러온 다음 페이지 자체의
값으로 양식을 전송합니다 `Origin`. 실제 브라우저는 열리지 않습니다. 테스트로 다음을 확인합니다:

- `test_http_open_connect_and_retry`: 포트와 링크 ID를 마스킹하면
  Java와 Python의 기록이 동일합니다. 둘 다 동의, 조기
  재시도, 브라우저 단계, 그리고 이후의 `complete:`.
- `test_http_decline`를 표시합니다. 동일한 기록이며 마지막은 `error: decline:`.
- `test_http_unrecognized_answer_cancels`로 끝납니다. 동일한 기록이며,
  인식할 수 없는 답변은 취소되고 브라우저는 열리지 않습니다.
- `test_stdio_open_connect_and_retry`: STDIO에서 동일한 기록을 확인하며,
  다음 `local-process` 로그인까지 포함합니다.
- `test_unknown_result_type_is_invalid_not_complete`: 프록시가
  최종 결과를 `resultType` 로 바꾸면 `mystery`Java 클라이언트는 결과를
  출력하는 대신 실패합니다.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: 프록시가
  최종 `resultType`을 제거하면 Java 클라이언트는 결과를 완료된 것으로 받아들입니다.
  다음 문서를 참조하세요 [여기서 Java SDK가 하는 일과 하지 않는 일](#what-the-java-sdk-does-and-doesnt-do-here).

의 JUnit 테스트는 `UrlClientTest` URL 검사, 제어
문자와 혼동하기 쉬운 문자의 이스케이프, 동의, 링크를 두 번 열지 않는 동작을 검사합니다.

## 실습 단계 및 근거

다음은 강의의 Java 동등성 실습을 구성하는 여섯 단계입니다.

1. **등록 `elicitation.url` 각 요청에서.** 클라이언트는 다음 항목만 등록합니다
   URL 핸들러를 `ToolSpec.urlElicitation`와 함께 등록하며, SDK는 등록된 핸들러를 바탕으로 각 요청의
   클라이언트 기능을 구성합니다. `url_server.py`
   다음 항목이 없는 요청을 거부합니다 `elicitation.url` 를 `-32021` 링크를 만들기 전에
   거부하므로, 첫 호출과 조기 재시도 모두 이를 입증합니다.
2. **서버, 전체 URL, 호스트를 표시한 다음 확인을 요청.** 를 참조하세요
   `UrlModeUser.consent`. 기록은 Python 클라이언트의 기록과 일치합니다.
3. **다음 경우에만 열기 `open`.** 오직 `open` 만 호출하고 `java.awt.Desktop.browse` (또는
   를 사용해 URL을 출력합니다 `--no-browser`). 클라이언트에는 URL로
   요청을 보내는 코드 경로가 없습니다. `onlyOpenStartsTheBrowser` 동의 규칙을 확인합니다.
4. **원래 호출 재시도.** 각 재시도는 `callOnce()` 새 JSON-RPC 요청을 보냅니다
   새 ID를 사용합니다. 재시도에는 동일한 인수와 정확히 같은 `requestState`,
   및 `inputResponses.connect`이 포함됩니다. 서버는 봉인된 상태를 받아들인 다음, 이 상태를
   호출자와 인수에 연결하고 완료합니다.
5. **알 수 없는 항목 거부 `resultType`.** SDK가 이를 처리하며,
   `test_unknown_result_type_is_invalid_not_complete` 에서 확인할 수 있습니다. 값이 없는 경우는
   `resultType` 다음에 설명하는 알려진 공백입니다.
6. **Python 클라이언트와 같은 줄을 출력.** 개의 기록 테스트는
   다음을 포함한 전체 출력을 비교합니다 `complete:` 및 `error: decline:` 줄.

## 여기서 Java SDK가 하는 일과 하지 않는 일

- **지원함:** `ToolSpec.callOnce()` 은 다음 중 하나를 반환합니다 `CallToolResult` 또는
  `InputRequiredResult`따라서 클라이언트가 직접 라운드를 실행하고 각
  `input_required` 줄을 출력합니다. Python 클라이언트와 같습니다. `call()` 등록된 핸들러를 통해 대신 라운드를 실행합니다. 자세한 내용은
  를 참조하세요
  [직접 라운드 실행하기](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **지원함:** 각 요청은 해당 모드의
  핸들러가 있는 elicitation 모드만 선언합니다. 이 클라이언트는 URL 모드만 선언합니다. Python 클라이언트는 양식 모드와
  URL 모드를 함께 선언하는데, SDK가 하나의 콜백에 대해 두 모드를 모두 알리기 때문입니다.
- **지원하지 않음:** 값이 없는 경우 거부 `resultType`. 2026-07-28 사양부터 결과에는
  이 포함되며 `resultType`, 클라이언트는 값이 없으면 이를 다음으로 간주합니다 `complete` 이전 개정판의 서버에만
  해당합니다. Java SDK 2.2.0은 값이 없는 경우를 모든 서버에서
  `complete` 로 디코딩하며, 디코딩된 레코드에는 해당 값이
  없었는지 표시되지 않으므로 이 클라이언트는 검사를 추가할 수 없습니다. `url_client.py` 그 경우 거부합니다.
- **설계에 따른 차이:** 터미널의 입력 종료는 `cancel`.
  에 해당합니다. Python 클라이언트는 `EOFError`.
- **로 종료합니다.:** 설계에 따른 차이 `java.net.URI`클라이언트는 다음을 사용해 URL을 파싱합니다
  . 이는 Python의 `urlsplit`보다 엄격합니다. 파싱할 수 없는 URL은 `URI` 취소합니다.
  원시 authority에서 호스트를 읽으므로 ASCII가 아닌 호스트에도
  Punycode 경고가 표시됩니다.
- **검증되지 않음:** 을 사용해 실제 브라우저를 여는 동작 `Desktop.browse`입니다. 자동화된
  검사에서는 `--no-browser`를 사용하므로 브라우저가 시작되지 않습니다.
- **다루지 않는 항목:** Java URL 모드 서버, 양식 모드, Tasks 및 기타
  확장 기능.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->