# 로컬 CSV 기여 예제

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 중급. **예상 소요 시간:** 45~90분, 설정 및
종속 항목 다운로드 시간 제외.

이 교육과정에서 작성한 서버는 공식 Python SDK를 사용하여
데이터베이스, 모델, API 키 또는 네트워크 서비스 없이 유용한 기여 방법을 보여 줍니다.
다음을 사용하며 `mcp==2.3.0` 및 CPython `3.13.17`을 사용합니다. SDK의 최소 Python 버전은
3.10입니다. 이 샘플에서는 다른 런타임을 완전히 검증하지 않았습니다.

## 수행할 작업

로컬 서버를 시작하고 도구를 검색한 뒤 도구에
CSV를 요약, 필터링 및 변환하도록 요청하는 클라이언트를 실행합니다 (쉼표로 구분된 값) 텍스트. 그런 다음
클라이언트의 필터를 변경하고 결과를 예상해 봅니다. 기본적인 Python, JSON,
터미널 및 MCP 도구 호출 지식이 필요합니다. 관련 내용은
[커뮤니티 강의](../../README.md).

이 저장소의 로컬 사본, CPython `3.13.17`, 터미널
및 고정된 패키지를 설치할 네트워크 연결이 필요합니다. 계정이나 API 키는
필요하지 않습니다. 합성 데이터를 사용하세요. 개인 정보나 기밀 CSV 데이터를
예제 코드, 공개 이슈 또는 로그에 넣지 마세요.

## 설정 및 실행

저장소 루트에서 샘플 디렉터리로 이동한 다음 격리된
Python 환경을 만듭니다. 패키지 설치에는 네트워크 연결이 필요하지만 샘플 실행에는
필요하지 않습니다.

