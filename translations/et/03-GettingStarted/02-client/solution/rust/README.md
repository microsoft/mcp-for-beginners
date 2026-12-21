# Rusti kalkulaatori klient

See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Selles näites kasutatakse ametlikku Rusti SDK-d `rmcp` 3.12.1.

Käivita klient, mis käivitab kohaliku Rusti kalkulaatoriserveri.

## Mida õpid

Leia server üles ja kutsu selle liitmistööriista stdio kaudu.

## Eeltingimused

Kasuta Rusti versiooni 1.100.1 (väljaandega 2024). See klient käivitab
[esimest Rusti serverit](../../../01-first-server/solution/rust/README.md) käsuga
`cargo run --quiet --locked`; .NET-i pole vaja installida.
Kasuta kogu hoidla klooni ja käivita käsud sellest kataloogist.
Vaata üle [esimene kliendi õppetund](../../README.md).

## -1- Paigalda sõltuvused ja koosta projekt

```bash
cargo build --locked
```

## -2- Käivita näidis

```bash
cargo run --locked
```

Serverit pole vaja ise käivitada. Klient loetleb `add` tööriista
ja kuvab `Result: 5`; serveri logid ilmuvad samuti stderr-väljundisse. Muud avastamise
üksikasjad sõltuvad serverist.

Klient valib selgesõnaliselt avastamisrežiimi, mitte SDK pärandrežiimi
initsialiseerimisrežiimi. Iga päring sisaldab oma versiooni ja kliendi võimekusi;
server lükkab toetamata versioonid tagasi.

## -3- Testi näidist

```bash
cargo test --locked
```

Suitsutest käivitab selle kliendi, mis leiab üles päris Rusti serveri ja loetleb
selle tööriistad ning kutsub `add`.

## Mida õppisid

Käivita alamprotsessina server ning kasuta avastamist, tööriistade loetlemist ja nende kutsumist
stdio kaudu.

## Tõrkeotsing

Kui klient ei saa serverit käivitada, kontrolli, kas Rust ja Cargo on saadaval
ning kas lingitud esimese serveri lahendus on sinu hoidla kloonis olemas.

## Kontrolli, kas said aru

Kas käivitad serveri eraldi? Ei. Klient käivitab selle alamprotsessina.
protsessina.

## Kokkuvõte

Klient käivitab Rusti serveri ja kutsub selle liitmistööriista.

## Edasi

Jätka [LLM-kliendi õppetunniga](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->