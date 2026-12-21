# Rust poslužitelj za Streamable HTTP

Ova je lekcija usklađena sa specifikacijom [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pokrenite lokalni Rust poslužitelj kalkulatora putem Streamable HTTP-a.

## Što ćete naučiti

Poslužiti i testirati alat za zbrajanje putem HTTP-a.

## Preduvjeti

Upotrijebite službeni Rust SDK `rmcp` 3.12.1 i Node.js za Inspector.
Upotrijebite Rust 1.100.1 (izdanje 2024).
Pokrenite naredbe u nastavku iz ovog direktorija.
Pogledajte [lekciju o Streamable HTTP-u](../../../README.md).

## -1- Instalirajte ovisnosti i izgradite projekt

```bash
cargo build --locked
```

## -2- Pokrenite primjer

```bash
cargo run --locked
```

Poslužitelj sluša na `http://127.0.0.1:8000` i poslužuje MCP putem Streamable HTTP-a
na `/mcp`. Pripremite CLI Inspector 2.18.0 izgrađen iz izvornog koda prema uputama u
[prvim uputama za poslužitelj](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
zatim ga testirajte u modernom protokolnom načinu rada:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Poziv alata vraća tekst `6` s `isError: false`. U PowerShellu upotrijebite
`$env:INSPECTOR_CLI` umjesto `"$INSPECTOR_CLI"` i zamijenite svaki završni
`\` obrnutim apostrofom.

Ovo je lokalni primjer za učenje bez autentifikacije, a ne produkcijska implementacija.
Veže se samo na loopback adresu i provjerava zaglavlje `Host` . Zahtjevi preglednika sa zaglavljem
`Origin` se odbijaju; klijenti naredbenog retka bez zaglavlja `Origin` su dopušteni.

Svaki zahtjev prenosi vlastiti kontekst protokola u `_meta` i standardno zaglavlje
`Mcp-Method` zaglavlje (`Mcp-Name` za pozive alata). Poslužitelj koristi bezstanjске
odgovore, bez inicijalnog rukovanja, ID-jeva sesija ili GET toka događaja.

## -3- Testirajte primjer

```bash
cargo test --locked
```

Testovi vežu poslužitelj na neiskorišteni loopback priključak i provjeravaju otkrivanje, popisivanje i zbrajanje
pomoću službenog Rust klijenta i sirovih HTTP zahtjeva. Provjeravaju vrste rezultata,
napomene za predmemoriranje popisa, nepodržane verzije, odbijene izvore i domaćine preglednika
te izostanak ID-ja sesije i krajnje točke GET.

## Što ste naučili

Poslužiti alat kalkulatora putem bezstanjskog Streamable HTTP-a s kontekstom za svaki zahtjev.

## Otklanjanje poteškoća

Ako se Inspector ne može povezati, provjerite radi li poslužitelj na priključku 8000 i
koristi li neki drugi proces taj priključak.

## Provjerite svoje razumijevanje

Je li loopback poslužitelj produkcijska implementacija? Nije. Ne provjerava identitet
pozivatelja i namijenjen je lokalnom učenju.

## Sažetak

Poslužitelj putem HTTP-a izlaže lokalni alat za zbrajanje bez autentifikacije.

## Što slijedi

Nastavite s [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->