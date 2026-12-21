# Odjemalec Rust za Streamable HTTP

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zaženite odjemalca Rust z ločenim lokalnim strežnikom kalkulatorja.

## Kaj se boste naučili

Odkrijte orodje MCP prek Streamable HTTP in ga pokličite.

## Predpogoji

Uporabite uradni SDK Rust `rmcp` 3.12.1 in celoten klon repozitorija, ki vsebuje
sestrski strežnik.
Uporabite Rust 1.100.1 (izdajo 2024).
Oglejte si lekcijo o [Streamable HTTP](../../../README.md).

## -1- Zaženite strežnik Streamable HTTP

V terminalu v tem imeniku odjemalca zaženite:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Pustite terminal s strežnikom odprt. Odprite drug terminal v tem imeniku odjemalca
za naslednje korake.

## -2- Namestite odvisnosti in zgradite projekt

```bash
cargo build --locked
```

## -3- Zaženite primer

```bash
cargo run --locked
```

Odjemalec izpiše `add` orodje in sporoči `Result: 5`. Druge podrobnosti odkrivanja
so odvisne od strežnika.

Privzeta končna točka je `http://127.0.0.1:8000/mcp`. Če želite izbrati drug lokalni
strežnik, podajte njegov URL: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

Odjemalec izrecno izbere način odkrivanja. SDK v vsaki zahtevi pošlje različico protokola in zmožnosti odjemalca
ter standardni `_meta`, pa tudi običajni
`Mcp-Method` in `Mcp-Name` glavi. Uvodno rokovanje ni potrebno in ID seje se
ne uporablja.

## -4- Preizkusite primer

```bash
cargo test --locked
```

Preizkus zažene tega odjemalca z uporabo povratne zanke in preveri dejanske
metapodatke in glave zahtev, odkrivanje, izpis ter seštevanje.

## Kaj ste se naučili

Odkrivati orodja in jih klicati prek brezstanjskega Streamable HTTP.

## Odpravljanje težav

Če se odjemalec ne more povezati, preverite, ali se sestrski strežnik izvaja na
URL-ju, podanem odjemalcu, in ali vrata niso zasedena z drugim procesom.

## Preverite svoje razumevanje

Ali HTTP-odjemalec zažene strežnik? Ne. Strežnik zaženite v ločenem
terminalu, preden zaženete odjemalca.

## Povzetek

Odjemalec prek HTTP odkrije strežnik kalkulatorja in ga pokliče.

## Kaj sledi

Nadaljujte z [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->