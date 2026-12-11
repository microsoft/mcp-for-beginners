# Python의 구독

이 강의는 [MCP 사양 2026-07-28을 대상으로 합니다](https://modelcontextprotocol.io/specification/2026-07-28).

보드 변경을 수신하고, 각 이벤트마다 다시 가져오며, 서버가
스트림을 닫은 후 복구합니다. 먼저 [강의 개요를](../../README.md) 읽어 보세요.

## 사전 요구 사항 및 설정

Python 3.13.17을 사용하세요. 이 디렉터리에서:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS에서는/Linux에서는 `source .venv/bin/activate` 대신 사용해 활성화합니다.
고정된 의존성은 MCP SDK 2.3.0뿐입니다.

## 실행

```powershell
python -W error client.py
```

클라이언트는 `server.py` 를 stdio로 시작하고, 하나의 구독
수명 주기를 따라 진행한 뒤 JSON 보고서를 출력합니다. 이를 다음과
[예상 출력](../../README.md#run-the-lab).

## 검증

```powershell
python -W error -m unittest -v test_subscriptions
```

테스트 14개가 통과할 것으로 예상됩니다. 대부분은 프로세스 내 서버에 직접 연결합니다.
전송 손실 테스트는 대신 SDK의 JSON-RPC 디스패처를 메모리
스트림을 통해 실행하고, 완료 결과 없이 서버 출력을 닫은 뒤
새 연결을 엽니다. 다음을 확인합니다. `SubscriptionLost`, 다시 구독하고, 변경 사항을 놓친 후에도 새 스냅샷을 받는지
그리고 이벤트를 재생하지 않고 새 이벤트를 전달하는지 확인합니다.
재시도 테스트에서는 서버를 `recording_relay` 를 통해
`wire_recorder.py`에서 가져온 첫 번째 `add_task` 응답을 버리고,
매개변수 `operation_key`를 지정한 경우와 지정하지 않은 경우 모두 재시도합니다. 문서화된 클라이언트 테스트는 stdio 클라이언트를
하위 프로세스로 실행하고 `--record`을 사용한 뒤, 기록된 추적 정보를 확인합니다.

## 와이어 추적 기록하기

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

언어에 관계없이 stdio 서버의 추적 정보를 기록하려면 레코더를 서버의
명령 앞에 배치합니다: `python wire_recorder.py --out trace.jsonl -- <server command>`.
다음을 참조하세요: [listen 스트림과 call 스트림 구분하기](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->