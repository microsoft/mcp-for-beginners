# Client Rust pentru calculator

Această lecție se bazează pe [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Acest exemplu folosește SDK-ul oficial Rust `rmcp` 3.12.1.

Rulați un client care pornește un server local Rust pentru calculator.

## Ce veți învăța

Descoperiți serverul și apelați instrumentul său de adunare prin stdio.

## Cerințe preliminare

Folosiți Rust 1.100.1 (ediția 2024). Acest client pornește
[primul server Rust](../../../01-first-server/solution/rust/README.md) cu
`cargo run --quiet --locked`; nu este necesară instalarea .NET.
Clonați întregul depozit și rulați comenzile din acest director.
Consultați [prima lecție despre client](../../README.md).

## -1- Instalați dependențele și compilați proiectul

```bash
cargo build --locked
```

## -2- Rulați exemplul

```bash
cargo run --locked
```

Nu trebuie să porniți serverul manual. Clientul listează `add` instrumentul
și raportează `Result: 5`; jurnalele serverului apar și pe stderr. Alte detalii despre descoperire
depind de server.

Clientul selectează explicit modul de descoperire în locul modului legacy
al SDK-ului. Fiecare solicitare include versiunea și capabilitățile clientului;
serverul respinge versiunile neacceptate.

## -3- Testați exemplul

```bash
cargo test --locked
```

Testul de verificare pornește acest client, care descoperă serverul Rust real și îi listează
instrumentele și apelează `add`.

## Ce ați învățat

Porniți un server ca proces copil și folosiți descoperirea, listarea instrumentelor și apelurile de instrumente
prin stdio.

## Depanare

Dacă clientul nu poate porni serverul, verificați dacă Rust și Cargo sunt disponibile
și dacă soluția asociată primului server există în clona depozitului.

## Verificați-vă cunoștințele

Porniți serverul separat? Nu. Clientul îl lansează ca proces copil
proces.

## Rezumat

Clientul pornește un server Rust și apelează instrumentul său de adunare.

## Ce urmează

Continuați cu [lecția despre clientul LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->