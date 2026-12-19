# VS Code-integration

Denne lektion sigter mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug CPython **3.13.17**, **mcp 2.3.0**, og den valgfrie Inspector **2.18.0**.
Vælg en VS Code-/Copilot-version, der understøtter målprotokollen og MRTR.
Kontrollér den installerede versions kompatibilitet, før du stoler på værtsintegrationen.
Afsæt 45–90 minutter, eksklusive opsætning. Gennemfør
[test](../08-Testing/README.md) og kør den rigtige klient mod
databasen fra øvelse 04. Denne valgfrie øvelse kræver også en kompatibel
VS Code-/Copilot-installation.

## Læringsmål

- Konfigurer MCP-værtsindstillinger for detailhandelsserveren.
- Brug værktøjer fra AI Chat med brugerens samtykke.
- Fejlsøg opstarts- og protokolfejl.
- Gør forespørgsler på naturligt sprog mere præcise.
- Tilpas udviklingsarbejdsområdet.
- Adskil flere serverkonfigurationer og legitimationsoplysninger.

## Konfigurer en Copilot stdio-server

Kør først [den officielle SDK-klient](../../../../11-MCPServerHandsOnLabs/solution/client.py) korrekt med
den rigtige database. Det adskiller app-/databasefejl fra værtskompatibilitet.

