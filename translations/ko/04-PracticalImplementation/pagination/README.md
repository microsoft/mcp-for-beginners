# 페이지네이션 및 대규모 결과 집합

이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 중급. **예상 소요 시간:** 설정 시간 제외 45~90분
및 다운로드. CPython `3.13.17` 과 공식 `mcp` SDK `2.3.0`.

시작하기 전에 [실습 구현](../README.md) 을 완료하거나
표준 입력을 통해 Python 클라이언트와 서버를 실행하는 데/표준 출력
(`stdio`)에 익숙해야 합니다. 커서는 다음 페이지를 가리키는 서버 제공 책갈피입니다.
불투명 커서는 클라이언트가 해석하지 않는 값으로 취급하는 커서입니다.

제한된 페이지를 반환하고 불투명 커서를 전달하며 안정적인 정렬을 유지하고
잘못된 커서를 거부하는 방법을 배웁니다. 실행 가능한
[서버](../../../../04-PracticalImplementation/pagination/server.py) 와 [클라이언트](../../../../04-PracticalImplementation/pagination/client.py) 는 공식 SDK를 사용합니다.

## 왜 페이지네이션을 사용하나요?

전체 데이터베이스나 디렉터리를 반환하면 메모리가 고갈되고 첫 번째
유용한 응답을 받기까지 지연되며 클라이언트의 컨텍스트 또는 요청 예산을 초과할 수 있습니다. 가져와서
한 번에 제한된 페이지 하나씩 처리하세요.

MCP는 `tools/list`, `resources/list`,
`prompts/list`및 `resources/templates/list`에서 커서 페이지네이션을 지원합니다. 페이지에는 항목과
다음 페이지가 있는 경우 `nextCursor`가 포함됩니다. 클라이언트는 다음 요청에서 이 값을 그대로
`cursor` 로 전송합니다. 값이 없거나 null이면 `nextCursor` 탐색을 종료합니다.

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

클라이언트가 자체 하위 프로세스를 시작하고 항목 이름 12개를 모두 JSON으로 출력합니다.
테스트 모음은 이 카탈로그, 빈 커서 픽스처, 캐싱 실습
및 실습용 Python 예제를 다룹니다.
다음을 확인하세요 `"items": ["Item 001", ... "Item 012"]` 및
`"supported_versions"` 가 포함된 `2026-07-28`. 정확한 JSON이
한 줄로 출력됩니다. 일찍 중단하려면 Ctrl+C를 누르세요.

PowerShell에서 활성화가 차단되면 대신 인터프리터를 직접 사용하세요:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
그런 다음 `.\.venv\Scripts\python.exe client.py` 및
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` 이후
설치. 가져오기에 실패하면 설치 명령이 현재 환경에서 성공했는지
확인하세요.

**Windows 문제 해결:** 를 사용하더라도 검색 시간 초과가 발생할 수 있습니다. 클라이언트 또는 테스트가
`PYTHONUNBUFFERED=1`를 기다리다 시간 초과되면 Python 및
`server/discover`버전을 확인하고 오류를 기록하세요. `mcp` 카탈로그를 모두 탐색했다고 가정하지 마세요.
과

카탈로그는 공개되어 있고 변경되지 않으며 의도적으로 작게 구성되어 있습니다. 리소스 12개가
페이지당 4개씩 제공됩니다. 이 예제는 데이터베이스 성능이나
권한 부여를 보여주지는 않습니다. 두 엔드포인트 모두 로컬 stdio 프로세스이며 원격 서비스가 아닙니다.

## 구현 이해하기

### 서버 콜백

[server.py](../../../../04-PracticalImplementation/pagination/server.py) 는 저수준 SDK의 `on_list_resources` 콜백을
사용합니다. 페이지네이션을 명시적으로 제어해야 하기 때문입니다. 콜백은
요청이 도착했을 때 SDK가 호출하는 함수입니다. 이 콜백은 페이지네이션
매개변수를 받아 `ListResourcesResult`를 반환합니다. SDK는 서버의
세부 정보와 캐시 힌트를 추가합니다. private는 결과를 공유 캐시에 넣지 않는다는 뜻이고,
수명이 0이면 새 결과로 재사용하지 않아야 한다는 뜻입니다.

서버는 카탈로그
버전에 대해 발급할 수 있는 정확한 책갈피만 인식합니다 `v1`. 임의의 입력을 검증되지 않은 목록 오프셋으로 변환하지 않습니다.
비어 있거나 형식이 잘못되었거나 범위를 벗어나거나 오래된 커서는 `-32602`
(`Invalid Params`)를 반환하며, 첫 페이지부터 조용히 다시 시작하지 않습니다. 이
서버는 `""`를 발급하지 않으므로 여기서 빈 커서는 서버가 발급하지
않은 커서일 뿐입니다. 다른 서버는 `""` 를 실제 커서로 발급할 수 있습니다. 자세한 내용은
[빈 커서와 생략된 커서 구분하기](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` 같은 카탈로그에 있는 URI만 확인합니다. 알 수 없는
항목에도 `-32602`.

