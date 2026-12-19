# Eksempel på VS Code-konfiguration

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Konfigurer en lokal server til Copilot i VS Code, og sammenlign derefter det ældre
editorstyrede konfigurationsformat.

## Det lærer du

Tilføj en stdio-server, og kontrollér resultatet af et værktøjskald.

## Forudsætninger

Brug VS Code med Copilot og den [TypeScript-førsteserver](../../01-first-server/solution/typescript/README.md)
bygget i en komplet klon af repositoriet.

## Aktuel Copilot-opsætning

Byg [TypeScript-førsteserveren](../../01-first-server/solution/typescript/README.md).
Kør **MCP: Add Server**, vælg **Command (stdio)**,
og indtast `node` efterfulgt af den absolutte sti til den byggede `build/index.js`.
Navngiv den `hello-mcp` og vælg **Global** > **Copilot Global**. Bed Copilot
om at bruge sit `add` værktøj, og kontrollér resultatet. Se [lektionen](../README.md)
for de komplette trin.

## Eksempel på ældre konfiguration

Konfigurationen nedenfor er et ældre editorstyret eksempel til det udfasede
Local harness. Kvalificerede poster kan videresendes til Copilot, men den
Local-specifikke inputprompt i .NET-eksemplet kan ikke. Se
[konfigurationsreferencen](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
før du genbruger den.

### Ældre editorstyret mcp.json

Her er en fil, du kan bruge som reference, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Kopiér den til en `.vscode` mappe i det arbejdsområde, du åbner i VS Code.

Rediger serverposten efter behov, så den peger på din server, herunder den fulde kommando, der skal køres. Brug en absolut sti, eller `${workspaceFolder}`: en relativ sti som `build/index.js` fungerer kun, når det arbejdsområde, du har åbnet, er selve serverens mappe.

I den ovenfor omtalte eksempelfil ser serverposten sådan ud. Den forudsætter, at du har åbnet dette repository som arbejdsområdet, og starter TypeScript-serveren fra [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), så byg serveren først:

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

Du skal muligvis angive roden af GitHub-repositoriet, som kan hentes fra kommandoen, `git rev-parse --show-toplevel`.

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

Node.js-posten svarer til at køre `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`.NET-posten fungerer også med `${workspaceFolder}` i stedet for `${input:repository-root}` når du har åbnet repositoriet som arbejdsområdet.

- Tilpas denne serverpost efter placeringen af din serverfil eller efter det, der kræves for at starte serveren, afhængigt af det valgte runtime-miljø og serverens placering.

## Brug funktionerne i den ældre server

- Klik på `play` -ikonet, når du har tilføjet *mcp.json* til mappen *.vscode* ,

    Bemærk, at værktøjsikonet ændres, så antallet af tilgængelige værktøjer øges. Værktøjsikonet er placeret lige over chatfeltet i GitHub Copilot.

## Kør et værktøj i den ældre grænseflade

- Skriv en prompt i chatvinduet, der passer til beskrivelsen af dit værktøj. Hvis du for eksempel vil aktivere værktøjet `add` skal du skrive noget i retning af "add 3 to 20".

    Du bør se et værktøj blive vist over chattekstfeltet, hvor du kan vælge at køre værktøjet, som vist her:

    ![Tidligere chatgrænseflade, der beder om godkendelse til at køre add-værktøjet.](../../../../../translated_images/da/vscode-agent.d5a0e0b897331060.webp)

    Hvis du vælger værktøjet, bør det give det numeriske resultat "23", hvis din prompt var som nævnt tidligere.

## Fejlfinding

Hvis Copilot ikke kan starte serveren, skal du kontrollere, at serveren er bygget, og at den
konfigurerede absolutte sti peger på `build/index.js`.

## Kontrollér din forståelse

Hvad henviser `${workspaceFolder}` til i det editorstyrede eksempel? Det er den
mappe, du åbnede i VS Code, så serverstien skal være relativ til den
mappe. Copilots oprindelige konfiguration bruger et andet format.

## Opsummering

Den aktuelle Copilot-opsætning og den ældre editorstyrede konfiguration bruger forskellige
formater til registrering af en server.

## Næste trin

Fortsæt med [stdio-transporten](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->