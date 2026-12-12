# MCP를 사용한 문서 검색 및 학습 계획

공식 MCP Python SDK를 사용해 문서를 검색하고
주별 학습 계획을 세워 보세요. 두 명령줄 시나리오 모두 기본적으로 실제 로컬
MCP 서버를 대상으로 실행되며, 설치 후에는 자격 증명이나 네트워크 연결이 필요하지 않습니다.
같은 클라이언트는 원격 Streamable HTTP 엔드포인트도 지원합니다.

이 강의는 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 솔루션은 [문서 검색 사례](../../README.md)를 지원하며,
중급 연습으로 설정을 제외하고 45~90분이 소요됩니다. 먼저
의 [클라이언트 소개](../../../../03-GettingStarted/02-client/README.md)
를 완료하세요. 클라이언트가 검색을 요청하면 로컬 서버가 엄선된 소규모 참조 자료를 제공합니다. 아래 안내에서는 로컬 서버에
연결합니다.
Streamable HTTP를 통해 `--server`를 사용하지 않으면 `--server` (사용하거나
`--server demo`)클라이언트가 로컬 서버를 시작하고 다음을 통해 통신합니다.
표준 입력 및 출력 (stdio) 로 통신합니다.

## 사전 요구 사항 및 설치

Python 3.10 이상을 사용하세요. 이 샘플은 Python 3.13.17에서 테스트했습니다.
`mcp==2.3.0`를 실행합니다. 이 디렉터리에서:

```shell
python -m venv .venv
```

환경을 활성화합니다:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Azure OpenAI 모델, Azure 자격 증명 또는 유료 배포는 필요하지 않습니다.

## 오프라인 서버 시작

이 디렉터리에서 활성화된 터미널을 사용해 데모를 루프백 주소에 시작합니다:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

연습을 진행하는 동안 서버를 실행해 두고, 같은 디렉터리의 두 번째 활성화된 터미널에서 아래 클라이언트 명령을 실행합니다.
완료되면 Ctrl+C를 눌러 서버를 중지합니다. 루프백은 사용자 컴퓨터에서만 연결을 허용합니다.
이 데모에는 인증이 없으며 프로덕션 배포용이 아닙니다.
이 데모에는 인증이 없으며 프로덕션 배포용이 아닙니다.

## 시나리오 1: 문서 검색

대화형 검색을 실행합니다:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

입력합니다 `Azure Functions`, `Key Vault`또는 `MCP`를 입력합니다. `exit` 또는 `quit` 를 입력하면 종료됩니다.
재현 가능한 단일 쿼리를 실행하려면:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

서버는 `demo_server.py` 도구를 `microsoft_docs_search` 를 사용해 제공합니다.
`MCPServer`이 도구는 엄선된 소규모 참조 자료를 검색하고
각 응답에 라벨을 표시합니다 `OFFLINE DEMO`실시간 Learn 콘텐츠를 가져오는 것처럼 가장하지 않습니다.
일치하는 주제가 없으면 "일치하는 로컬 참조 자료가 없습니다"라는 메시지를 명시적으로 표시합니다.
단일 쿼리 명령을 실행하면 `MCP 2026-07-28: server discovery verified.`
와 다음을 포함한 `OFFLINE DEMO` 결과에서 Azure Functions 개요 URL을 확인할 수 있습니다.

## 시나리오 2: 학습 계획 생성

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

인수를 생략하면 주제와 기간을 대화형으로 입력합니다. 원격 요청 수를 제한하기 위해 기간은
1~12주로 제한됩니다. 클라이언트는 다음을 검색합니다.
1주 차에는 기초 자료, 중간 주차에는 튜토리얼, 마지막 주에는 프로젝트/검토 자료를
찾습니다. 1주 계획은 기초 자료로 시작합니다.

출력에는 주별 섹션과 도구의 문서 콘텐츠가 포함되며,
출처 URL도 포함됩니다. 이는 검색을 기반으로 한 결정론적 계획이지, **아닙니다.**
LLM이 생성한 답변이나 검증된 자격증 시험 범위가 아닙니다. 주별 결과가 겹칠 수 있으며
오프라인 데모에는 참조 자료가 일부만 포함되어 있습니다. 출처를 검토하고
학습 목표에 맞게 연습을 조정하세요.
위 명령을 실행한 뒤 `# Study plan: Azure Functions` 가 있는지, 그리고
`## Week 1` 부터 `## Week 4`까지의 섹션이 있는지 확인하세요. 0주를 입력하면 연결 전에 거부됩니다.

## 문제 해결

- **`No module named mcp`:** 가상 환경을 활성화한 다음 위의
  설치 명령을 같은 `python` 실행 파일을 사용해 다시 실행하세요.
- **PowerShell에서 활성화가 차단됨:** 가상 환경의
  인터프리터를 직접 실행해 `-m pip` 설치하고, 위의 서버 및
  클라이언트 명령을 실행하세요. 이때 `python` 를 `.\.venv\Scripts\python.exe`.
- **일치하는 로컬 참조 자료가 없습니다:** 다음을 사용해 보세요 `Azure Functions`, `Key Vault`또는 `MCP`.
  오프라인 데모는 임의의 주제를 검색하지 않습니다.
- **원격 검색에 실패함:** URL과 공급자가 지원하는 리비전을 확인하세요.
  다음을 사용하세요 `--legacy-server` 이전 엔드포인트에만 의도적으로 적용하세요. 이는 현재 프로토콜 지원을
  입증하지 않습니다.
- **검색 도구를 찾을 수 없음:** 선택한 서버가 다음을 제공하는지 확인하세요
  `microsoft_docs_search`모든 MCP 서버가 이 도구를 제공하는 것은 아닙니다.
