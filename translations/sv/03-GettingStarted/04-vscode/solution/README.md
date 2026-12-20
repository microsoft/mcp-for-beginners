# Konfigurationsexempel för VS Code

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Konfigurera en lokal server för Copilot i VS Code och jämför sedan med det äldre
konfigurationsformatet som hanteras av redigeraren.

## Det här får du lära dig

Lägg till en stdio-server och kontrollera resultatet av ett verktygsanrop.

## Förutsättningar

Använd VS Code med Copilot och den [första TypeScript-servern](../../01-first-server/solution/typescript/README.md)
som byggdes i en fullständig klon av lagringsplatsen.

## Aktuell Copilot-konfiguration

Bygg den [första TypeScript-servern](../../01-first-server/solution/typescript/README.md).
Kör **MCP: Lägg till server**, välj **Kommando (stdio)**,
och ange `node` följt av den absoluta sökvägen till den byggda `build/index.js`.
Ge den namnet `hello-mcp` och välj **Global** > **Copilot Global**. Be Copilot
att använda dess `add` verktyg och kontrollera verktygsresultatet. Se [lektionen](../README.md)
för de fullständiga stegen.

## Exempel på äldre konfiguration

Konfigurationen nedan är ett äldre exempel som hanteras av redigeraren för den utfasade
Local harness. Poster som uppfyller kraven kan vidarebefordras till Copilot, men
indataprompten som är specifik för Local i .NET-exemplet kan inte det. Se
[konfigurationsreferensen](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
innan du återanvänder den.

### Äldre redigerarhanterad mcp.json

Här är en fil som du kan använda som referens, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Kopiera den till en `.vscode` mapp i arbetsytan som du öppnar i VS Code.

Ändra serverposten efter behov så att den pekar på din server, inklusive det fullständiga kommandot för att köra den. Använd en absolut sökväg eller `${workspaceFolder}`: en relativ sökväg som `build/index.js` fungerar bara när arbetsytan du öppnade är serverns egen mapp.

I exempelfilen som nämndes ovan ser serverposten ut så här. Den förutsätter att du öppnade den här lagringsplatsen som arbetsyta och startar TypeScript-servern från [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), så bygg den servern först:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

Du kan behöva ange GitHub-lagringsplatsens rot, som kan hämtas från kommandot, `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

Node.js-posten motsvarar att köra `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`.NET-posten fungerar också med `${workspaceFolder}` i stället för `${input:repository-root}` när du öppnade lagringsplatsen som arbetsyta.

- Ändra den här serverposten så att den passar platsen för din serverfil eller det som krävs för att starta servern, beroende på vilken körmiljö och serverplats du har valt.

## Använd funktionerna i den äldre servern

- Klicka på `play` ikonen när du har lagt till *mcp.json* i mappen *.vscode* ,

    Observera att verktygsikonen ändras och visar att antalet tillgängliga verktyg har ökat. Verktygsikonen finns precis ovanför chattfältet i GitHub Copilot.

## Kör ett verktyg i det äldre gränssnittet

- Skriv en prompt i chattfönstret som motsvarar beskrivningen av verktyget. Om du till exempel vill aktivera verktyget `add` skriver du något i stil med ”lägg till 3 till 20”.

    Du bör se ett verktyg visas ovanför chattens textruta, där du kan välja att köra verktyget, som i den här bilden:

    ![Äldre chattgränssnitt som begär godkännande för att köra tilläggsverktyget.](../../../../../translated_images/sv/vscode-agent.d5a0e0b897331060.webp)

    Om du väljer verktyget bör resultatet bli talet ”23” om prompten var som i exemplet ovan.

## Felsökning

Om Copilot inte kan starta servern kontrollerar du att servern har byggts och att den
konfigurerade absoluta sökvägen pekar på `build/index.js`.

## Kontrollera dina kunskaper

Vad syftar `${workspaceFolder}` på i exemplet som hanteras av redigeraren? Det är den
mapp du öppnade i VS Code, så serversökvägen måste vara relativ till den
mappen. Den inbyggda Copilot-konfigurationen använder ett annat format.

## Sammanfattning

Den aktuella Copilot-konfigurationen och den äldre redigerarhanterade konfigurationen använder olika
format för att registrera en server.

## Nästa steg

Fortsätt med [stdio-transporten](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->