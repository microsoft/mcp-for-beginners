# 소매 데이터베이스 및 검색 솔루션

이 레슨은 다음을 대상으로 합니다 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

다음을 사용합니다 **CPython 3.13.17**, **mcp 2.3.0**, 및 선택 사항인 **Inspector 2.18.0**.
이 앱은 다음을 위한 공통 실행 앱입니다
[모듈 11의 13개 실습 모두](../README.md). 먼저
[소개](../00-Introduction/README.md)를 살펴본 다음, 이 가이드를 따라 설정하세요.
설정, 다운로드 및 프로비저닝 시간을 제외하면 각 실습에는 45~90분이 걸립니다.

## 만들게 될 것

앱은 읽기 전용 상태 확인, 스키마, 판매 요약, 시맨틱/하이브리드 검색,
및 추천 도구를 제공합니다. 서버는 공식 `MCPServer` 라우터를 사용합니다.
클라이언트는 명시적으로 검색하고 `mode="2026-07-28"`를 사용합니다. 저장소 선택이 없으면
여러 차례 왕복하는 요청을 사용합니다 (MRTR): 서버가 입력을 요청하고 클라이언트가
응답과 함께 다시 시도합니다. 테스트는 실제 stdio 연결에서 완료 결과와 입력이 필요한 결과를 확인합니다.
.

프로덕션에서는 PostgreSQL/pgvector와 Microsoft Foundry의 Azure OpenAI를 사용합니다.
테스트에서는 생성자 주입을 통해 이러한 외부 경계만 대체합니다.
프로덕션용 모의 전환 옵션, 가짜 벡터 대체 기능, 임의 SQL 도구,
또는 인증되지 않은 HTTP 리스너는 없습니다.

## 외부 서비스 없이 실행하기

PowerShell에서 저장소 루트 디렉터리로 이동한 후 실행합니다:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Python에서 다음 버전이 표시되는지 확인합니다 `3.13.17`. macOS에서는/Linux에서는
`.venv/bin/python` 와 해당 셸에 맞는 구문을 사용하세요.

테스트 요구 사항에는 런타임 요구 사항도 포함되어 있습니다. 모든 직접 런타임
버전은 다음 파일에 고정되어 있습니다 [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt)에 있습니다. 테스트 요구 사항은
SQL 구문 검사를 위한 PostgreSQL 파서도 설치합니다. 클라우드 로그인,
데이터베이스, Docker 데몬, 유료 서비스 또는 데스크톱 호스트는 필요하지 않습니다.

이 없는 경우 `TEST_DATABASE_URL` 명시적인 라이브 데이터베이스 건너뛰기 1건이 발생합니다. 오프라인 실행이
성공하면 실패한 테스트는 없습니다. 다만 건너뛴 테스트로는 RLS를 확인할 수 없습니다.
오프라인 가짜 구현은 다음 파일에 있는 테스트 전용 코드입니다 `tests/fakes.py` 및
`tests/stdio_server.py`입니다. 이를 프로덕션 서버로 실행하지 마세요.

## 실제 앱 구성하기

다음 파일을 확인하세요 [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). 필요하다면 로컬에 복사해도 되지만,
Python은 이 파일을 자동으로 불러오지 않는다는 점에 유의하세요 `.env` . 셸
또는 호스트를 통해 값을 제공하세요. 값이 입력된 연결 문자열이나 토큰을 절대 커밋하지 마세요.

