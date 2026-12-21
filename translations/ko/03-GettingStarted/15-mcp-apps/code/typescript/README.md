# MCP 앱 샘플 실행

이 강의는 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

대화형 앱 인터페이스를 호환되는
호스트에 제공하는 로컬 MCP 서버를 실행합니다.

## 학습 내용

서버를 시작하고, 호스트를 연결한 다음, 도구 결과와 해당 인터페이스를 살펴봅니다.

## 사전 요구 사항

을 완료하고 [MCP Apps 강의](../../README.md), Node.js 26.14.0 LTS를 사용하고
전체 저장소를 복제한 상태에서 시작합니다. VS Code와 Copilot, 또는
포함된 기본 호스트와 브라우저가 필요합니다.

## 설치

1. 다음으로 이동합니다 *my-app* 폴더로
1. 실행합니다 `npm ci` 고정된 프런트엔드 및 백엔드 종속성을 설치합니다.

서버를 시작하기 전에 백엔드 선언과 프런트엔드 UI를 빌드합니다:

```sh
npm run build
```

빌드 과정에서 백엔드의 타입을 검사하고 UI 번들을 `dist/mcp-app.html`.
생성된 출력물은 커밋되지 않습니다. 다음을 실행하여 `npm test` UI 지원 호스트 없이 서버를 다시 빌드하고 실행해 봅니다.
서버

## 백엔드 실행

`npm start` 두 개의 프로세스를 실행합니다. Vite는 앱 UI를 변경 사항에 따라 다시 빌드하고, (`mcp-app.html`)
는 `tsx` 서버를 실행합니다 (`main.ts`)스크립트는
Windows에서도 작동합니다.

이 앱은 백엔드와 호스트, 두 부분으로 구성됩니다.

다음을 호출하여 백엔드를 시작합니다:

```sh
npm start
```

백엔드를 다음 포트에서 시작합니다 `http://127.0.0.1:3001/mcp`. 다음을 노출합니다 `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`그리고 애플리케이션
이라는 이름의 도구 `ping` (제거된 프로토콜 ping 메서드가 아닙니다). `ping`
UI 리소스에 연결됩니다 (`ui://...`) 호스트가 렌더링하는

샘플은 루프백 전용이며 다음 브라우저 출처를 허용합니다 `http://127.0.0.1:8080`
및 `http://localhost:8080`. 포워딩된 포트를 공개하지 마세요. 원격
배포에는 신뢰할 수 있는 Host를 명시적으로 설정해야 합니다/Origin 설정, HTTPS 및
인증이 필요합니다. 배포는 이 로컬 실습의 범위에 포함되지 않습니다.

## 옵션 1: Visual Studio Code에서 앱 테스트

백엔드가 실행 중인 상태에서 **Copilot** 을 VS Code 세션 대상으로 선택합니다.
실행합니다 **MCP: Add Server**, 를 선택하고 **HTTP**, 를 입력합니다
`http://127.0.0.1:3001/mcp`. 서버 이름을 지정하고 **Global** >
**Copilot Global**, 을 선택한 뒤 신뢰 관련 안내를 검토합니다.

Copilot에 서버의 `get-faq` 도구를 사용하고 도구 결과를 살펴보도록 요청합니다.
MCP Apps를 지원하는 호스트는 관련 인터페이스를 렌더링할 수 있습니다. 다음은
이전 VS Code 예시입니다:

![보증 관련 답변과 쿼리 입력란을 보여주는 FAQ 인터페이스.](../../../../../../translated_images/ko/vscode-ui.f2771dcfce25ca0f.webp)

## 옵션 2: 호스트에서 앱 테스트

이 강의에는 다음의 기본 호스트 복사본이 포함되어 있습니다:
<https://github.com/modelcontextprotocol/ext-apps> 의
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
이 호스트는 독립적으로 설치 및 빌드되므로 업스트림
저장소를 복제할 필요가 없습니다. 해당 저장소에는 다른 호스트도 포함되어 있어 원한다면 사용해 볼 수 있습니다.

이전 단계의 백엔드는 계속 실행한 상태로 두고, 별도의 터미널에서 다음을 수행합니다:

1. 다음으로 이동합니다 *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. 종속 항목을 설치합니다:

    ```sh
    npm ci
    ```

1. 호스트를 빌드하고 시작합니다:

    ```sh
    npm start
    ```

    호스트를 다음 주소에서 제공합니다 `http://localhost:8080` (샌드박스는 포트에서 제공합니다
    8081). 브라우저에서 열면 다음 주소의 백엔드에 연결됩니다
    `http://127.0.0.1:3001/mcp`. 호스트에는 서버 및 도구 선택기가 표시됩니다:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/ko/mcp-app.50dd20a779bea32f.webp)

포함된 호스트는 `2026-07-28` 를 고정하며 레거시 SSE 전송으로 재시도하지 않습니다.
Node.js 26.14.0 LTS와 이
프로토콜 개정판을 지원하는 MCP Apps 호스트를 사용하세요.

## 앱 사용해 보기

다음과 같이 앱을 사용해 보세요:

- 을 선택하고 **Call Tool** 버튼을 누른 다음 `get-time` 이 선택된 상태로 둡니다. 반환된
  타임스탬프는 달라집니다:

    ![타임스탬프와 인터페이스 로딩 표시기가 표시된 도구 결과.](../../../../../../translated_images/ko/tool-result.cfec4814ce8e0146.webp)

계속하기 전에 도구 결과와 렌더링된 인터페이스를 확인합니다.

## 문제 해결

호스트가 연결할 수 없는 경우 백엔드가 여전히 다음 주소에서 실행 중인지 확인합니다
`http://127.0.0.1:3001/mcp`. 인터페이스가 표시되지 않으면
호스트가 MCP Apps를 지원하는지 확인하고 도구 결과를 살펴봅니다.

## 이해도 확인

로컬 앱 예제는 프로덕션 인증을 제공하나요? 아닙니다. 이 앱은
루프백에 바인딩되며 원격 배포 전에 추가 제어가 필요합니다.

## 요약

MCP Apps 호스트는 도구와 연결된 UI 리소스를 렌더링할 수 있습니다.

## 다음 단계

다음을 살펴보세요: [기본 호스트](../../ext-apps/examples/basic-host/README.md) 앱 인터페이스를 어떻게 렌더링하는지
알아보세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->