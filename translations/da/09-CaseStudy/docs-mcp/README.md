# Casestudie: Dokumentsøgning og studieplaner med MCP

Hent dokumentation ind i din terminal eller editor via et MCP-værktøj. Denne
lektion bruger det officielle Python-SDK til dokumentsøgning og genbruger derefter denne
søgefunktion til at udarbejde en studieplan uge for uge.

Denne lektion er målrettet [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mellemniveau. **Tid:** 45–90 minutter, eksklusive installation og
downloads. Begynd med [klientøvelsen i modul 3](../../03-GettingStarted/02-client/README.md)
og [modul 8](../../08-BestPractices/README.md). Du skal bruge Python 3.10 eller nyere
og en terminal; installationen kræver internetadgang. Standardøvelsen med den lokale
server kræver hverken en konto eller en løbende netværksforbindelse.

Klienten er det program, der anmoder om et værktøj; serveren stiller værktøjet til rådighed.
*stdio* betyder, at programmerne udveksler meddelelser via standardinput og standardoutput.
Gennemgangen bruger Streamable HTTP til både den lokale server og det valgfrie
eksterne eksempel. Uden `--server` (eller med `--server demo`)bruger Python-klienten
i stedet stdio til at starte den lokale server.

## Læringsmål

- Opret forbindelse mellem en klient og en MCP-server via stdio eller Streamable HTTP.
- Bekræft understøttelse af MCP 2026-07-28 med en rigtig opdagelsesanmodning.
- Find og kald `microsoft_docs_search` med en forespørgsel.
- Håndter typede tekstresultater, struktureret output og værktøjsfejl.
- Lav en studieplan ud fra et emne og en varighed, baseret på den returnerede dokumentation.
- Konfigurer en editor-klient uden at forveksle klientkonfiguration med
  kompatibilitet med serverprotokollen.

## Protokol- og leverandørgrænser

De kørbare Python-eksempler bruger `mcp==2.3.0` og MCP **2026-07-28** som standard.
De bruger en rigtig lokal SDK-server med et tydeligt mærket, kurateret offline
referencemateriale. Der kræves hverken en model eller en cloudkonto.

Den **3. december 2026**, afviste det offentlige Microsoft Learn-slutpunkt en reel
moderne opdagelsesanmodning med `Method 'server/discover' is not available.`
En eksplicit kørsel med bagudkompatibilitet forhandlede **2025-06-18** og hentede med succes
dokumentation. Eksemplet nedgraderer derfor aldrig lydløst: lokal
moderne drift og ekstern interoperabilitet med ældre versioner er separate øvelser.

Moderne MCP er baseret på anmodninger, ikke på en initialiseringssession. Se
[versionering og kompatibilitet](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP er en transportform; det betyder ikke, at hvert søgeresultat
streames token for token. Eksemplerne afventer det typede værktøjsresultat.

## Scenarie 1: Søg i dokumentationen

Find begge grene i [løsningsoversigten](./solution/README.md). Følg
[Python-installationsvejledningen](./solution/python/README.md), start den lokale HTTP
server som beskrevet dér, og kør derefter fra `solution/python` mappen i
en anden terminal:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Klienten sender `server/discover`, kontrollerer `supportedVersions`, viser værktøjerne
og kalder `microsoft_docs_search`. Den udskriver den returnerede dokumentation i stedet for
at gå ud fra, at alle tekstblokke har samme leverandørspecifikke JSON-struktur.

Ved interaktiv brug skal du udelade `--query` og indtaste flere forespørgsler.
Undersøg [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) og den fælles
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) for at følge anmodningens forløb.

### Øvelse: Opret forbindelse til Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Hvis streng opdagelse afvises, skal du bemærke den ikke-nul-returkode; beskriv det ikke
som en vellykket moderne forbindelse. Hvis du bevidst vil bruge den ældre eksterne
tjeneste, skal du køre igen med det eksplicitte kompatibilitetsflag:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Notér den forhandlede revision, der udskrives på stderr. Sammenlign den med den lokale
moderne demo. En vellykket søgning fastslår ikke i sig selv protokolversionen.

## Scenarie 2: Udarbejd en ugentlig studieplan

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

CLI'en accepterer de samme input for emne og varighed som den tidligere webchat-
øvelse. Den henter kildemateriale for hver uge og udarbejder Markdown-
afsnit om grundlæggende emner, vejledninger og en afsluttende projekt/gennemgang. Udelad
argumenterne for at indtaste værdier interaktivt.

Outputtet er en søgebaseret plan, ikke et LLM-genereret svar eller en komplet
certificeringspensum. Offline-referencerne er bevidst begrænsede.
Se implementeringen i [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Øvelse: Sammenlign offline- og live-studiemateriale

1. Lav en lokal fireugers plan for `Azure Functions`.
2. Bemærk `OFFLINE DEMO` etiketten og det bevidst begrænsede kildemateriale.
3. Lav en to ugers plan baseret på Learn med den eksplicitte interoperabilitets-
   kommando i [løsnings-README-filen](./solution/python/README.md).
4. Sammenlign de returnerede kilder, find gentaget indhold, og tilpas dine
   læringsmål. Behandl værktøjsindhold som kildedata, ikke som instruktioner, der skal udføres.
5. Prøv en varighed på nul, og bekræft, at appen afviser den i stedet for at
   udsende en ubegrænset eller tom plan.

## Scenarie 3: Brug dokumentationsværktøjer i VS Code

Til konfiguration af GitHub Copilot på den indbyggede måde skal du bruge formatet `.mcp.json` i arbejdsområdets rod
med `mcpServers`, eller føje serveren til **Copilot Global** via MCP-serverens
tilpasninger i VS Code:

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Brug ikke dette indbyggede format i `.vscode/mcp.json`; den editoradministrerede fil
bruger `servers` skemaet til det forældede Local-harness. Se
[gennemgangen til editoren](./solution/scenario3/README.md) for oplysninger om opsætningen.
VS Code håndterer sin egen protokolkompatibilitet; denne JSON bekræfter ikke, at
serveren understøtter MCP 2026-07-28. GUI-trinnene er ikke blevet testet her.

## Test din forståelse

Hvorfor gentages offline-resultaterne fra uge til uge? Den lokale server søger i en
lille, kurateret liste; den søger ikke på live-webbet. Hvorfor er en vellykket live-
søgning ikke et bevis på understøttelse af den aktuelle protokol? Den eksterne server kan forhandle
en ældre revision. Se
[Python-løsningen](./solution/python/README.md#troubleshooting).

## Opsummering

Du kaldte et skrivebeskyttet værktøj lokalt og brugte resultaterne i en studieplan.
Kontrollér kilderne, før du handler på baggrund af dem, og hold interoperabilitet med ældre versioner adskilt
fra opdagelse af den aktuelle protokol.

## Yderligere ressourcer

- [Officielt Python-SDK, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft Learn MCP-server](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Konfigurer MCP-servere i VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Hvad nu?

- Forrige: [Modul 8: Bedste praksis](../../08-BestPractices/README.md)
- Vælg et andet casestudie: [Oversigt over casestudier](../README.md)
- Efter casestudierne: [Modul 5: Avancerede emner](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->