# Rustov strežnik Streamable HTTP

Ta lekcija se nanaša na [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zaženite lokalni kalkulatorski strežnik Rust prek Streamable HTTP.

## Kaj boste spoznali

Prek HTTP ponudite in preizkusite orodje za seštevanje.

## Predpogoji

Uporabite uradni Rust SDK `rmcp` 3.12.1 in Node.js za Inspector.
Uporabite Rust 1.100.1 (izdajo 2024).
Spodnje ukaze zaženite iz tega imenika.
Oglejte si [lekcijo o Streamable HTTP](../../../README.md).

## -1- Namestite odvisnosti in zgradite projekt

```bash
cargo build --locked
```

## -2- Zaženite primer

```bash
cargo run --locked
```

Strežnik posluša na `http://127.0.0.1:8000` in ponuja MCP prek Streamable HTTP
na `/mcp`. Pripravite CLI Inspector 2.18.0, zgrajen iz izvorne kode, kot je opisano v
[prvih navodilih za strežnik](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
nato ga preizkusite v sodobnem načinu protokola:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Klic orodja vrne besedilo `6` z `isError: false`V PowerShellu uporabite
`$env:INSPECTOR_CLI` namesto `"$INSPECTOR_CLI"` in vsako končno
`\` zamenjajte z obratnim apostrofom.

To je lokalni učni primer brez preverjanja pristnosti, ne produkcijska uvedba.
Veže se samo na loopback in preverja `Host` glavo. Zahteve brskalnika z glavo
`Origin` so zavrnjene; odjemalci ukazne vrstice brez nje `Origin` so dovoljeni.

Vsaka zahteva vsebuje lasten kontekst protokola v `_meta` in standardno
`Mcp-Method` glavo (`Mcp-Name` za klice orodij). Strežnik uporablja
odzive brez stanja, ne pa rokovanja za inicializacijo, ID-jev sej ali toka dogodkov GET.

## -3- Preizkusite primer

```bash
cargo test --locked
```

Preizkusi uporabijo prost loopback vrata in z uradnim odjemalcem Rust ter surovimi zahtevami HTTP preverijo odkrivanje, seznam in seštevanje
Preverijo vrste rezultatov, namige za predpomnjenje seznama, nepodprte različice, zavrnjene izvore in gostitelje brskalnika
ter odsotnost ID-ja seje in končne točke GET.
in odsotnost ID-ja seje ter končne točke GET.

## Kaj ste se naučili

Ponudite kalkulatorsko orodje prek brezstanjskega Streamable HTTP s kontekstom za vsako zahtevo.

## Odpravljanje težav

Če se Inspector ne more povezati, preverite, ali strežnik deluje na vratih 8000 in
ali vrat ne uporablja drug proces.

## Preverite svoje razumevanje

Ali je strežnik, vezan na loopback, produkcijska uvedba? Ne. Ne preverja pristnosti
klicateljev in je namenjen lokalnemu učenju.

## Povzetek

Strežnik prek HTTP ponuja lokalno orodje za seštevanje brez preverjanja pristnosti.

## Kaj sledi

Nadaljujte z [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->