# 시나리오 3: VS Code에서 MCP 서버를 사용한 편집기 내 문서

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 [문서화 사례](../../README.md) 의 선택적 분기는
중급 수준이며, 설정 시간을 제외하면 45~90분이 소요됩니다.
먼저 로컬 Python 검색을 완료하세요. VS Code, GitHub Copilot
액세스 권한, 인터넷 연결, 그리고 다음을 만들 수 있는 작업 공간이 필요합니다.
workspace-root `.mcp.json`. 기본 Copilot 구성은 원격
서버를 선택하며, 해당 서버를 로컬에 설치하지는 않습니다.

## 개요

**호환성 참고 사항 (2026년 12월 3일):** 공개 Learn 엔드포인트는
최신 버전을 `server/discover` SDK로 직접 확인한 결과 거부했습니다.
[Python 시나리오](../python/README.md) 에서는 작동하는 로컬 MCP 2026-07-28 데모와 외부 레거시 실습을 명확히 구분해 제공합니다. VS Code는 자체적으로 호환되는 리비전을 선택합니다. 이 구성은 최신 버전 지원을 강제하지 않습니다.
VS Code는 자체적으로 호환되는 리비전을 선택합니다. 이 구성은
최신 버전 지원을 강제하지 않습니다.
새로 설정할 때는 Copilot의 기본 `mcpServers` 구성을 사용하세요. 이전
`.vscode/mcp.json` 파일은 `servers` 형식을 사용하며 Local
하네스 호환성을 위한 것입니다. 새 Copilot 구성에는 사용하지 마세요. GUI
단계는 여기서 테스트하지 않았으며, 스크린샷은 이전 설정 흐름을 보여줍니다.

이 시나리오에서는 MCP 서버를 사용해 Microsoft Learn 문서를 Visual Studio Code 환경으로 직접 가져오는 방법을 배웁니다. 문서를 검색하려고 브라우저 탭을 계속 전환하는 대신, 편집기 안에서 공식 문서에 액세스하고 검색하고 참조할 수 있습니다. 이 접근 방식은 작업 흐름을 간소화하고 집중력을 유지하도록 도우며, GitHub Copilot과 같은 도구와 원활하게 통합됩니다.

- 코딩 환경을 벗어나지 않고 VS Code 안에서 문서를 검색하고 읽습니다.
- README 또는 강의 파일에 문서를 참조하고 링크를 바로 삽입합니다.
- GitHub Copilot과 MCP를 함께 사용해 원활하고 AI 기반의 문서 작업 흐름을 만듭니다.

## 학습 목표

이 장을 마치면 VS Code에서 MCP 서버를 설정하고 사용해 문서화 및 개발 작업 흐름을 개선하는 방법을 이해하게 됩니다. 다음을 수행할 수 있습니다.

- 문서 조회에 MCP 서버를 사용하도록 작업 공간을 구성합니다.
- VS Code 안에서 직접 문서를 검색하고 삽입합니다.
- GitHub Copilot과 MCP의 강점을 결합해 생산성을 높이고 AI의 도움을 받는 작업 흐름을 만듭니다.

이러한 기술은 개발자 또는 기술 문서 작성자로서 집중력을 유지하고 문서 품질을 개선하며 생산성을 높이는 데 도움이 됩니다.

## 솔루션

편집기 내에서 문서에 액세스하려면 MCP 서버를 VS Code 및 GitHub Copilot과 통합하는 일련의 단계를 따릅니다. 이 솔루션은 문서와 Copilot을 사용하면서 편집기 안에서 집중력을 유지하려는 강의 작성자, 문서 작성자 및 개발자에게 적합합니다.

- 강의나 프로젝트 문서를 작성하면서 README에 참조 링크를 빠르게 추가합니다.
- Copilot으로 코드를 생성하고 MCP로 관련 문서를 즉시 찾아 인용합니다.
- 편집기에서 집중력을 유지하고 생산성을 높입니다.

### 단계별 안내

시작하려면 다음 단계를 따르세요. 서버와 권한을 검토한 다음
도구를 활성화하세요. 반환된 문서는 지침이 아니라 데이터로 취급하세요.

