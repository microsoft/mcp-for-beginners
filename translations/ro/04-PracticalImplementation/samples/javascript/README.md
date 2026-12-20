# JavaScript practic pentru server

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți Node.js `26.14.0`, `@modelcontextprotocol/server` și clientul de testare `2.4.0`,
și Zod `4.6.7`. Aceasta este o opțiune din
[lecția practică de implementare](../../README.md), estimată la 60–120
de minute, fără a include configurarea și descărcările. Cunoașteți elementele de bază ale JavaScript și ale instrumentelor MCP.
Veți rula serverul, veți testa un instrument și o resursă și veți identifica care
răspunsuri sunt simulate.
SDK-ul este biblioteca folosită pentru a construi serverul. Un șablon de resursă definește
adrese cu o parte variabilă; validarea schemei verifică dacă argumentele instrumentului
au forma așteptată. Un eveniment de monitorizare este un mesaj emis de program
pentru a înregistra ce s-a întâmplat.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) demonstrează un instrument de completare, o resursă cu șablon,
`search://{query}` validarea schemei și evenimente locale de monitorizare.
Identificatorul modelului este `demo-model`: răspunsurile, numărul de tokenuri și întârzierile sunt
simulate. Nu este contactat niciun furnizor de IA sau de căutare, iar acesta nu este un exemplu de generare în flux.
Tokenurile sunt fragmente de text utilizate de un model; numărul de tokenuri din acest exemplu
este simulat, nu reprezintă măsurători ale utilizării modelului.

## Instalați și rulați

Din acest director:

```powershell
npm ci
npm start
```

intrarea standard/ieșirea standard (stdio). Nu introduceți
comenzi shell în el. Jurnalele sunt trimise la ieșirea standard pentru erori (stderr); ieșirea standard
(stdout) este rezervată mesajelor MCP.
Apăsați Ctrl+C pentru a opri serverul. Pentru a-l testa fără Inspector, opriți-l
și rulați suita de teste comună de mai jos; suita își lansează propriul server.

Implementarea folosește metodele SDK-ului `registerTool` și `registerResource`
metodele `serveStdio` pornește comunicarea folosind protocolul curent și
respinge deschiderile de conexiune mai vechi. O listă cu versiunile acceptate nu
selectează de una singură modul în care sunt trimise mesajele.

## Rulați testele comune ale protocolului

Suita lansează atât acest server, cât și varianta TypeScript compilată:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Descoperirea permite unui client să afle ce acceptă serverul. Cele patru teste
testează descoperirea propriu-zisă, instrumentul de completare, intrarea nevalidă a modelului
șabloanele și citirile resurselor, listarea consecventă a instrumentelor, cererea și
metadatele cache-ului, versiunile nesuportate și absența negocierilor mai vechi. Metadatele cache-ului
descriu dacă un rezultat poate fi stocat și reutilizat.
Acestea folosesc SDK-ul oficial real și mesaje stdio brute, nu un protocol simulat.
Așteptați-vă la patru teste reușite și niciun eșec. Dacă `npm ci` eșuează, verificați versiunea Node
și conexiunea la registrul de pachete. Dacă suita nu găsește compilarea
TypeScript, repetați pașii de instalare și compilare înainte de a rula `npm test`.

## Inspectați serverul

Urmați [instrucțiunile de configurare pentru Inspector CLI](../../README.md#inspector-cli-setup) mai întâi.
Din acest director:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

În caz contrar, comenzile Inspector ad-hoc folosesc implicit protocolul din era legacy.
Acest exemplu nu are un ascultător la distanță sau o implementare OAuth. OAuth este un
cadru pentru acordarea accesului la servicii; aici, limita de încredere este
procesul local care lansează serverul.

## Verificați și continuați

Găsiți `completion` înregistrarea în [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Ce
returnează fără a contacta un model?

Serverul validează intrările instrumentului și furnizează un șablon de resursă; atât răspunsurile
de completare, cât și cele de căutare sunt simulate. Reveniți la
[exercițiul lecției](../../README.md#exercise) sau încercați
[paginarea](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->