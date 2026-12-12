# Първи сървър с Rust

Този урок е съобразен със [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Този пример използва официалния Rust SDK `rmcp` 3.12.1.

Стартирайте локален Rust сървър, който предоставя инструмент за събиране.

## Какво ще научите

Стартирайте сървъра чрез stdio и разгледайте инструмента му.

## Предварителни изисквания

Използвайте Rust 1.100.1 (издание 2024); вижте [rustup](https://rustup.rs/). Инспекторът
командите също изискват [Node.js](https://nodejs.org/).
Изпълнете командите по-долу от тази директория.
Прегледайте урока за [първия сървър](../../README.md).

## -1- Инсталирайте зависимостите и изградете проекта

```bash
cargo build --locked
```

## -2- Стартирайте примера

```bash
cargo run --locked
```

Сървърът използва транспорта stdio и изчаква клиент на stdin. Cargo може да
изведе информация за компилацията. Натиснете `Ctrl+C` за да го спрете.

## -3- Тествайте примера

Изпълнете тестовете за аритметика, официалния SDK клиент и необработения протокол:

```bash
cargo test --locked
```

Клиентът използва `server/discover`, след което изпраща версията и възможностите във всяка
заявка `_meta`. Не е необходима инициализационна процедура за установяване на връзката. Тестовете проверяват също
`resultType`, подсказките за кеширане при изброяване и отхвърлянето на неподдържана версия на протокола.

### Подгответе MCP Inspector 2.18.0

В командите по-долу се използва CLI, създаден от
[официалния изходен код на Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Ако съответният npm пакет не е наличен във вашия регистър, изградете го от изходния код.
В отделна директория за инструменти изпълнете:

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

В PowerShell използвайте [ръководството за изграждане от изходния код](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
и след това задайте `$env:INSPECTOR_CLI = $inspector`. Вместо `$env:INSPECTOR_CLI` използвайте
по-долу, а всяка крайна `"$INSPECTOR_CLI"` заменете `\` с обратна кавичка.
Преди да изпълните командите на Inspector, върнете се в директорията на Rust примера.
Inspector филтрира средата на сървъра. Ако Rust е инсталиран само за текущата сесия,
предайте `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`и
`CARGO_TARGET_DIR` изрично с повтарящи се `-e KEY=VALUE` опции преди `--`.

Inspector стартира свое копие на сървъра, затова не е необходимо да оставяте
стартиран този от стъпка 2.

За да изведете списъка с инструментите, изпълнете:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Трябва да видите инструмента `add` с параметрите си `a` и `b` за числа.

За да извикате инструмента, изпълнете:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Върнатото съдържание на инструмента трябва да включва `3` и да показва, че не е възникнала грешка в инструмента.

Inspector показва съдържанието на инструмента, а не целия конверт на протокола по мрежата. Необработените
тестове на протокола проверяват отделно `resultType: "complete"`. Опцията
`--protocol-era modern` избира протокола чрез откриване.

## Какво научихте

Предоставете типизиран инструмент за калкулатор чрез stdio и го открийте с
самостоятелна MCP заявка.

## Отстраняване на неизправности

Ако Inspector не може да стартира сървъра, проверете дали Rust и Cargo са инсталирани
и дали `cargo build --locked` се изпълнява успешно в тази директория.

## Проверете знанията си

Трябва ли сървърът от стъпка 2 да продължи да работи, за да използвате Inspector? Не. Показаните
команди на Inspector стартират собствен сървър.

## Обобщение

Inspector стартира сървъра и извиква инструмента му за събиране чрез stdio.

## Какво следва

Продължете с [първия си клиент](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->