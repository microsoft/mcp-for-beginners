# 다중 왕복 사용자 입력

이 강의에서는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

원래 도구 요청을 열린 상태로 유지하지 않고 사용자에게 메모 스타일을 선택하도록 요청합니다
열려 있습니다. 서버는 `input_required`를 반환하고, 클라이언트는 결정을 받은 뒤
새 요청 ID로 재시도합니다. 이 도구는 텍스트만 미리 보기합니다.
모델을 호출하거나 파일을 저장하거나 실제 작업을 수행하지 않습니다.

## 학습 목표

- 각 요청의 클라이언트 기능에 폼 방식 입력 요청 기능을 알립니다.
- 을 인식하고 `input_required`, `inputRequests`및 보호된 `requestState`.
- 상태를 변경 없이 그대로 되돌려 보내고 `inputResponses` 새 JSON-RPC ID를 사용합니다.
- 수락, 거절, 취소, 잘못된 답변, 만료된 상태를 처리합니다.
- 재생 방지를 주장하거나 사용자 입력을 권한 부여로 간주하지 않고, 이어지는 요청을 호출자와 인수에
  연결합니다.
- 클라이언트가 인식하지 못하는 `resultType` 을
  완료된 것으로 간주하지 말고 거부합니다.
- URL 방식 입력 요청으로 비밀 정보를 수집합니다. 정확한 목적지를 표시하고 동의를 요청하며, 미리 가져오지 않고, 결과를 확인하기 위해 원래 요청을 재시도합니다.
  결과를 확인하기 위해 원래 요청을 재시도합니다.

## 사전 요구 사항

다음을 완료하세요. [클라이언트 강의](../02-client/README.md) 및
[상태 비저장 요청](../17-stateless-core/README.md). 구현을 선택하세요:

