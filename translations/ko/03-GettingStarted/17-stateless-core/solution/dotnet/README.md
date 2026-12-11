# .NET 기반 무상태 코어

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

실제 디스커버리, 요청별 메타데이터, 명시적 핸들, 복제본 간
권한 부여를 다룹니다. 실행하기 전에 [강의와 로컬 전용 ID 경고를 읽으세요](../../README.md)
HTTP 모드를 실행하기 전에.

## 사전 요구 사항 및 설정

표준 라이브러리 테스트 러너에는 .NET SDK 10.0.404와 Python 3.13.17을 사용하세요.
이 디렉터리에서:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` 및 `ModelContextProtocol.AspNetCore` 은(는) 다음 버전으로 고정되어 있습니다
2.4.1이며 대상은 `net10.0`입니다. SDK 지원 최소 버전은 2.0.0이며, 이 샘플은
저장소의 더 최신 대상 버전을 사용합니다. 컴파일 시 경고는 오류로 처리됩니다.

## 실행

```powershell
dotnet run --no-build -- --client
```

다음이 출력되는지 확인하세요: `Discovered 2026-07-28`와 두 도구 이름, 그리고 다음을 포함하는 결과 `guide`.
클라이언트는 리비전을 고정하고 레거시 대체 동작 없이 실제 디스커버리를 수행합니다.

HTTP 모드에서는 이 서버를 계속 실행 상태로 두세요:

```powershell
dotnet run --no-build -- --http
```

다른 터미널에서:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

다음이 포함된 JSON 결과를 확인하세요 `guide`. 테스트는 생성과
후속 요청이 서로 다른 복제본을 사용하는지 확인합니다. Ctrl+C를 눌러 서버를 중지하세요.

## 확인

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

테스트 5개가 통과하고 도구 2개가 나열되는지 확인하세요. 테스트는 자체 서버를 실행하고 종료합니다. API 출처와 증거의 한계는
강의에 있습니다 [강의](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->