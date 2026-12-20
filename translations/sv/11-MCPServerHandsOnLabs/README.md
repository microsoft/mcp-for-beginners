# MCP-databas- och hämtningslabb

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Den här valfria, avancerade inriktningen följer efter modul 10 och tillämpar tidigare MCP-koncept
i ett detaljhandelsscenario. Bygg en skrivskyddad analysserver för detaljhandel med PostgreSQL,
säkerhet på radnivå (RLS), och produkthämtning med Azure OpenAI i Microsoft
Foundry. Använd **CPython 3.13.17**, **mcp 2.3.0**, och, om du vill,
**MCP Inspector 2.18.0**.
De [låsta beroendena](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) och
[den körbara lösningen](./solution/README.md) ingår i den här kursplanen.
generering med hämtning som grund (RAG) använder hämtade data för att förankra en modells
Ett anrop med flera tur- och returresor (MRTR) låter en server be en klient om
saknade indata innan en åtgärd slutförs.

## Välj nästa labb

De här 13 labbarna använder en gemensam applikation; de är inte separata servrar. Räkna med
45–90 minuter per labb, exklusive installation, nedladdningar och etablering av molntjänster.
De tidiga labbarna förklarar utformningen; de senare bygger vidare på installationen och databasarbetet.
Moln- och värdövningarna är valfria och kräver ytterligare tjänster.
Det här utbildningsexemplet är ingen produktionscertifiering.

| Lektion | Fokus | Källa eller övning |
| --- | --- | --- |
| [00 Introduktion](./00-Introduction/README.md) | MCP-fördelar, detaljhandelskrav, arkitektur, företagsmönster, tekniker | Affärsnytta och förtroendegränser |
| [01 Arkitektur](./01-Architecture/README.md) | Lager, stöd för flera klienter, anslutningspoolning, resurslivslängd, fel och avvägningar | `server.py`, `retail.py`, `schema.sql` |
| [02 Säkerhet](./02-Security/README.md) | RLS, Azure-identitet, auktorisering, granskning, testning och hotrespons | Kontroller av identitet, transaktionslokal kontext, aktuell HTTP-auktoriseringsdesign |
| [03 Installation](./03-Setup/README.md) | Verktyg, Azure-etablering, containrar, anslutning, felsökning, arbetsflöde | Börja med installation offline; valfria tjänster som styrs av operatören |
| [04 Databas](./04-Database/README.md) | Detaljhandelsschema, pgvector, RLS, syntetiska data, prestanda, säkerhetskopiering och återställning | `schema.sql`, `seed.sql`, verifiering av den faktiska databasen |
| [05 Server](./05-MCP-Server/README.md) | SDK-server, anslutningspoolning, introspektion, frågekörning, kontext, hälsa, lokal testning | Officiell `MCPServer`, identifiering, sammansättning med stdio |
| [06 Verktyg](./06-Tools/README.md) | Validering, säkra frågor, introspektion, analys, fel, optimering | Fem routade verktyg och val av butik med MRTR |
| [07 Sökning](./07-Semantic-Search/README.md) | Inbäddningar, pgvector, semantisk/hybridsökning, optimering, rekommendationer | Provideradapter, inläsning, rangordning och rekommendationsverktyg |
| [08 Testning](./08-Testing/README.md) | Enhets-/och integrationstester, felsökning, realistisk belastning, övervakning, CI | SDK-/trådstester offline samt valfritt live-test av RLS |
| [09 VS Code](./09-VS-Code/README.md) | Värdinställningar, chatt, felsökning, promptar, arbetsyta och flera servrar | Aktuell stdio-konfiguration och uttryckliga anropsargument |
| [10 Driftsättning](./10-Deployment/README.md) | Container med flera byggsteg, Container Apps, nätverk, PostgreSQL HA, CI/CD, skalning, övervakning | Stdio-container och villkorad övning i fjärrdriftsättning; valfri [labb med två repliker](./10-Deployment/two-replicas/README.md) |
| [11 Övervakning](./11-Monitoring/README.md) | Application Insights, loggar, mätvärden, aviseringar, instrumentpaneler, körhandböcker | Lokal telemetri och valfria övningar i molnövervakning |
| [12 Bästa praxis](./12-Best-Practices/README.md) | Prestanda, härdning, skalning, drift, kostnad, community | Mätbart slutprojekt och godkännandekriterier för produktion |

## Börja här

**Föregående väg:** [modul 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Om du redan har motsvarande erfarenhet av att köra en MCP-server och klient,
fortsätt med det här valfria steget. Det är användbart att känna till Python, en terminal, grundläggande
SQL och miljövariabler.
Läs [introduktionen](./00-Introduction/README.md), följ sedan labbarna
i ordning. Börja med [offline-tester](./solution/README.md#run-without-external-services)
innan du etablerar något. Python och nedladdning av beroenden krävs;
Azure, PostgreSQL, Docker och VS Code behövs inte för offline-tester.

Appen tillhandahåller namngivna, parameteriserade läsoperationer i stället för obegränsad
SQL som modellen skriver. Lektionen om säkra frågor behandlar ändå introspektion och
analys utan att antyda att ett filter för SQL-nyckelord utgör en säkerhetsgräns.
Val av butik anges uttryckligen vid varje anrop; om ett val saknas används en
begäran med flera tur- och returresor (MRTR), inte anslutningstillstånd.

## Välj rätt kontroller

Offline-testerna testar den **faktiska officiella SDK:n**, identifiering, JSON-RPC stdio,
obligatorisk `resultType`, avvisning av versioner, alla fem verktyg, MRTR, argument
validering, operatörsloggning till stderr och injicerade databas-/providergränser.
De **bevisar** inte PostgreSQL RLS, pgvector-rangordningens kvalitet, Azure-identitet,
tillgänglighet för Foundry-driftsättning, interoperabilitet med VS Code, containerbyggen,
eller Azure-infrastruktur.

Live-testet av databasen körs endast när `TEST_DATABASE_URL` identifierar en redan
etablerad, ifylld och för ändamålet avsedd labbdatabas. Utan den inställningen
hoppar pytest över live-testet; använd en riktig databas för att kontrollera RLS. Standardkommandot för tester
distribuerar inte molnresurser, startar inte Docker och medför inga molnkostnader.

## Officiella referenser

- [Ändringslogg för revisioner](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Auktorisering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Säkerhetsrekommendationer](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [MCP-communityn](https://modelcontextprotocol.io/community/communication)

Efter slutprojektet kan du fortsätta till [modul 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->