# Invoer met meerdere heen-en-terugrondes met .NET

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Leer `InputRequiredException`, tijdgebonden beschermde status en een SDK
voor een elicitation-handler die om een echte beslissing van de gebruiker vraagt. Lees de
[grenzen voor identiteit en replay](../../README.md#protect-continuation-state).

## Vereisten en installatie

Gebruik .NET SDK 10.0.404 en Python 3.13.17 voor de test-runner uit de standaardbibliotheek.
In deze map:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` en `ModelContextProtocol.AspNetCore` zijn vastgezet op
2.4.1, met als doel `net10.0`. De minimale ondersteunde SDK-versie is 2.0.0; dit voorbeeld gebruikt
het nieuwere repositorydoel. Bij compilatie worden waarschuwingen als fouten behandeld.

## Uitvoeren

```powershell
dotnet run --no-build -- --client
```

Verwacht `input_required: original request has ended`. Typ `brief` wanneer
hierom wordt gevraagd en verwacht vervolgens `complete: brief note about MCP`Herhaal met `decline`
of `cancel`; verwacht geen melding. De SDK geeft de status weer en probeert het opnieuw, maar pas nadat de
handler de beslissing van de gebruiker heeft teruggegeven.

Laat voor HTTP deze server actief:

```powershell
dotnet run --no-build -- --http
```

In een andere terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

De interactie is hetzelfde. Stop de server met Ctrl+C.

## Controleren

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Verwacht vijf geslaagde tests en de `preview_note` tool. Tests starten en stoppen
hun eigen servers. Inspector controleert de detectie; de SDK-clienttests doorlopen
de volledige heen-en-teruginteractie. Zie [API-bronnen en bewijs](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->