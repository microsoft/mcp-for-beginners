# Client Rust pentru Streamable HTTP

Această lecție se referă la [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rulați un client Rust împreună cu un server local de calculator separat.

## Ce veți învăța

Să descoperiți și să apelați un instrument MCP prin Streamable HTTP.

## Cerințe preliminare

Folosiți SDK-ul oficial Rust `rmcp` 3.12.1 și o clonă completă a depozitului care conține
serverul pereche.
Folosiți Rust 1.100.1 (ediția 2024).
Consultați lecția despre [Streamable HTTP](../../../README.md).

## -1- Rulați serverul Streamable HTTP

Din directorul acestui client, deschideți un terminal și rulați:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Lăsați deschis terminalul serverului. Deschideți un alt terminal în directorul acestui client
pentru pașii următori.

## -2- Instalați dependențele și compilați proiectul

```bash
cargo build --locked
```

## -3- Rulați exemplul

```bash
cargo run --locked
```

Clientul enumeră instrumentul `add` și raportează `Result: 5`. Celelalte detalii despre descoperire
depind de server.

Punctul final implicit este `http://127.0.0.1:8000/mcp`. Pentru a alege un alt server local
transmiteți adresa URL a acestuia: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

Clientul selectează explicit modul de descoperire. SDK-ul trimite versiunea protocolului și capabilitățile clientului în antetul fiecărei solicitări
versiunea protocolului și capabilitățile clientului în antetul fiecărei solicitări `_meta`, plus antetele standard
`Mcp-Method` și `Mcp-Name` . Nu se folosește nicio negociere de inițializare sau niciun ID de sesiune
.

## -4- Testați exemplul

```bash
cargo test --locked
```

Testul rulează acest client cu o configurație locală de testare și verifică metadatele efective ale solicitării,
antetele, descoperirea, enumerarea și adunarea.

## Ce ați învățat

Să descoperiți și să apelați instrumente prin Streamable HTTP fără stare.

## Depanare

Dacă clientul nu se poate conecta, verificați dacă serverul pereche rulează la adresa URL
furnizată clientului și dacă portul nu este ocupat de alt proces.

## Verificați-vă înțelegerea

Clientul HTTP pornește serverul? Nu. Porniți serverul într-un terminal separat
înainte de a rula clientul.

## Rezumat

Clientul descoperă și apelează un server de calculator prin HTTP.

## Ce urmează

Continuați cu [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->