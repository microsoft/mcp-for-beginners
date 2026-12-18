# Python에서 Tasks 사용하기

이 강의는 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

다음 확장을 사용하도록 설정하고 `io.modelcontextprotocol/tasks` 작업 핸들을 저장한 뒤
재시작하고 같은 핸들의 결과를 폴링합니다. 다음을 읽으세요
[강의 개요](../../README.md) 먼저.

## 사전 요구 사항 및 설정

Python 3.13.17을 사용하세요. 이 디렉터리에서 다음을 실행합니다:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS에서는/Linux에서는 다음 명령으로 활성화하고 `source .venv/bin/activate` 대신 사용하세요.
고정된 버전은 MCP SDK 2.3.0뿐입니다. SQLite는 Python에 포함되어 있습니다.

## 파일

| 파일 | 기능 |
| --- | --- |
| `server.py` | 보고서 서버입니다. `TasksExtension` Tasks 와이어 계약을 제공하고 SQLite에 작업을 저장합니다. |
| `client.py` | Tasks 모델, `TaskClient`, `TasksClientExtension`그리고 작업 도중 재시작하는 stdio 데모입니다. |
| `wire_trace.py` | 메모리 내 Streamable HTTP로 서버를 실행하고, 두 개의 데모 클라이언트를 사용해 와이어 데이터를 기록합니다. |
| `fixtures/wire-trace-2026-07-28.json` | 커밋된 와이어 추적 기록입니다. |
| `test_tasks.py` | 각각 하나의 동작을 다루는 21개의 테스트가 [강의에 있습니다](../../README.md#verify-the-behavior). |

## 실행

```powershell
python -W error client.py
```

클라이언트는 시작합니다 `server.py` stdio를 통해 세 번 실행됩니다. 각 서버 프로세스는
하나의 SQLite 파일을 공유하므로, 세 번째 프로세스는 두 번째 프로세스가 만든 작업을
재개할 수 있습니다. 클라이언트는 JSON 보고서를 출력합니다. 이를 다음과 비교하세요:
[예상 출력](../../README.md#run-the-lab).

클라이언트는 상태 디렉터리를 삭제합니다 (`.task-state`) 종료할 때. 이를 보존하고
`tasks.db` 또한 `handle.json` 검사할 수 있도록 다음을 실행하세요
`python -W error client.py --keep-state`.

## 와이어 추적 기록 확인

```powershell
python -W error wire_trace.py --check
```

다음으로 시작하고 `Checked 8 exchanges` 다음으로 끝나는 행이 표시됩니다
`every request sent 2026-07-28.` 또한 모든
`tasks/*` 요청에 작업 ID가 포함되었는지 `Mcp-Name` 헤더에서 확인합니다.

픽스처에는 SDK 자체 클라이언트 이름과 버전이 기록됩니다. SDK를 업그레이드한 후
SDK를 다음 명령으로 다시 생성하고 `python -W error wire_trace.py` 그리고
커밋하기 전에 diff를 검토하세요.

## 검증

```powershell
python -W error -m unittest -v test_tasks
```

21개의 테스트가 통과해야 합니다. 대부분 가짜 시계를 사용하는 메모리 내 Streamable HTTP 서버를 대상으로 실행되므로
대기하는 테스트도 없고 포트를 열어 두는 테스트도 없습니다. 재시작 테스트는 서버와 클라이언트를 종료한 다음, 같은 SQLite 파일에서 새 서버와 클라이언트를 엽니다.
문서화된 클라이언트 테스트는 동일한 SQLite 파일을 사용해 새 서버와 클라이언트를 엽니다.
문서화된 클라이언트 테스트는 다음과 같이 실행됩니다 `client.py` 다음과 같은
하위 프로세스로 실행됩니다.

pytest로도 같은 테스트를 실행할 수 있습니다:

```powershell
python -m pytest -q -p no:cacheprovider
```

다음이 표시되어야 합니다 `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->