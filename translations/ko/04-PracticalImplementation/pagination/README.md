# 페이지 매김 및 대규모 결과 집합

이 강의는 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 중급. **예상 소요 시간:** 설정 제외 45~90분
및 다운로드. CPython을 사용하고 `3.13.17` 공식 `mcp` SDK `2.3.0`.

시작하기 전에 다음을 완료하세요 [실습 구현](../README.md) 또는
표준 입력을 통해 Python 클라이언트와 서버를 실행하는 데/출력
(`stdio`)하세요. 커서는 다음 페이지를 가리키는 서버 제공 책갈피이며,
불투명 커서는 클라이언트가 해석하지 않는 값으로 취급하는 커서입니다.

제한된 페이지를 반환하고, 불투명 커서를 전달하며, 안정적인 순서를 유지하고,
잘못된 커서를 거부하는 방법을 배웁니다. 실행 가능한
[서버](../../../../04-PracticalImplementation/pagination/server.py) 와 [클라이언트](../../../../04-PracticalImplementation/pagination/client.py) 는 공식 SDK를 사용합니다.

## 페이지를 나누는 이유

전체 데이터베이스나 디렉터리를 반환하면 메모리가 고갈되고, 첫 번째
유용한 응답이 지연되며, 클라이언트의 컨텍스트 또는 요청 한도를 초과할 수 있습니다. 가져와서
한 번에 제한된 페이지를 처리하세요.

MCP는 커서 페이지 매김을 다음 항목에 지원합니다 `tools/list`, `resources/list`,
`prompts/list`그리고 `resources/templates/list`. 페이지에는 항목과,
다음 페이지가 있을 때 `nextCursor`가 포함됩니다. 클라이언트는 이 값을 그대로
`cursor` 다음 요청에 전달합니다. 값이 없거나 null이면 `nextCursor` 순회가 끝납니다.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## 전체 예제 실행하기

이 디렉터리에서 Python을 사용하세요 `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

클라이언트가 자체 하위 프로세스를 시작하고 모든 열두 항목 이름을 JSON으로 출력합니다.
테스트 모음은 이 카탈로그, 빈 커서 픽스처, 캐싱 실습
및 실습용 Python 샘플을 다룹니다.
다음을 찾아보세요 `"items": ["Item 001", ... "Item 012"]` 그리고
`"supported_versions"` 을 포함하는 `2026-07-28`. 정확한 JSON은
한 줄로 출력됩니다. 일찍 중지하려면 Ctrl+C를 누르세요.

PowerShell에서 활성화가 차단되면 대신 인터프리터를 직접 사용하세요:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
그런 다음 `.\.venv\Scripts\python.exe client.py` 그리고
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` 후에
설치하세요. 가져오기에 실패하면 활성 환경에서 설치 명령이 성공했는지
확인하세요.

**Windows 문제 해결:** 를 사용하더라도 검색 시간이 초과될 수 있습니다. 클라이언트나 테스트가
`PYTHONUNBUFFERED=1`을 기다리다가 시간 초과되면 Python 및
`server/discover`버전을 확인하고 오류를 기록하세요. `mcp` 그리고 카탈로그 전체를 순회했다고 가정하지 마세요.
카탈로그는 공개되어 있고 변경 불가능하며 의도적으로 작게 구성되어 있습니다. 리소스 열두 개를

페이지당 네 개씩 제공합니다. 데이터베이스 성능이나
권한 부여를 보여주는 예제는 아닙니다. 두 엔드포인트 모두 원격 서비스가 아니라 로컬 stdio 프로세스입니다.
구현 이해하기

## 서버 콜백

### server.py

[는 저수준 SDK의](../../../../04-PracticalImplementation/pagination/server.py) 콜백 `on_list_resources` 을 사용합니다. 페이지 나누기를 명시적으로 제어해야 하기 때문입니다. 콜백은
요청이 도착할 때 SDK가 호출하는 함수입니다. 이 콜백은 페이지 매김
매개변수를 받아
를 반환합니다. SDK는 서버의 `ListResourcesResult`세부 정보와 캐시 힌트를 추가합니다. private는 결과를 공유 캐시에 사용할 수 없음을 뜻하고,
수명이 0이면 새 결과로 재사용해서는 안 됩니다.
서버는 카탈로그

