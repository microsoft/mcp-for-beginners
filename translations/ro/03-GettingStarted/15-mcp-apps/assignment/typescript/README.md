# Temă pentru o aplicație de piatră-hârtie-foarfecă

Această lecție vizează [Specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Acesta este un proiect de pornire stdio, nu un set de fișiere de copiat peste un alt proiect.

## Ce vei învăța

Extinde prezentarea unui rezultat al unui instrument într-o aplicație MCP.

## Condiții preliminare

Parcurge [lecția MCP Apps](../../README.md) și folosește Node.js 26.14.0 LTS
cu o clonă completă a depozitului.

## Construire et exécuter

Din acest director:

```sh
cd my-app
npm ci
npm run build
```

Din `my-app`, configurează o gazdă modernă compatibilă cu MCP Apps pentru a porni serverul
cu `node --import tsx main.ts`, sau folosește Inspector pentru a-l porni și a-l apela:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Rezultatul indică o victorie, o înfrângere sau o remiză; alegerea serverului este aleatorie.
Gazda sau Inspectorul pornește serverul prin intrarea și ieșirea standard
(stdio), așa că nu rulați separat un `npm start` pentru conexiunea respectivă.

## Extinde aplicația

Instrumentul `play-rps` face legătura către resursa inclusă `ui://get-time/mcp-app.html` resursă.
Extindeți prezentarea rezultatului în `src/mcp-app.ts`, apoi reconstruiți. Folosiți
[exemplul HTTP complet](../../code/typescript/README.md) pentru a conecta
gazda de browser inclusă în loc să configurați o gazdă stdio pentru desktop.

## Depanare

Dacă resursa UI nu se poate încărca, reconstruiește din `my-app` pentru a-i genera HTML-ul.
Dacă Inspector nu se poate instala din registrul tău, consultă
[alternativa de compilare din surse](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Verificați-vă înțelegerea

Acest kit de pornire stdio include gazda pentru browser? Nu. Folosiți exemplul HTTP indicat prin link
și gazda acestuia pentru testarea în browser.

## Rezumat

Gazda afișează o resursă a aplicației asociată cu `play-rps` instrumentul.

## Ce urmează

Compară modificările tale cu [exemplul HTTP complet](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->