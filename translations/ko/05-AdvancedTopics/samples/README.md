# 실행 가능한 고급 MCP 예제

이 예제는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
사용 버전: Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, 및
`azure-ai-ml` **1.35.2**, 전체 버전 고정 목록은
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). 테스트에서는 `pytest` **9.2.0**.
다중 왕복 요청 (MRTR) 서버가 입력을 요청한 뒤 클라이언트가
응답을 사용해 작업을 재시도하도록 합니다.

다음을 따라 [모듈 설정](../README.md#run-and-validate) 을 완료하고 활성화하세요
가상 환경. 다음 경로에서 `05-AdvancedTopics`실행하세요:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| 소스 | 강의 | 외부 서비스 |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) 및 [클라이언트](../../../../05-AdvancedTopics/samples/advanced_client.py) | 컨텍스트 핸들, 라우팅, 미디어, 진행률, 리소스, 프롬프트, MRTR | 없음; 공개된 합성 픽스처 |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | 상태 비저장 Streamable HTTP, Host/Origin 검사 | 없음; 로컬에서만 수행하는 인증 없는 산술 연산 |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | 제한된 스트림 어댑터 및 정리 | 없음; 프로세스 내 SDK 큐 |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Sampling을 직접 대체하는 공급자 | 구성된 Foundry 모델 배포 |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | 검토된 Azure ML 작업 및 등록된 모델 도구 | 구성된 작업 영역, 작업 및 모델 |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | 공유 MCP 증거를 바탕으로 토론하는 두 명의 에이전트와 심판 | 주입된 공급자 클라이언트 |
| [검색 서버](../../../../05-AdvancedTopics/web-search-mcp/server.py) | SerpAPI 도구 네 개 | 실시간 실행에 필요한 SerpAPI 키 |
| [Foundry 브리지](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | 최신 MCP를 통한 승인된 에이전트 함수 호출 | 구성된 Foundry 프로젝트 |

테스트에서는 유료/클라우드 공급자를 경계에서 모의하며, 운영 환경의
대체 경로는 모의하지 않습니다. 로컬 테스트는 실제 Azure/Foundry, SerpAPI 또는
분산 브로커를 시험하지 않습니다. 이를 사용하려면 프로비저닝된 리소스와 자격 증명이 필요합니다. 로컬 테스트 통과는
클라우드 권한 부여나 용량을 보장하지 않습니다.

컨텍스트 서버의 ID는 실행을 시작한 OS 사용자에 연결되며,
로컬 stdio에서만 사용하기에 적합합니다. 공유 HTTP 서비스로 노출하지 마세요. 보호된 원격 리소스에는
[OAuth 예제](../mcp-oauth2-demo/README.md) 와
[보안 지침](../mcp-security/README.md) 을 사용하세요.

기반이 되는 SDK API는 다음을 참조하세요:
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry 함수 호출](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
및 [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

다시 [모듈 색인](../README.md) 으로 돌아가 강의와 해당 연습을 선택하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->