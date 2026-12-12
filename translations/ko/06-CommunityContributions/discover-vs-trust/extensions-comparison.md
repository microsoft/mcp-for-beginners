# Skills, Server Cards, Events 비교

> 이 강의의 대상은 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards, Events는 공식 MCP 확장 기능입니다. 이 세 가지는 모두
현재 <strong>베타</strong>: "실제 사용을 환영합니다. 호환성이 깨지는 변경 사항은 문서화됩니다." 각 확장 기능은
다른 것으로 오해하기 쉽고, 어느 것도 어떤 작업이든 해도 된다는 허가가
아닙니다. 이 페이지에서는 각각이 표준화하는 내용, 작동 방식, 그리고
그것이 입증하지 않는 내용을 설명합니다.

호텔을 떠올려 보세요. Skill은 프런트 데스크에서 건네주는 인쇄된 절차서로,
건네준 데스크의 도장이 찍혀 있습니다. Server Card는 건물 입구의 안내판입니다.
Event는 소포가 도착했을 때 데스크에서 객실로 전화하는 것입니다. 절차를
따르기 전에 읽고, 안내판의 내용이 데스크 직원과 일치하는지 확인하겠지만,
소포를 받으러 내려갈지는 여전히 스스로 결정할 것입니다.

확장 기능은 기본적으로 비활성화되어 있습니다. 서버는 다음에 확장 기능을 광고합니다:
`server/discover`, 클라이언트는 이를 선택하여 사용하고 광고를 확인한 뒤에만 해당 기능을 사용합니다.
이 실습에서 고정해 사용하는 Python SDK인 `mcp==2.3.0`에는 기본 제공
지원 기능이 없습니다. 소스 코드를 검색해도 다음 항목은 찾을 수 없습니다: `skills/list`,
`skills/get`, `events/list`, `events/poll`또는 `server-card`. 따라서
이 페이지에서 실제로 실행할 수 있는 부분은 Server Card 선택 실습뿐이며, 이 실습은
직접 구현합니다.

## 한눈에 보기

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **확장 기능** | `io.modelcontextprotocol/skills` | MCP Server Card, 미디어 유형 `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| <strong>단계</strong> | 베타, 아직 대상이 명시되지 않음 | 베타, 아직 대상이 명시되지 않음 | 베타, 아직 대상이 명시되지 않음 |
| **확장 기능 개요에 베타로 표시된 날짜:** | 2026-10-29 (사양도 다음 단계로 이동한 `specification/beta/` 날짜) | 2026-10-29 | 2026-11-20 (사양이 2026-11-19에 베타 단계로 추가됨) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), 최종. 2026-04-23에 제안되었고 2026-09-13에 병합됨. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), 최종. 2026-01-21에 제안되었고 2026-10-06에 병합됨. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), 최종. 2026-10-05에 제안되었고 2026-11-19에 병합됨. |
| **표준화하는 내용** | MCP를 통한 Agent Skills 제공: `skills/list`, `skills/get`, 선택 사항인 `resources/directory/read`, 그리고 프런트매터와 파일 다이제스트 매니페스트가 포함된 skill 항목. 파일은 다음을 사용해 읽습니다: `resources/read`. | 연결 전에 서버 하나의 ID와 연결 정보를 설명하는 JSON 문서. 다음 위치의 AI Catalog에서 찾을 수 있습니다: `/.well-known/ai-catalog.json` | 인수를 사용해 업스트림 이벤트를 구독: `events/list`, 이후 폴링 (`events/poll`), 푸시 (`events/stream`), 또는 웹훅 (`events/subscribe`) 재개 가능한 커서가 포함된 전달 |
| **제공 주체** | MCP 연결을 통해 연결된 MCP 서버 | HTTP 원본에서 서버 운영자. 카탈로그는 다른 도메인에 있는 카드도 가리킬 수 있습니다. | 메일이나 인시던트 같은 업스트림 시스템을 연결하는 MCP 서버 |
| **확인 시점** | 다음이 `server/discover` 확장 기능을 광고한 뒤, 호스트가 skill 목록을 만들거나 모델 또는 사용자가 skill을 선택할 때 | 예를 들어 연결을 구성하기 위해 원격 HTTP 서버에 연결하기 전에 | 다음이 `server/discover` 확장 기능을 광고한 뒤, 구독할 때와 이벤트가 도착할 때마다 |
| **입증하지 않는 내용** | skill이 안전하거나, 생각하는 사람이 작성했다는 사실. 다이제스트는 파일이 항목과 일치함을 입증할 뿐, 어느 쪽도 신뢰할 수 있음을 입증하지 않습니다. skill 이름은 저자나 보증을 나타내지 않습니다. | 권위 있는 정보라는 점. 클라이언트는 보안 또는 접근 제어 결정에서 카드 내용을 권위 있는 정보로 취급해서는 안 됩니다. 확장 기능 지원 여부는 사용자마다 다를 수 있습니다. 카드에는 도구가 나열되지 않습니다. | 페이로드가 사실이거나 안전하다는 점. 페이로드는 도구 결과와 마찬가지로 신뢰할 수 없습니다. 이벤트를 받았다고 에이전트가 작업을 수행할 권한이 생기는 것은 아닙니다. |
| **다음과는 다름** | 예를 들어 다음과 같은 공급업체별 skills: [Microsoft Foundry 에이전트의 skills (미리 보기)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), 해당 제품 안에서 작성하고 버전을 관리합니다. 로컬 파일 시스템 skills의 경우, 호스트는 MCP가 제공하는 skill이 이를 모방하도록 허용해서는 안 됩니다. 도구는 모델에 지시하는 것이 아니라 서버에서 실행됩니다. | 레지스트리 `server.json`, 게시자가 인증된 네임스페이스로 MCP Registry에 제출하는 항목입니다. `server/discover`, 연결별로 동적으로 제공됩니다. 호출이 허용된 도구의 사용자별 카탈로그입니다. | `notifications/tools/list_changed` 나머지 `list_changed` 계열은 목록이 변경되었다는 사실만 알리며 인수, 페이로드, 커서는 전달하지 않습니다. `notifications/resources/updated`. Tasks는 클라이언트가 직접 시작한 작업의 진행 상황을 추적합니다. |
| **지원 여부 `mcp==2.3.0`** | 없음 | 없음. 이 실습은 자체 코드로 카드를 가져와 검증합니다. | 없음 |
| **이 실습에서** | 여기서 비교만 하며 실행하지 않음 | 다음 [베타 선택 실습](README.md#elective-check-a-server-card-against-serverdiscover) | 여기서 비교만 하며 실행하지 않음 |

레지스트리 목록, Server Card, `server/discover`, 그리고 `tools/list`
를 나란히 비교하려면 다음을 참조하세요:
[서버를 알아보는 네 가지 방법](README.md#four-ways-to-learn-about-a-server).

## 원본에 바인딩된 Skills 검색

skill의 ID는 skill을 제공한 서버에 호스트가 지정한 레이블과
skill URI의 쌍입니다. 서로 다른 두 서버가 모두 다음을 제공하더라도
`skill://refunds/SKILL.md`두 skill은 서로 관련이 없습니다.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. 서버는 다음을 선언합니다: `resources` 및 `io.modelcontextprotocol/skills` 항목을
   `server/discover`클라이언트는 다음을 호출합니다: `skills/list` 및 `skills/get` 다음의 경우에만:
   해당 선언을 확인한 경우입니다.
