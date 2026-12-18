# 소매 데이터베이스 및 검색 솔루션

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

다음을 사용합니다 **CPython 3.13.17**, **mcp 2.3.0**, 및 선택 사항인 **Inspector 2.18.0**.
이는 다음의 모든 실습에서 함께 실행할 앱입니다
[모듈 11의 실습 13개 전체](../README.md). 먼저
[소개](../00-Introduction/README.md)를 살펴본 다음, 이 가이드에 따라 설정하세요.
실습은 설정, 다운로드, 프로비저닝 시간을 제외하고 각각 45~90분이 걸립니다.

## 만들게 될 것

앱은 읽기 전용 상태 확인, 스키마, 판매 요약, 의미 기반/하이브리드 검색,
및 추천 도구를 제공합니다. 서버는 공식 `MCPServer` 라우터를 사용합니다.
클라이언트는 명시적으로 탐색한 뒤 `mode="2026-07-28"`를 사용합니다. 매장 선택이 없으면
여러 차례 왕복하는 요청 (MRTR)을 사용합니다. 서버가 입력을 요청하고 클라이언트가
응답을 받아 다시 시도합니다. 테스트는 실제 stdio 와이어에서 완료된 결과와 입력이 필요한 결과를 검사합니다
.

프로덕션에서는 PostgreSQL/pgvector와 Microsoft Foundry의 Azure OpenAI를 사용합니다.
테스트에서는 생성자 주입을 통해 이러한 외부 경계만 대체합니다.
프로덕션용 모의 전환 기능, 가짜 벡터 대체 기능, 임의 SQL 도구
또는 인증되지 않은 HTTP 리스너는 없습니다.

## 외부 서비스 없이 실행하기

PowerShell에서 저장소 루트 디렉터리로 이동합니다:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Python에서 다음 버전이 보고되는지 확인합니다 `3.13.17`. macOS에서는/Linux에서는
`.venv/bin/python` 및 해당 셸 구문으로 바꾸세요.

테스트 요구 사항에는 런타임 요구 사항이 포함됩니다. 모든 직접 런타임
버전은 다음 파일에 고정되어 있습니다 [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). 테스트 요구 사항은
SQL 구문 검사를 위한 PostgreSQL 파서도 설치합니다. 클라우드 로그인,
데이터베이스, Docker 데몬, 유료 서비스 또는 데스크톱 호스트는 필요하지 않습니다.

항목이 없으면 `TEST_DATABASE_URL` 라이브 데이터베이스 검사를 명시적으로 한 건 건너뜁니다. 성공적인
오프라인 실행에서는 실패한 테스트가 없어야 합니다. 건너뛴 테스트는 RLS를 검증하지 않습니다.
오프라인 가짜 구현은 테스트 전용 코드이며 `tests/fakes.py` 및
`tests/stdio_server.py`에 있습니다. 이를 프로덕션 서버로 실행하지 마세요.

## 실제 앱 구성하기

다음을 검토하세요 [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). 필요하다면 로컬에 복사하되,
Python은 이를 자동으로 로드하지 않는다는 점에 유의하세요 `.env` . 셸이나 호스트를 통해 값을 제공하세요
. 값이 입력된 연결 문자열이나 토큰을 커밋하지 마세요.

