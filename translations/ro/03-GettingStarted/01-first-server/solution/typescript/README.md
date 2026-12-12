# Rularea acestui exemplu

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Ce veți învăța

Porniți un server și inspectați instrumentul, resursa și promptul acestuia.

## Cerințe preliminare

Aveți nevoie de [Node.js](https://nodejs.org/) 26.14.0 LTS, care include `npm` și `npx`. Folosiți o versiune LTS acceptată.
Acest exemplu însoțește [primul dvs. server](../../README.md). Oferă un
instrument de adunare, o resursă de salut și un prompt de revizuire a codului. Executați comenzile
de mai jos din acest director.

## Concepte

Un instrument efectuează o acțiune, o resursă furnizează date, iar un prompt oferă un
mesaj reutilizabil. Stdio transportă mesajele MCP prin fluxul standard de
intrare și ieșire al unui proces.

## -1- Instalați dependențele

```bash
npm ci
```

## -2- Compilați exemplul

```bash
npm run build
```

Acest lucru compilează `src/index.ts` în `build/index.js`.

## -3- Rulați exemplul

```bash
npm start
```

Serverul folosește transportul stdio, așa că nu afișează nimic și așteaptă un client la stdin. Apăsați `Ctrl+C` pentru a-l opri.

## -4- Testați exemplul

Nu trebuie să lăsați serverul de la pasul 3 să ruleze: inspectorul pornește o copie proprie a serverului. Rulați următoarea comandă:

```bash
npm run inspector
```

Aceasta ar trebui să pornească un server web cu o interfață vizuală care vă permite să testați exemplul.

După conectarea serverului:

- încercați să listați instrumentele și să rulați `add`, cu argumentele 2 și 4; rezultatul ar trebui să fie 6.
- accesați Resurse și Șabloane de resurse și selectați `greeting`, introduceți un nume și ar trebui să vedeți un salut care include numele furnizat.
- accesați Prompturi și selectați `review-code`, introduceți niște cod și ar trebui să vedeți un prompt care vă cere să-l revizuiți.

### Testarea în modul CLI

Inspectorul pe care l-ați rulat este o aplicație Node.js. Îl puteți lansa și în modul CLI, rulând următoarea comandă:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Aceasta listează instrumentele serverului. Rezultatul include un `add` instrument cu argumente numerice
`a` și `b` ca intrări, similar cu exemplul următor; pot apărea metadate suplimentare:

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

Pentru a invoca un instrument, tastați:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Textul returnat include `3`, similar cu exemplul următor; pot apărea metadate
suplimentare:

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

Pentru a citi resursa de salut, tastați:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Conținutul returnat include un salut, similar cu exemplul următor; pot apărea și
metadate suplimentare:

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
> Aflați mai multe despre [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Depanare

Dacă registrul npm nu găsește Inspector 2.18.0, folosiți
[instrucțiunile de compilare din sursă](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
pentru a-i compila interfața CLI. Interfața CLI compilată din sursă este separată de interfața web.

## Verificați-vă înțelegerea

Inspectorul are nevoie ca serverul de la pasul 3 să rămână pornit? Nu. Inspectorul
își pornește propriul server.

## Rezumat

Serverul expune un instrument, un șablon de resursă și un prompt prin stdio.

## Ce urmează

Continuați cu [primul dvs. client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->