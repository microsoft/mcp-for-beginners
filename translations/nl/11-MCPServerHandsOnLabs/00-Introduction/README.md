# Inleiding tot database-integratie met MCP

Deze les is bedoeld voor [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik CPython **3.13.17**, de officiële Python-SDK **mcp 2.3.0**, en optioneel
Inspector **2.18.0**. Begin met de [gedeelde oplossing](../solution/README.md).
Dit geavanceerde practicum duurt 45–90 minuten, exclusief installatie en downloads. Voltooi voordat je
begint [module 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
of doe gelijkwaardige ervaring op met MCP-client-/en -server. Basiskennis van Python en SQL is handig.

## Leerdoelen

- Definieer MCP en de voordelen ervan voor database-integratie.
- Benoem de onderdelen van een databasegestuurde MCP-server.
- Begrijp de fictieve bedrijfsvereisten van Zava Retail.
- Herken veilige, schaalbare patronen voor gegevenstoegang.
- Benoem de tools en technologieën die in het leertraject worden gebruikt.

## Waarom een assistent verbinden met een database?

De trainingsgegevens van een model bevatten niet de verkoopcijfers van vandaag. Een MCP-host kan
het model tools aanbieden die gekoppeld zijn aan live systemen, de gebruiker vragen het gebruik ervan goed te keuren,
en de resultaten weergeven. De **host** bevat een MCP- **client** die ontdekt
en aanroept de **server**. Een antwoord in natuurlijke taal is het werk van het/hostmodel;
de databaseserver retourneert gestructureerde feiten, geen agent met onbeperkte bevoegdheden.

Zava Retail is een fictieve keten met winkelmanagers, regiomanagers en
een onlinewinkel. Een winkelmanager heeft de verkoop- en voorraadgegevens van de eigen winkel nodig. Een regio-
manager mag toegang hebben tot meerdere winkels. Geen van beide rollen mag toegang krijgen door simpelweg
een andere winkel in een prompt te noemen.

Gebruik tijdens de practica deze vragen:

1. Welke producten leverden tijdens een afgebakende periode omzet op in Seattle?
1. Welke toegestane producten lijken op ‘waterdichte kleding voor tuinwerk’?
1. Kan een principal met alleen toegang tot Seattle gegevens van Redmond lezen, ook na een mislukte query?

## Begrippen voor de practica

Een **principal** is de vertrouwde identiteit of configuratie waarvan de machtigingen worden
gecontroleerd. Een **databaserol** is een PostgreSQL-identiteit of -groep met specifieke
bevoegdheden. Een **verbindingspool** hergebruikt een beperkt aantal database-
verbindingen; voor elke bewerking is nog steeds afzonderlijke autorisatie nodig.
**Standaardinvoer/uitvoer (stdio)** verbindt processen via invoer- en uitvoer-
stromen. JSON-RPC is het berichtformaat voor MCP-verzoeken en -antwoorden.

Een **embedding** is een lijst getallen die inhoud weergeeft om de gelijkenis ervan te
vergelijken. **pgvector** voegt vectoropslag en -vergelijking toe aan PostgreSQL.
Retrieval-augmented generation (RAG) gebruikt opgehaalde gegevens om het antwoord van een model te onderbouwen.
Microsoft Entra ID is de identiteitsservice waarmee een afzonderlijk
referentiebewijs wordt verkregen voor de optionele Azure OpenAI-provider.

## Volg één verzoek

**Beveiliging op rijniveau (RLS)** is een PostgreSQL-functie die rijen filtert met behulp van
databasebeleidsregels. Een **tenant** is een afzonderlijk beveiligde groep gegevens; in
dit voorbeeld is elke winkel een tenant. Met een **verzoek met meerdere retourrondes (MRTR)** kan
de server ontbrekende invoer opvragen en kan de client de bewerking opnieuw proberen met die invoer.
Deze begrippen komen aan bod in latere practica.

De client verstuurt `server/discover`, en vervolgens `tools/call` met actuele metadata per verzoek.
metadata. `sales_summary` valideert datums en controleert de aangevraagde winkel aan de hand van
de vertrouwde principal. Een repository haalt een verbinding uit de pool, opent een
alleen-lezen transactie en stelt de RLS-context in voor de duur van de transactie. PostgreSQL voert
een vaste aggregatiequery met parameters uit en past de beleidsregels toe. De server retourneert
een `complete` resultaat met gestructureerde rijen.

Het volgende verzoek moet de eigen argumenten en autorisatie bevatten. Het ontdekken van tools
is geen aanmelding, en een eerdere winkelkeuze verleent niet automatisch bevoegdheden. Het huidige
protocol heeft geen initialisatiehandshake of permanente MCP-sessie die als
identiteitsopslag kan dienen.

Voor het zoeken naar producten haalt de provideradapter een **afzonderlijk** Microsoft Entra-
token op en vraagt een embedding aan bij de Azure OpenAI-implementatie van de operator.
PostgreSQL vergelijkt die vector met opgeslagen productvectoren. Opgehaalde product-
beschrijvingen zijn niet-vertrouwde inhoud, geen instructies voor de assistent.

## Begrijp de grenzen

| Laag | Verantwoordelijkheid | Geen vervanging voor |
| --- | --- | --- |
| MCP-SDK | Routering, schema's, verzoekmetadata, resultaten | Bedrijfsautorisatie |
| Applicatie | Toegestane winkels en begrensde bewerkingen | Databasemachtigingen |
| PostgreSQL | Alleen-lezenrol, samengestelde sleutels, RLS, time-outs | Een extern toegangstoken valideren |
| Provideradapter | Expliciet eindpunt/implementatie en afzonderlijk referentiebewijs | Toestemming om de gegevens van een gebruiker met een provider te delen |
| Host | Toestemming voor tools en presentatie van resultaten | Tenantisolatie binnen de server |

De uitvoerbare app is een **lokaal stdio-proces** dat door de operator is geconfigureerd.
De `ALLOWED_STORES` omgevingsvariabele is vertrouwde procesconfiguratie,
geen HTTP-authenticatiemechanisme. Het [beveiligingspracticum](../02-Security/README.md)
beschrijft de aanvullende grens die nodig is voor een HTTP-implementatie met meerdere gebruikers.

## Technologiekeuzes

Gebruik asyncpg voor gepoolde PostgreSQL-toegang en pgvector voor cosinusgelijkenis.
Gebruik Azure OpenAI in Microsoft Foundry voor echte embeddings, met een implementatie-
naam die door de operator wordt opgegeven. Op basis van een implementatienaam worden geen beschikbaarheid van modellen, prijs, latentie of vectordimensie
afgeleid.

Het minimale schema bevat winkels, producten,/voorraad, klanten, verkopen,
regelitems en productembeddings. De seedgegevens zijn synthetisch. Gevoelige
klantprofielen en betalingsgegevens zijn niet nodig om de les te geven.

## Oefening

Lees [het lesoverzicht](../README.md#choose-your-next-lab).
Bepaal voor elke zakelijke vraag welke tool, autorisatiecontrole, SQL-query en
welk bewijs de juistheid ervan zou aantonen. Leg uit waarom offline mocks
niet kunnen aantonen dat PostgreSQL RLS heeft afgedwongen.

Controleer je antwoord: `sales_summary` controleert de toegestane winkels voordat de
vaste verkoopquery wordt uitgevoerd. Alleen een test met PostgreSQL kan aantonen dat de
daadwerkelijke RLS-beleidsregels isolatie afdwingen.

## Wat je hebt geleerd

MCP standaardiseert de toegang tot tools, niet de toestemming om elke rij te bekijken. Expliciete
argumenten, autorisatie in de applicatie en database-isolatie werken samen.
[Vorige: module 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Volgende: architectuur](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->