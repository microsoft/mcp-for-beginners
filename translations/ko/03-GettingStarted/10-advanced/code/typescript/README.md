# 저수준 도구 핸들러

이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

형식이 지정된 도구 레지스트리와 저수준 요청 핸들러를 사용해 로컬 서버를 실행합니다.

## 학습할 내용

핸들러를 호출하기 전에 도구를 나열하고 인수를 검증합니다.

## 사전 요구 사항

Node.js 26.14.0 LTS와 모듈형 SDK 2.4.0을 사용합니다. 이 예제는 형식이 지정된
도구 레지스트리를 유지하고 다음을 위한 저수준 문자열 메서드 핸들러를 설치합니다 `tools/list`
및 `tools/call` 부터 `McpServer.server`까지
콜백이 실행되며, SDK는 최신 요청 및 응답 엔벨로프를 추가합니다.
먼저 [고급 서버 강의](../../README.md) 를 살펴보세요.

## 설치, 빌드 및 실행

이 디렉터리에서 다음을 실행합니다:

```sh
npm ci
npm run build
npm start
```

서버는 시작 진단 정보를 stderr에 쓰고 stdin에서 JSON-RPC를 기다립니다.
stdout에 아무것도 출력되지 않아도 실패한 것은 아닙니다. 다음을 눌러 중지합니다: **Ctrl+C**.

## 테스트

```sh
npm test
```

테스트에서는 샘플을 빌드하고 산술 연산 콜백과 JSON 스키마를 확인한 다음,
다음을 버전으로 고정한 공식 SDK 클라이언트를 통해 두 도구를 모두 호출합니다 `2026-07-28`.

Inspector 2.18.0을 사용하는 경우:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

목록에는 `add` 및 `subtract`가 있으며, 각각 숫자형 `a` 및 `b`.
호출은 콜백의 답을 포함하는 텍스트 결과를 반환합니다 `3`.
도구 결과에는 제공된 인수도 포함됩니다. 예제를 시험할 때는 민감하지 않은
값을 사용하세요.

알 수 없는 도구를 시도하려면 `--tool-name add2` 또는 `--tool-arg a=1 c=2`
필수 인수 `b`를 생략하려면. Inspector는 디스패치 전에 알 수 없는 이름을 거부할 수 있습니다;
직접 호출은 서버의 `isError: true` 결과에 도달합니다. 잘못된
인수는 성공적인 산술 결과가 아니라 Zod 진단 정보가 포함된 도구 오류를 반환합니다.
산술 결과.

다음에서 [공유 프로토콜 테스트 모음](../../../tests/javascript/README.md) 을 확인하여
원시 와이어 검사와 레지스트리에 고정된 릴리스가 없을 때 사용할 공식 소스 기반 Inspector 대체 방법을 확인하세요.
레지스트리에 고정된 릴리스가 없는 경우.

## 문제 해결

명령어가 빌드된 파일이나 패키지를 찾지 못하면 다음을 실행하고 `npm ci` 그리고
`npm run build` 다시 시도하기 전에 이 디렉터리에서 실행하세요.

## 이해도 확인

호출자가 필수 인수를 생략하면 어떻게 되나요? 검증기는 산술 결과를 반환하는 대신
도구 오류를 보고합니다.

## 요약

레지스트리는 도구를 설명하고 디스패치 전에 인수를 검증합니다.

## 다음 단계

돌아가기: [고급 서버 강의](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->