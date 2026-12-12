# Rularea acestui exemplu

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Acest exemplu folosește SDK-ul oficial Rust `rmcp` 3.12.1.

Rulați un client care conectează un model la un server local de calculator.

## Ce veți învăța

Permiteți unui model să selecteze un instrument și să returneze rezultatul acestuia pentru un răspuns final.

## Cerințe preliminare

Folosiți Rust 1.100.1 (ediția 2024); consultați [ghidul oficial de instalare](https://www.rust-lang.org/tools/install).
Folosiți o clonă completă a depozitului, care conține serverul Rust asociat și o implementare de model Microsoft
Foundry. Rulați comenzile din acest director. Solicitările către furnizor
pot genera costuri.
Promptul fix de aritmetică și definițiile instrumentelor sunt trimise furnizorului, la fel
și rezultatul instrumentului atunci când modelul selectează un instrument. Folosiți exemple
care nu conțin date sensibile dacă modificați promptul.

Clientul apelează un model Microsoft Foundry implementat prin punctul final Azure OpenAI
v1.

> [!NOTE]
> Valoarea transmisă ca `model` este numele implementării dvs. Foundry, nu neapărat
> numele modelului subiacent.

## -0- Configurați Microsoft Foundry

```bash
# zsh/bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

```powershell
# PowerShell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

## -1- Compilați exemplul

```bash
cargo build --locked
```

## -2- Rulați exemplul

```bash
cargo run --locked
```

Clientul pornește serverul MCP de calculator din `01-first-server/solution/rust`
în sine (cu `cargo run`), preia lista instrumentelor și cere modelului implementat să
adune două numere. Dacă modelul selectează `add`, clientul afișează
numele și argumentele propuse pentru aprobare. Introduceți `y` pentru a rula
instrumentul; orice alt răspuns sau rularea fără un terminal interactiv refuză apelul.
Aprobarea nu garantează că un instrument este sigur. Dacă apelul este aprobat, clientul
trimite rezultatul înapoi modelului și afișează răspunsul final. Formularea și comportamentul modelului pot varia. Ieșirea poate semăna cu:
Conexiunea MCP folosește

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

fără o negociere de inițializare. `server/discover` SDK-ul atașează versiunea și capacitățile clientului fiecărei solicitări.
-3- Testați fără acreditări cloud

## Testul folosește o simulare locală a punctului final al modelului și serverul MCP Rust real.

```bash
cargo test --locked
```

Verifică dacă un instrument selectat de model este refuzat atunci când intrarea nu este interactivă.
Este testat și ajutorul pentru aprobare, cu răspunsuri de aprobare, respingere și goale.
Nu apelează Azure și nu necesită o cheie. O rulare Foundry
în timp real necesită propria implementare și propriile acreditări.
Ce ați învățat

## Convertiți schemele instrumentelor MCP în definiții de funcții pentru model și returnați rezultatele instrumentelor modelului.

Depanare

## Dacă serverul nu pornește, verificați dacă clona completă include serverul Rust asociat. Pentru erorile furnizorului, verificați punctul final, implementarea și cheia în același terminal, fără a partaja cheia.

Verificați-vă înțelegerea
Contactează
modelul cloud? Nu. Folosește o simulare locală a modelului.

## Rezumat

Clientul rulează instrumentul selectat de model și returnează rezultatul acestuia modelului. `cargo test` Ce urmează

## Continuați cu

utilizarea unui server în VS Code

## Continuare

Continuați cu [utilizarea unui server în VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->