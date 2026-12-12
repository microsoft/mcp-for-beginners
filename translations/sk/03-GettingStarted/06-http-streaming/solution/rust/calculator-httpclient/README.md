# Klient Rustu pre Streamable HTTP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite klienta Rustu oproti samostatnému lokálnemu kalkulačkovému serveru.

## Čo sa naučíte

Objavovať a volať nástroj MCP cez Streamable HTTP.

## Predpoklady

Použite oficiálne Rust SDK `rmcp` a úplnú kópiu repozitára obsahujúcu
susedný server.
Použite Rust 1.100.1 (edíciu 2024).
Pozrite si [lekciu Streamable HTTP](../../../README.md).

## -1- Spustenie servera Streamable HTTP

V tomto adresári klienta otvorte terminál a spustite:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Nechajte terminál servera otvorený. Otvorte ďalší terminál v tomto adresári klienta
a pokračujte nasledujúcimi krokmi.

## -2- Inštalácia závislostí a zostavenie projektu

```bash
cargo build --locked
```

## -3- Spustenie ukážky

```bash
cargo run --locked
```

Klient vypíše nástroj `add` a oznámi `Result: 5`. Ďalšie podrobnosti o zisťovaní
závisia od servera.

Predvolený koncový bod je `http://127.0.0.1:8000/mcp`. Ak chcete vybrať iný lokálny
server, zadajte jeho URL: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

Klient explicitne vyberá režim zisťovania. SDK odosiela verziu protokolu a schopnosti klienta v hlavičke každej požiadavky
, ako aj štandardné `_meta`hlavičky
`Mcp-Method` a `Mcp-Name` hlavičky. Inicializačný handshake ani ID relácie sa
nepoužívajú.

## -4- Testovanie ukážky

```bash
cargo test --locked
```

Test spúšťa tohto klienta voči testovacej zostave na loopback rozhraní a overuje skutočné
metadáta požiadavky a hlavičky, zisťovanie, výpis zoznamu a sčítanie.

## Čo ste sa naučili

Objavovať a volať nástroje cez bezstavové Streamable HTTP.

## Riešenie problémov

Ak sa klient nedokáže pripojiť, skontrolujte, či je susedný server spustený na adrese
URL zadanej klientovi a či port nepoužíva iný proces.

## Skontrolujte, či ste porozumeli

Spúšťa HTTP klient server? Nie. Spustite server v samostatnom
termináli pred spustením klienta.

## Zhrnutie

Klient zisťuje kalkulačkový server a volá jeho nástroje cez HTTP.

## Čo ďalej

Pokračujte s [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->