# MCP-database- en ophaallabs

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dit optionele, gevorderde traject volgt op module 10 en past eerdere MCP-concepten toe
op een retailscenario. Bouw een alleen-lezen retailanalyseserver met PostgreSQL,
beveiliging op rijniveau (RLS), en productgegevens ophalen met Azure OpenAI in Microsoft
Foundry. Gebruik **CPython 3.13.17**, **mcp 2.3.0**, en, optioneel,
**MCP Inspector 2.18.0**.
De [vastgelegde afhankelijkheden](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) en de
[uitvoerbare oplossing](./solution/README.md) maken deel uit van dit curriculum.
Retrieval-augmented generation (RAG) gebruikt opgehaalde gegevens om de antwoorden van een model te onderbouwen.
Een verzoek met meerdere retourrondes (MRTR) stelt een server in staat de client om ontbrekende invoer te vragen
voordat een bewerking wordt voltooid.

## Kies je volgende lab

Deze 13 labs gebruiken één gedeelde toepassing; het zijn geen afzonderlijke servers. Plan
45–90 minuten per lab, exclusief installatie, downloads en het inrichten van clouddiensten.
In de eerste labs wordt het ontwerp uitgelegd; de latere labs bouwen voort op de installatie en het databasewerk.
De cloud- en hostoefeningen zijn optioneel en vereisen aanvullende services.
Dit lesmateriaal is geen productiecertificering.

| Les | Focus | Bron of oefening |
| --- | --- | --- |
| [00 Inleiding](./00-Introduction/README.md) | Voordelen van MCP, retailvereisten, architectuur, enterprisepatronen, technologieën | Businesscase en vertrouwensgrenzen |
| [01 Architectuur](./01-Architecture/README.md) | Lagen, multi-tenancy, pooling, levensduur van resources, fouten en afwegingen | `server.py`, `retail.py`, `schema.sql` |
| [02 Beveiliging](./02-Security/README.md) | RLS, Azure-identiteit, autorisatie, controle, testen en reactie op bedreigingen | Controles van principal, transactie-lokale context, huidig HTTP-autorisatieontwerp |
| [03 Installatie](./03-Setup/README.md) | Tools, Azure-inrichting, containers, connectiviteit, probleemoplossing, workflow | Begin met offline-installatie; optionele services onder beheer van de operator |
| [04 Database](./04-Database/README.md) | Retailschema, pgvector, RLS, synthetische gegevens, prestaties, back-up en herstel | `schema.sql`, `seed.sql`, verificatie van de echte database |
| [05 Server](./05-MCP-Server/README.md) | SDK-server, pooling, introspectie, query-uitvoering, context, statuscontrole, lokaal testen | Officiële `MCPServer`, samenstelling van discovery en stdio |
| [06 Tools](./06-Tools/README.md) | Validatie, veilige query's, introspectie, analyses, fouten, optimalisatie | Vijf gerouteerde tools en winkelkeuze via MRTR |
| [07 Zoeken](./07-Semantic-Search/README.md) | Embeddings, pgvector, semantisch/hybride zoeken, optimalisatie, aanbevelingen | Provideradapter, gegevensinvoer, rangschikking en aanbevelingstools |
| [08 Testen](./08-Testing/README.md) | Eenheids-/en integratietests, foutopsporing, realistische belasting, monitoring, CI | Offline SDK-/wiretests plus opt-in live RLS-test |
| [09 VS Code](./09-VS-Code/README.md) | Hostinstellingen, chat, foutopsporing, prompts, workspace en meerdere servers | Huidige stdio-configuratie en expliciete verzoekargumenten |
| [10 Implementatie](./10-Deployment/README.md) | Container met meerdere fasen, Container Apps, netwerken, PostgreSQL HA, CI/CD, schaling, monitoring | Stdio-container en oefening voor implementatie op afstand met voorwaarden; keuzevak [lab met twee replica's](./10-Deployment/two-replicas/README.md) |
| [11 Monitoring](./11-Monitoring/README.md) | Application Insights, logboeken, metrische gegevens, waarschuwingen, dashboards, runbooks | Lokale telemetrie en optionele oefeningen voor cloudobservability |
| [12 Best practices](./12-Best-Practices/README.md) | Prestaties, beveiliging, schaling, bedrijfsvoering, kosten, community | Meetbare eindopdracht en acceptatiecriteria voor productie |

## Begin hier

**Eerder traject:** [module 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Als je al vergelijkbare ervaring hebt met het uitvoeren van een MCP-server en -client,
kun je doorgaan met deze optionele fase. Kennis van Python, een terminal, basis-
SQL en omgevingsvariabelen is handig.
Lees [de inleiding](./00-Introduction/README.md), en doorloop daarna de labs
op volgorde. Begin met [offlinetests](./solution/README.md#run-without-external-services)
voordat je iets inricht. Python en het downloaden van afhankelijkheden zijn vereist;
Azure, PostgreSQL, Docker en VS Code zijn niet nodig voor offlinetests.

De app biedt benoemde, geparametriseerde leesbewerkingen in plaats van onbeperkte
door het model geschreven SQL. De les over veilig queryen behandelt ook introspectie en
analyses, zonder te suggereren dat een filter op SQL-trefwoorden een beveiligingsgrens vormt.
De winkelkeuze wordt bij elke aanroep expliciet opgegeven; als deze ontbreekt, wordt een
verzoek met meerdere retourrondes (MRTR)gebruikt, niet de verbindingsstatus.

## Kies de juiste controles

Offlinetests oefenen de **daadwerkelijke officiële SDK**, discovery, JSON-RPC via stdio,
vereiste `resultType`, afwijzing van versies, alle vijf tools, MRTR, argument-
validatie, operatorlogboekregistratie naar stderr en geïnjecteerde database-/providergrenzen.
Ze **bewijzen** niet dat PostgreSQL-RLS, de kwaliteit van pgvector-rangschikking, Azure-identiteit,
beschikbaarheid van de Foundry-implementatie, VS Code-interoperabiliteit, containerbuilds,
of Azure-infrastructuur goed werken.

De live-databasetest wordt alleen uitgevoerd wanneer `TEST_DATABASE_URL` een reeds ingerichte
database voor een lab met vooraf geladen gegevens en bedoeld voor tijdelijk gebruik aangeeft. Zonder die instelling
slaat pytest de livetest over; gebruik een echte database om RLS te controleren. De standaardtestopdracht
implementeert geen cloudresources, start Docker niet en brengt geen cloudkosten met zich mee.

## Officiële referenties

- [Wijzigingslogboek van revisies](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python-SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Autorisatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Best practices voor beveiliging](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [MCP-community](https://modelcontextprotocol.io/community/communication)

Ga na de eindopdracht verder met [module 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->