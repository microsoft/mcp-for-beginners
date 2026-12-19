# První server v Rustu

Tato lekce je zaměřena na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tato ukázka používá oficiální SDK pro Rust `rmcp` 3.12.1.

Spusťte místní server v Rustu, který zpřístupňuje nástroj pro sčítání.

## Co se naučíte

Spustit server přes stdio a prohlédnout si jeho nástroj.

## Předpoklady

Použijte Rust 1.100.1 (edici 2024); viz [rustup](https://rustup.rs/). Inspector
také vyžadují [Node.js](https://nodejs.org/).
Níže uvedené příkazy spusťte z tohoto adresáře.
Projděte si lekci [prvního serveru](../../README.md).

## -1- Nainstalujte závislosti a sestavte projekt

```bash
cargo build --locked
```

## -2- Spusťte ukázku

```bash
cargo run --locked
```

Server používá přenos stdio a čeká na klienta na stdin. Cargo může
vypsat informace o sestavení. Stisknutím `Ctrl+C` jej zastavíte.

## -3- Otestujte ukázku

Spusťte testy aritmetiky, klienta oficiálního SDK a surového protokolu:

```bash
cargo test --locked
```

Klient používá `server/discover`, poté v každém
požadavku `_meta`. Inicializační handshake není potřeba. Testy také kontrolují
`resultType`, nápovědy pro ukládání do mezipaměti při výpisu a odmítnutí nepodporované verze protokolu.

### Připravte MCP Inspector 2.18.0

Níže uvedené příkazy používají CLI sestavené ze zdrojového kódu
[oficiálního zdrojového kódu Inspectoru 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Pokud odpovídající balíček npm není ve vašem registru dostupný, sestavte jej ze zdrojového kódu.
V samostatném adresáři pro nástroje spusťte:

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

V PowerShellu použijte [průvodce sestavením ze zdrojového kódu](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
a poté nastavte `$env:INSPECTOR_CLI = $inspector`a `$env:INSPECTOR_CLI` namísto
hodnoty `"$INSPECTOR_CLI"` níže a nahraďte každé koncové `\` zpětným apostrofem.
Před spuštěním příkazů Inspectoru se vraťte do adresáře ukázky v Rustu.
Inspector filtruje prostředí serveru. Pokud máte Rust nainstalovaný pouze pro aktuální relaci,
předejte `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`a také
`CARGO_TARGET_DIR` výslovně pomocí opakovaných voleb `-e KEY=VALUE` před `--`.

Inspector spustí vlastní kopii serveru, takže tu
z kroku 2 nemusíte nechat běžet.

Seznam nástrojů zobrazíte příkazem:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Měli byste vidět nástroj `add` s jeho parametry `a` a `b` číselného typu.

Nástroj zavoláte příkazem:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Vrácený obsah nástroje by měl obsahovat `3` a uvádět, že nedošlo k chybě nástroje.

Inspector zobrazuje obsah nástroje, nikoli celý obal zprávy na drátě. Surové
testy protokolu samostatně ověřují `resultType: "complete"`. Volba
`--protocol-era modern` vybírá protokol založený na zjišťování.

## Co jste se naučili

Zpřístupnit typovaný nástroj kalkulačky přes stdio a objevit jej pomocí
samostatného požadavku MCP.

## Řešení potíží

Pokud Inspector nedokáže spustit server, zkontrolujte, zda jsou nainstalovány Rust a Cargo
a zda v tomto adresáři `cargo build --locked` proběhne úspěšně.

## Ověřte si znalosti

Musí server z kroku 2 zůstat spuštěný, aby jej Inspector mohl používat? Ne. Uvedené
příkazy Inspectoru spustí vlastní server.

## Shrnutí

Inspector spustí server a zavolá jeho nástroj pro sčítání přes stdio.

## Co dál

Pokračujte lekcí [svého prvního klienta](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->