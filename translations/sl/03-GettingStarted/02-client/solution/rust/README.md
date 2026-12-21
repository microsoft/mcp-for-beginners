# Odjemalec kalkulatorja v Rustu

Ta lekcija je namenjena specifikaciji [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ta primer uporablja uradni SDK za Rust `rmcp` 3.12.1.

Zaženite odjemalca, ki zažene lokalni strežnik kalkulatorja v Rustu.

## Kaj se boste naučili

Odkrijte strežnik in prek stdio pokličite njegovo orodje za seštevanje.

## Predpogoji

Uporabite Rust 1.100.1 (izdaja 2024). Ta odjemalec zažene
[prvi strežnik v Rustu](../../../01-first-server/solution/rust/README.md) z
`cargo run --quiet --locked`; namestitev .NET ni potrebna.
Uporabite popoln klon repozitorija in ukaze zaženite iz tega imenika.
Oglejte si [lekcijo o prvem odjemalcu](../../README.md).

## -1- Namestite odvisnosti in zgradite projekt

```bash
cargo build --locked
```

## -2- Zaženite primer

```bash
cargo run --locked
```

Strežnika vam ni treba zagnati sami. Odjemalec izpiše `add` orodje
in poroča `Result: 5`; dnevniki strežnika se izpišejo tudi na stderr. Druge podrobnosti o odkrivanju
so odvisne od strežnika.

Odjemalec izrecno izbere način odkrivanja namesto zastarelega
načina inicializacije SDK-ja. Vsaka zahteva vključuje svojo različico in zmožnosti odjemalca;
strežnik zavrne nepodprte različice.

## -3- Preizkusite primer

```bash
cargo test --locked
```

Preizkus osnovnega delovanja zažene tega odjemalca, ki odkrije dejanski strežnik v Rustu in izpiše
njegova orodja ter pokliče `add`.

## Kaj ste se naučili

Zaženite strežnik kot podrejeni proces ter prek stdio uporabite odkrivanje, izpis orodij in klice orodij.
prek stdio.

## Odpravljanje težav

Če odjemalec ne more zagnati strežnika, preverite, ali sta na voljo Rust in Cargo
ter ali je povezana rešitev prvega strežnika v klonu vašega repozitorija.

## Preverite svoje razumevanje

Ali strežnik zaženete ločeno? Ne. Odjemalec ga zažene kot podrejeni
proces.

## Povzetek

Odjemalec zažene strežnik v Rustu in pokliče njegovo orodje za seštevanje.

## Kaj sledi

Nadaljujte z [lekcijo o odjemalcu LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->