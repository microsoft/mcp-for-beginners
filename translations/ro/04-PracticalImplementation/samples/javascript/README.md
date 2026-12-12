# Server practic JavaScript

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosește Node.js `26.14.0`, `@modelcontextprotocol/server` și clientul de testare `2.4.0`,
și Zod `4.6.7`. Aceasta este una dintre opțiunile din
[lecția de implementare practică](../../README.md), estimată la 60–120
de minute, fără a include configurarea și descărcările. Cunoaște noțiunile de bază despre JavaScript și instrumentele MCP.
Vei rula serverul, vei testa un instrument și o resursă și vei identifica ce
răspunsuri sunt simulate.
SDK-ul este biblioteca folosită pentru a construi serverul. Un șablon de resursă definește
adrese cu o componentă variabilă; validarea schemei verifică dacă argumentele instrumentului
au forma așteptată. Un eveniment de monitorizare este un mesaj emis de program
pentru a înregistra ce s-a întâmplat.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) demonstrează un instrument de completare, o resursă cu șablon,
`search://{query}` validarea schemei și evenimente locale de monitorizare.
Identificatorul modelului este `demo-model`: răspunsurile, numărul de tokenuri și întârzierile sunt
simulate. Nu se contactează niciun furnizor de AI sau de căutare și acesta nu este un exemplu de generare în flux.
Tokenurile sunt fragmente de text folosite de un model; numărul de tokenuri din acest exemplu
este simulat, nu reprezintă măsurători ale utilizării unui model.

## Instalare și rulare

Din acest director:

```powershell
npm ci
npm start
```

Serverul așteaptă un client prin fluxul standard de intrare/ieșire (stdio). Nu introduce
comenzi de shell în el. Jurnalele sunt trimise la fluxul de eroare standard (stderr); ieșirea standard
(stdout) este rezervată mesajelor MCP.
Apasă Ctrl+C pentru a opri serverul. Pentru a-l testa fără Inspector, oprește-l
și rulează suita de teste comună de mai jos; suita își lansează propriul server.

Implementarea folosește metodele SDK-ului `registerTool` și `registerResource`
. `serveStdio` inițiază comunicarea folosind protocolul curent și
respinge inițierile mai vechi ale conexiunii. O listă a versiunilor acceptate, în sine,
nu selectează modul în care sunt trimise mesajele.

## Rulează testele comune de protocol

Suita lansează atât acest server, cât și varianta TypeScript compilată:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Prin descoperire, un client poate afla ce acceptă serverul. Cele patru teste
verifică descoperirea efectivă, instrumentul de completare, o intrare de model
nevalidă, șabloanele și citirile de resurse, listarea consecventă a instrumentelor, cererile și
metadatele cache-ului, versiunile nesuportate și absența negocierilor inițiale mai vechi. Metadatele cache-ului
descriu dacă un rezultat poate fi stocat și reutilizat.
Acestea folosesc SDK-ul oficial real și mesaje stdio brute, nu un protocol simulat.
Așteaptă-te la patru teste reușite și niciun eșec. Dacă `npm ci` eșuează, verifică versiunea Node și conexiunea la registrul de pachete. Dacă suita nu poate găsi
compilarea TypeScript, repetă pașii de instalare și compilare înainte de a rula
suita. `npm test`.

## Inspectează serverul

Urmează mai întâi [instrucțiunile de configurare a Inspector CLI](../../README.md#inspector-cli-setup) .
Din acest director:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

În caz contrar, comenzile Inspector ad-hoc folosesc implicit versiunea veche a protocolului.
Acest exemplu nu are un ascultător la distanță sau o implementare OAuth. OAuth este un
cadru pentru acordarea accesului la servicii; aici, limita de încredere este
procesul local care lansează serverul.

## Verifică și continuă

Găsește în `completion` înregistrarea din [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Ce
returnează fără a contacta un model?

Serverul validează intrările instrumentului și oferă un șablon de resursă; atât răspunsurile sale de
completare, cât și cele de căutare sunt simulate. Revino la
[exercițiul lecției](../../README.md#exercise) sau încearcă
[paginarea](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->