# Een MCP-eindpunt beveiligen

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verbind een lokale MCP-client met een server die wordt beveiligd met een token van een uitgever.

## Wat je leert

Configureer tokenverificatie en maak onderscheid tussen authenticatie en het uitgeven van tokens.

## Vereisten

Gebruik CPython **3.13.17**, **mcp==2.3.0**, en **PyJWT==2.15.1**.
Je hebt een vertrouwde uitgever nodig die een toegangstoken voor deze lokale resource kan uitgeven.
Zie voor terminologie rond JWT, RS256 en JWKS het [JWT-lab](../../jwt-lab/python/README.md).

## Instellen en uitvoeren

Voer vanuit deze map het volgende uit:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Gebruik op macOS of Linux `source .venv/bin/activate` en
`[ -e .env ] || cp .env.example .env`. Bij het kopiëren blijft een bestaand
`.env` bestand behouden.
Stel `OAUTH_ISSUER` en `OAUTH_JWKS_URL` in op die van je vertrouwde uitgever en de openbare
sleutelset-URL, en stel
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Verkrijg bij die uitgever een RS256-toegangstoken met audience/resource gelijk
aan `MCP_RESOURCE` en de exacte scope `mcp:read`. Plaats deze in `MCP_ACCESS_TOKEN`.
Gebruik HTTPS voor de uitgever en JWKS buiten lokale ontwikkeling.

```powershell
python server.py
```

Voer `python client.py` uit in een tweede terminal met dezelfde omgeving.
De client ontdekt de moderne server en roept `get_time`aan, die een
tijdstempel met UTC-tijdzone retourneert. Commit nooit `.env` en gebruik geen API-sleutel van een provider als
MCP-toegangstoken.

## Wat je leert

De officiële SDK's `TokenVerifier` en `AuthSettings` dwingen authenticatie af,
exacte scopes en resourcebinding. Deze fase gebruikt de gedeelde
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), die RS256
handtekeningen controleert aan de hand van JWKS, uitgever, audience, vereiste identiteitsclaims en
vervaldatum. De oplossingsfase vereist `Admin.Write` in plaats van `mcp:read`.
Er blijft geen vast token of aangepaste middleware voor het parsen van headers over.

De SDK publiceert `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Niet-geauthenticeerde aanroepen krijgen 401 met `WWW-Authenticate` en een metadata-
verwijzing. Geldige tokens zonder de vereiste scope krijgen 403.
Een token aanvragen voor de exacte resource volgt RFC 8707.
Dit voorbeeld gebruikt een bestaand token; het laat geen interactieve
aanmelding, toestemming of PKCE zien.

Voer de [gedeelde Python-tests](../../../../tests/python/README.md) uit vanuit de
hoofdmap van de repository. Ze gebruiken een lokale, uitsluitend voor tests bedoelde JWKS-uitgever met echte RSA-
handtekeningen, geen verificatie die controles omzeilt. Voor integratie met een externe uitgever zijn
referenties en een vertrouwde uitgever nodig.

Bronpatroon: [autorisatie van de officiële SDK](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Controleer je begrip

Geeft dit voorbeeld toegangstokens uit? Nee. Het valideert tokens van een vertrouwde
uitgever.

## Probleemoplossing

Als de client geen verbinding kan maken, controleer dan of de server op poort 8000 draait.
Controleer bij een 401- of 403-fout of de uitgever, audience, vervaldatum en `mcp:read`
scope van het token overeenkomen met de instellingen. Deel het token of logs waarin het staat niet.

## Samenvatting

De server valideert een token van een uitgever voordat het verzoek wordt verwerkt.

## Volgende stap

Ga verder met de [oplossing voor authenticatie](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->