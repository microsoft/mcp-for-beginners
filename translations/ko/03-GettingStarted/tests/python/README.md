# 모듈 03 Python 샘플 확인

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython **3.13.17** 및 MCP Python SDK를 사용합니다 **2.3.0**.

## 학습 내용

이 선택적 중급 참고 자료는
[테스트 및 디버깅](../../08-testing/README.md).
의 일부이며, 설정 시간은 제외하고 45~90분이 걸립니다.
Python 샘플 검사를 실행하고 실제 MCP 트래픽과
시뮬레이션된 공급자 응답을 구분합니다.

## 필수 조건

다음을 완료하고 [Python 첫 서버](../../01-first-server/solution/python/README.md)
및 [모듈 02](../../../02-Security/README.md) 인증
예제를 읽으세요. 클라이언트, 도구 및 전송 방식에 대한 복습이 필요하면 다음을 참조하세요.
[핵심 개념](../../../01-CoreConcepts/README.md). 저장소
루트에서 첫 서버 강의의 가상 환경을 활성화한 상태로 시작하세요. 다음을 실행해
`python --version` 인터프리터를 확인하세요.

## 검사 작동 방식

하나의 <em>픽스처</em> 는 테스트를 준비하고 이후 정리합니다. 이 픽스처는
로컬 컴퓨터에서 서버를 시작하고 임시 서명 키를 생성합니다. 모델
공급자는 시뮬레이션되지만 MCP 서버에 보내는 요청은 실제입니다. 클라우드
계정이나 액세스 토큰은 필요하지 않습니다.

## 테스트 모음 실행

### 1단계: 테스트 패키지 설치

활성화된 환경에서 다음을 실행하세요:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### 2단계: 두 테스트 세트 실행

pytest에 두 디렉터리를 전달해 샘플과 계산기를 모두 확인하세요:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

성공적으로 실행되면 pytest의 `passed` 개수로 끝나고 실패 항목은 없습니다. 만약
pytest에서 패키지를 가져오지 못하면 `python -m pip --version` 를 사용해
환경을 확인한 다음 1단계를 반복하세요. 테스트가 실패하면 2단계를 다시 실행할 때
`-x` 를 사용해 첫 실패 지점에서 멈추고 이름을 확인하세요.

## 샘플 루트별 검사 범위

아래 모든 경로는 `03-GettingStarted`를 기준으로 합니다. 토큰 용어와
(JWT 및 이를 검증하는 데 사용되는 공개 키에 대해서는), 다음을 참조하세요.
[간단한 인증](../../11-simple-auth/README.md).
MRTR은 [다중 왕복 요청][mrtr]을 의미합니다.
서버가 클라이언트에 추가 입력을 요청할 수 있습니다.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| 샘플 루트 | 검사 범위 |
| --- | --- |
| `01-first-server/solution/python` | 검색, 두 도구 및 템플릿 |
| `02-client/solution/python` | 자체 디렉터리 외부에서 시작한 클라이언트. stdio를 통한 선택적 코드 조회 |
| `03-llm-client/solution/python` | 시뮬레이션된 모델에 반환되는 도구 결과 |
| `05-stdio-server/solution/python` | 네 가지 도구와 잘못된 인수 |
| `06-http-streaming/solution/python` | 진행 상황, 라우팅 및 HTTP 헤더 |
| `10-advanced/code/python` | 도구 정의, 검증 및 클라이언트 |
| `11-simple-auth/code/basic/python` | 토큰 검증 및 `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | 토큰 서명. MCP 서버 없음 |
| `11-simple-auth/solution/python` | 토큰 검증 및 `Admin.Write` |
| `16-foundry-toolbox/python` | 로컬 대체 서버를 대상으로 하는 Bearer 헤더, 도구 목록 및 승인 메타데이터. Azure 없음 |
| `samples/python` | 계산기 도구, 0으로 나누기 및 클라이언트 |

일부 예제는 헬퍼를 공유합니다. 두 인증 샘플은 동일한
토큰 검사를 사용합니다.
공유 코드와
계산기를 모두 실행해 보려면 2단계에서 두 경로를 모두 실행하세요. 테스트 모음은 일부 강의의 Python 코드 조각도
컴파일하고 테스트 예제와 Toolkit 계산기를 오프라인으로 실행합니다.

## 프로토콜 및 보안 검사

검색은 서버가 지원하는 기능을 묻습니다. 클라이언트는 고정 모드에서 `mode="2026-07-28"`,
실제 `server/discover` 를
`client.session.send_discover("2026-07-28")`와 함께 전송하고 `DiscoverResult`를 검증한 다음
이를 채택합니다. 이 SDK에서 `session.discover()` 만 호출하면 고정 모드에서 설치한 합성
캐시 결과를 반환합니다. 자동 레거시 대체 처리와
합성 결과는 최신 프로토콜 지원의 증거가 아닙니다.
다른 테스트는 메시지를 직접 검사합니다. 결과 유형,
결과를 재사용할 수 있는지, 반복된 도구 목록의 순서가
동일한지, 지원되지 않는 버전에서 `-32022`.
를 반환하는지 확인합니다. 테스트는 도구, 리소스 및 리소스 템플릿을 실행합니다. 이
서버는 프롬프트를 제공하지 않습니다.

HTTP 검사에서는 버전,/메서드/이름 메타데이터가 일치하는 POST를 요구하며
레거시 초기화, 세션 헤더 또는 독립형 GET 스트림은 허용하지 않습니다.
인증 테스트는 자격 증명 누락 또는 유효하지 않은 경우와 (401)
작업 권한이 없는 자격 증명을 구분합니다 (403). 또한
서명, 만료 및 토큰 발급자와 대상도 확인합니다.
MRTR 테스트는 [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), 테스트 전용
요청 서버를 사용하며, 제거된 Sampling 예제는 사용하지 않습니다. 다음을 실행합니다.
실제 stdio 및 HTTP 호출, 승인/거부/취소, 변조, 만료,
인수 변경, 도구 간 및 호출자 간 이어가기 거부,
동일한 요청 재실행을 검사합니다. 인증된 주체 테스트는 인증 솔루션의 실제 JWT
검증기를 계속 사용합니다.

## 제한 사항

테스트 모음은 실제 모델 공급자, 로그인 또는 배포를 확인하지 않습니다.
테스트 픽스처는 메모리에 레코드를 보관하므로 다시 시작하면 데이터가 사라집니다.
봉인된 상태라도 동일한 요청을 다시 실행하면 또 다른
레코드가 생성될 수 있습니다. 프로덕션에서 변경 작업을 수행하려면 영구적이고 호출자에 결부된 멱등성과
작업별 권한 부여가 필요합니다. 이 픽스처는 배포 샘플이 아닙니다.

추가 자료: [공식 SDK 테스트](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
및 [권한 부여](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## 이해도 확인

모델 클라이언트 테스트가 통과했다면 어떤 경로를 확인한 것일까요? 시뮬레이션된 모델은
도구를 요청하고 실제 MCP 클라이언트와
서버를 통해 결과를 받을 수 있습니다. 실제 공급자 계정은 테스트하지 않습니다.

## 요약 및 다음 단계

로컬 검사를 사용하면 공급자에게 데이터를 보내지 않고 도구, 전송 방식 및 권한 부여를
실행해 볼 수 있습니다. 다음으로 돌아가
[테스트 및 디버깅](../../08-testing/README.md) 을 통해 직접 검사를 설계하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->