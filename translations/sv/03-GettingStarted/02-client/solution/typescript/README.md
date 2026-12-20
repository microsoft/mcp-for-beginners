# Köra det här exemplet

Den här lektionen följer [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kör en klient som startar och kommunicerar med en lokal MCP-server.

## Det här får du lära dig

Hämta en prompt, läs en resurs och anropa ett verktyg.

## Förkunskaper

Du behöver [Node.js](https://nodejs.org/) 26.14.0 LTS. Använd en LTS-version som fortfarande stöds.
Det här exemplet hör ihop med [klientlektionen](../../README.md).
Kör kommandona nedan från den här katalogen.

## -1- Installera beroendena

```bash
npm ci
```

## -2- Bygg exemplet

```bash
npm run build
```

Det här kompilerar servern (`src/index.ts`) och klienten (`src/client.ts`)
till `build/`.

## -3- Kör klienten

```sh
npm run client
```

Klienten startar servern via standardinmatning och standardutmatning (stdio), så du
behöver ingen separat serverterminal. Den hämtar en prompt (ett återanvändbart meddelande),
listar resursmallar (mönster för resursadresser), läser
`greeting://hello` , anropar `add` och avslutar sedan.

Du bör se ett resultat som liknar det här:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Verktygsresultatet kan innehålla ytterligare metadata.

## Felsökning

Om klienten inte hittar servern kör du `npm ci` och `npm run build` i den här
katalogen först. Klienten startar `build/index.js` själv.

## Kontrollera att du förstått

Behöver du en separat serverterminal? Nej. Klienten startar stdio-servern.

## Sammanfattning

Klienten startar en server, använder dess prompt, resurs och verktyg och stänger den sedan.

## Nästa steg

Fortsätt med [LLM-klientlektionen](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->