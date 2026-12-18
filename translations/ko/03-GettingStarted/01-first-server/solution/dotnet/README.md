# .NET 첫 서버

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 공식 C# SDK 2.4.1을 대상으로 합니다.

덧셈 도구를 제공하는 로컬 .NET 서버를 실행합니다.

## 학습할 내용

stdio를 통해 서버를 시작하고 도구를 살펴봅니다.

## 사전 요구 사항

다음을 사용하세요: [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (런타임 10.0.15). Inspector 2.18.0을 사용하려면 다음을 설치하세요: [Node.js 26.14.0 LTS](https://nodejs.org/).
아래 명령을 이 디렉터리에서 실행하세요.
다음 내용을 살펴보세요: [첫 서버 강의](../../README.md).

SDK는 `server/discover`요청별 버전 및 기능 메타데이터와 `resultType` 필드를 처리합니다. 자동화된 테스트에서는 프로토콜 버전을 고정하므로 이전 핸드셰이크로 조용히 대체되지 않습니다.

## -1- 종속성 설치

```bash
dotnet restore
```

## -2- 샘플 실행

```bash
dotnet run
```

서버는 stdio 전송 방식을 사용합니다. stdin에서 클라이언트를 기다리고 로그 메시지는 stderr에 씁니다. 서버를 중지하려면 `Ctrl+C` 를 누르세요.

## -3- 샘플 테스트

Inspector가 자체 서버 복사본을 시작하므로 2단계에서 실행한 서버를 계속 켜 둘 필요가 없습니다. 다음 명령을 실행하세요:

먼저 빌드한 다음 컴파일된 서버를 실행하여 패키지 복원이나 빌드 출력이 프로토콜에 간섭하지 않도록 하세요:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

그러면 샘플을 테스트할 수 있는 시각적 인터페이스를 갖춘 웹 서버가 시작됩니다.

서버가 연결되면 도구를 나열해 보고 다음을 실행하세요: `add`, 인수 2와 4를 사용하면 결과에서 `Sum 6` 를 확인할 수 있습니다.

### CLI 모드에서 테스트

다음 명령을 실행하면 CLI 모드에서 직접 시작할 수 있습니다:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

목록에는 `add` 와 정수 인수 `a` 및 `b`가 포함되어야 합니다. 전체
응답에는 다음과 같은 프로토콜 필드가 포함됩니다: `resultType`, `ttlMs`, 그리고
`cacheScope`도 포함됩니다. 서버 로그가 stderr에 표시될 수도 있습니다.

> [!NOTE]
> C# 메서드는 `Add`라고 호출되지만 MCP C# SDK는 도구 이름을 snake_case로 공개하므로 도구 이름은 `add`.

도구를 호출하려면 다음을 입력하세요:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

도구 결과에는 다음이 포함되어야 합니다: `Sum 3`.

> [!TIP]
> 다음 문서에서 자세히 알아보세요: [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### 자동화된 프로토콜 테스트

저장소 전체를 복제한 경우 다음을 따르세요: [.NET 테스트 안내](../../../tests/dotnet/README.md). 이 안내에서는 이 서버를 빌드하고 검색, 도구 목록 표시, `add`및 지원되지 않는 프로토콜 버전의 거부를 확인합니다.

npm 레지스트리에 고정된 Inspector 릴리스가 없다면, 링크된
테스트 안내에서 소스 코드로 빌드하는 방법을 설명합니다. 다음을 유지하세요:
`--protocol-era modern` CLI의 레거시 기본값을 사용하지 않도록 하세요.

## 문제 해결

Inspector가 서버를 시작하지 못하면 다음이 `dotnet build` 완료되었는지, 그리고
컴파일된 DLL이 위에 표시된 경로에 있는지 확인하세요.

## 이해도 확인

Inspector를 시작하기 전에 빌드하는 이유는 무엇인가요? 컴파일된 서버를 실행하면
빌드 출력이 stdio 프로토콜 스트림에 들어가는 것을 방지할 수 있습니다.

## 요약

Inspector가 서버를 시작하고 stdio를 통해 덧셈 도구를 호출합니다.

## 다음 단계

다음 내용을 계속 진행하세요: [첫 클라이언트](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->