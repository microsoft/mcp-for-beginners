# Klient kalkulačky v jazyku Rust

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Táto ukážka používa oficiálnu súpravu SDK pre Rust `rmcp` 3.12.1.

Spustite klienta, ktorý spustí lokálny server kalkulačky v jazyku Rust.

## Čo sa naučíte

Vyhľadáte server a zavoláte jeho nástroj na sčítanie cez stdio.

## Predpoklady

Použite Rust 1.100.1 (edícia 2024). Tento klient spúšťa
[prvý server v jazyku Rust](../../../01-first-server/solution/rust/README.md) pomocou
`cargo run --quiet --locked`; inštalácia .NET nie je potrebná.
Použite úplný klon repozitára a príkazy spúšťajte z tohto adresára.
Pozrite si [lekciu prvého klienta](../../README.md).

## -1- Nainštalujte závislosti a zostavte projekt

```bash
cargo build --locked
```

## -2- Spustite ukážku

```bash
cargo run --locked
```

Server nemusíte spúšťať sami. Klient vypíše `add` nástroj
a oznámi `Result: 5`; na stderr sa zobrazujú aj záznamy servera. Ďalšie podrobnosti o zisťovaní
závisia od servera.

Klient výslovne vyberá režim zisťovania namiesto zastaraného režimu
inicializácie. Každá požiadavka obsahuje informácie o verzii a schopnostiach klienta;
server odmietne nepodporované verzie.

## -3- Otestujte ukážku

```bash
cargo test --locked
```

Test základnej funkčnosti spustí tohto klienta, ktorý vyhľadá skutočný server v jazyku Rust a vypíše
jeho nástroje a zavolá `add`.

## Čo ste sa naučili

Spustiť server ako podproces a používať zisťovanie, vypisovanie nástrojov a ich volanie cez stdio.
cez stdio.

## Riešenie problémov

Ak klient nedokáže spustiť server, skontrolujte, či sú Rust a Cargo k dispozícii
a či sa v klone vášho repozitára nachádza prepojené riešenie prvého servera.

## Overte si, čo ste sa naučili

Spúšťate server samostatne? Nie. Klient ho spúšťa ako podriadený
proces.

## Zhrnutie

Klient spúšťa server v jazyku Rust a volá jeho nástroj na sčítanie.

## Čo ďalej

Pokračujte lekciou [klienta LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->