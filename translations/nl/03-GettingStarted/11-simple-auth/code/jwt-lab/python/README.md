# JWT-claims ondertekenen

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Onderteken en verifieer een lokaal demonstratietoken zonder een MCP-server te starten.

## Wat je leert

Herken veelvoorkomende JWT-claims en leg uit wat een handtekening verifieert.

## Vereisten

Gebruik CPython **3.13.17** en **PyJWT[crypto]==2.15.1**.
De omliggende MCP-voorbeelden gebruiken **mcp==2.3.0**; dit voorbereidende practicum biedt geen
MCP-eindpunt.

## Instellen en uitvoeren

Voer vanuit deze map het volgende uit:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

Activeer op macOS of Linux met `source .venv/bin/activate`.
Het programma genereert een tijdelijke RSA-sleutel, ondertekent een RS256-JWT die vijf minuten geldig is
en verifieert de handtekening, uitgever, doelgroep en vervaltijd voordat het de claims afdrukt.
De sleutel en het token worden niet naar schijf geschreven.

De uitvoer is een Python-woordenboek met `iss` (uitgever), `aud` (beoogde
doelgroep), `sub` (onderwerp), `client_id`, `scope`, `iat` (uitgiftetijdstip), en
`exp` (vervaldatum). De tijden veranderen bij elke uitvoering.

## Wat je leert

JSON Web Tokens (JWT's) bevatten claims: uitspraken over bijvoorbeeld wie een token heeft uitgegeven en
voor wie het bedoeld is. RS256 is een handtekeningalgoritme dat een privésleutel gebruikt
om te ondertekenen en een publieke sleutel om te verifiëren. JWKS is een gepubliceerde set publieke sleutels die
een verifier kan gebruiken om handtekeningen te controleren.

Het ondertekenen van JWT's demonstreert integriteit, niet een OAuth-aanmelding of autorisatie
server. De gegenereerde sleutel van het voorbeeld is alleen bedoeld om mee te leren; gebruik dit practicum niet
om tokens aan te maken voor de beschermde server.
De [eenvoudige MCP-server](../../basic/python/README.md) vertrouwt in plaats daarvan op een
JWKS van een externe uitgever en vereist een resourcegebonden toegangstoken.

Voer de [gedeelde Python-tests](../../../../tests/python/README.md) uit vanuit de
repositoryhoofdmap voor het practicum en de foutscenario's van de echte HTTP-verifier.
Interactief aanmelden en PKCE zijn niet geïmplementeerd in dit practicum.

Naslag: [PyJWT-gebruik](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Problemen oplossen

Als Python `jwt` of `cryptography`niet kan importeren, activeer dan de virtuele omgeving
en voer `python -m pip install -r requirements.txt` opnieuw uit vanuit deze map.

## Test je begrip

Implementeert het ondertekenen van een JWT OAuth-aanmelding? Nee. Ondertekenen demonstreert integriteit;
voor aanmelden en autorisatie zijn aanvullende mechanismen nodig.

## Samenvatting

Een JWT-handtekening beschermt claims tegen onopgemerkte wijzigingen; ze
implementeert geen aanmelding.

## Volgende stap

Ga verder met de [eenvoudige MCP-server](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->