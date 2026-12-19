# Kør dette eksempel

Denne lektion er baseret på [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Det lærer du

Start en server, og undersøg dens værktøj, ressource og prompt.

## Forudsætninger

Du skal bruge [Node.js](https://nodejs.org/) 26.14.0 LTS, som inkluderer `npm` og `npx`. Brug en understøttet LTS-version.
Dette eksempel hører sammen med [din første server](../../README.md). Det indeholder et
additionsværktøj, en hilsenressource og en kodegennemgangsprompt. Kør kommandoerne
nedenfor fra denne mappe.

## Begreber

Et værktøj udfører en handling, en ressource leverer data, og en prompt leverer en
genanvendelig meddelelse. Stdio transporterer MCP-meddelelser via en process standard
input og output.

## -1- Installer afhængighederne

```bash
npm ci
```

## -2- Byg eksemplet

```bash
npm run build
```

Dette kompilerer `src/index.ts` til `build/index.js`.

## -3- Kør eksemplet

```bash
npm start
```

Serveren bruger stdio-transporten, så den skriver ikke noget og venter på en klient via stdin. Tryk på `Ctrl+C` for at stoppe den.

## -4- Test eksemplet

Du behøver ikke at lade serveren fra trin 3 køre: Inspector starter sin egen kopi af serveren. Kør følgende kommando:

```bash
npm run inspector
```

Dette bør starte en webserver med en visuel grænseflade, hvor du kan teste eksemplet.

Når serveren er tilsluttet:

- prøv at få vist værktøjerne, og kør `add`, med argumenterne 2 og 4 bør du se 6 i resultatet.
- gå til Ressourcer og ressourceskabeloner, og vælg `greeting`, indtast et navn, så bør du se en hilsen med det navn, du angav.
- gå til Prompter, og vælg `review-code`, indtast noget kode, så bør du se en prompt, der beder om at gennemgå den.

### Test i CLI-tilstand

Inspector, som du kørte, er en Node.js-app. Du kan også starte den i CLI-tilstand ved at køre følgende kommando:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Dette viser serverens værktøjer. Outputtet indeholder et `add` værktøj med numeriske
`a` og `b` input, som i det følgende eksempel; der kan forekomme yderligere metadata:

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

Skriv følgende for at kalde et værktøj:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Den returnerede tekst indeholder `3`, svarende til følgende; der kan forekomme yderligere metadata
:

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

Skriv følgende for at læse hilsenressourcen:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Det returnerede indhold indeholder en hilsen, som i det følgende eksempel; der kan forekomme yderligere
metadata:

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
> Læs mere om [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Fejlfinding

Hvis dit npm-register ikke kan finde Inspector 2.18.0, skal du bruge
[vejledningen til at bygge fra kildekoden](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
for i stedet at bygge CLI'en. CLI'en, der er bygget fra kildekoden, er adskilt fra webgrænsefladen.

## Tjek din forståelse

Skal Inspector bruge, at serveren fra trin 3 fortsat kører? Nej. Inspector
starter sin egen server.

## Opsummering

Serveren eksponerer et værktøj, en ressourceskabelon og en prompt via stdio.

## Hvad nu?

Fortsæt med [din første klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->