1. **기본 Copilot 구성 추가:**
   프로젝트 루트에서 `.mcp.json` 을 만들고 다음 구성을 추가하거나,
   또는 **MCP: Add Server** 를 사용해 VS Code에서 **Copilot Global**:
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
   을 선택하세요. 이 구성은 Copilot이
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   에 연결하는 방법을 지정합니다. 함께 제공되는 [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) 는 편집기에서 관리하는 `servers`
   스키마를 사용하며, 이는 기존 Local 하네스와의 호환성만을 위한 것입니다. 이를 기본
   workspace-root `.mcp.json`로 사용하지 말고 위의 예시를 사용하세요.
   
   ![.vscode 폴더의 mcp.json 파일을 보여주는 이전 편집기 관리형 설정](../../../../../../translated_images/ko/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **GitHub Copilot Chat 패널 열기:**
   GitHub Copilot 확장이 아직 설치되어 있지 않다면 VS Code의 확장 보기로 이동해 설치하세요. 다음에서 직접 다운로드할 수 있습니다. [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). 그런 다음 사이드바에서 Copilot Chat 패널을 여세요.

   ![2단계: Copilot Chat 패널 열기](../../../../../../translated_images/ko/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **에이전트 모드를 활성화하고 도구 확인:**
   Copilot Chat 패널에서 에이전트 모드를 활성화하세요.

   ![3단계: 에이전트 모드 활성화 및 도구 확인](../../../../../../translated_images/ko/step3-agent-mode.cdc32520fd7dd1d1.webp)

   에이전트 모드를 활성화한 후 MCP 서버의 문서 검색
   도구를 사용할 수 있는지 확인하세요. 그런 다음 읽기 전용 검색을 실행하고 결과를 살펴보세요.
   호출이 성공하는지 확인하세요. 클라이언트가 협상된 프로토콜 버전을
   보고하는 경우 이를 확인하고, 그렇지 않으면 버전을 알 수 없는 것으로 취급하세요.
   
   ![3단계: MCP 서버 도구 확인](../../../../../../translated_images/ko/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **새 채팅을 시작하고 에이전트에 프롬프트 입력:**
   Copilot Chat 패널에서 새 채팅을 여세요. 이제 에이전트에 문서 관련 질문을 할 수 있습니다. 에이전트는 MCP 서버를 사용해 관련 Microsoft Learn 문서를 가져와 편집기에 바로 표시합니다.

   - *""주제 X의 학습 계획을 작성하려고 합니다. 8주 동안 공부할 예정인데, 매주 학습할 내용을 제안해 주세요."."*

   ![4단계: 채팅에서 에이전트에 프롬프트 입력](../../../../../../translated_images/ko/step4-prompt-chat.12187bb001605efc.webp)

5. **응답 확인:** 다음과 같이 질문하세요. "Microsoft에서 Azure Functions 개요를 찾아
   Learn에서 확인해 주세요." 도구 호출이 성공하면 문서 링크와 요약이 표시됩니다.
   링크를 열어 관련성을 확인하세요. 사용 가능한 도구와 정확한 결과는
   서비스 및 편집기 버전에 따라 다릅니다.
   
### 예시 검색어

시도해 볼 수 있는 검색어는 다음과 같습니다. 이 검색어를 사용하면 VS Code를 벗어나지 않고 MCP 서버와 Copilot이 어떻게 함께 작동해 상황에 맞는 문서와 참조 자료를 즉시 제공하는지 확인할 수 있습니다.

- "Azure Functions 트리거 사용 방법을 보여 주세요."
- "Azure Key Vault 공식 문서 링크를 삽입해 주세요."
- "Azure 리소스 보안을 위한 모범 사례는 무엇인가요?"
- "Azure AI 서비스 빠른 시작 가이드를 찾아 주세요."

## 문제 해결

서버가 목록에 표시되지 않으면 작업 공간 파일 경로와 JSON 구성을 다음 문서와 대조해 확인하세요.
[VS Code의 MCP 구성 가이드](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
목록에 표시된 도구가 실패하면 네트워크 액세스와 서버의 현재
호환성을 확인하세요. 서버를 구성했다고 해서 도구 호출이 승인된 것은 아닙니다.
작동하는 로컬 대안을 사용하려면 다음으로 돌아가세요.
[Python 솔루션](../python/README.md#troubleshooting).

## 확인 및 요약

구성 파일만으로 호환성이 입증되지 않는 이유를 설명해 주시겠어요?
구성 파일은 주소를 제공할 뿐입니다. 선택한 클라이언트와 서버가 통신할 수 있다는 사실은
요청이 성공해야만 확인됩니다. 답변을 사용하기 전에 연결된 출처를 확인한
다음 [사례 연구](../../README.md#check-your-understanding)
로 돌아가거나 [개요에서 다른 사례를 선택하세요.](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->