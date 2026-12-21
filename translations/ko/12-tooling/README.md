# MCP 도구

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 마지막 단계: 더 깊이 알아보기

**이전:** [MCP 데이터베이스 및 RAG 실습](../11-MCPServerHandsOnLabs/README.md)

**수준:** 중급. **소요 시간:** 이 개요와
리소스를 살펴보는 데 20~40분이 걸립니다. 설치, 다운로드, 클라우드 프로비저닝 시간은 제외됩니다.

데이터베이스 및 RAG 실습을 마친 후, 이 선택형 마지막 단계를 통해 MCP 서버를
호스트 애플리케이션에 연결해 보세요. 호스트 애플리케이션은
AI 에이전트에서 서버 도구를 사용할 수 있도록 하는 프로그램입니다. 여기 연습을 하는 데
Azure 배포나 실행 중인 데이터베이스는 필요하지 않습니다.

이미 클라이언트, 서버, 도구, 안전한 도구 사용에 대해
[핵심 개념](../01-CoreConcepts/README.md) 및
[보안](../02-Security/README.md)을 통해 배웠어야 합니다. 다음 용어 중 익숙하지 않은 것이 있다면
먼저 해당 모듈을 복습하세요.

## 다음 단계 선택하기

1. 따라 해 보세요: [GitHub Copilot 앱에서 MCP 서버 사용하기](./01-copilot-app/README.md)
   공개 문서 서버와 로컬 계산기를 연결한 다음,
   실제 도구 결과를 살펴보세요. 설정 시간은 제외하고 45~90분 정도 걸립니다.
2. 호스트와 서버의 동작을 현재 사양과 비교해 보세요. 도구 호출에
   성공했다고 해서 어떤 프로토콜 버전이 사용되었는지 입증되는 것은 아닙니다.
3. 아래 리소스를 활용해 업무와 관련된 서버를 살펴보세요. 연결하기 전에
   게시자, 권한, 보안 지침을 검토하세요.

## 이해도 확인

계속하기 전에 AI의 답변과 도구
결과의 차이를 설명해 보세요. 서버를 호출하지 않고도 답변을 생성할 수 있지만, 도구 결과는
서버가 호출되고 데이터가 반환되었음을 보여 줍니다.

## 공식 MCP 리소스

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

- **Azure AI Discord**: [전문가의 지원을 받으려면 참여하세요](https://discord.com/invite/ByRwuEEgH4)
- **MCP 커뮤니티**: [더 폭넓은 MCP 토론에 참여하세요](https://modelcontextprotocol.io/community/communication)

## 여정을 마무리하세요

따라 해 본 후 MCP로 개선하고 싶은 작업을 선택하고, 연결하기 전에
필요한 최소한의 도구와 데이터를 파악하고 권한을 검토하세요.
서버를 연결하세요. 다시 살펴보려면 [커리큘럼 홈](../README.md) 으로 돌아가 주제를 복습하거나
위 커뮤니티에서 배운 내용을 공유하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->