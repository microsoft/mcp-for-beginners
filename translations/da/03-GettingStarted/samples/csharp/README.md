# Grundlæggende MCP-lommeregner-tjeneste

Denne lektion er rettet mod [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med det officielle C# SDK 2.4.1.

Denne tjeneste leverer grundlæggende lommeregnerfunktioner via Model Context Protocol (MCP). Den er udformet som et enkelt eksempel for begyndere, der lærer om MCP-implementeringer.

Du kan finde flere oplysninger i [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## Det lærer du

Opret forbindelse fra en vært til en lokal lommeregner, og undersøg et værktøjsresultat.

## Forudsætninger og automatiserede tests

Brug [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Følg [vejledningen til .NET-tests](../../tests/dotnet/README.md) for at bygge eksemplet og køre aritmetiske enhedstests samt en streng `2026-07-28` stdio-smoketest.
Se [lektionen om den første server](../../01-first-server/README.md).

SDK'et håndterer opdagelse, metadata for hver anmodning og resultatomslag. Smoketesten kalder alle værktøjerne og kontrollerer, at division med nul returnerer en værktøjsfejl.

## Funktioner

Denne lommeregner-tjeneste tilbyder følgende funktioner:

1. **Grundlæggende aritmetiske operationer**:
   - Addition af to tal
   - Subtraktion af et tal fra et andet
   - Multiplikation af to tal
   - Division af et tal med et andet (med kontrol af division med nul)

## Konfiguration

Følg [VS Code-lektionen](../../04-vscode/README.md)
for at tilføje en **Command (stdio)** server. Brug `dotnet run --project` efterfulgt af
den absolutte sti til `03-GettingStarted/samples/csharp/src/calculator.csproj`
i din checkout. Sæt stien i citationstegn, hvis den indeholder mellemrum.

Følgende editoradministrerede konfiguration er til den forældede Local
harness. Dens inputprompt kan ikke videresendes til Copilot. Se
[konfigurationsreferencen](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
før du genbruger den.

1. **Konfigurer en ældre MCP-server**:
   - Åbn dit arbejdsområde i VS Code.
   - Opret en `.vscode/mcp.json` fil i mappen for dit arbejdsområde for at konfigurere MCP-servere. Eksempel på konfiguration:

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
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - Du bliver bedt om at angive roden til GitHub-repositoriet, som kan hentes fra kommandoen, `git rev-parse --show-toplevel`.

## Brug af tjenesten

Tjenesten eksponerer følgende API-endpoints via MCP-protokollen:

- `add(numberA, numberB)`: Læg to tal sammen
- `subtract(numberA, numberB)`: Træk det andet tal fra det første
- `multiply(numberA, numberB)`: Multiplicer to tal
- `divide(numberA, numberB)`: Divider det første tal med det andet (med kontrol af division med nul)
- `is_prime(number)`: Kontrollér, om et tal er et primtal

## Test med Github Copilot Chat i VS Code

1. Prøv at sende en anmodning til tjenesten ved hjælp af MCP-protokollen. Du kan for eksempel spørge:
   - "Læg 5 og 3 sammen"
   - "Træk 10 fra 4"
   - "Multiplicer 6 og 7"
   - "Divider 8 med 2"
   - "Er 37854 et primtal?"
2. Vælg værktøjerne for den konfigurerede lommeregner-server i Copilot. Gennemgå
   opkaldsdetaljerne og resultatet for at bekræfte, at værktøjet blev kørt.


## Containerbaseret version

Den foregående løsning er god, når du har .NET SDK'et installeret, og alle afhængighederne er på plads. Hvis du vil dele løsningen eller køre den i et andet miljø, kan du dog bruge den containerbaserede version.

1. Start Docker, og sørg for, at det kører.
1. Gå til mappen fra en terminal `03-GettingStarted\samples\csharp\src` 
1. Kør følgende for at bygge et lokalt Docker-image til lommeregner-tjenesten:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Det er valgfrit at publicere et image, og det kræver et registry samt passende adgang.
Det lokale eksempel kræver ikke upload.

## Brug den Docker-baserede version med ældre konfiguration

Følgende `servers` og `envFile` eksempel er editoradministreret og er ikke en
indbygget Copilot-konfiguration. Til en ny Copilot-session skal du tilføje kommandoen
`docker run --rm -i mcp-calculator` ved hjælp af **MCP: Add Server** i stedet.

1. I `.vscode/mcp.json` filen skal du erstatte serverkonfigurationen med følgende:
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   Flaget `--rm` fjerner containeren, når den stopper, og `-i` holder
   standardinput åbent for MCP-meddelelser. Det sidste argument er det lokale image.

## Test den Docker-baserede version

I den ældre editoradministrerede konfiguration skal du starte serveren med dens
**Start** handling. I en Copilot-session skal du i stedet bruge den konfigurerede kommando.
Bed derefter lommeregneren om at udføre en beregning, og undersøg værktøjsresultatet.

## Fejlfinding

Hvis serveren ikke starter, skal du kontrollere projektstien og den valgte .NET SDK.
For containerindstillingen skal du kontrollere, at Docker kører, og at det lokale image
blev bygget uden fejl.

## Kontrollér din forståelse

Hvorfor bruger Docker-kommandoen `-i`? Den holder standardinput åbent for MCP
meddelelser.

## Oversigt

Den lokale lommeregner eksponerer værktøjer til aritmetik og kontrol af primtal via stdio.

## Næste trin

Fortsæt med [din første klient](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->