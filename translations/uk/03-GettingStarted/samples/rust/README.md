# Приклад калькулятора на Rust

Цей урок призначено для [специфікації MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Цей необов’язковий приклад доповнює [ваш перший сервер](../../01-first-server/README.md)
і використовує офіційний Rust SDK `rmcp` 3.12.1.

Використовуйте Rust 1.100.1 (редакція 2024 року).

## Чого ви навчитеся

Запустіть локальний калькулятор і з’ясуйте, як він повідомляє про некоректне ділення.

## Передумови

Перегляньте наведений вище урок про перший сервер і використовуйте Rust 1.100.1. Inspector також
потребує Node.js.

Ось частина калькулятора з [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## Встановлення

Із `03-GettingStarted/samples/rust`, виконайте:

```bash
cargo build --locked
```

## Запуск

```bash
cargo run --locked
```

Сервер очікує на клієнта у stdin і використовує stdout для повідомлень протоколу.
Stdio — це з’єднання через стандартні потоки введення та виведення, яке використовує клієнт.
Клієнти включають версію протоколу та можливості клієнта в кожен запит,
тому рукостискання для ініціалізації не потрібне. Клієнт може викликати `server/discover`
спочатку, щоб дізнатися, що підтримує сервер, або надіслати звичайний запит, наприклад
`tools/list` першим; обидва варіанти допустимі.

## Тестування

```bash
cargo test --locked
```

Тести охоплюють арифметику, ділення на нуль і клієнт офіційного SDK, який
виявляє сервер, перелічує інструменти у детермінованому порядку та викликає кожен інструмент.
Ділення на нуль — це помилка інструмента (`isError: true`), а не успішний текстовий результат.

Підготуйте CLI Inspector 2.18.0, зібраний із вихідного коду, скориставшись
[інструкціями для першого сервера](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Щоб перевірити виклик інструмента, запустіть у сучасному режимі протоколу:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

У PowerShell використовуйте `$env:INSPECTOR_CLI` замість `"$INSPECTOR_CLI"` і
замініть кінцевий `\` на символ зворотної лапки.
Результат додавання має містити `5`.

## Чого ви навчилися

Надавайте кілька типізованих інструментів через stdio та явно повідомляйте про помилки обчислення.

## Перевірте, що ви засвоїли

Що відбувається, коли дільник дорівнює нулю? Інструмент повертає результат із помилкою.

## Усунення несправностей

Якщо сервер не збирається, перевірте, чи встановлено Rust і Cargo та чи
ви виконали команду збирання в цьому каталозі.

## Підсумок

Локальний сервер надає арифметичні інструменти та відхиляє ділення на нуль.

## Що далі

Продовжуйте з [вашим першим клієнтом](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->