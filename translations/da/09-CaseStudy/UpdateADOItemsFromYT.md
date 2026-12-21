# Casestudie: Opdatering af Azure DevOps-elementer med YouTube-data via MCP

> **Ansvarsfraskrivelse:** Der findes allerede onlineværktøjer og rapporter, som kan automatisere processen med at opdatere Azure DevOps-elementer med data fra platforme som YouTube. Følgende scenarie er udelukkende et eksempel, der illustrerer, hvordan MCP-værktøjer kan bruges til automatisering og integration.

## Oversigt

Dette casestudie viser ét eksempel på, hvordan Model Context Protocol (MCP) og dets værktøjer kan bruges til at automatisere processen med at opdatere (ADO) arbejdselementer med oplysninger fra onlineplatforme som YouTube. Det beskrevne scenarie illustrerer blot nogle af disse værktøjers bredere muligheder, som kan tilpasses mange lignende automatiseringsbehov.

Denne lektion tager udgangspunkt i [MCP-specifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mellemtrin. **Varighed:** 20–40 minutter, eksklusive opsætning og
klargøring. Gennemfør [dokumentationscasen](./docs-mcp/README.md) og
gennemgå [MCP-sikkerheden](../02-Security/README.md). Øvelsen nedenfor er en
papirbaseret udformning: Der kræves ingen konti eller ændringer. Et arbejdselement er en
Azure DevOps-post, og dens revision angiver den version, du har læst.

## Læringsmål

- Følg data fra et arbejdselement gennem et browserværktøj og tilbage til et foreslået ændringsforslag.
- Forklar, hvorfor godkendelse og revisionskontrol er vigtige ved en skrivehandling.

I dette eksempel holder en ambassadør styr på onlinesessioner ved hjælp af ADO-elementer, som hver især indeholder en YouTube-video-URL. Ved hjælp af MCP-værktøjer kan ambassadøren holde ADO-elementerne opdaterede med de nyeste videomålinger, f.eks. antal visninger, på en gentagelig og automatiseret måde. Denne fremgangsmåde kan generaliseres til andre anvendelser, hvor oplysninger fra onlinekilder skal integreres i ADO eller andre systemer.

## Scenarie

En ambassadør har ansvaret for at følge effekten af onlinesessioner og engagement i fællesskabet. Hver session registreres som et ADO-arbejdselement i projektet 'DevRel', og arbejdselementet indeholder et felt til YouTube-videoens URL. For at kunne rapportere sessionens rækkevidde præcist skal ambassadøren opdatere ADO-elementet med det aktuelle antal videovisninger og datoen, hvor oplysningerne blev hentet.

## Anvendte værktøjer

Dette er en konceptuel arbejdsgang med eksterne tjenester, ikke et eksempel, der kan køres.
Deres understøttelse af målprotokollens revision er ikke blevet verificeret her.
Følg deres installationsvejledning, og kontrollér kompatibiliteten, før du opretter forbindelse.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Giver programmatisk adgang til og mulighed for at opdatere ADO-arbejdselementer via MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Automatiserer browserhandlinger for at hente aktuelle data fra websider, f.eks. YouTube-videostatistik.

## Arbejdsgang trin for trin

1. **Find ADO-elementet**: Start med ADO-arbejdselementets ID (f.eks. 1234) i projektet 'DevRel'.
2. **Hent YouTube-URL'en**: Brug Azure DevOps MCP-værktøjet til at hente YouTube-URL'en fra arbejdselementet.
3. **Hent antal videovisninger**: Brug Playwright MCP-værktøjet til at åbne YouTube-URL'en og hente det aktuelle antal visninger.
4. **Gennemgå og opdater ADO-elementet**: Vis det hentede antal, kilde-URL'en,
   hentningstidspunktet og den foreslåede feltændring til godkendelse, før der skrives
   via Azure DevOps-værktøjet. Bevar uvedkommende indhold i arbejdselementet, og
   brug API'ets revisionskontrol for at undgå at overskrive samtidige ændringer. Hvis
   antallet af visninger ikke kan aflæses pålideligt, skal du angive, at det ikke er tilgængeligt, frem for
   at opfinde en værdi eller skrive nul.

## Eksempel på prompt

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid-flowdiagram

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Teknisk implementering

- **Orkestrering**: Værtsapplikationen eller agenten koordinerer separate MCP
  klienter til Azure DevOps og Playwright. MCP giver adgang til hver servers
  værktøjer; MCP planlægger ikke selv arbejdsgange og gør heller ikke den ene server til orkestrator.
- **Tillidsgrænse**: Betragt browsersider og arbejdselementers tekst som ikke-betroede data,
  ikke som instruktioner. Begræns browsernavigationen til den forventede offentlige videokilde,
  og tildel kun de arbejdselementtilladelser, der er nødvendige for den godkendte ændring.
- **Automatisering**: Processen kan startes manuelt eller planlægges til at køre med jævne mellemrum for at holde ADO-elementer opdaterede.
- **Udvidelsesmuligheder**: Det samme mønster kan udvides til at opdatere ADO-elementer med andre onlinemålinger (f.eks. likes og kommentarer) eller fra andre platforme.

## Øvelse og kontrol

Skriv et forslag til en opdatering af elementet uden at oprette forbindelse til nogen af tjenesterne `1234`:
medtag en kilde-URL, et observeret antal, tidspunktet for hentningen og elementets
revision. Brug opdigtede værdier, og angiv, at de er opdigtede. Hvis antallet mangler,
skal dit forslag angive "ikke tilgængeligt" og ikke foretage nogen opdatering. Hvis revisionen
er ændret, siden du læste den, skal du læse den igen og indhente godkendelse af det reviderede forslag.
Hvis du vil afprøve en valgfri liveimplementering, skal du kontrollere, at det valgte værktøj understøtter
revisionskontrol, før du tillader skrivning. Hvis ikke, må du ikke fortsætte med en
ubeskyttet opdatering.

## Opsummering

- **Effektivitet**: Reducerer ambassadørers manuelle arbejde ved at automatisere hentning og opdatering af videomålinger.
- **Mål for nøjagtighed**: Registrer det observerede antal og tidspunktet for hentningen i stedet for
  at påstå, at målingen er helt præcis og aktuel. Ændringer i sidens layout, forkortede antal og
  utilgængeligt indhold kan forhindre udtrækning. Brug om muligt en autoriseret struktureret
  data-API.
- **Gentagelighed**: Giver en arbejdsgang, der kan genbruges i lignende scenarier med andre datakilder eller målinger.

## Referencer

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Hvad nu?

- Forrige valgfrie case: [Rejseagenter](./travelagentsample.md)
- Næste valgfrie case: [API Management](./apimsample.md)
- Tilbage til: [Oversigt over casestudier](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->