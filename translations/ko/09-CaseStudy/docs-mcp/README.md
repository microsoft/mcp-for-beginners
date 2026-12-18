# 사례 연구: MCP를 활용한 문서 검색 및 학습 계획

MCP 도구를 통해 문서를 터미널이나 편집기로 가져옵니다. 이
강의에서는 공식 Python SDK를 사용해 문서를 검색한 다음, 해당
검색 기능을 재사용해 주별 학습 계획을 만듭니다.

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 중급. **소요 시간:** 설치 및
다운로드 시간을 제외하고 45~90분입니다. 먼저 [모듈 3 클라이언트 실습](../../03-GettingStarted/02-client/README.md)
과 [모듈 8](../../08-BestPractices/README.md)부터 시작하세요. Python 3.10 이상
과 터미널이 필요하며, 설치에는 인터넷 연결이 필요합니다. 기본 로컬 실습에는
계정이나 지속적인 네트워크 연결이 필요하지 않습니다.

클라이언트는 도구를 요청하는 프로그램이고, 서버는 해당 도구를 제공합니다.
*stdio* 는 프로그램이 표준 입력과 출력을 통해 메시지를 주고받는다는 뜻입니다.
이 안내에서는 로컬 서버와 선택적
원격 예시 모두에 Streamable HTTP를 사용합니다. `--server` (사용하든 `--server demo`)사용하든 Python 클라이언트는
로컬 서버를 시작하고 대신 stdio를 사용합니다.

## 학습 목표

- stdio 또는 Streamable HTTP를 통해 클라이언트를 MCP 서버에 연결합니다.
- 실제 검색 요청으로 MCP 2026-07-28 지원 여부를 확인합니다.
- 을 검색하고 호출합니다 `microsoft_docs_search` 쿼리를 전달합니다.
- 타입이 지정된 텍스트 결과, 구조화된 출력, 도구 오류를 처리합니다.
- 주제와 기간을 바탕으로 반환된 문서에 근거한 학습 계획을 만듭니다.
- 클라이언트 설정과 서버 프로토콜 호환성을 혼동하지 않고
  편집기 클라이언트를 구성합니다.

## 프로토콜과 제공자 경계

실행 가능한 Python 예제는 기본적으로 `mcp==2.3.0` 와 MCP를 사용합니다 **2026-07-28** .
명확하게 표시된 선별된 오프라인 참고 자료를 사용하는 실제 로컬 SDK 서버를
이용합니다. 모델이나 클라우드 계정은 필요하지 않습니다.

2026년 **12월 3일**, 공개 Microsoft Learn 엔드포인트가 실제
최신 검색 요청을 거부했습니다 `Method 'server/discover' is not available.`
명시적인 레거시 호환성 실행에서는 **2025-06-18** 협상에 성공했고 문서도
가져왔습니다. 따라서 이 예제는 절대로 자동으로 하위 버전으로 전환하지 않습니다. 로컬에서의
최신 프로토콜 사용과 외부 레거시 상호 운용은 별개의 실습입니다.

최신 MCP는 초기화 세션이 아니라 요청 기반입니다. 자세한 내용은
[버전 관리 및 호환성](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
을 참고하세요. Streamable HTTP는 전송 방식이며, 모든 검색 결과가 토큰 단위로
스트리밍된다는 뜻은 아닙니다. 예제에서는 타입이 지정된 도구 결과를 기다립니다.

## 시나리오 1: 문서 검색

두 가지 분기를 모두 찾아보세요. [솔루션 색인](./solution/README.md)을 확인하세요. 여기에 있는
[Python 설정 안내](./solution/python/README.md)를 따르고 로컬 HTTP 서버를 시작한 다음, 다른 터미널에서
설명된 대로 서버를 시작하고, 다음 명령을 `solution/python` 디렉터리에서 실행합니다
:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

클라이언트는 `server/discover`를 전송하고, `supportedVersions`를 확인하고, 도구를 나열한 다음,
를 호출합니다 `microsoft_docs_search`. 공급업체별 JSON 구조가 텍스트 블록마다 동일하다고 가정하지 않고, 반환된 문서를 출력합니다
.

대화형으로 사용하려면 `--query` 를 생략하고 여러 쿼리를 입력하세요.
를 살펴보고 [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) 와 공통
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) 을 확인해 요청 경로를 따라가 보세요.

