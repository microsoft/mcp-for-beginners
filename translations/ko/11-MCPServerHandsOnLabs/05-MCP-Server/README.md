# MCP 서버 구현

이 레슨은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython을 사용하고 **3.13.17**, **mcp 2.3.0**, 및 선택 사항인 Inspector를 대상으로 합니다. **2.18.0**.
이 [공유 소스](../../../../11-MCPServerHandsOnLabs/solution/server.py) 는 공식 SDK의
고수준 `MCPServer` 클래스를 사용합니다.
설정 시간을 제외하고 45~90분을 할애하세요. 다음을 완료하고 [실습 04](../04-Database/README.md)
를 마치고 실제 클라이언트를 실행할 수 있도록 제한된 데이터베이스 로그인을 구성하세요. 오프라인
프로토콜 테스트에는 [로컬 설정만](../solution/README.md#run-without-external-services).

## 학습 목표

- 최신 공식 SDK를 사용해 구조화된 MCP 서버를 구축합니다.
- 연결 풀링과 명시적 오류 처리를 통합합니다.
- 스키마 검사 및 쿼리 실행 도구를 만듭니다.
- RLS 컨텍스트를 단일 작업 범위로 제한합니다.
- 상태 확인과 관측 가능성을 추가합니다.
- 로컬에서 테스트하고 호환되는 VS Code 호스트에 연결합니다.

## 구성 루트 살펴보기

서버 [팩토리](../../../../11-MCPServerHandsOnLabs/solution/server.py) 는 `Repository`와
`Embedder`및 신뢰할 수 있는 `Principal`설정을 인수로 받습니다. 도구 다섯 개를 안정적인 순서로 등록합니다.
프로덕션 `main` 은 SDK 수명 주기 내에서 이러한 종속성을 구성하고,
테스트는 외부 경계를 주입하지만 실제 SDK 라우터를 사용합니다.

테스트된 소스에서 가져온 핵심 import 두 가지는 다음과 같습니다.

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` 는 요청 범위입니다. 현재 프로토콜 메타데이터와 MRTR
입력 응답을 제공합니다. 사용자/스토어 선택 사항을 향후
호출을 위해 보관하는 곳은 아니며, 프로토콜 로그 알림 도우미는
2026-07-28부터 사용 중단되었습니다. 로그는 Python의 `logging` 모듈을 통해 stderr로 출력하세요.

`dependencies` 함수는 [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) 에서 asyncpg 풀, Entra 자격 증명 및 HTTP 클라이언트를 열고 닫습니다. 시작 시 슈퍼유저 및
런타임
`BYPASSRLS` 역할을 거부합니다. 다음을 따르세요: [실습 04](../04-Database/README.md) 에서
해당 역할도 의도한 권한만 부여받은 비소유자 역할인지 확인하세요.

## 도구를 호출하기 전에 검색하기

실행할 때는 [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py)를 사용하세요. 기존 초기화 절차는 사용하지 마세요.
이 코드는 `Client(..., mode="2026-07-28")` 를 사용하며 다음을 명시적으로 전송합니다:
`client.session.send_discover("2026-07-28")` 보다 앞서 `client.call_tool`.
응답을 검증하고 `types.DiscoverResult.model_validate`해당 결과를 채택한 다음,
가 `client.session.protocol_version` 인지 확인합니다. `2026-07-28`.
SDK 2.3.0의 고정 모드에서는 합성된 검색 결과를 미리 불러옵니다. 따라서
`client.session.discover()` 만 호출하면 서버에 연결하지 않고 캐시된 결과를 반환할 수 있습니다.
요청을 명시적으로 전송하면 서버의 실제 지원 여부가 확인됩니다.

SDK는 요청별 예약 메타데이터를 구성하고 Python
snake_case 필드를 프로토콜 이름으로 직렬화합니다. 성공적인 와이어 응답에는
`resultType: "complete"`가 포함되고, MRTR 응답에는 `resultType: "input_required"`.
이 포함됩니다. 지원되지 않는 버전은 `-32022`으로 실패하며, 와이어 테스트에서 이를 확인합니다.

연결/세션 초기화 옵션을 추가하지 마세요. 스토어 및 날짜 인수는
각 요청에 속합니다. 이 앱은 로컬 실습을 위해 의도적으로 stdio를 사용합니다.
원격 Streamable HTTP에는 별도의
[인증 경계가 필요합니다.](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## 애플리케이션 실행

먼저 [설정을](../solution/README.md) 완료하고 데이터베이스를 준비하세요.
다음 명령으로 `solution`신뢰할 수 있는 환경 값을 제공하고 실행하세요:

```powershell
.\.venv\Scripts\python.exe client.py
```

서버를 자식 프로세스로 실행하고, 서버를 검색한 뒤
Seattle 보고서를 요청합니다. 날짜는 `[2026-01-01, 2027-01-01)`입니다. 합성 시드 데이터로 실행하면
보고서에는 Rain jacket 두 개의 판매 수량과 매출 `"160.00"`이 포함됩니다. 오류가 발생하면
클라이언트는 빈 결과를 "성공"으로 출력하는 대신 실패합니다.

다른 호스트에서 프로세스를 실행하려면 실행 명령을 다음과 같이 설정하세요: `server.py`
동일한 가상 환경을 사용해야 합니다. 배너나 진단
데이터를 stdout에 직접 출력하지 마세요. stdio 전송이 stdout을 관리합니다. 로그는 stderr를 사용합니다.

## 상태 및 오류 살펴보기

`health(store_id)` 스토어를 인증하고 데이터 도구와 동일한 트랜잭션 범위 경로를 사용해 데이터베이스를 확인합니다. 이 경로
는 공개된 인증 없는
관리 엔드포인트가 아닙니다. `schema(store_id)` 테이블/열 메타데이터를 반환합니다.
제한된 역할에서 볼 수 있는 정보이며, 고객 레코드의 내용은 반환하지 않습니다.

외부 서비스를 연결하기 전에 오프라인 프로토콜 테스트를 실행하세요:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

테스트는 공식 SDK 라우팅을 통해 모든 도구를 실행하고 원시
stdio 프로토콜을 독립적으로 확인합니다. 실시간 데이터베이스의 준비 상태를 인증하지는 않습니다.

## 연습

다음을 추적하세요: `sales_summary` 데코레이터, 스키마, 인수 검증, 주체
확인, 저장소 호출 및 직렬화된 결과. 다음 위치에서 `solution`다음을 실행하세요:
기존의 잘못된 요청 테스트

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

의 날짜 범위 사례를 살펴보고, 테스트에서 종속성 호출이 없음을 확인하는지 점검하세요.
도구 오류와 지원되지 않는 리비전에 대한 프로토콜 오류를 비교하세요.

이해도 확인: 잘못된 날짜 범위는 도구 오류이고, 지원되지 않는
프로토콜 버전은 프로토콜 경계에서 `-32022`.

## 배운 내용

SDK는 프로토콜 메커니즘을 제공하고, 애플리케이션 코드는 범위가 제한된
작업과 인증을 제공합니다. [이전: 데이터베이스 설계](../04-Database/README.md) |
[다음: 도구 개발](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->