| 설정 | 의미 |
| --- | --- |
| `DATABASE_URL` | 제한된 권한의 비동기 asyncpg PostgreSQL DSN이며, 프로비저닝용/슈퍼유저 로그인은 사용할 수 없습니다 |
| `ALLOWED_STORES` | 신뢰할 수 있는 로컬 운영자가 선택하는 쉼표로 구분된 매장 ID(예: `seattle` |
| `AZURE_OPENAI_ENDPOINT` | 검색을 시작하기 전까지는 선택 사항/수집: 프로젝트 경로가 없는 HTTPS 리소스 엔드포인트 |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | 실제 호환 임베딩 배포의 이름 |
| `EMBEDDING_DIMENSIONS` | `1536`, 스키마 및 어댑터와 일치해야 함 |
| `INGEST_DATABASE_URL` | 운영자 전용 수집 DSN이며, MCP 호스트에 제공하지 않음 |
| `TEST_DATABASE_URL` | 제한된 런타임 로그인을 사용하는 선택적 시드 테스트용 일회성 데이터베이스 |

이는 **로컬 stdio 신뢰 경계**. 입니다. 다음을 수락하지 마세요 `ALLOWED_STORES` 를
도구 호출자, 클라이언트 메타데이터 또는 검증되지 않은 HTTP 헤더에서 받지 마세요. 원격/다중 사용자
서비스를 제공하려면 리스너를 노출하기 전에 [추가 인증 설계](../02-Security/README.md)
를 완료하세요.

## PostgreSQL 프로비저닝하기

pgvector를 사용할 수 있고 적절한
비밀번호/TLS/네트워크 설정이 적용된 새 전용 일회성 데이터베이스를 사용하세요. 프로비저닝 운영자로서
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) 을 한 번 적용한 다음 [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
을 적용하세요. 역할 [및 비밀번호 설정은](../04-Database/README.md) 데이터베이스 실습/을 따르세요.

스키마는 SELECT 전용 `mcp_reader` 역할을 만들고 모든 테넌트 테이블에 RLS를 강제 적용합니다
. 앱에는 이 역할을 상속하는 별도의 비소유자 로그인을 제공하세요. 앱에 슈퍼유저 권한,
권한을 부여하지 말고 `BYPASSRLS`, 쓰기 권한이나 임의의 스키마 생성 권한도 부여하지 마세요.
시작 시 명백한 우회 역할은 거부하지만, 데이터베이스 권한 부여와/소유권은 여전히
운영자의 검토와 실제 환경에서의 검증이 필요합니다.

시드 데이터는 합성 데이터이며 합계가 알려져 있습니다. 시애틀의 우비 매출은 두 단위 기준
`"160.00"` 이고, 레드먼드의 원예용 장갑 매출은 `"36.00"` 세 단위 기준입니다.
시드 스크립트는 임베딩을 만들어 넣지 않습니다.

## 실제 종속 항목을 사용해 실행하기

및 `DATABASE_URL` 를 제공한 상태에서 다음을 실행합니다: `ALLOWED_STORES=seattle` 다음을 실행합니다:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

마스킹된 프롬프트에 전체 런타임 DSN을 입력합니다(예:
`postgresql://zava_app:<password>@<host>:5432/zava_lab` ). 실제
비밀번호와 호스트를 사용하세요. PostgreSQL 연결 URI에서 요구하는 경우 비밀번호의 예약 문자를 퍼센트 인코딩하세요. 자격 증명을 추적 대상
파일이나 이슈에 붙여 넣지 마세요.
결과로 설정된 환경 변수는 이 프로세스와 자식 프로세스에서 읽을 수 있습니다
. 신뢰할 수 있는 터미널을 사용하고 작업이 끝나면
환경 변수를 지우세요.
`Remove-Item Env:DATABASE_URL`.

클라이언트는 이 환경의 Python을 사용해 실행합니다 `server.py`를 명시적으로
탐색한 다음 시애틀 판매 보고서를 요청합니다. 서버 자체의 호스트 명령은
이며 `python server.py` 이 가상 환경을 사용합니다.
MCP stdio 입력을 기다립니다. 브라우저 URL이 아닙니다.

검색과 수집에만 Foundry 구성이 필요합니다. 별도의 공급자
[액세스 권한을 부여하고](../07-Semantic-Search/README.md) 검색 실습
에서 실제 벡터를 생성할 권한을 부여하고 `python ingest.py`를 사용해 결과를 비교하세요
의미 기반/하이브리드/추천 결과를 확인하세요. 모델을 변경하면 벡터 공간을 혼합하지 않도록 호환되는 방식으로
다시 수집해야 합니다.

## 실제 PostgreSQL 격리 확인하기

다음을 설정합니다 `TEST_DATABASE_URL` 를, 시드가 이미 적용된
전용 데이터베이스의 제한된 런타임 로그인으로 설정합니다. 그런 다음 다음 위치에서 실행합니다 `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

먼저 다음을 설정합니다 `DATABASE_URL` 위의 마스킹된 프롬프트를 사용하세요. 라이브 테스트를 실행하려면
시드가 적용된 두 매장 모두에 액세스할 권한이 필요하므로, 프로비저닝 로그인이 아니라 04번 실습의 제한된 데이터베이스 로그인을 사용하세요
. 라이브 실습을 마친 뒤 두 환경 변수를 모두 지우세요.
라이브 실습을 마친 뒤 두 환경 변수를 모두 지우세요.

이 테스트는 프로비저닝하지 않으며/데이터베이스를 삭제하거나, 역할을 만들거나, 무엇이든 배포하지 않습니다.
컨텍스트가 없을 때의 실제 RLS 거부, 재사용된 연결에서의 두 매장 처리,
동시 작업, 롤백 정리 및 쓰기 거부를 확인합니다. DSN이 없으면
pytest가 이 검사를 건너뜁니다. 모의 구현으로는 실제 RLS 동작을 입증할 수 없습니다.

## 배운 내용

일관된 앱 하나로 불완전한 코드 조각을 복제하지 않고도 프로토콜 라우팅, 안전한 데이터베이스 액세스, 검색
및 운영 경계를 학습할 수 있습니다.
다음으로 돌아가거나 [강의 지도를 확인하세요](../README.md) 또는
[소개를 시작하세요](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->