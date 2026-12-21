# Server Rust Streamable HTTP

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spusťte lokální kalkulační server v Rustu přes Streamable HTTP.

## Co se naučíte

Jak přes HTTP zpřístupnit a otestovat nástroj pro sčítání.

## Požadavky

Použijte oficiální Rust SDK `rmcp` 3.12.1 a Node.js pro Inspector.
Použijte Rust 1.100.1 (edici 2024).
Příkazy níže spusťte z tohoto adresáře.
Projděte si [lekci Streamable HTTP](../../../README.md).

## -1- Nainstalujte závislosti a sestavte projekt

```bash
cargo build --locked
```

## -2- Spusťte ukázku

```bash
cargo run --locked
```

Server naslouchá na `http://127.0.0.1:8000` a zpřístupňuje MCP přes Streamable HTTP
na adrese `/mcp`. Připravte zdrojově sestavené CLI Inspector 2.18.0 podle pokynů v části
[první pokyny k serveru](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
a poté ho otestujte v moderním režimu protokolu:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Volání nástroje vrátí text `6` s `isError: false`. V PowerShellu použijte
`$env:INSPECTOR_CLI` místo `"$INSPECTOR_CLI"` a každý koncový
`\` nahraďte zpětným apostrofem.

Jde o lokální výukovou ukázku bez ověřování, nikoli o produkční nasazení.
Naslouchá pouze na loopbacku a kontroluje hlavičku `Host` hlavičku. Požadavky prohlížeče s
`Origin` hlavičkou jsou odmítnuty; klienti příkazového řádku bez `Origin` jsou povoleni.

Každý požadavek nese vlastní kontext protokolu v `_meta` a standardní
`Mcp-Method` hlavičce (`Mcp-Name` pro volání nástrojů). Server používá stavové
odpovědi, nikoli inicializační handshake, ID relací ani stream událostí GET.

## -3- Otestujte ukázku

```bash
cargo test --locked
```

Testy naslouchají na nepoužívaném portu loopbacku a ověřují zjišťování, výpis a sčítání
pomocí oficiálního klienta Rust a nezpracovaných požadavků HTTP. Kontrolují typy výsledků,
nápovědy pro ukládání seznamů do mezipaměti, nepodporované verze, odmítnuté původy a hostitele prohlížeče
a nepřítomnost ID relace a koncového bodu GET.

## Co jste se naučili

Jak zpřístupnit kalkulační nástroj přes stavové Streamable HTTP s kontextem pro každý požadavek.

## Řešení problémů

Pokud se Inspector nemůže připojit, zkontrolujte, zda server běží na portu 8000 a
zda port nepoužívá jiný proces.

## Ověřte své znalosti

Je server naslouchající na loopbacku produkčním nasazením? Ne. Neověřuje
volající a je určen k lokálnímu učení.

## Shrnutí

Server zpřístupňuje lokální nástroj pro sčítání přes HTTP bez ověřování.

## Co dál

Pokračujte nástrojem [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->