2. `skills/list` 각 skill의 프런트매터와 파일 전체의 매니페스트를 반환합니다. 매니페스트에는
   SHA-256 다이제스트와 크기가 포함됩니다. 호스트에 URI만 있는 경우,
   `skills/get` 해당 항목 하나를 반환합니다. 알 수 없는 URI에는 다음을 반환합니다: `-32602`.
3. 호스트가 나열된 파일을 읽을 때는 크기와 다이제스트를 반드시 검증해야 하며,
   일치하지 않는 콘텐츠를 사용해서는 안 됩니다. 또한
   `SKILL.md` 프런트매터를 항목과 대조해야 합니다.
4. 호스트는 skill 콘텐츠가 모델 컨텍스트에 들어가는 시점에 출처 서버를 반드시
   태그해야 하며, 서버를 호스트가 지정한 레이블로 식별해야 합니다. 서버 식별에
   다음을 사용해서는 안 됩니다: `serverInfo.name`.
5. 호스트가 승인을 저장한다면, 모든 다음 항목에 반드시 연결해야 합니다: `uri` 및
   `digest` 항목에 포함된 정보. 항목 집합이 달라지면 승인은 취소되며,
   로드하거나 실행하기 전에 호스트는 다시 승인을 요청해야 합니다.

검색은 허가가 아닙니다. 호스트는 skill 콘텐츠를 신뢰할 수 없는 입력으로 취급해야 하며,
다른 컨텍스트보다 높은 권한을 가진 것으로 취급해서는 안 됩니다. 호스트 측 코드
실행과 `allowed-tools` 필드에는 skill별 명시적 승인이 필요합니다.
사양에서는 호스트가 승인될 때까지 로드를 차단할 수 있습니다. 이 실습에서는
그렇게 하며, 매니페스트가 변경될 때마다 다시 묻습니다.

