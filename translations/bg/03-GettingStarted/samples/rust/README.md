# Пример за калкулатор на Rust

Този урок е съвместим със [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Този незадължителен пример допълва урока [за първия ви сървър](../../01-first-server/README.md)
и използва официалния SDK за Rust `rmcp` 3.12.1.

Използвайте Rust 1.100.1 (издание 2024).

## Какво ще научите

Стартирайте локален калкулатор и разберете как той съобщава за невалидно деление.

## Предварителни изисквания

Прегледайте урока за първия сървър по-горе и използвайте Rust 1.100.1. Inspector също
изисква Node.js.

Ето частта с калкулатора от [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## Инсталиране

От `03-GettingStarted/samples/rust`, изпълнете:

```bash
cargo build --locked
```

## Стартиране

```bash
cargo run --locked
```

Сървърът изчаква клиент на stdin и запазва stdout за съобщенията на протокола.
Stdio е връзката чрез стандартен вход и стандартен изход, която използва клиентът.
Клиентите включват версията на протокола и възможностите на клиента във всяка заявка,
така че не е необходима начална процедура за договаряне. Клиентът може да извика `server/discover`
първо, за да научи какво поддържа сървърът, или да изпрати обикновена заявка, например
`tools/list` първо; и двата варианта са валидни.

## Тестване

```bash
cargo test --locked
```

Тестовете обхващат аритметични операции, деление на нула и клиент на официалния SDK, който
открива сървъра, изброява инструментите в детерминистичен ред и извиква всеки инструмент.
Делението на нула е грешка на инструмента (`isError: true`), а не успешен текстов резултат.

Подгответе компилирания от изходния код CLI на Inspector 2.18.0, като следвате
[инструкциите за първия сървър](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
За да прегледате извикване на инструмент, стартирайте в съвременен режим на протокола:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

В PowerShell използвайте `$env:INSPECTOR_CLI` вместо `"$INSPECTOR_CLI"` и
заменете крайния `\` с обратна кавичка.
Резултатът от събирането трябва да съдържа `5`.

## Какво научихте

Предоставяйте множество типизирани инструменти чрез stdio и съобщавайте изрично за грешки при изчисленията.

## Проверете знанията си

Какво се случва, когато делителят е нула? Инструментът връща резултат с грешка.

## Отстраняване на неизправности

Ако сървърът не се компилира, проверете дали Rust и Cargo са инсталирани и дали
сте изпълнили командата за компилация в тази директория.

## Обобщение

Локалният сървър предоставя аритметични инструменти и отказва деление на нула.

## Какво следва

Продължете с [първия си клиент](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->