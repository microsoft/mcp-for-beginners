# Implementatiestrategieën

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik CPython **3.13.17**, **mcp 2.3.0**, en optionele Inspector **2.18.0**.
Deze fase verpakt de [gedeelde lokale app](../solution/README.md), en
definieert een afzonderlijke acceptatieoefening voor implementatie op afstand.
Reken op 45–90 minuten, exclusief installatie en inrichting. Lees
[testen](../08-Testing/README.md) eerst. Voor het bouwen van de optionele image is
Docker nodig; voor echte databasetoegang is lab 04 nodig. Implementatie op afstand is een ontwerp-
oefening waarvoor aanvullende implementatie en goedgekeurde Azure-resources nodig zijn.

## Leerdoelen

- Verpak de server met een containerbuild met meerdere fasen.
- Plan de implementatie op Azure Container Apps met beveiligde netwerken.
- Configureer de beschikbaarheid en het herstel van PostgreSQL.
- Ontwerp implementatiepipelines en promotiepoorten.
- Schaal op basis van gemeten resourcelimieten.
- Bewaak implementaties en oefen met terugdraaien.

## De stdio-app verpakken

Lees [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) en
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). De build gebruikt CPython 3.13.17,
installeert vastgepinde directe afhankelijkheden in een virtuele omgeving in de buildfase,
en kopieert alleen de runtimebroncode naar een uiteindelijke image die niet als root draait. De image bevat geen `.env`,
testbestanden, caches en de lokale virtuele omgeving.

Voer `solution`uit op een machine waarop je Docker hebt geïnstalleerd:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

Het tweede commando is een stdio-proces dat wacht op een MCP-client. Het
publiceert geen poort en maakt geen HTTP-service aan. Laat een compatibele host het starten
`docker run --rm --interactive` met doorgifte van omgevingsvariabelen, of voer er verzoeken aan
via een testclient. Gebruik geen pseudo-TTY; die kan de stdio-framing beschadigen.

De databasere route moet bereikbaar zijn **vanuit de container**; container
`localhost` is niet de PostgreSQL-listener van de host. Gebruik een goedgekeurde privéverbinding
en een juiste TLS-configuratie. Stel een gedeelde database niet bloot op
alle interfaces alleen om het voorbeeld verbinding te laten maken.

De sales/schema/health-tools hebben geen providerreferenties nodig. Voor container
search zijn daarnaast goedgekeurde niet-interactieve Entra-referenties of een
beheerde identiteit op een geschikte host nodig. De Azure CLI-aanmelding op de host van een ontwikkelaar
is niet automatisch beschikbaar in de image. Neem nooit referenties op in image-lagen.

Bouw, voer uit en scan de container in je omgeving. Een syntactisch geldige
Dockerfile bewijst niet dat de basisimage, binaire wheels of het containernetwerk
op elk platform werken.

## Een implementatie op afstand met Container Apps ontwerpen

Azure Container Apps verwacht een listener/voor inkomend verkeer; een stdio-proces
is geen netwerkserver. Implementeer deze image niet achter publiek inkomend verkeer en
noem het geen werkend MCP-eindpunt. **Inkomend verkeer** is de route waarlangs netwerk-
verzoeken een service binnenkomen; een **listener** accepteert die verzoeken op een poort.

