# Temă pentru aplicația Piatra-Hârtie-Foarfecă

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Acesta este un proiect de pornire stdio, nu un set de fișiere care trebuie copiate peste un alt proiect.

## Ce vei învăța

Extindeți prezentarea unui rezultat al unui instrument într-o aplicație MCP.

## Cerințe preliminare

Consultați [lecția MCP Apps](../../README.md) și utilizați Node.js 26.14.0 LTS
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
Gazda sau Inspector pornește serverul prin intrarea și ieșirea standard
(stdio), deci nu rulați separat `npm start` pentru acea conexiune.

## Extinde aplicația

Instrumentul `play-rps` face trimitere la resursa inclusă `ui://get-time/mcp-app.html` resursă.
Extinde prezentarea rezultatelor în `src/mcp-app.ts`, apoi reconstruiește. Folosește exemplul
[exemplul HTTP complet](../../code/typescript/README.md) pentru a conecta
gazda de browser inclusă în loc să configurezi o gazdă desktop stdio.

## Depanare

Dacă resursa interfeței nu se poate încărca, recompilați din `my-app` pentru a genera HTML-ul acesteia.
Dacă Inspector nu se poate instala din registrul dvs., consultați
[alternativa de compilare din sursă](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Verifică-ți înțelegerea

Acest starter stdio include gazda de browser? Nu. Folosiți exemplul HTTP asociat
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