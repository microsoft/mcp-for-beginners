# 실습 2: 최신 MCP 도구에 브라우저 에이전트 연결하기

도구를 검색하고 다음을 사용해 페이지를 탐색하는 브라우저 자동화 에이전트를 구축합니다.
Playwright로 페이지를 탐색하고, 선택적으로 도구 결과를 Microsoft Foundry 모델에 전송합니다.
이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**수준:** 중급. **시간:** 설정, 다운로드를 제외하고 45~90분이
소요됩니다.

## 학습 목표

- 에이전트 호스트, MCP 클라이언트, 서버, 모델 공급자 API를 구분합니다.
- 레거시 초기화 핸드셰이크 없이 서버 기능을 검색합니다.
- 실제 헤드리스 브라우저로 페이지를 탐색하고 화면에 표시되는 콘텐츠를 추출합니다.
- 형식이 지정된 MCP 도구 스키마와 결과를 모델 공급자 메시지로 변환합니다.
- 권한, 비용, 도구 호출 반복을 제한합니다.

## 사전 준비

완료한 뒤 [실습 1](../lab1/README.md)을 진행하고, CPython을 설치합니다 **3.13.17**.
샘플에서는 MCP SDK를 다음 버전으로 고정합니다 **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
및 선택적 debugpy를 **1.8.22**. 설치하는 명령, 두 전송 방식, 테스트는
실행 가능한 샘플에 [있습니다](code/README.md).

## 브라우저 도구 작동 방식

이 [브라우저 서버](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) 는 Python SDK를 사용하며 래핑합니다
Playwright의 Chromium API를 사용합니다. Playwright는 Python에서 브라우저를 제어합니다. 서버의
유일한 도구인 `inspect_lesson_page`은 Playwright 요청 가로채기를 통해 번들 페이지를 불러오며
그 밖의 모든 브라우저 요청은
중단됩니다. 계정, 웹사이트 스크래핑, 파일 업로드 또는 실제 사이트 변경은
필요하지 않습니다. 이는 의도적으로 범위를 제한한 브라우저 어댑터이지, 외부 Playwright MCP 프로젝트의 모든 도구를
대체하는 것은 아닙니다.

## 에이전트 실행 및 검사

1. 다음 안내를 따릅니다 [샘플 설정](code/README.md#install-and-run) 을 진행하고 실행합니다 `agent.py`
   없이 `--model`.
2. 출력에서 `MCP 2026-07-28` 와 `"resultType": "complete"` 를 찾습니다.
   구조화된 결과에는 제목 `MCP browser lesson` 과 세 개의
   제목이 있습니다: `Browser automation with MCP`, `Discover`, 그리고 `Inspect`.
3. 반환된 텍스트를 다음과 비교합니다 [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html).
   로컬 사본의 텍스트를 변경하고 에이전트를 다시 실행한 다음, 출력이 바뀌는지 확인합니다.
   그런 다음 원래 텍스트로 복원합니다.

파일을 엽니다 [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). 연결은 다음을 고정하고
`mode="2026-07-28"` 을 전송합니다 `client.session.send_discover("2026-07-28")`
을 명시적으로 지정한 다음 응답을 검증하고 채택합니다. 캐시된 검색 결과나 인위적으로 만든 검색 결과는
서버 응답의 충분한 증거가 아닙니다.
SDK는 각 요청에 프로토콜 버전과 클라이언트 기능을 표시합니다.
초기화 핸드셰이크나 암묵적인 프로토콜 세션은 없습니다.

모델 통합은 도구를 나열하고 각 도구를 공급자에게 전달하며 `input_schema` 를 호출합니다.
그런 다음 어시스턴트 도구 호출 ID를 기록하고, 선택한 도구를 호출한 뒤,
일치하는 도구 메시지에 완전한 구조화 결과를 반환합니다. 알 수 없는 도구와
형식이 잘못된 인수는 명시적으로 실패합니다. 모델 라운드는 8회로 제한됩니다.

## 모델 또는 시각적 호스트 연결

이 [선택적 모델 경로는](code/README.md#optional-microsoft-foundry-inference)
Microsoft Foundry Models의 Azure OpenAI `/openai/v1/` API를 사용합니다. 다음을 제공하세요
자신의 배포 이름을 `AZURE_OPENAI_DEPLOYMENT`로 지정합니다. 다음을 사용해 실행하면 `--model`
추론 비용이 발생합니다. 기본 실행에서는 비용이 발생하지 않습니다.

데스크톱 시각적 호스트의 경우 다음을 시작합니다 `browser_server.py http` 그리고 사용자 지정
Streamable HTTP 서버를 `http://127.0.0.1:3001/mcp`에서 추가합니다. 다음을 사용합니다
[Inspector 2.18.0](../inspector/README.md) 또는 현재 프로토콜을 지원하는 Toolkit 버전.
연결을 작동시키기 위해 외부 카탈로그의 모든 도구를 선택하지 마세요.
검색이 제대로 되는지 확인하고 이 연습에 필요한 도구만 활성화합니다.
합니다.

호스트가 여전히 다음을 전송한다면 `initialize`, 이는 이 실습의 현재 프로토콜 경로를
입증하는 것이 아닙니다. 조용히 다운그레이드하지 말고 버전이 고정된 Python 클라이언트를 사용하세요.
원격 Foundry 호스팅 에이전트는 이 루프백 엔드포인트에 접근할 수 없습니다.

## 테스트 및 되돌아보기

모듈 디렉터리에서 다음을 사용합니다 [전체 테스트 명령](../README.md#install-and-test-the-complete-module).
브라우저 테스트는 번들 픽스처에서 실제 Chromium을 실행하고, 공급자 테스트는 형식이 지정된 HTTP 응답과 실제 MCP 도구 라우팅으로 OpenAI SDK를 사용합니다.
합니다.
클라우드 자격 증명은 사용되지 않습니다.

페이지 콘텐츠가 지시문이 되지 않도록 하는 경계가 무엇인지 설명하고,
이 도구에 임의 URL 매개변수가 없는 이유와
`resultType`/`structuredContent` 필드가 공급자 채팅 메시지와 어떻게 다른지 설명합니다.

**확인:** 모델은 페이지 텍스트를 신뢰할 수 없는 도구 데이터로 받는 반면,
서버는 탐색을 번들 페이지로 제한합니다. MCP 결과는 도구
호출을 설명하고, 공급자 메시지에는 대화와 도구 응답이 담깁니다.
모델 지시문만으로는 강제 적용 경계를 만들 수 없습니다.

Chromium이 없다면 샘플 환경에서 브라우저 설치 명령을 다시 실행합니다.
연결 또는 공급자 오류가 발생하면 다음을 참조하세요
[샘플 문제 해결 안내](code/README.md#troubleshooting).

서버를 검색하고 범위가 제한된 페이지를 검사했습니다. 다음으로 돌아가세요
이전 [강의: 실습 1](../lab1/README.md)로 돌아가거나 다음으로 진행하세요
[실습 3: 날씨 서버 빌드 및 디버그](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->