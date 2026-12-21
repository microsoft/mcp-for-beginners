# Server practic TypeScript

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`, și Zod
`4.6.7`. Aceasta este o opțiune din cadrul
[lecției practice de implementare](../../README.md), cu o durată estimată de 60–120
de minute, fără timpul necesar configurării și descărcărilor. Cunoașteți noțiunile de bază din TypeScript și instrumentele MCP.
Veți construi și rula serverul, îi veți testa instrumentul și resursa tipizate și veți
identifica răspunsurile simulate.
SDK-ul este biblioteca folosită pentru a construi serverul. Un șablon de resursă definește
adrese cu o parte variabilă, iar validarea verifică tipurile argumentelor instrumentului.
Evenimentele de monitorizare sunt mesaje emise de program pentru a înregistra ce s-a întâmplat.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) demonstrează înregistrarea tipizată a instrumentelor, validarea,
evenimentele de monitorizare și `test://{query}` șablonul de resursă. Rezultatele `demo-model`
completării și căutării sunt simulate; nu sunt necesare acreditări de la un furnizor.
Opțiunile de completare nu reprezintă o implementare reală de generare în flux sau de
generare de modele.

## Instalare, compilare și rulare

Din acest director:

```powershell
npm ci
npm run build
npm start
```

Serverul așteaptă un client prin intrarea standard/ieșire (stdio). Folosește
`serveStdio` pentru a porni protocolul curent și a respinge conexiunile mai vechi
deschise. Jurnalele sunt trimise la ieșirea de eroare standard (stderr), nu la ieșirea standard (stdout),
care transportă mesajele protocolului.
Apăsați Ctrl+C pentru a-l opri. Pentru a-l testa fără Inspector, opriți-l și rulați
testele comune de mai jos; acestea pornesc propriul server.

## Testați ambele implementări Node

Suita comună se află în
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Instalați și dependența clientului:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Descoperirea permite unui client să afle ce acceptă serverul. Cele patru verificări pornesc
ambele servere și acoperă descoperirea, operațiile instrumentului și resursei, modelele nevalide
și versiunile nesuportate. De asemenea, verifică
metadatele rezultatului și ale memoriei cache: metadatele memoriei cache descriu dacă un rezultat poate fi
stocat și reutilizat.
Așteptați-vă la patru teste reușite și niciun eșec. Dacă lipsește o dependență, verificați
că `npm ci` a reușit în ambele directoare. Dacă lipsește compilarea, rulați din nou
`npm run build` în acest director.

## Inspectați serverul compilat

Urmați mai întâi [instrucțiunile de configurare Inspector CLI](../../README.md#inspector-cli-setup) :

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Exemplul nu are niciun listener HTTP sau implementare OAuth. OAuth este un
cadru pentru acordarea accesului la servicii. Nu expuneți acest transport de subprocess
ca serviciu la distanță fără autentificare.

## Verificați și continuați

Găsiți înregistrarea tipizată a `completion` instrumentului în [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Ce returnează fără a contacta un model?

Serverul folosește înregistrarea tipizată a instrumentelor și validează intrările. Rezultatele completării
și ale resursei sunt simulate; nu se contactează niciun furnizor. Reveniți la
[exercițiul lecției](../../README.md#exercise) sau încercați
[paginarea](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->