| 언어 | 런타임 | 고정 SDK 버전 | 안내 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 솔루션](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 모듈형 패키지 2.4.0; Node 어댑터 2.1.2 | [TypeScript 솔루션](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` 및 ASP.NET Core 통합 2.4.1 | [C# 솔루션](solution/dotnet/README.md) |

클라우드 리소스나 모델 자격 증명은 필요하지 않습니다. 이는 저장소의
대상 버전 고정값이지, 지원이 시작된 최저 버전은 아닙니다. 자세한 내용은
[지원 최저 버전 표](../../working/mcp-2026-07-28-migration.md#sdk-support).
을 참조하세요. Java는 URL 방식 클라이언트만 제공합니다. 다음을 참조하세요:
[동등성 실습 (Java)](#parity-exercise-java). Rust는 여기서 구현되지 않았습니다.
Rust가 없다고 해서 SDK 기능이 제한된다는 뜻은 아닙니다.

## 교환을 실행하고 관찰하기

해당 언어의 README를 따르세요. 기본적으로 클라이언트는 실제 STDIO 서버를 시작합니다.
HTTP의 경우 서버를 다음으로 시작한 뒤 `--http`, 클라이언트에 다음을 전달하세요.
`--url http://127.0.0.1:8018/mcp` 를 클라이언트에 전달하세요.

| 단계 | 실제 동작 |
| --- | --- |
| 입력 전 | 클라이언트가 `preview_note` 를 `topic: "MCP"` 폼 입력 요청 기능 메타데이터와 함께 호출합니다. |
| 입력 필요 | 서버는 해당 요청을 다음으로 완료합니다. `resultType: "input_required"`, 메서드가 다음인 `style` 입력 요청과 보호된 이어가기 상태를 반환합니다. `elicitation/create`및 보호된 이어가기 상태를 반환합니다. |
| 사용자 결정 | 클라이언트는 다음을 요청합니다. `brief`, `detailed`, `decline`, 또는 `cancel`. 인식할 수 없는 입력은 승인으로 간주되지 않습니다. 서버에서 클라이언트로 요청을 푸시하지 않습니다. |
| 재시도 | 클라이언트는 같은 인수를 사용해 동일한 도구를 새 JSON-RPC ID와 정확한 `requestState`및 `inputResponses.style`로 호출합니다. 모든 필수 메타데이터를 다시 전송합니다. |
| 완료 | 서버가 상태와 답변을 검증한 뒤 다음을 반환합니다. `resultType: "complete"`. 수락하면 `brief` 이 생성되고 `brief note about MCP`거절하면/취소하면 메모가 없는 오류 결과가 생성됩니다. |

Python과 TypeScript는 두 호출을 명시적으로 보여 줍니다. C는# SDK의
입력 요청 처리기와 자동 재시도를 사용합니다. 와이어 테스트는 새 ID,
변경되지 않은 상태, 인수, 입력 응답을 가정하지 않고 검증합니다.

해당 기능 없이 폼 입력을 요청하면 다음이 반환됩니다. `-32021`. Python과 C는#
각 도구 호출에서 이를 명시적으로 확인합니다. TypeScript의 입력 요청 도우미는
답변이 누락되어 다시 묻는 경우를 포함해 입력 요청을 반환할 때 이를 확인합니다.
이미 완료된 미리 보기에는 입력 요청 기능이 필요하지 않습니다. 세 SDK
클라이언트 모두 재시도에서도 폼 입력 요청 기능을 계속 알립니다.

### 확인 `resultType` 행동하기 전에

의 [기본 프로토콜](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
은 결과에 대한 세 가지 규칙을 정합니다:

- 결과에는 <strong>반드시</strong> 포함되어야 합니다. `resultType`. 2026-07-28 리비전의 서버가 이 필드를
  누락하면 유효하지 않은 결과를 보낸 것입니다.
- 클라이언트가 인식하지 못하는 `resultType` 값은 <strong>반드시</strong> 유효하지 않은 것으로 간주해야 합니다.
  지원되는 값은 핵심 값과 `complete` 및
  `input_required`기능을 통해 알린 확장 기능의 값입니다.
  . 이 클라이언트는 아무것도 알리지 않습니다.
- 클라이언트는 <strong>반드시</strong> 값이 없는 경우를 `resultType` 로 간주해야 합니다. `complete` 이는
  해당 필드를 보내지 않는 이전 프로토콜 리비전의 서버와의
  하위 호환성을 위한 경우에만 해당합니다.

Python SDK는 2026-07-28 `resultType` 연결에서
가 없는 도구 결과를 거부하지만, `"mystery"`와 같은 알 수 없는 문자열은 허용합니다. Python
클라이언트는 간단한 `known()` 검사를 추가해 그 차이를 보완하며, 오류를 발생시킵니다.
결과를 출력하는 대신 오류를 발생시킵니다. `test_result_type.py` 실제 서버를 대상으로 두 경우를 모두 검증합니다.
실제 서버를 대상으로 두 경우를 모두 검증합니다.

## 이어가기 상태 보호

> [!WARNING]
> HTTP 모드는 교육용 공개 ID인 `Bearer local-alice` 및
> `Bearer local-bob`를 사용합니다. 이는 프로덕션 인증이 아닙니다. 다른 로컬
> 사용자가 둘 중 하나를 가장할 수 있습니다. 리스너는 루프백에 바인딩되고 Host를 제한하며,
> 브라우저 Origin 헤더를 거부합니다. 외부에 노출하거나 터널링하지 마세요.

서버는 이 로컬 경계에서 신원을 확인하며, `clientInfo`
또는 도구 인수에서 신원을 가져오지 않습니다. STDIO는 프로세스 경계를 사용하며 `local-process`.
프로덕션 배포에는 독립적으로 검증된 자격 증명과 호출별
권한 부여가 필요합니다.

| 구현 | 상태 보호 |
| --- | --- |
| Python | `RequestStateSecurity` 은 프로세스 내에서 무작위 키, 만료 시간, SDK 요청 바인딩, 호출자 바인딩 콜백을 사용합니다. |
| TypeScript | `createRequestStateCodec` 는 무작위 키와 만료 시간을 사용합니다. 서명된 메서드/호출자 바인딩과 보호된 도구/토픽 값을 사용하며, 재시도 시 이를 확인합니다. 토큰은 서명되지만 **암호화되지는 않습니다**. |
| C# | 는 ASP.NET Core의 임시 만료형 데이터 보호를 사용합니다. 보호된 호출자, 메서드, 도구, 토픽을 재시도 시 확인합니다. 키는 사용자 프로필에 기록하지 않습니다. |

상태는 10분 후 만료됩니다. 테스트에서는 `SAMPLE_STATE_TTL_SECONDS=1` 를
설정해 오래 기다리지 않고 만료를 테스트합니다. 모든 구현은 재시작 시 키를 잃습니다.
실제 다중 인스턴스 배포에는 안전하게 공유되는 키와 일관된 신원 경계가 필요합니다.
실제 다중 인스턴스 배포에는 안전하게 공유되는 키와 일관된 신원 경계가 필요합니다.

토큰을 클라이언트에 불투명하게 유지하고 비밀 정보를 토큰에 넣지 마세요. 무결성과
만료가 토큰을 일회용으로 만들지는 않습니다. 테스트에서는 유효한
이어가기 토큰을 의도적으로 재생해 동일한 무해한 미리 보기를 받습니다. 상태를 변경하는 도구에는
영속적인 호출자 바인딩 멱등성 또는 트랜잭션 방식의 nonce 소비가 필요합니다.
입력 유효성 검사와 사용자 동의는 권한 부여를 대체하지 않습니다.

## 동작 검증

각 언어는 실제 SDK 서버를 대상으로 동일한 다섯 가지 테스트를 실행합니다. 이 테스트는
두 전송 방식, 실제 SDK 클라이언트, 선언된 기능, 수락,/거절,/
취소, 유효하지 않은 스타일, 누락된 답변, 변조, 호출자/토픽 변경,
만료, 안전한 재생을 다룹니다. 전달 HTTP 기록기는 SDK 클라이언트의
새 재시도 ID와 정확한 상태 반향을 확인합니다. 테스트는 테스트에서 시작한
클라이언트에만 결정적인 답변을 제공하며, 일반 클라이언트는 사용자의 선택을 기다립니다.

최신 모드의 Inspector 2.18.0을 사용해 각 서버를 검색하고 다음을 나열합니다. `preview_note`.
기록된 Inspector 2.17.0 확인에서는 **도구 검색만 다뤘으며**, 대화형 MRTR 완료는 다루지 않았습니다. 전체 입력 교환에는 SDK 클라이언트나 테스트를 사용하세요.
전체 입력 교환에는 SDK 클라이언트나 테스트를 사용하세요.

HTTP 테스트는 서버가 실제 `server/discover`
요청에 응답한 후에만 시작합니다. 공통 `readiness.py` 도우미는 최대 20초 동안 지수 백오프로 재시도하고, 마지막 오류와 함께 실패합니다.
따라서 컴퓨터가 느려도 잘못된 실패가 발생하지 않습니다.
서버는 URL을 출력하기 전에 수신 대기를 시작합니다.

## 자격 증명을 노출하지 않고 브라우저에서 요청하기

폼 방식은 안내 데스크 직원의 질문에 소리 내어 답하는 것과 같습니다. 직원이
답변을 듣고 전달합니다. URL 방식은 직원이 은행 소유의 사적인 칸으로
안내하는 것과 같습니다. 그 칸에서 PIN을 입력하면 직원은 이를 듣지 못합니다.
돌아오면 직원이 은행에 다시 묻고, 은행은 절차가 완료됐는지 알려 줍니다.
돌아오면 직원이 은행에 다시 묻고, 은행은 절차가 완료됐는지 알려 줍니다.

이 실습에서 안내 데스크 직원은 MCP 클라이언트이고, 칸은 서버가
에서 호스팅하는 작은 페이지이며, 다시 묻는 것은 원래 도구 `127.0.0.1`호출의 재시도입니다. 해당
도구는 `demo_forecast` 가짜 예보를 반환하기 전에 가짜 API 키가 필요합니다.
키는 클라이언트, 로그, 모델 어디에도 전달되지 않습니다.
이 부분은 Python으로만 구현되어 있습니다.

### 폼 방식 또는 URL 방식 선택

| | 폼 방식 (`preview_note`) | URL 방식 (`demo_forecast`) |
| --- | --- | --- |
| 서버가 보냄 | `mode: "form"`, `message`, 그리고 `requestedSchema` | `mode: "url"`, `message`, 그리고 `url`를 보냅니다. 필드는 없습니다. |
| 사용자 답변 위치 | 클라이언트 자체 UI에서 | 브라우저의 서버 페이지에서 |
| 클라이언트가 반환 | `accept` 하며 `content`, `decline`, 또는 `cancel` | `accept` (동의만), `decline`, 또는 `cancel`를 반환합니다. 내용은 없습니다. |
| 답변을 보는 사람 | 클라이언트, 그다음 서버 | 서버만 |
| 사용 목적 | 메모 스타일과 같은 민감하지 않은 선택 | 비밀번호, API 키, 액세스 토큰, 결제 자격 증명 |
| 클라이언트 동의 | `elicitation.form` (빈 `elicitation` 객체도 폼 방식을 의미합니다.) | `elicitation.url` |

> [!IMPORTANT]
> 서버는 <strong>절대로</strong> 폼 방식으로 비밀번호, API 키, 액세스 토큰 또는 결제 자격 증명을 요청해서는 안 되며,
> 그러한 항목에는 <strong>반드시</strong> URL 방식을 사용해야 합니다.
> ([입력 요청: 사용자 상호작용 모델](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> 데모에서도 비밀번호 필드를 폼에 추가하지 마세요.

### 교환 절차 따라가기

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **기능 사용 선언.** 클라이언트는
   `{"elicitation": {"form": {}, "url": {}}}` 를 각 요청의
   `_meta["io.modelcontextprotocol/clientCapabilities"]`에 선언합니다. 서버는 <strong>절대로</strong>
   클라이언트가 지원하지 않는 모드를 보내서는 안 됩니다.
   ([기능](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   이 없으면 `url`서버는 오류를 반환합니다. `-32021` 와 함께
   `data.requiredCapabilities` 링크를 만들지 않습니다. 비밀 정보에는 폼 방식을 사용할 수 없으므로 폼 방식으로 대체하지 않습니다.
   Python SDK는 어떤
   를 전달하더라도 두 모드를 모두 알리므로 `elicitation_callback`를 사용합니다. `url_client.py` 취소된
   폼 요청은 렌더링하지 않습니다.
2. **불투명하게 연결.** 링크 끝에는 무작위 32자 ID가 붙습니다. 이 ID에는
   사용자 이름, 도시, 키가 포함되지 않습니다. 서버는 소유자와 만료 시간을 자체
   메모리에 보관하고 동일한 ID를 `requestState`에 넣습니다. 이는 `MCPServer` 로 봉인되어
   클라이언트가 읽거나 변경할 수 없습니다.
3. **동의 요청.** 클라이언트는 요청 서버와 요청 이유,
   전체 URL, 강조 표시된 호스트를 보여 주며, Punycode,
   URL 안의 텍스트, 비HTTPS 페이지에 대한 경고도 표시합니다. 오직 `@`만 브라우저를 열며, 다른 어떤 `open` 답변이든 취소로 처리됩니다. 클라이언트는 URL이나 해당 메타데이터를 가져오지 않습니다.
   클라이언트는 URL이나 해당 메타데이터를 가져오지 않습니다.
4. **별도 경로로 완료.** 페이지는 요청을 시작한 동일한 사용자에게서, 자체 출처에서만, 한 번만 키를 받습니다.
   요청을 시작한 동일한 사용자에게서, 자체 출처에서만, 한 번만 키를 받습니다.
5. **결과를 확인하기 위해 재시도.** `accept` 는 "동의했습니다"라는 뜻이지, "완료했습니다"라는 뜻은 아닙니다.
   클라이언트는 원래 `tools/call` 를 새 JSON-RPC ID와 함께 재시도합니다. 그리고
   동일한 인수, 정확한 `requestState`및 `inputResponses.connect`.
   서버는 자체 저장소를 확인합니다. 페이지가 아직 완료되지 않았다면 서버는
   동일한 링크가 포함된 다른 `input_required` 를 반환하고, 클라이언트는
   동의를 다시 요청하지 않습니다.
   ([URL 방식 입력 요청](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

2026-07-28 리비전에서는 `notifications/elicitation/complete` 및
`elicitationId` 필드가 제거되었습니다. 클라이언트는 원래
요청을 재시도해 결과를 확인하며, 재시도를 연결해야 하는 서버는 자체 식별자를
`requestState` ([변경 로그 항목 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
완료 알림을 기다리지 마세요.

### URL 모드 실습 실행

다음에서 `solution/python`을 사용하고, 다음에서 제공하는 환경을 활성화한 상태로
[Python 솔루션](solution/python/README.md) 활성화합니다:

```powershell
python -W error url_client.py
```

입력합니다 `open`을 입력합니다. 기본 브라우저에서 페이지가 열립니다. 다음 사용자로 로그인합니다: `local-process`,
예를 들어 다음과 같은 임의 키를 입력합니다: `demo-key-12345` (8~64자의 문자, 숫자, 하이픈 또는
밑줄), 그리고 선택합니다 <strong>연결</strong>. 터미널로 돌아가 Enter 키를 누릅니다.
포트와 링크 ID는 실행할 때마다 달라집니다:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

완료하기 전에 Enter 키를 누르면 두 번째
`input_required` 줄이 표시되며 `The server says the browser step isn't finished yet.`
다시 실행하고 다음을 입력하면 `decline` 성공하지 않았음을 명확히 확인할 수 있습니다:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

를 사용하면 `--no-browser` 브라우저를 여는 대신 URL을 출력합니다. HTTP의 경우
을 실행하고 `python -W error url_server.py --http` 을 한 터미널에서 실행한 다음
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` 을 다른 터미널에서 실행합니다.
클라이언트는 다음을 보냅니다: `Bearer local-alice`. 그러면 페이지에서 다음 사용자로 로그인합니다: `local-alice`.
이러한 교육용 로그인 정보는 공개되어 있습니다. 실제 페이지에서는 다음과 같은 자체 로그인을 사용합니다:
OpenID Connect 세션.

### 실습에서 보안 규칙을 충족하는 방법

모든 규칙은 다음의
[정보 요청 페이지](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
에서 가져왔으며, 별도 표시가 없는 한 동일합니다.

| 규칙 | 강도 | 이 실습에서의 적용 |
| --- | --- | --- |
| 정보를 요청하는 서버 표시 | 클라이언트 <strong>반드시</strong> | 프롬프트에 서버와 전송 방식이 표시됩니다. |
| 명확한 거부 및 취소 옵션 제공 | 클라이언트 <strong>반드시</strong> | `decline` 및 `cancel` 을 프롬프트에 표시하고, `cancel` 대기 중에도 표시합니다. |
| URL이나 해당 메타데이터를 미리 가져오지 않음 | 클라이언트 **절대 해서는 안 됨** | 클라이언트는 페이지에 연결하지 않습니다. 테스트에서는 모든 페이지 요청을 셉니다. |
| 명시적 동의 없이 URL을 열지 않음 | 클라이언트 **절대 해서는 안 됨** | 오직 `open` 만 브라우저를 실행합니다. |
| 동의 전에 전체 URL 표시 | 클라이언트 <strong>반드시</strong> | `Full URL:` 줄에 비ASCII 문자를 이스케이프하여 표시합니다. |
| 도메인을 강조하고 Punycode 경고 표시 | 클라이언트 **하는 것이 좋음** | `Destination: >>> host <<<` 및 경고를 표시합니다. |
| 클라이언트와 모델이 콘텐츠나 입력 내용을 볼 수 없도록 URL 열기 | 클라이언트 <strong>반드시</strong> | 시스템 브라우저에서 엽니다. 클라이언트는 페이지를 읽지 않습니다. |
| URL에 최종 사용자 데이터나 사전 인증된 접근 정보가 없음 | 서버 **절대 해서는 안 됨** | 링크에는 무작위 ID만 포함되며 페이지에서 로그인이 필요합니다. |
| 단계를 완료하는 사용자와 시작한 사용자가 동일함 | 서버 <strong>반드시</strong> | 페이지 로그인은 링크를 만든 호출자와 일치해야 합니다. |
| 정보 요청을 클라이언트 및 사용자 ID에 연결 | 서버 <strong>반드시</strong> | 링크와 봉인된 `requestState` 은 호출자에 연결됩니다. |
| 자격 증명은 클라이언트를 거치지 않으며 서버는 이를 클라이언트로 보내지 않음 | <strong>반드시</strong> ([OAuth 흐름 섹션](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | 도구 결과에는 키가 서버에 남아 있었다는 내용만 표시됩니다. |
| 거부 및 취소 처리 | 서버 <strong>반드시</strong> | 서버는 링크를 폐기하고 오류 결과를 반환합니다. |
| 개발 환경이 아니면 HTTPS 사용 | 서버 **하는 것이 좋음** | 루프백 HTTP는 이 실습에서만 사용합니다. |

이러한 선택은 연습용이며 프로토콜 규칙은 아닙니다. 각 링크는 한 번만 작동하고
10분 후 요청 상태와 함께 만료되며 페이지는 `Host`
및 `Origin` 을 확인하고 `no-store` 제한적인 콘텐츠 보안 정책을 전송합니다.
URL 모드는 타사 서비스에 연결합니다. MCP 서버에 로그인하는 방식은 아닙니다.
서버는 **절대 해서는 안 됨** 사용자 인증을 자체적으로 처리하기 위해 URL 모드에 의존합니다.

### URL 모드 확인

에서 `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

다음을 확인합니다: `Ran 27 tests` 및 `OK`. 테스트에서는 삽입된 콜백을 통해 사용자 대신 응답하고 로컬 HTTP 클라이언트로 브라우저 역할을 수행하므로
실제 브라우저는
열리지 않습니다.

| 입증된 내용 | 의 테스트에서 `test_url_mode.py` 별도 표시가 없는 한 |
| --- | --- |
| 로컬 옵트인 | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| 정확한 대상 및 동의 | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| 사전 가져오기 없음 | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| 불투명한 상관관계 ID | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| 비밀 정보는 클라이언트에 노출되지 않음 | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| 결과를 위한 재시도, 아니요 `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| 폼과 URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| 거부는 명확한 비성공 결과 | `test_decline_discards_the_link_and_a_replay_starts_over` |
| 동일한 사용자가 시작하고 완료 | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| 알 수 없는 `resultType` 은 유효하지 않음 | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### 동등성 연습 (Java)

URL 모드 클라이언트를 Java SDK의 최신 API로 포팅합니다
(`io.modelcontextprotocol.modern`). 완성된 답은
[Java URL 모드 클라이언트](solution/java/README.md)에 있습니다. 클라이언트 전용이며 다음과 통신합니다:
Python `url_server.py`.

1. 각 요청의 클라이언트 기능에 `elicitation.url` 을 선언합니다.
2. 도구가 다음을 반환하면 `input_required` URL 모드 요청과 함께 다음을 출력합니다:
   서버 이름, 전체 URL, 호스트를 출력한 다음 `open`, `decline`또는
   `cancel`.
3. 다음 이후에만 URL을 엽니다: `open`, 다음 방법으로 `java.awt.Desktop.browse` 또는
   출력합니다. 클라이언트에서 해당 URL로 HTTP 요청을 보내지 마세요.
4. 원래 요청을 `tools/call` 새 요청 ID와 동일한
   인수 및 정확한 `requestState`으로 재시도합니다. `inputResponses.connect`.
5. 다음이 아닌 모든 `resultType` 을 거부합니다: `complete` 또는 `input_required`.
6. 대상을 다음으로 지정하고 `url_server.py --http` 동일한
   `complete:` 및 `error: decline:` 줄이 출력되는지 Python 클라이언트와 비교해 확인합니다.

완성된 답에는 JUnit 테스트가 4개 있으며 `parity_check.py` 6개 시나리오를 실행해
Java 및 Python의 출력을 줄 단위로 비교합니다. 한 가지 미해결 문제가 있습니다:
Java SDK 2.2.0은 `resultType` 이 없는 결과를 `complete`로 허용하며,
2026-07-28 서버에서 온 결과도 마찬가지입니다. 동등성 테스트에서 이를 기록합니다. 실제 브라우저를 여는 것은
**검증되지 않음**; 자동화 검사에서는 `--no-browser`.

## 대체되는 항목

정보 요청에는 현재의
[MRTR 패턴을 사용합니다](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
사용 중단된 Sampling 또는 Roots 페이로드를 권장 API로 바꾸지는 않습니다.
모델 생성을 위해서는 기존의
[직접 공급자 클라이언트](../03-llm-client/README.md) 또는
[모델 직접 호출을 사용합니다 (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
컨텍스트에는 [허용 목록에 등록된 문서 인수를 사용합니다](../17-stateless-core/README.md).
3.14강에서 옮겨진 내용을 보려면 [을 참조하세요](../14-sampling/README.md) 및
[사용 중단된 레지스트리도 참조하세요](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## 출처 정보

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  및 `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR 가이드](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  및 `packages/server/src/server/requestStateCodec.ts`
  ([출처](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  및 `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([출처](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL 모드는 설치된 `mcp==2.3.0` 유형과 `ElicitRequestURLParams` 을 사용하며
  `InputRequiredResult` (`mcp_types/_types.py`). 클라이언트 기능은
  에서 가져옵니다 `ClientSession` (`mcp/client/session.py`). 여기서는
  이 설정될 때마다 폼 및 URL `elicitation_callback` 모드를 함께 선언합니다.
- 명세: [정보 요청](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [다중 왕복 요청 (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` 규칙](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  및 [변경 기록](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

기록된 실행 및 제한 사항은 다음에 있습니다: [마이그레이션 보고서](../../working/mcp-2026-07-28-migration.md).
다음으로 돌아가기: [모듈 학습 경로](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->