# Staatloze kern met .NET

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Leer over echte discovery, metadata per aanvraag, expliciete handles en replicaoverschrijdende
autorisatie. Lees de [les en de waarschuwing dat identiteit alleen lokaal geldt](../../README.md)
voordat je de HTTP-modus gebruikt.

## Vereisten en installatie

Gebruik .NET SDK 10.0.404 en Python 3.13.17 voor de test runner uit de standaardbibliotheek.
In deze map:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` en `ModelContextProtocol.AspNetCore` zijn vastgezet op
2.4.1, gericht op `net10.0`. De minimaal ondersteunde SDK-versie is 2.0.0; dit voorbeeld gebruikt
de nieuwere doelversie van de repository. Bij compilatie worden waarschuwingen als fouten behandeld.

## Uitvoeren

```powershell
dotnet run --no-build -- --client
```

Verwacht `Discovered 2026-07-28`, beide toolnamen en een resultaat met `guide`.
De client legt de revisie vast en voert echte discovery uit zonder terug te vallen op verouderde ondersteuning.

Voor HTTP houd je deze server actief:

```powershell
dotnet run --no-build -- --http
```

Voer dit uit in een andere terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Verwacht een JSON-resultaat met `guide`. Tests controleren of het aanmaken en
voortzetten verschillende replica's gebruiken. Stop de server met Ctrl+C.

## Verifiëren

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Verwacht vijf geslaagde tests en twee vermelde tools. De tests starten en stoppen hun
eigen servers. De herkomst van de API en de beperkingen van het bewijsmateriaal staan in de [les](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->