선택한 CPython을 사용하는 Windows PowerShell에서 `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

macOS 또는 Linux에서는 다음을 실행합니다.

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

계속하기 전에 버전 출력을 확인하세요. 테스트와 클라이언트는
CPython을 사용하는 Linux에서 실행되었습니다 `3.13.17`. macOS 및 Windows에서 정확한 새 가상 환경 생성 단계와
CPython `3.13.17` 의 사용은 <strong>미검증입니다</strong> . 실행해 본 적이 없기 때문입니다. CPython을 사용하는 Windows에서는
간헐적으로 도구 검색 및 `3.13.14`종료 시간 초과가 발생했습니다. 반드시 설정 오류를 뜻하는 것은 아닙니다.
런타임 전용으로 사용하려면 대신
을 설치하세요. 테스트 명령에는 `requirements.txt` 가 필요합니다
. `requirements-test.txt`.

클라이언트는 동일한 인터프리터로 `csv_server.py` 를 실행하고 실제
`server/discover`를 전송해 결과를 확인하고 수용한 다음 도구 목록을 조회하고 세 가지 작업을 모두 호출합니다.
최신 리비전을 고정하며, 레거시 초기화 핸드셰이크로 대체하지 않습니다.
실패는 성공 결과로 출력되는 대신 전파됩니다.
서버는 프로토콜 메시지만 stdout에 기록하고
SDK 진단 정보는 stderr에 기록합니다.

JSON 출력에는 `protocol: "2026-07-28"`, 다음 이름의 도구
`csv_processor`, 다음을 포함하는 요약 `rowCount: 2`, 그리고
New York의 Grace를 반환하는 필터와 변환된 레코드 두 개가 포함됩니다. `supported_versions` 는 실제
서버가 광고한 목록이지, 서버가 한 가지 리비전만 지원한다는 하드코딩된 예상이
아닙니다.

## 다른 필터 사용해 보기

1. 텍스트 편집기에서 `client.py` 를 엽니다. 다음을 찾아 `filter_value="York"` 를
   `York` 로 변경합니다 `London`. 파일을 저장합니다.
2. 샘플 디렉터리에서 같은 인터프리터를 사용해 클라이언트를 다시 실행합니다.
   `.\.venv\Scripts\python.exe client.py` PowerShell에서는
   `.venv/bin/python client.py` 를, macOS/및 Linux에서는
3. 를 사용합니다. `results.filter`에서는 `filteredRowCount` 가 `1` 이고 `data` 가
   임을 예상하세요. Grace가 New York에 있는 대신 London의 Ada가 포함됩니다. 요약과
   변환 결과에는 여전히 두 레코드가 모두 들어 있습니다.
4. 를 `London` 로 되돌리고 저장합니다. 클라이언트와 테스트를 다시 실행하여 `York` 원래 예제를 복원하고 확인합니다.
   를 수행합니다.

필터가 London과 일치한 이유는 무엇일까요? 필터 값이
필드에 대소문자를 구분하는 리터럴 부분 문자열로 포함되어 있는지 확인하기 때문입니다. `city` 필드.

## 문제 해결

- **Python 버전이 다르거나 명령을 찾을 수 없음:** CPython을 설치하고
  `3.13.17` 버전이 지정된 인터프리터가 터미널의 경로에 있는지 확인하세요.
  해당 인터프리터로 가상 환경을 다시 만드세요.
- **패키지 설치 실패:** 네트워크 연결을 확인하고 이 디렉터리에서 설치
  명령을 다시 실행하세요. 테스트 요구 사항에는 SDK도 설치됩니다.
- **`No module named mcp` 또는 `pytest`:** 가상 환경의 Python을 사용하세요
  위에 표시된 환경에 `requirements-test.txt` 을 설치하세요.
- **`server/discover` 시간 초과:** 가상 환경에서
  문서에 명시된 Python 버전과 종속 항목을 사용하는지 확인한 다음 다시 시도하세요. 클라이언트는 응답을
  10초 동안 기다립니다. 서버 시작이 느리면 이 제한을 초과할 수 있습니다.
- **CSV 헤더 또는 행 너비 관련 오류:** 비어 있지 않고 중복되지 않는 헤더를 제공하고
  각 행의 필드 수가 동일한지 확인하세요. 제한은 아래 내용을 참조하세요.
- **필터 실험 후 클라이언트 또는 테스트가 실패함:** 를 `York` 에서 원래 값으로 되돌리세요
  `client.py`. 문서화된 클라이언트 테스트는 원래 예제를 예상합니다.

## 도구 계약

모든 호출에는 `csv_data` (CSV 텍스트) 및 `operation`.

| 작업 | 추가 인수 | 구조화된 결과 |
| --- | --- | --- |
| `summary` | 없음 | 열, 개수, 처음 5개 샘플 행 |
| `filter` | `filter_column`, `filter_value` | 개수 및 일치하는 레코드 |
| `convert` | 없음 | `columns`, `rowCount`, 의 모든 행 `data` |

요약 필드는 `columns`, `columnCount`, `rowCount`이며 `sampleRows`.
필터 필드는 `originalRowCount`, `filteredRowCount`입니다 `data`.

필터링은 대소문자를 구분하는 **리터럴 부분 문자열** 일치이며 정규식이 아닙니다
. 빈 필터 값은 모든 행과 일치합니다. 다른 작업에 필터 인수를 지정하면 오류가 발생합니다. 변환은 식별자 등의 값을
문자열로 보존합니다
예를 들어 `"001"`입니다. 헤더만 있는 CSV도 유효하며
데이터 행을 반환하지 않습니다.

서버는 UTF-8 기준 최대 16,384바이트, 데이터 행 100개, 열 32개를 허용합니다.
헤더는 비어 있지 않고 고유해야 하며, 모든 레코드의 너비는 헤더와 일치해야 합니다
. 따옴표로 묶인 쉼표와 줄 바꿈은 지원됩니다. 필드가 없는 빈 레코드는
너비 불일치로 거부됩니다. 입력 누락, 지원되지 않는 작업, CSV 형식 오류 및
제한 초과는 도구 결과에 오류로 표시됩니다.

서버는 URL을 허용하지 않고, 파일을 열거나, 수식을 평가하거나,
숫자 데이터 유형을 추론하지 않습니다. 변환은 JSON 호환 레코드를 반환할 뿐
스프레드시트를 내보내지는 않습니다. 이는 애플리케이션 수준의 제한이지 전송 수준의
메시지 크기 또는 요청 빈도 제한이 아닙니다. 호스트는 여전히 수신 메시지, 동시성 및
전체 프로세스 리소스를 제한해야 합니다. 이 로컬 실습에서는
원격 HTTP 배포, 인증, 레지스트리 게시
또는 호스트 UI 통합을 다루지 않습니다.

## 테스트

`python -m pytest -q` 는 모의 전송이 아니라 실제 하위 프로세스
stdio를 통해 설치된 공식 SDK를 실행합니다. 도구 검색, 생성된 입력
스키마, 세 가지 작업 모두, 리터럴 필터링, 따옴표가 포함된 필드, 보존된
문자열 값, 빈 결과, 잘못된 입력, 정확한 제한 및 제한
위반, 문서화된 클라이언트를 다룹니다. 원시 와이어 테스트는 최신
메타데이터, 완전한 결과 봉투 및 지원되지 않는 버전의 거부를 검증하며
를 전송하지 않습니다 `initialize`.

이 Python 소스 파일에는 컴파일이나/빌드 단계가 없습니다. 설치,
가져오기, 테스트 및 종단 간 클라이언트 실행이 실행과 관련된
검증 항목입니다. 이는 패키지 배포 빌드가 아닙니다.

## 참고 자료

CSV 동작은 교육과정 코드이며 MCP에 내장된 표준 라이브러리가 아닙니다.
여기서 사용한 SDK API를 살펴보려면 다음을 참조하세요.

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, 유형에서 파생된 스키마 및 공식 패키지 이름.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  도구 등록 및 stdio 서비스 제공.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` 애플리케이션 수준 오류를 표시합니다.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  고정된 클라이언트 모드 및 유형 지정 도구 검색/목록/호출 결과.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` 및 `adopt`.

프로토콜 참고 자료:
[MCP 버전 관리 및 호환성](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## 핵심 요점

클라이언트는 로컬 도구를 검색하고 CSV 텍스트로 호출합니다. 서버는
구조화된 결과를 반환하고 문자열을 보존하며 잘못된 입력을 거부합니다.

## 다음 단계

다시 [커뮤니티 강의](../../README.md)로 돌아가거나 다음으로 이동하세요:
[초기 도입에서 얻은 교훈](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->