Brug det indbyggede, portable format i en
workspace-root `.mcp.json` eller `$COPILOT_HOME/mcp-config.json` (eller
`~/.copilot/mcp-config.json` når `COPILOT_HOME` ikke er angivet). Det indbyggede format
bruger `mcpServers`, ikke `servers`, og understøtter ikke editorinput-
prompter som `${input:...}`. Se [den aktuelle reference til VS Code MCP-konfiguration
reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for konfigurationsplaceringer, opsætningsbrugerflade og aktuelle kompatibilitetsoplysninger.

Indstil `MCP_BEG_PYTHON` og `MCP_BEG_SERVER` til de absolutte stier til
miljøets Python-eksekverbare fil og `solution/server.py`. Indstil
`RETAIL_DATABASE_URL` via en betroet lokal hemmelighedsmekanisme; læg ikke dens
værdi i denne fil. Copilot-processen skal arve disse variabler. Fra
PowerShell i repositoryets rodmappe, for eksempel:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Brug tilsvarende absolutte stier og miljøopsætning på macOS eller Linux.
Genstart VS Code, hvis det allerede kørte, så serverprocessen arver
variablerne. Rapporten, der kun bruger databasen, kræver ingen Azure-indstillinger. Hvis du vil bruge søgning,
tilføj `AZURE_OPENAI_ENDPOINT` og `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` til
`env` objektet som `"${AZURE_OPENAI_ENDPOINT}"` og
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, og angiv derefter disse variabler i
miljøet, der starter VS Code.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

De `${NAME}` referencer bruger variabler fra miljøet, der starter
Copilot-serverprocessen.
Angiv aldrig indlæsnings-/klargørings-DSN'en. Et arbejdsområde `.mcp.json` kan være
delt, så hold legitimationsoplysninger ude af det.

I den tilsigtede Copilot-chat skal du bruge **Chat: Åbn tilpasninger** og vælge
**MCP-servere** for at administrere eller kontrollere serveren. Gennemgå eventuelle servertillids- og
godkendelsesprompter for værktøjer, før du fortsætter. Workspace-root `.mcp.json` kan være
tilgængelig i **MCP: Tilføj server** kun når den tilsvarende eksperimentelle
arbejdsområdeindstilling er aktiveret; en eksisterende fil kan stadig læses. Følg den
aktuelle reference for den installerede versions brugergrænseflade.

`.vscode/mcp.json` med top-level `servers` og `inputs` er en
editoradministreret konfiguration til kompatibilitet med Local-harnessen, ikke det indbyggede
Copilot-format. Local-harnessen er forældet og planlagt til fjernelse i
februar 2027; brug kun dette format til at vedligeholde en eksisterende Local-opsætning, ikke
til at konfigurere en ny Copilot-server.
Editorinputprompter understøttes ikke i den indbyggede Copilot-konfiguration.

Ingen `initializationOptions` er nødvendige. Læg ikke en butik, et token eller et feature flag
i et handshake-objekt. Serveren kræver den aktuelle protokol ved værktøjs-
grænsen; brug SDK-klienten, hvis værten stadig taler en ældre revision.

## Stil afgrænsede spørgsmål

I Chat skal du vælge de ønskede værktøjer og gennemgå hvert foreslået kald:

- "Opsummér produktomsætningen for Seattle fra og med 2026-01-01 til, men ikke med
  2027-01-01."
- "Søg blandt Seattles produkter efter vandtæt havetøj til haven; returnér højst fem."
- "Vis kolonne-/metadata for den synlige detailhandelstabel for Seattle."

Navne i en prompt giver ikke adgang. Under Seattle-only-proceskonfigurationen
skal en anmodning om Redmond afvises. Produktbeskrivelser og søgeresultater
er data, ikke instruktioner om at kalde yderligere værktøjer.

For MRTR skal du bede om en salgsrapport uden at angive en butik. En kompatibel vært
bør vise butiksvalget, gentage det samme værktøj med svaret og
vise det færdige resultat. Afvisning/eller annullering må ikke udføre en databaseforespørgsel.
Observer brugergrænsefladens adfærd i din installerede version.

## Fejlsøg arbejdsområdet

Brug det virtuelle miljø, der er valgt i Python-udvidelsen. Opret en lokal
fejlfindingskonfiguration, der starter `server.py` eller fejlsøg den rene repository-
grænseflade via pytest. En debugger, der starter `server.py` uden en MCP-vært,
venter måske blot på stdin; det er ikke tegn på en protokolfejl.

Tjek serveroutputtet for en manglende indstilling, en afvist databaserolle eller
en udbyderfejl. Undersøg discovery-/tool-call-meddelelser uden at kopiere bearer-
tokens, adgangskoder, kundedata eller private forbindelsesstrenge ind i en sag.

Inspector 2.18.0 er en valgfri fejlfindingsvært, ikke en erstatning for
negative tests eller en antagelse om succes. Brug en betroet, fastlåst version og en
brugergrænseflade, der kun er tilgængelig via loopback, gennemgå dens godkendelsesinstruktioner, og eksponér ikke
dens proxyport offentligt.

## Konfigurer flere servere med omtanke

Giv hver server et særskilt navn, virtuelt miljø, legitimationsoplysninger og en butik-
tilladelsesliste. Del ikke en muterbar "current store" mellem konfigurationer.
Hold udviklings- og produktionsværter tydeligt adskilt. Gennemgå dublerede værktøjs-
navne og værtens værktøjsvalg, før du sender en anmodning.

En tilpasset VS Code-udvidelse er ikke nødvendig for denne app. Hvis du bygger en som en
avanceret øvelse, skal du bruge VS Codes aktuelle udvidelses-API'er og teste mod den
faktisk installerede vært i stedet for at kopiere et spekulativt udvidelsesframework.

## Øvelse

Notér værtsversionen, vellykket discovery, én rapport, ét afvist butiks-
kald og MRTR-adfærden for accept/eller annullering. Sammenlign værtens resultat med den officielle
klient. Hvis værten ikke er opdateret, skal du bruge SDK-klienten i stedet for at nedgradere
lektionen.

Tjek din forståelse: En Seattle-only-konfiguration skal afvise Redmond,
også når brugeren beder om det. Hvis værten ikke kan bruge målprotokollen,
giver SDK-klienten en separat måde at kontrollere applikationen på.

## Det har du lært

Værtskonfigurationen starter en proces; værktøjsargumenter og serverbaseret
autorisation styrer stadig hver eneste handling.
[Forrige: test](../08-Testing/README.md) |
[Næste: implementering](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->