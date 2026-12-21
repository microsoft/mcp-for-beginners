# .NET-kalkulatorklient

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med den offisielle C# SDK 2.4.1.

Kjør en klient som starter en lokal .NET-kalkulatorserver.

## Dette lærer du

Finn serveren og kall addisjonsverktøyet over stdio.

## Forutsetninger

Bruk [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Bruk en full klone av repositoriet, og kjør kommandoene fra denne katalogen.
Se gjennom [den første klientleksjonen](../../README.md).

Klienten låser `McpClientOptions.ProtocolVersion` til `2026-07-28`, noe som hindrer reservebruk av en eldre håndtrykkprotokoll. SDK-et finner serveren og sender metadata om versjon og funksjoner med hver forespørsel.

## -1- Bygg serveren

Klienten starter den kompilerte serveren fra søsterprosjektet
[server](../server/README.md) , så bygg det først:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Installer avhengighetene

```bash
dotnet restore
```

## -3- Kjør eksempelet

```bash
dotnet run
```

Klienten viser `add` verktøyet og rapporterer `Result: Sum 4`. Serverlogg
meldinger kan også vises på stderr.

## Automatisert test

Fra en full klone av repositoriet følger du [instruksjonene for .NET-tester](../../../tests/dotnet/README.md). Testpakken kjører denne klienten og kontrollerer `Result: Sum 4` i tillegg til serverens protokollsvar.

## Feilsøking

Hvis klienten ikke kan starte serveren, bygger du søsterprosjektet `server` slik det er
vist ovenfor, og kontrollerer SDK-versjonen. Kjør deretter klienten fra denne katalogen.

## Sjekk hva du har lært

Hvorfor bygge serveren først? Denne klienten starter den kompilerte serverassemblyen.

## Oppsummering

Klienten starter serveren, finner verktøyet og kaller det.

## Hva nå?

Fortsett med [leksjonen om LLM-klienten](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->