# 검증 근거

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

검증 날짜: **2026-12-03 UTC**. 환경: Windows x64, 격리된
**CPython 3.13.17** 가상 환경, 공식 **mcp 2.3.0**.

## 검사 재현

다음에서 `11-MCPServerHandsOnLabs/solution`, 다음을 실행합니다:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

가상 환경은 선택한 CPython 3.13.17 인터프리터를 사용해 생성했습니다.
종속 항목은 일반 pip를 사용해 성공적으로 설치했으며,
uv의 패키지 다운로드 TLS 핸드셰이크가 실패한 뒤 인증서 검증을 사용했습니다.
전역 패키지나 TLS 우회 플래그는 사용하지 않았습니다.

## 확인된 증거

| 검사 | 결과 및 범위 |
| --- | --- |
| 종속 항목 복원 | 고정된 요구 사항을 사용해 새 격리 환경에서 PASS |
| 기본 pytest 테스트 모음 | PASS: **39개 통과, 1개 건너뜀**, 경고를 오류로 처리 (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); SDK 지원 중단 경고는 더 이상 없습니다 |
| 종속 항목 일관성 | PASS: `python -m pip check` 손상된 요구 사항이 없다고 보고합니다 |
| Python 컴파일 | PASS: 런타임 소스와 테스트가 컴파일됩니다 |
| Markdown 린트 | PASS: markdownlint-cli2 0.24.2, Markdown 파일 17개, 문제 0개; 긴 표/코드 줄은 모듈의 범위 지정 구성에 따라 예외 처리됩니다 |
| PowerShell 예제 | PASS: 모든 PowerShell 코드 펜스를 기본 PowerShell 파서로 구문 분석했습니다. 구문 분석된다는 이유만으로 외부 명령을 실행하지는 않았습니다 |
| 공식 SDK 도구 라우팅 | 다섯 가지 도구 모두, 두 검색 모드, 검증, 거부된 저장소, 취소 및 종속 항목 오류 사례에서 PASS; 명시적 와이어 검색은/서버 응답을 채택하고 선택된 버전을 검증합니다 |
| Stdio JSON-RPC | PASS: 검색, 필수 결과 유형, 지원되지 않는 버전 오류 `-32022`, 리소스 누락 오류 `-32602`, MRTR, stderr에 기록되는 운영자 로그, 그리고 `logLevel` 가 제공되더라도 프로토콜 로그 알림이 없습니다 |
| 데이터베이스 경계 | 주입된 풀로 PASS: 트랜잭션 범위의 테넌트 컨텍스트, 바인딩된 SQL 값, 롤백/오류 및 취소 시 연결 해제 |
| 공급자 경계 | 실제 HTTP 클라이언트와 주입된 전송으로 PASS: 배포, 범위, 요청 본문, 벡터 검증 및 민감 정보가 제거된 실패 응답 |
| 문서 예제 | Python 소스 발췌 및 SQL/구성 구문/형식 검사는 기본 pytest 테스트 모음에서 실행됩니다. 이는 외부 서비스를 실행한 결과가 아닙니다 |
| Inspector 2.17.0 | PASS: 최신 `tools/list` 및 `tools/call` 테스트 전용 외부 종속 항목을 사용한 실제 stdio 앱 라우터에서 다섯 가지 도구 모두 확인/테스트 전용 외부 종속 항목을 사용한 실제 stdio 앱 라우터 |

Inspector는 공식 2.17.0 릴리스 소스에서 빌드했습니다
`2069a1a4d8c777360621f4c90c04017012bd5fae`, Node.js를 사용해 **26.14.0**.
이는 **소스 빌드 상호 운용성 증거이지**, 다음에 대한 주장이 아닙니다:
게시된 npm 아티팩트가 설치되었습니다. CLI 호출은 앱의 Python 인터프리터와
및
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, 그리고
`--connect-timeout 15000`를 사용했습니다. 그런 다음 각 도구를 호출해 `--method tools/call`,
그 도구의 `--tool-name`와 명시적 `--tool-args-json`.

