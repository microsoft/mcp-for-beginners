# Calculatorserver voor de .NET-client

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) met de officiële C# SDK 2.4.1.

Bouw de calculatorserver die door de .NET-client wordt gebruikt.

## Wat je leert

Start een stdio-server en verbind deze met de bijbehorende client.

## Vereisten

Gebruik de [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) en een volledige kloon van de repository.
Bekijk de [eerste les over de client](../../README.md).

## Bouwen en uitvoeren

Voer vanuit deze map het volgende uit:

```shell
dotnet build
dotnet run --no-build
```

De server wacht op stdio-verzoeken en schrijft logs naar stderr. De SDK handelt detectie, protocolmetadata per verzoek en resultaat-enveloppen af. De `add` tool accepteert gehele getallen als argumenten `a` en `b`; `a=2, b=4` retourneert `Sum 6`.

De [basisclient](../dotnet/README.md) start de gebouwde server automatisch. Laat hiervoor geen apart serverproces actief.

## Testen

Volg vanuit de hoofdmap van de repository de [.NET-testinstructies](../../../tests/dotnet/README.md). De testsuite gebruikt een strikte `2026-07-28` client om de server te ontdekken, de tools weer te geven en aan te roepen `add`, en fouten voor niet-ondersteunde versies te verifiëren zonder initialisatiehandshake.

## Probleemoplossing

Als de client de server niet kan starten, voer dan `dotnet build` in deze map
uit en controleer of de .NET 10 SDK is geselecteerd.

## Controleer je begrip

Heb je een apart serverproces nodig voor de .NET-client? Nee. De client
start de gecompileerde server automatisch.

## Samenvatting

De bijbehorende client start deze gecompileerde server als subprocess.

## Wat nu

Voer de [basisclient voor .NET](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->