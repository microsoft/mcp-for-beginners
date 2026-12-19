# 다중 왕복 사용자 입력

이 레슨의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

원래 도구 요청을 열어 둔 채로 기다리지 않고 사용자에게 메모 스타일을 선택하도록 요청합니다
열려 있지 않은 상태에서. 서버는 `input_required`를 반환하고, 클라이언트는 결정을 받아
새 요청 ID로 재시도합니다. 이 도구는 텍스트만 미리 봅니다. 다음을 호출하지 않습니다.
모델, 파일 저장 또는 실제 작업 수행.

## 학습 목표

- 각 요청의 클라이언트 기능에 폼 엘리시테이션을 알립니다.
- 을 인식하고 `input_required`, `inputRequests`를 비롯해 보호된 `requestState`.
- 상태를 변경 없이 그대로 되돌리고 `inputResponses` 새 JSON-RPC ID를 사용합니다.
- 수락, 거부, 취소, 잘못된 답변 및 만료된 상태를 처리합니다.
- 재생 방지라고 주장하거나 사용자 입력을 권한 부여로 취급하지 않고, 이어지는 요청을 호출자와 인수에
  연결합니다.
- 클라이언트가 인식하지 못하는 `resultType` 값은 완료된 것으로 취급하지 말고 거부합니다.
  완료된 것으로 처리하지 않습니다.
- URL 모드 엘리시테이션으로 비밀 정보를 수집합니다. 정확한 목적지를 표시하고 동의를 요청하며, 사전 가져오기를 하지 않고 결과를 위해 원래 요청을 재시도합니다.
  동의를 받고, 사전 가져오기는 절대 하지 않으며, 결과를 확인하려면 원래 요청을 재시도합니다.

## 사전 요구 사항

완료하세요: [클라이언트 레슨](../02-client/README.md) 및
[상태 비저장 요청](../17-stateless-core/README.md). 구현 언어를 선택하세요:

