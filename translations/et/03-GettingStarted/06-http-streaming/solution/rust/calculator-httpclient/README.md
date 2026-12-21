# Rust Streamable HTTP klient

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käivita Rusti klient eraldi kohaliku kalkulaatoriserveri vastu.

## Mida õpid

Avastad ja kutsud Streamable HTTP kaudu MCP tööriista.

## Eeldused

Kasuta ametlikku Rusti SDK-d `rmcp` 3.12.1 ja täielikku hoidla klooni, mis sisaldab
kõrvutiasuvat serverit.
Kasuta Rusti 1.100.1 (edition 2024).
Vaata üle [Streamable HTTP õppetund](../../../README.md).

## -1- Käivita Streamable HTTP server

Ava selles kliendikataloogis terminal ja käivita:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Jäta serveri terminal avatuks. Ava järgmisteks sammudeks selles kliendikataloogis
teine terminal.

## -2- Paigalda sõltuvused ja ehita projekt

```bash
cargo build --locked
```

## -3- Käivita näidis

```bash
cargo run --locked
```

Klient loetleb `add` tööriista ja annab teada `Result: 5`. Muud avastamise
üksikasjad sõltuvad serverist.

Vaikimisi lõpp-punkt on `http://127.0.0.1:8000/mcp`. Muu kohaliku
serveri valimiseks anna edasi selle URL: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

Klient valib selgesõnaliselt avastamisrežiimi. SDK saadab protokolli
versiooni ja kliendi võimalused igas päringus koos `_meta`-ga, lisaks standardsete
`Mcp-Method` ja `Mcp-Name` päistega. Lähtestuskätlust ega seansi ID-d
ei kasutata.

## -4- Testi näidist

```bash
cargo test --locked
```

Test käivitab selle kliendi silmusliidese fikstuuri vastu ning kontrollib tegelikke
päringu metaandmeid ja päiseid, avastamist, loetlemist ja liitmist.

## Mida õppisid

Avasta tööriistu ja kutsu neid olekuta Streamable HTTP kaudu.

## Tõrkeotsing

Kui klient ei saa ühendust, kontrolli, kas kõrvutiasuv server töötab kliendile antud
URL-il ning kas porti ei kasuta mõni teine protsess.

## Kontrolli oma arusaamist

Kas HTTP klient käivitab serveri? Ei. Käivita server eraldi
terminalis, enne kui kliendi käivitad.

## Kokkuvõte

Klient avastab kalkulaatoriserveri ja kutsub seda HTTP kaudu.

## Järgmiseks

Jätka [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->