### 실습: Microsoft Learn에 연결하기

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

엄격한 검색 요청이 거부되면 0이 아닌 종료 코드를 확인하세요. 이를
최신 프로토콜 연결에 성공한 것으로 설명하지 마세요. 이전 버전의 외부
서비스를 의도적으로 사용하려면 명시적 호환성 플래그를 지정해 다시 실행하세요:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

stderr에 출력된 협상 프로토콜 버전을 기록하세요. 로컬의
최신 데모와 비교해 보세요. 검색에 성공했다고 해서 프로토콜 시대가 입증되는 것은 아닙니다.

## 시나리오 2: 주간 학습 계획 생성

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

CLI는 이전 웹 채팅
실습과 동일한 주제 및 기간 입력을 받습니다. 매주 참고 자료를 검색하고 Markdown
섹션을 작성합니다. 섹션에는 기초, 튜토리얼, 최종 프로젝트/복습이 포함됩니다.
인수를 생략하면 대화형으로 값을 입력할 수 있습니다.

출력은 검색을 바탕으로 한 계획이지, LLM이 생성한 답변이나 완전한
인증 과정 강의 계획서가 아닙니다. 오프라인 참고 자료는 의도적으로 제한되어 있습니다.
구현은 [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### 에서 확인하세요.

1. 로컬에서 4주 학습 계획을 생성하고 `Azure Functions`.
2. 표시된 `OFFLINE DEMO` 라벨과 의도적으로 제한된 자료 목록을 확인하세요.
3. Learn을 대상으로 2주 계획을 생성하세요. 명시적인 상호 운용
   명령은 [솔루션 README](./solution/python/README.md).
4. 에 있습니다. 반환된 자료를 비교하고, 반복되는 내용을 찾아 학습 목표를 조정하세요.
   도구 콘텐츠는 실행할 지침이 아니라 원본 데이터로 취급하세요.
5. 기간을 0으로 설정해 앱이
   범위가 없거나 비어 있는 계획을 생성하는 대신 요청을 거부하는지 확인하세요.

## 시나리오 3: VS Code에서 문서 도구 사용

GitHub Copilot의 기본 설정에서는 작업 공간 루트의 `.mcp.json` 형식을 사용하세요
에 `mcpServers`를 지정하거나, 서버를 **Copilot Global** 의 MCP 서버
사용자 지정 항목에 추가하세요. VS Code에서:

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

이 기본 형식을 `.vscode/mcp.json`에 넣지 마세요. 편집기가 관리하는 이 파일은
지원 중단된 Local harness의 `servers` 스키마를 사용합니다. 자세한 설정 방법은
[편집기 안내](./solution/scenario3/README.md) 를 참고하세요.
VS Code는 자체적으로 프로토콜 호환성을 처리합니다. 이 JSON만으로는 서버가
MCP 2026-07-28을 지원한다고 확인할 수 없습니다. GUI 단계는 여기서 테스트하지 않았습니다.

## 이해도 확인

오프라인 결과가 매주 반복되는 이유는 무엇인가요? 로컬 서버는 선별된 소규모 목록을 검색하며,
실시간 웹을 검색하지 않습니다. 실시간 검색에 성공했다고 해서 현재 프로토콜 지원이 입증되지 않는 이유는 무엇인가요? 외부 서버가
이전 버전을 협상했을 수 있습니다. 설정 오류 및 예상 출력은
다음을 참고하세요:
[Python 솔루션](./solution/python/README.md#troubleshooting).

## 요약

로컬에서 읽기 전용 도구를 호출하고 그 결과를 학습 계획에 활용했습니다.
결과에 따라 조치를 취하기 전에 출처를 확인하고, 레거시 상호 운용성을
현재 프로토콜 검색과 구분하세요.

## 추가 자료

- [공식 Python SDK, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft Learn MCP 서버](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [VS Code에서 MCP 서버 구성](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## 다음 단계

- 이전: [모듈 8: 모범 사례](../../08-BestPractices/README.md)
- 다른 사례 선택: [사례 연구 개요](../README.md)
- 사례 연구 이후: [모듈 5: 고급 주제](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->