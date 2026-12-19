# 예시 시나리오 실행하기

이 로컬 애플리케이션은 고객 지원 참고 자료 검색,
의료 교육 사례 검색, 금융 산술을
공식 MCP Python SDK를 통해 실행합니다. 모든 픽스처는 가상의 데이터입니다. 모델을 호출하거나,
티켓을 보내거나 전자 건강 기록에 접근하거나 (EHR)금융
결정을 내리거나 외부 서비스를 사용하지 않습니다.

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이것은 [초기 도입에서 얻은 교훈](../../README.md).
Python 설치 및
종속 항목 다운로드 시간을 제외하고 실행 및 검토에 10~15분 정도 걸립니다.

상위 강의에서는 stdio, JSON-RPC, 스키마 및 기타 MCP 용어를 설명합니다.
Python에서 데코레이터는 함수를 서버에 등록하고, Pydantic
모델은 구조화된 데이터를 설명하고 검증합니다.

## 학습 목표

- 클라이언트를 실행하고 세 가지 합성 도구의 결과를 확인합니다.
- 검색된 프롬프트만으로는 사람의 검토가 강제되지 않는 이유를 설명합니다.

## 요구 사항

- Python 3.10 이상. 예시 기준 환경은 CPython `3.13.17`.
- `mcp==2.3.0`, 다음 항목에 고정되어 있습니다 `requirements.txt`.
- `pytest==9.2.0` 테스트용이며 다음 항목에 고정되어 있습니다 `requirements-test.txt`.

SDK 버전과 프로토콜 버전은 별개입니다.

## 설치 및 실행

저장소 루트에서 터미널을 연 다음 샘플 디렉터리로 이동합니다.

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

Windows의 PowerShell에서:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

macOS 또는 Linux에서는 다음 디렉터리로 이동하고 `07-LessonsfromEarlyAdoption/samples/python`,
다음을 사용해 `python3` 환경을 만들고 다음을 실행한 뒤 `export PYTHONUNBUFFERED=1`그리고
다음을 `.\.venv\Scripts\python.exe` 로 바꿉니다. `./.venv/bin/python`.
자격 증명은 필요하지 않습니다. 클라이언트는 stdio
하위 프로세스를 시작하고 종료하며, 네트워크 서비스가 계속 대기 상태로 남지 않습니다.

성공적으로 실행되면 클라이언트는 다음 값을 비롯한
여러 값이 포함된 JSON을 출력합니다.

| 필드 | 예상 값 |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

테스트 명령을 실행하면 0보다 많은 테스트가 통과하고 실패는 없어야 합니다.
클라이언트는 한 번의 실행으로 세 도구를 호출하고, 리소스를 읽고,
검토 프롬프트를 가져옵니다. 모델은 호출하지 않습니다.

다음을 직접 실행하는 것은 `server.py` stdio MCP 클라이언트를 연결할 때뿐입니다. stdin에서
JSON-RPC를 기다리는 프로그램이며 대화형 터미널 애플리케이션이 아닙니다. 프로토콜 메시지가
stdout으로 전달되므로 진단 메시지를 stdout에 출력하지 마세요.

## 문제 해결

- **Python을 찾을 수 없음:** Python을 설치하고 터미널을 다시 여세요. 다음을 사용해
  `python --version` (또는 `python3 --version` macOS에서/Linux에서) 설치 여부를 확인하세요.
- **종속 항목을 설치할 수 없음:** 네트워크 연결 및 패키지
  사용 가능 여부를 확인한 다음 샘플 디렉터리에서 설치 명령을 다시 실행하세요. requirements 파일은 직접 종속 항목은 고정하지만 모든 전이적 패키지를 고정하지는 않습니다.
  requirements 파일은 직접 종속 항목은 고정하지만 모든 전이적 패키지를 고정하지는 않습니다.
- **모듈을 찾을 수 없음:** 설치 명령과 클라이언트 명령을 모두
  시스템 인터프리터가 아닌 가상 환경의 Python으로 실행하세요.
- **서버가 대기 상태인 것처럼 보임:** 직접 실행한 `server.py` 을
  Ctrl+C로 중지하고 대신 `client.py` 을 실행하세요. 서버는 stdin에서 프로토콜 메시지를 기다립니다.
  명령을 입력하는 것이 아닙니다.
- **`server/discover` 시간 초과가 발생함:** 다음이 설정되어 있는지 `PYTHONUNBUFFERED=1` 터미널에
  확인하고 클라이언트를 다시 시도하세요. 이것이 도움이 되는지는 알 수 없습니다. SDK는 해당 변수를 서버 하위 프로세스로 전달하지 않으며,
  변수가 설정된 경우에도 시간 초과가 발생한 적이 있습니다. 문제가 계속되면 전체 오류, Python 버전,
  설치된 패키지 버전을 기록하세요. 고정되지 않은 전이적 종속 항목은 설치 환경마다
  다를 수 있습니다.
  고정되지 않은 전이적 종속 항목은 설치 환경마다 다를 수 있습니다.
- **테스트 실패 또는 출력이 다름:** Python 및 설치된 SDK
  버전을 확인하고 표시된 오류를 읽어 보세요.

## 구현 살펴보기

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) 는 데코레이터를 사용해 도구, 리소스, 프롬프트를
`MCPServer` 등록합니다. Pydantic 모델은 구조화된 도구 출력 스키마를 생성합니다.
Python `Literal` 유형은 지원 및 의료 입력을 특정 값으로 제한하고,
10진수 문자열 스키마는 금융 입력 범위를 제한합니다. 서버는 잘못된 입력에 대해
명시적인 도구 오류를 반환합니다. 도구 주석은 동작을 설명하지만
권한을 부여하거나 강제하지는 않습니다.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) 는 하위 프로세스에 환경 자체의 `sys.executable` 를 사용합니다.
고정된 클라이언트 모드만 이 SDK에서 합성 검색 결과를 제공하므로,
명시적으로 다음을 전송하고 `server/discover`반환된 버전을 검증한 후 실제 결과를 채택합니다.
캐시된 검색 결과는 증거로 인정하지 않습니다.

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) 는 두 가지 지원 주제,
의료 사례, 광고된 모든 기본 요소, 정확한 손실 및 반올림 경계,
잘못된 인수, 누락된 리소스 `-32602`및 문서화된
클라이언트, 원본 최신 결과 메타데이터, 지원되지 않는 버전을 다룹니다. `-32022`.

## 출처 및 제한 사항

등록 방식은 다음의 공식 소스 코드를 따릅니다.
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [도구 및 리소스 예시](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [프롬프트 예시](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [클라이언트 구현](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [검색 및 채택 구현](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

도메인 픽스처와 산술은 교육용으로 만든 예시이며, 실제 고객 구현이나
임상 또는/금융 모델에서 복사한 것이 아닙니다. 로컬 stdio만
테스트했습니다. HTTP, 인증, 배포, 모델 라우팅, 규정 준수, 외부
서버 및 Windows 이외 환경에서의 실행은 테스트하지 않았습니다. SDK의 레거시
호환성은 비활성화되지 않았으며 이 테스트의 범위에도 포함되지 않습니다.

## 요약 및 다음 단계

다음으로 돌아가 [세 가지 시나리오](../../README.md#three-illustrative-scenarios)
와 설명을 출력 결과와 비교해 보세요. 샘플은 합성 데이터와 검토 프롬프트를 가져오지만,
승인을 강제하거나 모델을 호출하지는 않습니다. 그런 다음
상위 강의의 지식 확인 문제를 풀어 보세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->