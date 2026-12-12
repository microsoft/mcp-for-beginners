# Klient kalkulačky v jazyku Rust

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Táto ukážka používa oficiálne SDK pre Rust `rmcp` 3.12.1.

Spustite klienta, ktorý spúšťa lokálny server kalkulačky v jazyku Rust.

## Čo sa naučíte

Objavte server a zavolajte jeho nástroj na sčítanie cez stdio.

## Predpoklady

Použite Rust 1.100.1 (edíciu 2024). Tento klient spúšťa
[prvý server v jazyku Rust](../../../01-first-server/solution/rust/README.md) pomocou
`cargo run --quiet --locked`; inštalácia .NET nie je potrebná.
Použite úplný klon úložiska a spúšťajte príkazy z tohto adresára.
Pozrite si [prvú lekciu o klientovi](../../README.md).

## -1- Inštalácia závislostí a zostavenie projektu

```bash
cargo build --locked
```

## -2- Spustenie ukážky

```bash
cargo run --locked
```

Server nemusíte spúšťať sami. Klient vypíše `add` nástroj
a nahlási `Result: 5`; protokoly servera sa zobrazujú aj na stderr. Ďalšie podrobnosti o zisťovaní
závisia od servera.

Klient výslovne vyberá režim zisťovania namiesto zastaraného režimu
inicializácie SDK. Každá požiadavka obsahuje svoju verziu a možnosti klienta;
server odmieta nepodporované verzie.

## -3- Otestovanie ukážky

```bash
cargo test --locked
```

Test dymovou skúškou spustí tohto klienta, ktorý objaví skutočný server v jazyku Rust a vypíše
jeho nástroje a zavolá `add`.

## Čo ste sa naučili

Spustiť server ako podriadený proces a používať zisťovanie, výpis nástrojov a volania nástrojov
cez stdio.

## Riešenie problémov

Ak klient nedokáže spustiť server, skontrolujte, či sú k dispozícii Rust a Cargo
a či sa vo vašom klone úložiska nachádza prepojené riešenie prvého servera.

## Overte si svoje porozumenie

Spúšťate server samostatne? Nie. Klient ho spúšťa ako podriadený
proces.

## Zhrnutie

Klient spúšťa server v jazyku Rust a volá jeho nástroj na sčítanie.

## Čo ďalej

Pokračujte [lekciou o klientovi LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->