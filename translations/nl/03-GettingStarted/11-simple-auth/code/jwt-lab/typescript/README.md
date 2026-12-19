# Leer over ondertekende JWT-claims in TypeScript

Deze les is bedoeld voor [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Deze lokale oefening ondertekent en verifieert een JSON Web Token (JWT) met een vaste
geheime waarde voor onderwijsdoeleinden. Er wordt geen MCP-server gestart en geen OAuth geïmplementeerd. Gebruik
het geheim of de gegenereerde tokens niet voor echte authenticatie.

## Wat je leert

Een JWT ondertekenen en de claims bekijken die na verificatie worden teruggegeven.

## Vereisten

Gebruik Node.js 26.14.0 LTS en bestudeer eerst de
[les over authenticatie](../../../README.md) voordat je vanuit deze map
de vastgelegde afhankelijkheden installeert:

```sh
npm ci
```

## Code uitvoeren

```sh
npm run build
```

```sh
npm start
```

De uitvoer bevat een gegenereerd token en gedecodeerde claims. De uitgifte- en verval
tijden kunnen variëren. Als de verificatie mislukt, controleer dan de foutmelding die het programma afdrukt; deel geen
echte inloggegevens of tokens wanneer je om hulp vraagt.

## Concepten

Een JWT bevat claims, zoals een subject en een vervaldatum. De handtekening helpt wijzigingen in
die claims te detecteren; het ondertekenen van een token implementeert geen OAuth-aanmelding.

## Test je begrip

Moet je het vaste geheim uit dit practicum gebruiken voor echte authenticatie? Nee. Het is
alleen bedoeld voor onderwijs.

## Samenvatting

Het voorbeeld ondertekent en verifieert een token voor onderwijsdoeleinden met een gedeeld geheim.

## Wat nu?

Bekijk de [lokale JWT-autorisatieoplossing](../../../solution/typescript/README.md),
die een gegenereerd geheim gebruikt en de autorisatiescope controleert.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->