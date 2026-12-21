# MCP-database- og hentningslaboratorier

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette valgfrie, avancerede forløb følger efter modul 10 og anvender tidligere MCP-koncepter
på et detailscenarie. Byg en skrivebeskyttet server til detailanalyse med PostgreSQL,
sikkerhed på rækkeniveau (RLS), og produkthentning ved hjælp af Azure OpenAI i Microsoft
Foundry. Brug **CPython 3.13.17**, **mcp 2.3.0**, og eventuelt
**MCP Inspector 2.18.0**.
De [fastlåste afhængigheder](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) og
[den kørbare løsning](./solution/README.md) hører til dette pensum.
Generering med hentningsforstærkning (RAG) bruger hentede data til at forankre en models
En anmodning med flere rundrejser (MRTR) giver en server mulighed for at bede en klient om
manglende input, før en handling fuldføres.

## Vælg dit næste laboratorium

Disse 13 laboratorier bruger én fælles applikation; de er ikke separate servere. Afsæt
45–90 minutter pr. laboratorium, eksklusive opsætning, downloads og klargøring af cloudressourcer.
De første laboratorier forklarer designet; de senere bygger videre på opsætningen og databasearbejdet.
Cloud- og værtsøvelserne er valgfrie og kræver yderligere tjenester.
Dette undervisningseksempel er ikke en produktionscertificering.

| Lektion | Fokus | Kilde eller øvelse |
| --- | --- | --- |
| [00 Introduktion](./00-Introduction/README.md) | MCP-fordele, krav til detailhandel, arkitektur, virksomhedsmønstre, teknologier | Forretningsgrundlag og tillidsgrænser |
| [01 Arkitektur](./01-Architecture/README.md) | Lag, multi-tenancy, pooling, ressourcernes levetid, fejl og afvejninger | `server.py`, `retail.py`, `schema.sql` |
| [02 Sikkerhed](./02-Security/README.md) | RLS, Azure-identitet, autorisation, revision, test og håndtering af trusler | Kontrol af principal, transaktionslokal kontekst, aktuelt design til HTTP-autorisation |
| [03 Opsætning](./03-Setup/README.md) | Værktøjer, klargøring af Azure, containere, forbindelser, fejlfinding, arbejdsgang | Start med offlineopsætning; valgfrie tjenester, der styres af operatøren |
| [04 Database](./04-Database/README.md) | Detailskema, pgvector, RLS, syntetiske data, ydeevne, sikkerhedskopiering og gendannelse | `schema.sql`, `seed.sql`, verificering af den faktiske database |
| [05 Server](./05-MCP-Server/README.md) | SDK-server, pooling, introspektion, forespørgselsudførelse, kontekst, tilstandskontrol, lokal test | Officiel `MCPServer`opdagelse, stdio-komposition |
| [06 Værktøjer](./06-Tools/README.md) | Validering, sikre forespørgsler, introspektion, analyse, fejl, optimering | Fem routede værktøjer og valg af butik via MRTR |
| [07 Søgning](./07-Semantic-Search/README.md) | Indlejringer, pgvector, semantisk/hybridsøgning, optimering, anbefalinger | Udbyderadapter, indlæsning, rangering og anbefalingsværktøjer |
| [08 Test](./08-Testing/README.md) | Enheds-/og integrationstest, fejlfinding, realistisk belastning, overvågning, CI | Offline SDK-/wiretests samt tilvalgt live-RLS-test |
| [09 VS Code](./09-VS-Code/README.md) | Værtsindstillinger, chat, fejlfinding, prompts, arbejdsområde og flere servere | Aktuel stdio-konfiguration og eksplicitte anmodningsargumenter |
| [10 Implementering](./10-Deployment/README.md) | Container i flere trin, Container Apps, netværk, PostgreSQL HA, CI/CD, skalering, overvågning | Stdio-container og øvelse i fjernimplementering med adgangskontrol; valgfri [laboratorium med to replikaer](./10-Deployment/two-replicas/README.md) |
| [11 Overvågning](./11-Monitoring/README.md) | Application Insights, logfiler, målepunkter, beskeder, dashboards, driftsvejledninger | Lokal telemetri og valgfrie øvelser i cloud-observabilitet |
| [12 Bedste praksis](./12-Best-Practices/README.md) | Ydeevne, hærdning, skalering, drift, omkostninger, fællesskab | Målbart afsluttende projekt og produktionskrav til godkendelse |

## Start her

**Tidligere forløb:** [modul 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Hvis du allerede har tilsvarende erfaring med at køre en MCP-server og -klient,
kan du fortsætte med dette valgfrie trin. Kendskab til Python, en terminal, grundlæggende
SQL og miljøvariabler er nyttigt.
Læs [introduktionen](./00-Introduction/README.md), og følg derefter laboratorierne
i rækkefølge. Begynd med [offline-test](./solution/README.md#run-without-external-services)
før du klargør noget. Python og download af afhængigheder er påkrævet;
Azure, PostgreSQL, Docker og VS Code er ikke nødvendige til offline-test.

Appen stiller navngivne, parameteriserede læsehandlinger til rådighed i stedet for ubegrænset
SQL skrevet af modellen. Lektionen om sikre forespørgsler dækker stadig introspektion og
analyse uden at antyde, at et SQL-nøgleordsfilter udgør en sikkerhedsgrænse.
Valg af butik angives eksplicit ved hvert kald; hvis valget mangler, bruges en
anmodning med flere rundrejser (MRTR), ikke forbindelsestilstand.

## Vælg de rette kontroller

Offline-testene afprøver den **faktiske officielle SDK's**, opdagelse, JSON-RPC stdio,
påkrævede `resultType`, afvisning af versioner, alle fem værktøjer, MRTR, argument-
validering, operatørlogning til stderr og injicerede database-/udbydergrænser.
De **beviser** ikke
RLS i PostgreSQL, pgvector-rangeringens kvalitet, Azure-identitet,
tilgængelighed af Foundry-implementering, interoperabilitet med VS Code, containerbygninger

eller Azure-infrastruktur. Live-databasetesten kører kun, når `TEST_DATABASE_URL` angiver en allerede
klargjort, seedet og midlertidig laboratoriedatabase. Uden denne indstilling
springer pytest live-testen over; brug en rigtig database til at kontrollere RLS. Standardtestkommandoen
udruller ikke cloudressourcer, starter ikke Docker og medfører ingen cloudgebyrer.

## Officielle referencer

- [Ændringslog for revisioner](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Bedste praksis for sikkerhed](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [MCP-fællesskabet](https://modelcontextprotocol.io/community/communication)

Efter det afsluttende projekt kan du fortsætte til [modul 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->