버전에 대해 발급할 수 있는 정확한 책갈피만 인식합니다
. 임의의 입력을 검증 없이 목록 오프셋으로 변환하지 않습니다. `v1`비어 있거나 형식이 잘못되었거나 범위를 벗어났거나 오래된 커서는
을 반환하며, 첫 페이지부터 조용히 다시 시작하지 않습니다. 이 `-32602`
(`Invalid Params`)서버는 발급하지 않으므로
여기서 빈 커서는 서버가 발급하지 않은 커서일 뿐입니다. `""`다른 서버는
를 실제 커서로 발급할 수 있습니다. 다음을 참조하세요 `""` 빈 커서와 생략된 커서 구분하기
[은 같은 카탈로그에 있는 URI만 확인합니다. 알 수 없는](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` 항목에도
가 반환됩니다. `-32602`.

이러한 책갈피의 문자열 표현은 클라이언트 API가 아닙니다. 클라이언트는
이를 파싱하거나 증가시키거나 자체 책갈피를 만들어서는 안 됩니다.

### 클라이언트 순회

[client.py](../../../../04-PracticalImplementation/pagination/client.py) 는 현재 프로토콜을 선택하고
`server/discover` 를 전송해 서버가 지원하는 항목을 묻습니다. SDK는 버전을 선택할 때
미리 채워진 검색 결과도 보관합니다. 이 로컬 결과만으로는 서버에 요청이 전달되었음을
증명할 수 없으므로 클라이언트는 실제 응답을 확인하고
사용합니다.

그런 다음 순회 과정은 다음과 같습니다:

1. 커서 없이 첫 페이지를 요청합니다.
2. 반환된 항목을 처리하고 해당 리소스를 읽습니다.
3. 를 `next_cursor` 변경하지 않고 그대로 전달합니다.
4. 다음 커서가 없을 때만 중지합니다. 검사는 `cursor is None`이므로
   빈 문자열 커서가 순회를 계속합니다.
5. 무한 루프를 도는 대신 반복된 커서를 거부합니다.

의 `iter_pages(client)` 도우미가 [client.py](../../../../04-PracticalImplementation/pagination/client.py) 에서 1,
3, 4, 5단계를 구현하고 한 번에 한 페이지씩 생성합니다.

이 간단한 데모는 읽기 쉬운 출력을 위해 열두 항목 이름을 누적합니다.
대규모 데이터 세트에서는 모든 항목을 보관하는 대신 루프 안에서 각 페이지를 처리하거나
생성하세요. 또한 애플리케이션의 예산에 따라 전체 페이지 수, 경과 시간 및 후속
리소스 읽기를 제한하세요.

## 빈 커서와 생략된 커서 구분하기

가 없는 요청은 `cursor` 첫 페이지를 요청합니다. 가 있는 요청은
`cursor: ""` 서버가 빈 문자열로 지정한 페이지를 요청합니다.
서로 다른 요청이므로 다르게 처리하세요.

의 [페이지 매김 사양](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
에는 다음과 같이 명시되어 있습니다:

- 클라이언트는 <strong>반드시</strong> 커서를 불투명 토큰으로 취급해야 합니다.
- 빈 문자열은 유효한 커서이므로 **해서는 안 됩니다** 결과가 끝났다고 취급
  하면 안 됩니다.
- 클라이언트는 **하는 것이 좋습니다** 누락된 `nextCursor` 값을 결과가 끝난 것으로 취급해야 합니다.
- 잘못된 커서는 **하는 것이 좋습니다** 코드가 포함된 오류를 반환해야 합니다 `-32602`.
- 클라이언트는 **해서는 안 됩니다** 고정된 페이지 크기를 가정해서.

의 [캐싱 사양](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
은 서버가 <strong>반드시</strong> 동일한 `cacheScope` 을 특정 목록 요청의 모든 응답 페이지에 적용해야 한다고
추가로 명시합니다.

연습: Python에서 커서를 다음과 비교해 보세요 `None`. `if not cursor` 그리고
`if cursor:` 둘 다 `""` 를 '페이지가 더 없음'으로 취급하므로 순회가 일찍 멈춰
목록의 나머지 부분을 조용히 누락합니다. TypeScript에서는 참·거짓 여부를 검사하는 대신
`undefined` 와 비교하세요.

의 [페이지 매김 테스트](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 는 작은
픽스처 서버를 사용하며, 첫 `nextCursor` 값은 `""`입니다. 각 사례를
따로 확인합니다:

| 테스트 | 요청 | 입증하는 내용 |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | 커서 없음 | 서버가 첫 페이지를 반환하며, 해당 페이지의 `nextCursor` 값은 `""`이고, 이는 뒤에 결과가 더 있음을 뜻합니다. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | 서버가 첫 페이지가 아닌 두 번째 페이지를 반환합니다. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | 순회는 커서 없이 요청한 다음 `""`을 보내고, 이어서 `page-3`을 보내며, 항목 다섯 개를 모두 반환하고 각 페이지에 동일한 `ttlMs` 및 `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | 이 있습니다. `cursor: ""` | SDK 클라이언트는 커서가 없는 페이지에 대해서만 캐시했습니다. 이 `""` 요청은 여전히 서버에 도달했습니다. |

테스트를 직접 확인하려면 `if cursor is None` 의 `iter_pages` 를
`if not cursor` 로 변경하고 테스트를 실행하세요. 첫 번째 페이지만 가져오므로 순회 테스트가 실패합니다.
그런 다음 변경 사항을 되돌리세요.

## 커서 전략 선택하기

| 데이터 | 적절한 접근 방식 | 중요한 제한 사항 |
| --- | --- | --- |
| 변경 불가능한 카탈로그 | 정확한 버전 관리 책갈피 | 오래된 버전 거부 |
| 변경되는 테이블 | 안정적인 키와 타이브레이커 | 삽입/및 삭제 동작 정의 |
| 특정 시점으로 고정된 스냅샷 보고서 | 스냅샷 ID와 마지막 키 | 보관된 스냅샷 만료 |
| 비공개 쿼리 | 보호된 상태를 호출자에 연결 | 모든 페이지에서 권한 재확인 |

여러 행의 정렬 값이 같을 때 타이브레이커는 고유한 추가 값을 뜻하며,
예를 들어 항목 ID처럼 일관된 순서를 부여하는 값입니다.

불투명하다는 말은 암호화되어 있거나 추측할 수 없다는 뜻이 아닙니다. 커서는 인증 수단이
아니며 항목을 읽을 권한을 부여하지도 않습니다. Base64는 데이터를 텍스트로 나타내며 쉽게
디코딩할 수 있으므로 암호화가 아닙니다. Base64만으로는 무결성이나
기밀성이 보장되지 않습니다. 민감한 데이터의 경우 커서 상태를 검증된 호출자,
쿼리, 정렬 순서, 데이터 세트 버전 및 만료 시각에 연결하세요. 변조되었거나
만료된 상태는 거부하고 커서에 비밀 정보를 넣지 마세요.

데이터베이스에서는 데이터 소스에서 정렬, 필터링 및 페이지 제한을 적용하세요.
모든 행을 불러온 다음 잘라내도 메모리 부담은 해결되지 않습니다.
디렉터리의 순회 순서가 페이지 요청 간에 안정적이라고 가정하지 마세요.

## 동작 검증하기

의 [프로토콜 테스트](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) 는 실제 SDK
클라이언트와 하위 프로세스를 사용합니다. 다음을 검증합니다:

- 세 페이지 모두 항목 수가 제한되고, 순서가 유지되며, 누락이나 중복 없이 완전합니다.
- 마지막 페이지에는 다음 페이지를 가리키는 커서가 없습니다.
- 첫 페이지를 반복 요청하면 같은 결과가 나옵니다.
- 잘못되었거나 오래된 커서는 성공처럼 보이는 페이지를 반환하지 않고 실패합니다.
- 목록에 있는 리소스는 읽을 수 있고, 알 수 없는 리소스는 실패합니다.
- 현재 결과 유형과 캐시 필드가 포함되어 있습니다.

의 [페이지 매김 테스트](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 는
생략된 커서와 빈 문자열 커서를 별도로 확인합니다. 자세한 내용은
[빈 커서와 생략된 커서 구분하기](#tell-an-empty-cursor-from-an-omitted-one).
를 참조하세요. 이 디렉터리에서 다음 두 파일을 실행하세요:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

를 사용해 [Inspector CLI를 설정한](../README.md#inspector-cli-setup)후 다음을 실행하세요:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Inspector의 목록 명령은 커서를 자동으로 따라가며 항목 열두 개를 모두 표시할 수 있습니다.
개별 네 항목 페이지를 확인하려면 SDK 테스트를 사용하세요.

## 학습 계속하기

**확인해 보세요:** 클라이언트가 왜 `nextCursor` 를 변경하지 않고 그대로 전달해야 할까요? 책갈피의 의미는 서버가
정하므로 이를 만들거나 변경하면 잘못된 페이지가 선택되거나 잘못된 커서 오류가 발생할 수 있습니다.
제한된 페이지 세 개를 순회하고 커서는 권한 부여가 아님을 배웠습니다. 다시

로 돌아가
세요 [실습 구현](../README.md)으로 가거나
계속해서 [모범 사례](../../08-BestPractices/README.md) 와
[사례 연구](../../09-CaseStudy/README.md)를 살펴보세요. 더 자세한 컨텍스트 관리 내용은
선택 강의인 [컨텍스트 엔지니어링](../../05-AdvancedTopics/mcp-contextengineering/README.md) 을 참조하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->