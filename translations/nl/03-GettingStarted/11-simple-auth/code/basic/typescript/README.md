# Lokale bearer-authenticatie

Deze les is gericht op [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Voer een lokale server uit die is beveiligd met een bearer-token.

## Wat je leert

Stuur een trainingstoken mee met een verzoek en bekijk hoe een ongeldig token wordt geweigerd.

## Vereisten

Gebruik Node.js 26.14.0 LTS. Dit is een lokaal trainingstoken, geen OAuth
autorisatieserver of productieontwerp voor authenticatie. Voor externe implementaties
zijn HTTPS en de autorisatieflow van de specificatie vereist.
Bekijk eerst de [les over authenticatie](../../../README.md) eerst.

## Instellen en uitvoeren

Installeer vanuit deze map de afhankelijkheden en bouw het voorbeeld:

```sh
npm ci
npm run build
```

Genereer in PowerShell een willekeurig trainingstoken en start de server:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Kopieer het weergegeven token privé; commit het niet en deel geen terminaluitvoer.
Stel in een tweede PowerShell-terminal in deze map
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` in en voer uit
`npm run client`.
De vastgezette client vindt de server en roept `get-current-time`.
De uitvoer vermeldt die tool en bevat de huidige UTC-tijd; de tijd varieert.
De server luistert alleen op `127.0.0.1:8000`, controleert Host en Origin en valideert
het bearer-token bij elk verzoek. Er wordt geen MCP-sessie aangemaakt.

Wijzig de omgevingswaarde van de client om te controleren of `401 Unauthorized`ontbrekende
referenties en referenties zonder het `Bearer` voorvoegsel ook worden geweigerd.

## Concepten

Een bearer-token geeft toegang aan iedereen die het presenteert. Houd het geheim.
Dit voorbeeld vergelijkt een lokaal token; het geeft geen OAuth-tokens uit en valideert ze ook niet.

## Probleemoplossing

Als de client geen verbinding kan maken, controleer dan of de server nog actief is, of beide
terminals hetzelfde token gebruiken en of poort 8000 niet bezet is door een ander proces.

## Test je begrip

Is het trainingstoken een productieimplementatie van OAuth? Nee. Dit voorbeeld
gebruikt een lokaal bearer-token en implementeert geen autorisatieserver.

## Samenvatting

De client stuurt bij elk verzoek aan de server een lokaal trainingstoken mee.

## Volgende stap

Ga verder met de [oplossing voor authenticatie](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->