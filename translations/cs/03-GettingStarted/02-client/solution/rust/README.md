# Klient kalkulačky v Rustu

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tento příklad používá oficiální SDK Rustu `rmcp` 3.12.1.

Spusťte klienta, který spustí místní server kalkulačky v Rustu.

## Co se naučíte

Vyhledat server a zavolat jeho nástroj pro sčítání přes stdio.

## Předpoklady

Použijte Rust 1.100.1 (edice 2024). Tento klient spouští
[první server v Rustu](../../../01-first-server/solution/rust/README.md) pomocí
`cargo run --quiet --locked`; není potřeba instalovat .NET.
Použijte úplnou kopii repozitáře a spouštějte příkazy z tohoto adresáře.
Projděte si [první lekci o klientech](../../README.md).

## -1- Nainstalujte závislosti a sestavte projekt

```bash
cargo build --locked
```

## -2- Spusťte ukázku

```bash
cargo run --locked
```

Server nemusíte spouštět sami. Klient vypíše `add` nástroj
a ohlásí `Result: 5`; protokoly serveru se zobrazí také na stderr. Další podrobnosti o zjišťování
závisí na serveru.

Klient výslovně vybírá režim zjišťování namísto zastaralého režimu
inicializace SDK. Každý požadavek obsahuje svou verzi a možnosti klienta;
server nepodporované verze odmítne.

## -3- Otestujte ukázku

```bash
cargo test --locked
```

Test základní funkčnosti spustí tohoto klienta, který zjistí skutečný server v Rustu a vypíše
jeho nástroje a zavolá `add`.

## Co jste se naučili

Spustit server jako podřízený proces a používat zjišťování, výpis nástrojů a jejich volání
přes stdio.

## Řešení problémů

Pokud klient nedokáže spustit server, zkontrolujte, zda jsou dostupné Rust a Cargo
a zda ve vaší kopii repozitáře existuje odkazované řešení prvního serveru.

## Ověřte si své znalosti

Spouštíte server samostatně? Ne. Klient jej spustí jako podřízený
proces.

## Shrnutí

Klient spustí server v Rustu a zavolá jeho nástroj pro sčítání.

## Co dál

Pokračujte [lekcí o klientech LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->