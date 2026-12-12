# 시나리오 3: VS Code에서 MCP 서버를 사용하는 편집기 내 문서

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 [문서화 사례](../../README.md) 의 선택적 분기
는 중급 수준이며, 설정 시간을 제외하고 45~90분이 소요됩니다.
먼저 로컬 Python 검색을 완료하세요. VS Code, GitHub Copilot
액세스 권한, 인터넷 연결, 그리고 다음을 만들 수 있는 작업 영역이 필요합니다.
workspace-root `.mcp.json`입니다. 기본 Copilot 구성은 원격
서버를 선택하며, 해당 서버를 로컬에 설치하지는 않습니다.

## 개요

**호환성 참고 사항 (2026년 12월 3일):** 공개 Learn 엔드포인트는
최신 규격 `server/discover` 을 직접 SDK로 확인했을 때 요청을 거부했습니다. 반면
[Python 시나리오](../python/README.md) 에서는 작동하는 로컬 MCP 2026-07-28
데모와 외부 레거시 연습임을 명시한 예제를 제공합니다. VS Code는 자체적으로
호환되는 버전을 선택하며, 이 구성은 최신 규격 지원을 강제하지 않습니다.
새 설정에는 Copilot의 기본 `mcpServers` 구성을 사용하세요. 이전
`.vscode/mcp.json` 파일은 편집기가 관리하는 `servers` 형식을 사용해 Local
하네스와의 호환성을 유지합니다. 새 Copilot 구성에는 사용하지 마세요. GUI
단계는 여기서 테스트하지 않았으며, 스크린샷은 이전 설정 흐름을 보여 줍니다.

이 시나리오에서는 MCP 서버를 사용해 Microsoft Learn Docs를 Visual Studio Code 환경으로 바로 가져오는 방법을 알아봅니다. 문서를 검색하기 위해 브라우저 탭을 계속 전환하는 대신, 편집기 안에서 바로 공식 문서에 액세스하고 검색하며 참조할 수 있습니다. 이 방법은 작업 흐름을 간소화하고, 집중력을 유지하며, GitHub Copilot과 같은 도구와 원활하게 통합할 수 있도록 합니다.

- 코딩 환경을 벗어나지 않고 VS Code 안에서 문서를 검색하고 읽습니다.
- 문서를 참조하고 README나 강의 파일에 링크를 바로 삽입합니다.
- GitHub Copilot과 MCP를 함께 사용해 원활한 AI 기반 문서 작업 흐름을 만듭니다.

## 학습 목표

이 장을 마치면 VS Code에서 MCP 서버를 설정하고 사용하여 문서 작업과 개발 작업 흐름을 개선하는 방법을 이해하게 됩니다. 다음을 수행할 수 있습니다.

- 문서 검색에 MCP 서버를 사용하도록 작업 영역을 구성합니다.
- VS Code 안에서 바로 문서를 검색하고 삽입합니다.
- GitHub Copilot과 MCP를 결합해 생산성을 높이고 AI의 도움을 받는 작업 흐름을 만듭니다.

이러한 기술은 개발자나 기술 문서 작성자로서 집중력을 유지하고, 문서의 품질을 높이며, 생산성을 향상하는 데 도움이 됩니다.

## 해결 방법

편집기 내에서 문서에 액세스하려면 MCP 서버를 VS Code 및 GitHub Copilot과 통합하는 일련의 단계를 수행합니다. 이 해결 방법은 문서와 Copilot을 사용하면서 편집기에 집중하고 싶은 강의 작성자, 문서 작성자, 개발자에게 적합합니다.

- 강의나 프로젝트 문서를 작성하면서 README에 참조 링크를 빠르게 추가합니다.
- Copilot으로 코드를 생성하고 MCP로 관련 문서를 즉시 찾아 인용합니다.
- 편집기에 집중하고 생산성을 높입니다.

### 단계별 가이드

시작하려면 다음 단계를 따르세요. 서버와 권한을 검토한 후
도구를 활성화하고, 반환된 문서는 지침이 아닌 데이터로 취급하세요.

