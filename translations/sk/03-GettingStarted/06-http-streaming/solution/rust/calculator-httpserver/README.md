# Server Streamable HTTP v jazyku Rust

Táto lekcia vychádza zo špecifikácie [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite lokálny kalkulačný server v jazyku Rust cez Streamable HTTP.

## Čo sa naučíte

Poskytovať a testovať nástroj na sčítanie cez HTTP.

## Požiadavky

Použite oficiálne Rust SDK `rmcp` 3.12.1 a Node.js pre Inspector.
Použite Rust 1.100.1 (edícia 2024).
Príkazy nižšie spúšťajte z tohto adresára.
Pozrite si [lekciu o Streamable HTTP](../../../README.md).

## -1- Nainštalujte závislosti a zostavte projekt

```bash
cargo build --locked
```

## -2- Spustite ukážku

```bash
cargo run --locked
```

Server počúva na adrese `http://127.0.0.1:8000` a poskytuje MCP cez Streamable HTTP
na adrese `/mcp`. Pripravte Inspector CLI 2.18.0 zostavený zo zdrojového kódu podľa pokynov v časti
[pokyny pre prvý server](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
a potom ho otestujte v režime moderného protokolu:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Volanie nástroja vracia text `6` s `isError: false`. V PowerShelli použite
`$env:INSPECTOR_CLI` namiesto `"$INSPECTOR_CLI"` a každé koncové
`\` nahraďte spätným apostrofom.

Toto je lokálna ukážka určená na učenie bez overovania, nie nasadenie do produkcie.
Server sa viaže iba na loopback a kontroluje hlavičku `Host` . Požiadavky z prehliadača s hlavičkou
`Origin` sú odmietnuté; klienti príkazového riadka bez `Origin` sú povolení.

Každá požiadavka nesie vlastný kontext protokolu v `_meta` a štandardnú hlavičku
`Mcp-Method` hlavičky (`Mcp-Name` pri volaniach nástrojov). Server používa bezstavové
odpovede, nie inicializačné nadviazanie spojenia, ID relácií ani prúd udalostí GET.

## -3- Otestujte ukážku

```bash
cargo test --locked
```

Testy sa viažu na nepoužívaný loopback port a overujú zisťovanie, výpis a sčítanie
pomocou oficiálneho klienta Rust a priamych požiadaviek HTTP. Kontrolujú typy výsledkov,
pokyny na ukladanie výpisov do vyrovnávacej pamäte, nepodporované verzie, odmietnuté pôvody a názvy hostiteľov prehliadača
a absenciu ID relácie a koncového bodu GET.

## Čo ste sa naučili

Poskytovať kalkulačný nástroj cez bezstavové Streamable HTTP s kontextom pre každú požiadavku.

## Riešenie problémov

Ak sa Inspector nedokáže pripojiť, skontrolujte, či server beží na porte 8000 a
či port nepoužíva iný proces.

## Overte si svoje znalosti

Je loopback server nasadením do produkcie? Nie. Neoveruje totožnosť
volajúcich a je určený na lokálne učenie.

## Zhrnutie

Server poskytuje lokálny nástroj na sčítanie cez HTTP bez overovania.

## Čo ďalej

Pokračujte s [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->