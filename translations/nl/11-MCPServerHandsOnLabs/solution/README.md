# Retaildatabase- en retrievaloplossing

Deze les is bedoeld voor [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik **CPython 3.13.17**, **mcp 2.3.0**, en optioneel **Inspector 2.18.0**.
Dit is de gedeelde uitvoerbare app voor
[alle 13 labs van module 11](../README.md). Begin met de
[introductie](../00-Introduction/README.md), en gebruik daarna deze handleiding voor de configuratie.
De labs duren elk 45–90 minuten, exclusief installatie, downloads en inrichting.

## Wat je gaat bouwen

De app biedt alleen-lezen tools voor status, schema, verkoopsamenvattingen, semantisch/hybride zoeken,
en aanbevelingen. De server gebruikt de officiële `MCPServer` router.
Clients voeren expliciet een ontdekking uit met `mode="2026-07-28"`. Als er geen winkel is geselecteerd,
wordt een verzoek met meerdere retourrondes gebruikt (MRTR): de server vraagt om invoer en de client
doet de aanvraag opnieuw met het antwoord. Tests controleren voltooide resultaten en resultaten waarvoor invoer nodig is
op de daadwerkelijke stdio-verbinding.

In productie wordt PostgreSQL/pgvector en Azure OpenAI in Microsoft Foundry gebruikt.
Tests vervangen alleen deze externe grenzen via injectie in de constructor.
Er is geen schakelaar voor mocks in productie, geen nepterugval voor vectoren, geen willekeurige SQL-tool
of niet-geverifieerde HTTP-listener.

## Uitvoeren zonder externe services

Voer dit uit vanuit de hoofdmap van de repository in PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Controleer of Python `3.13.17`. Gebruik op macOS/en Linux
`.venv/bin/python` en de bijbehorende shellsyntaxis.

De testvereisten omvatten ook de runtimevereisten. Alle directe runtimeversies
zijn vastgezet in [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). De testvereisten
installeren ook een PostgreSQL-parser om de SQL-syntaxis te controleren. Je hebt geen cloudlogin,
database, Docker-daemon, betaalde service of desktophost nodig.

Een ontbrekende `TEST_DATABASE_URL` zorgt voor één expliciete overslaan van de test voor de live database. Een
succesvolle offline uitvoering bevat geen mislukte tests; de overgeslagen test controleert RLS niet.
De offline fakes zijn uitsluitend testcode in `tests/fakes.py` en
`tests/stdio_server.py`; start deze niet als je productieserver.

## De echte app configureren

Bekijk [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Kopieer dit bestand indien gewenst lokaal, maar houd er rekening mee dat
Python `.env` niet automatisch laadt. Geef de waarden op via je shell
of host. Commit nooit ingevulde verbindingsreeksen of tokens.

| Instelling | Betekenis |
| --- | --- |
| `DATABASE_URL` | Beperkte, met een wachtwoord beveiligde asynchrone asyncpg-DSN voor PostgreSQL; geen/superuserlogin voor inrichting |
| `ALLOWED_STORES` | Door de vertrouwde lokale operator geselecteerde, door komma's gescheiden winkel-ID's, bijvoorbeeld `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Optioneel totdat het zoeken/wordt opgenomen: HTTPS-resource-eindpunt zonder projectpad |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | De naam van je daadwerkelijke compatibele embeddingimplementatie |
| `EMBEDDING_DIMENSIONS` | `1536`, passend bij het schema en de adapter |
| `INGEST_DATABASE_URL` | DSN voor alleen operators voor het opnemen van gegevens; nooit doorgegeven aan een MCP-host |
| `TEST_DATABASE_URL` | Opt-in, vooraf gevulde wegwerpdatabase met de beperkte runtime-login |

Dit is een **vertrouwensgrens voor lokale stdio**. Accepteer `ALLOWED_STORES` niet van
aanroepers van tools, clientmetadata of niet-geverifieerde HTTP-headers. Voltooi voor/gebruik op afstand door meerdere gebruikers
eerst [het aanvullende autorisatieontwerp](../02-Security/README.md)
voordat je een listener beschikbaar stelt.

## PostgreSQL inrichten

Gebruik een nieuwe, speciale wegwerpdatabase met pgvector beschikbaar en een geschikte
wachtwoord/TLS-/netwerkconfiguratie. Pas als inrichtingsoperator
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) eenmalig toe en voer daarna [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Volg [het database-lab](../04-Database/README.md) voor de stappen voor het instellen van de rol en het/wachtwoord.

Het schema maakt een rol met alleen SELECT-rechten aan `mcp_reader` en dwingt RLS af voor alle tenanttabellen. Geef de app een afzonderlijke login die geen eigenaar is en deze rol erft. Geef deze login nooit
superuserrechten,
schrijfrechten of de mogelijkheid om willekeurige schema's aan te maken. `BYPASSRLS`Bij het opstarten worden rollen waarmee dit duidelijk kan worden omzeild geweigerd; de databaserechten en het
eigenaarschap moeten nog steeds/door een operator worden gecontroleerd en live worden geverifieerd.
De seedgegevens zijn synthetisch en hebben bekende totalen: de omzet van regenjassen in Seattle is

voor twee stuks; de omzet van tuinhandschoenen in Redmond is
`"160.00"` voor drie. `"36.00"` Het seedscript verzint geen embeddings.
Uitvoeren met echte afhankelijkheden

## Voer het volgende uit als

en `DATABASE_URL` zijn opgegeven: `ALLOWED_STORES=seattle` Voer de volledige runtime-DSN in bij de gemaskeerde prompt, bijvoorbeeld

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

met je daadwerkelijke
`postgresql://zava_app:<password>@<host>:5432/zava_lab` wachtwoord en host. Codeer gereserveerde tekens in het wachtwoord percent-gecodeerd
zoals vereist door PostgreSQL-verbindings-URI's. Plak inloggegevens niet in een bijgehouden
bestand of issue.
De resulterende omgevingsvariabele is leesbaar voor dit proces en zijn
onderliggende processen; gebruik een vertrouwde terminal en wis de variabele wanneer je klaar bent met
De client gebruikt Python uit deze omgeving om te starten
`Remove-Item Env:DATABASE_URL`.

, voert expliciet `server.py`een discovery uit en vraagt het verkoopsrapport voor Seattle op. De hostopdracht voor de
server zelf is
met deze virtuele omgeving. `python server.py` De server wacht op MCP-stdio-invoer; dit is geen browser-URL.
Alleen voor zoeken en het opnemen van gegevens is Foundry-configuratie nodig. Gebruik

het zoeklab
[om de afzonderlijke provider](../07-Semantic-Search/README.md) toegang te geven, echte vectoren te genereren met
, en de resultaten voor `python ingest.py`semantisch
hybride/en aanbevelingen te vergelijken. Bij een modelwijziging moeten gegevens opnieuw worden opgenomen met/compatibele vectoren; meng geen verschillende vectorruimten.
Echte PostgreSQL-isolatie verifiëren

## Stel

in op de beperkte runtime-login voor de reeds gevulde `TEST_DATABASE_URL` speciale database. Voer het vervolgens uit vanuit
Stel eerst `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

in met de hierboven beschreven gemaskeerde prompt. De live test vereist `DATABASE_URL` toegang tot beide gevulde winkels; gebruik dus de beperkte databaselogin
uit lab 04, niet een inrichtingslogin. Wis beide omgevingsvariabelen wanneer
je klaar bent met de live oefeningen.
De test richt niets in,

verwijdert geen databases, maakt geen rollen aan en implementeert niets./De test controleert echte RLS-weigering zonder context, beide winkels op een hergebruikte verbinding,
gelijktijdige bewerkingen, opruiming na rollback en geweigerde schrijfbewerkingen. Zonder de DSN
slaat pytest deze controles over; mocks bewijzen geen echt RLS-gedrag.
Wat je hebt geleerd

## Eén samenhangende app kan protocolroutering, veilige databasetoegang, retrieval

en operationele grenzen laten zien zonder onvolledige codefragmenten te dupliceren.
Ga terug naar de
leskaart [of begin met de](../README.md) introductie
[.](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->