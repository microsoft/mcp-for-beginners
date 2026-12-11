# MCP 고급 주제

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python 예제는 다음을 사용합니다 **3.13.17** 및 공식 `mcp` SDK **2.3.0**.
OAuth 샘플은 Java **25.0.5.1+2**, Spring AI **2.1.0**, 및 MCP Java
SDK **2.2.0**. 참조하세요 [실행 가능한 샘플](./samples/README.md) 모든 공급자 버전 고정 정보는
및 [OAuth 설정](./mcp-oauth2-demo/README.md) Maven 및 Spring Boot 버전은 다음을 참조하세요.

[![고급 MCP: 안전하고 확장 가능하며 멀티모달인 AI 에이전트](../../../translated_images/ko/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

이미지를 선택해 강의 동영상을 시청하세요.

다중 모달 통합, 확장성, 보안 및 엔터프라이즈
Model Context Protocol의 통합을 살펴보고 (MCP) 애플리케이션에 적용해 보세요.

## 이 모듈의 위치

모듈 번호는 모든 강의를 읽는 순서를 나타내지 않습니다. 안내된 여정의 다음 두 시점에 이
색인으로 돌아오세요:

1. **3단계: 권한 부여.** 완료 [모듈 02 보안](../02-Security/README.md)
   및 [간단한 인증](../03-GettingStarted/11-simple-auth/README.md).
   그런 다음 다음을 차례로 학습하세요: [OAuth](./mcp-oauth2-demo/README.md) 및
   [Microsoft Entra ID](./mcp-security-entra/README.md)순서대로 진행하세요. 그런 다음
   으로 [테스트](../03-GettingStarted/08-testing/README.md) 및 배포로 돌아오세요.
2. **5단계: 고급 주제.** 이후 [모듈 09](../09-CaseStudy/README.md),
   여기로 돌아와 자신의 목표에 맞는 다른 강의를 선택하세요. 다음으로 시작하세요:
   [통합](./mcp-integration/README.md)또는 표에서 주제를 선택하세요.

OAuth 및 Entra 강의는 중급이고, 나머지 강의는 고급입니다.
예상 소요 시간은 **강의당 60~120분**, 설정, 다운로드
및 클라우드 프로비저닝 시간은 제외합니다. 이 색인은 탐색용이며, 강의 시간을 정해 두는 용도가 아닙니다.

## 개요

로컬 예제를 사용해 프로토콜 동작을 학습한 다음, 배포 전에 ID,
서비스 가용성 및 용량을 각각 평가하세요.

실행 가능한 강의에서는 초기화 핸드셰이크나 프로토콜 세션 없이 최신 검색 기능과 요청별 메타데이터를
사용합니다. 더 이상 사용되지 않는 Roots 및 Sampling
예제는 명시적 컨텍스트와 직접적인 공급자 호출로 대체되었습니다.
Tasks는 선택적 확장이며, 실험적 핵심 기능이 아닙니다.
여러 번의 왕복이 필요한 요청 (MRTR) 을 사용하면 서버가 추가 입력을 요청하고
클라이언트가 응답을 받아 작업을 재시도할 수 있습니다.

## 학습 목표

이 강의를 마치면 다음을 수행할 수 있습니다:

- MCP 프레임워크에서 멀티모달 기능 구현
- 수요가 높은 시나리오를 위한 확장 가능한 MCP 아키텍처 설계
- MCP의 보안 원칙에 부합하는 보안 모범 사례 적용
- MCP를 엔터프라이즈 AI 시스템 및 프레임워크와 통합
- 프로덕션 환경에서 성능과 안정성 최적화

## 강의 및 샘플 프로젝트

| 링크 | 제목 | 설명 |
| ------ | ------- | ------------- |
| [5.1 Azure와 통합](./mcp-integration/README.md) | Azure와 통합 | Azure에서 MCP 서버를 통합하는 방법을 알아봅니다 |
| [5.2 멀티모달 샘플](./mcp-multi-modality/README.md) | MCP 멀티모달 샘플 | 오디오, 이미지 및 멀티모달 응답 샘플 |
| [5.3 MCP OAuth2 샘플](./mcp-oauth2-demo/README.md) | OAuth2 데모 | 로컬 리소스에 바인딩된 권한 부여와 실제 MCP 도구를 사용합니다. Azure 배포에는 별도의 구성 및 검증이 필요합니다. |
| [5.4 명시적 컨텍스트](./mcp-root-contexts/README.md) | 명시적 컨텍스트 | 인수, 리소스 URI 및 서버가 발급한 권한 있는 핸들을 통해 컨텍스트 전달 |
| [5.5 라우팅](./mcp-routing/README.md) | 라우팅 | 다양한 라우팅 유형 알아보기 |
| [5.6 모델 직접 호출](./mcp-sampling/README.md) | 모델 직접 호출 | 더 이상 사용되지 않는 Sampling을 범위가 제한되고 명시적으로 구성된 공급자 호출로 대체 |
| [5.7 확장](./mcp-scaling/README.md) | 확장 | 확장에 대해 알아보기 |
| [5.8 보안](./mcp-security/README.md) | 보안 | MCP 서버 보안 유지 |
| [5.9 웹 검색 샘플](./web-search-mcp/README.md) | Web Search MCP | 실시간 웹, 뉴스, 제품 검색 및 Q&A를 위해 SerpAPI와 통합된 Python MCP 서버 및 클라이언트입니다. 다중 도구 오케스트레이션, 외부 API 통합 및 견고한 오류 처리를 보여 줍니다. |
| [5.10 실시간 스트리밍](./mcp-realtimestreaming/README.md) | 스트리밍 | 기업과 애플리케이션이 시의적절한 의사 결정을 위해 정보에 즉시 접근해야 하는 오늘날의 데이터 중심 세계에서 실시간 데이터 스트리밍은 필수 요소가 되었습니다. |
| [5.11 실시간 웹 검색](./mcp-realtimesearch/README.md) | 웹 검색 | 실시간 웹 검색에서 MCP가 AI 모델, 검색 엔진 및 애플리케이션 전반에 걸친 컨텍스트 관리의 표준화된 접근 방식을 제공해 실시간 웹 검색을 어떻게 혁신하는지 알아봅니다. |
| [5.12 Model Context Protocol 서버용 Entra ID 인증](./mcp-security-entra/README.md) | Entra ID 인증 | Microsoft Entra ID는 강력한 클라우드 기반 ID 및 액세스 관리 솔루션을 제공하여, 권한이 부여된 사용자와 애플리케이션만 MCP 서버와 상호 작용할 수 있도록 지원합니다. |
| [5.13 Microsoft Foundry 에이전트 통합](./mcp-foundry-agent-integration/README.md) | Microsoft Foundry 통합 | Model Context Protocol 서버를 Microsoft Foundry 에이전트와 통합하여 표준화된 외부 데이터 소스 연결을 통해 강력한 도구 오케스트레이션과 엔터프라이즈 AI 기능을 구현하는 방법을 알아봅니다. |
| [5.14 컨텍스트 엔지니어링](./mcp-contextengineering/README.md) | 컨텍스트 엔지니어링 | 컨텍스트 최적화, 동적 컨텍스트 관리, MCP 프레임워크 내 효과적인 프롬프트 엔지니어링 전략 등 MCP 서버를 위한 컨텍스트 엔지니어링 기법의 향후 가능성을 살펴봅니다. |
| [5.15 MCP 사용자 지정 전송](./mcp-transport/README.md) | 사용자 지정 전송 | 특수한 MCP 통신 시나리오를 위한 사용자 지정 전송 메커니즘을 구현하는 방법을 알아봅니다. |
| [5.16 프로토콜 기능 심층 분석](./mcp-protocol-features/README.md) | 프로토콜 기능 | 진행 알림, 요청 취소, 리소스 템플릿 및 오류 처리 패턴을 비롯한 고급 프로토콜 기능을 익힙니다. |
| [5.17 적대적 다중 에이전트 추론](./mcp-adversarial-agents/README.md) | 적대적 에이전트 | 서로 상반된 입장을 가진 두 에이전트가 단일 MCP 도구 집합을 공유하도록 하여, 구조화된 토론을 통해 환각을 포착하고, 예외 사례를 드러내며, 더욱 정확하게 보정된 결과를 도출합니다. |
| [5.18 Foundry Toolbox를 사용하는 호스팅 에이전트](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **선택 사항 – 클라우드 필요.** Microsoft Foundry toolbox에서 도구를 가져오고, 승인이 필요한 도구를 사용하기 전에 사용자에게 확인하며, toolbox 버전을 고정하고, 도구 검색을 사용하는 Python 또는 .NET 호스팅 에이전트를 구축합니다. Azure (유료 리소스). |
| [5.19 베타 확장](./mcp-beta-extensions/README.md) | 확장 | **선택 과목.** 수명 주기 단계와 날짜별로 Skills, Server Cards 및 Events를 비교한 다음 로컬 폴링 모드 Events 픽스처를 실행합니다. 이 중 필수 핵심 기능은 없습니다. |
| [5.20 Tasks 확장: 약속이 아닌 작업을 반환](./mcp-tasks/README.md) | 확장 | Beta Tasks 확장을 협상하고, 오래 걸리는 도구 호출을 위해 지속성 있는 작업 핸들을 반환한 다음, 폴링하고 입력을 제공합니다 `tasks/update`, 취소하고 재시작 후 다시 시작합니다. 명시적으로 선택하지 않으면 Tasks는 사용되지 않습니다. |
| [5.21 게이트웨이 정책: 게이트웨이가 실제로 전달하는 요청을 권한 부여](./mcp-gateway-policy/README.md) | 게이트웨이 | 라우팅 및 `Mcp-Param-*` 헤더와 본문이 일치하는지 확인하고, 토큰을 기반으로 권한을 부여하며, 필요한 경우 더 높은 권한 범위를 요구하고, W3C 추적 컨텍스트를 전파하며, 손실된 쓰기 작업을 안전하게 재시도합니다. Python 및 TypeScript를 사용하며, APIM 정책은 선택 사항입니다. |
| [5.22 엔터프라이즈 인증: 이 토큰은 누가 발급했으며 누구를 위한 것인가?](./mcp-enterprise-auth/README.md) | 엔터프라이즈 권한 부여 (선택 과목) | 로컬 발급자만 사용하여 발급자와 대상에 따라 사용자 위임, 클라이언트 자격 증명 및 Enterprise-Managed Authorization ID-JAG 교환을 비교합니다. Python, TypeScript. |
## 실행 및 검증

로컬 Python 예제의 경우 PowerShell에서 `05-AdvancedTopics` 를 열고
가상 환경을 만들고 활성화하세요:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

클라이언트는 선택한 프로토콜, 도구, 리소스 및 범위가 제한된
관찰 결과를 출력합니다. 테스트 명령은 통과/실패 요약을 보고합니다.
PowerShell 정책 때문에 활성화할 수 없는 경우 `.\.venv\Scripts\python.exe`
대신 `python` 을 각 명령에서 사용하세요. 종속성을 설치할 수 없다면
다시 실행하기 전에 Python 버전과 패키지 오류를 확인하세요.

Python 3.13.14를 사용하는 Windows에서는 검색 중 stdio 클라이언트와 오프라인 노트북의 시간이 초과되었습니다.
이 없어 `PYTHONUNBUFFERED=1`표시된 대로 설정하자
두 가지 모두 실행되었습니다. 근본 원인은 알려지지 않았으며, 이 해결 방법은 Python 3.13.17에서 다르게 작동할 수 있습니다. 검색이 계속 시간 초과되면
을 사용하세요.
프로세스 내 큐 실습을 수행하고, 성공한 실행으로 간주하지 말고 실패를 보고하세요.
성공한 실행으로 간주하지 말고 실패를 보고하세요.

이 [샘플 색인](./samples/README.md) 은 각 강의를 실행 가능한 소스 코드에 연결합니다.
테스트에서는 모의 클라우드/공급자 경계를 사용하는 실제 공식 MCP 클라이언트를 사용합니다.
이 [오프라인 노트북](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
은 클라우드 자격 증명이 필요하지 않습니다. 에이전트 통합에는 Python 브리지
와 오프라인 프로토콜 실습을 사용하세요.

**검증되지 않음:** 실제 Azure/Foundry, 외부 ID 공급자, SerpAPI
및 브로커 배포는 필요한 리소스와 자격 증명을 사용할 수 없어 여기서 테스트하지 않았습니다. 필요한 리소스와 자격 증명을 사용할 수 없어 테스트하지 않았습니다. 부하 특성은 측정하지 않았으므로
배포 환경에서 측정하세요.
배포 환경에서 측정하세요.
합성 로컬 데이터에는 명확한 표시가 있으며
프로덕션 대체용으로는 절대 사용되지 않습니다. 로컬 산술 HTTP 예제는 보안이 적용된 배포가 아닙니다.
보호된 전송에는 OAuth 샘플을 사용하고 현재
[권한 부여](./mcp-security/README.md) 요구 사항을 검토하세요.

## 추가 참고 자료

MCP 고급 주제에 관한 최신 정보는 다음을 참조하세요:

- [MCP 설명서](https://modelcontextprotocol.io/)
- [MCP 사양 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [GitHub 리포지토리](https://github.com/modelcontextprotocol)
- [국제 웹 보안 프로젝트 (OWASP) 위험][owasp] -
  보안 위험 및 완화 방법
- [Sherpa 보안 워크숍](https://azure-samples.github.io/sherpa/) -
  실습 보안 교육

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## 핵심 요점

- 멀티모달 MCP 구현은 텍스트 처리 이상의 AI 기능을 확장합니다
- 측정된 수평 및 수직 확장을 통해 엔터프라이즈 배포를 확장합니다
- 포괄적인 보안 조치는 데이터를 보호하고 적절한 액세스 제어를 보장합니다
- 명시적 경계를 통해 Azure OpenAI 및 Microsoft Foundry를 통합합니다
- 아키텍처를 최적화하고 리소스를 계획적으로 관리합니다

## 연습

특정 사용 사례에 대한 엔터프라이즈급 MCP 구현을 설계하세요:

1. 사용 사례의 멀티모달 요구 사항을 식별합니다
2. 민감한 데이터를 보호하는 데 필요한 보안 제어를 개괄적으로 설명합니다
3. 다양한 부하를 처리할 수 있는 확장 가능한 아키텍처를 설계합니다
4. 엔터프라이즈 AI 시스템과의 통합 지점을 계획합니다
5. 잠재적인 성능 병목 현상과 완화 전략을 문서화합니다

## 추가 리소스

- [Azure OpenAI 설명서](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Microsoft Foundry 설명서](https://learn.microsoft.com/azure/foundry/)

---

## 다음 단계

3단계에서는 [OAuth](./mcp-oauth2-demo/README.md)부터 시작하세요. 5단계에서는
다음으로 [통합](./mcp-integration/README.md) 부터 시작하거나 강의 표를 사용하세요
고급 주제를 선택하세요. 선택한 주제를 마친 후에는 다음으로 진행하세요:
[커뮤니티 기여](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->