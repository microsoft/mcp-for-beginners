# 검증 근거

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

검증 날짜: **2026-12-03 UTC**. 환경: Windows x64, 격리됨
**CPython 3.13.17** 가상 환경, 공식 **mcp 2.3.0**.

## 검증 재현

에서 `11-MCPServerHandsOnLabs/solution`, 다음을 사용합니다:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

가상 환경은 선택한 CPython 3.13.17
인터프리터를 사용해 만들었습니다. 일반 pip와 인증서
검증을 통해 종속 항목을 성공적으로 설치했습니다. uv의 패키지 다운로드 TLS 핸드셰이크가 실패한 뒤
전역 패키지나 TLS 우회 플래그는 사용하지 않았습니다.

## 확인된 근거

| 검사 항목 | 결과 및 범위 |
| --- | --- |
| 종속 항목 복원 | 고정된 requirements를 사용한 새 격리 환경에서 통과 |
| 기본 pytest 테스트 모음 | 통과: **39개 통과, 1개 건너뜀**, 경고를 오류로 처리 (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); SDK 사용 중단 경고가 더 이상 없음 |
| 종속 항목 일관성 | 통과: `python -m pip check` 깨진 요구 사항이 없다고 보고함 |
| Python 컴파일 | 통과: 런타임 소스와 테스트 컴파일 |
| Markdown 린트 | 통과: markdownlint-cli2 0.24.2, Markdown 파일 17개, 문제 0개; 긴 표의/코드 줄은 모듈의 범위 지정 구성에 따라 검사에서 제외 |
| PowerShell 예제 | 통과: 모든 PowerShell 코드 블록을 기본 PowerShell 파서로 파싱함; 파싱된다는 이유만으로 외부 명령을 실행하지 않음 |
| 공식 SDK 도구 라우팅 | 다섯 도구 모두, 두 검색 모드, 검증, 거부된 저장소, 취소 및 종속 항목 오류 사례에서 통과; 명시적 와이어 탐색으로/서버 응답을 채택하고 선택한 버전을 검증함 |
| Stdio JSON-RPC | 통과: 탐색, 필수 결과 유형, 지원되지 않는 버전 오류 `-32022`, 리소스 없음 오류 `-32602`, MRTR, stderr의 운영자 로그, 그리고 `logLevel` 가 제공된 경우에도 프로토콜 로그 알림이 없음 |
| 데이터베이스 경계 | 삽입된 풀을 사용해 통과: 트랜잭션별 테넌트 컨텍스트, 바인딩된 SQL 값, 롤백/오류 및 취소 시 리소스 해제 |
| 공급자 경계 | 실제 HTTP 클라이언트와 삽입된 전송을 사용해 통과: 배포, 범위, 요청 본문, 벡터 검증 및 민감 정보가 제거된 오류 |
| 문서 예제 | Python 소스 발췌 및 SQL/구성 구문/형태 검사는 기본 pytest 테스트 모음에서 실행됨; 외부 서비스 실행은 아님 |
| Inspector 2.17.0 | 통과: 최신 `tools/list` 및 `tools/call` 테스트 전용 외부 종속 항목을 사용하는 실제 stdio 앱 라우터를 대상으로 다섯 도구 모두 검증/테스트 전용 외부 종속 항목을 사용하는 실제 stdio 앱 라우터 |

Inspector는 다음 위치의 공식 2.17.0 릴리스 소스에서 빌드했습니다
`2069a1a4d8c777360621f4c90c04017012bd5fae`, Node.js 사용 **26.14.0**.
이는 **소스 빌드 상호 운용성 근거이며**, 게시된
npm 아티팩트를 설치했다는 주장은 아닙니다. CLI 호출은 앱의 Python
인터프리터와
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, 그리고
`--connect-timeout 15000`를 사용했습니다. 그런 다음 각 도구를 `--method tools/call`,
해당 `--tool-name`와 명시적인 `--tool-args-json`.

