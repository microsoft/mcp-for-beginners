# Первый сервер на Rust

В этом уроке рассматривается [спецификация MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

В этом примере используется официальный SDK Rust `rmcp` 3.12.1.

Запустите локальный сервер Rust, предоставляющий инструмент сложения.

## Чему вы научитесь

Запустить сервер через stdio и изучить его инструмент.

## Предварительные требования

Используйте Rust 1.100.1 (редакцию 2024); см. [rustup](https://rustup.rs/). Inspector
команды также требуют [Node.js](https://nodejs.org/).
Выполняйте приведенные ниже команды из этого каталога.
Ознакомьтесь с [уроком о первом сервере](../../README.md).

## -1- Установите зависимости и соберите проект

```bash
cargo build --locked
```

## -2- Запустите пример

```bash
cargo run --locked
```

Сервер использует транспорт stdio и ожидает клиента в stdin. Cargo может
выводить сведения о сборке. Нажмите `Ctrl+C` чтобы остановить его.

## -3- Проверьте пример

Выполните тесты арифметики, клиента официального SDK и необработанного протокола:

```bash
cargo test --locked
```

Клиент использует `server/discover`, затем отправляет версию и возможности в каждом
запросе `_meta`. Рукопожатие инициализации не требуется. Тесты также проверяют
`resultType`, подсказки кэша списка и отклонение неподдерживаемой версии протокола.

### Подготовьте MCP Inspector 2.18.0

В приведенных ниже командах используется CLI, собранный из
[официального исходного кода Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Если соответствующий пакет npm недоступен в вашем реестре, соберите его из исходного кода.
В отдельном каталоге для инструментов выполните:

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

В PowerShell используйте [руководство по сборке из исходного кода](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
затем задайте `$env:INSPECTOR_CLI = $inspector`. Используйте `$env:INSPECTOR_CLI` вместо
ниже `"$INSPECTOR_CLI"` каждый завершающий `\` обратной кавычкой.
Перед выполнением команд Inspector вернитесь в каталог примера Rust.
Inspector фильтрует окружение сервера. Для установки Rust, используемой только в текущем сеансе,
передайте `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, а
`CARGO_TARGET_DIR` явно с помощью повторяющихся `-e KEY=VALUE` параметров перед `--`.

Inspector запускает собственную копию сервера, поэтому нет необходимости оставлять работающим сервер
из шага 2.

Чтобы вывести список инструментов, выполните:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Вы должны увидеть инструмент `add` с параметрами `a` и `b` типа number.

Чтобы вызвать инструмент, выполните:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

В возвращенном содержимом инструмента должны присутствовать `3` и указание на отсутствие ошибки инструмента.

Inspector отображает содержимое инструмента, а не полную оболочку передачи данных. Необработанные
протокольные тесты отдельно проверяют `resultType: "complete"`. Параметр
`--protocol-era modern` выбирает протокол на основе обнаружения.

## Что вы узнали

Предоставьте типизированный инструмент калькулятора через stdio и обнаружьте его с помощью
автономного запроса MCP.

## Устранение неполадок

Если Inspector не удается запустить сервер, убедитесь, что Rust и Cargo установлены
и что команда `cargo build --locked` выполняется успешно в этом каталоге.

## Проверьте себя

Нужно ли, чтобы сервер из шага 2 продолжал работать для Inspector? Нет. Показанные команды
Inspector запускают собственный сервер.

## Итоги

Inspector запускает сервер и вызывает его инструмент сложения через stdio.

## Что дальше

Продолжите с [первым клиентом](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->