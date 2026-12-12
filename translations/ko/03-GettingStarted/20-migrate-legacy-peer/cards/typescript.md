# TypeScript 마이그레이션 안내서

> 이 강의는 [2026-07-28 MCP 사양을 대상으로 합니다](https://modelcontextprotocol.io/specification/2026-07-28).

이 안내서를 사용해 TypeScript MCP 서버와 클라이언트를 v1에서
`@modelcontextprotocol/sdk` 패키지 (2025-11-25 및 이전 버전) v2.4.0의
모듈형 패키지 (2026-07-28)로 옮기세요. 여기에 나온 모든 API 이름은 SDK 소스의
[v2.4.0 태그](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
를 기준으로 확인했습니다.

> [!IMPORTANT]
> 5단계는 Node.js 26.14.0 및 Python 3.13.14로 실행했습니다 (2026-12-04).
> 다른 코드 조각은 별도로 실행하지 않았습니다. 각 섹션에 링크된 태그 소스와 문서를 바탕으로
> API 이름과 인용된 동작을 확인했습니다.

공식 가이드는 다음 두 가지입니다.

- [v1.x에서 v2로 업그레이드](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  패키지 변경에 관한 가이드입니다.
- [2026-07-28 개정판 지원](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  프로토콜 변경에 관한 가이드입니다. 아래 줄 번호는 별도 표기가 없는 한 이 파일을 기준으로 합니다.

## 1단계: v1 모놀리식 패키지에서 벗어나기

v1에는 모든 기능이 `@modelcontextprotocol/sdk`에 들어 있었습니다. v2에서는 이를 분리합니다.

| 패키지 | 버전 | 가져오는 항목 |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`입니다. Stdio는 `./stdio` 하위 경로에 있습니다. `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`입니다. Stdio는 `./stdio` 하위 경로에 있습니다. `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` 상수입니다. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`입니다. Node 어댑터는 별도의 버전 체계를 사용합니다. |

codemod는 패키지 루트에서 실행하고, `./src`, 이 명령은
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

codemod가 대부분의 이름 변경을 처리합니다. 눈에 띄는 변경은 다음과 같습니다.

- **Stdio 가져오기 경로가 하위 경로로 바뀝니다**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` 가 됩니다
  `@modelcontextprotocol/client/stdio`.
- **가변 인자 방식의 `server.tool()` 가 제거됩니다**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). 대신 `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` 가 이제 `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35)입니다. 로컬 오류는 `SdkError`이고, HTTP 오류는
  `SdkHttpError` 이며 타입이 지정된 `.status`.

## 2단계: 업그레이드만으로는 여전히 2025-11-25 프로토콜을 사용합니다

패키지를 옮겨도 전송되는 프로토콜은 바뀌지 않습니다. 업그레이드 가이드 7단계에서도 이를 설명합니다
(`SKILL.md` L38-44): 여전히
`server.connect(new StdioServerTransport())` 를 호출하는 서버는 2025년 버전 클라이언트만 제공하며,
“2026-07-28 버전으로 고정된 클라이언트는 이 서버에 연결할 수 없습니다.” 클라이언트 측에서는
기본적으로 `Client.connect()` 동일한 2025년 버전 `initialize` 핸드셰이크를 수행합니다
(바이트 단위까지 v1.x와 동일합니다) (L43-44).

따라서 직접 만든 기본 클라이언트는 여전히 레거시 클라이언트입니다.

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## 3단계: 클라이언트에서 새 버전 사용 설정하기

다음을 추가하세요 `versionNegotiation` 클라이언트 옵션에 (L47-58;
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

`VersionNegotiationMode` 는 `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
와 `getNegotiatedProtocolVersion()` 는 `client.ts` L1397 및 L1386에 있습니다.

| `mode` | 2025년 버전만 지원하는 상대 서버에 연결할 때의 동작 |
| --- | --- |
| 없거나 `'legacy'` (기본값인 경우) | 탐색을 하지 않습니다. `initialize`v1과 마찬가지입니다. |
| `'auto'` | 탐색을 시도합니다 `server/discover`그런 다음 대체 방식으로 전환합니다 `initialize`. `getProtocolEra()` 반환합니다 `'legacy'`. |
| `{ pin: '2026-07-28' }` | 대체 동작을 하지 않습니다. `connect()` 다음 오류를 반환합니다 `SdkError(EraNegotiationFailed)` (L57-58; 핀 모드에서는 “대체 동작 없음”이라고 명시되어 있습니다 `versionNegotiation.ts` L528-530). |

핀 모드 행은 SDK에 내장된 이 실습의 “조용한 다운그레이드 실패” 규칙입니다.

### 이 `'auto'` 가 시대를 판별하는 증거로 간주하는 항목

가이드에 나온 탐색 정책은 (L68-89) 사양의
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
및
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
역호환성 규칙과 일치하며, 인증 처리에서는 Python SDK 2.3.0보다 엄격합니다.

- **인증으로는 시대를 판별하지 않습니다.** “HTTP `401` 가 탐색을 거부하는 경우도 `403` 시대 판별의 증거가 되지 않습니다.”
  입니다. `connect()` 다음 오류를 반환합니다 `SdkHttpError` 코드는
  `ClientHttpAuthentication` 또는 `ClientHttpForbidden`이며, 대체 동작을 하지 않습니다
  (L75-82). 소스 코드에서는 이 탐색을 `'auth-required'`
  (`versionNegotiation.ts` L410).
- **으로 분류합니다.** 5xx 오류도 시대 판별의 증거가 아닙니다
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **시간 초과 처리는 전송 방식에 따라 다릅니다.** stdio에서는 `timeoutMs`
  안에 응답이 없으면 레거시로 간주하여 클라이언트가 대체 동작으로 전환합니다. HTTP에서는 다음 오류를 반환합니다
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` 은
  `versionNegotiation.ts` L53에 있습니다.
- **stdio 탐색은 별도의 프로세스에서 실행됩니다.** 에서 `StdioClientTransport`SDK는 짧게 실행되는 두 번째 프로세스에서 탐색을 수행합니다. 세션의 자체 프로세스는
  SDK가 탐색을 수행합니다. 세션의 자체 프로세스는
  를 전혀 보지 못합니다 `server/discover` (L91-98). 가이드에 따르면 rmcp 서버는 요청이
  보다 먼저 도착하면 종료됩니다 `initialize`. 따라서 TypeScript의 전송 기록에는 대체 동작을 위한 탐색이 이 실습의 Python 추적 기록처럼 표시되지 않습니다. 별도 프로세스의 기록을 남기거나
  Python 추적 기록처럼 표시되지 않습니다. 별도 프로세스의 기록을 남기거나
  를 확인하세요 `getProtocolEra()`.

. 가이드에서는 기본값으로 두지 말아야 할 경우도 설명합니다 `'auto'`: 호출마다 프로세스를 생성하는 CLI
와 디버깅 도구입니다. 탐색으로 기록된 트랜스크립트가 바뀌기 때문입니다 (L118-123).

## 4단계: 서버에서 두 시대를 모두 제공하기

를 기반으로 만든 서버는 `McpServer` 바뀌지 않습니다. 진입점이 달라집니다.

**Stdio.** 를 다음으로 바꾸세요 `await server.connect(new StdioServerTransport())` 를
`serveStdio(() => buildServer())` 에서 가져오도록 합니다 `@modelcontextprotocol/server/stdio`
(L197-213). 2025년 버전의 연결을 거부하려면 `{ legacy: 'reject' }` 를 전달하세요.
옵션은 다음과 같이 선언되어 있습니다 `legacy?: 'serve' | 'reject'` L98
`packages/server/src/server/serveStdio.ts` 에 있으며, `serveStdio` 는 L375에 있습니다.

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

**HTTP.** 를 사용하세요 `createMcpHandler(factory)` 에서 가져오도록 합니다 `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). 기본적으로 `legacy: 'stateless'`
세션이 없는 2025년 버전 요청을 처리하고, `'reject'` 요청을 거부합니다
(`createMcpHandler.ts` L168). Node에서는 한 번 `toNodeHandler(handler)`
로 감싸세요 `@modelcontextprotocol/node` (L176 `packages/middleware/node/src/toNodeHandler.ts`
L129). 세션을 사용하는 v1 HTTP 서버가 있다면, 2025년 트래픽은
`isLegacyRequest(request)` 앞에 `{ legacy: 'reject' }` 핸들러를 두어 해당 서버로 전달하세요
(L157-174).

SDK 자체의
[두 시대를 모두 지원하는 예제에서는](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
두 가지를 모두 보여 줍니다. `serveStdio(buildServer)` (`server.ts` L47) 와
`createMcpHandler(buildServer)` (`server.ts` L50)를 사용하며, 클라이언트는
로 한 번 연결하고 `mode: 'legacy'` 로 한 번 연결합니다 `mode: 'auto'` (`client.ts` L24-43).

## 5단계: 공통 트랜스크립트 실행하기

TypeScript 솔루션은 [상태 비저장 핵심 강의의](../../17-stateless-core/solution/typescript/README.md)
이미 사용합니다 `serveStdio(..., { legacy: 'reject' })` 그리고
`createMcpHandler(..., { legacy: 'reject' })` 패키지 버전은 2.4.0으로 고정되어 있습니다
Node 어댑터는 2.1.2입니다. Node.js 26.14.0과 Python 3.13.17을 사용하세요.
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

다음을 예상할 수 있습니다 `Ran 1 test` 그리고 `OK`. `npm test` 자체 강의의
를 거친 뒤 이 트랜스크립트를 실행합니다 `test_protocol.py`, CI 샘플도 실행합니다 `npm test`테스트는
공통
[전송 트랜스크립트를 다시 재생합니다](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json),
다른 모든 언어에서 재생하는 것과 동일한 트랜스크립트입니다.

### 알려진 문제: SDK 2.4.0의 stdio 검사는 연결을 여는 동안에만 버전을 확인합니다

사양에 따르면 서버가 요청된 버전을 구현하지 않은 경우
<strong>반드시</strong> 다음을 응답해야 합니다 `UnsupportedProtocolVersionError`, 또한 “서버는
각 요청을 개별적으로 수락하거나 거부합니다”
([프로토콜 버전 협상](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

SDK 2.4.0에서 `serveStdio` 는 연결을 여는 메시지만 분류합니다. 첫 번째 최신 버전 요청이
이 아닌 경우 `server/discover`연결은 해당 버전으로 고정됩니다
이후 요청은 버전 검사 없이 서버로 바로 전달됩니다. 트랜스크립트의
단계에서 이 문제가 발견되었습니다. `unsupported-version` 다음 요청 뒤에 `tools/list` 에서
`2026-07-28`다음과 같이 주장하는 `tools/list` 가 `1900-01-01` 대신 결과를 반환했습니다
를 반환하지 않았습니다 `-32022`. HTTP 핸들러는 모든 요청을 검사하므로 영향을 받지 않습니다.

강의의 서버는 작은 `VersionCheckedStdio`
전송 계층을 사용해 이 문제를 해결합니다. 이를 `serveStdio`의 `transport` 옵션에 전달합니다. 이 전송 계층은
지원하지 않는 버전을 주장하는 모든 요청에 대해 다음을 응답하며 `-32022` 그리고
`supported` 값을 반환하고, 그 외의 요청은 모두 그대로 전달합니다. `requested` 를 제거하세요
SDK 버전에서 모든 stdio 요청을 검사하게 되면 이를 제거하세요. **미확인:** 이
이후 SDK 버전에서 수정되었는지는 확인되지 않았습니다. 이
강의와 관련해 상류 프로젝트에 이슈를 제출하지 않았습니다.

## 6단계: 이전 버전 상대와의 실습 실행하기

TypeScript의 [이전 버전 상대 실습 솔루션은](../solution/typescript/README.md) 다음을 실행합니다
`@modelcontextprotocol/client` 동일한 고정된 Python 상대를 대상으로 2.4.0을 실행합니다
Python 솔루션과 마찬가지로 전송되는 모든 메시지를 기록합니다. Node.js
26.14.0과 Python 3.10 이상을 사용하세요.
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

다음을 예상할 수 있습니다 `tests 30` 그리고 `pass 30`입니다. 테스트는 3단계의 모드 표를 확인합니다.
`'auto'` 는 2026-07-28 버전 상대를 대상으로 최신 모드를 유지하고, 모든 레거시 탐색 응답에 대해서는 `initialize`
로 대체 동작을 수행하며 `{ pin: '2026-07-28' }` 다음 오류를 반환합니다
`EraNegotiationFailed` 전에 `initialize`합니다. 테스트에서는 다음 세부 사항도 확인했습니다.
3단계의 글머리표에는 명시되지 않은 내용입니다.

- **별도 프로세스의 탐색은 자체 추적 기록에서 시대 정보를 숨깁니다.** 를 사용하면
  `StdioClientTransport`세션의 추적 기록에는 `server/discover`가 없으므로
  이를 입증할 수 없습니다 `2026-07-28` 의 빈 하위 클래스는
  `StdioClientTransport` 세션 자체 프로세스에서 탐색을 수행하므로 이를
  기록할 수 있습니다.
- **403이 그대로 `InsufficientScopeError`.** 단순한 403은
  `SdkHttpError(ClientHttpForbidden)`을 반환하지만,
  `error="insufficient_scope"` 와 OAuth 제공자가 없는 403은
  `InsufficientScopeError`을 반환합니다. 이는 `SdkError`이 아닙니다. 어느 쪽도 보내지 않습니다.
  `initialize`.
- **stdio에서는 probe의 권한 오류가 실제로 적용할 프로토콜 시대를 결정합니다.** 만약
  probe에서 `-32010`, `'auto'` 가 발생하면, 이를 레거시로 간주하고 전송합니다 `initialize`.
  핀 모드를 사용하거나, 솔루션의
  `refusePermissionFallback()` 처럼 직접 폴백을 거부하세요. 이 가드는 이 실습의 관행이지,
  사양 규칙은 아닙니다.
- **출력 검증에는 `listTools()` 가 먼저 필요합니다.** `callTool()` 는
  도구의 `outputSchema`를 위반하는 구조화된 콘텐츠를 두 시대 모두에서 거부하지만
  는 이전에 `listTools()` 가 스키마를 캐시했을 때만

돌아가기: [강의 개요](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->