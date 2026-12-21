# Kør dette eksempel

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med det officielle C# SDK 2.4.1.

Kør en .NET-klient, der forbinder en model med en lokal beregnerserver.

## Det lærer du

Konvertér MCP-værktøjer til modelværktøjsdefinitioner, og udfør et valgt værktøj.

## Forudsætninger

> [!NOTE]
> Udrul en aktiv model, f.eks. `gpt-5.1` i Microsoft Foundry, og konfigurer
> dens slutpunkt, API-nøgle og udrulningsnavn.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Brug [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Brug en fuld klon af repositoriet, og kør kommandoerne fra denne mappe. Udbyder
forespørgsler kan medføre omkostninger. Den faste aritmetikprompt og værktøjsdefinitionerne
sendes til modeludbyderen; brug ikke-følsomme eksempler, hvis du ændrer dem.
Værktøjskaldets argumenter vises, så gennemgå outputtet, før du deler det.

MCP-klienten fastlåser protokolversionen `2026-07-28` så opdagelse og metadata for hver anmodning ikke lydløst falder tilbage til et ældre handtryk. OpenAI-klienten kalder modellen direkte; dette eksempel bruger ikke MCP-sampling, der initieres af serveren.

## Byg serveren

Klienten starter den kompilerede .NET-server fra `02-client/solution/server`, så byg den først:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Installér biblioteker

```sh
dotnet restore
```

Dette installerer OpenAI .NET-klienten og Model Context Protocol SDK'et.

## Kør

```sh
dotnet run
```

Med en model, der vælger `add` værktøj skal du gennemgå dets navn og argumenter og
indtast `y` for at godkende. Et afslag eller ikke-interaktivt input medfører, at handlingen afvises. Outputtet
kan ligne følgende; modellens valg og svar kan variere.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

Klienten viser serverens værktøjer, giver modellen deres definitioner
og viser resultatet, når modellen vælger et værktøj. Dette eksempel sender ikke
værktøjsresultatet tilbage til modellen for at få et nyt svar.

## Test uden cloud-legitimationsoplysninger

Følg [testvejledningen til .NET](../../../tests/dotnet/README.md). Testpakken starter et lokalt, simuleret modelslutpunkt, kontrollerer den genererede værktøjsdefinition og verificerer, at et ikke-interaktivt værktøjskald afvises. Den foretager ingen cloud-kald og kræver ingen legitimationsoplysninger.

Kørsel mod Microsoft Foundry kræver legitimationsoplysninger og en aktiv udrulning.
Den simulerede tjeneste validerer ikke cloud-godkendelse eller modeltilgængelighed.

## Fejlfinding

Hvis klienten ikke kan starte serveren, skal du kontrollere, at `dotnet build` er fuldført
i servermappen. Ved fejl fra udbyderen skal du kontrollere slutpunktet, udrulningsnavnet
og API-nøglen i det samme terminalvindue; del ikke nøglen.

## Kontrollér din forståelse

Verificerer den offline-simulering adgang til din cloud-udrulning? Nej. Den tester
klienten og MCP-serveren uden at foretage et cloud-kald.

## Oversigt

Klienten giver modellen MCP-værktøjsdefinitioner og kalder serveren.

## Næste skridt

Fortsæt med [at bruge en server i VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->