이러한 책갈피의 문자열 표현은 클라이언트 API가 아닙니다. 클라이언트는
이를 파싱하거나 증가시키거나 직접 만들어서는 안 됩니다.

### 클라이언트 탐색

[client.py](../../../../04-PracticalImplementation/pagination/client.py) 는 현재 프로토콜을 선택하고 다음을 전송합니다
`server/discover` 서버가 지원하는 기능을 묻습니다. 버전을 선택하면 SDK가
미리 채운 검색 결과도 보유합니다. 이 로컬 결과만으로는 서버에 요청이
전달되었다고 입증할 수 없으므로 클라이언트는 실제 응답을 확인하고
사용합니다.

그런 다음 탐색은 다음과 같이 진행됩니다:

1. 커서 없이 첫 페이지를 요청합니다.
2. 반환된 항목을 처리하고 해당 리소스를 읽습니다.
3. 를 `next_cursor` 변경하지 않고 그대로 전달합니다.
4. 다음 커서가 없을 때만 중단합니다. 검사는 `cursor is None`이므로
   빈 문자열 커서가 있으면 탐색을 계속합니다.
5. 무한 루프를 방지하기 위해 반복된 커서를 거부합니다.

의 `iter_pages(client)` 도우미 함수는 [client.py](../../../../04-PracticalImplementation/pagination/client.py) 에서 1,
3, 4, 5단계를 구현하며 한 번에 한 페이지씩 반환합니다.

이 작은 예제는 읽기 쉬운 출력을 위해 항목 이름 12개를 누적합니다.
대규모 데이터 집합에서는 모든 항목을 보관하는 대신 루프 안에서 각 페이지를 처리하거나
반환하세요. 또한 애플리케이션 예산에 따라 총 페이지 수, 경과 시간 및 후속
리소스 읽기를 제한하세요.

## 빈 커서와 생략된 커서 구분하기

가 없는 요청은 `cursor` 첫 페이지를 요청합니다. 가 포함된 요청은
`cursor: ""` 서버가 빈 문자열로 지정한 페이지를 요청합니다.
서로 다른 요청이므로 다르게 처리해야 합니다.

