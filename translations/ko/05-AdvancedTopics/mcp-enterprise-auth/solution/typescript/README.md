# 엔터프라이즈 인증 실습: TypeScript 솔루션

> 이 실습은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 포트는 실습의 핵심 계약을 프로세스 내에서 실행하며, 동일한 로컬 발급자,
대상 및 클라이언트 ID를 [Python 솔루션](../python/README.md)과 동일하게 사용합니다. 이 포트는
MCP SDK가 필요하지 않습니다. MCP 전송 계층이 아닌 토큰 발급 및 검증을 다룹니다. 각 실행마다
서명 키를 생성하므로 저장소에는
키가 없습니다.

## 필수 조건

- Node.js 26.14.0
- 클라우드 리소스, 계정 또는 네트워크 연결 불필요

## 실행 방법

이 폴더에서 다음을 실행합니다:

```powershell
npm ci
npm run build
npm test
```

다음이 표시됩니다 `tests 13`, `pass 13`와 `fail 0`가 표시됩니다. 각 시나리오의
토큰이 포함되지 않은 요약을 출력하려면 다음을 실행합니다 `npm start`.

## 테스트에서 입증하는 내용

모든 테스트는 감사로 끝나며, 이 감사는 `src/audit.ts`에서 각 토큰을
발급하거나 수락했는지 확인하고, 액세스 범위가 넓어진 흐름이 있으면 오류를 발생시킵니다. 중단되어야 하는 흐름에서는
토큰 응답과 도구 결과도 반환되지 않습니다.

| 기준 | 테스트 |
| --- | --- |
| ID-JAG 교환 과정에서 서로 다른 세 개의 대상이 사용되며, MCP 서버는 ID-JAG를 거부함 | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| 클라이언트 자격 증명 토큰에는 사용자 주체가 없으며 사용자 위임 도구를 호출할 수 없음 | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| 대상이 잘못된 토큰은 거부되며, 대상이 올바른 대조 사례는 통과함 | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| EMA가 광고되지 않을 때 사용자 위임으로 대체함 | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| EMA가 필수이거나 대체 방법이 없으면 정상적으로 실패함 | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| RFC 9207 `iss` 불일치가 있으면 토큰 요청 전에 클라이언트가 중단됨 | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| 거부된 갱신 토큰으로 인해 동일한 범위로 다시 인증함 | `handles a declined refresh token by re-authorizing with the same scopes` |
| AS가 이를 나열하지 않는 경우 `offline_access` 요청은 없음 | `doesn't ask for offline_access when the AS doesn't list it` |
| 갱신으로 범위가 추가되지 않음 | `never lets a refresh add scopes` |
| SEP-2351 순서에 따른 경로가 포함된 메타데이터 URL | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| 발급자별로 자격 증명을 저장함 | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| PKCE를 사용한 사용자 위임, `resource`및 단계별 인증 | `user delegation steps up to notes:write and acts for Alice` |

다음에서 `iss` 비교를 `checkAuthorizationResponse` 제거하면
`src/client.ts`RFC 9207 테스트 두 개가 실패합니다.

## 이 포트에서 다루지 않는 내용

Python 실습에서는 다음도 다루지만, 이 포트에서는 다루지 않습니다:

- 픽스처를 사용하는 MCP Python SDK 인증 공급자
- 서버 이동 후의 CIMD 및 DCR 등록과 DCR `application_type`
- ID-JAG 클레임 위반 및 IdP 그룹 정책 표
- 불일치하는 `Mcp-Method` 또는 `Mcp-Name` 헤더를 보내는 테스트. 리소스 서버는 이를
  검사하지만, 이 포트의 테스트 중 불일치를 보내는 것은 없습니다.
- 트랜스크립트와 README의 일관성 검사

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->