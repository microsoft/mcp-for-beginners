# Python에서 구독하기

이 강의는 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

보드 변경을 수신하고, 각 이벤트마다 데이터를 다시 가져오며, 서버가
스트림을 닫은 후 복구합니다. 먼저 [강의 개요](../../README.md) 를 읽으세요.

## 사전 요구 사항 및 설정

Python 3.13.17을 사용하세요. 이 디렉터리에서:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux에서는 `source .venv/bin/activate` 대신.
고정된 의존성은 MCP SDK 2.3.0뿐입니다.

## 실행

```powershell
python -W error client.py
```

클라이언트는 `server.py` stdio를 통해 시작해 구독 하나의
수명 주기를 진행하고 JSON 보고서를 출력합니다. 이를
[예상 출력](../../README.md#run-the-lab).

## 를 확인하세요

```powershell
python -W error -m unittest -v test_subscriptions
```

통과하는 테스트는 14개여야 합니다. 대부분은 프로세스 내 서버에 직접 연결합니다.
대신 전송 연결 끊김 테스트는 SDK의 JSON-RPC 디스패처를 메모리
스트림에서 실행하고, 완료 결과 없이 서버의 출력을 닫은 다음 새
연결을 엽니다. 다음을 확인합니다 `SubscriptionLost`, 다시 수신을 시작하고, 변경 사항을 놓친 뒤 새 스냅샷을 받는 것
, 이벤트가 재생되지 않는 것, 새 이벤트가 전달되는 것입니다.
재시도 테스트에서는 서버를 `recording_relay` 를 통해
`wire_recorder.py`에서 첫 번째 `add_task` 응답을 버리고,
하나의 `operation_key`가 있거나 없을 때 모두 재시도합니다. 문서화된 클라이언트 테스트에서는 stdio 클라이언트를
하위 프로세스로 실행하며, 다음을 사용해 `--record`기록된 추적을 확인합니다.

## 와이어 추적 기록하기

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

언어에 관계없이 어떤 stdio 서버든 추적하려면, 레코더를 서버의
명령 앞에 두세요: `python wire_recorder.py --out trace.jsonl -- <server command>`.
다음을 참조하세요 [listen 스트림과 call 스트림 구분하기](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->