의 [페이지네이션 사양](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
에는 다음과 같이 명시되어 있습니다:

- 클라이언트는 <strong>반드시</strong> 커서를 불투명 토큰으로 취급해야 합니다.
- 빈 문자열은 유효한 커서이므로 <strong>절대로</strong> 결과의
  끝으로 취급해서는 안 됩니다.
- 클라이언트는 <strong>가능하면</strong> 가 없는 경우를 결과의 끝으로 취급해야 합니다. `nextCursor` 로
- 잘못된 커서는 <strong>가능하면</strong> 코드가 포함된 오류를 반환해야 합니다 `-32602`.
- 클라이언트는 <strong>절대로</strong> 고정된 페이지 크기를 가정해서는 안 됩니다.

의 [캐싱 사양](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
에는 서버가 <strong>반드시</strong> 동일한 `cacheScope` 을 목록 요청 하나의 모든 응답 페이지에 적용해야 한다고 명시되어 있습니다
.

실습: Python에서 커서를 `None`. `if not cursor` 와 비교하고
`if cursor:` 모두 `""` 를 "페이지가 더 이상 없음"으로 처리하므로 탐색이 일찍 중단되어 목록의 나머지 항목을 조용히 누락합니다. TypeScript에서는 참/거짓 여부를 검사하지 말고
와 비교하세요.
`undefined` 를 사용하세요.

의 [페이지네이션 테스트](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 는 첫 번째
가 `nextCursor` 인 소규모 `""`픽스처 서버를 사용합니다. 각 경우를
별도로 검사합니다:

| 테스트 | 요청 | 검증 내용 |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | 커서 없음 | 서버가 첫 페이지를 반환하고 해당 페이지의 `nextCursor` 는 `""`이며, 이는 결과가 더 있음을 뜻합니다. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | 서버가 첫 페이지가 아닌 두 번째 페이지를 반환합니다. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | 탐색은 커서 없이 요청한 다음 `""`을 전송하고, 이어서 `page-3`를 전송하며 항목 5개를 모두 반환하고 모든 페이지에 동일한 `ttlMs` 및 `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | 첫 페이지를 캐시한 뒤 `cursor: ""` | SDK 클라이언트는 커서가 없는 페이지에 한해서만 캐시했습니다. 해당 `""` 요청은 여전히 서버에 전달되었습니다. |

직접 테스트를 확인하려면 `if cursor is None` 의 `iter_pages` 를
`if not cursor` 로 바꾼 뒤 테스트를 실행하세요. 탐색 테스트에서는 첫
페이지만 가져오므로 실패합니다. 이후 변경 사항을 되돌리세요.

## 커서 전략 선택하기

| 데이터 | 적합한 접근 방식 | 중요한 제한 사항 |
| --- | --- | --- |
| 변경되지 않는 카탈로그 | 정확한 버전 지정 책갈피 | 오래된 버전 거부 |
| 변경되는 테이블 | 안정적인 키와 타이브레이커 | 삽입/및 삭제 동작 정의 |
| 특정 시점으로 고정된 스냅샷 보고서 | 스냅샷 ID와 마지막 키 | 보관된 스냅샷 만료 |
| 비공개 쿼리 | 호출자에게 보호되고 연결된 상태 | 각 페이지에서 권한 재확인 |

정렬 값이 같은 행에는 일관된 순서를 정하는 고유한 추가 값인 타이브레이커가 필요합니다.
예를 들어 항목 ID가 이에 해당합니다.

불투명하다는 것은 암호화되었거나 추측하기 어렵다는 뜻이 아닙니다. 커서는 인증 수단도
항목을 읽을 권한도 아닙니다. Base64는 데이터를 텍스트로 나타내며 쉽게
디코딩할 수 있으므로 암호화가 아닙니다. Base64만으로는 무결성이나
기밀성이 보장되지 않습니다. 민감한 데이터의 경우 커서 상태를 검증된
호출자, 쿼리, 정렬 순서, 데이터 집합 버전 및 만료 시각에 연결하세요. 변조되었거나
만료된 상태는 거부하고 커서에 비밀 정보를 넣지 마세요.

데이터베이스에서는 데이터 소스에서 정렬, 필터링 및 페이지 제한을 적용하세요.
모든 행을 불러온 다음 일부만 선택해도 메모리 부담은 해결되지 않습니다.
페이지 요청 간에 디렉터리의 순회 순서가 안정적이라고 가정하지 마세요.

## 동작 검증

의 [프로토콜 테스트](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) 는 실제 SDK
클라이언트와 하위 프로세스를 사용합니다. 다음을 검증합니다:

- 세 페이지 모두 크기가 제한되고, 정렬되어 있으며, 빠짐이나 중복 없이 완전합니다.
- 마지막 페이지에는 다음 페이지를 가리키는 커서가 없습니다.
- 첫 페이지를 반복 요청해도 결과가 결정적입니다.
- 잘못되었거나 오래된 커서는 성공한 것처럼 보이는 페이지를 반환하지 않고 실패합니다.
- 목록에 표시된 리소스는 읽을 수 있고 알 수 없는 리소스는 실패합니다.
- 현재 결과 유형과 캐시 필드가 존재합니다.

의 [페이지네이션 테스트](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 는
생략된 커서와 빈 문자열 커서를 별도로 확인합니다. 이는
[빈 커서와 생략된 커서 구분하기](#tell-an-empty-cursor-from-an-omitted-one).
에서 설명한 내용입니다.

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

이 디렉터리에서 두 파일을 모두 실행하세요: [Inspector CLI 설정](../README.md#inspector-cli-setup)이 완료되면 다음을 실행하세요:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Inspector의 list 명령은 커서를 자동으로 따라가며 항목 12개를 모두 표시합니다.
SDK 테스트를 사용하여 항목 4개씩 구성된 개별 페이지를 확인하세요.

## 계속 학습하기

**확인해 보세요:** 클라이언트는 왜 `nextCursor` 를 변경하지 않고 그대로 전달해야 할까요? 서버가
책갈피의 의미를 정하기 때문입니다. 이를 새로 구성하거나 변경하면
잘못된 페이지를 선택하거나 잘못된 커서 오류가 발생할 수 있습니다.

제한된 페이지 세 개를 탐색했고 커서는
권한 부여가 아님을 배웠습니다. 다음으로 돌아가려면 [실습 구현](../README.md)으로 이동하거나
계속해서 [모범 사례](../../08-BestPractices/README.md) 및
[사례 연구](../../09-CaseStudy/README.md)를 살펴보세요. 컨텍스트 관리에 대한 자세한 내용은
선택 사항인 [컨텍스트 엔지니어링](../../05-AdvancedTopics/mcp-contextengineering/README.md) 강의를 참조하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->