# 실습 3: 날씨 서버 빌드 및 디버그

MCP SDK로 형식이 지정된 날씨 도구, 리소스 및 프롬프트 게시 **2.3.0**,
그런 다음 stdio 및 Streamable HTTP를 통해 동작을 검사합니다.
이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**수준:** 중급. **소요 시간:** 설정 및 다운로드를 제외하고 45~90분이며,
클라우드 프로비저닝도 제외됩니다.

## 학습 목표

- 입력 제약 조건과 구조화된 도구 출력을 선언합니다.
- 도구 실행 오류와 JSON-RPC 프로토콜 오류를 구분합니다.
- 도구와 함께 리소스 및 프롬프트를 노출합니다.
- 레거시 핸드셰이크 없이 현재 프로토콜 서버를 디버그합니다.
- 생성된 Toolkit 파일이 있다고 가정하지 않고 호환되는 데스크톱 호스트에 연결합니다.

## 선수 조건

실습 [2](../lab2/README.md)을 완료하세요. CPython **3.13.17**, (선택 사항)
debugpy **1.8.22**, 및 선택 사항인 Inspector **2.18.0** (Node.js 사용) **26.14.0 LTS**.
모든 설치 및/실행 명령은 [날씨 샘플 README](code/weather_mcp/README.md).

## 에서 확인할 수 있습니다.

서버 살펴보기 <strong>도구</strong> 는 작업을 실행하고, <strong>리소스</strong> 는
URI로 식별되는 데이터를 제공하며, <strong>프롬프트</strong> 는 재사용 가능한 메시지 템플릿입니다. 스키마는
클라이언트가 도구를 호출하기 전에 검사할 수 있는 필드와 제약 조건을 설명합니다.

열기 [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` 는 SDK 2.x의 상위 수준 서버 클래스이며, 1.x의
`FastMCP` 이름을 대체합니다. 이 `get_weather` 함수는 비어 있지 않은 제한된
위치를 받아 Pydantic `Weather` 모델을 반환합니다. SDK는 입력 스키마와
출력 스키마를 모두 생성하고 `structuredContent`.

도구는 무작위 예보 대신 결정론적인 학습용 데이터를 반환합니다.
그 `source` 필드는 결과가 실시간 날씨가 아님을 나타냅니다. 비어 있거나 공백만 있는
위치를 입력하면 오류가 발생합니다. 오류는 성공한 문자열로 반환되지 않습니다.

이 `weather://guide` 리소스는 이러한 한계를 설명합니다. 프롬프트는 모델이 이를 공개하도록 요청합니다. Inspector로 세 가지 기능 유형을 모두 나열하고 호출해 보세요. 프롬프트 템플릿을 도구를 자동으로 실행하라는 지시와 `weather_report`
혼동하지 마세요.
도구를 자동으로 실행하라는 지시와
혼동하지 마세요.

## 실행 및 연결

다음 안내를 따르세요. [샘플 설정](code/weather_mcp/README.md#install-and-run).
진입점은 다음을 지원합니다. `stdio`, `http`및 `streamable-http` 별칭.
HTTP는 다음 주소에서 수신 대기하며, `http://127.0.0.1:3001/mcp`명시적인 Host 및/Origin 검사,
JSON 응답, 상태 비저장 요청을 사용합니다.

현재 프로토콜을 사용하는 Toolkit Agent Builder에서 이 엔드포인트를 사용자 지정
Streamable HTTP MCP 서버로 추가하고 사용 가능한 모델 배포를 선택하세요. 다음과 같이 물어보세요:
`What does the Seattle weather fixture say, and is it a live forecast?`
답변에서 데이터가 합성 데이터임을 밝히는지 확인하세요.

승인된 배포가 없다면 Agent Builder를 건너뛰고 Inspector나 아래 자동화된 테스트를
사용하세요. 이 샘플에는 Agent Builder를 자동으로 실행하는 프로필이
포함되어 있지 않습니다.

## 디버그 및 검증

사용 [Inspector 소스 설정 및 CLI 명령](../inspector/README.md).
으로 서버를 검색하고 도구,/리소스,/프롬프트를 나열하고, `get_weather`도구를 호출하고,
`weather://guide`리소스를 읽고, `weather_report` 위치 인수와 함께 프롬프트를 가져옵니다.
구조화된 도구 콘텐츠와 사용 가능한 캐시 힌트를 검사합니다. Inspector
CLI는 와이어 봉투의 `resultType: "complete"`.
시애틀의 경우 다음을 예상하세요: `temperature_c` 21, `condition` `Sunny`, 그리고 결과가 학습용 픽스처임을 나타내는 `source`
항목입니다. 같은 값은 어떤 도시의 예보도 나타내지 않습니다.
입니다.

의 [샘플 디버깅 안내](code/weather_mcp/README.md#debug-and-test)
에서는 debugpy를 루프백에서만 시작합니다. 다음 위치에 중단점을 설정하고 `get_weather`VS Code를 연결한 다음 클라이언트에서 호출하세요. 디버거 프로세스가 시작되었다고 해서 시각적 호스트가 연결되었다는
뜻은 아닙니다.
시각적 호스트가 연결되었다는 뜻은 아닙니다.

모듈 루트 검증 환경에서 다음을 실행하세요:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

이는 Python 함수만 직접 호출하는 것이 아니라 실제 SDK 경로를 테스트합니다. 테스트는
현재 메타데이터와 라우팅 헤더, 리소스,/프롬프트, 잘못된 입력,
리소스 없음 오류 `-32602`및 초기화나 세션 ID 없이 수행하는 독립적인 HTTP 요청을
검사합니다.

## 확인 및 문제 해결

도구와 리소스를 모두 노출하는 이유는 무엇일까요? 도구는 위치에 대한 구조화된
관측 결과를 반환하고, 리소스는 이를 해석하는 방법을 설명합니다.
프롬프트는 템플릿일 뿐, 그 자체로 도구를 호출하지 않습니다. 위치가 비어 있으면
예보가 아니라 오류입니다.

HTTP 포트가 사용 중이거나 Inspector가 연결할 수 없다면 다른 리스너를 중지하고
URL과 전송 방식을 확인하세요. 자세한 내용은
[샘플 문제 해결 안내](code/weather_mcp/README.md#troubleshooting).

에서 확인할 수 있습니다. 세 가지 기능 유형과 한계를 모두 살펴보았습니다. 다음으로 돌아가려면
[이전 강의인 실습 2](../lab2/README.md)로 이동하거나, 이어서
[실습 4: 개발 워크플로 자동화](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->