- **로컬 stdio 검색 시간 초과:** Python 3.13.14를 사용하는 Windows에서
  `mcp==2.3.0`기본 데모는 실행 중 시간 초과가 발생했습니다. `server/discover` 하나의
  환경에서는 다음을 설정하면 `$env:PYTHONUNBUFFERED = "1"` PowerShell에서 일부 stdio 호출이 성공했지만
  해당 환경에서 모든 시간 초과가 해결되지는 않았습니다.
  호출이 계속 실패하면 다음을 사용하세요: [루프백 HTTP 서버](#start-the-offline-server) 대신
  사용하세요. 다른 구성에서는 결과가 다를 수 있습니다.

## 최신 원격 서버

다음을 사용해 원하는 최신 엔드포인트를 선택하세요 `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

위의 [오프라인 서버](#start-the-offline-server) 는 한 가지 예입니다. 다음을 유지하세요.
루프백에 바인딩된 상태로 두세요. 인증은 없습니다.

클라이언트는 다음을 사용합니다 **MCP 2026-07-28** 를 명시적으로 사용합니다. 클라이언트는 `server/discover`,
서버의 정보를 검증하고 `supportedVersions`그 결과를 채택한 뒤 도구를 나열하고
그런 다음 호출합니다 `microsoft_docs_search`SDK의 날짜 모드만으로도 검색을 로컬에서 초기화할 수 있으므로
서버를 확인할 때는 명시적인 `send_discover` 설정이 중요합니다.
최신 `initialize` 핸드셰이크는 없습니다. SDK가 요청별 메타데이터와
HTTP 라우팅 헤더를 제공합니다. 여기에는 도구 호출 시 사용되는 `Mcp-Method` 및 `Mcp-Name` 가 포함됩니다.

검색이 거부되면 프로세스가 0이 아닌 종료 코드로 실패합니다. 클라이언트는 자동으로
이전 버전으로 전환하지 않습니다. 텍스트 콘텐츠가 JSON이라고 가정하지 않으며, 구조화된 결과만 있는 경우 직렬화합니다. 도구 오류, 빈 결과, 지원되지 않는 비텍스트
콘텐츠는 성공적인 학습 계획으로 처리되지 않고 명시적으로 실패합니다.
콘텐츠는 성공적인 학습 계획으로 처리되지 않고 명시적으로 실패합니다.

## Microsoft Learn: 명시적 레거시 상호 운용성

에 **2026년 12월 3일**, 에 대한 실제 SDK 요청은
`https://learn.microsoft.com/api/mcp` 다음을 반환했습니다
`Method 'server/discover' is not available.` 실시간 검색과 2주 계획은
명시적 레거시 상호 운용성으로 협상했을 때만 성공했습니다. **2025-06-18**.
이는 외부 서비스가 MCP 2026-07-28을 지원한다는 증거가 아닙니다.

의 [12월 5일 와이어 관찰 기록에는](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
최신 검색 오류와 별도의 레거시 핸드셰이크/카탈로그
목록이 그대로 남아 있습니다. 이 기록에서도 도구를 호출하지 않은 채 2025-06-18이 관찰되었습니다. 이러한 날짜가 명시된
캡처는 12월 3일 관찰 기록을 대체하는 것이 아니라 보완합니다.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

읽기 전용 네트워크 호출입니다. `--legacy-server` 실제로 협상된 리비전을 stderr에 출력하며
명시적으로 선택한 엔드포인트가 필요합니다. 이전 외부 서버를 시험하려는 경우에만 사용하고,
최신 지원을 인증하는 용도로 사용하지 마세요.
공급자가 업그레이드하면 플래그를 제거하고 엄격한 검색 검사를 다시 실행하세요.
이 Learn 쿼리에는 API 키나 Azure 계정이 필요하지 않습니다.

## 재현 가능한 오프라인 검증

이 샘플의 요구 사항을 설치한 후 리포지토리 루트에서 다음을 실행합니다:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

테스트는 실제 `MCPServer` 인스턴스를 시작하고, 설치된 `Client`를 사용하며
문서 공급자 출력만 주입합니다. HTTP 테스트는 루프백을 통해 실제로 전송된 요청, 즉 검색, 도구 목록
호출, 버전 메타데이터,/및 초기화 핸드셰이크나 세션
`Mcp-Method`, `Mcp-Name`헤더가 없는지 검사합니다.
또한 CLI 하위 프로세스, 기본 stdio, 주별 콘텐츠, 입력 제한, 오류 전파도 테스트합니다.
클라우드 서비스에는 연결하지 않습니다.

오프라인 테스트는 VS Code, 인증이 필요한 공급자 또는
타사 클라우드 배포가 대상 리비전을 지원한다는 점을 입증하지 않습니다.

## 시나리오 3: 편집기 내 문서

네이티브 Copilot 설정은 다음을 참조하세요. `mcpServers` 예시는
[편집기 내 안내](../scenario3/README.md)에 있습니다. 함께 제공되는
[구성 파일](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) 은 편집기에서 관리하는 `servers`
형식을 사용하며, 기존 로컬 하네스와의 호환성만을 위한 것입니다. 네이티브
워크스페이스 루트의 `.mcp.json`형식으로 사용하지 마세요. VS Code는 자체 프로토콜 호환성을 처리하므로
구성만으로 대상 리비전 지원을 확인할 수는 없습니다.

## 출처

- [v2.3.0의 공식 Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [클라이언트 구현](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [세션 검색 구현](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [MCP 2026-07-28 버전 관리](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Microsoft Learn MCP 서버](https://github.com/MicrosoftDocs/mcp)

## 다음 단계

다시 [사례 연구](../../README.md#check-your-understanding) 로 돌아가
로컬 검색과 원격 검색을 비교하거나 선택 사항인 [VS Code 분기를 사용해 보세요.](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->