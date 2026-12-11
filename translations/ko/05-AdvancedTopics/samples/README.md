# 실행 가능한 고급 MCP 예제

이 샘플은 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python을 사용하세요 **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, 그리고
`azure-ai-ml` **1.35.2**, 의 전체 버전 고정은
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt)에 지정되어 있습니다. 테스트에서는 `pytest` **9.2.0**.
다중 왕복 요청 ((MRTR)은) 서버가 입력을 요청하고 클라이언트가
그 응답을 사용해 작업을 재시도하도록 합니다.

다음 안내에 따라 [모듈 설정](../README.md#run-and-validate) 을 따라
가상 환경을 만들고 활성화하세요. 다음 위치에서 `05-AdvancedTopics`을 실행하세요:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| 소스 | 강의 | 외부 서비스 |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) 및 [클라이언트](../../../../05-AdvancedTopics/samples/advanced_client.py) | 컨텍스트 핸들, 라우팅, 미디어, 진행 상황, 리소스, 프롬프트, MRTR | 없음; 공개된 합성 픽스처 |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | 상태 비저장 Streamable HTTP, Host/Origin 검사 | 없음; 산술 연산만 수행, 로컬 및 인증 없음 |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | 제한된 스트림 어댑터 및 정리 | 없음; 프로세스 내 SDK 큐 |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Sampling을 직접 대체하는 프로바이더 | 구성된 Foundry 모델 배포 |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | 검토된 Azure ML 작업 및 등록 모델 도구 | 구성된 작업 영역, 작업 및 모델 |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | 공유 MCP 증거를 바탕으로 토론하는 두 명의 대립 에이전트와 판정자 | 주입된 프로바이더 클라이언트 |
| [검색 서버](../../../../05-AdvancedTopics/web-search-mcp/server.py) | SerpAPI 도구 4개 | 실시간 실행을 위한 SerpAPI 키 |
| [Foundry 브리지](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | 최신 MCP를 통한 승인된 에이전트 함수 호출 | 구성된 Foundry 프로젝트 |

테스트에서는 유료/클라우드 공급자를 경계에서 모의 처리하며, 프로덕션
대체 수단으로는 사용하지 않습니다. 로컬 테스트는 실제 Azure/Foundry, SerpAPI 또는
분산 브로커를 테스트하지 않습니다. 이를 위해서는 프로비저닝된 리소스와 자격 증명이 필요합니다. 로컬 테스트를 통과했다고 해서
클라우드 권한이나 용량이 확보되었다고 할 수는 없습니다.

컨텍스트 서버의 ID 바인딩은 실행을 시작한 OS 사용자이므로
로컬 stdio에만 적합합니다. 이를 공유 HTTP 서비스로 노출하지 마세요. 보호된 원격 리소스에는
[OAuth 예제](../mcp-oauth2-demo/README.md) 및
[보안 안내](../mcp-security/README.md) 를 사용하세요.

기반 SDK API에 대해서는
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry 함수 호출](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
및 [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

돌아가려면 [모듈 색인](../README.md) 에서 강의와 해당 연습 문제를 선택하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->