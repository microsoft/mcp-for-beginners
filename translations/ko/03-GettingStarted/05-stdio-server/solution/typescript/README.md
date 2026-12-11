# TypeScript stdio 서버

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

표준 입력과 출력을 통해 통신하는 로컬 MCP 서버를 실행합니다.
호스트는 서버를 하위 프로세스로 시작하고 구조화된 JSON-RPC
요청과 응답을 해당 스트림을 통해 주고받습니다.

## 학습 내용

stdio 전송을 사용해 도구를 검색하고 호출합니다.

## 사전 요구 사항

Node.js 26.14.0 LTS와 모듈형 SDK 2.4.0을 사용합니다.
이 샘플은 다음 강의와 함께 제공됩니다. [stdio 강의](../../README.md).

## 설정 및 실행

이 디렉터리에서 다음을 실행합니다.

```sh
npm ci
npm run build
npm run inspector
```

Inspector에서 최신 프로토콜 시대를 선택합니다. CLI만으로 확인하려면 다음을 실행합니다.

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

도구 목록에는 `add`, `multiply`, `get_greeting`이(가) 포함되며 `get_server_info`.
예를 들어 `add` 을(를) `a` 로 설정하고 `2` 을(를) `b` 로 설정하면 `3` 다음을 반환합니다.
`2 + 3 = 5`.

패키지 레지스트리에서 Inspector 2.18.0을 찾을 수 없다면 다음을 사용하세요.
[소스 빌드 안내](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
CLI만 사용하는 대안으로 활용할 수 있습니다.

호출하면 `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`그리고 `get_server_info()`.
`serveStdio(createServer)` 검색과 최신 요청 엔벌로프를 처리합니다
(각 요청에 포함된 정보). SDK는 와이어 `resultType`
및 캐시 필드를 추가해 응답의 완전성과 재사용을 설명하며, 호출자는
MCP 세션을 초기화하지 않습니다. 시작 진단 메시지는 stdout이 아니라 stderr로 출력됩니다.

`npm start` 은 JSON-RPC 입력을 기다리며 HTTP 포트를 열지 않습니다. 호스트는
일반적으로 이 프로세스를 직접 시작합니다. 다음을 지원하는 호스트를 사용하세요. `2026-07-28`
검색 기능을 지원하는 호스트를 사용하고, SDK의 기본값이라고 가정하지 말고 해당 버전을 고정하세요.

## 문제 해결

Inspector에서 서버를 시작할 수 없다면, `npm ci` 및 `npm run build`
가 이 디렉터리에서 완료되었는지 확인한 후 다시 시도하세요.

## 이해도 확인

은 `npm start` HTTP 포트를 여나요? 아니요. 서버는 stdio 메시지를 기다립니다.

## 요약

MCP 호스트는 서버를 하위 프로세스로 시작하고 stdio를 통해 메시지를 주고받습니다.

## 다음 단계

다음 내용을 계속 살펴보세요. [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->