| 설정 | 의미 |
| --- | --- |
| `DATABASE_URL` | 제한된 암호 보호 asyncpg PostgreSQL DSN이며, 프로비저닝/수퍼유저 로그인이 아님 |
| `ALLOWED_STORES` | 신뢰할 수 있는 로컬 운영자가 선택한 쉼표로 구분된 저장소 ID(예: `seattle` |
| `AZURE_OPENAI_ENDPOINT` | 검색 전까지는 선택 사항/수집: 프로젝트 경로가 없는 HTTPS 리소스 엔드포인트 |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | 실제로 호환되는 임베딩 배포의 이름 |
| `EMBEDDING_DIMENSIONS` | `1536`, 스키마 및 어댑터와 일치해야 함 |
| `INGEST_DATABASE_URL` | 운영자 전용 수집 DSN. MCP 호스트에 제공하지 않음 |
| `TEST_DATABASE_URL` | 제한된 런타임 로그인을 사용하는 선택적 시드 데이터 포함 임시 데이터베이스 |

이는 **로컬 stdio 신뢰 경계입니다**. 다음 항목을 수락하지 마세요 `ALLOWED_STORES` 에서
도구 호출자, 클라이언트 메타데이터 또는 검증되지 않은 HTTP 헤더에서 전달되는 값을 사용하지 마세요. 원격/다중 사용자
환경에서 서비스하려면 [추가 권한 부여 설계를](../02-Security/README.md)
완료한 후 리스너를 외부에 공개하세요.

## PostgreSQL 프로비저닝

pgvector를 사용할 수 있고 적절한 설정이 적용된 새 전용 임시 데이터베이스를
암호/TLS/네트워크 설정으로 준비하세요. 프로비저닝 운영자로서 다음을 적용합니다
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) 한 번 실행한 다음 [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
역할 설정은 [데이터베이스 실습](../04-Database/README.md) 의 역할/암호 설정 단계를 따르세요.

스키마는 SELECT 전용 `mcp_reader` 역할을 만들고 모든 테넌트 테이블에 RLS를 강제합니다. 앱에는 이 역할을 상속하는 별도의 비소유자 로그인을 부여하세요. 절대
에게 수퍼유저 권한,
권한, 쓰기 `BYPASSRLS`권한 또는 임의 스키마 생성 권한을 부여하지 마세요.
시작 시 명백한 우회 역할은 거부하지만, 데이터베이스 권한/과 소유권은 여전히
운영자가 검토하고 실제 환경에서 확인해야 합니다.

시드 데이터는 합성 데이터이며 총액이 알려져 있습니다. 시애틀 레인 재킷 매출은 두 단위 기준
`"160.00"` 이고, 레드먼드 원예용 장갑 매출은 세 단위 기준 `"36.00"` 입니다.
시드 스크립트에서는 임베딩을 만들어 내지 않습니다.

## 실제 종속 항목을 사용해 실행하기

및 `DATABASE_URL` 를 제공한 상태에서 다음을 실행합니다: `ALLOWED_STORES=seattle` 실행합니다:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

마스킹된 프롬프트에 전체 런타임 DSN을 입력합니다. 예를 들면
`postgresql://zava_app:<password>@<host>:5432/zava_lab` 실제
암호와 호스트를 사용하세요. PostgreSQL 연결 URI에 필요한 경우 암호의 예약 문자를 퍼센트 인코딩하세요. 자격 증명을 추적 대상 파일이나 이슈에
붙여 넣지 마세요.
결과로 설정된 환경 변수는 이 프로세스와 하위 프로세스에서 읽을 수 있습니다.
신뢰할 수 있는 터미널을 사용하고 작업을 마친 뒤
환경 변수를 지우세요.
`Remove-Item Env:DATABASE_URL`.

클라이언트는 이 환경의 Python을 사용해 `server.py`를 실행하고 명시적으로
검색한 다음 시애틀 판매 보고서를 요청합니다. 서버 자체의 호스트 명령은
입니다 `python server.py` . 이 가상 환경을 사용하세요.
MCP stdio 입력을 기다리는 프로세스이며 브라우저 URL이 아닙니다.

검색 및 수집에만 Foundry 구성이 필요합니다. 별도의 공급자
[ID에 권한을 부여하고](../07-Semantic-Search/README.md) 실제 벡터를 생성한 다음
를 사용해 `python ingest.py`비교하려면 검색 실습을
시맨틱/하이브리드/추천 결과와 함께 확인하세요. 모델을 변경하면 벡터 공간을 혼합하지 않도록 호환되는 방식으로
다시 수집해야 합니다.

## 실제 PostgreSQL 격리 확인하기

다음을 설정하세요 `TEST_DATABASE_URL` 이미 시드 데이터가 들어 있는 전용
데이터베이스의 제한된 런타임 로그인으로 설정하세요. 그런 다음 다음을 실행합니다 `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

먼저 위의 마스킹된 프롬프트를 사용해 `DATABASE_URL` 를 설정하세요. 라이브 테스트에는
시드가 포함된 두 저장소 모두에 접근할 권한이 필요하므로 프로비저닝 로그인이 아닌 실습 04의 제한된 데이터베이스 로그인을 사용하세요.
라이브 실습을 마치면 두 환경 변수를 모두 지우세요.
완료한 후 환경 변수를 지우세요.

테스트에서는 데이터베이스를 프로비저닝하거나/삭제하지 않으며, 역할을 생성하거나 어떤 것도 배포하지 않습니다.
컨텍스트가 없을 때의 실제 RLS 거부, 재사용된 연결에서의 두 저장소 접근, 동시 작업, 롤백 정리 및 쓰기 거부를 확인합니다. DSN이 없으면
pytest가 이러한 검사를 건너뜁니다. 모의 객체로는 실제 RLS 동작을 입증할 수 없습니다.
입니다.

## 배운 내용

하나의 일관된 앱으로 불완전한 예제를 중복 작성하지 않고도 프로토콜 라우팅, 안전한 데이터베이스 접근, 검색 및 운영 경계를 학습할 수 있습니다.
로 돌아가려면
레슨 맵 [을 선택하거나](../README.md) 소개
[를 시작하세요.](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->