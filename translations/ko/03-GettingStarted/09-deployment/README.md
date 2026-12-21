# MCP 서버 배포

이 강의의 대상은 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 중급. **예상 소요 시간:** 설정 제외 60~120분
및 프로비저닝. **선수 학습:** [테스트](../08-testing/README.md) 및
에 설명된 보안 단계와 [학습 경로](../README.md#your-learning-path).

**학습 여정:** [이전: 테스트](../08-testing/README.md) |
[다음: 실습 구현](../../04-PracticalImplementation/README.md).

호스팅 플랫폼을 선택하기 전에 최신 MCP 서버를 패키징하세요. 패키지
업그레이드만으로는 충분하지 않습니다. 배포된 클라이언트는 최신 검색 기능을 사용하고
모든 호출에서 요청 메타데이터와 HTTP 라우팅 헤더를 전송해야 합니다.

## 학습 목표

- 로컬 하위 프로세스와 네트워크 서비스 중에서 선택합니다.
- 저장소에 포함된 최신 서버를 컨테이너로 패키징합니다.
- 클라우드에 배포하기 전에 필요한 권한 부여 및 네트워크 제어를 파악합니다.

## 로컬 하위 프로세스

stdio 호스트는 서버를 직접 시작합니다. 먼저
[첫 TypeScript 서버](../01-first-server/solution/typescript/README.md)
를 Node.js 26.14.0 LTS로 빌드하세요:
다음 위치에서 다음 명령을 실행하세요 `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

호스트에서 다음을 실행하도록 구성하세요 `node` 의 절대 경로를 지정해 `build/index.js`.
다음을 지원하는 호스트를 사용하세요 `2026-07-28`; 사용자 지정 클라이언트는 해당 리비전을 고정해야 합니다.
시작 진단 메시지를 stdout에 출력하지 마세요.

## 로컬 HTTP 컨테이너

저장소에 포함된 [Java 계산기](../samples/java/calculator/README.md),
를 사용하세요. 이 계산기는 무관한 레거시 날씨 서버가 아니라 최신 MCP를 구현합니다.
Dockerfile은 Java 25와 Maven 3.9.16을 기반으로 빌드합니다.

에서 `03-GettingStarted/samples/java/calculator`를 실행하세요:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

주소 재정의를 통해 서비스가 트래픽을 수신할 수 있습니다 **컨테이너 내부에서**.
호스트 포트는 루프백에만 바인딩된 상태로 유지하세요. 호스트 포트 바인딩을
`0.0.0.0` 으로 변경하거나 인터넷에 공개하지 마세요. 이 로컬 계산기는
인증된 원격 서비스가 아닙니다.

Inspector 2.18.0을 연결하세요:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

최신 Streamable HTTP는 자체 완결형 POST 요청을 사용하며, 다음은 사용하지 않습니다 `/sse`,
`initialize`세션 ID나 독립형 GET 알림 스트림은 사용하지 않습니다. SDK는
를 설정하고 `MCP-Protocol-Version`, `Mcp-Method`이름이 지정된 작업의 경우
`Mcp-Name`를 JSON-RPC 본문과 일관되게 설정합니다.

## 클라우드 배포

컨테이너 서비스, Kubernetes, 그리고 적합한 서버리스 플랫폼에서 동일한
프로토콜을 호스팅할 수 있습니다. 이 로컬 예제를 외부에 공개하기 전에 다음을 구현하고 검증하세요:

1. 현재 권한 부여 요구사항에 따른 HTTPS 및 권한 부여
   [현재 권한 부여 요구사항](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. 배포된 엔드포인트에 대한 신뢰할 수 있는 Host 및 Origin 정책을 정확하게 설정합니다.
1. 비밀 정보 저장, 토큰 대상 유효성 검사, 모든 작업에 대한 권한 부여를 적용합니다.
1. 요청 제한, 취소, 시간 초과, 상태 확인, stderr 또는 원격 측정 로깅을 설정합니다.
1. 필요한 경우 명시적 애플리케이션 핸들을 위한 공유 영구 저장소를 사용하고, 여기에
   호출자 바인딩, 만료, 작업별 권한 부여를 적용합니다.

프로토콜 세션을 신원 확인이나 권한 부여에 사용하지 마세요. 다음에 맞게
클라이언트를 구성하세요: 배포된 `/mcp` 엔드포인트를 대상으로 검색, 공개된 모든
도구, 라우팅 헤더 거부, 지원되지 않는 버전 오류를 검증하세요 `-32022`.

**검증의 범위:** 로컬 Java 프로토콜 테스트는 클라우드 리소스 없이 실행됩니다.
Docker 이미지 빌드, 플랫폼 프로비저닝, 공개 인그레스, 실제 클라우드
권한 부여는 여전히 사용자 환경에서 확인해야 합니다.
이 연습에는 클라우드 배포나 비용이 발생하는 리소스 생성이 포함되지 않습니다.

## 문제 해결

로컬 컨테이너가 시작되지 않으면 Docker 출력을 확인하고 포트
8080이 이미 사용 중인지 확인하세요. Inspector가 연결되지 않으면 컨테이너가
실행 중이며 호스트 포트가 루프백에 바인딩되어 있는지 확인하세요.

## 이해도 확인

1. 컨테이너 예시에서는 호스트 포트를 왜 `127.0.0.1`?
2. MCP 프로토콜 세션은 인증 메커니즘인가요?

루프백 바인딩은 다른 호스트에서의 접근을 제한합니다. 프로토콜 세션은
인증 메커니즘이 아니므로, 대신 모든 작업에 권한 부여를 적용하세요.

## 요약

로컬 서버는 노출을 제한해 실행하고, 원격 접근용 서버를 배포하기 전에 전송 및 권한 부여
제어를 검증하세요.

## 추가 자료

- [Azure Container Apps 개요](https://learn.microsoft.com/azure/container-apps/overview)
- [MCP 전송 요구사항](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP 보안 모범 사례](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## 다음 단계

계속 진행: [실습 구현](../../04-PracticalImplementation/README.md).
선택적으로 더 깊이 알아보려면 [고급 서버 주제를 살펴보세요](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->