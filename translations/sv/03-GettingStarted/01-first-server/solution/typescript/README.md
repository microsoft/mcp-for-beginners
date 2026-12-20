# Köra det här exemplet

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Det här får du lära dig

Starta en server och granska dess verktyg, resurs och prompt.

## Förkunskaper

Du behöver [Node.js](https://nodejs.org/) 26.14.0 LTS, som inkluderar `npm` och `npx`. Använd en LTS-version som stöds.
Det här exemplet hör ihop med [din första server](../../README.md). Den tillhandahåller ett
additionverktyg, en hälsningsresurs och en kodgranskningsprompt. Kör kommandona
nedan från den här katalogen.

## Begrepp

Ett verktyg utför en åtgärd, en resurs tillhandahåller data och en prompt ger ett
återanvändbart meddelande. Stdio transporterar MCP-meddelanden via en process standard-
indata och utdata.

## -1- Installera beroendena

```bash
npm ci
```

## -2- Bygg exemplet

```bash
npm run build
```

Det här kompilerar `src/index.ts` till `build/index.js`.

## -3- Kör exemplet

```bash
npm start
```

Servern använder stdio-transporten, så den skriver inte ut något utan väntar på en klient via stdin. Tryck på `Ctrl+C` för att stoppa den.

## -4- Testa exemplet

Du behöver inte låta servern från steg 3 fortsätta köras: inspektören startar en egen kopia av servern. Kör följande kommando:

```bash
npm run inspector
```

Det här bör starta en webbserver med ett visuellt gränssnitt där du kan testa exemplet.

När servern är ansluten:

- prova att visa verktygen och kör `add`, med argumenten 2 och 4 bör du se 6 i resultatet.
- gå till resurser och resursmallar och välj `greeting`, ange ett namn så bör du se en hälsning med namnet du angav.
- gå till prompts och välj `review-code`, ange lite kod så bör du se en prompt som ber dig granska den.

### Testning i CLI-läge

Inspektören du körde är en Node.js-app. Du kan också starta den i CLI-läge genom att köra följande kommando:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Det här listar serverns verktyg. Utdata innehåller ett `add` verktyg med numeriska
`a` och `b` indata, ungefär som följande; ytterligare metadata kan förekomma:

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

Anropa ett verktyg genom att skriva:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Den returnerade texten innehåller `3`, ungefär som följande; ytterligare metadata
kan förekomma:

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

Läs hälsningsresursen genom att skriva:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Det returnerade innehållet innehåller en hälsning, ungefär som följande; ytterligare
metadata kan förekomma:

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
> Läs mer om [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Felsökning

Om ditt npm-register inte hittar Inspector 2.18.0 använder du
[instruktionerna för att bygga från källkoden](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
för att bygga dess CLI i stället. CLI-versionen som byggts från källkoden är fristående från webbgränssnittet.

## Kontrollera att du förstått

Måste Inspector-servern från steg 3 fortsätta köras? Nej. Inspector
startar sin egen server.

## Sammanfattning

Servern exponerar ett verktyg, en resursmall och en prompt via stdio.

## Nästa steg

Fortsätt med [din första klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->