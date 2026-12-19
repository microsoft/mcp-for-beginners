# TypeScript 실전 서버

이 강의는 [MCP specification 2026-07-28을 대상으로 합니다](https://modelcontextprotocol.io/specification/2026-07-28).

Node.js를 사용하고 `26.14.0`, `@modelcontextprotocol/server` `2.4.0`및 Zod
`4.6.7`. 다음은
[실전 구현 강의](../../README.md)이며, 설정 및 다운로드 시간을 제외한 예상 소요 시간은 60~120
분입니다. 기본적인 TypeScript와 MCP 도구에 익숙해야 합니다.
서버를 빌드하고 실행한 뒤, 형식이 지정된 도구와 리소스를 사용해 보고
어떤 응답이 시뮬레이션된 것인지 확인합니다.
SDK는 서버를 빌드하는 데 사용하는 라이브러리입니다. 리소스 템플릿은
가변 부분이 있는 주소를 정의하고, 유효성 검사는 도구 인수의 형식을 확인합니다.
모니터링 이벤트는 발생한 일을 기록하기 위해 프로그램이 내보내는 메시지입니다.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) 형식이 지정된 도구 등록과 유효성 검사,
모니터링 이벤트 및 `test://{query}` 리소스 템플릿을 보여 줍니다. 완성 기능과 `demo-model`
검색 결과는 시뮬레이션된 것이므로 공급자 인증 정보가
필요하지 않습니다. 완성 옵션은 실제 스트리밍이나 모델
생성 구현을 의미하지 않습니다.

## 설치, 빌드 및 실행

이 디렉터리에서 실행합니다:

```powershell
npm ci
npm run build
npm start
```

서버는 표준 입력으로 클라이언트가 연결될 때까지 기다립니다/출력 (stdio). 현재 프로토콜을 시작하고 이전 연결
`serveStdio` 시도를 거부하는 데 사용합니다
로그는 표준 오류로 출력됩니다 (stderr)가 아니라 표준 출력으로 출력됩니다 (stdout),
은 프로토콜 메시지를 전달합니다.
Ctrl+C를 눌러 서버를 중지합니다. Inspector 없이 사용하려면 서버를 중지한 다음
아래의 공용 테스트를 실행하세요. 테스트가 자체 서버를 실행합니다.

## 두 Node 구현을 모두 테스트하기

공용 테스트 모음은 다음 파일에 있습니다:
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
클라이언트 종속성도 설치하세요:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

탐색을 통해 클라이언트는 서버가 지원하는 기능을 확인할 수 있습니다. 네 가지 검사는
두 서버를 모두 시작하고 탐색, 도구 및 리소스 작업, 잘못된 모델,
지원되지 않는 버전을 확인합니다. 또한
결과 및 캐시 메타데이터를 검사합니다. 캐시 메타데이터는 결과를
저장하고 재사용할 수 있는지 설명합니다.
테스트 네 개가 모두 통과하고 실패가 없어야 합니다. 종속성이 누락되었다면
두 디렉터리 모두에서 `npm ci` 명령이 성공했는지 확인하세요. 빌드가 누락되었다면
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

이 예제에는 HTTP 리스너나 OAuth 구현이 없습니다. OAuth는 서비스에 대한 액세스 권한을 부여하는
프레임워크입니다. 이 하위 프로세스 전송을 인증되지 않은 원격 서비스로
노출하지 마세요.

## 확인 및 다음 단계

형식이 지정된 `completion` 등록을 다음 위치에서 찾으세요: [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
모델에 연락하지 않고도 어떤 결과를 반환하나요?

서버는 형식이 지정된 도구 등록을 사용하고 입력을 검증합니다. 완성 기능과
리소스 결과는 시뮬레이션된 것이며, 공급자에 연결하지 않습니다. 다시
[강의 실습으로 돌아가거나](../../README.md#exercise) 다음을 시도해 보세요:
[페이지 매김](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->