# Kalkulatorserver for .NET-klienten

Denne leksjonen retter seg mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med den offisielle C# SDK 2.4.1.

Bygg kalkulatorserveren som brukes av .NET-klienten.

## Dette lærer du

Start en stdio-server og koble den til den tilhørende klienten.

## Forutsetninger

Bruk [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) og en fullstendig klone av repositoriet.
Se gjennom [den første klientleksjonen](../../README.md).

## Bygg og kjør

Fra denne katalogen:

```shell
dotnet build
dotnet run --no-build
```

Serveren venter på forespørsler via stdio og logger til stderr. SDK-et håndterer oppdagelse, protokollmetadata per forespørsel og resultatkonvolutter. Det `add` verktøyet tar heltallsargumenter `a` og `b`; `a=2, b=4` returnerer `Sum 6`.

Den [grunnleggende klienten](../dotnet/README.md) starter den kompilerte serveren automatisk. Ikke la en separat serverprosess kjøre for den.

## Test

Følg instruksjonene fra rotkatalogen til repositoriet [for .NET-testing](../../../tests/dotnet/README.md). Testpakken bruker en streng `2026-07-28` klient til å oppdage serveren, liste opp og kalle `add`, og verifisere feil for versjoner som ikke støttes, uten et initialiseringshåndtrykk.

## Feilsøking

Hvis klienten ikke kan starte serveren, kjør `dotnet build` i denne katalogen
og kontroller at .NET 10 SDK er valgt.

## Test forståelsen din

Trenger du en separat serverprosess for .NET-klienten? Nei. Klienten
starter den kompilerte serveren automatisk.

## Sammendrag

Den tilhørende klienten starter denne kompilerte serveren som en underprosess.

## Hva skjer videre

Kjør den [grunnleggende .NET-klienten](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->