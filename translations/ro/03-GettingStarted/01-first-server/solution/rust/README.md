# Primul server Rust

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Acest exemplu folosește SDK-ul oficial Rust `rmcp` 3.12.1.

Rulați un server Rust local care expune un instrument de adunare.

## Ce veți învăța

Porniți serverul prin stdio și inspectați instrumentul acestuia.

## Cerințe preliminare

Folosiți Rust 1.100.1 (ediția 2024); consultați [rustup](https://rustup.rs/). Inspector
comenzile necesită și [Node.js](https://nodejs.org/).
Rulați comenzile de mai jos din acest director.
Consultați lecția [primul-server](../../README.md).

## -1- Instalați dependențele și compilați proiectul

```bash
cargo build --locked
```

## -2- Rulați exemplul

```bash
cargo run --locked
```

Serverul folosește transportul stdio și așteaptă un client pe stdin. Cargo poate
afișa informații despre compilare. Apăsați `Ctrl+C` pentru a-l opri.

## -3- Testați exemplul

Rulați testele aritmetice, ale clientului SDK oficial și ale protocolului brut:

```bash
cargo test --locked
```

Clientul folosește `server/discover`, apoi trimite versiunea și capabilitățile în fiecare
cerere `_meta`. Nu este necesară nicio negociere de inițializare. Testele verifică și
`resultType`, indiciile de memorare în cache ale listei și respingerea unei versiuni de protocol neacceptate.

### Pregătiți MCP Inspector 2.18.0

Comenzile de mai jos folosesc CLI-ul compilat din
[codul sursă oficial al Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Dacă pachetul npm corespunzător nu este disponibil în registrul dvs., compilați-l din sursă.
Într-un director separat pentru instrumente, rulați:

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

În PowerShell, folosiți [ghidul de compilare din sursă](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
apoi setați `$env:INSPECTOR_CLI = $inspector`. Folosiți `$env:INSPECTOR_CLI` în locul
de mai jos și înlocuiți fiecare `"$INSPECTOR_CLI"` de la final `\` cu un accent grav.
Reveniți la directorul exemplului Rust înainte de a rula comenzile Inspector.
Inspector filtrează mediul serverului. Pentru o instalare Rust disponibilă doar în sesiunea curentă,
transmiteți `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, precum și
`CARGO_TARGET_DIR` în mod explicit, folosind opțiuni `-e KEY=VALUE` repetate înainte de `--`.

Inspector pornește propria copie a serverului, deci nu este nevoie să-l lăsați
pornit după pasul 2.

Pentru a lista instrumentele, rulați:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Ar trebui să vedeți instrumentul `add` cu parametrii `a` și `b` de tip număr.

Pentru a invoca instrumentul, rulați:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Conținutul instrumentului returnat ar trebui să includă `3` și să indice că nu a apărut nicio eroare a instrumentului.

Inspector afișează conținutul instrumentului, nu întregul plic de pe fir. Testele brute ale
protocolului verifică separat `resultType: "complete"`. Opțiunea
`--protocol-era modern` selectează protocolul bazat pe descoperire.

## Ce ați învățat

Expuneți un instrument de calculator tipizat prin stdio și descoperiți-l cu o
cerere MCP autonomă.

## Depanare

Dacă Inspector nu poate porni serverul, verificați dacă Rust și Cargo sunt instalate
și dacă `cargo build --locked` se execută cu succes în acest director.

## Verificați-vă înțelegerea

Trebuie să rămână pornit serverul de la pasul 2 pentru ca Inspector să funcționeze? Nu. Comenzile Inspector afișate
își pornesc propriul server.

## Rezumat

Inspector pornește serverul și îi apelează instrumentul de adunare prin stdio.

## Ce urmează

Continuați cu [primul dvs. client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->