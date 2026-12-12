# Streamable HTTP server v jazyku Rust

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite lokálny kalkulačkový server v jazyku Rust cez Streamable HTTP.

## Čo sa naučíte

Poskytovať a testovať nástroj na sčítanie cez HTTP.

## Predpoklady

Použite oficiálny Rust SDK `rmcp` 3.12.1 a Node.js pre Inspector.
Použite Rust 1.100.1 (edície 2024).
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
na adrese `/mcp`. Pripravte CLI Inspector 2.18.0 zostavené zo zdrojového kódu podľa pokynov v
[prvých pokynoch k serveru](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
a potom ho otestujte v režime moderného protokolu:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Volanie nástroja vráti text `6` s `isError: false`. V prostredí PowerShell použite
`$env:INSPECTOR_CLI` namiesto `"$INSPECTOR_CLI"` a každé koncové
`\` nahraďte spätným apostrofom.

Toto je lokálna ukážka na učenie bez autentifikácie, nie nasadenie do produkcie.
Server sa viaže iba na adresu loopback a kontroluje hlavičku `Host` . Požiadavky prehliadača s hlavičkou
`Origin` sa odmietajú; klienti príkazového riadka bez hlavičky `Origin` sú povolení.

Každá požiadavka nesie vlastný kontext protokolu v `_meta` a štandardnej
`Mcp-Method` hlavičke (`Mcp-Name` pri volaní nástrojov). Server používa bezstavové
odpovede, nie inicializačné nadviazanie spojenia, ID relácií ani prúd udalostí GET.

## -3- Otestujte ukážku

```bash
cargo test --locked
```

Testy sa naviažu na nepoužívaný port loopback a overia zisťovanie, výpis a sčítanie
pomocou oficiálneho klienta Rust a surových požiadaviek HTTP. Kontrolujú typy výsledkov,
náznaky vyrovnávacej pamäte vo výpisoch, nepodporované verzie, odmietnuté zdroje a hostiteľov prehliadača
a neprítomnosť ID relácie a koncového bodu GET.

## Čo ste sa naučili

Poskytovať kalkulačkový nástroj cez bezstavové Streamable HTTP s kontextom pre každú požiadavku.

## Riešenie problémov

Ak sa Inspector nedokáže pripojiť, skontrolujte, či server beží na porte 8000 a
či port nepoužíva iný proces.

## Overte si svoje vedomosti

Je server na adrese loopback určený na produkčné nasadenie? Nie. Neautentifikuje
volajúcich a je určený na lokálne učenie.

## Zhrnutie

Server poskytuje lokálny nástroj na sčítanie cez HTTP bez autentifikácie.

## Čo ďalej

Pokračujte s nástrojom [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->