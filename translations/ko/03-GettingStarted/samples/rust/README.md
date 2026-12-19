# Rust 계산기 샘플

이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 선택 사항인 샘플은 [첫 번째 서버](../../01-first-server/README.md)
와 함께 제공되며 공식 Rust SDK를 사용합니다 `rmcp` 3.12.1.

Rust 1.100.1을 사용하세요 (에디션 2024).

## 배우게 될 내용

로컬 계산기를 실행하고 잘못된 나눗셈을 어떻게 보고하는지 확인합니다.

## 필수 조건

위의 첫 번째 서버 강의를 복습하고 Rust 1.100.1을 사용하세요. Inspector도
Node.js가 필요합니다.

다음은 계산기 부분입니다 [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

#[tool_router]
impl Calculator {
    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }

    #[tool(description = "Subtracts b from a")]
    async fn subtract(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a - b).to_string()
    }

    #[tool(description = "Multiply a with b")]
    async fn multiply(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a * b).to_string()
    }

    #[tool(description = "Divides a by b")]
    async fn divide(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> CallToolResult {
        if b == 0.0 {
            CallToolResult::error(vec![ContentBlock::text("Division by zero")])
        } else {
            CallToolResult::success(vec![ContentBlock::text((a / b).to_string())])
        }
    }
}
```

## 설치

다음 디렉터리에서 `03-GettingStarted/samples/rust`, 다음을 실행하세요:

```bash
cargo build --locked
```

## 실행

```bash
cargo run --locked
```

서버는 stdin에서 클라이언트를 기다리며 stdout은 프로토콜 메시지용으로 유지합니다.
Stdio는 클라이언트가 사용하는 표준 입력 및 표준 출력 연결입니다.
클라이언트는 각 요청에 프로토콜 버전과 클라이언트 기능을 포함하므로,
초기화 핸드셰이크는 필요하지 않습니다. 클라이언트는 `server/discover`
먼저 호출해 서버가 지원하는 기능을 알아보거나, 다음과 같은 일반 요청을 보낼 수 있습니다.
`tools/list` 를 먼저 호출해도 유효합니다.

## 테스트

```bash
cargo test --locked
```

테스트에서는 산술 연산, 0으로 나누기, 그리고 서버를 검색하고
도구를 결정적인 순서로 나열한 다음 모든 도구를 호출하는 공식 SDK 클라이언트를 다룹니다.
0으로 나누면 도구 오류가 반환됩니다 (`isError: true`)이며, 성공적인 텍스트 결과가 아닙니다.

소스에서 빌드한 Inspector 2.18.0 CLI를 다음에 따라 준비하세요
[첫 번째 서버 지침](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
도구 호출을 검사하려면 최신 프로토콜 모드에서 다음을 실행하세요:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

PowerShell에서는 `$env:INSPECTOR_CLI` 대신 `"$INSPECTOR_CLI"` 를 사용하고
끝에 있는 `\` 를 백틱으로 바꾸세요.
덧셈 결과에는 `5`.

## 배운 내용

stdio를 통해 여러 개의 형식이 지정된 도구를 제공하고 계산 오류를 명시적으로 보고합니다.

## 이해도 확인

제수가 0이면 어떻게 되나요? 도구가 오류 결과를 반환합니다.

## 문제 해결

서버가 빌드되지 않으면 Rust와 Cargo가 설치되어 있는지, 그리고
이 디렉터리에서 빌드 명령을 실행했는지 확인하세요.

## 요약

로컬 서버는 산술 도구를 제공하며 0으로 나누는 것을 거부합니다.

## 다음 단계

계속해서 [첫 번째 클라이언트](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->