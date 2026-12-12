# Python의 상태 비저장 코어

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

검색, 호출별 메타데이터, 명시적 핸들, 그리고 복제본 간
권한 부여를 알아봅니다. 실행하기 전에 [강의와 로컬 전용 ID 관련 경고를](../../README.md)
읽고 HTTP 모드를 실행하세요.

## 사전 요구 사항 및 설정

Python 3.13.17을 사용하세요. 이 디렉터리에서 가상 환경을 만들고 활성화한
다음 정확한 버전을 설치하세요:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS에서/Linux에서는 다음 명령으로 활성화하세요 `source .venv/bin/activate` 대신.
고정 버전은 MCP SDK 2.3.0, Uvicorn 0.54.0, httpx2 2.17.0입니다.
SDK 지원 최저 버전은 2.0.0이며, 저장소의 기준 버전은 2.3.0입니다.

## 실행

```powershell
python -W error client.py
```

다음 항목이 검색되고 `2026-07-28`의도적으로 지원되지 않는
버전이 거부되며 (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`그리고
`Documents: guide`이 표시될 것으로 예상하세요. 두 STDIO 호출 모두 복제본을 보고합니다 `stdio`.

HTTP의 경우 이 서버를 실행 상태로 유지하세요:

```powershell
python -W error server.py --http
```

같은 환경의 다른 터미널에서:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

생성과 이어 실행에서 서로 다른 복제본이 표시되고, 추가로 `Documents: guide`.
Ctrl+C를 눌러 서버를 중지하세요.

게이트웨이는 구독
확인 응답을 포함한 응답 청크를 즉시 전달합니다. 오직 `subscriptions/listen` 읽기 시간 제한이 없으며, 일반
호출에는 업스트림 시간 제한 5초가 유지됩니다. 다운스트림 스트림이 끝나면 업스트림 응답을 닫습니다. 자세한 내용은
을 참조하세요. [강의 3.19](../../../19-subscriptions/README.md)
변경 이벤트 및 다시 구독하는 방법을 확인하세요. 이 예제 바구니의 카탈로그는 변경되지 않습니다.
명시적 서버 버전은 권장되는 응답 ID
메타데이터를 제공합니다. 해당 ID는 교육용 자격 증명을 대체하지 않습니다.

## 확인

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

테스트 5개가 모두 통과하고 도구 2개가 나열될 것으로 예상하세요. 테스트는 자체 서버를 실행하고 중지합니다. API 출처 및 근거의 한계는
에 나와 있습니다. [강의](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->