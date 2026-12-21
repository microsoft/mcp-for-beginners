# Rularea acestui exemplu

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Ce vei învăța

Pornește un server și inspectează instrumentul, resursa și promptul acestuia.

## Cerințe preliminare

Ai nevoie de [Node.js](https://nodejs.org/) 26.14.0 LTS, care include `npm` și `npx`. Folosește o versiune LTS acceptată.
Acest exemplu însoțește [primul tău server](../../README.md). Acesta oferă un
instrument de adunare, o resursă de salut și un prompt pentru revizuirea codului. Rulează comenzile
de mai jos din acest director.

## Concepte

Un instrument efectuează o acțiune, o resursă furnizează date, iar un prompt oferă un
mesaj reutilizabil. Stdio transportă mesaje MCP prin fluxurile standard de
intrare și ieșire ale unui proces.

## -1- Instalează dependențele

```bash
npm ci
```

## -2- Construiește exemplul

```bash
npm run build
```

Aceasta compilează `src/index.ts` în `build/index.js`.

## -3- Rulează exemplul

```bash
npm start
```

Serverul folosește transportul stdio, așa că nu afișează nimic și așteaptă un client pe stdin. Apasă `Ctrl+C` pentru a-l opri.

## -4- Testează exemplul

Nu trebuie să păstrezi serverul de la pasul 3 în funcțiune: inspectorul pornește o copie proprie a serverului. Rulează următoarea comandă:

```bash
npm run inspector
```

Aceasta ar trebui să pornească un server web cu o interfață vizuală care îți permite să testezi exemplul.

După conectarea serverului:

- încearcă să enumeri instrumentele și să rulezi `add`, cu argumentele 2 și 4, ar trebui să vezi 6 în rezultat.
- accesează resursele și șabloanele de resurse și selectează `greeting`, introdu un nume și ar trebui să vezi un salut cu numele furnizat.
- accesează prompturile și selectează `review-code`, introdu niște cod și ar trebui să vezi un prompt care solicită revizuirea acestuia.

### Testarea în modul CLI

Inspectorul pe care l-ai rulat este o aplicație Node.js. Îl poți lansa și în modul CLI rulând următoarea comandă:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Aceasta enumeră instrumentele serverului. Rezultatul include un `add` instrument cu intrări numerice
`a` și `b` , similar cu următoarele; pot apărea metadate suplimentare:

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

Pentru a invoca un instrument, tastează:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Textul returnat include `3`, similar cu următoarele; pot apărea metadate suplimentare
pot apărea:

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

Pentru a citi resursa de salut, tastează:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Conținutul returnat include un salut, similar cu următorul; pot apărea metadate
suplimentare:

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> Citește mai multe despre [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Depanare

Dacă registrul npm nu găsește Inspector 2.18.0, folosește
[instrucțiunile de construire din sursă](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
pentru a-i construi CLI-ul. CLI-ul construit din sursă este separat de interfața web.

## Verifică-ți înțelegerea

Trebuie ca Inspector să mențină în funcțiune serverul de la pasul 3? Nu. Inspectorul
își pornește propriul server.

## Rezumat

Serverul expune un instrument, un șablon de resursă și un prompt prin stdio.

## Ce urmează

Continuă cu [primul tău client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->