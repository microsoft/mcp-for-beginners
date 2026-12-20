# Prvý server v Ruste

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Táto ukážka používa oficiálny SDK pre Rust `rmcp` 3.12.1.

Spustite lokálny server v Ruste, ktorý sprístupňuje nástroj na sčítanie.

## Čo sa naučíte

Spustiť server cez stdio a skontrolovať jeho nástroj.

## Požiadavky

Použite Rust 1.100.1 (edíciu 2024); pozrite si [rustup](https://rustup.rs/). Inšpektor
príkazy vyžadujú aj [Node.js](https://nodejs.org/).
Nasledujúce príkazy spúšťajte z tohto adresára.
Pozrite si [lekciu o prvom serveri](../../README.md).

## -1- Nainštalujte závislosti a zostavte projekt

```bash
cargo build --locked
```

## -2- Spustite ukážku

```bash
cargo run --locked
```

Server používa prenos stdio a čaká na klienta na štandardnom vstupe. Cargo môže
vypísať informácie o zostavení. Stlačením `Ctrl+C` ho zastavíte.

## -3- Otestujte ukážku

Spustite testy aritmetiky, klienta oficiálneho SDK a surového protokolu:

```bash
cargo test --locked
```

Klient používa `server/discover`, potom v každej
požiadavke `_meta`odosiela verziu a možnosti. Inicializačné podanie rúk nie je potrebné. Testy tiež kontrolujú
`resultType`, nápovedy pre vyrovnávaciu pamäť zoznamov a odmietnutie nepodporovanej verzie protokolu.

### Pripravte MCP Inspector 2.18.0

Nasledujúce príkazy používajú CLI zostavené zo zdrojového kódu
[oficiálneho zdrojového kódu Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Ak zodpovedajúci balík npm nie je dostupný vo vašom registri, zostavte ho zo zdrojového kódu.
V samostatnom adresári pre nástroje spustite:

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

V PowerShelli použite [návod na zostavenie zo zdrojového kódu](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
a potom nastavte `$env:INSPECTOR_CLI = $inspector`. Použite `$env:INSPECTOR_CLI` ako náhradu
za `"$INSPECTOR_CLI"` nižšie a každé koncové `\` nahraďte spätným apostrofom.
Pred spustením príkazov Inspector sa vráťte do adresára ukážky Rust.
Inspector filtruje prostredie servera. Ak používate inštaláciu Rust iba pre aktuálne
sedenie, odovzdajte `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`a
`CARGO_TARGET_DIR` výslovne pomocou opakovaných `-e KEY=VALUE` možností pred `--`.

Inspector spúšťa vlastnú kópiu servera, takže tú, ktorú ste spustili
v kroku 2, nemusíte nechať bežať.

Ak chcete vypísať nástroje, spustite:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Mali by ste vidieť nástroj `add` s parametrom `a` a `b` číselného typu.

Ak chcete nástroj zavolať, spustite:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Vrátený obsah nástroja by mal zahŕňať `3` a signalizovať, že nedošlo k chybe nástroja.

Inspector zobrazuje obsah nástroja, nie celý prenosový obal. Surové
protokolové testy samostatne overujú `resultType: "complete"`.
`--protocol-era modern` Možnosť vyberá protokol založený na zisťovaní.

## Čo ste sa naučili

Sprístupniť typovaný nástroj kalkulačky cez stdio a nájsť ho pomocou
samostatnej požiadavky MCP.

## Riešenie problémov

Ak Inspector nedokáže spustiť server, skontrolujte, či sú nainštalované Rust a Cargo
a či sa `cargo build --locked` v tomto adresári úspešne vykoná.

## Overte si, čo ste sa naučili

Musí server z kroku 2 naďalej bežať? Nie. Uvedené príkazy Inspector
spúšťajú vlastný server.

## Zhrnutie

Inspector spustí server a zavolá jeho nástroj na sčítanie cez stdio.

## Čo ďalej

Pokračujte [svojím prvým klientom](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->