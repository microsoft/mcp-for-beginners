# 저수준 도구 핸들러

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

형식이 지정된 도구 레지스트리와 저수준 요청 핸들러를 사용해 로컬 서버를 실행합니다.

## 배울 내용

도구를 나열하고 핸들러를 호출하기 전에 인수를 검증합니다.

## 사전 요구 사항

Node.js 26.14.0 LTS와 모듈형 SDK 2.4.0을 사용합니다. 이 예제에서는 형식이 지정된
도구 레지스트리를 유지하고 저수준 문자열 메서드 핸들러를 설치합니다 `tools/list`
및 `tools/call` 에서 `McpServer.server`까지. Zod는
콜백을 실행하기 전에 인수를 검증하고, SDK는 최신 요청 및 응답 래퍼를 추가합니다.
먼저 [고급 서버 강의](../../README.md) 를 살펴보세요.

## 설치, 빌드 및 실행

이 디렉터리에서 다음을 실행하세요:

```sh
npm ci
npm run build
npm start
```

서버는 시작 진단 메시지를 stderr에 출력하고 JSON-RPC를 기다립니다
stdin. stdout에 출력이 없다고 해서 실패한 것은 아닙니다. 다음으로 서버를 중지하세요: **Ctrl+C**.

## 테스트

```sh
npm test
```

테스트는 샘플을 빌드하고, 산술 콜백과 JSON 스키마를 확인하며,
공식 SDK 클라이언트를 통해 두 도구를 호출합니다. 이 클라이언트는 다음 버전으로 고정되어 있습니다: `2026-07-28`.

Inspector 2.18.0을 사용하면:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

목록에는 `add` 및 `subtract`가 포함되며, 각 도구에는 숫자형 `a` 와 `b`.
호출은 콜백의 답변이 포함된 텍스트 결과를 반환합니다 `3`.
도구 결과에는 전달된 인수도 포함됩니다. 예제를 사용할 때는 민감하지 않은
값을 사용하세요.

사용해 `--tool-name add2` 알 수 없는 도구를 시도하거나 `--tool-arg a=1 c=2`
필수 `b`를 생략할 수 있습니다. Inspector는 디스패치 전에 알 수 없는 이름을 거부할 수 있지만,
직접 호출은 서버의 `isError: true` 결과에 도달합니다. 유효하지 않은
인수에는 성공적인 산술 결과가 아니라 Zod 진단 정보가 포함된 도구 오류가 반환됩니다.
산술 결과입니다.

자세한 내용은 [공유 프로토콜 테스트 모음](../../../tests/javascript/README.md) 에서 확인하세요. 여기에는
원시 와이어 확인과, 레지스트리에 고정된 릴리스가 없는 경우를 위한 공식 소스 기반 Inspector 대체 방법이 포함됩니다.
레지스트리에 고정된 릴리스가 없는 경우를 위한 내용입니다.

## 문제 해결

명령을 실행했는데 빌드된 파일이나 패키지를 찾을 수 없다면, 다시 시도하기 전에 `npm ci` 이 디렉터리에서 실행하세요.
`npm run build` 이 디렉터리에서 실행하세요.

## 이해도 확인

호출자가 필수 인수를 생략하면 어떻게 될까요? 검증기는 산술 결과를 반환하는 대신
도구 오류를 보고합니다.

## 요약

레지스트리는 도구를 설명하고 디스패치 전에 인수를 검증합니다.

## 다음 단계

다음으로 돌아가세요: [고급 서버 강의](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->