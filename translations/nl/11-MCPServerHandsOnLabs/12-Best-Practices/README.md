# Best practices en optimalisatie

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik CPython **3.13.17**, **mcp 2.3.0**, en optionele Inspector **2.18.0**.
Rond de [gedeelde oplossing](../solution/README.md) af vóór de afsluitende opdracht.
Trek 45–90 minuten uit, exclusief installatie en inrichting. Bekijk eerst de voorgaande
labs. Voor de live taken voor gegevensopvraging, databases, packaging en cloud zijn
de bijbehorende optionele afhankelijkheden vereist.

## Leerdoelen

- Pas optimalisaties toe op basis van gemeten prestaties.
- Versterk de beveiligingsgrenzen van applicaties, identiteiten, netwerken en databases.
- Ontwerp schaalbare implementatiepatronen.
- Stel procedures vast voor monitoring, onderhoud en herstel.
- Beheers de kosten zonder fouten te verbergen.
- Draag reproduceerbare verbeteringen bij aan de MCP-community.

## Optimaliseer op basis van bewijs

Houd de grenzen van benoemde query's en tenants intact tijdens het afstellen. Begin met
queryplannen, wachttijd in de pool en providerlatentie op een bekende dataset. Behoud exact
de resultaten en tenantisolatie bij het vergelijken van een index-, cache- of rankingwijziging.

Schakel sequentiële scans niet globaal uit, stel geen bevoorrechte serverinstellingen in bij
gewone poolverbindingen en verhoog poollimieten niet alleen op basis van het aantal CPU's. Houd rekening
met elke replica, elk ingestieproces, elke onderhoudstaak en elk downstreamquotum.
Bij time-outs en annuleringen moeten transacties worden teruggedraaid en verbindingen worden vrijgegeven.

Cache resultaten op tenant, autorisatie-relevante
identiteit/beleidsversie, queryargumenten en model/corpusversie, indien van toepassing.
Beperk de cachegrootte en -levensduur. Intrekking en gegevensupdates vereisen invalidatie.
De onderwijsapp vermijdt bewust een procesglobale cache voor resultaat-/embeddings,
zodat geen verborgen cache resultaten van de ene gegevensopslag naar een andere kan lekken.

## Behoud het beveiligingsmodel intact

Bekijk het [beveiligingslab](../02-Security/README.md) voordat u een netwerk
eindpunt. Een checklist voor productie omvat actuele OAuth-metadata/PKCE/resource
indicatoren, exacte validatie van issuer-responsen, audience-controles, geen token
passthrough, Host/Origin/DNS-bescherming, minimale bevoegdheden, geparametriseerde SQL,
tenantveilige sleutels en echte negatieve RLS-tests.

Geen model/toolargument verleent toegang tot de opslag. Een voortzettingshandle moet
expliciet zijn, aan de aanroeper gebonden zijn, tot een scope beperkt zijn, een vervaldatum hebben en herroepbaar zijn, waarbij de autorisatie
bij elk gebruik opnieuw wordt gecontroleerd. Maak nooit van requestState, discovery, een database-instelling,
of een persistente verbinding een identiteitscredential.

Houd runtime-, opname-, migratie-, back-up- en implementatie-identiteiten gescheiden.
Roteer inloggegevens volgens de goedgekeurde operatorworkflow en controleer of oude
referenties/handles niet meer werken. Roteer geen echte inloggegevens en verzwak geen
beveiligingsinstellingen als onderdeel van de standaardtestopdracht van een tutorial.

## Plan betrouwbare operaties

Promoot onveranderlijke artefacten samen met hun bronrevisie, afhankelijkheidsresolutie,
bewijs van uitgevoerde tests en bekende hiaten. Controleer het protocolgedrag opnieuw na SDK-
upgrades: ontdekking, vereiste resultaattypen, versiegerelateerde fouten, MRTR en verzoek-
metadata zijn waarneembaar gedrag, geen vinkje bij de pakketversie.

Zorg voor een getest back-up-/herstelrunbook, failoverplan, rollbackartefact,
verantwoordelijke voor de bereikbaarheidsdienst, bewaarbeleid en begrensd herhaalbeleid. Reserveer budget voor logs,
databaseopslag/indexen, embeddings, netwerkverkeer en ongebruikte capaciteit. Een provider
fout is geen toestemming om verzonnen embeddings terug te geven of een lege
geslaagde uitkomst te claimen.

Cloudimplementatie, hostinteroperabiliteit en doelstellingen op serviceniveau vereisen
controles in de overeenkomstige omgeving.

## Eindbeoordeling

| Taak | Acceptatiebewijs |
| --- | --- |
| De officiële client starten | Huidige ontdekking plus een gestructureerd rapport met verwachte seedtotalen |
| MRTR demonstreren | Vragenronde zonder DB-werk; uitkomsten accepteren en annuleren |
| Een niet-geautoriseerde datastore afwijzen | Geen repository/provider-aanroep en een expliciete fout |
| SQL-binding verifiëren/context | Offline contracttests plus een echte RLS-test met een pool van één verbinding |
| Ophalen vergelijken | Geautoriseerde semantische/hybride resultaten en een gemeten relevantieset met echte embeddings |
| Een query afstellen | Voor-/en-na-plannen, dezelfde correctheid, realistische latentiedata |
| De app verpakken | Gecontroleerde image-inhoud, runtime zonder rootrechten, geen ingebedde inloggegevens |
| Implementatie op afstand ontwerpen | Getest token/Origin/tenantgrens vóór blootstelling aan ingress |
| Operationele procedures oefenen | Resultaat van herstel, criteria voor terugdraaien, verantwoordelijke voor waarschuwingen en geredigeerde telemetrie |

Voer elke toepasselijke controle uit voordat je het eindproject als voltooid beschouwt.
Slagen voor alleen de offline testsuite toont niet aan hoe de live database/zich in de cloud gedraagt
of dat het productieklaar is.

## Draag verantwoord bij

Dien wijzigingen in met een minimale reproductie, de huidige SDK-/specificatieversie, expliciete
testopdrachten en de bron van elk voorbeeld. Gebruik de
[bijdragerichtlijnen](../../CONTRIBUTING.md) en het
[beveiligingsbeleid](../../SECURITY.md) voor het juiste meldingskanaal.

Voeg voor vervolgwerk één duidelijk afgebakend bedrijfsrapport toe of evalueer een andere
retrievalstrategie. Maak de server niet geschikt voor willekeurige SQL alleen om de demo flexibeler te maken.
Maak de demo niet flexibeler door de server geschikt te maken voor willekeurige SQL.

## Wat je hebt geleerd

Het volledige traject combineert de huidige MCP-mechanismen, expliciete bevoegdheden en een samenhangend
databasemodel, echte retrievaladapters en bewijsgerichte bedrijfsvoering.
[Vorige: monitoring](../11-Monitoring/README.md) |
[Volgende: module 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->