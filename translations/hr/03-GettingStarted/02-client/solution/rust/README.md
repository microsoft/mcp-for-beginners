# Rustov klijent za kalkulator

Ova je lekcija namijenjena specifikaciji [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ovaj primjer upotrebljava službeni Rust SDK `rmcp` 3.12.1.

Pokrenite klijent koji pokreće lokalni Rustov poslužitelj kalkulatora.

## Što ćete naučiti

Otkriti poslužitelj i pozvati njegov alat za zbrajanje putem stdio sučelja.

## Preduvjeti

Upotrijebite Rust 1.100.1 ((izdanje 2024.)). Ovaj klijent pokreće
[prvi Rustov poslužitelj](../../../01-first-server/solution/rust/README.md) s
`cargo run --quiet --locked`; instalacija .NET-a nije potrebna.
Klonirajte cijelo spremište i pokrenite naredbe iz ovog direktorija.
Pogledajte [prvu lekciju o klijentu](../../README.md).

## -1- Instalirajte ovisnosti i izgradite projekt

```bash
cargo build --locked
```

## -2- Pokrenite primjer

```bash
cargo run --locked
```

Ne morate sami pokretati poslužitelj. Klijent prikazuje popis `add` alata
i ispisuje `Result: 5`; zapisnici poslužitelja također se prikazuju na stderr. Ostale pojedinosti o otkrivanju
ovise o poslužitelju.

Klijent izričito odabire način otkrivanja umjesto naslijeđenog načina
Svaki zahtjev sadržava svoju verziju i mogućnosti klijenta;
poslužitelj odbacuje nepodržane verzije.

## -3- Testirajte primjer

```bash
cargo test --locked
```

Test brze provjere pokreće ovaj klijent, koji otkriva stvarni Rustov poslužitelj i prikazuje popis
njegovih alata te poziva `add`.

## Što ste naučili

Pokrenuti poslužitelj kao podređeni proces te upotrebljavati otkrivanje, popis alata i pozivanje alata
putem stdio sučelja.

## Otklanjanje poteškoća

Ako klijent ne može pokrenuti poslužitelj, provjerite jesu li Rust i Cargo dostupni
i postoji li povezano rješenje za prvi poslužitelj u kloniranom spremištu.

## Provjerite svoje razumijevanje

Pokrećete li poslužitelj zasebno? Ne. Klijent ga pokreće kao podređeni
proces.

## Sažetak

Klijent pokreće Rustov poslužitelj i poziva njegov alat za zbrajanje.

## Što slijedi

Nastavite s [lekcijom o LLM klijentu](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->