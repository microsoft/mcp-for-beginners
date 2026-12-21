# 실습용 JavaScript 서버

이 강의는 [MCP 사양 2026-07-28을 대상으로 합니다](https://modelcontextprotocol.io/specification/2026-07-28).

Node.js를 사용하고 `26.14.0`, `@modelcontextprotocol/server` 및 테스트 클라이언트 `2.4.0`,
그리고 Zod `4.6.7`. 다음은
[실용적인 구현 강의](../../README.md)이며 예상 소요 시간은 60~120
분(설정 및 다운로드 제외)입니다. 기본적인 JavaScript와 MCP 도구를 알고 있어야 합니다.
서버를 실행하고, 도구와 리소스를 사용해 보며, 다음 항목 중 어떤
응답이 시뮬레이션된 것인지 확인합니다.
SDK는 서버를 빌드하는 데 사용되는 라이브러리입니다. 리소스 템플릿은
변수 부분이 포함된 주소를 정의하고, 스키마 검증은 도구 인수가
예상된 형식인지 확인합니다. 모니터링 이벤트는 프로그램이 발생한 일을
기록하기 위해 내보내는 메시지입니다.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) 완성 도구와 템플릿화된
`search://{query}` 리소스, 스키마 검증, 로컬 모니터링 이벤트를 보여 줍니다.
모델 식별자는 `demo-model`: 응답, 토큰 수 및 지연 시간은
시뮬레이션된 값입니다. AI나 검색 제공자에 연결하지 않으며, 스트리밍
생성 예제도 아닙니다. 토큰은 모델이 사용하는 텍스트 조각입니다. 이 예제의
토큰 수는 시뮬레이션된 값이며, 모델 사용량을 측정한 결과가 아닙니다.

## 설치 및 실행

이 디렉터리에서 실행합니다:

```powershell
npm ci
npm start
```

서버는 클라이언트가 표준 입력/출력 (stdio)을 통해 연결될 때까지 기다립니다. 여기에
셸 명령을 입력하지 마세요. 로그는 표준 오류 (stderr)로 출력되고, 표준 출력
(stdout) 은 MCP 메시지용으로 예약되어 있습니다.
Ctrl+C를 눌러 서버를 중지합니다. Inspector 없이 실행해 보려면 서버를 중지한 다음
아래의 공유 테스트 모음을 실행하세요. 테스트 모음이 자체 서버를 시작합니다.

이 구현은 SDK의 `registerTool` 및 `registerResource`
메서드를 사용합니다. `serveStdio` 현재 프로토콜을 사용해 통신을 시작하고
이전 연결 시작 방식을 거부합니다. 지원되는 버전 목록만으로는
메시지 전송 방식이 선택되지 않습니다.

## 공유 프로토콜 테스트 실행

테스트 모음은 이 서버와 빌드된 TypeScript 버전을 모두 실행합니다:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

디스커버리를 통해 클라이언트는 서버가 지원하는 기능을 확인할 수 있습니다. 네 가지 테스트는
실제 디스커버리, 완성 도구, 잘못된 모델
입력, 리소스 템플릿과 읽기, 일관된 도구 목록, 요청 및
캐시 메타데이터, 지원되지 않는 버전, 이전 핸드셰이크가 없는지 확인합니다. 캐시
메타데이터는 결과를 저장하고 재사용할 수 있는지 설명합니다.
테스트는 모의 프로토콜이 아니라 공식 SDK와 원시 stdio 메시지를 사용합니다.
테스트 4개가 모두 통과하고 실패는 없어야 합니다. 만약 `npm ci` 에 실패하면 Node의
버전과 패키지 레지스트리 연결을 확인하세요. 테스트 모음에서
TypeScript 빌드를 찾을 수 없으면 실행 전에 설치 및 빌드 단계를 다시 수행하세요. `npm test`.

## 서버 살펴보기

먼저 [Inspector CLI 설정](../../README.md#inspector-cli-setup) 을 따르세요.
이 디렉터리에서 실행합니다:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

별도로 Inspector 명령을 실행하면 기본적으로 레거시 프로토콜 시대의 설정이 적용됩니다.
이 샘플에는 원격 리스너나 OAuth 구현이 없습니다. OAuth는 서비스 접근 권한을 부여하는
프레임워크입니다. 여기서 신뢰 경계는 서버를 시작하는
로컬 프로세스입니다.

## 확인하고 계속하기

다음 `completion` 등록을 찾아보세요: [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js)에서 무엇을 반환하나요?
모델에 연결하지 않고

서버는 도구 입력을 검증하고 리소스 템플릿을 제공합니다. 완성 및 검색
응답은 모두 시뮬레이션됩니다. 다음으로 돌아가세요:
[강의 연습](../../README.md#exercise) 또는 다음을 시도해 보세요:
[페이지네이션](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->