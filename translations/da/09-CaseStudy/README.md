# MCP i praksis: virkelige casestudier

[![MCP i praksis: virkelige casestudier](../../../translated_images/da/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Klik på billedet ovenfor for at se videoen til denne lektion)_

Model Context Protocol (MCP) forandrer den måde, AI-applikationer interagerer med data, værktøjer og tjenester på. Dette afsnit præsenterer virkelige casestudier, der viser praktiske anvendelser af MCP i forskellige virksomhedsscenarier.

## Oversigt

Dette afsnit viser konkrete eksempler på MCP-implementeringer og fremhæver, hvordan organisationer bruger denne protokol til at løse komplekse forretningsmæssige udfordringer. Ved at undersøge disse casestudier får du indblik i MCP's alsidighed, skalerbarhed og praktiske fordele i virkelige scenarier.

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Eksterne servere kan understøtte en anden revision. Kontrollér kompatibiliteten
før du opretter forbindelse. Dokumentationseksemplet lokalt understøtter den valgte revision.

## Din vej gennem casene

Efter [modul 8](../08-BestPractices/README.md), begynd med
[dokumentationscasen](./docs-mcp/README.md): dens offlineøvelse kræver Python
men ingen cloudkonto. Vælg derefter en case, der interesserer dig. De andre cases
er primært designundersøgelser; deres valgfrie live-workflows kræver
eksterne tjenester og kan medføre omkostninger.

| Case | Det skal du øve | Niveau og tid |
|---|---|---|
| [Hentning af dokumentation](./docs-mcp/README.md) | Kør en lokal klient, og sammenlign offline-resultater med live-dokumentation. | Mellemniveau, 45–90 minutter |
| [Rejseagenter](./travelagentsample.md) | Følg en anmodning gennem en applikation og MCP-værktøjer. | Mellemniveau, 20–40 minutter |
| [Azure DevOps og YouTube](./UpdateADOItemsFromYT.md) | Udform en godkendt opdatering, hvor revisionen kontrolleres. | Mellemniveau, 20–40 minutter |
| [API Management](./apimsample.md) | Eksponér en REST-handling som et værktøj, og overvej adgangskontroller. | Mellemniveau, 20–40 minutter |
| [Social publicering](./publora-social-publishing.md) | Udform sikkerhedsforanstaltninger for et værktøj, der ændrer eksterne data. | Mellemniveau, 20–40 minutter |
| [GitHub MCP-bibliotek](#7-github-mcp-registry--accelerating-agentic-integration) | Vurdér en integration, før du stoler på den. | Mellemniveau, 20–40 minutter |

Tidsestimaterne omfatter ikke installation, downloads, kontoopsætning eller klargøring af cloudressourcer.
Indekset er til navigation og er ikke en ekstra tidsbestemt lektion.
Gennemfør de grundlæggende server- og klientøvelser i
[modul 3](../03-GettingStarted/README.md) før du går i gang, og gennemgå
[sikkerhed](../02-Security/README.md). En MCP- *vært* er den applikation, der
bruger en MCP-klient til at kommunikere med en server; et *værktøj* er en handling, som en
server eksponerer. Se [grundbegreberne](../01-CoreConcepts/README.md) for en genopfriskning.

## Vigtige læringsmål

Når du undersøger disse casestudier, vil du:

- Forstå, hvordan MCP kan bruges til at løse konkrete forretningsproblemer
- Lære om forskellige integrationsmønstre og arkitektoniske tilgange
- Genkende bedste praksis for implementering af MCP i virksomhedsmiljøer
- Få indblik i de udfordringer og løsninger, der opstår i virkelige implementeringer
- Identificere muligheder for at anvende lignende mønstre i dine egne projekter

## Udvalgte casestudier

### 1. [Azure AI-rejseagenter – referenceimplementering](./travelagentsample.md)

Følg en rejseanmodning gennem en applikationsorkestrator og selvstændigt
hostede MCP-værktøjer. Orkestratoren koordinerer agenterne; MCP sørger for
grænsefladen mellem klient og server for værktøjer.

### 2. [Opdatering af Azure DevOps-elementer ud fra YouTube-data](./UpdateADOItemsFromYT.md)

Planlæg en godkendt opdatering af et Azure DevOps-arbejdselement ved hjælp af et visningstal fra YouTube
Gennemgå kilden, antallet, tidsstemplet og elementets revision, før du foretager ændringer.

### 3. [Dokumentation i realtid med MCP](./docs-mcp/README.md)

Kør en Python-klient mod en lokal, kurateret dokumentationsserver. Du kan også
sammenligne resultatet med en live-søgning i Microsoft Learn ved hjælp af udtrykkelig understøttelse af
ældre kompatibilitet.

### 4. [Interaktiv studieplangenerator med MCP](./docs-mcp/README.md)

I den samme dokumentationscase kan du indtaste et emne og en varighed for at opbygge ugentlige
afsnit ud fra søgeresultater. Resultatet er ikke et LLM-genereret svar eller et
verificeret pensum til en certificering.

### 5. [Dokumentation i editoren med MCP-server i VS Code](./docs-mcp/README.md)

Den samme dokumentationscase indeholder en valgfri gennemgang af VS Code. Konfigurér
fjernserveren, anmod om en skrivebeskyttet søgning, og kontrollér dens kilder.

### 6. [Oprettelse af en APIM MCP-server](./apimsample.md)

Vælg en API-handling, der skal eksponeres som et værktøj, og overvej adgangskontroller.
En valgfri gennemgang bruger Azure API Management (APIM), hvilket kan medføre omkostninger.

### 7. [GitHub MCP Registry — hurtigere agentbaseret integration](https://github.com/mcp)

GitHub MCP-biblioteket hjælper dig med at finde serverintegrationer.

#### Oversigt
Servere forbinder applikationer med eksterne værktøjer og data. Et bibliotek kan hjælpe
dig med at finde kandidater; det fastslår ikke, at de er sikre eller kompatible.

#### Problemformulering
Servere varierer med hensyn til udgiver, tilladelser, kvalitet og understøttet protokolversion.
En ukendt integration skal gennemgås, før du opretter forbindelse til den.

#### Løsningsarkitektur
Undersøg opslaget samt udgiverens kilde og installationsvejledning. Kontrollér
de ønskede tilladelser og kompatibiliteten med din klient, før du opretter forbindelse.

#### Potentielle fordele
Opslag kan gøre konfigurationsoplysninger lettere at finde. De er udgangspunkter
for evaluering, ikke anbefalinger.

#### Strategisk værdi
Notér den version og de tilladelser, du har gennemgået, så en anden person kan
gentage evalueringen.

#### Prøv det: Vurdér et opslag

Åbn [GitHub MCP-biblioteket](https://github.com/mcp), vælg et opslag,
og notér udgiveren, kildedepotet, de ønskede tilladelser og den
dokumenterede protokolversion. Installér det ikke i denne øvelse. Hvis nogen af
disse oplysninger mangler, skal du markere dem som ukendte og undersøge udgiverens
dokumentation, før du opretter forbindelse. Et opslag i et bibliotek hjælper med at finde servere, men er ikke
bevis på, at en server er sikker eller understøtter en bestemt protokolrevision.

### 8. [Publicering på sociale netværk fra en agent](./publora-social-publishing.md)

Dette casestudie undersøger en **fjern-MCP-server med skriveadgang** — en server, hvis værktøjer
kan udføre eksterne handlinger — med publicering på sociale medier som eksempel. Det
ser på et udkast, menneskelig godkendelse og planlægning uden at kræve et reelt opslag.

Overvej autorisation, menneskelig godkendelse, sikre gentagelser og isoleret testning.
Værktøjsannoteringer er vejledende, ikke håndhævelse af tilladelser.

## Konklusion

Disse cases viser forskellige anvendelser af MCP: læsning af dokumentation, tilkobling af
eksisterende API'er og koordinering af arbejde, der kan ændre eksterne data. Brug mønstrene
som udgangspunkter, ikke som certificeringer af produktionsparathed.
Kontrollér den valgte protokolrevision, SDK'et, udbyderens funktionsmåde og autorisationen
i det miljø, hvor du har tænkt dig at køre hver integration.

## Yderligere ressourcer

- [Azure AI Travel Agents GitHub-arkiv](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Azure DevOps MCP-værktøj](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP-værktøj](https://github.com/microsoft/playwright-mcp)
- [Microsoft Docs MCP-server](https://github.com/MicrosoftDocs/mcp)
- [GitHub MCP Registry — hurtigere agentbaseret integration](https://github.com/mcp)
- [MCP-fællesskabets eksempler](https://github.com/microsoft/mcp)

## Test din forståelse

Vælg en case, og forklar, hvilken applikation der koordinerer arbejdet, hvilken
handling der er et MCP-værktøj, og hvilken tilladelse værktøjet kræver. I
dokumentationscasen kalder Python-klienten eksempelvis et skrivebeskyttet søgeværktøj;
serveren koordinerer ikke en studieplan.

## Hvad er det næste?

- Forrige: [Modul 8: Bedste praksis](../08-BestPractices/README.md)
- Start: [Hentning af dokumentation](./docs-mcp/README.md)
- Efter casene: [Modul 5: Avancerede emner](../05-AdvancedTopics/README.md)
- Valgfri øvelse senere: [Modul 10: AI-workflows](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->