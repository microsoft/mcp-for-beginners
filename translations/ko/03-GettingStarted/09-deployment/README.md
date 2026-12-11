# MCP 서버 배포

이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 중급. **예상 소요 시간:** 설정 시간 제외 60~120분
및 프로비저닝입니다. **선행 학습:** [테스트](../08-testing/README.md) 및
학습 경로에서 설명한 [보안 단계](../README.md#your-learning-path).

**학습 경로:** [이전: 테스트](../08-testing/README.md) |
[다음: 실습 구현](../../04-PracticalImplementation/README.md).

호스팅 플랫폼을 선택하기 전에 현재 MCP 서버를 패키징하세요. 패키지
만 업그레이드하는 것으로는 충분하지 않습니다. 배포된 클라이언트는 최신 검색 방식을 사용하고
모든 호출에 요청 메타데이터와 HTTP 라우팅 헤더를 전송해야 합니다.

## 학습 목표

- 로컬 하위 프로세스와 네트워크 서비스 중에서 선택합니다.
- 저장소에 체크인된 현재 서버를 컨테이너로 패키징합니다.
- 클라우드에 배포하기 전에 필요한 권한 부여 및 네트워크 제어를 파악합니다.

## 로컬 하위 프로세스

stdio 호스트는 서버를 직접 시작합니다. 먼저
[TypeScript 첫 서버](../01-first-server/solution/typescript/README.md)
를 Node.js 26.14.0 LTS로 빌드하세요:
다음 명령은 다음 위치에서 실행하세요 `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

호스트가 실행하도록 구성하세요 `node` 의 절대 경로를 지정하여 `build/index.js`.
다음을 지원하는 호스트를 사용하세요 `2026-07-28`사용자 지정 클라이언트는 해당 리비전을 고정해야 합니다.
시작 진단 메시지를 stdout에 출력하지 마세요.

## 로컬 HTTP 컨테이너

저장소에 체크인된 [Java 계산기](../samples/java/calculator/README.md),
를 사용하세요. 이 계산기는 관련 없는 구식 날씨 서버가 아니라 최신 MCP를 구현합니다.
Dockerfile은 Java 25와 Maven 3.9.16을 기반으로 빌드됩니다.

에서 `03-GettingStarted/samples/java/calculator`다음을 실행하세요:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

주소 재정의를 사용하면 서비스가 **컨테이너 내부에서**.
호스트 포트 바인딩을
`0.0.0.0` 로 변경하거나 인터넷에 공개하지 마세요. 이 로컬 계산기는
인증된 원격 서비스가 아닙니다.

Inspector 2.18.0을 연결하세요:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

최신 Streamable HTTP는 자체 완결형 POST 요청을 사용하며, `/sse`,
`initialize`세션 ID나 독립적인 GET 알림 스트림을 사용하지 않습니다. SDK는
를 설정하고, `MCP-Protocol-Version`, `Mcp-Method`명명된 작업의 경우
`Mcp-Name`도 JSON-RPC 본문과 일관되게 설정합니다.

## 클라우드 배포

컨테이너 서비스, Kubernetes 및 적합한 서버리스 플랫폼에서
동일한 프로토콜을 호스팅할 수 있습니다. 이 로컬 예제를 외부에 공개하기 전에 다음을 구현하고 검증하세요:

1. HTTPS 및 권한 부여를
   [최신 권한 부여 요구사항](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. 에 따라 설정합니다. 배포된 엔드포인트에 대해 신뢰할 수 있는 Host 및 Origin 정책을 정확하게 설정합니다.
1. 비밀 정보 저장, 토큰 대상 검증, 모든 작업에 대한 권한 부여.
1. 요청 제한, 취소, 시간 초과, 상태 확인 프로브, stderr 또는 원격 분석 로깅.
1. 필요한 경우 명시적 애플리케이션 핸들을 위한 공유 영구 저장소와
   호출자 바인딩, 만료 및 작업별 권한 부여.

프로토콜 세션을 신원 확인이나 권한 부여에 사용하지 마세요. 다음에 맞게
클라이언트를 구성하고 `/mcp` 노출된 모든
도구, 라우팅 헤더 거부 및 지원되지 않는 버전 오류를 확인하세요. `-32022`.

**검증 범위:** 로컬 Java 프로토콜 테스트는 클라우드 리소스 없이 실행됩니다.
Docker 이미지 빌드, 플랫폼 프로비저닝, 공개 인그레스 및 실시간 클라우드
권한 부여는 여전히 사용자 환경에서 확인해야 합니다.
이 실습에는 클라우드 배포나 과금 대상 리소스 생성이 포함되지 않습니다.

## 문제 해결

로컬 컨테이너가 시작되지 않으면 Docker 출력과 포트
8080이 이미 사용 중인지 확인하세요. Inspector가 연결되지 않으면 컨테이너가
실행 중이고 호스트 포트가 루프백에 바인딩되어 있는지 확인하세요.

## 이해도 확인

1. 컨테이너 예시에서 호스트 포트가 바인딩되는 주소가 `127.0.0.1`?
2. MCP 프로토콜 세션은 인증 수단인가요?

루프백 바인딩은 다른 호스트에서의 접근을 제한합니다. 프로토콜 세션은
인증 수단이 아니므로, 대신 모든 작업에 권한 부여를 적용하세요.

## 요약

로컬 서버는 노출을 제한해 실행하고, 원격 액세스를 위한 서버를 배포하기 전에 전송 및 권한 부여
제어를 검증하세요.

## 추가 자료

- [Azure Container Apps 개요](https://learn.microsoft.com/azure/container-apps/overview)
- [MCP 전송 요구사항](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP 보안 모범 사례](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## 다음 단계

계속해서 [실습 구현](../../04-PracticalImplementation/README.md).
선택적으로 더 자세히 알아보려면 [고급 서버 주제를 살펴보세요](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->