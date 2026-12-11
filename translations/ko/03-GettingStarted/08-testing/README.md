# 테스트 및 디버깅

이 강의는 다음을 대상으로 합니다: [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 중급. **예상 소요 시간:** 설정 시간을 제외하고 45~90분.
**선수 학습:** [Inspector](../13-mcp-inspector/README.md) 와 보안
단계에 대한 설명은 다음을 참조하세요: [학습 경로](../README.md#your-learning-path).

**학습 순서:**
[이전: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[다음: 배포](../09-deployment/README.md).

MCP 서버 테스트를 시작하기 전에 사용 가능한 도구와 디버깅 모범 사례를 이해하는 것이 중요합니다. 효과적인 테스트는 서버가 예상대로 작동하도록 보장하고 문제를 신속하게 식별하고 해결하는 데 도움이 됩니다. 다음 섹션에서는 MCP 구현을 검증하기 위한 권장 방법을 설명합니다.

## 개요

이 강의에서는 적절한 테스트 방법과 가장 효과적인 테스트 도구를 선택하는 방법을 다룹니다.

이 [고정된 업스트림 게이트](../../.github/conformance/README.md) 는 이제 다음을 검사합니다.
서버 필수 시나리오 37개와 Python SDK 클라이언트 필수 시나리오 32개로 양쪽 역할을
모두 검사하며, 음성 대조군과 보존된 통신 증거를 포함합니다. 통과한
기준선 인식 서버 작업도 알려진 실패를 보고하므로,
완전한 적합성 통과는 아닙니다. 클라이언트 게이트에는 실패 기준선이 없으며, 문서화된
레거시 모의 객체 예외는 7월의 통신 증거가 아닙니다.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다:

- 다양한 테스트 방법을 설명합니다.
- 다양한 도구를 사용하여 코드를 효과적으로 테스트합니다.


## MCP 서버 테스트

MCP는 서버 테스트와 디버깅에 도움이 되는 도구를 제공합니다:

- **MCP Inspector**: CLI 도구와 시각적 도구로 모두 실행할 수 있는 명령줄 도구입니다.
- **수동 테스트**: curl과 같은 도구로 웹 요청을 실행할 수 있지만, HTTP 요청을 실행할 수 있는 도구라면 무엇이든 사용할 수 있습니다.
- **단위 테스트**: 선호하는 테스트 프레임워크를 사용하여 서버와 클라이언트의 기능을 모두 테스트할 수 있습니다.

### MCP Inspector 사용

Inspector는 Node.js로 빌드되었습니다. `npx` 명령은 패키지를 다운로드할 수 있습니다.
로컬에 패키지가 아직 없을 때 다운로드하며, npm은 다운로드한 패키지를 캐시할 수 있습니다.

다음 도구는 [MCP Inspector](https://github.com/modelcontextprotocol/inspector) 로, 다음 작업에 도움이 됩니다:

- **서버 기능 검색**: 사용 가능한 리소스, 도구, 프롬프트를 자동으로 감지합니다.
- **도구 실행 테스트**: 다양한 매개변수를 시도하고 응답을 실시간으로 확인합니다.
- **서버 메타데이터 보기**: 서버 정보, 스키마, 구성을 확인합니다.

다음을 빌드하세요: [첫 번째 TypeScript 서버](../01-first-server/solution/typescript/README.md)
그런 다음 해당 디렉터리에서 다음 명령을 실행하세요:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

이 명령은 Inspector와 선택한 로컬 서버를 시작합니다. 표시된
링크를 따라 웹 인터페이스로 이동하고 최신 프로토콜 시대를 선택한 다음
서버에 연결하여 도구, 리소스, 프롬프트를 확인하세요.

다음 이미지는 로컬 서버에 연결하기 전의 Inspector 0.10.2를 보여줍니다.
현재 인터페이스는 다를 수 있습니다.

![연결이 끊긴 Node stdio 서버를 표시하는 이전 버전의 Inspector.](../../../../translated_images/ko/connect.141db0b2bd05f096.webp)

이 도구를 CLI 모드로 실행할 수도 있으며, 이 경우 다음 속성을 추가합니다: `--cli` . 다음은 서버의 모든 도구를 나열하는 CLI 모드 실행 예제입니다:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

npm 레지스트리에서 Inspector 2.18.0을 찾을 수 없다면
[소스 빌드 지침](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
을 참조하여 CLI 전용 대안을 사용하세요.

### 수동 테스트

Inspector 도구를 실행하여 서버 기능을 테스트하는 것 외에도 curl처럼 HTTP를 사용할 수 있는 클라이언트를 실행하는 유사한 방법이 있습니다.

최신 HTTP 요청은 독립적입니다. 초기화 핸드셰이크나
프로토콜 세션 ID가 없습니다. 다음을 시작하세요: [기본 인증 TypeScript 서버](../11-simple-auth/code/basic/typescript/README.md)
주소: `http://127.0.0.1:8000/mcp`. 다음 환경 변수 `MCP_TOKEN` 에 로컬에서 생성한
비밀 값을 두 셸 모두에 설정하세요. 다음 Bash 예제에서는 curl을 사용합니다. PowerShell에서는
다음을 사용하고 `curl.exe` 해당 환경 변수 구문을 사용하세요.

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

성공적인 통신 결과에는 다음이 포함됩니다: `resultType: "complete"`. 검색 및 목록 응답에는
다음과 같은 캐시 메타데이터도 포함됩니다: `ttlMs` 및 `cacheScope`. Inspector와 SDK의
편의 메서드는 정규화 과정에서 이러한 필드를 제거할 수 있으므로,
통신 규약을 검증할 때는 원시 응답을 확인하세요. 지원되지 않는 리비전은 다음 오류를 반환합니다:
`-32022`. 자격 증명이 없으면 HTTP 401이 반환되고, 거부된 Host와 Origin에는
403이 반환됩니다. 이 샘플은 독립형 GET 스트림을 노출하지 않습니다.

다음을 사용하여 [자동화된 JS/TS 프로토콜 테스트 스위트](../tests/javascript/README.md) 를 실행하고
클라우드 자격 증명 없이 이러한 규약을 재현 가능하게 확인하세요.

### 단위 테스트

도구와 리소스가 예상대로 작동하는지 확인하려면 단위 테스트를 만드세요. 다음은 테스트 코드의 예입니다.
다음을 설치하고 [공유 Python 테스트 요구 사항](../tests/python/README.md),
이 예제를 다음 이름으로 저장한 후 `test_example.py`같은 환경에서 실행하세요:

```sh
python -m pytest -q test_example.py
```

통과한 실행은 테스트 한 개를 보고합니다.

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

앞의 코드는 다음을 수행합니다:

- 테스트를 함수로 만들고 assert 문을 사용할 수 있는 pytest 프레임워크를 활용합니다.
- 다음 도구가 있는 MCP 서버를 만듭니다: `add` .
- 다음을 사용합니다: `assert` 문을 사용하여 특정 조건이 충족되는지 확인합니다.

더 많은 예제는 다음을 참조하세요: [Python SDK 목록 메서드 테스트](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

위 파일을 바탕으로 자체 서버를 테스트하여 기능이 올바르게 생성되는지 확인할 수 있습니다.

모든 주요 SDK에는 비슷한 테스트 섹션이 있으므로 선택한 런타임에 맞게 조정할 수 있습니다.

### 세 가지 도구, 세 가지 질문

한 도구의 성공 결과가 다른 도구의 질문에 답해 주지는 않습니다:

| 증거 | 답하는 질문 | 증명하지 못하는 것 |
| --- | --- | --- |
| Inspector 2.18.0에서 성공한 호출 | 이 클라이언트가 이 서버에 접근하여 결과를 한 번 얻을 수 있는가? | 어떤 프로토콜 리비전이 실행되었는지 또는 서버가 잘못된 입력을 어떻게 처리하는지 |
| 패키지 복원 | 고정된 SDK 버전이 설치되었는가? | 코드가 최신 API를 사용하거나 다음을 협상한다는 것: `2026-07-28` |
| 통과한 업스트림 적합성 시나리오 | 서버가 명시된 특정 사양 요구 사항을 충족하는가? | 도구가 올바르다는 것 또는 실행하지 않은 시나리오가 통과한다는 것 |

이 리포지토리는 CI에서 고정된 업스트림 적합성 게이트를 실행합니다. 다음
[적합성 게이트 가이드](../../.github/conformance/README.md) 에는 정확한
패키지 버전, 커밋, 시나리오가 명시되어 있으며, 작업을 반드시 실패하게 만드는
의도적으로 손상된 서버가 포함되어 있습니다. 이를 자체 CI의 모델로 활용하세요.
테스트 스위트를 고정하고, 실행된 시나리오를 기록하며, 음성 테스트 픽스처 하나를 유지하세요.

## 이해도 확인

잘못된 도구 인수를 테스트하는 이유는 무엇일까요? 잘못된 입력이 성공 결과로 오인되지 않고
오류를 발생시키는지 확인하기 위해서입니다.

## 요약

대화형 탐색에는 Inspector를, 통신 세부 정보 확인에는 원시 HTTP를,
반복 가능한 검사에는 자동화된 테스트를 사용하세요.

## 샘플 

- [Java 계산기](../samples/java/calculator/README.md)
- [.NET 계산기](../samples/csharp/README.md)
- [JavaScript 계산기](../samples/javascript/README.md)
- [TypeScript 계산기](../samples/typescript/README.md)
- [Python 계산기](../samples/python/README.md)

## 추가 자료

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## 다음 단계

- 다음: [배포](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->