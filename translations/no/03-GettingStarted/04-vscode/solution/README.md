# Eksempel på VS Code-konfigurasjon

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Konfigurer en lokal server for Copilot i VS Code, og sammenlign deretter det eldre
konfigurasjonsformatet som administreres av redigeringsprogrammet.

## Dette lærer du

Legg til en stdio-server, og kontroller resultatet av et verktøykall.

## Forutsetninger

Bruk VS Code med Copilot og [TypeScript-serveren fra den første leksjonen](../../01-first-server/solution/typescript/README.md)
som er bygget i en fullstendig klone av repositoriet.

## Gjeldende Copilot-oppsett

Bygg [TypeScript-serveren fra den første leksjonen](../../01-first-server/solution/typescript/README.md).
Kjør **MCP: Legg til server**, velg **Kommando (stdio)**,
og skriv inn `node` etterfulgt av den absolutte banen til den bygde `build/index.js`.
Gi den navnet `hello-mcp` og velg **Global** > **Copilot Global**. Be Copilot
om å bruke `add` verktøyet, og kontroller resultatet. Se [leksjonen](../README.md)
for alle trinnene.

## Eksempel på eldre konfigurasjon

Konfigurasjonen nedenfor er et eldre eksempel som administreres av redigeringsprogrammet, for det utdaterte
Local-harneset. Oppføringer som oppfyller kravene, kan videresendes til Copilot, men
inndataledeteksten som er spesifikk for Local i .NET-eksemplet, kan ikke videresendes. Se
[konfigurasjonsreferansen](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
før du bruker den på nytt.

### Eldre redigeringsprogramadministrert mcp.json

Her er en fil du kan bruke som referanse, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Kopier den til en `.vscode` mappe i arbeidsområdet du åpner i VS Code.

Endre serveroppføringen etter behov slik at den peker til serveren din, inkludert hele kommandoen for å kjøre den. Bruk en absolutt bane eller `${workspaceFolder}`: en relativ bane, for eksempel `build/index.js` fungerer bare når arbeidsområdet du har åpnet, er serverens egen mappe.

I eksempelfilen som er nevnt ovenfor, ser serveroppføringen slik ut. Den forutsetter at du har åpnet dette repositoriet som arbeidsområde, og starter TypeScript-serveren fra [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), så bygg serveren først:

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

Du må kanskje oppgi roten til GitHub-repositoriet, som kan hentes med kommandoen `git rev-parse --show-toplevel`.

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

Node.js-oppføringen tilsvarer å kjøre `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. .NET-oppføringen fungerer også med `${workspaceFolder}` i stedet for `${input:repository-root}` når du har åpnet repositoriet som arbeidsområde.

- Endre denne serveroppføringen slik at den passer til hvor serverfilen din ligger, eller til det som kreves for å starte serveren, avhengig av valgt kjøretidsmiljø og serverplassering.

## Bruk funksjonene i den eldre serveren

- Klikk på `play` -ikonet når du har lagt til *mcp.json* i *.vscode* -mappen.

    Legg merke til at verktøyikonet endres og viser at flere verktøy er tilgjengelige. Verktøyikonet ligger rett over chattefeltet i GitHub Copilot.

## Kjør et verktøy i det eldre grensesnittet

- Skriv en ledetekst i chattevinduet som passer til beskrivelsen av verktøyet. Hvis du for eksempel vil aktivere verktøyet `add` skriver du noe som «legg til 3 og 20».

    Du skal se et verktøy vises over tekstboksen for chatten, der du kan velge å kjøre verktøyet, slik som i dette bildet:

    ![Tidligere chattegrensesnitt som ber om godkjenning for å kjøre add-verktøyet.](../../../../../translated_images/no/vscode-agent.d5a0e0b897331060.webp)

    Hvis du velger verktøyet, skal resultatet være tallet «23» hvis du brukte ledeteksten vi nevnte tidligere.

## Feilsøking

Hvis Copilot ikke kan starte serveren, må du kontrollere at serveren er bygget, og at den
konfigurerte absolutte banen peker til `build/index.js`.

## Test forståelsen din

Hva `${workspaceFolder}` refererer til i eksemplet som administreres av redigeringsprogrammet? Det er
mappen du åpnet i VS Code, så serverbanen må være relativ til den
mappen. Den opprinnelige Copilot-konfigurasjonen bruker et annet format.

## Oppsummering

Det gjeldende Copilot-oppsettet og den eldre konfigurasjonen som administreres av redigeringsprogrammet, bruker forskjellige
formater for å registrere en server.

## Hva nå?

Fortsett med [stdio-transporten](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->