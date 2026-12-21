# Lokale JWT-autorisatie

Deze les volgt de [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Voer een lokale server uit die een ondertekend onderwijstoken en de bijbehorende scope controleert.

## Wat je leert

Genereer een token, roep een beveiligde tool aan en onderzoek een afgewezen scope.

## Vereisten

Gebruik Node.js 26.14.0 LTS. Deze lokale HS256-oefening leert tokenvalidatie en
scopecontroles, geen productie-OAuth. Stel deze niet openbaar beschikbaar en hergebruik de
onderwijstokens niet.
Bekijk eerst de [authenticatieles](../../README.md) eerst.

## Instellen en uitvoeren

Installeer vanuit deze map de afhankelijkheden en bouw:

```sh
npm ci
npm run build
```

Genereer een ondertekeningsgeheim in PowerShell en vervolgens een token met korte geldigheidsduur:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

De generator slaat het token op in het genegeerde `.env.token` bestand zonder het
af te drukken of te wijzigen `.env`. Als je nog een token genereert, wordt `.env.token`.
Deel het token niet en commit het bestand niet. Beperk de toegang tot het bestand met behulp van
de machtigingen van je besturingssysteem. Het token verloopt na één uur.
Op POSIX-systemen stelt de generator vóór het schrijven alleen-eigenaar-machtigingen in,
ook bij het vervangen van een bestaand bestand. Configureer op Windows zelf de ACL van het bestand;
POSIX-modusbits bieden geen bescherming via Windows-ACL's.
Voer in een tweede terminal in deze map `npm run client`uit. De client leest
dit token en pint `2026-07-28`;
controleert de server HS256, de vervaldatum, de uitgever, de doelgroep, de gebruiker en de `User.Read` scope
bij elk verzoek. Stel dezelfde `JWT_SECRET` in wanneer je de server opnieuw start.

De server bindt aan `127.0.0.1:8000/mcp`, wijst niet-vertrouwde Host/Origin-waarden af,
en houdt geen sessietransports bij. `process-files` ontvangt zijn bestands
lijst expliciet in plaats van verborgen status per sessie op te slaan. De client
meldt `Files processed: 3`: het voorbeeld telt de opgegeven namen; het
leest die bestanden niet. In `src/server.ts`wijzig je de vereiste scope van `User.Read`
naar `User.Write`, bouw je opnieuw en start je opnieuw om een `403`waar te nemen. Zet de oorspronkelijke
scope terug en bouw opnieuw wanneer je klaar bent.

## Concepten

Een JSON Web Token (JWT) bevat claims zoals de uitgever en de doelgroep.
HS256 ondertekent het token met een gedeeld geheim; een scope duidt een machtiging aan.
Deze lokale oefening is geen OAuth-autorisatieserver.

## Problemen oplossen

Als de client of het tokencontrolescript meldt `Run npm run generate first`,
voer je `npm run generate` uit vanuit deze map om `.env.token`te maken en probeer je het opnieuw.

Als de client `401`ontvangt, genereer je een nieuw token met hetzelfde `JWT_SECRET`
dat door de actieve server wordt gebruikt. Controleer of de server actief is als de verbinding
wordt geweigerd.

## De regressietests uitvoeren

Voer `npm test` uit vanuit deze map voor regressietests voor het genereren van tokens en tokenbestanden.
De gedeelde JavaScript-validatiesuite voert deze tests ook uit.
De POSIX-machtigingentest wordt op Windows overgeslagen en valideert geen Windows-ACL's.

## Test je begrip

Geeft alleen een geldige handtekening toegang? Nee. Deze server controleert ook
de claims van het token en de vereiste scope.

## Samenvatting

De server controleert de handtekening, claims en vereiste scope van een token.

## Volgende stap

Ga verder naar [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->