# Rust klijent za Streamable HTTP

Ova lekcija namijenjena je [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pokrenite Rust klijent koji se povezuje sa zasebnim lokalnim poslužiteljem kalkulatora.

## Što ćete naučiti

Pronaći i pozvati MCP alat putem Streamable HTTP-a.

## Preduvjeti

Koristite službeni Rust SDK `rmcp` i potpuni klon repozitorija koji sadrži
poslužitelj u susjednom direktoriju.
Koristite Rust 1.100.1 (izdanje 2024.).
Proučite lekciju o [Streamable HTTP-u](../../../README.md).

## -1- Pokrenite poslužitelj Streamable HTTP

U ovom klijentskom direktoriju otvorite terminal i pokrenite:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Ostavite terminal s poslužiteljem otvorenim. Otvorite drugi terminal u ovom klijentskom direktoriju
za sljedeće korake.

## -2- Instalirajte ovisnosti i izgradite projekt

```bash
cargo build --locked
```

## -3- Pokrenite primjer

```bash
cargo run --locked
```

Klijent izlistava `add` alat i prikazuje `Result: 5`. Ostale pojedinosti otkrivanja
ovise o poslužitelju.

Zadana krajnja točka je `http://127.0.0.1:8000/mcp`. Da biste odabrali drugi lokalni
poslužitelj, proslijedite njegov URL: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

Klijent izričito odabire način otkrivanja. SDK u svakom zahtjevu šalje verziju protokola i mogućnosti klijenta
u svakom zahtjevu `_meta`, uz standardna
`Mcp-Method` i `Mcp-Name` zaglavlja. Ne koristi se rukovanje inicijalizacijom ni ID sesije
.

## -4- Testirajte primjer

```bash
cargo test --locked
```

Test pokreće ovaj klijent uz testno okruženje s povratnom petljom i provjerava stvarne
metapodatke i zaglavlja zahtjeva, otkrivanje, izlistavanje i zbrajanje.

## Što ste naučili

Pronaći i pozivati alate putem bezsesijskog Streamable HTTP-a.

## Otklanjanje poteškoća

Ako se klijent ne može povezati, provjerite radi li poslužitelj u susjednom direktoriju na
URL-u koji je proslijeđen klijentu i koristi li neki drugi proces taj priključak.

## Provjerite svoje razumijevanje

Pokreće li HTTP klijent poslužitelj? Ne. Pokrenite poslužitelj u zasebnom
terminalu prije pokretanja klijenta.

## Sažetak

Klijent pronalazi poslužitelj kalkulatora i poziva ga putem HTTP-a.

## Što slijedi

Nastavite s [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->