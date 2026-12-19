# Пример калькулятора на Rust

Этот урок предназначен для [спецификации MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Этот необязательный пример дополняет [ваш первый сервер](../../01-first-server/README.md)
и использует официальный Rust SDK `rmcp` 3.12.1.

Используйте Rust 1.100.1 (редакцию 2024 года).

## Чему вы научитесь

Запустите локальный калькулятор и выясните, как он сообщает о делении на ноль.

## Предварительные требования

Ознакомьтесь с приведённым выше уроком о первом сервере и используйте Rust 1.100.1. Inspector также
требует Node.js.

Вот часть калькулятора из [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## Установка

В каталоге `03-GettingStarted/samples/rust`выполните:

```bash
cargo build --locked
```

## Запуск

```bash
cargo run --locked
```

Сервер ожидает подключения клиента через stdin и использует stdout для передачи сообщений протокола.
Stdio — это соединение через стандартные потоки ввода и вывода, используемое клиентом.
В каждом запросе клиенты указывают версию протокола и возможности клиента,
поэтому рукопожатие для инициализации не требуется. Клиент может вызвать `server/discover`
сначала, чтобы узнать, что поддерживает сервер, или отправить обычный запрос, например
`tools/list` сначала; допустимы оба варианта.

## Тестирование

```bash
cargo test --locked
```

Тесты охватывают арифметические операции, деление на ноль и клиента официального SDK, который
обнаруживает сервер, перечисляет инструменты в детерминированном порядке и вызывает каждый из них.
Деление на ноль приводит к ошибке инструмента (`isError: true`), а не к успешному текстовому результату.

Подготовьте CLI Inspector 2.18.0, собранный из исходного кода, следуя
[инструкциям для первого сервера](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Чтобы проверить вызов инструмента, запустите команду в современном режиме протокола:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

В PowerShell используйте `$env:INSPECTOR_CLI` вместо `"$INSPECTOR_CLI"` и
замените завершающий `\` на обратную кавычку.
Результат сложения должен содержать `5`.

## Чему вы научились

Предоставляйте несколько типизированных инструментов через stdio и явно сообщайте об ошибках вычислений.

## Проверьте свои знания

Что происходит, если делитель равен нулю? Инструмент возвращает результат с ошибкой.

## Устранение неполадок

Если сервер не собирается, убедитесь, что Rust и Cargo установлены и что
команду сборки вы выполнили в этом каталоге.

## Итоги

Локальный сервер предоставляет арифметические инструменты и отклоняет деление на ноль.

## Что дальше

Продолжите, изучив [свой первый клиент](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->