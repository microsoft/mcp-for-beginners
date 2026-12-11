# TypeScript 실전 서버

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`, Zod를 사용합니다
`4.6.7`. 이는
[실전 구현 강의](../../README.md)중 하나이며, 설정과 다운로드를 제외하면 60~120분 정도 걸립니다
기본적인 TypeScript와 MCP 도구에 익숙해야 합니다.
서버를 빌드하고 실행한 뒤, 형식이 지정된 도구와 리소스를 사용해 보고
어떤 응답이 시뮬레이션된 것인지 확인합니다.
SDK는 서버를 빌드하는 데 사용하는 라이브러리입니다. 리소스 템플릿은
변수 부분이 포함된 주소를 정의하고, 유효성 검사는 도구 인수의 형식을 확인합니다.
모니터링 이벤트는 발생한 일을 기록하기 위해 프로그램이 내보내는 메시지입니다.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) 형식이 지정된 도구 등록, 유효성 검사,
모니터링 이벤트, 그리고 `test://{query}` 리소스 템플릿을 보여 줍니다. 이 템플릿의 `demo-model`
완성 결과와 검색 결과는 시뮬레이션된 것이며, 제공자 자격 증명은
필요하지 않습니다. 완성 옵션은 실제 스트리밍 또는 모델
생성 구현을 의미하지 않습니다.

## 설치, 빌드 및 실행

이 디렉터리에서 다음을 실행합니다:

```powershell
npm ci
npm run build
npm start
```

서버는 표준 입력/출력 (stdio)을 통해 클라이언트의 연결을 기다립니다. 서버는
`serveStdio` 현재 프로토콜을 시작하고 이전 버전의 연결
요청을 여는 데 사용합니다. 로그는 표준 오류 (stderr)로 전송되며, 표준 출력 (stdout),
에는 프로토콜 메시지가 전달됩니다.
Ctrl+C를 눌러 서버를 중지합니다. Inspector 없이 사용해 보려면 서버를 중지한 다음
아래의 공용 테스트를 실행하세요. 테스트가 자체 서버를 실행합니다.

## 두 Node 구현 모두 테스트하기

공용 테스트 모음은
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
에 있습니다. 클라이언트 의존성도 설치하세요:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

탐색을 통해 클라이언트는 서버가 지원하는 기능을 파악할 수 있습니다. 네 가지 검사는
두 서버를 모두 시작하고 탐색, 도구 및 리소스 작업, 잘못된 모델,
지원되지 않는 버전을 다룹니다. 또한
결과와 캐시 메타데이터도 검사합니다. 캐시 메타데이터는 결과를
저장하고 재사용할 수 있는지 설명합니다.
테스트 네 개가 모두 통과하고 실패가 없는지 확인하세요. 의존성이 누락되었다면
다음 명령이 `npm ci` 두 디렉터리에서 모두 성공했는지 확인하세요. 빌드가 누락되었다면
`npm run build` 이 디렉터리에서 다시 실행하세요.

## 컴파일된 서버 살펴보기

먼저 [Inspector CLI 설정](../../README.md#inspector-cli-setup) 을 완료하세요:

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

이 예제에는 HTTP 리스너나 OAuth 구현이 없습니다. OAuth는
서비스에 대한 접근 권한을 부여하는 프레임워크입니다. 이 하위 프로세스
전송을 인증되지 않은 원격 서비스로 노출하지 마세요.

## 확인하고 계속하기

형식이 지정된 `completion` 등록을 [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
에서 찾아보세요. 모델에 연결하지 않고 무엇을 반환하나요?

서버는 형식이 지정된 도구 등록을 사용하고 입력을 검증합니다. 완성 결과와
리소스 결과는 시뮬레이션된 것이며, 제공자에 연결하지 않습니다. 다음으로 돌아가거나
[강의 연습](../../README.md#exercise) 을 해 보거나
[페이지네이션](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->