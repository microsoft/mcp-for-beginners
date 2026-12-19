# Lommeregner-server til .NET-klienten

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med det officielle C# SDK 2.4.1.

Byg den lommeregner-server, der bruges af .NET-klienten.

## Det lærer du

Start en stdio-server, og opret forbindelse til den ledsagende klient.

## Forudsætninger

Brug [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) og en fuld klon af repositoriet.
Gennemgå [den første klientlektion](../../README.md).

## Byg og kør

Fra denne mappe:

```shell
dotnet build
dotnet run --no-build
```

Serveren venter på stdio-anmodninger og logger til stderr. SDK'et håndterer registrering, protokolmetadata for hver anmodning og resultatomslag. Dets `add` værktøj tager heltalsargumenter `a` og `b`; `a=2, b=4` returnerer `Sum 6`.

Den [grundlæggende klient](../dotnet/README.md) starter automatisk den byggede server. Lad ikke en separat serverproces køre, når du bruger den.

## Test

Følg [testinstruktionerne til .NET](../../../tests/dotnet/README.md). Testpakken bruger en streng `2026-07-28` klient til at finde serveren, vise og kalde `add`, og kontrollere fejl for ikke-understøttede versioner uden et initialiseringshandshake.

## Fejlfinding

Hvis klienten ikke kan starte serveren, skal du køre `dotnet build` i denne mappe
og kontrollere, at .NET 10 SDK er valgt.

## Kontrollér din forståelse

Har .NET-klienten brug for en separat serverproces? Nej. Klienten
starter automatisk den kompilerede server.

## Opsummering

Den ledsagende klient starter denne kompilerede server som en underproces.

## Hvad nu?

Kør [den grundlæggende .NET-klient](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->