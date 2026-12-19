# MCP-værktøjer

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Dit sidste trin: Gå videre

**Forrige:** [MCP-database- og RAG-laboratorier](../11-MCPServerHandsOnLabs/README.md)

**Niveau:** Mellemniveau. **Tid:** 20–40 minutter til at udforske denne oversigt og
dens ressourcer, eksklusive installation, downloads og klargøring af cloudmiljø.

Brug dette valgfrie sidste trin efter database- og RAG-laboratorierne til at forbinde MCP
servere med en værtsapplikation: det
program, der gør serverværktøjer tilgængelige for en AI-agent. Du behøver ikke en
Azure-implementering eller en kørende database til øvelserne her.

Du bør allerede forstå klienter, servere, værktøjer og sikker brug af værktøjer fra
[grundlæggende begreber](../01-CoreConcepts/README.md) og
[sikkerhed](../02-Security/README.md). Hvis nogle af disse begreber er ukendte,
så gennemgå først disse moduler.

## Vælg dit næste trin

1. Følg [Brug af MCP-servere i GitHub Copilot-appen](./01-copilot-app/README.md)
   for at forbinde en offentlig dokumentationsserver og en lokal lommeregner, og undersøg derefter
   et faktisk værktøjsresultat. Gennemgangen tager 45–90 minutter, eksklusive opsætning.
2. Sammenlign værts- og serveradfærden med den aktuelle specifikation. Et
   vellykket værktøjskald alene beviser ikke, hvilken protokolrevision der blev brugt.
3. Brug ressourcerne nedenfor til at udforske en server, der er relevant for dit arbejde. Gennemgå
   dens udgiver, tilladelser og sikkerhedsvejledning, før du forbinder den.

## Tjek din forståelse

Før du fortsætter, skal du forklare forskellen mellem et AI-svar og et værktøjs
resultat. Et svar kan være genereret uden at kalde en server; et værktøjsresultat
viser et serverkald og de data, det returnerede.

## Officielle MCP-ressourcer

- 📘 [MCP-dokumentation](https://modelcontextprotocol.io/) –
  Detaljerede vejledninger og brugervejledninger
- 📜 [MCP-specifikation (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
  Protokolarkitektur og tekniske referencer
- 🧑‍💻 [MCP GitHub-organisationen](https://github.com/modelcontextprotocol) –
  Open source-SDK'er, værktøjer og kodeeksempler
- 🌐 [MCP-fællesskabet](https://modelcontextprotocol.io/community/communication) –
  Deltag i diskussioner, og bidrag til fællesskabet
- 🔒 [MCP-sikkerhedsvejledning til Azure](https://microsoft.github.io/mcp-azure-security-guide/mcp/)
  Bedste praksis for sikkerhed og risikobegrænsning

## Fællesskab og support

### Få hjælp

- **Azure AI Discord**: [Deltag for at få eksperthjælp](https://discord.com/invite/ByRwuEEgH4)
- **MCP-fællesskabet**: [Deltag i bredere MCP-diskussioner](https://modelcontextprotocol.io/community/communication)

## Afslut forløbet

Efter gennemgangen skal du vælge en opgave, du vil forbedre med MCP, og identificere de
færrest mulige værktøjer og data, den kræver, og gennemgå deres tilladelser, før du forbinder
en server. Gå tilbage til [læreplanens startside](../README.md) for at genbesøge et emne eller
dele det, du har lært, med fællesskabet ovenfor.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->