다음 [Skills 선택 실습](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
은 기록된 스냅샷을 기준으로 각 번호 단계의 동작을 확인합니다:
`SkillsElectiveTests` 다음 위치에서
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
이 실습에는 실시간 `skills/list` 서버가 없습니다.

## 공개 Server Card 가져오기

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. 도메인 수준 검색을 수행하는 클라이언트는 다음을 시도하는 것이 좋습니다:
   `/.well-known/ai-catalog.json`.
2. Server Card 항목에는 다음이 포함됩니다: `identifier`, 하나의 `type` 다음 중 하나:
   `application/mcp-server-card+json`, 그리고 다음 중 정확히 하나: `url` 또는 `data`.
3. 클라이언트는 다음을 보내는 것이 좋습니다: `Accept: application/mcp-server-card+json` 다음의 경우:
   카드를 가져옵니다. 서버는 다음 위치에 카드를 호스팅할 수 있습니다:
   `<streamable-http-url>/server-card`.
4. 프로덕션 환경에서 호스팅 카드는 HTTPS를 사용해야 합니다. HTTP는 로컬 개발 전용이므로
   이 선택 실습은 다음에서만 진행됩니다: `127.0.0.1`.
5. 클라이언트는 카드의 주장을 실시간 연결과 대조해 확인하는 것이 좋으며,
   내용이 서로 다르면 런타임 값을 우선해야 합니다. 클라이언트는 카드
   내용을 보안 또는 접근 제어 결정에서 권위 있는 정보로 취급해서는 안 됩니다.

검색은 허가가 아닙니다. 카드는 사전에 공개되는 설명입니다.
도구를 열거하지 않고, 사용자별 정보도 아니며, 확장 기능 지원은
다음에서 협상됩니다: `server/discover`.

## 업스트림 Events 전달

이 시퀀스는 폴링 전달을 보여줍니다. 푸시와 웹훅도 동일한
발생 항목 형식을 전달합니다.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. 클라이언트는 다음을 보내서는 안 됩니다: `events/*` 확장 기능을 광고하지 않은 서버에 대한 요청
   .
2. `events/list` 각 이벤트 유형을 설명합니다. 클라이언트는 이름과
   인수로 구독하며, `null` 커서는 "지금부터 시작"을 의미합니다.
3. 각 발생 항목은 다음과 같습니다: `{eventId, name, timestamp, data, cursor}`. 클라이언트는
   커서를 저장하고 그 위치부터 재개합니다.
4. `truncated: true` 이벤트가 누락되었을 수 있다는 뜻입니다. 클라이언트는 이를
   공백으로 간주하고 새 커서를 저장하는 것이 좋습니다.
5. 페이로드는 도구 결과와 동일한 주의가 필요하며,
   모델에 전달되기 전에 클라이언트에서 정제하거나 샌드박스 처리하는 것이 좋습니다.

검색은 허가가 아닙니다. 이벤트를 받았다고 에이전트가
작업을 수행할 권한이 생기는 것은 아닙니다. 후속 도구 호출에는 일반 MCP 권한 부여가 적용되며,
이 실습의 호스트와 같은 경우 동일한 도구 승인 게이트를 거칩니다.

> [!NOTE]
> 이 세 가지 흐름은 베타이며 선택 사항입니다. 실습을 마치는 데
> 필요하지 않습니다. 다음에서 [확장 기능 개요](https://modelcontextprotocol.io/extensions/overview)
> 를 확인해 어떤 기능을 기반으로 개발하기 전에 현재 단계를 살펴보세요.

## 출처 및 근거

단계와 단계별 날짜:

- [확장 기능 개요](https://modelcontextprotocol.io/extensions/overview),
  는 각 단계 레이블의 출처이자 베타 설명의 출처입니다. 변경 이력에는
  `modelcontextprotocol/modelcontextprotocol` 레이블 날짜가 기록되어 있습니다:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills 및 Server
  Cards) 그리고 `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  "Skills 사양을 사양/베타/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  "Events 확장 사양을 베타 단계로 추가", 2026-11-19.
- SEP pull request 날짜는 GitHub에서 가져왔습니다:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  및 [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

흐름과 규칙:

- Skills:
  [개요](https://modelcontextprotocol.io/extensions/skills/overview) 및
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (기능 협상 L35-67, skill URI L196-205, 무결성 L476-512,
  보안 고려 사항 L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) 및
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31, 카탈로그 항목 L33-43, 클라이언트 흐름 L102-126,
  일관성 L146-179, 호스팅 위치 L181-200, 전송 보안
  L287-290).
- Events:
  [개요](https://modelcontextprotocol.io/extensions/events/overview) 및
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (소개 L11-17, 대체 동작 L78, 폴링 커서 L281, 공백 L689,
  신뢰할 수 없는 페이로드 L823-831, 권한 부여 L837-843).
- 공급업체별 skills:
  [Microsoft Foundry 에이전트에서 skills 사용 (미리 보기)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  해당 기능이 MCP 제공 skills를 사용할 수 있는지는 검증되지 않았습니다.
- SDK 지원: 설치된 `mcp==2.3.0` 패키지에서 위의 메서드
  이름과 확장 기능 식별자를 검색했지만 일치하는 항목이 없었습니다.

다음으로 돌아가기: [실습](README.md) 또는 [커뮤니티 기여](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->