# 모듈 02 마이그레이션 근거

관찰 시점: **2026년 12월 3일 (UTC)**. 이 보고서는 영어
모듈 02 강의와 `samples/cimd-dcr-auth`를 다루며, 전체 교육과정을 다루지는 않습니다.
이 마이그레이션은 별도의 종속성 업데이트인
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
을 기반으로 하지 않습니다. 해당 풀 리퀘스트를 병합하거나 수정하거나 대체하지 않습니다.

## 대상 및 출처

- 프로토콜: [MCP `2026-07-28`][spec], 검증일에 확인한 최신 공식 안정 버전
  입니다.
- 런타임: Node.js **26.14.0**, npm **11.21.3**.
- 공식 TypeScript SDK: server/client/core **2.4.0**, Node 어댑터
  **2.1.2**, Express 어댑터 **2.0.2**.
- Inspector: **2.17.0**, 커밋에서 공식 릴리스 소스를 빌드함
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  빌드된 CLI의 `--version` 는 다음을 반환합니다 `2.17.0`.

샘플은 검증된 SDK 선언 및 다음 업스트림 소스를 따릅니다:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([최신 서빙 팩토리][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([기본 요소 등록 및 범위 챌린지][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth 오케스트레이션 및 발급자 바인딩][oauth]).

이는 소스 참조이며, 강의 샘플이 업스트림 샘플에서 복사되었다는
주장이 아닙니다. 강의 테스트는 독자적인 통합 코드입니다.

## 네이티브 명령 결과

다음 디렉터리에서 실행: `02-Security/samples/cimd-dcr-auth` 위에 명시된 런타임 사용:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| 검사 항목 | 관찰 결과 |
| --- | --- |
| 잠금 파일을 이용한 클린 설치 | 통과 |
| TypeScript 엄격 모드 빌드 | 통과 |
| 네이티브 테스트 | 21개 통과, 독자적인 기존 테스트 12개 포함 |
| 실제 Inspector CLI 통합 | 1개 통과: 도구 목록 조회 및 두 도구 모두 호출 |
| 이전 네이티브 npm 감사 | 종료 코드 0, 발견 사항 0건 반환 |
| 최종 감사 새로 고침 | 검증되지 않음: HTTP 429; 직접 레지스트리 TLS 연결 실패 |

`test:inspector` 설치된 또는 `INSPECTOR_CLI` 소스에서 빌드한 2.17.0 CLI 진입점을 지정하려면
가 필요합니다. 테스트 실행기와 동일한 Node 실행 파일로 해당 파일을 실행합니다.
Inspector를 전역 설치하거나
사용자의 저장된 OAuth 자격 증명을 사용하지 않습니다.

감사 준비 중 구성된 레지스트리가 Inspector의 npm 아티팩트
2.17.0을 제공하지 않아 해당 아티팩트를 검증하지 못했습니다. 여기서
실행에 성공한 것은 공식 **소스 빌드에 대한 근거이지,**, 증명은
아닙니다. 해당 릴리스가 모든 레지스트리에서 `npx` 해결된다는

구성된 레지스트리에 대한 최종 권고 사항 새로 고침은 HTTP
`429 Too Many Requests`를 반환했습니다. 별도로 `registry.npmjs.org` 에 요청했으나
TLS 핸드셰이크에 실패했습니다. TLS 검증은 비활성화하지 않았습니다. 이전에 성공한
감사에서는 발견 사항이 0건이었지만, 실패한 새로 고침은 어느 쪽도 정상적인 감사 결과가 아닙니다.

## 테스트 범위

리소스 서버는 테스트와 일반 시작 과정에서 동일한 애플리케이션 팩토리와 JWT 검증기를 사용합니다.
프로덕션 인증 우회는 없습니다.
격리된 발급자는 `test/` 에서만 존재하며 각 픽스처마다 새 서명
키를 생성합니다.

- 실제 HTTP `server/discover`, `tools/list`작업과 두 `tools/call`
  작업 모두, 최신 요청 메타데이터 및 미러링된 헤더.
- `resultType: "complete"`비공개 검색 응답,/목록 캐시 힌트, 지원되지 않는
  버전 `-32022`에 대한 거부, 레거시 초기화 거부, 그리고 `405` 에 대한
  세션 방식 GET/및 DELETE 작업.
- JWT 검증, 누락되거나 잘못된 권한 부여, 만료, 발급자, 대상, 클라이언트 ID, 범위, Host 및 Origin 동작.
  검색 가능한 범위 챌린지와 함께
- `403 insufficient_scope` 가 실행되며,
  `greet` 검증된 호출자에게 계속 제공됩니다. `registration-info` 공식 SDK의 S256 권한 부여 코드 교환 및 리소스 표시자.
- 테스트 발급자는 코드를 챌린지, 클라이언트, 리디렉션 URI 및 리소스에 바인딩한 뒤 리소스 서버가 승인하는 실제 JWT를 발급합니다.
  RFC 9207 발급자 검사, 정확한 발급자 비교 및 다른 권한 부여 서버를 선택할 때 발급자 키를 이용한 등록.
  DCR 요청
- 응답 호환성, CIMD 식별자
  문서 형식 및
- 인증 성공이나 잘못된 사용자 토큰 대체 처리 대신 서비스 실패를 오류로/보존하는 동작./이 샘플은 리소스, 프롬프트, 구독, 애플리케이션 상태 핸들 또는 MRTR
  상호작용을 제공한다고 주장하지 않습니다. 해당 항목의 보안 요구 사항은 강의에서 설명하며, 테스트 범위에 구현된 것으로 제시하지 않습니다.
  문서 및 범위 제한

영어 보안 강의 6개 모두와 샘플 README는 대상
개정판과 최신 권한 부여
보안 자료를 명시합니다. 제공된 참조

## 링크 수정 사항이 포함되어 있습니다. 번역문과 번역된 이미지는 변경하지 않았습니다.

번역 워크플로에서 이 영어 자료를 바탕으로 다시 생성해야 합니다.
번역 소스는 다음 경로 기준입니다:/범위가 지정된 표준 Markdown 린트는 기존 서식 문제로 인해
실패합니다
:

기존 보안 기준선은 변경되지 않은 상태로, 원래의 문서 7개 전체에서 발견 사항은 666건에서 659건으로 줄었습니다. `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

줄 길이를 제외한 별도 비교에서는 발견 사항이 278건에서 272건으로 줄었습니다. 이 마이그레이션은 린트 결과가 깨끗하다고 주장하거나 저장소 전체 린트 규칙을 억제하지 않습니다. **범위를 지정한 Markdown 링크 감사에서 로컬 파일 링크 37개 모두를 확인하고 새 요청 모델 앵커를 검사했습니다.** 외부 URL 77개 중 75개는 정상 응답했습니다.
ISO 27001 페이지는 HTTP 403을 반환했고, 링크된 Microsoft
Tech Community API Management 문서는 HTTP 400을 반환했습니다. 두 링크 모두
검증되지 않았으며
손상된 것으로 확인된 것도, 통과한 것으로 조용히 처리된 것도 아닙니다.

일반 HTML 링크, 코드 블록 내 URL 및 관련 없는 앵커는
이 검사에 포함되지 않았습니다.
OAuth 테스트는 루프백 발급자를 사용해 동의 및 리디렉션을 시뮬레이션합니다.
실제 ID 제공자를 이용한
**브라우저 테스트는 아닙니다. 공개 HTTPS CIMD**, 호스팅 및 가져오기, 실제 사용자 동의, 제공자 대시보드 설정,
새로 고침 토큰 정책, 클라우드 배포 및 프로덕션 SSRF
송신

적용 여부는
검증되지 않았습니다/유지 관리되는 권한 부여 제공자를 사용하고
배포 전에
최신 권한 부여/및
보안 지침 **을 적용하세요.**. 종속성 감사는 특정 시점의 패키지 관리자 결과일 뿐,
보안 승인이나 GitHub 알림 해결 여부를 뜻하지 않으며 모든 [도구의 동작을 감사한 결과도 아닙니다. 원시 알림 기록과 비공개 감사 데이터는][auth] 이 공개 보고서에 포함되지 않습니다. [이 공개 보고서에 포함되지 않습니다.][security]
이 공개 보고서에 포함되지 않습니다.

종속성 감사는 특정 시점의 패키지 관리자 결과일 뿐,
보안 승인이나 GitHub 알림 해결 여부를 뜻하지 않으며 모든
도구의 동작을 감사한 결과도 아닙니다. 원시 알림 기록과 비공개 감사 데이터는 포함되지 않습니다.
이 공개 보고서에 포함되지 않습니다.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->