SDK는 로그 알림 헬퍼를 더 이상 사용하지 않도록 표시합니다 (SEP-2577).
애플리케이션은 더 이상 이를 호출하지 않습니다. report 도구는 정제된 행 수를 기록합니다
Python의 `logging` 모듈을 통해 stderr에 기록합니다. 이 변경 전에는 테스트 모음에서 헬퍼 호출로 인해
네 개의 `MCPDeprecationWarning` 메시지가 출력됐습니다. 이제
경고를 오류로 처리해도 깔끔하게 통과합니다. stdio 와이어 테스트는 요청에
가 제공되더라도 `notifications/message` 가 전송되지 않고
`io.modelcontextprotocol/logLevel`, stderr 줄이 출력되며,
영구적인 로그 수준 변경이 없음을 검증합니다.

### 2026-12-04 로깅 변경 재검증

테스트 모음은 2026-12-04 UTC에 CPython 3.13.17과 고정된 종속 항목을 사용해 다시 실행했습니다
`mcp 2.3.0`. `httpx2` 은 다음으로 확인되었습니다: **2.16.2** 고정된
**2.17.0**: 도달 가능한 패키지 인덱스는 2.16.2에서 멈췄고 PyPI 파일
호스트와의 TLS 핸드셰이크는 해당 컴퓨터에서 실패했습니다. `mcp 2.3.0` 에는
`httpx2>=2.10.0`만 필요하지만 정확한 **2.17.0 고정 버전은 여기서 검증되지 않았습니다** 여기서는 사용하지 않았습니다.
Inspector는 <strong>재실행되지</strong> 이 로깅 변경에 대해
않았으며, 위의 Inspector 증거는 이 변경보다 앞선 것입니다.

## 고정 모드 검색 회귀

SDK 2.3.0은 다음에 대한 합성 검색 결과를 미리 불러옵니다: `Client(mode="2026-07-28")`;
`session.discover()` 요청을 보내지 않고 반환할 수 있습니다. 샘플과
프로토콜 테스트는 이제 다음을 호출합니다: `send_discover("2026-07-28")`, 원시 응답을 검증하고
이를 `DiscoverResult`로 채택한 뒤 확인합니다: `session.protocol_version`.

새 샘플 진입점 회귀 테스트는 기존 클라이언트에서 실패했습니다:
검색 요청이 전혀 발생하지 않았음을 확인했습니다. 수정된 클라이언트를 사용하면
실제 SDK 라우팅을 통해 통과합니다. 집중 프로토콜, stdio 및 문서 검사는 다음 결과를 반환했습니다:
**24개 통과** (당시에는 제거된 SDK 로그 헬퍼 경고가 네 개 있었습니다):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

전체 테스트 모음은 위 결과로 다시 실행했습니다. 이전 Inspector 증거는
독립적이며, 이 Python 클라이언트 수정에 대해 Inspector를 다시 실행하지 않았습니다.

## 명시적으로 검증되지 않은 사항

- **실제 PostgreSQL/pgvector/RLS:** 구성된 시드 데이터가 있는 테스트 데이터베이스가 없습니다.
  `test_live_database.py` 명시적으로 건너뜁니다 `TEST_DATABASE_URL`.
  모의 객체와 SQL 파서는 RLS 검증의 증거로 간주하지 않습니다.
- **Foundry:** 실제 엔드포인트, 배포 또는 Azure 자격 증명이 없습니다. 실제 데이터 수집,
  공급자 권한 부여, 유사도 품질, 지연 시간 및 할당량 동작은 검증되지 않았습니다.
- **VS Code:** 데스크톱 상호작용이나 정확한 호스트 빌드 상호 운용성 테스트가 없습니다.
- **컨테이너:** Docker 빌드가 없습니다/실행 또는 기본 이미지/플랫폼 검증이 없습니다.
- **클라우드:** Azure 배포나 HTTP 권한 부여 서버/게이트웨이 테스트가 없습니다.
  PostgreSQL HA/장애 조치, Application Insights 수신 확인 또는 클라우드 비용 측정이 없습니다.
- **부하/백업:** 프로덕션 규모 벤치마크나 실제 백업/복원 테스트가 없습니다.

이는 명확한 전제 조건이 필요한 외부 승인 테스트이지,
실행 가능한 MCP 앱을 이전 프로토콜에 계속 머물게 할 이유가 아닙니다.
[강의/소스 맵](../README.md) 구현과 안내에 따른
운영자 작업을 구분합니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->