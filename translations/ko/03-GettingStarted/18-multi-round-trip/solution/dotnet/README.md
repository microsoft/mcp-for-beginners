# .NET을 사용한 다중 왕복 입력

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

다음 내용을 알아봅니다 `InputRequiredException`, 시간 제한이 있는 보호된 상태, 그리고 SDK
사용자에게 실제 결정을 요청하는 엘리시테이션 핸들러입니다. 다음 내용을 읽어 보세요.
[정체성 및 재생 경계](../../README.md#protect-continuation-state).

## 사전 요구 사항 및 설정

표준 라이브러리 테스트 실행기에는 .NET SDK 10.0.404와 Python 3.13.17을 사용하세요.
이 디렉터리에서:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` 및 `ModelContextProtocol.AspNetCore` 버전이 고정되어 있습니다:
2.4.1이며, 대상은 `net10.0`입니다. SDK 지원 최소 버전은 2.0.0이며, 이 샘플은
더 최신의 저장소 대상 버전을 사용합니다. 컴파일 시 경고를 오류로 처리합니다.

## 실행

```powershell
dotnet run --no-build -- --client
```

다음을 예상하세요 `input_required: original request has ended`. 다음을 입력하세요 `brief` 했을 때
메시지가 표시되면, 다음을 예상하세요 `complete: brief note about MCP`. 다음으로 반복해서 `decline`
또는 `cancel`를 사용하면 메모가 표시되지 않아야 합니다. SDK는 상태를 에코하고
핸들러가 사용자의 결정을 반환한 후에만 재시도합니다.

HTTP의 경우 이 서버를 계속 실행해 두세요:

```powershell
dotnet run --no-build -- --http
```

다른 터미널에서:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

상호작용은 동일합니다. Ctrl+C를 눌러 서버를 중지하세요.

## 확인

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

테스트 5개가 모두 통과하고 다음이 표시되어야 합니다 `preview_note` 도구입니다. 테스트는 자체 서버를 시작하고 중지합니다.
Inspector는 탐색을 확인하고, SDK 클라이언트 테스트는
전체 왕복을 테스트합니다. 다음을 참조하세요 [API 소스 및 근거 자료](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->