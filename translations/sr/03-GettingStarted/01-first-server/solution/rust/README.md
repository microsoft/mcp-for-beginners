# Први сервер на језику Rust

Ова лекција је намењена верзији [спецификације MCP-а 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Овај пример користи званични Rust SDK `rmcp` 3.12.1.

Покрените локални сервер на језику Rust који нуди алат за сабирање.

## Шта ћете научити

Покрените сервер преко stdio-а и прегледајте његов алат.

## Предуслови

Користите Rust 1.100.1 (издање 2024); погледајте [rustup](https://rustup.rs/). Команде за Inspector
такође захтевају [Node.js](https://nodejs.org/).
Покрените команде у наставку из овог директоријума.
Погледајте [лекцију о првом серверу](../../README.md).

## -1- Инсталирајте зависности и изградите пројекат

```bash
cargo build --locked
```

## -2- Покрените пример

```bash
cargo run --locked
```

Сервер користи stdio транспорт и чека клијента на stdin-у. Cargo може да
прикаже информације о изградњи. Притисните `Ctrl+C` да бисте га зауставили.

## -3- Тестирајте пример

Покрените тестове аритметике, клијента званичног SDK-а и сировог протокола:

```bash
cargo test --locked
```

Клијент користи `server/discover`, а затим шаље верзију и могућности у сваком
захтеву `_meta`. Размена иницијализације није потребна. Тестови такође проверавају
`resultType`, назнаке за кеширање листа и одбијање неподржане верзије протокола.

### Припремите MCP Inspector 2.18.0

Команде у наставку користе CLI изграђен из
[званичног изворног кода за Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Ако одговарајући npm пакет није доступан у вашем регистру, изградите га из изворног кода.
У засебном директоријуму за алате покрените:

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

У PowerShell-у користите [упутство за изградњу изворног кода](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
а затим подесите `$env:INSPECTOR_CLI = $inspector`. Уместо `$env:INSPECTOR_CLI` овде користите
уместо `"$INSPECTOR_CLI"` испод, а сваку завршну `\` замените обрнутим апострофом.
Вратите се у директоријум Rust примера пре покретања команди за Inspector.
Inspector филтрира окружење сервера. Ако је Rust инсталиран само за текућу сесију,
проследите `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`и
`CARGO_TARGET_DIR` изричито, помоћу поновљених опција `-e KEY=VALUE` пре покретања `--`.

Inspector покреће сопствену копију сервера, тако да не морате да оставите ону
из корака 2 покренуту.

Да бисте приказали алате, покрените:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Требало би да видите алат `add` са аргументима `a` и `b` бројевног типа.

Да бисте позвали алат, покрените:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Враћени садржај алата треба да садржи `3` и да показује да нема грешке алата.

Inspector приказује садржај алата, а не комплетни омотач поруке на жици. Сирови
тестови протокола засебно проверавају `resultType: "complete"`. Опција
`--protocol-era modern` бира протокол заснован на откривању.

## Шта сте научили

Изложите типизирани алат калкулатора преко stdio-а и откријте га помоћу
самосталног MCP захтева.

## Решавање проблема

Ако Inspector не може да покрене сервер, проверите да ли су Rust и Cargo инсталирани
и да ли команда `cargo build --locked` успешно ради у овом директоријуму.

## Проверите своје разумевање

Да ли сервер из корака 2 мора да остане покренут да би Inspector радио? Не. Приказане
команде за Inspector покрећу сопствени сервер.

## Резиме

Inspector покреће сервер и позива његов алат за сабирање преко stdio-а.

## Шта следи

Наставите са [својим првим клијентом](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->