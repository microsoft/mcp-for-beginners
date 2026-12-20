# Server stdio TypeScript

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rulați un server MCP local care comunică prin intrarea și ieșirea standard.
Gazda pornește serverul ca subprocess și face schimb de solicitări și răspunsuri JSON-RPC structurate
prin aceste fluxuri.

## Ce veți învăța

Să descoperiți și să apelați instrumente folosind transportul stdio.

## Cerințe preliminare

Folosiți Node.js 26.14.0 LTS și SDK-ul modular 2.4.0.
Acest exemplu însoțește [lecția despre stdio](../../README.md).

## Configurare și rulare

Din acest director:

```sh
npm ci
npm run build
npm run inspector
```

Selectați era modernă a protocolului în Inspector. Pentru o verificare exclusiv din CLI:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Lista de instrumente include `add`, `multiply`, `get_greeting`, și `get_server_info`.
De exemplu, `add` cu `a` setat la `2` și `b` setat la `3` returnează
`2 + 3 = 5`.

Dacă registrul de pachete nu găsește Inspector 2.18.0, folosiți
[instrucțiunile pentru compilarea din sursă](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
pentru o alternativă exclusiv din CLI.

Apelați `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, și `get_server_info()`.
`serveStdio(createServer)` gestionează descoperirea și plicurile moderne ale solicitărilor
(informațiile care însoțesc fiecare solicitare). SDK-ul adaugă câmpuri de wire `resultType`
și de cache pentru a descrie caracterul complet și reutilizarea răspunsurilor; apelanții nu
inițializează o sesiune MCP. Diagnosticele de pornire sunt trimise la stderr, niciodată la stdout.

`npm start` așteaptă intrarea JSON-RPC și nu deschide un port HTTP. O gazdă
pornește de obicei acest proces. Folosiți o gazdă care acceptă `2026-07-28`
descoperirea și fixați versiunea respectivă, în loc să presupuneți că SDK-ul folosește versiunea implicită.

## Depanare

Dacă Inspector nu poate porni serverul, verificați dacă `npm ci` și `npm run build`
au fost finalizate în acest director înainte de a reîncerca.

## Verificați-vă înțelegerea

Deschide `npm start` un port HTTP? Nu. Serverul așteaptă mesaje stdio.

## Rezumat

O gazdă MCP pornește serverul ca subprocess și face schimb de mesaje prin stdio.

## Ce urmează

Continuați cu [HTTP transmisibil în flux](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->