# 실습 3: 날씨 서버 빌드 및 디버그

MCP SDK로 타입이 지정된 날씨 도구, 리소스, 프롬프트 게시 **2.3.0**,
그런 다음 stdio 및 Streamable HTTP를 통해 동작을 검사합니다.
이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**수준:** 중급. **시간:** 설정 및 다운로드를 제외하고 45~90분,
클라우드 프로비저닝 시간은 포함하지 않습니다.

## 학습 목표

- 입력 제약 조건과 구조화된 도구 출력을 선언합니다.
- 도구 실행 오류와 JSON-RPC 프로토콜 오류를 구분합니다.
- 도구와 함께 리소스 및 프롬프트를 노출합니다.
- 레거시 핸드셰이크 없이 현재 프로토콜 서버를 디버그합니다.
- 생성된 Toolkit 파일이 있다고 가정하지 않고 호환되는 데스크톱 호스트에 연결합니다.

## 필수 조건

완료하세요: [실습 2](../lab2/README.md). CPython **3.13.17**, 선택 사항인
debugpy **1.8.22**, 및 선택 사항인 Inspector **2.18.0** Node.js와 함께 **26.14.0 LTS**.
모든 설치 및/실행 명령은 [날씨 샘플 README](code/weather_mcp/README.md).

## 에 있습니다.

MCP <strong>도구</strong> 는 작업을 수행하고, <strong>리소스</strong> 는 다음으로 식별되는 데이터를 제공합니다:
URI, 그리고 <strong>프롬프트</strong> 는 재사용 가능한 메시지 템플릿입니다. 스키마는 클라이언트가 도구를 호출하기 전에 검사할 수 있는
필드와 제약 조건을 설명합니다.

다음을 여세요: [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` 는 SDK 2.x의 고수준 서버 클래스이며, 1.x의
`FastMCP` 이름을 대체합니다. 이 `get_weather` 함수는 길이 제한이 있고 비어 있지 않은
위치를 받아 Pydantic `Weather` 모델을 반환합니다. SDK는 입력 및
출력 스키마를 모두 생성하고 다음을 제공합니다: `structuredContent`.

이 도구는 무작위 예보 대신 교육용으로 결정론적인 데이터를 반환합니다.
해당 `source` 필드에는 결과가 실시간 날씨가 아니라고 표시됩니다. 비어 있거나 공백만 있는
위치는 오류를 발생시킵니다. 오류는 성공적인 문자열로 반환되지 않습니다.

해당 `weather://guide` 리소스는 이 한계를 설명합니다. 프롬프트는 모델에 이 사실을 공개하도록 요청합니다. Inspector로 세 가지 기능 유형을 모두 나열하고 호출하세요. 프롬프트 템플릿을 도구를 자동으로 실행하라는 지시와 `weather_report`
혼동하지 마세요.
자동으로 실행하라는 지시와
혼동하지 마세요.

## 실행 및 연결

다음을 따르세요: [샘플 설정](code/weather_mcp/README.md#install-and-run).
진입점은 다음을 지원합니다: `stdio`, `http`및 `streamable-http` 별칭.
HTTP는 다음 주소에서 수신 대기합니다: `http://127.0.0.1:3001/mcp`명시적인 Host/및 Origin 검사,
JSON 응답, 스테이트리스 요청을 사용합니다.

현재 프로토콜을 사용하는 Toolkit Agent Builder에서 이 엔드포인트를 사용자 지정
Streamable HTTP MCP 서버로 추가하고 사용 가능한 모델 배포를 선택하세요. 다음을 질문하세요:
`What does the Seattle weather fixture say, and is it a live forecast?`
답변에 합성 데이터라는 사실이 공개되는지 확인하세요.

승인된 배포가 없다면 Agent Builder는 건너뛰고
아래의 Inspector 또는 자동화 테스트를 사용하세요. 이 샘플은
자동 Agent Builder 실행 프로필을 제공하지 않습니다.

## 디버그 및 검증

다음을 사용하세요: [Inspector 소스 설정 및 CLI 명령](../inspector/README.md).
서버를 검색하고 도구를 나열하고/리소스와/프롬프트를 나열하고, `get_weather`를 호출하고,
`weather://guide`를 읽고, `weather_report` 위치 인수와 함께 가져옵니다.
구조화된 도구 콘텐츠와 사용 가능한 캐시 힌트를 검사하세요. Inspector
CLI는 와이어 봉투의 `resultType: "complete"`.
를 생략할 수 있습니다. 시애틀의 경우 `temperature_c` 21, `condition` `Sunny`를 예상하고, `source`
결과가 교육용 고정 데이터임을 나타내는 항목을 확인하세요. 같은 값은 어떤 도시의
예보도 아닙니다.

의 [샘플 디버깅 안내](code/weather_mcp/README.md#debug-and-test)
는 debugpy를 루프백에서만 시작합니다. 중단점을 `get_weather`에 설정하고
VS Code를 연결한 다음 클라이언트에서 호출하세요. 디버거 프로세스가 시작되었다고 해서
시각적 호스트가 연결되었다는 뜻은 아닙니다.

모듈 루트 검증 환경에서 다음을 실행하세요:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

이는 Python 함수만 직접 호출하는 것이 아니라 실제 SDK 경로를 테스트합니다. 테스트에서는
현재 메타데이터와 라우팅 헤더, 리소스,/프롬프트, 잘못된 입력,
리소스 누락 오류 `-32602`및 초기화나 세션 ID 없이 수행되는 개별 HTTP 요청을
검사합니다.

## 확인 및 문제 해결

도구와 리소스를 모두 노출하는 이유는 무엇인가요? 도구는 위치에 대한 구조화된
관측 결과를 반환하고, 리소스는 이를 해석하는 방법을 설명합니다.
프롬프트는 템플릿이며 그 자체로 도구를 호출하지 않습니다. 위치가 비어 있으면
예보가 아니라 오류입니다.

HTTP 포트가 사용 중이거나 Inspector가 연결할 수 없다면 다른 리스너를 중지하고
URL과 전송 방식을 확인하세요:
[샘플 문제 해결 안내](code/weather_mcp/README.md#troubleshooting).

의 세 가지 기능 유형과 한계를 모두 살펴보았습니다. 다음으로 돌아가세요:
[이전 강의: 실습 2](../lab2/README.md), 또는 다음으로 진행하세요:
[실습 4: 개발 워크플로 자동화](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->