# Server Rust pentru Streamable HTTP

Această lecție vizează [specificația MCP din 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rulați un server local de calculator Rust prin Streamable HTTP.

## Ce veți învăța

Să serviți și să testați un instrument de adunare prin HTTP.

## Cerințe preliminare

Folosiți SDK-ul oficial Rust `rmcp` și Node.js pentru Inspector.
Folosiți Rust 1.100.1 (ediția 2024).
Rulați comenzile de mai jos din acest director.
Consultați [lecția despre Streamable HTTP](../../../README.md).

## -1- Instalați dependențele și compilați proiectul

```bash
cargo build --locked
```

## -2- Rulați exemplul

```bash
cargo run --locked
```

Serverul ascultă la `http://127.0.0.1:8000` și oferă MCP prin Streamable HTTP
la `/mcp`. Pregătiți CLI-ul Inspector 2.18.0 compilat din sursă, conform instrucțiunilor din
[instrucțiunile pentru primul server](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
apoi testați-l în modul de protocol modern:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Apelul instrumentului returnează text `6` cu `isError: false`În PowerShell, folosiți
`$env:INSPECTOR_CLI` în loc de `"$INSPECTOR_CLI"` și înlocuiți fiecare
`\` de la final cu un accent grav.

Acesta este un exemplu local de învățare, fără autentificare, nu o implementare pentru producție.
Se leagă doar la interfața loopback și verifică antetul `Host` Solicitările din browser cu un antet
`Origin` sunt respinse; clienții din linia de comandă fără `Origin` sunt acceptați.

Fiecare solicitare își include propriul context de protocol în `_meta` și antetul standard
`Mcp-Method` antetul (`Mcp-Name` pentru apelurile de instrumente). Serverul folosește răspunsuri fără stare
, nu o negociere inițială, ID-uri de sesiune sau un flux de evenimente GET.

## -3- Testați exemplul

```bash
cargo test --locked
```

Testele deschid un port loopback neutilizat și verifică descoperirea, listarea și adunarea
folosind clientul oficial Rust și solicitări HTTP brute. Ele verifică tipurile rezultatelor,
indicii de cache pentru listă, versiunile nesuportate, originile și gazdele de browser respinse
și absența unui ID de sesiune și a unui endpoint GET.

## Ce ați învățat

Să serviți un instrument de calculator prin Streamable HTTP fără stare, cu context per solicitare.

## Depanare

Dacă Inspector nu se poate conecta, verificați dacă serverul rulează pe portul 8000 și
dacă niciun alt proces nu folosește portul.

## Verificați-vă înțelegerea

Este serverul loopback o implementare pentru producție? Nu. Nu autentifică
apelurile și este destinat învățării locale.

## Rezumat

Serverul oferă prin HTTP un instrument local de adunare, fără autentificare.

## Ce urmează

Continuați cu [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->