# Rust Streamable HTTP 클라이언트

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

별도의 로컬 계산기 서버에 Rust 클라이언트를 연결해 실행합니다.

## 배울 내용

Streamable HTTP를 통해 MCP 도구를 검색하고 호출합니다.

## 사전 요구 사항

공식 Rust SDK `rmcp` 3.12.1을 사용하고 다음을 포함한 전체 저장소를 복제하세요.
형제 서버가 포함되어 있습니다.
Rust 1.100.1 (에디션 2024).
다음 내용을 확인하세요: [Streamable HTTP 강의](../../../README.md).

## -1- Streamable HTTP 서버 실행

이 클라이언트 디렉터리에서 터미널을 열고 다음을 실행하세요:

```bash
cd ../calculator-httpserver
cargo run --locked
```

서버 터미널은 열어 둡니다. 다음 단계를 위해 이 클라이언트 디렉터리에서 다른 터미널을
여세요.

## -2- 종속성 설치 및 프로젝트 빌드

```bash
cargo build --locked
```

## -3- 샘플 실행

```bash
cargo run --locked
```

클라이언트는 `add` 도구를 나열하고 결과를 보고합니다: `Result: 5`. 기타 검색
세부 정보는 서버에 따라 다릅니다.

기본 엔드포인트는 `http://127.0.0.1:8000/mcp`. 다른 로컬
서버를 선택하려면 해당 URL을 전달하세요: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

클라이언트는 검색 모드를 명시적으로 선택합니다. SDK는 모든 요청에서 프로토콜
버전과 클라이언트 기능을 전송하며, 요청마다 `_meta`와 표준
`Mcp-Method` 및 `Mcp-Name` 헤더를 포함합니다. 초기화 핸드셰이크나 세션 ID는
사용하지 않습니다.

## -4- 샘플 테스트

```bash
cargo test --locked
```

이 테스트는 이 클라이언트를 루프백 픽스처에 연결해 실제 요청 메타데이터와
헤더, 검색, 도구 목록 조회 및 덧셈을 확인합니다.

## 배운 내용

상태 비저장 Streamable HTTP를 통해 도구를 검색하고 호출합니다.

## 문제 해결

클라이언트가 연결할 수 없는 경우 형제 서버가 클라이언트에 제공한
URL에서 실행 중인지, 포트를 다른 프로세스가 사용 중이지 않은지 확인하세요.

## 이해도 확인

HTTP 클라이언트가 서버를 시작하나요? 아니요. 클라이언트를 실행하기 전에 별도의
터미널에서 서버를 시작하세요.

## 요약

클라이언트는 HTTP를 통해 계산기 서버를 검색하고 호출합니다.

## 다음 단계

다음 내용을 계속 진행하세요: [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->