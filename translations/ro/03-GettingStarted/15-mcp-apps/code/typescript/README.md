# Rulați exemplul MCP App

Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rulați un server MCP local care oferă interfețe interactive de aplicații unei
gazde compatibile.

## Ce veți învăța

Porniți serverul, conectați o gazdă și examinați rezultatul unui instrument și interfața acestuia.

## Cerințe preliminare

Parcurgeți [lecția MCP Apps](../../README.md), utilizați Node.js 26.14.0 LTS și
începeți de la o clonă completă a depozitului. Veți avea nevoie de VS Code cu Copilot sau de
gazda de bază inclusă și un browser.

## Instalați

1. Navigați la folderul *my-app* folder
1. Rulați `npm ci` pentru a instala dependențele frontend și backend fixate.

Compilați declarațiile backendului și interfața frontend înainte de a porni serverul:

```sh
npm run build
```

Compilarea verifică tipurile backendului și scrie pachetul UI în `dist/mcp-app.html`.
Rezultatul generat nu este inclus în commit. Rulați `npm test` pentru a recompila și a testa
serverul fără o gazdă compatibilă cu UI.

## Rulați backendul

`npm start` rulează două procese: Vite recompilă interfața aplicației (`mcp-app.html`)
la modificări, iar `tsx` rulează serverul (`main.ts`). Scriptul funcționează și pe
Windows.

Această aplicație are două părți: una de backend și una de gazdă.

Porniți backendul apelând:

```sh
npm start
```

Aceasta pornește backendul pe `http://127.0.0.1:3001/mcp`. Expune `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`, iar aplicația
instrumentul numit `ping` (nu metoda ping de protocol eliminată). Toate, cu excepția `ping`
se leagă la o resursă UI (`ui://...`) pe care gazda o redă.

Exemplul este limitat la loopback și permite originile browserului `http://127.0.0.1:8080`
și `http://localhost:8080`. Nu faceți public un port redirecționat. O implementare la distanță
necesită setări explicite de Host și/Origin de încredere, HTTPS și
autentificare; implementarea nu face parte din acest exercițiu local.

## Opțiunea 1: Testați aplicația în Visual Studio Code

Cu backendul în funcțiune, selectați **Copilot** ca țintă de sesiune VS Code.
Rulați **MCP: Add Server**, alegeți **HTTP**, și introduceți
`http://127.0.0.1:3001/mcp`. Denumiți serverul, alegeți **Global** >
**Copilot Global**, și examinați orice solicitări de încredere.

Cereți-i lui Copilot să utilizeze instrumentul `get-faq` serverului și să examineze rezultatul instrumentului.
O gazdă compatibilă cu MCP Apps poate reda interfața asociată, ca în acest
exemplu anterior din VS Code:

![Interfață FAQ care afișează un răspuns despre garanție și un câmp de interogare.](../../../../../../translated_images/ro/vscode-ui.f2771dcfce25ca0f.webp)

## Opțiunea 2: Testați aplicația cu o gazdă

Această lecție include o copie a gazdei de bază din
<https://github.com/modelcontextprotocol/ext-apps> în
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Aceasta se instalează și se compilează independent, așadar nu este necesar să clonați depozitul upstream
. Depozitul respectiv conține mai multe gazde, dacă doriți să le încercați.

Lăsați backendul de la pasul anterior în funcțiune, apoi, într-un terminal separat:

1. Navigați la *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Instalați dependențele:

    ```sh
    npm ci
    ```

1. Compilați și porniți gazda:

    ```sh
    npm start
    ```

    Aceasta servește gazda la `http://localhost:8080` (și sandbox-ul acesteia pe portul
    8081). Deschideți-o în browser; se conectează la backend la
    `http://127.0.0.1:3001/mcp`. Gazda afișează un selector de server și de instrument:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/ro/mcp-app.50dd20a779bea32f.webp)

Gazda inclusă fixează `2026-07-28` și nu reîncearcă folosind un transport SSE vechi
. Utilizați Node.js 26.14.0 LTS și o gazdă MCP Apps care acceptă această
revizie de protocol.

## Testați aplicația

Încercați aplicația astfel:

- Selectați **butonul Call Tool** cu `get-time` selectat. Valoarea returnată pentru
  marcajul de timp variază:

    ![Rezultatul instrumentului afișează un marcaj de timp și un indicator de încărcare pentru interfață.](../../../../../../translated_images/ro/tool-result.cfec4814ce8e0146.webp)

Verificați rezultatul instrumentului și interfața redată înainte de a continua.

## Depanare

Dacă gazda nu se poate conecta, verificați dacă backendul încă rulează la
`http://127.0.0.1:3001/mcp`. Dacă interfața nu apare, confirmați că
gazda acceptă MCP Apps și examinați rezultatul instrumentului.

## Verificați-vă înțelegerea

Exemplul de aplicație locală oferă autentificare pentru producție? Nu. Se leagă la
loopback și necesită controale suplimentare înainte de implementarea la distanță.

## Rezumat

O gazdă MCP Apps poate reda resursa UI asociată unui instrument.

## Ce urmează

Consultați [gazda de bază](../../ext-apps/examples/basic-host/README.md) pentru a afla
cum redă interfețele aplicației.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->