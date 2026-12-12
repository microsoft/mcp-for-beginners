# .NET 계산기 클라이언트

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 및 공식 C# SDK 2.4.1.

로컬 .NET 계산기 서버를 시작하는 클라이언트를 실행합니다.

## 배울 내용

stdio를 통해 서버를 검색하고 덧셈 도구를 호출합니다.

## 필수 조건

다음 버전을 사용하세요: [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (런타임 10.0.15).
저장소 전체를 클론하고 이 디렉터리에서 명령을 실행하세요.
다음 내용을 살펴보세요: [첫 번째 클라이언트 강의](../../README.md).

클라이언트는 `McpClientOptions.ProtocolVersion` 을 `2026-07-28`로 고정하며, 이를 통해 레거시 핸드셰이크로 대체되는 것을 방지합니다. SDK는 서버를 검색하고 각 요청에 버전 및 기능 메타데이터를 전송합니다.

## -1- 서버 빌드

클라이언트는 형제
[server](../server/README.md) 프로젝트에서 컴파일된 서버를 시작하므로 먼저 빌드하세요:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- 종속성 설치

```bash
dotnet restore
```

## -3- 샘플 실행

```bash
dotnet run
```

클라이언트는 `add` 도구를 나열하고 `Result: Sum 4`을 보고합니다. 서버 로그
메시지도 stderr에 표시될 수 있습니다.

## 자동화된 테스트

저장소 전체를 클론한 후 [.NET 테스트 안내](../../../tests/dotnet/README.md)를 따르세요. 테스트 모음은 이 클라이언트를 실행하고 `Result: Sum 4` 와 서버의 프로토콜 응답을 확인합니다.

## 문제 해결

클라이언트가 서버를 시작하지 못하면 형제 `server` 프로젝트를
위에 나온 대로 빌드하고 SDK 버전을 확인하세요. 그런 다음 이 디렉터리에서 클라이언트를 실행하세요.

## 이해도 확인

왜 서버를 먼저 빌드해야 할까요? 이 클라이언트는 컴파일된 서버 어셈블리를 시작합니다.

## 요약

클라이언트는 서버를 시작하고, 도구를 검색한 다음 호출합니다.

## 다음 단계

다음 강의인 [LLM 클라이언트 강의](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->