Implementeer en test voor de oefening met de uitbreiding voor implementatie op afstand eerst de
[HTTP-autorisatiegrens](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Gebruik de actuele stateless Streamable HTTP-app van de officiële SDK, met identiteitsgegevens die per verzoek zijn gescopeerd. Houd de autorisatiemetadata openbaar zoals vereist, beveilig toolroutes
en valideer Host
en Origin op de juiste laag. Gebruik geen/sessie-affiniteit, sessiecookie of tenant op instantieniveau om autoriteit over te dragen.
Gebruik goedgekeurde Azure-hulpmiddelen en een beoordeeld infrastructuursjabloon:

Gebruik goedgekeurde Azure-hulpmiddelen en een beoordeeld infrastructuursjabloon:

1. Selecteer het beoogde abonnement,/de resourcegroep, regio, het privénetwerk,
   register en budget. Beoordeel de voorgestelde wijzigingen voordat je resources aanmaakt.
1. Bouw/en scan een image voor de geauthenticeerde HTTP-uitbreiding; leg de onveranderlijke
   digest, afhankelijkheidsresolutie, broncodeversie en protocolbewijzen vast.
1. Richt PostgreSQL Flexible Server in met private connectiviteit en TLS,
   schakel een goedgekeurde versie van de pgvector-extensie in en scheid de identiteiten voor inrichting,
   gegevensinvoer en runtime met alleen-lezen toegang.
1. Configureer een beheerde identiteit voor toegang tot Azure OpenAI en geheimverwijzingen voor
   eventuele overige referenties. Sla verbindingsreeksen niet op in broncodebeheer.
1. Configureer de listener van Container Apps,/de doelpoort, het expliciete beleid voor inkomend verkeer,
   time-outs voor verzoeken, resourcelimieten en metadata van de autorisatieserver.
1. Implementeer in een afgeschermde stagingomgeving en voer protocol-, token-,
   Origin- en/Host-, tenantisolatie-, annulerings- en afhankelijkheidsstoringen-tests uit.
1. Promoveer pas nadat die controles zijn geslaagd; bewaar de vorige imageconfiguratie/en
   voor terugdraaien. Verwijder ongebruikte oefenresources volgens de goedgekeurde procedure.

Dit zijn taken onder begeleiding van een operator, geen uitgevoerde inrichtingscommando's of een
productieklaar infrastructuursjabloon. De standaardlabtests maken geen Azure-resource of factureerbare
implementatie aan.

## Schaalbaarheid en beschikbaarheid begrenzen

Bereken het totale mogelijke aantal verbindingen als **het aantal replica's maal het maximale aantal verbindingen in de pool,**,
met ruimte voor beheer, migraties en gegevensinvoer. Schaal op basis
van gemeten gelijktijdig werk, wachttijd in de pool, latentie en providercapaciteit, niet alleen op basis van het CPU-
aantal. Voorkom retry-stormen na throttling door de provider of een databasefailover.

Schakel de door de organisatie vereiste hoge beschikbaarheid van PostgreSQL in (HA),
herstel naar een bepaald tijdstip,
onderhoudsvenster en back-upretentie. Test herstel en failover voor
de daadwerkelijke servicelaag; HA-beschikbaarheid garandeert niet dat de applicatie
correct werkt. Zelfs transacties van de applicatie die alleen lezen, vereisen veilig retry- en
annuleringsbeleid.

## Een implementatiepipeline definiëren

Gebruik CI om de app te installeren,/te testen, SQL-/configuratie te parseren, de
image te bouwen en te scannen, en een onveranderlijk artefact te publiceren. Houd de implementatie in een afgeschermde fase
met expliciete goedkeuring per omgeving, een beperkt gescopeerde identiteit en criteria voor terugdraaien.
Geef geen beveiligde geheimen door aan taken die niet-vertrouwde code uitvoeren.

Bewaak na de implementatie het foutpercentage van tools, de p95-latentie, wachttijd in de databasepool,
throttling door de provider en weigeringen wegens store-isolatie. Controleer de protocolversie
opnieuw bij de daadwerkelijke ingang; een lokale SDK-test bewijst niet dat de gateway zich correct gedraagt.

## Oefening

Stel een acceptatieverslag op voor een stagingimplementatie: broncodeversie, image-
digest, service-instellingen, issuer voor authenticatie,/audience,/scopes, databasrol en replica-
en verbindingslimieten, uitgevoerde negatieve tests, herstelbewijzen en de verantwoordelijke voor terugdraaien. Beschrijf de implementatie niet als productieklaar totdat de vereiste
controles zijn uitgevoerd.
Controleer je begrip: de meegeleverde image communiceert via stdio en heeft geen HTTP-

listener. Alleen een openbare ingang kan er geen geauthenticeerde MCP-server van maken.
Keuzevak: voer dezelfde aanroep uit op twee echte replica's

## Keuzevak: voer dezelfde aanroep uit op twee echte replica's

[Voer dezelfde aanroep uit op twee echte replica's](two-replicas/README.md) (45–60 min)
start twee afzonderlijke serverprocessen achter een round-robin-proxy met één
gedeelde store. Je herstart halverwege een replica, probeert veilig opnieuw met een
bewerkingssleutel, volgt één W3C-trace over beide replica's en zet gemeten
aantallen om in kosteninputs. Het Azure Container Apps-sjabloon is optioneel en
heeft een budgetlimiet; de beoordeelde controles worden lokaal uitgevoerd.

## Wat je hebt geleerd

Verpakken, netwerkverkeer afhandelen, authenticatie en cloudbeheer zijn verschillende
taken. [Vorige: VS Code-integratie](../09-VS-Code/README.md) |
[Volgende: monitoring](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->