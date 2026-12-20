# Klient Rust Streamable HTTP

Táto lekcia sa riadi [špecifikáciou MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite klienta Rust oproti samostatnému lokálnemu serveru kalkulačky.

## Čo sa naučíte

Vyhľadať a zavolať nástroj MCP cez Streamable HTTP.

## Predpoklady

Použite oficiálny Rust SDK `rmcp` 3.12.1 a úplný klon repozitára obsahujúci
server v susednom adresári.
Použite Rust 1.100.1 (edíciu 2024).
Pozrite si lekciu [o Streamable HTTP](../../../README.md).

## -1- Spustite server Streamable HTTP

V tomto adresári klienta otvorte terminál a spustite:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Nechajte terminál servera otvorený. V tomto adresári klienta otvorte ďalší terminál
pre nasledujúce kroky.

## -2- Nainštalujte závislosti a zostavte projekt

```bash
cargo build --locked
```

## -3- Spustite ukážku

```bash
cargo run --locked
```

Klient vypíše nástroj `add` a nahlási `Result: 5`. Ostatné informácie o zisťovaní
závisia od servera.

Predvolený koncový bod je `http://127.0.0.1:8000/mcp`. Ak chcete vybrať iný lokálny
server, zadajte jeho URL: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

Klient výslovne vyberá režim zisťovania. SDK v každej požiadavke odosiela verziu protokolu
a možnosti klienta `_meta`, ako aj štandardné
`Mcp-Method` a `Mcp-Name` hlavičky. Nepoužíva sa inicializačné nadviazanie spojenia ani ID relácie.
sa nepoužíva.

## -4- Otestujte ukážku

```bash
cargo test --locked
```

Test spúšťa tohto klienta oproti testovaciemu serveru na loopback adrese a kontroluje skutočné
metadáta a hlavičky požiadavky, zisťovanie, vypisovanie nástrojov a sčítanie.

## Čo ste sa naučili

Vyhľadávať nástroje a volať ich cez bezstavové Streamable HTTP.

## Riešenie problémov

Ak sa klient nedokáže pripojiť, skontrolujte, či server v susednom adresári beží na
URL zadanej klientovi a či port nepoužíva iný proces.

## Overte si porozumenie

Spúšťa HTTP klient server? Nie. Pred spustením klienta spustite server v samostatnom
termináli.

## Zhrnutie

Klient vyhľadáva server kalkulačky a volá jeho nástroje cez HTTP.

## Čo ďalej

Pokračujte s nástrojom [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->