| 언어 | 런타임 | 고정 SDK 버전 | 안내 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 솔루션](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modular 패키지 2.4.0, Node 어댑터 2.1.2 | [TypeScript 솔루션](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` ASP.NET Core 통합 2.4.1 | [C# 솔루션](solution/dotnet/README.md) |

클라우드 리소스나 모델 자격 증명은 필요하지 않습니다. 이 버전은 저장소의
대상 버전 고정값이며, 지원이 시작된 가장 이른 버전은 아닙니다. 자세한 내용은
[지원 최소 버전 표](../../working/mcp-2026-07-28-migration.md#sdk-support).
를 참조하세요. Java에는 URL 모드 클라이언트만 있습니다. 자세한 내용은
[패리티 실습 (Java)](#parity-exercise-java)을 참조하세요. Rust는 여기에서 구현되지 않았습니다.
구현되지 않았다고 해서 SDK 기능이 제한된다는 뜻은 아닙니다.

## 교환 실행 및 관찰

해당 언어의 README를 따르세요. 기본적으로 클라이언트가 실제 STDIO 서버를 시작합니다.
HTTP의 경우 서버를 다음과 같이 시작한 다음 `--http`를 클라이언트에 전달합니다.
`--url http://127.0.0.1:8018/mcp` 를 클라이언트에 전달합니다.

| 단계 | 실제 동작 |
| --- | --- |
| 입력 전 | 클라이언트가 `preview_note` 를 호출합니다. 이때 `topic: "MCP"` 및 폼 엘리시테이션 기능 메타데이터를 포함합니다. |
| 입력 필요 | 서버는 해당 요청을 완료하고 `resultType: "input_required"`를 반환합니다. 여기에는 `style` 메서드가 `elicitation/create`인 입력 요청과 보호된 이어가기 상태가 포함됩니다. |
| 사용자 결정 | 클라이언트는 사용자에게 `brief`, `detailed`, `decline`또는 `cancel`를 묻습니다. 인식할 수 없는 입력은 승인으로 간주하지 않습니다. 서버에서 클라이언트로 요청을 푸시하지 않습니다. |
| 재시도 | 클라이언트는 동일한 인수와 새 JSON-RPC ID를 사용해 같은 도구를 호출하고, 정확한 `requestState`및 `inputResponses.style`를 전달합니다. 필요한 메타데이터도 모두 다시 전송합니다. |
| 완료 | 서버는 상태와 답변을 검증한 다음 `resultType: "complete"`을 반환합니다. 수락하면 `brief` 이 반환되고, 거부하면 `brief note about MCP`이 반환됩니다. 취소하면/메모 없이 오류 결과를 반환합니다. |

Python과 TypeScript는 두 번의 호출을 명시적으로 보여 줍니다. C# 는 SDK의
엘리시테이션 핸들러와 자동 재시도를 사용합니다. 와이어 테스트는 새 ID,
변경되지 않은 상태, 인수, 입력 응답을 가정하지 않고 검증합니다.

해당 기능 없이 폼 입력을 요청하면 `-32021`가 반환됩니다. Python과 C#
는 모든 도구 호출에서 이를 명시적으로 확인합니다. TypeScript의 엘리시테이션 도우미는 입력 요청을 반환할 때 확인하며, 답변이 없어서 다시 묻는 경우도 포함합니다.
답변 누락 후 다시 묻는 경우를 포함해 입력 요청을 반환할 때 확인합니다.
이미 완료된 미리 보기를 반환할 때 엘리시테이션을 요구하지는 않습니다. 세 SDK
클라이언트 모두 재시도에서도 폼 기능을 계속 알립니다.

### 확인 `resultType` 조치를 취하기 전에

의 [기본 프로토콜](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
은 결과에 대해 세 가지 규칙을 정합니다:

- 결과에는 <strong>반드시</strong> 가 포함되어야 `resultType`합니다. 개정판 2026-07-28의 서버가 이를 생략하면
  잘못된 결과를 보낸 것입니다.
- 클라이언트가 인식하지 못하는 `resultType` 값은 <strong>반드시</strong> 유효하지 않은 것으로 간주해야 합니다. 지원되는 값은 핵심 값과
  및 `complete` 그리고
  `input_required`을 통해 알린 확장 기능의 값입니다. 이 클라이언트는 기능을 알리지 않습니다.
  기능입니다. 이 클라이언트는 어떤 기능도 알리지 않습니다.
- 클라이언트는 <strong>반드시</strong> 가 없는 경우 이를 `resultType` 로 `complete` 취급해야 합니다. 단,
  이전 프로토콜 개정판의 서버와의 하위 호환성을 위한 경우에만 해당합니다. 이러한 서버는 이 필드를
  전송하지 않습니다.

Python SDK는 2026-07-28 `resultType` 연결에서
가 없는 도구 결과를 거부하지만, 다음과 같은 알 수 없는 문자열은 허용합니다. `"mystery"`. Python
클라이언트는 작은 `known()` 검사를 추가해 이 차이를 보완하고, 결과를 출력하는 대신 오류를
발생시킵니다. `test_result_type.py` 는 실제 서버에서 두 경우 모두
검증합니다.

## 이어가기 상태 보호

> [!WARNING]
> HTTP 모드는 교육용 공개 식별자인 `Bearer local-alice` 및
> `Bearer local-bob`를 사용합니다. 이는 프로덕션 인증이 아닙니다. 다른 로컬
> 사용자가 둘 중 하나를 가장할 수 있습니다. 리스너는 루프백에 바인딩되고 Host를 제한하며, 브라우저 Origin 헤더를 거부합니다.
> 이들을 외부에 노출하거나 터널링하지 마세요.

서버는 이 로컬 경계에서 식별 정보를 도출하며, 절대 다음에서 가져오지 않습니다. `clientInfo`
또는 도구 인수에서 가져오지 않습니다. STDIO는 프로세스 경계를 사용하고 `local-process`.
프로덕션 배포에는 독립적으로 검증된 자격 증명과 호출별 권한 부여가 필요합니다.
프로덕션 배포에는 독립적으로 검증된 자격 증명과 호출별 권한 부여가 필요합니다.

| 구현 | 상태 보호 |
| --- | --- |
| Python | `RequestStateSecurity` 무작위 프로세스 내 키, 만료 시간, SDK 요청 바인딩 및 호출자 바인딩 콜백을 사용합니다. |
| TypeScript | `createRequestStateCodec` 무작위 키와 만료 시간, 서명된 메서드/호출자 바인딩과 보호된 도구/토픽 값을 사용하고 재시도 시 이를 확인합니다. 토큰은 서명되지만 **암호화되지는 않습니다**. |
| C# | ASP.NET Core의 임시 시간 제한 데이터 보호를 사용합니다. 재시도 시 보호된 호출자, 메서드, 도구 및 토픽을 확인합니다. 사용자의 프로필에는 키를 기록하지 않습니다. |

상태는 10분 후 만료됩니다. 테스트는 `SAMPLE_STATE_TTL_SECONDS=1` 를 다음으로 설정해
오래 기다리지 않고 만료를 테스트합니다. 모든 구현은 재시작 시 키를 잃습니다. 실제 다중 인스턴스 배포에는 안전하게 공유되는 키와
일관된 식별 경계가 필요합니다.
일관된 식별 경계가 필요합니다.

토큰은 클라이언트에 불투명하게 유지하고 토큰에 비밀 정보를 넣지 마세요. 무결성과
만료는 토큰을 일회용으로 만들지 않습니다. 테스트에서는 유효한 이어가기 요청을 의도적으로
재생하고 동일한 무해한 미리 보기를 받습니다. 변경 작업을 수행하는 도구라면
호출자에 바인딩된 영속적 멱등성 또는 트랜잭션 방식의 nonce 소비가 필요합니다.
입력 검증과 사용자 동의는 권한 부여를 대체하지 않습니다.

## 동작 검증

각 언어는 실제 SDK 서버를 대상으로 동일한 다섯 가지 테스트를 실행합니다. 테스트에서는
두 전송 방식, 실제 SDK 클라이언트, 선언된 기능, 수락/거부/
취소, 잘못된 스타일, 답변 누락, 변조, 호출자/토픽 변경,
만료 및 안전한 재생을 다룹니다. 전달 HTTP 레코더는 SDK 클라이언트의 새 재시도 ID와 정확한 상태 에코를 확인합니다. 테스트는 결정적 답변을
테스트를 위해 시작한 클라이언트에만 제공합니다. 일반 클라이언트는 사용자의 선택을 기다립니다.
일반 클라이언트는 사용자의 선택을 기다립니다.

최신 모드에서 Inspector 2.18.0을 사용해 각 서버를 검색하고 다음을 나열합니다. `preview_note`.
기록된 Inspector 2.17.0 확인에서는 **도구 검색**, 만 확인했으며 대화형 MRTR
완료는 확인하지 않았습니다. 전체 입력 교환에는 SDK 클라이언트나 테스트를 사용하세요.

HTTP 테스트는 서버가 실제 `server/discover`
요청에 응답한 후에만 시작됩니다. 공통 `readiness.py` 도우미는 최대 20초 동안 백오프로 재시도합니다.
그 후 마지막 오류와 함께 실패하므로, 느린 컴퓨터에서도 잘못된 실패가 발생하지 않습니다.
서버는 URL을 출력하기 전에 수신 대기를 시작합니다.

## 자격 증명을 노출하지 않고 브라우저에서 요청하기

폼은 안내 데스크 직원에게 소리 내어 답하는 것과 같습니다. 직원이
답변을 듣고 전달합니다. URL 모드는 안내 데스크 직원이 은행 소유의
비공개 부스를 가리키는 것과 같습니다. 부스 안에서 PIN을 입력하면
직원은 이를 듣지 못합니다. 돌아오면 직원은
은행에 다시 묻고, 은행은 완료 여부를 알려 줍니다.

이 실습에서 안내 데스크 직원은 MCP 클라이언트이고, 부스는 서버가
호스팅하는 작은 페이지인 `127.0.0.1`입니다. 다시 묻는 것은 원래 도구 호출을
재시도하는 것입니다. 이 `demo_forecast` 도구는 임의로 만든 예보를 반환하기 전에 가짜 API 키가
필요합니다. 이 키는 클라이언트나 로그, 모델에 전달되지 않습니다.
이 부분은 Python에서만 구현되어 있습니다.

### 폼 모드 또는 URL 모드 선택

| | 폼 모드 (`preview_note`) | URL 모드 (`demo_forecast`) |
| --- | --- | --- |
| 서버가 전송하는 항목 | `mode: "form"`, `message`, 및 `requestedSchema` | `mode: "url"`, `message`, 및 `url`이며 필드는 없습니다 |
| 사용자 답변 위치 | 클라이언트 자체 UI | 브라우저에서 서버 페이지 |
| 클라이언트가 반환하는 항목 | `accept` 와 `content`, `decline`, 또는 `cancel` | `accept` (동의 여부만), `decline`, 또는 `cancel`이며 내용은 없습니다 |
| 답변을 볼 수 있는 사람 | 클라이언트, 이후 서버 | 서버만 |
| 사용 사례 | 메모 스타일처럼 민감하지 않은 선택 | 비밀번호, API 키, 액세스 토큰, 결제 자격 증명 |
| 클라이언트의 선택 동의 | `elicitation.form` (빈 `elicitation` 객체도 폼 모드를 의미합니다) | `elicitation.url` |

> [!IMPORTANT]
> 서버는 **절대로 해서는 안 됩니다** 폼 모드로 비밀번호, API 키, 액세스
> 토큰 또는 결제 자격 증명을 요청해서는 안 되며, <strong>반드시</strong> 이러한 정보에는 URL 모드를 사용해야 합니다
> ([엘리시테이션: 사용자 상호작용 모델](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> 데모용이라도 폼에 비밀번호 필드를 추가하지 마세요.

### 교환 과정 따라가기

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

1. **기능 활성화.** 클라이언트는
   `{"elicitation": {"form": {}, "url": {}}}` 를 각 요청의
   `_meta["io.modelcontextprotocol/clientCapabilities"]`에 선언합니다. 서버는 **절대로 해서는 안 됩니다**
   클라이언트가 지원하지 않는 모드를 보내서는 안 됩니다
   ([기능](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   가 없으면 서버는 오류를 반환하고 `url`를 반환하며 링크를 만들지 않습니다. 비밀 정보는 폼 모드를 사용할 수 없으므로 폼 방식으로 대체하지 `-32021` 않습니다
   `data.requiredCapabilities` . 폼 대체 방식은 없습니다.
   Python SDK는 어떤
   를 전달하든 두 모드를 모두 알립니다. 따라서 `elicitation_callback`를 전달하면 `url_client.py` 클라이언트가 표시하지 않는 폼 요청을
   취소합니다.
2. **불투명하게 상호 연관시키기.** 링크 끝에는 무작위 32자 ID가 있습니다. 여기에
   사용자 이름, 도시 또는 키는 들어 있지 않습니다. 서버는 소유자와 만료 시간을 자체 메모리에 보관하고 동일한 ID를
   에 넣습니다. 이 ID는 `requestState`에 들어 있으며, 이를 통해 `MCPServer` 서버가 보호하므로
   클라이언트는 이를 읽거나 변경할 수 없습니다.
3. **동의 요청.** 클라이언트는 요청하는 서버와 이유,
   전체 URL 및 강조 표시된 호스트를 보여 주고, 퓨니코드, 텍스트
   앞에 `@`및 HTTPS가 아닌 페이지에 대한 경고도 표시합니다. 브라우저를 여는 동작은 오직 `open` 가 수행합니다. 다른 모든
   답변은 취소입니다. 클라이언트는 URL이나 해당 메타데이터를 가져오지 않습니다.
4. **대역 외 방식으로 완료.** 페이지는 요청을 시작한 동일한 사람의 키만 허용하며,
   자체 출처에서만 허용하고 한 번만 허용합니다.
5. **결과를 위해 재시도.** `accept` 는 '동의했습니다'라는 뜻이지 '완료했습니다'라는 뜻은 아닙니다.
   클라이언트는 원래 `tools/call` 를 새 JSON-RPC ID와 함께 재시도하고,
   동일한 인수와 정확한 `requestState`및 `inputResponses.connect`.
   를 보냅니다. 서버는 자체 저장소를 확인합니다. 페이지 작업이 완료되지 않았다면 서버는
   를 같은 링크와 함께 다시 반환하며, 클라이언트는 동의를 다시 `input_required` 묻지 않습니다.
   클라이언트는 동의를 다시 묻지 않습니다.
   ([URL 모드 요청](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

개정판 2026-07-28에서는 `notifications/elicitation/complete` 및
`elicitationId` 필드가 제거되었습니다. 클라이언트는 원래
요청을 재시도하여 결과를 확인합니다. 재시도 상관관계 확인이 필요한 서버는 자체 식별자를
`requestState` ([변경 로그 항목 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
완료 알림을 기다리지 마세요.

### URL 모드 실습 실행하기

다음 명령을 실행하고 `solution/python`,
[Python 솔루션](solution/python/README.md) 의 환경을 활성화한 상태에서:

```powershell
python -W error url_client.py
```

입력하세요 `open`. 기본 브라우저에서 페이지가 열립니다. 다음 계정으로 로그인하세요: `local-process`,
예를 들어 다음과 같이 임의의 키를 입력하세요: `demo-key-12345` (길이 8~64자의 영문자, 숫자, 하이픈 또는
밑줄)을 입력하고 <strong>연결</strong>. 을 선택하세요. 터미널로 돌아가 Enter 키를 누르세요.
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

입력을 마치기 전에 Enter 키를 누르면 두 번째
`input_required` 줄과 `The server says the browser step isn't finished yet.`
다시 실행하고 다음을 입력하면 `decline` 명확한 실패 결과를 확인할 수 있습니다:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

사용 `--no-browser` 하면 브라우저를 여는 대신 URL을 출력합니다. HTTP를 사용하려면
한 터미널에서 실행하고 `python -W error url_server.py --http` 다른 터미널에서
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` 을 실행하세요.
클라이언트가 보내는 것은 `Bearer local-alice`뿐이므로 페이지에서 다음 계정으로 로그인하세요: `local-alice`.
이 실습용 로그인은 공개되어 있습니다. 실제 페이지에서는 다음과 같은 자체 로그인 방식을 사용합니다:
OpenID Connect 세션.

### 실습이 보안 규칙을 충족하는 방식

별도 표기가 없는 한 모든 규칙은
[유도 페이지](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
에서 가져왔습니다.

| 규칙 | 강도 | 이 실습에서의 구현 |
| --- | --- | --- |
| 정보를 요청하는 서버 표시 | 클라이언트 **MUST** | 프롬프트에 서버와 전송 방식이 표시됩니다. |
| 명확한 거부 및 취소 옵션 제공 | 클라이언트 **MUST** | `decline` 및 `cancel` 가 프롬프트에 표시됩니다. 대기 중에는 `cancel` 이 표시됩니다. |
| URL 또는 해당 메타데이터를 미리 가져오지 않기 | 클라이언트 **MUST NOT** | 클라이언트는 페이지에 연결하지 않습니다. 테스트는 모든 페이지 요청을 셉니다. |
| 명시적 동의 없이 URL을 열지 않기 | 클라이언트 **MUST NOT** | 만 브라우저를 실행합니다. `open` 전체 URL을 동의 전에 표시하기 |
| 클라이언트 | MUST **줄에는 비 ASCII 문자가 이스케이프되어 표시됩니다.** | `Full URL:` 도메인을 강조하고 퓨니코드 경고 표시 |
| 클라이언트 | SHOULD **및 경고가 표시됩니다.** | `Destination: >>> host <<<` 클라이언트와 모델이 콘텐츠나 입력을 볼 수 없도록 URL 열기 |
| 클라이언트 | MUST **시스템 브라우저에서 열리며, 클라이언트는 페이지를 읽지 않습니다.** | URL에 최종 사용자 데이터나 사전 인증된 접근 정보를 포함하지 않기 |
| 서버 | MUST NOT **링크에는 임의 ID만 포함됩니다. 페이지에는 여전히 로그인이 필요합니다.** | 단계를 완료하는 사용자는 시작한 사용자와 동일해야 함 |
| 서버 | MUST **페이지 로그인은 링크를 만든 호출자의 로그인과 일치해야 합니다.** | 유도 요청을 클라이언트 및 사용자 ID에 연결하기 |
| 서버 | MUST **링크와 봉인된** | 는 호출자에 연결됩니다. `requestState` 자격 증명은 클라이언트를 거치지 않으며 서버도 클라이언트에 자격 증명을 보내지 않음 |
| MUST | **OAuth 흐름 섹션** ([도구 결과에는 키가 서버에 남아 있었다는 사실만 표시됩니다.](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | 거부 및 취소 처리 |
| 서버 | MUST **서버는 링크를 폐기하고 오류 결과를 반환합니다.** | 개발 환경 외부에서는 HTTPS 사용 |
| 서버 | SHOULD **루프백 HTTP는 이 실습에서만 사용합니다.** | 다음 선택 사항은 프로토콜 규칙이 아니라 연습을 위한 것입니다. 각 링크는 한 번만 사용할 수 있고 |

10분이 지나면 요청 상태와 함께 만료됩니다. 페이지는
및 `Host`
를 확인하고 `Origin` 와 제한적인 콘텐츠 보안 정책을 전송합니다. `no-store` URL 모드는 타사 서비스에 연결하며, MCP 서버에 로그인하는 방식이 아닙니다.
서버는
URL 모드를 사용자 인증에 사용해서는 안 됩니다. **검증된 URL 모드** 에서

### 를 예상하세요:

테스트는 주입된 `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

및 `Ran 27 tests` 에 응답하도록 사용자 역할을 수행하는 콜백을 사용합니다. 또한 로컬 HTTP 클라이언트로 브라우저 역할을 하므로 실제 브라우저는 `OK`열리지 않습니다.
검증된 항목
테스트 대상

| 별도 표기가 없는 한 | 로컬에서 명시적으로 활성화 `test_url_mode.py` 정확한 대상 및 동의 |
| --- | --- |
| 사전 가져오기 없음 | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| 불투명한 상관관계 정보 | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| 비밀 정보가 클라이언트에 전달되지 않음 | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| 결과 확인을 위한 재시도, | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| 폼 방식과 URL 방식 | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| 거부 시 명확한 실패 결과 `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| 시작 사용자와 완료 사용자가 동일함 | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| 알 수 없는 | `test_decline_discards_the_link_and_a_replay_starts_over` |
| 은 유효하지 않음 | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| 동등성 검증 실습 `resultType` Java | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### URL 모드 클라이언트를 Java SDK의 최신 API로 포팅하세요 (. 예제 답변은)

Java URL 모드 클라이언트
(`io.modelcontextprotocol.modern`)에 있습니다. 클라이언트만 구현하며, Python의
[와 통신합니다](solution/java/README.md)각 요청의 클라이언트 기능에
을 광고하세요. `url_server.py`.

1. 도구가 URL 모드 요청과 함께 `elicitation.url` 를 반환하면
2. 서버 이름, 전체 URL 및 호스트를 출력한 다음 `input_required` , 또는
   를 읽으세요 `open`, `decline`를 입력한 후에만 URL을 여세요
   `cancel`.
3. , `open`또는 `java.awt.Desktop.browse` 출력하세요. 클라이언트에서 해당 URL로 HTTP 요청을 보내지 마세요.
   원래의
4. 를 새 요청 ID와 동일한 `tools/call` 인수, 정확한
   및 `requestState`를 사용해 재시도하세요. `inputResponses.connect`.
5. 다음 중 `resultType` 가 아닌 `complete` 또는 `input_required`.
6. 을 대상으로 지정하고 `url_server.py --http` 및
   `complete:` 줄이 Python 클라이언트와 동일하게 출력되는지 확인하세요. `error: decline:` 예제 답변에는 JUnit 테스트가 4개 있으며,

6가지 시나리오를 실행합니다 `parity_check.py` . 이 시나리오들은 Java와 Python의 출력을 한 줄씩 비교합니다. 아직 해결되지 않은 차이점은 다음과 같습니다:
Java SDK 2.2.0은
가 없는 결과를 `resultType` 로 받아들입니다. 심지어 `complete`서버에서 보낸 결과도 그렇습니다. 동등성 테스트에서 이 사실을 기록합니다. 실제 브라우저를 여는 동작은
검증되지 않음
**자동화된 검사는**; 대체하는 내용 `--no-browser`.

## 유도 기능은 현재의

MRTR 패턴
[을 사용합니다. 더 이상 사용되지 않는 Sampling 또는 Roots 페이로드를 권장 API로 바꾸지는 않습니다.](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
모델 생성을 위해서는 기존의
직접 공급자 클라이언트
[또는](../03-llm-client/README.md) 모델 직접 호출
[을 사용하세요. 컨텍스트를 위해서는 (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
허용 목록에 있는 문서 인수 [를 사용하세요. 레슨 3.14에서 옮긴](../17-stateless-core/README.md).
위치와 [더 이상 사용되지 않는 레지스트리](../14-sampling/README.md) 를 참조하세요.
[출처 및 근거](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## 및

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  MRTR 가이드 `src/mcp/server/mcpserver/tools/base.py`;
  [및](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  출처 `packages/server/src/server/requestStateCodec.ts`
  ([및](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  출처 `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([URL 모드는 설치된](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- 유형 `mcp==2.3.0` 을 사용합니다. 클라이언트 기능은 `ElicitRequestURLParams` 에서 가져옵니다. 이 문서에서는
  `InputRequiredResult` (`mcp_types/_types.py`)가 설정된 경우 폼 모드와 URL 모드를 함께 선언합니다.
  사양: `ClientSession` (`mcp/client/session.py`)유도
  멀티 라운드트립 요청 `elicitation_callback` SEP-2322
- 규칙 [및](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [변경 로그 (기록된 실행 및 제한 사항은)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` 마이그레이션 보고서](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  에 있습니다. [모듈 학습 경로](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

으로 돌아가기 [학습 경로](../../working/mcp-2026-07-28-migration.md).
모듈의 [로 돌아가기](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->