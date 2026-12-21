# TypeScript 마이그레이션 카드

> 이 레슨은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 카드를 사용해 TypeScript MCP 서버와 클라이언트를 v1에서
`@modelcontextprotocol/sdk` 패키지 (2025-11-25 및 이전 버전) v2.4.0
모듈식 패키지 (2026-07-28). 여기 나온 모든 API 이름은
[v2.4.0 태그](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
의 SDK 소스와 대조해 확인했습니다.

> [!IMPORTANT]
> 5단계는 Node.js 26.14.0 및 Python 3.13.14로 실행했습니다 (2026-12-04).
> 다른 스니펫은 별도로 실행하지 않았습니다. API 이름과 인용된 동작은
> 각 섹션에 링크된 태그 소스 및 문서에 근거합니다.

공식 가이드는 다음 두 가지입니다.

- [v1.x에서 v2로 업그레이드](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  패키지 이동입니다.
- [2026-07-28 개정판 지원](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  프로토콜 이동입니다. 아래 줄 번호는 따로 표시하지 않는 한 이 파일을 기준으로 합니다.

## 1단계: v1 모놀리식 패키지에서 벗어나기

v1에는 모든 기능이 `@modelcontextprotocol/sdk`에 포함되어 있었습니다. v2에서는 이를 분리합니다.

| 패키지 | 버전 | 가져오는 항목 |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio는 `./stdio` 하위 경로에 있습니다. `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio는 `./stdio` 하위 경로에 있습니다. `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` 상수입니다. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Node 어댑터는 별도의 버전 체계를 사용합니다. |

코드모드는 패키지 루트에서 실행하세요. `./src`에서 실행하면 안 됩니다. 코드모드는
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

도 대부분의 이름 변경을 처리합니다. 눈에 띄는 변경 사항은 다음과 같습니다.

- **Stdio 가져오기는 하위 경로로 이동**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` 이 됩니다
  `@modelcontextprotocol/client/stdio`.
- **가변 인자 `server.tool()` 는 제거됩니다**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). 대신 `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` 이 됩니다 `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). 로컬 오류는 `SdkError`이고, HTTP 오류는
  `SdkHttpError` 이며 타입이 지정된 `.status`.

## 2단계: 업그레이드만으로는 여전히 2025-11-25를 사용합니다

패키지를 이동해도 유선 프로토콜은 바뀌지 않습니다. 업그레이드 가이드의 7단계에서 이를 명시합니다
(`SKILL.md` L38-44): 여전히
`server.connect(new StdioServerTransport())` 를 호출하는 서버는 2025 시대 클라이언트만 제공하고,
“2026-07-28에 고정된 클라이언트는 연결할 수 없습니다.” 클라이언트 쪽에서는
“기본적으로 `Client.connect()` 는 v1과 동일한 2025 `initialize` 핸드셰이크를
바이트 단위까지 그대로 수행합니다.” (L43-44).

따라서 직접 만든 기본 클라이언트는 여전히 레거시 클라이언트입니다.

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## 3단계: 클라이언트에서 옵트인하기

를 `versionNegotiation` 클라이언트 옵션에 추가합니다 (L47-58;
`packages/client/src/client/client.ts` L234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` 은 `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
및 `getNegotiatedProtocolVersion()` 는 다음 위치에 있습니다 `client.ts` L1397 및 L1386.

| `mode` | 2025 전용 피어에 연결했을 때의 동작 |
| --- | --- |
| 가 없거나 `'legacy'` (기본값인 경우) | 프로브를 하지 않습니다. `initialize`, v1과 같습니다. |
| `'auto'` | 프로브를 수행한 `server/discover`다음 `initialize`. `getProtocolEra()` 을 반환합니다 `'legacy'`. |
| `{ pin: '2026-07-28' }` | 폴백하지 않습니다. `connect()` 다음 오류로 거부합니다 `SdkError(EraNegotiationFailed)` (L57-58; “핀 모드에서는 폴백하지 않음”은 `versionNegotiation.ts` L528-530에 있습니다). |

핀 모드 행은 이 실습에서 정한 “알리지 않고 다운그레이드하지 못함” 규칙으로, SDK에 내장되어 있습니다.

### 가 `'auto'` 시대 판별 근거로 취급하는 항목

가이드의 프로브 정책은 (L68-89) 사양의
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
및
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
하위 호환성 규칙과 일치하며, 인증에 관해서는 Python SDK 2.3.0보다 엄격합니다.

- **인증으로 시대를 판별하지 않습니다.** “HTTP `401` 또는 `403` 프로브 거부는
  시대 판별 근거가 될 수 없습니다.” `connect()` 다음 오류로 거부합니다 `SdkHttpError` 코드는
  `ClientHttpAuthentication` 또는 `ClientHttpForbidden`이고, 폴백하지 않습니다
  (L75-82). 소스에서는 프로브가 이를 `'auth-required'`
  (`versionNegotiation.ts` L410).
- **으로 분류합니다. 5xx도 시대 판별 근거가 아닙니다.** 다음 오류로 거부합니다
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **시간 초과 동작은 전송 방식에 따라 다릅니다.** stdio에서는 `timeoutMs`
  내에 응답이 없으면 레거시로 간주하므로 클라이언트가 폴백합니다. HTTP에서는 다음 오류로 거부합니다
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` 은
  `versionNegotiation.ts` L53에 있습니다.
- **stdio 프로브는 별도 프로세스에서 실행됩니다.** 에서 `StdioClientTransport`SDK는 수명이 짧은 두 번째 프로세스에서 프로브를 수행합니다. 세션 자체의 프로세스는
  에서 프로브합니다. 세션 자체의 프로세스는
  를 전혀 보지 않습니다 `server/discover` (L91-98). 가이드의 설명에 따르면, rmcp 서버는
  이전의 모든 요청에 대해 종료됩니다 `initialize`. 따라서 폴백에 대한 TypeScript 유선
  기록에는 이 실습의 Python 추적처럼 프로브가 표시되지 않습니다.
  별도 프로세스의 기록을 남기거나 `getProtocolEra()`.

를 확인하세요. 가이드에서는 기본값으로 `'auto'`를 사용하지 않아야 할 대상도 명시합니다. 호출마다 프로세스를 생성하는 CLI
및 디버깅 도구입니다. 프로브가 기록된 트랜스크립트를 변경하기 때문입니다 (L118-123).

## 4단계: 서버에서 두 시대를 모두 제공하기

를 기반으로 빌드한 서버는 `McpServer` 변경되지 않습니다. 진입점이 달라집니다.

**Stdio.** 를 `await server.connect(new StdioServerTransport())` 로 바꾸고
`serveStdio(() => buildServer())` 에서 가져옵니다 `@modelcontextprotocol/server/stdio`
(L197-213). `{ legacy: 'reject' }` 를 전달하면 2025 시대의 연결을 거부합니다.
옵션은 `legacy?: 'serve' | 'reject'` 에
`packages/server/src/server/serveStdio.ts` 로 선언되어 있고, `serveStdio` 는 L375에 있습니다.

```typescript
// Before: v1 stdio entry point
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
await server.connect(new StdioServerTransport());

// After: one factory, both eras (or legacy: 'reject' for 2026-07-28 only)
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
await serveStdio(() => buildServer());
```

**HTTP.** 를 `createMcpHandler(factory)` 에서 가져옵니다 `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). 기본값에서는 세션 없이 2025 시대 요청을 `legacy: 'stateless'`
처리하고, `'reject'` 는 해당 요청을
(`createMcpHandler.ts` 거부합니다)L168 `toNodeHandler(handler)`
. Node에서는 한 번 `@modelcontextprotocol/node` (로 감쌉니다 `packages/middleware/node/src/toNodeHandler.ts`
L176;)L129
`isLegacyRequest(request)` . 세션을 사용하는 v1 HTTP 서버가 있다면 다음을 `{ legacy: 'reject' }` 핸들러 앞에
(두어 2025 트래픽을 해당 서버로 라우팅합니다).

L157-174
[SDK 자체의](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
양 시대 지원 예제 `serveStdio(buildServer)` (`server.ts` 에는 두 방식이 모두 나와 있습니다.) L47
`createMcpHandler(buildServer)` (`server.ts` 및)L50
, 클라이언트는 다음과 같이 연결합니다 `mode: 'legacy'` 한 번은 `mode: 'auto'` (`client.ts` 로, 한 번은).

## L24-43

5단계: 공유 트랜스크립트 실행하기 [상태 비저장 코어 레슨의](../../17-stateless-core/solution/typescript/README.md)
TypeScript 솔루션 `serveStdio(..., { legacy: 'reject' })` 은 이미
`createMcpHandler(..., { legacy: 'reject' })` 를 사용하며, 패키지는 2.4.0으로 고정되어 있습니다
Node 어댑터는 2.1.2입니다. Node.js 26.14.0 및 Python 3.13.17을 사용하세요. 다음 위치에서
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

다음을 기대합니다 `Ran 1 test` 및 `OK`. `npm test` 는 이 트랜스크립트를 다음 항목 이후에 실행합니다
레슨 자체의 `test_protocol.py`, 샘플 CI 실행은 `npm test`합니다. 테스트는
공유
[유선 트랜스크립트](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)를 재생합니다. 이는
다른 모든 언어가 재생하는 것과 동일한 트랜스크립트입니다.

### 알려진 문제: SDK 2.4.0 stdio는 연결을 여는 동안에만 버전을 확인합니다

사양에 따르면 서버가 요청된 버전을 구현하지 않은 경우
<strong>반드시</strong> 로 응답해야 하며, “서버는 `UnsupportedProtocolVersionError`각 요청을 독립적으로 수락하거나 거부합니다.”
프로토콜 버전 협상
([SDK 2.4.0에서](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

는 연결을 여는 메시지만 분류합니다. 첫 번째 최신 요청이 `serveStdio` 가 아닌 경우
연결은 해당 버전에 고정되고 `server/discover`이후 요청은 버전 확인 없이 서버로 곧바로 전달됩니다. 트랜스크립트의
단계에서 이 문제가 발견되었습니다. 다음 이후
에 있는 `unsupported-version` 주장한 `tools/list` 이
`2026-07-28`에서 `tools/list` 라고 주장했는데도 `1900-01-01` 결과를 반환했고
를 반환하지 않았습니다 `-32022`. HTTP 핸들러는 모든 요청을 확인하므로 영향을 받지 않습니다.

레슨의 서버는 작은 `VersionCheckedStdio`
전송 방식으로 이 문제를 해결합니다. 이를 `serveStdio`의 `transport` 옵션을 통해 전달합니다. 이 전송 방식은
지원되지 않는 버전을 주장하는 모든 요청에 `-32022` 으로 응답하고,
`supported` 및 `requested` 값을 사용하며 나머지는 모두 통과시킵니다. SDK 릴리스에서 모든 stdio 요청을 확인하게 되면
이를 제거하세요. **미검증:** 이후 SDK 릴리스에서 이 문제가 해결되는지는
확인되지 않았습니다. 이
과정에서 업스트림 이슈는 제출되지 않았습니다.

## 6단계: 이전 피어 실습 실행하기

의 [TypeScript 이전 피어 솔루션](../solution/typescript/README.md) 은
`@modelcontextprotocol/client` 동일하게 고정된 Python 피어를 대상으로 2.4.0을 실행하고
유선의 모든 메시지를 기록합니다. Node.js
26.14.0 및 Python 3.10 이상을 사용하세요. 다음 위치에서
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

다음을 기대합니다 `tests 30` 및 `pass 30`. 테스트는 3단계의 모드 표를 확인합니다.
`'auto'` 는 2026-07-28 피어에 대해 최신 모드를 유지하고, 모든 레거시 프로브 응답에 대해 `initialize`
로 폴백하며, `{ pin: '2026-07-28' }` 로 거부한 뒤
`EraNegotiationFailed` 이전에 `initialize`합니다. 또한 다음 세부 사항을 확인했는데,
3단계의 글머리표에서는 자세히 다루지 않았습니다.

- **별도 프로세스의 프로브는 자체 추적에서 시대 정보를 숨깁니다.** 를 사용하면 세션 추적에는
  `StdioClientTransport`가 없으므로 `server/discover`이를 통해
  를 입증할 수 없습니다. `2026-07-28` 의 빈 하위 클래스는 세션 자체의 프로세스에서 프로브하므로
  `StdioClientTransport` 이를 기록할 수 있습니다.
  403이
- **로 전달될 수 있습니다 `InsufficientScopeError`.** 단순한 403은
  `SdkHttpError(ClientHttpForbidden)`을 반환하지만,
  `error="insufficient_scope"` 및 OAuth 제공자가 없는 403은
  `InsufficientScopeError`을 반환하며, 이는 `SdkError`이 아닙니다. 둘 다 전송하지 않습니다
  `initialize`.
- **stdio에서는 프로브의 권한 오류가 실제로 프로토콜 세대를 선택합니다.** 만약 프로브에서
  다음 오류가 발생하면 `-32010`, `'auto'` 이를 레거시 방식으로 취급해 전송합니다 `initialize`.
  핀 모드를 사용하거나, 솔루션의
  `refusePermissionFallback()` 처럼 직접 폴백을 거부하세요. 이 보호 장치는 이 실습의 관행이지,
  명세의 규칙은 아닙니다.
- **출력 검증은 `listTools()` 가 먼저 필요합니다.** `callTool()` 는
  도구의 `outputSchema`를 위반하는 구조화된 콘텐츠를 두 시대 모두에서 거부하지만
  단, 이전의 `listTools()` 가 스키마를 캐시한 경우에만.

돌아가기: [수업 개요](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->