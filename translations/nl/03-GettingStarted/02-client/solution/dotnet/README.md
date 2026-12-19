# .NET-calculatorclient

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) met de officiële C# SDK 2.4.1.

Voer een client uit die een lokale .NET-calculatorserver start.

## Wat je leert

Ontdek de server en roep de opteltool aan via stdio.

## Vereisten

Gebruik de [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Gebruik een volledige kloon van de repository en voer de opdrachten vanuit deze map uit.
Bekijk de [eerste clientles](../../README.md).

De client legt `McpClientOptions.ProtocolVersion` vast op `2026-07-28`, zodat er niet wordt teruggevallen op een verouderde handshake. De SDK ontdekt de server en verzendt bij elk verzoek versie- en capabilitymetadata.

## -1- De server bouwen

De client start de gecompileerde server vanuit het naastgelegen
[server](../server/README.md) project, dus bouw het eerst:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- De afhankelijkheden installeren

```bash
dotnet restore
```

## -3- Het voorbeeld uitvoeren

```bash
dotnet run
```

De client geeft de `add` tool weer en meldt `Result: Sum 4`. Serverlog
berichten kunnen ook op stderr verschijnen.

## Geautomatiseerde test

Volg vanuit een volledige kloon van de repository [de .NET-testinstructies](../../../tests/dotnet/README.md). De testsuite voert deze client uit en controleert `Result: Sum 4` naast de protocolreacties van de server.

## Probleemoplossing

Als de client de server niet kan starten, bouw dan het naastgelegen `server` project zoals
hierboven beschreven en controleer de SDK-versie. Voer de client vervolgens vanuit deze map uit.

## Controleer je begrip

Waarom moet je de server eerst bouwen? Deze client start de gecompileerde serverassembly.

## Samenvatting

De client start de server, ontdekt de tool en roept deze aan.

## Wat nu

Ga verder met de les over de [LLM-client](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->