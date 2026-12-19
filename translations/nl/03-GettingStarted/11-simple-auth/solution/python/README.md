# Toegangstokens met beperkte OAuth-scope verifiëren

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Voer een lokale MCP-server uit die tokens met beperkte scope van een vertrouwde issuer accepteert.

## Wat je leert

De handtekening en claims van een token verifiëren en een specifieke scope vereisen.

## Vereisten

Gebruik CPython **3.13.17**, **mcp==2.3.0**, en **PyJWT==2.15.1**.
Je hebt een vertrouwde issuer nodig die een toegangstoken voor deze lokale resource kan uitgeven.
Zie voor terminologie over JWT, RS256 en JWKS het
[JWT-practicum](../../code/jwt-lab/python/README.md).

## Instellen en uitvoeren

Voer vanuit deze map het volgende uit:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Gebruik op macOS of Linux `source .venv/bin/activate` en
`[ -e .env ] || cp .env.example .env`. De kopieerstap behoudt een bestaand
`.env` bestand.
Stel `OAUTH_ISSUER`, `OAUTH_JWKS_URL`in, en `MCP_RESOURCE` in voor je vertrouwde
autorisatieserver en lokale endpoint. De resource moet
`http://127.0.0.1:8000/mcp` zijn voor deze startopdracht.
Verkrijg een toegangstoken met die resource/doelgroep en de exacte scope
`Admin.Write`; stel `MCP_ACCESS_TOKEN`. De verifier vereist `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, en een door spaties gescheiden `scope` tekenreeks.
Houd de issuerconfiguratie consistent met de exacte issuer-URL van het token.
Gebruik HTTPS voor de issuer en JWKS buiten lokale ontwikkeling.

```powershell
python server.py
```

Voer in een andere terminal met dezelfde omgeving uit `python client.py`.
Het resultaat bevat de huidige tijd met een `+00:00` UTC-offset.
Commit nooit `.env`. `util.py` verifieert tokens; het genereert niet langer
tokens of schrijft inloggegevens naar `.env`.

## Wat je leert en verifieert

De server valideert RS256-handtekeningen via de geconfigureerde JWKS-URL,
issuer, doelgroep, vervaldatum, identiteitsclaims en exacte overeenkomst van de scope.
De SDK `AuthSettings(validate_token_resource=True)` voegt resourcebinding toe.
De SDK biedt RFC 9728-metadata voor beveiligde resources en 401-uitdagingen;
RFC 8707 bindt uitgegeven tokens aan deze resource.
De server stuurt toegangstokens niet door naar een andere service.

De [basisfase](../../code/basic/python/README.md) gebruikt dezelfde verifier, maar
vereist `mcp:read`; deze fase demonstreert een ander autorisatiebeleid.
Het [JWT-practicum](../../code/jwt-lab/python/README.md) legt handtekeningen uit, niet
het uitgeven van OAuth-tokens. Geen van beide fasen vervangt een echte autorisatieserver.

Voer de [gedeelde Python-tests](../../../tests/python/README.md) uit vanuit de
hoofdmap van de repository. Ze testen een echte HTTP-listener en een uitsluitend voor tests gebruikte JWKS
issuer, ongeldige bearer-headers, ongeldige handtekeningen, fouten met de issuer,/doelgroep,/vervaldatum,
controles op exacte scopes, metadata, UTC-tijdstempels en Host-/Origin-controles.
Deze offline tests tonen geen integratie met een externe issuer of interactieve
aanmelding/aan; daarvoor is een afzonderlijk geconfigureerde autorisatieserver nodig.

Bronpatroon: [autorisatie van de officiële SDK](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Test je begrip

Geeft deze server tokens uit? Nee. De server valideert toegangstokens van een geconfigureerde
autorisatieserver.

## Problemen oplossen

Als de client geen verbinding kan maken, controleer dan of de server op poort 8000 actief is.
Controleer bij een 401- of 403-fout of de issuer, doelgroep en vervaldatum van het token overeenkomen met de instellingen. Deel de
`Admin.Write` scope niet als die niet overeenkomt met de instellingen. Deel het token of logs met
het token erin niet.

## Samenvatting

De server valideert tokens die door de issuer zijn uitgegeven en dwingt de vereiste scope af.

## Volgende stap

Ga verder naar [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->