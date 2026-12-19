# Klient Rust pro Streamable HTTP

Tato lekce odpovídá [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spusťte klienta Rust proti samostatnému místnímu serveru kalkulačky.

## Co se naučíte

Vyhledat nástroj MCP a zavolat ho přes Streamable HTTP.

## Předpoklady

Použijte oficiální Rust SDK `rmcp` 3.12.1 a úplnou kopii repozitáře obsahující
sesterský server.
Použijte Rust 1.100.1 (edice 2024).
Projděte si lekci [Streamable HTTP](../../../README.md).

## -1- Spuštění serveru Streamable HTTP

Otevřete v tomto adresáři klienta terminál a spusťte:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Nechte terminál se serverem otevřený. V jiném terminálu otevřete tento adresář klienta
a pokračujte dalšími kroky.

## -2- Instalace závislostí a sestavení projektu

```bash
cargo build --locked
```

## -3- Spuštění ukázky

```bash
cargo run --locked
```

Klient vypíše nástroj `add` a oznámí `Result: 5`. Další podrobnosti o vyhledávání
závisí na serveru.

Výchozí koncový bod je `http://127.0.0.1:8000/mcp`. Chcete-li zvolit jiný místní
server, předejte jeho URL: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

Klient výslovně zvolí režim vyhledávání. SDK v každém požadavku odesílá verzi protokolu
a schopnosti klienta v každém požadavku `_meta`, a také standardní
`Mcp-Method` a `Mcp-Name` hlavičky. Nepoužívá se žádné inicializační navázání spojení ani ID relace
.

## -4- Otestování ukázky

```bash
cargo test --locked
```

Test spustí tohoto klienta proti testovacímu prostředí na loopbacku a ověří skutečná
metadata požadavků a hlavičky, vyhledávání, výpis i sčítání.

## Co jste se naučili

Vyhledávat nástroje a volat je přes bezstavové Streamable HTTP.

## Řešení potíží

Pokud se klient nemůže připojit, zkontrolujte, zda běží sesterský server na
adrese URL zadané klientovi a zda daný port nepoužívá jiný proces.

## Ověřte si, co jste se naučili

Spouští klient HTTP server? Ne. Před spuštěním klienta spusťte server v samostatném
terminálu.

## Shrnutí

Klient vyhledává na serveru kalkulačky přes HTTP a volá jeho nástroje.

## Co dál

Pokračujte nástrojem [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->