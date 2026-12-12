# TypeScript의 게이트웨이 정책

> 이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 [Python 픽스처](../python/README.md) 포트는 모듈형
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` 및
`@modelcontextprotocol/server`)를 사용합니다. 단계별 안내 없이 테스트만 포함되어 있습니다
스크립트. 먼저 다음을 읽으세요 [강의 개요](../../README.md) .

## 사전 요구 사항 및 설정

Node.js 26.14.0을 사용하세요. 이 디렉터리에서 다음을 실행합니다:

```powershell
npm ci
```

`npm ci` 에 지정된 정확한 버전을 설치합니다 `package-lock.json`. SDK 패키지
의 버전은 2.4.0으로 고정되어 있습니다. 또한 이 실습에서는 `jose` 실습 토큰의 서명 및 검증에
및 `zod` 도구 입력 스키마에 사용합니다.

## 검증

```powershell
npm test
npm run build
```

통과하는 테스트는 27개여야 합니다. 요약에는 다음이 표시됩니다 `tests 27`, `pass 27`이며,
`fail 0`. `npm run build`
소스와 테스트를 엄격한 모드로 형식 검사하고 다음을 기록합니다 `dist/`.

테스트는 오프라인으로 실행됩니다. 루프백 포트에서 수신 대기하는 것은 게이트웨이뿐이며, 해당 포트는
운영 체제가 선택합니다. 게이트웨이는 MCP 서버와 공급자 스텁을
프로세스 내에서 호출하므로 이 포트에 별도의 서버나 공급자 리스너는 없습니다.

| 테스트 그룹 | 기준 |
| --- | --- |
| "라우팅 헤더는 본문과 일치해야 함" | `Mcp-Method`, `Mcp-Name`및 프로토콜 버전은 본문과 일치해야 하며, `tools/list` 없이 `Mcp-Name` 통과합니다. |
| "Mcp-Param-Region은 주석이 달린 region 인수를 반영함" | SDK 클라이언트는 다음을 반영하며 `Region`; 유효하지 않은 주석과 헤더/본문 불일치는 거부됩니다. |
| "권한 부여는 헤더가 아닌 토큰에서 가져옴" | 발급자, 대상 및 만료 오류 (401) 는 범위 오류와 별도로 처리되며 (403); 신원은 토큰에서만 가져옵니다. |
| "단계별 추가 권한 부여" | 챌린지, 동의, 범위의 합집합, 한 번의 재시도, 거부, 제한된 재시도 및 RFC 9207 `iss`. |
| "W3C 추적 컨텍스트가 MCP 홉을 통과함" | 동일한 추적 ID, 새로운 스팬 ID, 유지되는 `tracestate`및 삭제되는 민감한 배기지. |
| "삭제된 응답은 두 번째 부작용 없이 재시도됨" | 동일한 작업 키를 사용한 새 요청 ID는 예약을 한 번만 생성합니다. |

강의의 [동작 검증](../../README.md#verify-the-behavior) 표는
각 테스트 이름을 해당 기준에 연결합니다.

## 파일

| 파일 | 포함 내용 |
| --- | --- |
| `src/gateway.ts` | 정책 게이트웨이, `startStack()`및 삭제된 응답 오류. |
| `src/mcpParams.ts` | `x-mcp-header` 스캔, `Mcp-Param-*` 인코딩 및 헤더/본문 검증. |
| `src/server.ts` | `McpServer` 와 함께 `get_forecast` 및 `book_slot`, 멱등성 `BookingStore`및 `ProviderStub`. |
| `src/client.ts` | `HostClient`: 헤더 반영, 제한된 단계별 추가 권한 부여, 추적 컨텍스트 및 안전한 재시도. |
| `src/tokens.ts` | 실습용 발급자: HS256 토큰, 범위 계층 구조, 동의 및 다음과의 코드 교환 `iss`. |
| `src/tracing.ts` | W3C `traceparent` 파싱, 배기지 필터링 및 메모리 내 스팬 로그. |
| `test/gateway.test.ts` | 27 `node:test` 테스트는 다음을 통해 실행됩니다 `tsx`. |

## Python 픽스처와의 차이점

- TypeScript SDK 2.4.0은 유효하지 않은 주석에 대해 경고를 기록하고 `x-mcp-header`
  도구를 계속 등록합니다. Python은 오류를 발생시킵니다 `InvalidSignature`.
  따라서 `src/mcpParams.ts` 는 주석을 직접 스캔하며, 게이트웨이는 해당
  스캔을 사용합니다.
- SDK는 라우팅 헤더 검사를 내부적으로 처리하므로 `src/gateway.ts` 는
  `Mcp-Method`, `Mcp-Name`및 프로토콜 버전 자체를 검사합니다.
- Python 테스트만 다음을 검사합니다 `resources/read` URI 검사, `Origin`
  및 GET 요청 거부, 그리고 새로운 키를 사용한 이중 예약 시연. TypeScript
  게이트웨이도 다음을 거부합니다 `Origin` 헤더와 POST가 아닌 요청을 처리하지만,
  TypeScript 테스트는 이러한 경로를 다루지 않습니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->