SDK는 로그 알림 도우미를 사용 중단 예정으로 표시합니다 (SEP-2577).
애플리케이션은 더 이상 이를 호출하지 않습니다. 보고서 도구는 정제된 행 개수를
Python의 `logging` 모듈을 통해 stderr에 기록합니다. 이 변경 전에는 테스트 모음에서 도우미 호출로 인해
메시지 네 개가 출력됐지만, `MCPDeprecationWarning` 를 사용하면
경고를 오류로 처리해도 이제 테스트가 깔끔하게 통과합니다. stdio 와이어 테스트는
가 제공된 요청에도 `notifications/message` 가 전송되지 않으며
`io.modelcontextprotocol/logLevel`, stderr 줄이 나타나고
지속적인 로그 수준 변경이 없음을 확인합니다.

### 2026-12-04 로깅 변경 재검증

테스트 모음을 2026-12-04 UTC에 CPython 3.13.17과 고정된
`mcp 2.3.0`. `httpx2` 로 다시 실행했으며, 해결된 버전은 **2.16.2** 고정된 버전이 아니라
**2.17.0**: 접근 가능한 패키지 인덱스는 2.16.2까지만 제공했고 PyPI 파일
호스트는 해당 머신에서 TLS 핸드셰이크에 실패했습니다. `mcp 2.3.0` 에는
`httpx2>=2.10.0`만 필요하지만, 정확한 **2.17.0 고정 버전은 여기서 검증되지 않음** 은 사용하지 않았습니다.
TLS 우회 플래그나 전역 설치는 사용하지 않았습니다. Inspector는 <strong>다시</strong> 실행하지 않았습니다.
이 로깅 변경에 대해서는 위 Inspector 근거가 변경 전의 결과입니다.

## 고정 모드 탐색 회귀 테스트

SDK 2.3.0은 다음에 대한 합성 탐색 결과를 미리 불러옵니다 `Client(mode="2026-07-28")`;
`session.discover()` 요청을 전송하지 않고 해당 결과를 반환할 수 있습니다. 예제와
프로토콜 테스트는 이제 `send_discover("2026-07-28")`를 호출하고 원시 응답을 검증한 뒤
를 `DiscoverResult`채택하고 확인합니다. `session.protocol_version`.

새 샘플 진입점 회귀 테스트는 원래 클라이언트에서 실패했습니다:
탐색 요청이 전송되지 않은 것을 확인했습니다. 수정된 클라이언트에서는
실제 SDK 라우팅을 통해 통과합니다. 집중 프로토콜, stdio 및 문서 검사 결과는
**24개 통과** (당시에는 이후 제거된 SDK 로그 도우미 경고 네 개가 있었습니다):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

전체 테스트 모음은 위 결과로 다시 실행했습니다. 이전 Inspector 근거는
독립적으로 유지됩니다. 이 Python 클라이언트 수정에 대해서는 Inspector를 다시 실행하지 않았습니다.

## 명시적으로 검증되지 않은 항목

- **실제 PostgreSQL/pgvector/RLS:** 구성된 시드 테스트 데이터베이스가 없습니다.
  `test_live_database.py` 명시적으로 건너뜁니다 `TEST_DATABASE_URL`.
  모의 객체와 SQL 파서는 RLS 검증 근거로 인정하지 않습니다.
- **Foundry:** 실제 엔드포인트, 배포 또는 Azure 자격 증명이 없습니다. 실제 데이터 수집,
  공급자 권한 부여, 유사도 품질, 지연 시간 및 할당량 동작은 검증되지 않았습니다.
- **VS Code:** 데스크톱 상호 작용이나 정확한 호스트 빌드 상호 운용성 테스트가 없습니다.
- **컨테이너:** Docker 빌드 실행/또는 기본 이미지/플랫폼 검증이 없습니다.
- **클라우드:** Azure 배포, HTTP 인증 서버/게이트웨이 테스트가 없습니다.
  PostgreSQL HA/장애 조치, Application Insights 수신 또는 클라우드 비용 측정이 없습니다.
- **부하/백업:** 프로덕션 규모 벤치마크나 실제 백업/복원 테스트가 없습니다.

이는 명확한 사전 조건이 있는 외부 승인 테스트이지
실행 가능한 MCP 앱을 이전 프로토콜에 계속 머물게 할 이유가 아닙니다.
[강의/소스 맵은](../README.md) 구현과 안내된
운영자 작업을 구분합니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->