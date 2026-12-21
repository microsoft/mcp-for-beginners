# Перший сервер на Rust

У цьому уроці ви [специфікацію MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

У цьому прикладі використовується офіційний SDK Rust `rmcp` 3.12.1.

Запустіть локальний сервер на Rust, який надає інструмент додавання.

## Чого ви навчитеся

Запускати сервер через stdio та перевіряти його інструмент.

## Попередні вимоги

Використовуйте Rust 1.100.1 (редакцію 2024 року); див. [rustup](https://rustup.rs/). Для Inspector
команд також потрібен [Node.js](https://nodejs.org/).
Виконуйте наведені нижче команди з цього каталогу.
Перегляньте [урок про перший сервер](../../README.md).

## -1- Установіть залежності та зберіть проєкт

```bash
cargo build --locked
```

## -2- Запустіть приклад

```bash
cargo run --locked
```

Сервер використовує транспорт stdio й очікує клієнта у stdin. Cargo може
вивести інформацію про збирання. Натисніть `Ctrl+C` щоб зупинити його.

## -3- Перевірте приклад

Запустіть тести арифметики, клієнта офіційного SDK і необробленого протоколу:

```bash
cargo test --locked
```

Клієнт використовує `server/discover`, а потім надсилає версію та можливості в кожному
запиту `_meta`. Рукостискання ініціалізації не потрібне. Тести також перевіряють
`resultType`, підказки кешування для списків і відхилення непідтримуваної версії протоколу.

### Підготуйте MCP Inspector 2.18.0

У наведених нижче командах використовується CLI, зібраний із
[офіційного вихідного коду Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Якщо відповідний пакет npm недоступний у вашому реєстрі, зберіть його з вихідного коду.
Виконайте в окремому каталозі для інструментів:

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

У PowerShell скористайтеся [посібником зі збирання з вихідного коду](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
і встановіть `$env:INSPECTOR_CLI = $inspector`. Замість `$env:INSPECTOR_CLI` використовуйте
нижче, а кожен кінцевий `"$INSPECTOR_CLI"` замініть `\` на зворотну лапку.
Перш ніж запускати команди Inspector, поверніться до каталогу прикладу на Rust.
Inspector фільтрує змінні середовища сервера. Для локальної інсталяції Rust у межах сеансу
інсталяції, передавайте `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, а
`CARGO_TARGET_DIR` явно, використовуючи кілька параметрів `-e KEY=VALUE` перед `--`.

Inspector запускає власну копію сервера, тому не потрібно залишати запущеним сервер
із кроку 2.

Щоб переглянути список інструментів, виконайте:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Ви маєте побачити інструмент `add` з його `a` і `b` числовими параметрами.

Щоб викликати інструмент, виконайте:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Повернутий вміст інструмента має містити `3` і вказувати на відсутність помилки інструмента.

Inspector показує вміст інструмента, а не повний конверт передавання даних. Необроблені
тести протоколу окремо перевіряють `resultType: "complete"`. Параметр
`--protocol-era modern` вибирає протокол на основі виявлення.

## Чого ви навчилися

Надавати типізований інструмент-калькулятор через stdio та знаходити його за допомогою
самодостатнього запиту MCP.

## Усунення несправностей

Якщо Inspector не може запустити сервер, перевірте, чи встановлено Rust і Cargo
і чи виконується `cargo build --locked` у цьому каталозі.

## Перевірте себе

Чи потрібно, щоб сервер із кроку 2 залишався запущеним для Inspector? Ні. Наведені
команди Inspector запускають власний сервер.

## Підсумок

Inspector запускає сервер і викликає його інструмент додавання через stdio.

## Що далі

Продовжте з уроку [про вашого першого клієнта](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->