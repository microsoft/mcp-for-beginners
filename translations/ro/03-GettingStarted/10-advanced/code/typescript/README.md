# Gestionarea handlerelor de instrumente de nivel inferior

Această lecție se bazează pe [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rulați un server local cu un registru tipizat de instrumente și handler-e de nivel inferior pentru solicitări.

## Ce veți învăța

Să enumerați instrumentele și să le validați argumentele înainte de a invoca un handler.

## Cerințe preliminare

Folosiți Node.js 26.14.0 LTS și SDK-ul modular 2.4.0. Acest exemplu păstrează un registru tipizat de instrumente
și instalează handler-e de nivel inferior pentru metode de șir `tools/list`
și `tools/call` până la `McpServer.server`. Zod validează argumentele înainte ca
funcțiile callback să fie executate; SDK-ul adaugă anvelopa modernă pentru solicitări și răspunsuri.
Consultați [lecția avansată despre server](../../README.md) mai întâi.

## Instalarea, compilarea și rularea

Din acest director:

```sh
npm ci
npm run build
npm start
```

Serverul scrie diagnosticele de pornire în stderr și așteaptă mesaje JSON-RPC pe
stdin. Lipsa ieșirii pe stdout nu indică o eroare. Opriți-l cu **Ctrl+C**.

## Testare

```sh
npm test
```

Testul compilează exemplul, verifică funcțiile callback aritmetice și schemele JSON,
apoi apelează ambele instrumente prin clientul SDK oficial, fixat la versiunea `2026-07-28`.

Cu Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Lista conține `add` și `subtract`, fiecare necesitând valori numerice pentru `a` și `b`.
Apelul returnează un rezultat text care conține răspunsul funcției callback. `3`.
Rezultatul instrumentului include și argumentele furnizate; folosiți valori care nu sunt sensibile
când încercați exemplul.

Folosiți `--tool-name add2` pentru a încerca un instrument necunoscut sau `--tool-arg a=1 c=2`
pentru a omite argumentele obligatorii `b`. Inspector poate respinge nume necunoscute înainte de distribuire;
Un apel direct ajunge la rezultatul serverului pentru `isError: true` . Argumentele invalide
returnează o eroare a instrumentului cu diagnosticul Zod, nu un rezultat
aritmetic reușit.

Consultați [suita de protocoale partajată](../../../tests/javascript/README.md) pentru
verificări brute ale protocolului și alternativa Inspector bazată pe sursa oficială atunci când registrul
nu conține versiunea fixată.

## Depanare

Dacă o comandă nu găsește un fișier compilat sau un pachet, rulați `npm ci` și
`npm run build` în acest director înainte de a încerca din nou.

## Verificați-vă înțelegerea

Ce se întâmplă când apelantul omite un argument obligatoriu? Validatorul raportează
o eroare a instrumentului, în loc să returneze un rezultat aritmetic.

## Rezumat

Registrul descrie instrumentele și le validează argumentele înainte de distribuire.

## Ce urmează

Reveniți la [lecția avansată despre server](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->