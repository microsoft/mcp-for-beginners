# 예시: 기본 호스트

이 레슨은 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

현재 MCP 서버에 연결하고
별도의 출처를 사용하는 iframe 샌드박스를 통해 도구 UI를 렌더링하는 로컬 참조 호스트입니다. 임의의 신뢰할 수 없는 애플리케이션을 위한
프로덕션 보안 경계는 아닙니다.

이 기본 호스트는 로컬 개발 중 MCP Apps를 테스트하는 데도 사용할 수 있습니다.

## 학습 내용

호스트를 로컬 앱 서버에 연결하고 도구 UI가 렌더링되는 방식을 살펴봅니다.

## 사전 요구 사항

Node.js 26.14.0 LTS와 브라우저를 사용하세요. 전체 저장소를 클론한 상태에서 시작하고
다음을 검토하세요 [MCP Apps 레슨](../../../README.md).

## 주요 파일

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - React 호스트
  도구 선택, 매개변수 및 iframe 관리를 담당합니다.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - 외부
  iframe 프록시로, 검증 및 양방향 메시지 중계를 수행합니다.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - 서버 연결,
  도구 호출 및 AppBridge 설정을 담당합니다.

## 시작하기

실행하여 `npm test` Vitest 4를 사용한 테마 회귀 검사를 수행하고,
`npm run build` 두 호스트 페이지의 타입을 검사하고 번들링합니다.
먼저 다음을 빌드하고 시작합니다 [앱 서버](../../../code/typescript/README.md).
그런 다음 이 디렉터리에서 호스트를 시작합니다:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

기본적으로 호스트는 다음에 연결합니다 `http://127.0.0.1:3001/mcp` 고정된 검색 방식을 사용하며 SSE나 레거시 대체 방식은 사용하지 않습니다. 두 호스트 포트인
`2026-07-28` 8080과 8081은 사용 중이지 않아야 합니다. 서버는 다음에만 바인딩되며
등록된 목록에 없는 Host와 Origin은 거부합니다. 다른 MCP 엔드포인트를 설정하려면 JSON `127.0.0.1` 의
배열을 사용하세요.
브라우저에서 서버를 선택한 다음 `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

도구를 선택하고 `get-time` 호출을 선택합니다 **호출
도구**. 반환된 타임스탬프와 렌더링된 인터페이스를 확인합니다. 타임스탬프는
달라집니다.

## 아키텍처

이 예제에서는 UI를 격리하기 위해 이중 iframe 샌드박스 패턴을 사용합니다:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**iframe을 두 개 사용하는 이유?**

- 외부 iframe은 별도의 출처에서 실행됩니다 (포트 8081), 따라서 직접적인
  호스트 접근을 차단합니다.
- 내부 iframe은 HTML을 다음을 통해 받으며 `srcdoc` 샌드박스
  속성으로 제한됩니다.
- 메시지는 외부 iframe을 거치며, 외부 iframe은 메시지를 검증하고 중계합니다.

출처 분리와 샌드박스 제한은 호스트 DOM에 대한 접근을 줄여줍니다.
외부 앱 콘텐츠를 신뢰하기 전에 메시지 검증, CSP, 허용된 리소스 도메인, 권한 부여
및 배포 구성을 검토하세요.

## 문제 해결

호스트가 연결되지 않으면 앱 서버가 다음 주소에서 실행 중인지 확인하고
`http://127.0.0.1:3001/mcp` 8080 및 8081 포트가 사용 중이지 않은지 확인하세요.
인터페이스가 표시되지 않으면 도구 결과를 살펴보고 앱
서버의 UI를 다시 빌드하세요.

## 이해도 확인

iframe 제한으로 앱의 보안 제어 검토를 대신할 수 있나요? 아니요.
메시지 검증, 권한 및 배포 설정도 검토하세요.

## 요약

호스트는 MCP 서버에 연결하고 해당 서버에 연결된 앱 리소스를 렌더링합니다.

## 다음 단계

다음으로 돌아가세요 [MCP Apps 레슨](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->