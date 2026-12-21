# Пример калкулатора у језику Rust

Ова лекција се бави [спецификацијом MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Овај опциони пример прати [ваш први сервер](../../01-first-server/README.md)
и користи званични Rust SDK `rmcp` 3.12.1.

Користите Rust 1.100.1 (издање 2024).

## Шта ћете научити

Покрените локални калкулатор и утврдите како пријављује неважеће дељење.

## Предуслови

Прегледајте горњу лекцију о првом серверу и користите Rust 1.100.1. Inspector такође
захтева Node.js.

Ево дела са калкулатором из [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## Инсталација

Из `03-GettingStarted/samples/rust`, покрените:

```bash
cargo build --locked
```

## Покретање

```bash
cargo run --locked
```

Сервер чека клијента на stdin и оставља stdout за протоколске поруке.
Stdio је веза стандардног улаза и излаза коју користи клијент.
Клијенти у сваком захтеву укључују верзију протокола и могућности клијента,
тако да почетно руковање није потребно. Клијент може да позове `server/discover`
најпре да би сазнао које могућности сервер подржава, или да пошаље обичан захтев као што је
`tools/list` најпре; оба приступа су исправна.

## Тестирање

```bash
cargo test --locked
```

Тестови обухватају аритметику, дељење нулом и клијента званичног SDK-а који
открива сервер, приказује алатке детерминистичким редоследом и позива сваку алатку.
Дељење нулом је грешка алатке (`isError: true`), а не успешан текстуални резултат.

Припремите CLI за Inspector 2.18.0, изграђен из изворног кода, пратећи
[упутства за први сервер](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Да бисте прегледали позив алатке, покрените у савременом режиму протокола:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

У PowerShell-у употребите `$env:INSPECTOR_CLI` уместо `"$INSPECTOR_CLI"` и
замените завршни део `\` знаком за обрнути апостроф.
Резултат сабирања треба да садржи `5`.

## Шта сте научили

Изложите више типизираних алатки преко stdio и изричито пријављујте грешке у прорачуну.

## Проверите своје разумевање

Шта се дешава када је делилац нула? Алатка враћа резултат са грешком.

## Решавање проблема

Ако сервер не може да се изгради, проверите да ли су Rust и Cargo инсталирани и да ли
сте покренули команду за изградњу у овом директоријуму.

## Резиме

Локални сервер нуди аритметичке алатке и одбија дељење нулом.

## Шта је следеће

Наставите са [вашим првим клијентом](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->