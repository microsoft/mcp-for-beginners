# Server practic în TypeScript

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosește Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`, și Zod
`4.6.7`. Aceasta este o opțiune pentru
[lecția practică de implementare](../../README.md), estimată la 60–120
de minute, fără a include configurarea și descărcările. Cunoaște elementele de bază ale TypeScript și ale instrumentelor MCP.
Vei construi și rula serverul, îi vei testa instrumentul și resursa tipizate și vei
identifica răspunsurile simulate.
SDK-ul este biblioteca folosită pentru a construi serverul. Un șablon de resursă definește
adrese cu o parte variabilă, iar validarea verifică tipurile argumentelor instrumentului.
Evenimentele de monitorizare sunt mesaje emise de program pentru a înregistra ce s-a întâmplat.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) demonstrează înregistrarea tipizată a instrumentelor, validarea,
evenimentele de monitorizare și `test://{query}` șablonul de resursă. Rezultatele sale `demo-model`
de completare și de căutare sunt simulate; nu sunt necesare credențiale ale furnizorului
pentru. Opțiunile de completare nu constituie o implementare reală de transmitere în flux sau de generare de modele.
reală.

## Instalare, compilare și rulare

Din acest director:

```powershell
npm ci
npm run build
npm start
```

Serverul așteaptă un client prin intrarea standard/ieșire (stdio). Utilizează
`serveStdio` pentru a iniția protocolul curent și a respinge deschiderile de conexiune mai vechi.
Jurnalele sunt trimise la ieșirea standard de eroare (stderr), nu la ieșirea standard (stdout),
, prin care circulă mesajele protocolului.
Apasă Ctrl+C pentru a-l opri. Pentru a-l testa fără Inspector, oprește-l și rulează
testele comune de mai jos; acestea își pornesc propriul server.

## Testează ambele implementări Node

Suita comună se află în
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Instalează și dependența clientului:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Descoperirea permite unui client să afle ce acceptă serverul. Cele patru verificări pornesc
ambele servere și acoperă descoperirea, operațiile cu instrumente și resurse, modelele invalide
și versiunile nesuportate. De asemenea, verifică
metadatele rezultatului și ale memoriei cache: metadatele memoriei cache descriu dacă un rezultat poate fi
stocat și reutilizat.
Așteaptă-te la patru teste reușite și niciun eșec. Dacă lipsește o dependență, verifică dacă
comanda `npm ci` a reușit în ambele directoare. Dacă lipsește compilarea, rulează din nou
`npm run build` în acest director.

## Inspectează serverul compilat

Urmează mai întâi [configurarea CLI-ului Inspector](../../README.md#inspector-cli-setup) :

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Exemplul nu are un ascultător HTTP sau o implementare OAuth. OAuth este un
cadru pentru acordarea accesului la servicii. Nu expune acest transport de subprocess
ca serviciu la distanță neautentificat.

## Verifică și continuă

Găsește înregistrarea tipizată a `completion` în [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Ce returnează fără a contacta un model?

Serverul folosește înregistrarea tipizată a instrumentelor și validează intrările. Rezultatele sale de completare
și de resursă sunt simulate; niciun furnizor nu este contactat. Revino la
[exercițiul lecției](../../README.md#exercise) sau încearcă
[paginarea](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->