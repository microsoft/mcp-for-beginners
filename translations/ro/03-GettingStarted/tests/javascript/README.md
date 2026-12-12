# Verificări de protocol JavaScript și TypeScript

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Ce vei învăța

Folosește această referință opțională, de nivel intermediar, împreună cu
[Testare și depanare](../../08-testing/README.md).
Face parte din estimarea de 45–90 de minute a lecției respective, fără timpul de configurare.
Vei rula testele exemplu, apoi vei verifica dacă serverele răspund corect
unui client MCP real.

## Cerințe preliminare

Parcurge [Primul server TypeScript](../../01-first-server/solution/typescript/README.md).
Pentru o recapitulare a instrumentelor, resurselor și prompturilor, consultă
[Concepte de bază](../../../01-CoreConcepts/README.md).
Folosește Node.js 26.14.0 LTS și npm. Comenzile de mai jos folosesc Bash (Git Bash pe
Windows) din rădăcina depozitului. Citește [Modulul 02](../../../02-Security/README.md)
înainte de a lucra cu exemplele de autentificare. Testele nu au nevoie de acreditări reale.

## Cum funcționează verificările

Fiecare exemplu are propriile dependențe. Runner-ul comun importă SDK 2.4.0
din exemplul first-server, în loc să instaleze o altă copie. Adaptorul Node
este 2.1.2; exemplele care folosesc extensia MCP Apps fixează versiunea 2.0.4.

## Pasul 1: Instalează și construiește

Instalează pachetele exacte din fiecare fișier lock înainte de compilare. Elementul părinte
[MCP Apps](../../15-mcp-apps/README.md) launcherul construiește `my-app` și el, așadar ambele
au nevoie mai întâi de pachetele lor. Rulează acest bloc în Bash:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## Pasul 2: Testează exemplele individuale

Rulează testele proprii ale exemplelor din rădăcina depozitului:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## Pasul 3: Testează serverele împreună

Rulează o singură dată suita comună de protocol, din rădăcina depozitului:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Caută zero eșecuri în rezumatul final al testelor Node. Dacă runner-ul raportează
un pachet SDK lipsă sau `build/index.js`, verifică ce exemplu indică eroarea
Încheie ambele bucle de la pasul 1 înainte de a relua pasul 3.

Runner-ul lansează nouă servere care folosesc intrarea și ieșirea standard (stdio),
trei ținte HTTP și o gazdă de testare pentru MCP Apps. Clienții săi folosesc
`2026-07-28` revizia fără a reveni la o versiune mai veche. Ei descoperă
funcționalități, listează și apelează instrumente și citesc resurse, șabloane și prompturi
acolo unde sunt disponibile. Alte verificări inspectează direct mesajele: de exemplu,
o versiune neacceptată returnează `-32022` iar o resursă lipsă returnează `-32602`.

Aceeași suită transpilează și execută aplicația autonomă reală
`02-client/client_example_typescript.ts`, precum și rulează clientul de bază compilat
clientului.

Verificările HTTP acoperă antetele de rutare, verificările locale Host și Origin,
erorile de autentificare și verificările tokenului din
[Autentificare simplă](../../11-simple-auth/README.md):
domeniul de aplicare, utilizatorul, emitentul, publicul și expirarea. De asemenea, verifică
absența antetelor de sesiune ale protocolului și confirmă că nu există un flux GET autonom.
flux GET.
Exercițiul JWT folosește nume de fișiere furnizate explicit, nu starea conexiunii.
Laboratorul JWT autonom este un exercițiu de semnare a tokenurilor, nu un server MCP.

Testele clientului de model simulează furnizorul în timp ce rulează serverul MCP real.
Nu sunt necesare acreditări cloud, implementări sau servicii facturabile.
Redarea în browser, apelurile live către furnizor, integrările externe cu editorii și
implementarea în containere/în cloud necesită verificare separată.

## Inspector

Folosește Inspector 2.18.0 cu `--protocol-era modern`. Dacă un registru returnează 404
pentru această versiune, construiește
[versiunea oficială](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
în loc să folosești un pachet mai vechi. Testele SDK nu sunt rulări Inspector.

Inspector simplifică rezultatul pe care îl afișează. Testele comune verifică și
câmpurile din mesajele originale ale protocolului.

## Verifică-ți înțelegerea

Un test reușit al clientului de model înseamnă că furnizorul tău live este configurat?
Nu. Răspunsul modelului este simulat; clientul apelează totuși un server MCP
local real.

## Rezumat și pasul următor

Testele punctuale verifică exemple individuale. Suita comună verifică
mesajele pe care clienții și serverele le schimbă. Revino la
[Testare și depanare](../../08-testing/README.md) pentru a-ți planifica propriul test.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->