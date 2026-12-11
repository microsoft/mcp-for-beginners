# .NET Streamable HTTP 서버

이 강의는 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 및 공식 C# SDK 2.4.1.

Streamable HTTP를 통해 로컬 계산기 서버를 실행합니다.

## 학습할 내용

HTTP 서버의 덧셈 도구를 검색하고 호출합니다.

## 사전 요구 사항

다음을 사용하세요: [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (런타임 10.0.15) 및 [Node.js 26.14.0 LTS](https://nodejs.org/) (Inspector 2.18.0용).
아래 명령은 이 디렉터리에서 실행하세요.
다음을 참고하세요: [Streamable HTTP 강의](../../README.md).

SDK는 다음을 사용해 상태 비저장 요청을 처리합니다: `server/discover`, 요청별 버전 및 기능 메타데이터와 `resultType` 필드. 현재 HTTP 클라이언트는 `Mcp-Method` 를 전송하며, 도구 호출 시에는 `Mcp-Name`도 전송합니다. 초기화 핸드셰이크나 프로토콜 세션은 없습니다.

## -1- 종속 항목 설치

```bash
dotnet restore
```

## -2- 샘플 실행

```bash
dotnet run
```

서버는 기본적으로 다음 주소에 바인딩되며 `127.0.0.1:3001` Streamable을 통해 MCP를 제공합니다
HTTP 주소는 `/mcp`입니다. 기본 Host 허용 목록에는 루프백 이름과
주소만 허용됩니다. 다음이 없는 요청은 `Origin` 헤더가 허용되며, 헤더가 제공된 경우 그 값은
`Origin` 요청의 스킴 및 권한과 정확히 일치해야 합니다. 이 로컬
데모에는 인증이 없습니다. 원격으로 공개하기 전에 HTTPS와 권한 부여를 추가하고 배포 호스트 이름에 맞게
`AllowedHosts` 를 구성하세요.

## -3- 샘플 테스트

아래 명령을 실행하기 전에 별도의 터미널을 열어 (서버가 계속 실행 중인지 확인하세요).

한 터미널에서 서버를 실행한 상태로 다른 터미널을 열고 다음 명령을 실행하세요:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

그러면 샘플을 테스트할 수 있는 시각적 인터페이스를 갖춘 웹 서버가 시작됩니다.

> 다음 항목을 선택하세요: **Streamable HTTP** 를 전송 유형으로 선택하고 URL을 다음과 같이 설정하세요: `http://127.0.0.1:3001/mcp`.

서버가 연결되면 다음을 수행하세요: 

- 도구 목록을 확인하고 다음을 실행하세요: `add_numbers`. 인수로 2와 4를 전달하면 결과로 6이 표시됩니다.

> [!NOTE]
> C# 메서드는 `AddNumbers`라고 호출되며, MCP C# SDK는 이를 snake_case 로 게시합니다: `add_numbers`.

### CLI 모드에서 테스트하기

다음 명령을 실행해 CLI 모드에서 바로 시작할 수 있습니다:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

목록에는 다음이 포함되어야 합니다: `add_numbers` 정수 입력 `a` 및 `b`. 전체
응답에는 다음도 포함됩니다: `resultType`, `ttlMs`, 그리고 `cacheScope`.

도구를 호출하려면 다음을 입력하세요:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

도구 결과에는 다음이 포함되어야 합니다: `3`.

> [!TIP]
> 다음에서 자세히 알아보세요: [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### 자동화된 프로토콜 테스트

저장소 전체를 복제한 상태에서 다음을 따르세요: [.NET 테스트 안내](../../../tests/dotnet/README.md). 테스트 모음은 검색, 목록 조회, `add_numbers`지원되지 않는 버전 오류, HTTP 메타데이터 헤더, 프로토콜 세션이 없는지 여부, 신뢰할 수 없는 출처·허용 목록에 없는 호스트·단독 GET 스트림의 거부 여부를 확인합니다.

npm 레지스트리에 고정된 Inspector 릴리스가 없다면 링크된
테스트 안내에 소스에서 빌드하는 방법이 설명되어 있습니다. 다음을 지정해
`--protocol-era modern` CLI의 레거시 기본값을 피하세요.

## 문제 해결

Inspector가 연결되지 않으면 서버가 포트 3001에서 실행 중인지,
그리고 위에 표시된 엔드포인트를 사용해 Streamable HTTP를 선택했는지 확인하세요.

## 이해도 확인

이 루프백 데모는 호출자를 인증하나요? 아니요. 원격으로 공개하기 전에 적절한 권한 부여
및 배포 제어를 추가하세요.

## 요약

로컬 서버는 Streamable HTTP를 통해 계산기 도구 호출을 처리합니다.

## 다음 단계

다음 내용을 이어서 살펴보세요: [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->