1. **기본 Copilot 구성 추가:**
   프로젝트 루트에 `.mcp.json` 을(를) 만들고 다음 구성을 추가하거나,
   또는 **MCP: Add Server** 를 VS Code에서 사용한 다음 **Copilot Global**:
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
   을 선택합니다. 이 구성은 Copilot에 다음 항목에 연결하는 방법을 알려 줍니다.
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   함께 제공되는 [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) 은(는) 편집기에서 관리하는 `servers`
   스키마를 사용하며, 기존 Local 하네스와의 호환성만을 위한 것입니다. 이를 기본
   workspace-root `.mcp.json`로 복사하지 말고, 대신 위 예제를 사용하세요.
   
   ![.vscode 폴더에 mcp.json 파일이 있는 이전 편집기 관리 방식의 설정](../../../../../../translated_images/ko/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **GitHub Copilot Chat 패널 열기:**
   GitHub Copilot 확장이 아직 설치되어 있지 않다면 VS Code의 확장 보기로 이동해 설치하세요. 다음에서 바로 다운로드할 수 있습니다. [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). 그런 다음 사이드바에서 Copilot Chat 패널을 엽니다.

   ![2단계: Copilot Chat 패널 열기](../../../../../../translated_images/ko/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **에이전트 모드를 활성화하고 도구 확인:**
   Copilot Chat 패널에서 에이전트 모드를 활성화합니다.

   ![3단계: 에이전트 모드 활성화 및 도구 확인](../../../../../../translated_images/ko/step3-agent-mode.cdc32520fd7dd1d1.webp)

   에이전트 모드를 활성화한 후 MCP 서버의 문서 검색
   도구를 사용할 수 있는지 확인합니다. 그런 다음 읽기 전용 검색을 호출하고 출력을 살펴봅니다.
   호출이 성공하는지 확인합니다. 클라이언트가 협상된 프로토콜 버전을
   보고하는 경우 확인하고, 그렇지 않으면 버전을 알 수 없는 것으로 간주합니다.
   
   ![3단계: MCP 서버 도구 확인](../../../../../../translated_images/ko/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **새 채팅을 시작하고 에이전트에 프롬프트 입력:**
   Copilot Chat 패널에서 새 채팅을 엽니다. 이제 문서 관련 질문을 프롬프트로 입력할 수 있습니다. 에이전트는 MCP 서버를 사용해 관련 Microsoft Learn 문서를 가져와 편집기에 바로 표시합니다.

   - *"주제 X에 대한 학습 계획을 작성하려고 합니다. 8주 동안 공부할 예정인데, 매주 학습할 내용을 추천해 주세요."*

   ![4단계: 채팅에서 에이전트에 프롬프트 입력](../../../../../../translated_images/ko/step4-prompt-chat.12187bb001605efc.webp)

5. **응답 확인:** "Microsoft에서 Azure Functions 개요를 찾아 줘
   Learn."이라고 요청합니다. 도구 호출이 성공하면 문서 링크와 요약이 표시됩니다.
   링크를 열어 관련성을 확인하세요. 도구의 사용 가능 여부와 정확한 결과는
   서비스와 편집기 버전에 따라 달라집니다.
   
### 샘플 쿼리

다음은 시도해 볼 수 있는 쿼리 예시입니다. 이 쿼리를 통해 VS Code를 벗어나지 않고도 MCP 서버와 Copilot이 어떻게 함께 작동해 즉각적이고 맥락에 맞는 문서와 참조를 제공하는지 확인할 수 있습니다.

- "Azure Functions 트리거 사용 방법을 보여 줘."
- "Azure Key Vault 공식 문서 링크를 삽입해 줘."
- "Azure 리소스 보안을 위한 모범 사례는 무엇인가요?"
- "Azure AI 서비스 빠른 시작을 찾아 줘."

## 문제 해결

서버가 목록에 표시되지 않으면 작업 영역 파일 경로와 JSON을 다음 문서에 따라 확인하세요.
[VS Code의 MCP 구성 가이드](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
목록에 표시된 도구가 실패하면 네트워크 액세스와 서버의 현재
호환성을 확인하세요. 서버가 구성되어 있다고 해서 도구 호출이 수락된 것은 아닙니다.
작동하는 로컬 대안을 원한다면 다음으로 돌아가세요.
[Python 해결 방법](../python/README.md#troubleshooting).

## 확인 및 요약

구성 파일만으로 호환성이 입증되지 않는 이유를 설명해 주실 수 있나요?
구성 파일은 주소를 제공할 뿐이며, 요청이 성공해야만
선택한 클라이언트와 서버가 통신할 수 있음을 확인할 수 있습니다. 답변을 사용하기 전에 연결된 출처를 확인한 다음,
다음으로 돌아가세요. [사례 연구](../../README.md#check-your-understanding)
또는 [개요에서 다른 사례를 선택하세요.](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->