# Rularea acestui exemplu

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rulați un client care pornește și comunică cu un server MCP local.

## Ce veți învăța

Obțineți un prompt, citiți o resursă și apelați un instrument.

## Cerințe preliminare

Aveți nevoie de [Node.js](https://nodejs.org/) 26.14.0 LTS. Utilizați o versiune LTS acceptată.
Acest exemplu însoțește [lecția despre client](../../README.md).
Rulați comenzile de mai jos din acest director.

## -1- Instalați dependențele

```bash
npm ci
```

## -2- Compilați exemplul

```bash
npm run build
```

Acesta compilează serverul (`src/index.ts`) și clientul (`src/client.ts`)
în `build/`.

## -3- Rulați clientul

```sh
npm run client
```

Clientul pornește serverul prin intrarea și ieșirea standard (stdio), așadar nu aveți
nevoie de un terminal separat pentru server. Acesta obține un prompt (un mesaj reutilizabil),
listează șabloanele de resurse (modele pentru adresele resurselor), citește
`greeting://hello` resursa, apelează `add` instrumentul, apoi se închide.

Ar trebui să vedeți un rezultat similar cu:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Rezultatul instrumentului poate include metadate suplimentare.

## Depanare

Dacă clientul nu găsește serverul, rulați `npm ci` și `npm run build` mai întâi în acest
director. Clientul lansează `build/index.js` pe cont propriu.

## Verificați-vă înțelegerea

Aveți nevoie de un terminal separat pentru server? Nu. Clientul pornește serverul stdio.

## Rezumat

Clientul pornește un server, îi folosește promptul, resursa și instrumentul, apoi îl închide.

## Ce urmează

Continuați cu [lecția despre clientul LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->