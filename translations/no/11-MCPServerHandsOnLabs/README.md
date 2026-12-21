# MCP-databasen og laboratorier for gjenfinning

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Denne valgfrie, avanserte løypen følger modul 10 og bruker tidligere MCP-konsepter
i et detaljhandelsscenario. Bygg en skrivebeskyttet server for detaljhandelsanalyse med PostgreSQL,
sikkerhet på radnivå (RLS), og produktsøk ved hjelp av Azure OpenAI i Microsoft
Foundry. Bruk **CPython 3.13.17**, **mcp 2.3.0**, og, valgfritt,
**MCP Inspector 2.18.0**.
De [fastlåste avhengighetene](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) og
[den kjørbare løsningen](./solution/README.md) hører til dette læreplanopplegget.
gjenfinningsforsterket generering (RAG) bruker hentede data til å forankre modellens
forespørsel med flere rundreiser (MRTR) gjør det mulig for en server å be en klient om
manglende inndata før en operasjon fullføres.

## Velg neste laboratorium

Disse 13 laboratoriene bruker én felles applikasjon; de er ikke separate servere. Sett av
45–90 minutter per laboratorium, utenom oppsett, nedlastinger og klargjøring av skytjenester.
De første laboratoriene forklarer utformingen; de senere bygger videre på oppsettet og databasearbeidet.
Øvelsene med skyen og vertsmaskinen er valgfrie og krever flere tjenester.
Dette opplæringseksempelet er ingen produksjonssertifisering.

| Leksjon | Fokus | Kilde eller øvelse |
| --- | --- | --- |
| [00 Introduksjon](./00-Introduction/README.md) | Fordeler med MCP, krav til detaljhandel, arkitektur, virksomhetsmønstre, teknologier | Forretningsgrunnlag og tillitsgrenser |
| [01 Arkitektur](./01-Architecture/README.md) | Lag, flerleietakerstøtte, tilkoblingspooling, ressurslevetid, feil og avveininger | `server.py`, `retail.py`, `schema.sql` |
| [02 Sikkerhet](./02-Security/README.md) | RLS, Azure-identitet, autorisering, revisjon, testing og håndtering av trusler | Kontroll av identitetsopplysninger, transaksjonslokal kontekst, gjeldende utforming av HTTP-autorisering |
| [03 Oppsett](./03-Setup/README.md) | Verktøy, klargjøring av Azure, containere, tilkobling, feilsøking, arbeidsflyt | Frakoblet oppsett først; valgfrie tjenester under operatørens kontroll |
| [04 Database](./04-Database/README.md) | Detaljhandelskjema, pgvector, RLS, syntetiske data, ytelse, sikkerhetskopiering og gjenoppretting | `schema.sql`, `seed.sql`, verifisering av faktisk database |
| [05 Server](./05-MCP-Server/README.md) | SDK-server, tilkoblingspooling, introspeksjon, spørringskjøring, kontekst, tilstand, lokal testing | Offisiell `MCPServer`, oppdagelse, sammensetting av stdio |
| [06 Verktøy](./06-Tools/README.md) | Validering, trygge spørringer, introspeksjon, analyse, feil, optimalisering | Fem rutede verktøy og valg av butikk via MRTR |
| [07 Søk](./07-Semantic-Search/README.md) | Innebygginger, pgvector, semantisk/hybridsøk, optimalisering, anbefalinger | Leverandøradapter, innlesing, rangering og anbefalingsverktøy |
| [08 Testing](./08-Testing/README.md) | Enhets-/og integrasjonstester, feilsøking, realistisk belastning, overvåking, CI | Frakoblede SDK-/wiretester pluss valgfri aktiv RLS-test |
| [09 VS Code](./09-VS-Code/README.md) | Vertskonfigurasjon, chat, feilsøking, ledetekster, arbeidsområde og flere servere | Gjeldende stdio-konfigurasjon og eksplisitte forespørselsargumenter |
| [10 Distribusjon](./10-Deployment/README.md) | Container med flere byggetrinn, Container Apps, nettverk, PostgreSQL HA, CI/CD, skalering, overvåking | Stdio-container og øvelse i fjernimplementering med tilgangskontroll; valgfritt [laboratorium med to replikaer](./10-Deployment/two-replicas/README.md) |
| [11 Overvåking](./11-Monitoring/README.md) | Application Insights, logger, måledata, varsler, dashbord, driftsveiledninger | Lokal telemetri og valgfrie øvelser i skyovervåking |
| [12 Beste praksis](./12-Best-Practices/README.md) | Ytelse, sikring, skalering, drift, kostnader, fellesskap | Målbart avsluttende prosjekt og godkjenningskriterier for produksjon |

## Start her

**Forrige læringsløp:** [modul 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Hvis du allerede har tilsvarende erfaring med å kjøre en MCP-server og -klient,
kan du fortsette med denne valgfrie delen. Kjennskap til Python, en terminal, grunnleggende
SQL og miljøvariabler er nyttig.
Les [introduksjonen](./00-Introduction/README.md), og følg deretter laboratoriene
i rekkefølge. Begynn med [frakoblede tester](./solution/README.md#run-without-external-services)
før du klargjør noe. Python og nedlasting av avhengigheter er nødvendig;
Azure, PostgreSQL, Docker og VS Code er ikke nødvendig for frakoblede tester.

Appen tilbyr navngitte, parameteriserte leseoperasjoner i stedet for ubegrenset
SQL skrevet av modellen. Leksjonen om trygge spørringer dekker likevel introspeksjon og
analyse uten å antyde at et filter for SQL-nøkkelord utgjør en sikkerhetsgrense.
Valg av butikk angis eksplisitt ved hvert kall; hvis valget mangler, brukes en
forespørsel med flere rundreiser (MRTR), ikke tilkoblingstilstand.

## Velg riktige kontroller

Frakoblede tester prøver ut den **faktiske offisielle SDK-en**, oppdagelse, JSON-RPC over stdio,
obligatorisk `resultType`, avvisning av versjoner, alle fem verktøyene, MRTR, argument-
validering, operatørlogging til stderr og injiserte database-/leverandørgrenser.
De **beviser ikke** PostgreSQL RLS, kvaliteten på pgvector-rangeringen, Azure-identitet,
tilgjengeligheten av Foundry-distribusjoner, samvirke med VS Code, containerbygginger
eller Azure-infrastruktur.

Den aktive databasetesten kjøres bare når `TEST_DATABASE_URL` identifiserer en allerede klargjort, seedet og disponibel laboratoriedatabase. Uten denne innstillingen hopper pytest over
den aktive testen; bruk en faktisk database for å kontrollere RLS. Standard testkommando
distribuerer ikke skyressurser, starter ikke Docker og medfører ingen skykostnader.
Standard testkommandoen

## Offisielle referanser

- [Endringslogg for revisjoner](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Autorisering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Beste praksis for sikkerhet](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [MCP-fellesskapet](https://modelcontextprotocol.io/community/communication)

Etter det avsluttende prosjektet kan du fortsette til [modul 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->