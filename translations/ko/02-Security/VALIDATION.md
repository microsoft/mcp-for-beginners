# Module 02 마이그레이션 증거

관찰 시점 **2026년 12월 3일 (UTC)**. 이 보고서는 영어
Module 02 강의와 `samples/cimd-dcr-auth`에 대한 내용이며, 전체 커리큘럼에 대한 것은 아닙니다.
이 마이그레이션은 별도의 종속성 업데이트를 기반으로 합니다
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
이 변경 사항은 해당 풀 리퀘스트를 병합하거나 수정하거나 대체하지 않습니다.

## 대상 및 출처

- 프로토콜: [MCP `2026-07-28`][spec], 검증 날짜에 관찰된 최신 공식 안정 버전
  을 검증 날짜에 확인했습니다.
- 런타임: Node.js **26.14.0**, npm **11.21.3**.
- 공식 TypeScript SDK: server/client/core **2.4.0**, Node 어댑터
  **2.1.2**, Express 어댑터 **2.0.2**.
- Inspector: **2.17.0**, 공식 릴리스 소스의 커밋에서 빌드됨
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  빌드된 CLI의 `--version` 을 반환합니다 `2.17.0`.

이 샘플은 검증된 SDK 선언과 다음 업스트림 소스를 따릅니다:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([최신 서빙 팩토리][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([프리미티브 등록 및 범위 챌린지][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth 오케스트레이션 및 발급자 바인딩][oauth]).

이는 소스 참조이며, 강의 샘플이 업스트림 샘플에서 복사되었다는 주장은 아닙니다
강의 테스트는 독자적으로 작성한 통합 코드입니다.

## 네이티브 명령 결과

다음 디렉터리에서 실행합니다 `02-Security/samples/cimd-dcr-auth` 위 런타임 사용:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| 검사 항목 | 관찰 결과 |
| --- | --- |
| 잠금 파일에서 깨끗하게 설치 | 통과 |
| TypeScript 엄격 모드 빌드 | 통과 |
| 네이티브 테스트 | 21개 통과, 기존 12개 테스트 포함 |
| 실제 Inspector CLI 통합 | 1개 통과: 도구 목록 조회 및 두 도구 호출 |
| 이전 네이티브 npm audit | 종료 코드 0, 발견 항목 없음 |
| 최종 감사 갱신 | 검증되지 않음: HTTP 429, 레지스트리 직접 연결 시 TLS 오류 |

`test:inspector` 에는 `INSPECTOR_CLI` 설치되었거나
소스에서 빌드한 2.17.0 CLI 진입점을 지정해야 합니다. 테스트 실행기와 동일한 Node 실행 파일로 해당 파일을 실행합니다.
Inspector를 전역으로 설치하거나 개인의 저장된 OAuth 자격 증명을 사용하지 않습니다.
를 사용하지 않습니다.

Inspector의 npm 아티팩트는 검증되지 않았습니다. 감사 준비 중 구성된 레지스트리에서
2.17.0 아티팩트를 제공하지 않았습니다. 여기서의 성공적인
실행은 공식 **소스 빌드**, 의 증거이지
가 `npx` 모든 레지스트리에서 해당 릴리스를 확인한다는 증거는 아닙니다.

구성된 레지스트리에 대한 최종 권고 사항 갱신 요청은 HTTP를 반환했습니다
`429 Too Many Requests`. 별도로 보낸 요청은 `registry.npmjs.org` 실패했습니다
TLS 핸드셰이크 단계에서 실패했습니다. TLS 검증을 비활성화하지 않았습니다. 이전에 성공한
감사에서는 발견 항목이 없었지만, 실패한 두 갱신 요청 모두 정상적인 감사 결과는 아닙니다.

## 테스트에서 검증하는 항목

리소스 서버는 테스트와 일반 시작 과정에서 동일한 애플리케이션 팩토리와 JWT 검증기를 사용합니다.
프로덕션 인증 우회는 없습니다.
격리된 발급자는 다음 경로에서만 존재하며 `test/` 각 픽스처마다 새 서명
키를 생성합니다.

- 실제 HTTP `server/discover`, `tools/list`요청과 두 `tools/call`
  작업, 최신 요청 메타데이터 및 미러링된 헤더.
- `resultType: "complete"`비공개 검색/목록 캐시 힌트, 지원되지 않는
  버전 `-32022`처리, 레거시 초기화 거부, 그리고 `405` 에 대한
  세션 스타일 GET/DELETE 작업.
- JWT 검증, 누락되거나 잘못된 권한 부여 정보, 만료, 발급자, 대상, 클라이언트 ID, 범위, Host 및 Origin 동작.
  검색 가능한 범위 챌린지와 함께
- `403 insufficient_scope` 가 실행되기 전에
  `greet` 가 실행되며, `registration-info` 검증된 호출자가 계속 사용할 수 있습니다.
- 공식 SDK의 S256 권한 부여 코드 교환 및 리소스 표시자.
  테스트 발급자는 코드를 챌린지, 클라이언트, 리디렉션 URI
  및 리소스에 바인딩한 다음, 리소스 서버에서 승인되는 실제 JWT를 발급합니다.
- 교환 전 RFC 9207 발급자 확인, 발급자 정확히 일치 여부 비교,
  다른 인증 서버를 선택할 때 발급자 키를 사용하는 등록.
- DCR 요청/응답 호환성, CIMD 식별자/문서 형식, 그리고
  서비스 실패를 인증
  성공이나 잘못된 사용자 토큰 대체 처리로 간주하지 않고 오류로 보존합니다.

이 샘플은 리소스, 프롬프트, 구독, 애플리케이션 상태 핸들 또는 MRTR
상호작용을 제공한다고 알리지 않습니다. 해당 보안 요구 사항은
강의에서 설명하며, 구현된 테스트 범위로 제시하지 않습니다.

## 문서 및 범위의 한계

영어 보안 강의 6개 모두와 샘플 README에는 대상
버전 및 최신 권한 부여/보안 출처가 명시되어 있습니다. 제공된 참조
링크 수정 사항도 포함되어 있습니다. 번역문과 번역된 이미지는 변경되지 않았습니다.
번역 워크플로에서 이 영어 원본을 바탕으로 다시 생성해야 합니다.

번역 원본 위치 `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

범위가 지정된 표준 Markdown 린트는 여전히 <strong>실패합니다</strong> 기존 형식 문제로 인해:
원본 문서 7개에서 발견 항목은 659개로, 변경되지 않은 보안 기준선의 666개보다 적습니다.
줄 길이를 제외한 별도 비교에서는 발견 항목이 272개 대 278개입니다.
이번 마이그레이션은 린트 결과가 깨끗하다고 주장하거나 저장소 전체 린트 규칙을
억제하지 않습니다.

범위가 지정된 Markdown 링크 감사에서 로컬 파일 링크 37개 모두가 확인되었고
새 요청 모델 앵커도 확인했습니다. 서로 다른 외부 URL 77개 중 75개가
정상 응답했습니다. ISO 27001 페이지는 HTTP 403을 반환했고, 링크된 Microsoft
Tech Community API Management 문서는 HTTP 400을 반환했습니다. 두 항목 모두
**검증되지 않음**, 확인된 손상 링크도 아니며, 통과한 것으로 간주하지도 않았습니다.
원시 HTML 링크, 코드 블록 안의 URL 및 관련 없는 앵커는
이 검사 범위에 포함되지 않았습니다.

OAuth 테스트는 루프백 발급자를 사용해 동의 및 리디렉션을 시뮬레이션합니다.
실제 ID 공급자를 사용하는/브라우저 테스트는 아닙니다. 공개 HTTPS CIMD
호스팅 및 가져오기, 실제 사용자 동의, 공급자 대시보드 설정,
갱신 토큰 정책, 클라우드 배포 및 프로덕션 SSRF/송신
통제는 여전히 **검증되지 않았습니다**. 유지 관리되는 권한 부여 공급자를 사용하고
다음 [최신 권한 부여][auth] 및 [보안 지침][security]
을 적용한 뒤 배포하세요.

종속성 감사는 특정 시점의 패키지 관리자 결과일 뿐,
보안 승인이나 GitHub 경고 해결, 또는 모든 도구의 동작에 대한 감사가 아닙니다.
원시 경고 기록과 비공개 감사 데이터는 이 공개 보고서에 포함되지 않았습니다
.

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