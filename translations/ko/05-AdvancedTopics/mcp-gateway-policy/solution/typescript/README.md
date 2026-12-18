# TypeScript의 게이트웨이 정책

> 이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 포트는 [Python 픽스처](../python/README.md) 의 모듈식
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` 을 사용합니다
`@modelcontextprotocol/server`). 테스트만 포함되어 있으며 안내
스크립트입니다. 먼저 [강의 개요](../../README.md) 를 읽으세요.

## 필수 조건 및 설정

Node.js 26.14.0을 사용합니다. 이 디렉터리에서:

```powershell
npm ci
```

`npm ci` 에 지정된 정확한 버전을 설치합니다 `package-lock.json`. SDK 패키지는
2.4.0으로 고정되어 있습니다. 실습에서는 또한 `jose` 실습용 토큰의 서명 및 검증에 사용하고
및 `zod` 도구 입력 스키마에 사용합니다.

## 검증

```powershell
npm test
npm run build
```

테스트 27개가 통과해야 합니다. 요약에는 `tests 27`, `pass 27`가 표시되고,
`fail 0`. `npm run build`
소스 및 테스트를 엄격 모드로 타입 검사하고 다음을 기록합니다 `dist/`.

테스트는 오프라인으로 실행됩니다. 루프백 포트에서 수신 대기하는 것은 게이트웨이뿐이며, 해당 포트는
운영 체제가 선택합니다. 게이트웨이는 MCP 서버 및 공급자 스텁을
프로세스 내에서 호출하므로 이 포트에서 별도의 서버나 공급자가 수신 대기하지 않습니다.

| 테스트 그룹 | 기준 |
| --- | --- |
| "라우팅 헤더가 본문과 일치해야 함" | `Mcp-Method`, `Mcp-Name`및 프로토콜 버전도 본문과 일치해야 함; `tools/list` 없이 `Mcp-Name` 통과합니다. |
| "Mcp-Param-Region이 주석이 지정된 region 인수를 반영해야 함" | SDK 클라이언트는 다음도 반영합니다 `Region`; 잘못된 주석 및 헤더와/본문의 불일치는 거부됩니다. |
| "인증 정보는 헤더가 아니라 토큰에서 가져와야 함" | 발급자, 대상 및 만료 관련 실패는 (401) 범위 관련 실패와 구분되며 (403); 신원은 토큰에서만 가져옵니다. |
| "단계적 인증" | 챌린지, 동의, 범위의 합집합, 한 번의 재시도, 거부, 제한된 재시도 및 RFC 9207 `iss`. |
| "W3C 추적 컨텍스트가 MCP 홉을 통과함" | 동일한 추적 ID, 새 스팬 ID, 유지된 `tracestate`및 제거된 민감한 배기지. |
| "응답이 유실되면 부작용을 반복하지 않고 재시도함" | 동일한 작업 키로 새 요청 ID를 사용하면 예약은 한 번만 생성됩니다. |

강의의 [동작 검증](../../README.md#verify-the-behavior) 표는
각 테스트 이름을 해당 기준에 연결합니다.

## 파일

| 파일 | 포함 내용 |
| --- | --- |
| `src/gateway.ts` | 정책 게이트웨이, `startStack()`및 응답 유실 오류. |
| `src/mcpParams.ts` | `x-mcp-header` 검사, `Mcp-Param-*` 인코딩 및 헤더와/본문 검증. |
| `src/server.ts` | `McpServer` 와 `get_forecast` 및 `book_slot`, 멱등성 `BookingStore`및 `ProviderStub`. |
| `src/client.ts` | `HostClient`: 헤더 반영, 제한된 단계적 인증, 추적 컨텍스트 및 안전한 재시도. |
| `src/tokens.ts` | 실습 발급자: HS256 토큰, 범위 계층 구조, 동의 및 다음을 사용한 코드 교환 `iss`. |
| `src/tracing.ts` | W3C `traceparent` 파싱, 배기지 필터링 및 메모리 내 스팬 로그. |
| `test/gateway.test.ts` | 27 `node:test` 테스트는 다음을 통해 실행됩니다 `tsx`. |

## Python 픽스처와의 차이점

- TypeScript SDK 2.4.0은 잘못된 `x-mcp-header`
  주석에 경고를 기록하면서도 도구를 등록합니다. Python은 `InvalidSignature`.
  오류를 발생시킵니다. 따라서 `src/mcpParams.ts` 는 주석을 직접 검사하며, 게이트웨이는 해당
  검사 결과를 사용합니다.
- SDK는 라우팅 헤더 검사를 내부적으로 처리하므로, `src/gateway.ts` 게이트웨이는
  `Mcp-Method`, `Mcp-Name`및 프로토콜 버전 자체도 검사합니다.
- Python 테스트만 다음을 다룹니다: `resources/read` URI 검사, `Origin`
  및 GET 요청 거부, 그리고 새 키를 사용한 이중 예약 시연. 또한
  TypeScript 게이트웨이도 다음을 거부합니다: `Origin` 헤더 및 POST가 아닌 요청. 하지만
  TypeScript 테스트에는 이러한 경로를 실행하는 테스트가 없습니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->