# .NET-beregnerklient

Denne lektion er rettet mod [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med den officielle C# SDK 2.4.1.

Kør en klient, der starter en lokal .NET-beregnerserver.

## Det lærer du

Find serveren, og kald dens additionsværktøj via stdio.

## Forudsætninger

Brug [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Brug en fuld klon af repositoriet, og kør kommandoerne fra denne mappe.
Læs [den første klientlektion](../../README.md).

Klienten fastlåser `McpClientOptions.ProtocolVersion` til `2026-07-28`, hvilket forhindrer fallback til et ældre handshake. SDK'et finder serveren og sender versions- og kapabilitetsmetadata med hver anmodning.

## -1- Byg serveren

Klienten starter den kompilerede server fra den tilstødende
[server](../server/README.md) projektmappe, så byg den først:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Installer afhængighederne

```bash
dotnet restore
```

## -3- Kør eksemplet

```bash
dotnet run
```

Klienten viser `add` værktøjet og rapporterer `Result: Sum 4`. Serverlog
meddelelser kan også blive vist på stderr.

## Automatiseret test

Følg [instruktionerne til .NET-test](../../../tests/dotnet/README.md). Testpakken kører denne klient og kontrollerer `Result: Sum 4` ud over serverens protokolsvar.

## Fejlfinding

Hvis klienten ikke kan starte serveren, skal du bygge den tilstødende `server` projektmappe som
vist ovenfor og kontrollere SDK-versionen. Kør derefter klienten fra denne mappe.

## Tjek din forståelse

Hvorfor skal serveren bygges først? Denne klient starter den kompilerede serverassembly.

## Opsummering

Klienten starter serveren, finder dens værktøj og kalder det.

## Hvad nu?

Fortsæt med [lektionen om LLM-klienten](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->