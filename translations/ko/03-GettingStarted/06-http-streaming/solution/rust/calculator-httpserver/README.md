# Rust Streamable HTTP 서버

이 강의는 [2026-07-28 MCP 사양을 대상으로 합니다](https://modelcontextprotocol.io/specification/2026-07-28).

로컬 Rust 계산기 서버를 Streamable HTTP로 실행합니다.

## 학습 내용

HTTP를 통해 덧셈 도구를 제공하고 테스트합니다.

## 사전 요구 사항

공식 Rust SDK `rmcp` 3.12.1과 Inspector용 Node.js를 사용합니다.
Rust 1.100.1을 사용하세요 (2024 에디션).
이 디렉터리에서 아래 명령을 실행하세요.
살펴보세요 [Streamable HTTP 강의](../../../README.md).

## -1- 종속성을 설치하고 프로젝트를 빌드합니다

```bash
cargo build --locked
```

## -2- 샘플 실행하기

```bash
cargo run --locked
```

서버는 `http://127.0.0.1:8000` 에서 요청을 수신하며 Streamable HTTP를 통해 MCP를 제공하고
다음 주소에서 `/mcp`. 소스에서 빌드한 Inspector 2.18.0 CLI를 준비할 때는
[첫 번째 서버 안내](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
를 참고한 다음 최신 프로토콜 모드에서 테스트하세요:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

도구 호출은 텍스트를 반환하며 `6` 그리고 `isError: false`. PowerShell에서는
`$env:INSPECTOR_CLI` 대신 사용하고 `"$INSPECTOR_CLI"` 각 줄 끝의
`\` 를 백틱으로 바꾸세요.

이것은 로컬에서 학습하기 위한 인증되지 않은 샘플이며, 프로덕션 배포용이 아닙니다.
루프백 인터페이스에만 바인딩하고 `Host` 헤더를 확인합니다. 브라우저 요청에
`Origin` 헤더가 있으면 거부되며, 해당 헤더가 없는 명령줄 클라이언트는 `Origin` 허용됩니다.

각 요청에는 자체 프로토콜 컨텍스트가 포함되며 `_meta` 및 표준
`Mcp-Method` 헤더는 (`Mcp-Name` 도구 호출에 사용됩니다). 서버는 상태 비저장
응답을 사용하며 초기화 핸드셰이크, 세션 ID 또는 GET 이벤트 스트림은 사용하지 않습니다.

## -3- 샘플 테스트하기

```bash
cargo test --locked
```

테스트는 사용되지 않는 루프백 포트에 바인딩하고 검색, 목록 조회, 덧셈을
공식 Rust 클라이언트와 원시 HTTP 요청으로 테스트합니다. 결과 유형,
목록 캐시 힌트, 지원되지 않는 버전, 거부되는 브라우저 Origin 및 Host,
세션 ID와 GET 엔드포인트가 없는지도 확인합니다.

## 배운 내용

요청별 컨텍스트를 사용하는 상태 비저장 Streamable HTTP로 계산기 도구를 제공합니다.

## 문제 해결

Inspector가 연결되지 않으면 서버가 포트 8000에서 실행 중인지,
그리고 다른 프로세스가 해당 포트를 사용하고 있지 않은지 확인하세요.

## 이해도 확인

루프백 서버는 프로덕션 배포인가요? 아닙니다. 호출자를 인증하지 않으며
로컬 학습을 위한 것입니다.

## 요약

서버는 HTTP를 통해 로컬에서 인증 없이 사용할 수 있는 덧셈 도구를 제공합니다.

## 다음 단계

계속해서 [MCP Inspector를 사용해 보세요](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->