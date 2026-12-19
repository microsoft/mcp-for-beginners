# Omgeving instellen

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik CPython **3.13.17**, **mcp 2.3.0**, en optionele Inspector **2.18.0**.
De [configuratie van de oplossing](../solution/README.md) is de leidraad voor het uitvoeren van de oefeningen.
Trek 45–90 minuten uit voor het practicum, exclusief downloads en het inrichten van cloudresources.
Lees eerst [de beveiligingsinformatie](../02-Security/README.md) en zorg dat Python, Git en een
editor beschikbaar zijn. Een database en Azure zijn optioneel voor de offline oefening.

## Leerdoelen

- Installeer en configureer ontwikkeltools.
- Richt de Azure-resources in die nodig zijn voor optionele oefeningen met providers.
- Stel PostgreSQL en optionele containers in.
- Controleer de connectiviteit voordat je MCP gebruikt.
- Los configuratie- en afhankelijkheidsproblemen op.
- Begrijp de bestandsstructuur en ontwikkelworkflow.

## Offline aan de slag

Installeer de ondersteunde CPython-release via
[Python-downloads](https://www.python.org/downloads/release/python-31317/).
Gebruik Git en een editor. Voer vanuit de hoofdmap van de repository in PowerShell het volgende uit:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Controleer of de interpreter `3.13.17`. De offline testsuite gebruikt uitsluitend voor tests bedoelde
externe afhankelijkheden met de daadwerkelijke MCP-SDK. Er zijn geen database-/cloudreferenties nodig. Zonder
wordt een live RLS-test expliciet overgeslagen; dat betekent niet dat
`TEST_DATABASE_URL`RLS is geslaagd.

Gebruik op macOS/en Linux dezelfde opdrachten, met `.venv/bin/python` in plaats van het
Windows-pad naar het uitvoerbare bestand en de syntaxis voor omgevingsvariabelen van je shell./Schakel certificaatverificatie niet uit om een pakketdownload te repareren.
Schakel certificaatverificatie niet uit om een pakketdownload te repareren.

## Een echte database configureren

Gebruik een **afzonderlijke, wegwerpbare** PostgreSQL-database waarop pgvector is geïnstalleerd.
De beschikbaarheid van PostgreSQL- en pgvector-versies verschilt per provider en
installatie. Gebruik het
[databasepracticum](../04-Database/README.md) om het schema aan te maken en te vullen, en
maak een beperkte login aan. Transport Layer Security (TLS) beveiligt het netwerkverkeer
tussen de app en een databaseservice.

Kopieer `.env.example` naar `.env` als referentie voor je eigen configuratie. Python
laadt dit bestand niet automatisch. Geef waarden op via de shell of het
omgevingsvariabelen-/mechanisme voor geheimen van je host. `.env` wordt door Git genegeerd en uitgesloten van
de containerbuildcontext. Een omgevingsvariabele is een benoemde waarde die aan
een proces wordt doorgegeven; een data source name (DSN) is een verbindingsreeks die de
database en login identificeert.

Stel `DATABASE_URL` in op de DSN van de beperkte runtime-login en stel
`ALLOWED_STORES=seattle` in via een vertrouwde procesconfiguratie. Zet wachtwoorden niet
in de opdrachtgeschiedenis of in een bijgehouden bestand. Gebruik in VS Code de configuratie op basis van prompts in
het [practicum 09](../09-VS-Code/README.md).

## Voeg Microsoft Foundry alleen toe wanneer dat nodig is

Voor de verkoop-,/schema- en/statushulpmiddelen is geen embeddingimplementatie nodig. Zoeken en
gegevens opnemen wel. Gebruik het goedgekeurde inrichtingsproces van je organisatie:

1. Selecteer het beoogde Azure-abonnement, de regio, de resourcegroep en het budget.
1. Richt een Azure OpenAI-resource in Microsoft Foundry in en implementeer een
   embeddingmodel dat de voor het voorbeeld vereiste 1536 dimensies ondersteunt.
1. Verleen de runtime-identiteit voor/gegevensopname zo min mogelijk rechten, bijvoorbeeld
   `Cognitive Services OpenAI User`, met een bereik beperkt tot die resource.
1. Stel `AZURE_OPENAI_ENDPOINT` in op het resource-eindpunt en
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` op **de naam van je implementatie**.
1. Meld je lokaal aan met je goedgekeurde Azure CLI-identiteit, of gebruik een beheerde
   identiteit in een goedgekeurde Azure-omgeving.

Het resource-eindpunt is geen Foundry-project-URL. Raad niet naar de naam,
beschikbaarheid, tokenlimieten of kosten van een modelimplementatie op basis van een voorbeeld.
Volg [de actuele handleiding voor embeddings](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Het inrichten van cloudresources en betaalde aanroepen zijn optionele oefeningen en maken geen deel uit van
de standaardtestopdracht.

## Optionele containerworkflow

Gebruik [het meegeleverde Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) als lokale oefening met stdio-
verpakking. Lees de [beperkingen voor implementatie](../10-Deployment/README.md)
voordat je dit uitvoert. Docker installeren, virtualisatie inschakelen of
cloudinfrastructuur implementeren is niet nodig voor de offline route.

## Los problemen laag voor laag op

| Symptoom | Controleer |
| --- | --- |
| SDK-importfout | Controleer welke interpreter is geselecteerd en of `mcp==2.3.0` in die omgeving aanwezig is. |
| Omgevingsvariabele ontbreekt | Geef vertrouwde `DATABASE_URL` en `ALLOWED_STORES`op; voeg geen ruime standaardwaarden toe. |
| Databasetoegang mislukt | Controleer wachtwoord, TLS, netwerkroute, roltoewijzing, schema en pgvector-installatie afzonderlijk. |
| Leeg rapport | Controleer de synthetische seedgegevens, datums en geautoriseerde winkel. Schakel RLS niet uit. |
| Provider-401/403 | Controleer de afzonderlijke providertoken-audience en de resourcegebonden rol van de identiteit. |
| Provider-404 | Controleer het resource-eindpunt en de daadwerkelijke implementatienaam. |
| Fout met vectordimensie | Zorg dat schema, gegevensopname, queryvectoren en implementatieconfiguratie overeenkomen. Neem gegevens opnieuw op na een modelwijziging. |
| Host gebruikt een oud protocol | Werk de host bij of gebruik de officiële client; zet dit voorbeeld niet terug op een handshake. |

## Oefening

Voer de offline route uit in een nieuwe virtuele omgeving. Noteer de interpreter,
SDK-versie, uitkomst van de opdracht en expliciete overslagen. Bepaal daarna of je
externe services wilt inrichten; houd die resultaten gescheiden van offline bewijs.

Controleer je resultaat: pytest moet zonder fouten worden voltooid. Zonder
`TEST_DATABASE_URL`wordt de live databasetest overgeslagen; die overslag bewijst niet
dat PostgreSQL-isolatie werkt.

## Wat je hebt geleerd

Een nuttige configuratie begint met een reproduceerbare lokale controle, niet met een cloudimplementatie.
[Vorige: beveiliging](../02-Security/README.md) |
[Volgende: databaseontwerp](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->