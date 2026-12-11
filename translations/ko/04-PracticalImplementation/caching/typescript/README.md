# TypeScript에서 카탈로그 캐시하기

> 이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 포트는 [캐싱 강의](../README.md) 와 동일한 카탈로그를 제공합니다
TypeScript SDK를 사용합니다. 테스트는 각
시나리오에서 서버에 도달하는 요청 수를
[요청 횟수 표](../README.md#count-the-requests-that-reach-the-server),
측정하므로 Python 강의를 먼저 완료하세요.

## 사전 요구 사항 및 설정

Node.js 26.14.0을 사용하세요. 이 디렉터리에서 다음을 실행합니다.

```powershell
npm ci
npm run build
```

모듈형 클라이언트, 서버 및 코어 패키지는 2.4.0으로, Zod는
4.6.7, `@types/node` 26.0.0으로, TypeScript는 6.0.3으로 고정되어 있습니다.

이 `cross-spawn` 재정의는 업스트림 7.1.1 릴리스 커밋을 고정합니다
`f408280b07671b1c24d22c7282259016da80403a`. 저장소 규칙에 따라
패치된 Windows 프로세스 생성 종속성을 사용합니다. npm은
잠금 파일 아카이브의 무결성을 확인하므로 TLS 우회가 필요하지 않습니다.

## 실행하세요

```powershell
npm run client
```

클라이언트는 stdio를 통해 서버를 시작하고 각 읽기에서 반환된 내용을 출력합니다.
Python 강의에서처럼 응답 번호가 반복되면 클라이언트가 해당 읽기를 캐시에서 제공한 것입니다
:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

실제 출력은 더 많은 줄에 걸쳐 들여쓰기되어 있습니다. 각 보고서 읽기에는 두
개의 요청이 필요합니다. 먼저 `input_required` 라운드를 거친 다음 답변을 전달하는 재시도가 이어집니다.
둘 다 캐시되지 않으므로 번호가 건너뜁니다.

`npm start` 모든 MCP 클라이언트에서 stdio를 통해 동일한 카탈로그를 제공합니다.

## 파일 이해하기

| 파일 | 기능 |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | 카탈로그 서버, 모든 요청을 `RequestLog` 기록하는 기능, 그리고 픽스처 베어러 토큰을 사용하는 프로세스 내 Streamable HTTP 엔드포인트입니다. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` 인증 컨텍스트별 `createCatalogClient()`캐시와 `readWithInput()` MRTR 라운드용 캐시입니다. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) 및 [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | 위의 stdio 데모입니다. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | 요청 횟수 시나리오마다 하나씩 테스트합니다. |

서버는 저수준 `Server` API를 사용합니다. 카탈로그가 자체
페이지를 제어하기 때문입니다. 다음을 사용해 서버 전체에 목록 힌트를 설정하고 `cacheHints` 다음을 반환합니다
`ttlMs` 및 `cacheScope` 각 읽기에서 다음을 반환합니다. Python 서버와 마찬가지입니다.

`createCatalogClient()` 고정하고 `2026-07-28`전달하며 `cachePartition` 선택적인 공유
를 사용하고 `responseCacheStore`MRTR 자동 충족을 끕니다.
다음 섹션에서 그 이유를 설명합니다.

## TypeScript 클라이언트의 캐싱 방식

TypeScript 클라이언트는 기본적으로 캐시를 사용하며, 클라이언트마다 별도의 인메모리 저장소를 둡니다
. 테스트를 통해 확인할 수 있는 Python 클라이언트와의 차이는 다음과 같습니다.

| 동작 | Python `mcp` 2.3.0 | TypeScript 클라이언트 2.4.0 |
| --- | --- | --- |
| 커서가 없는 목록 조회 | 첫 페이지만 캐시합니다. | 모든 페이지를 순회한 뒤 첫 페이지의 힌트를 키로 집계 결과 하나를 캐시합니다. 여기서는 캐시가 비어 있을 때 목록 조회에 요청 두 번이 발생합니다. |
| 커서가 있는 목록 조회. 다음을 포함합니다 `""` | 항상 서버에 도달합니다. 오류가 발생하면 `-32602` 오류로 인해 캐시된 첫 페이지가 제거됩니다. | 항상 서버에 도달합니다. 오류가 발생해도 `-32602` 아무것도 제거되지 않으므로 실습에서 다시 시작할 수 있도록 `cacheMode: 'refresh'` 가 전달됩니다. |
| 비공개 파티션 | `CacheConfig(partition=...)` | 다음 `cachePartition` 옵션입니다. |
| 시계 | `CacheConfig(clock=...)` | `Date.now`, 클라이언트를 생성할 때 읽습니다. 테스트에서는 다음을 모의 처리합니다 `Date` 먼저. |
| 목록 변경 또는 리소스 업데이트가 다음에서 발생할 때 `subscriptions/listen` 스트림 | SDK가 항목을 자동으로 제거합니다. | SDK가 항목을 자동으로 제거합니다. |
| 다음 경로를 통해 도달한 결과 `input_required`또는 시드된 재시도는 | 캐시되지 않습니다. | `readResource()` 자동 충족된 교환의 최종 결과를 URI만을 키로 캐시하고, 이후 시드된 재시도에 해당 항목을 제공합니다. |

사양에 따르면 다음을 전달하는 재시도에서 나온 결과는 `inputResponses` 또는
`requestState` **절대로 해서는 안 되며** 캐시해서는 안 됩니다. 또한 클라이언트는 **절대로 해서는 안 됩니다** 캐시된 응답을 제공해야 합니다
요청의 메서드나 매개변수가 해당 응답을 생성한
요청과 다른 경우에. 마지막 행은 두 규칙을 모두 위반합니다. 카나리아 테스트로
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` 이를 확인할 수 있습니다. 시드된 `json` 재시도는 캐시된 `csv` 보고서를 받습니다.

따라서 실습용 클라이언트는 다음을 설정합니다 `inputRequired: { autoFulfill: false }`. 그러면
`readResource()` 다음이 포함된 결과를 거부하고 `input_required` 결과를
`UNSUPPORTED_RESULT_TYPE`확인한 뒤 `readWithInput()` 모든 라운드를 다음을 통해 진행합니다
`client.request()`. 이 방식은 응답 캐시를 읽거나 쓰지 않습니다. 만약
SDK를 업그레이드한 뒤 카나리아 테스트가 실패하기 시작하면 이 보호 장치를 제거하기 전에
릴리스 노트를 확인하세요.

사양에서는 각 페이지를 독립적으로 캐시할 수 있는 응답으로 설명합니다.
집계는 SDK의 설계 선택입니다. 여기서는 서버가
모든 페이지에 동일한 `cacheScope` 를 적용하므로 안전하며, 사양에서
요구하는 바와 같습니다.

## 검증

```powershell
npm test
```

다음을 예상하세요 `pass 8` 및 `fail 0`. 테스트는 서버를 프로세스 내에서 다음을 사용해 실행합니다
사용자 지정 `fetch`방식이므로 포트에서 수신 대기하는 프로세스가 없습니다. 다음
픽스처 토큰 `Bearer local-alice` 과 `Bearer local-bob` 는
검증된 자격 증명을 대신하며 실제 인증 정보는 아닙니다.

연습 삼아 다음이 `cachePartition()` 상수를 반환하도록 바꾸고
테스트를 다시 실행해 보세요. 호출자 전환 테스트가 실패하는데, Bob에게 Alice의 캐시된
프로필이 제공되기 때문입니다:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

계속하기 전에 해시를 원래대로 복원하세요.

## 출처 정보

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` 및
  `ClientResponseCache` 공개된 `dist` 번들에서.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` 및 `acceptedContent()`.
- [캐싱 사양](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  및 [페이지네이션 사양](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->