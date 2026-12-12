# MCP 도구 활용

이 강의는 다음을 기준으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 마지막 단계: 더 나아가기

**이전:** [MCP 데이터베이스 및 RAG 실습](../11-MCPServerHandsOnLabs/README.md)

**수준:** 중급. **소요 시간:** 이 개요와
자료를 살펴보는 데 20~40분이 걸립니다. 설치, 다운로드 및 클라우드 프로비저닝 시간은 제외됩니다.

데이터베이스 및 RAG 실습을 마친 후 MCP를
호스트 애플리케이션에 연결하는 선택적 마지막 단계로 활용하세요. 호스트 애플리케이션은
AI 에이전트가 서버 도구를 사용할 수 있게 하는 프로그램입니다. 여기의 연습에는
Azure 배포나 실행 중인 데이터베이스가 필요하지 않습니다.

클라이언트, 서버, 도구 및 안전한 도구 사용에 대해 이미 다음 자료에서 배웠으므로:
[핵심 개념](../01-CoreConcepts/README.md) 및
[보안](../02-Security/README.md).
이 용어들이 익숙하지 않다면 먼저 해당 모듈을 복습하세요.

## 다음 단계 선택

1. 다음 안내를 따라 해 보세요: [GitHub Copilot 앱에서 MCP 서버 사용하기](./01-copilot-app/README.md)
   공개 문서 서버와 로컬 계산기를 연결한 다음
   실제 도구 결과를 살펴보세요. 설정 시간을 제외하면 안내를 완료하는 데 45~90분이 걸립니다.
2. 호스트와 서버의 동작을 현재 사양과 비교해 보세요. 도구 호출이
   성공했다고 해서 어떤 프로토콜 버전이 사용되었는지 알 수 있는 것은 아닙니다.
3. 아래 자료를 활용해 업무와 관련된 서버를 살펴보세요. 연결하기 전에
   게시자, 권한 및 보안 지침을 검토하세요.

## 이해도 확인

계속하기 전에 AI의 답변과 도구
결과의 차이를 설명해 보세요. 서버를 호출하지 않고도 답변을 생성할 수 있지만, 도구 결과는
서버가 호출되고 그 반환 데이터가 표시된 것입니다.

## MCP 공식 자료

- 📘 [MCP 문서](https://modelcontextprotocol.io/) –
  자세한 튜토리얼 및 사용자 가이드
- 📜 [MCP 사양 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
  프로토콜 아키텍처 및 기술 참고 자료
- 🧑‍💻 [MCP GitHub 조직](https://github.com/modelcontextprotocol) –
  오픈 소스 SDK, 도구 및 코드 샘플
- 🌐 [MCP 커뮤니티](https://modelcontextprotocol.io/community/communication) –
  토론에 참여하고 커뮤니티에 기여하세요
- 🔒 [MCP Azure 보안 가이드](https://microsoft.github.io/mcp-azure-security-guide/mcp/)
  보안 모범 사례 및 위험 완화 방법

## 커뮤니티 및 지원

### 도움받기

- **Azure AI Discord**: [전문가 지원을 받으려면 참여하세요](https://discord.com/invite/ByRwuEEgH4)
- **MCP 커뮤니티**: [더 폭넓은 MCP 토론에 참여하세요](https://modelcontextprotocol.io/community/communication)

## 여정을 마무리하세요

안내를 따라 한 후, MCP로 개선하고 싶은 작업을 선택하고 필요한 최소한의
도구와 데이터를 파악한 다음, 서버에 연결하기 전에 권한을 검토하세요.
그런 다음 [커리큘럼 홈](../README.md) 으로 돌아가 주제를 다시 살펴보거나
위 커뮤니티에서 배운 내용을 공유하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->