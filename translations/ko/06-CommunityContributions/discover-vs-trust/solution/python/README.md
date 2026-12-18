# Python에서 발견은 신뢰와 같지 않습니다

> 이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

로컬 레지스트리 목록을 검증하고, 사람이 승인한 도구 정의를 고정하며,
도구 출력을 인용된 데이터로 유지합니다. 먼저 [실습 개요를](../../README.md)
읽으세요.

## 사전 요구 사항 및 설정

Python 3.13.17을 사용하세요. 이 디렉터리에서:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS에서는/Linux에서는 다음을 사용해 활성화하고 `source .venv/bin/activate` 대신 사용하세요. 유일한
고정 항목은 MCP SDK 2.3.0입니다. 스키마 검사는 `jsonschema`을 사용하며, SDK가
이미 설치합니다.

## 실행

```powershell
python -W error client.py
```

클라이언트는 다음의 세 목록을 검증하고 `fixtures`을 시작해 `server.py` 을 통해
세 번 stdio로 실행한 다음 JSON 보고서를 출력합니다. 이를 다음과 비교하세요:
[예상 출력](../../README.md#run-the-lab).

선택 실습은 Beta이며 선택 사항입니다. 각 실행은 픽스처를 사용 가능한
`127.0.0.1` 포트에서 시작한 다음 중지합니다:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## 파일

| 파일 | 용도 |
| --- | --- |
| `trust_gate.py` | 목록 검증, 패키지 조정, 출처 키 기반 허용 목록, 정의 해싱, 도구 게이트 및 인용된 출력 |
| `server.py` | 다음 `MCPServer` 픽스처입니다. 다음으로 실행하세요: `--variant trusted` 또는 `--variant changed` stdio를 통해 실행합니다. 선택 실습의 경우, `loopback_http` 다음에서 제공합니다: `127.0.0.1` AI Catalog 및 Server Card와 함께. |
| `client.py` | 세 번의 실행 안내 |
| `server_card.py` | Beta 선택 실습의 카드 검색, 검증 및 다음과의 비교 `server/discover` |
| `server_card_elective.py` | 하나의 카드 변형에 대해 선택 실습을 실행합니다 |
| `skill_gate.py` | Skills 선택 실습의 호스트 측 게이트: 매니페스트 검사, 출처에 연결된 승인, 지연 검증 읽기 및 `allowed-tools` 권한을 부여합니다 |
| `fixtures/skills.json` | 기록된 세 가지 `skills/list` 스냅샷: 신뢰할 수 있는 상태, 추가된 파일, 변경된 설명 |
| `test_discover_vs_trust.py` | 오프라인 테스트 37개 |
| `fixtures/` | 유효한 목록, 유효하지 않은 목록, 잘못된 네임스페이스의 목록, 그리고 다음이 포함된 로컬 패키지 메타데이터 `mcp-name` 표식 |
| `schema/` | 고정된 레지스트리 및 Server Card 스키마, 해당 라이선스와 [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) URL, 커밋 및 SHA-256 해시가 포함된 |

## 검증

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

테스트 37개가 모두 통과해야 합니다. 다음 명령으로도 실행할 수 있습니다:
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

테스트는 다음을 제외하고 네트워크를 사용하지 않으며, `127.0.0.1` 자격 증명도 사용하지 않고, 픽스처는
어디에도 쓰기를 수행하지 않습니다. 대부분은 프로세스 내 서버에 연결합니다. 선택 실습의
테스트는 사용 가능한 루프백 포트에서 HTTP 픽스처를 시작하고, 문서화된 스크립트
테스트는 `client.py` 및 `server_card_elective.py` 을 하위 프로세스로 실행하며
경고를 오류로 처리합니다.

| 테스트 클래스 | 검증 내용 |
| --- | --- |
| `ListingTests` | 유효한 목록은 통과합니다. 유효하지 않은 목록은 고정된 스키마 검사를 통과하지 못하며, 잘못된 네임스페이스의 목록은 네임스페이스 및 소유권 검사에서 실패합니다. 비슷하게 보이는 네임스페이스, 패키지 불일치, 잘못된 npm 또는 OCI 표식, 버전 범위, 변경된 스키마 바이트는 거부됩니다. |
| `DiscoveryIsNotPermissionTests` | 발견된 도구는 허용 목록에 추가되기 전까지 호출할 수 없습니다. `readOnlyHint` 은 승인을 부여하지 않습니다. 승인은 구성된 출처를 따르며, `serverInfo`. |
| `ToolPoisoningTests` | 변경되지 않은 정의는 통과합니다. 설명 변경, 새 도구 추가 또는 주석만 변경한 경우에는 사람이 승인하기 전까지 차단됩니다. 변경된 출력과 삽입된 텍스트는 출처가 표시된 인용 데이터로 유지됩니다. |
| `ServerCardElectiveTests` | Beta 선택 실습: 정확한 카드는 다음과 일치하고 `server/discover` 아무 권한도 부여하지 않으며, 달라진 카드는 다음보다 우선되지 않습니다: `server/discover`잘못된 카드는 스키마 검사를 통과하지 못하고, 루프백이 아닌 일반 HTTP는 거부되며, 카탈로그 항목에는 다음 중 정확히 하나가 필요합니다: `url` 또는 `data`. |
| `DocumentedScriptsTests` | 두 스크립트 모두 다음과 함께 실행되고 `-W error`표준 오류에는 아무것도 쓰지 않으며 핵심 결과를 출력합니다. |

돌아가기: [실습 개요](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->