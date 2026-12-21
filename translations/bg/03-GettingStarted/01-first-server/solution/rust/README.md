# Първи сървър на Rust

Този урок е насочен към [спецификацията на MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Този пример използва официалния Rust SDK `rmcp` 3.12.1.

Стартирайте локален Rust сървър, който предоставя инструмент за събиране.

## Какво ще научите

Стартирайте сървъра през stdio и проверете инструмента му.

## Предварителни изисквания

Използвайте Rust 1.100.1 (издание 2024); вижте [rustup](https://rustup.rs/). Командите на Inspector
също изискват [Node.js](https://nodejs.org/).
Изпълнете командите по-долу от тази директория.
Прегледайте [урока „Първи сървър“](../../README.md).

## -1- Инсталиране на зависимостите и компилиране на проекта

```bash
cargo build --locked
```

## -2- Стартиране на примера

```bash
cargo run --locked
```

Сървърът използва транспорта stdio и чака клиент на stdin. Cargo може да
отпечата информация за компилацията. Натиснете `Ctrl+C` за да го спрете.

## -3- Тестване на примера

Изпълнете тестовете за аритметика, официалния SDK клиент и суровия протокол:

```bash
cargo test --locked
```

Клиентът използва `server/discover`, след което изпраща версия и възможности във всяка
заявка `_meta`. Ръкостискане за инициализация не е необходимо. Тестовете проверяват също
`resultType`, подсказки за кеширане и отхвърляне на неподдържана версия на протокола.

### Подготовка на MCP Inspector 2.18.0

Командите по-долу използват CLI, компилиран от
[официалния изходен код на Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Ако съответният npm пакет не е наличен във вашия регистър, компилирайте от изходния код.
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

В PowerShell използвайте [ръководството за компилиране от изходния код](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
след това задайте `$env:INSPECTOR_CLI = $inspector`. Използвайте `$env:INSPECTOR_CLI` вместо
на `"$INSPECTOR_CLI"` по-долу и заменете всяко крайно `\` с обратна кавичка.
Върнете се в директорията на примера с Rust, преди да изпълните командите на Inspector.
Inspector филтрира средата на сървъра. За локална инсталация на Rust за сесията, предайте
инсталация на Rust за сесията, предайте `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`и
`CARGO_TARGET_DIR` изрично с повтарящи се `-e KEY=VALUE` опции преди `--`.

Inspector стартира собствено копие на сървъра, така че не е нужно да оставяте копието
от стъпка 2 да работи.

За да изведете списъка с инструментите, изпълнете:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Трябва да видите инструмента `add` инструмента с неговите `a` и `b` числови параметри.

За да извикате инструмента, изпълнете:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Върнатото съдържание на инструмента трябва да включва `3` и да показва, че няма грешка на инструмента.

Inspector показва съдържанието на инструмента, а не пълния пакет на протокола. Суровите
протоколни тестове отделно проверяват `resultType: "complete"`. Опцията
`--protocol-era modern` избира протокола, базиран на откриване.

## Какво научихте

Предоставете типизиран инструмент за калкулатор през stdio и го открийте с
самостоятелна MCP заявка.

## Отстраняване на неизправности

Ако Inspector не може да стартира сървъра, проверете дали Rust и Cargo са инсталирани
и дали `cargo build --locked` се изпълнява успешно в тази директория.

## Проверка на знанията

Трябва ли Inspector да остави сървъра от стъпка 2 да работи? Не. Показаните
команди на Inspector стартират собствен сървър.

## Обобщение

Inspector стартира сървъра и извиква инструмента му за събиране през stdio.

## Какво следва

Продължете с [първия си клиент](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->