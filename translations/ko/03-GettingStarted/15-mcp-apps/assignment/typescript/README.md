# 가위바위보 앱 과제

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이는 stdio 스타터이며, 다른 프로젝트에 복사해 넣을 파일 모음이 아닙니다.

## 학습 내용

MCP 앱에서 도구 결과 표시를 확장합니다.

## 사전 요구 사항

다음 [MCP Apps 강의](../../README.md) 을 복습하고 Node.js 26.14.0 LTS를 사용하세요
전체 저장소를 복제한 상태에서.

## 빌드 및 실행

이 디렉터리에서:

```sh
cd my-app
npm ci
npm run build
```

에서 `my-app`, 최신 MCP Apps 지원 호스트가 서버를 시작하도록 구성하고
을 사용해 `node --import tsx main.ts`, 또는 Inspector를 사용해 서버를 시작하고 호출하세요:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

결과에는 승리, 패배 또는 무승부가 표시되며, 서버의 선택은 무작위입니다.
호스트 또는 Inspector는 표준 입력 및 출력을 통해 서버를 시작합니다
(stdio), 따라서 해당 연결에 대해 별도의 `npm start` 를 실행하지 마세요.

## 앱 확장하기

이 `play-rps` 도구는 번들로 제공되는 `ui://get-time/mcp-app.html` 리소스에 연결됩니다.
에서 결과 표시를 확장한 다음 `src/mcp-app.ts`를 다시 빌드하세요. 다음
[전체 HTTP 예제](../../code/typescript/README.md) 를 사용해
데스크톱 stdio 호스트를 구성하는 대신 포함된 브라우저 호스트에 연결하세요.

## 문제 해결

UI 리소스를 로드할 수 없다면 `my-app` 에서 HTML을 생성하도록 다시 빌드하세요.
레지스트리에서 Inspector를 설치할 수 없다면 다음을 참조하세요:
[소스 빌드 대안](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## 이해도 확인

이 stdio 스타터에는 브라우저 호스트가 포함되어 있나요? 아닙니다. 링크된 HTTP
예제와 해당 호스트를 사용해 브라우저에서 테스트하세요.

## 요약

호스트는 다음에 연결된 앱 리소스를 렌더링합니다 `play-rps` 도구

## 다음 단계

변경 사항을 다음과 비교해 보세요 [전체 HTTP 예제](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->