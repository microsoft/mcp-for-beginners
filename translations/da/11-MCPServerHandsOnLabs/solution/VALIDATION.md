# Valideringsdokumentation

Denne lektion retter sig mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Valideringsdato: **2026-12-03 UTC**. Miljø: Windows x64, isoleret
**CPython 3.13.17** virtuelt miljø, officiel **mcp 2.3.0**.

## Genskab kontrollerne

Kør fra `11-MCPServerHandsOnLabs/solution`, brug:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Det virtuelle miljø blev oprettet med den valgte CPython 3.13.17
fortolker. Afhængighederne blev installeret uden problemer med almindelig pip og
certifikatverifikation, efter at uv's TLS-håndtryk under pakkedownload mislykkedes.
Der blev ikke brugt globale pakker eller flag til at omgå TLS.

## Observerede resultater

| Kontrol | Resultat og afgrænsning |
| --- | --- |
| Gendannelse af afhængigheder | BESTÅET i et nyt isoleret miljø med de fastlåste krav |
| Standardsuiten for pytest | BESTÅET: **39 bestået, 1 sprunget over**, med advarsler behandlet som fejl (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); der er ingen advarsler om SDK-forældelse tilbage |
| Konsistens mellem afhængigheder | BESTÅET: `python -m pip check` rapporterer ingen ødelagte krav |
| Kompilering af Python | BESTÅET: kildetekst og test til runtime kompilerer |
| Lint af Markdown | BESTÅET: markdownlint-cli2 0.24.2, 17 Markdown-filer, nul problemer; lange tabel-/kodelinjer er undtaget af modulets afgrænsede konfiguration |
| PowerShell-eksempler | BESTÅET: alle PowerShell-kodeblokke blev parset med den oprindelige PowerShell-parser; eksterne kommandoer blev ikke udført alene, fordi de kunne parses |
| Værktøjsrouting med det officielle SDK | BESTÅET for alle fem værktøjer, begge søgetilstande, validering, afviste lagre, annullering og fejltilfælde med afhængigheder; eksplicit opdagelse via wire-protokollen validerer/serverens svar og bekræfter den valgte version |
| Stdio JSON-RPC | BESTÅET: opdagelse, påkrævede resultattyper, fejl ved ikke-understøttet version `-32022`, fejl ved manglende ressource `-32602`, MRTR, operatørlogning på stderr og ingen protokolnotifikation om logning, heller ikke når `logLevel` er angivet |
| Databaseafgrænsning | BESTÅET med injiceret pool: transaktionslokal lejerkontekst, bundne SQL-værdier, rollback/frigivelse ved fejl og annullering |
| Udbyderafgrænsning | BESTÅET med en ægte HTTP-klient og injiceret transport: implementering, omfang, anmodningstekst, vektorvalidering og redigerede fejl |
| Dokumenteksempler | Python-kildekodeuddrag og SQL/syntakskontrol/formkontroller køres i standardsuiten for pytest; dette er ikke udførelse mod eksterne tjenester |
| Inspector 2.17.0 | BESTÅET: moderne `tools/list` og `tools/call` for alle fem værktøjer mod den ægte stdio-app/router med eksterne afhængigheder kun til test |

Inspector blev bygget fra den officielle kildekode til udgivelse 2.17.0 på
`2069a1a4d8c777360621f4c90c04017012bd5fae`, med Node.js **26.14.0**.
Dette er **dokumentation for interoperabilitet med et kildekodebyg**, ikke en påstand om, at den
publicerede npm-artefakt blev installeret. CLI-kaldet brugte appens Python-
fortolker og
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, og
`--connect-timeout 15000`. Hvert værktøj blev derefter kaldt med `--method tools/call`,
sin `--tool-name`, og eksplicit `--tool-args-json`.

SDK'et markerer hjælperen til lognotifikationer som forældet (SEP-2577).
Applikationen kalder den ikke længere: rapportværktøjet logger et renset antal rækker
via Pythons `logging` modul til stderr. Før denne ændring
udsendte suiten fire `MCPDeprecationWarning` meddelelser fra kaldet til hjælperen; med
advarsler behandlet som fejl består den nu uden problemer. Stdio-wire-testen bekræfter
at der ikke `notifications/message` sendes, selv når en anmodning indeholder
`io.modelcontextprotocol/logLevel`, at stderr-linjen vises, og at der ikke findes nogen
vedvarende ændring af logniveauet.

### Ny validering af logningsændringen 2026-12-04

Suiten blev kørt igen 2026-12-04 UTC med CPython 3.13.17, og den fastlåste
`mcp 2.3.0`. `httpx2` blev opløst til **2.16.2** i stedet for den fastlåste
**2.17.0**: det tilgængelige pakkeindeks stoppede ved 2.16.2, og PyPI-filens
vært mislykkedes med TLS-håndtrykket fra den pågældende maskine. `mcp 2.3.0` kræver kun
`httpx2>=2.10.0`, men den præcise **fastlåsning til 2.17.0 er IKKE VERIFICERET** her. Der blev ikke brugt
flag til at omgå TLS eller globale installationer. Inspector blev **ikke** kørt igen for
denne logningsændring; Inspector-dokumentationen ovenfor er fra før ændringen.

## Regression i opdagelse med fast tilstand

SDK 2.3.0 forudindlæser syntetisk opdagelse for `Client(mode="2026-07-28")`;
`session.discover()` kan returnere den uden at sende en anmodning. Eksemplet og
protokoltestene kalder nu `send_discover("2026-07-28")`, validerer det rå svar
som `DiscoverResult`, anvender det og kontrollerer `session.protocol_version`.

Den nye regressionstest af eksemplets indgangspunkt fejlede med den oprindelige klient:
den registrerede ingen opdagelsesanmodning. Den består med den rettede klient via
ægte SDK-routing. Fokuserede kontroller af protokol, stdio og dokumentation gav
**24 bestået** (på det tidspunkt med fire advarsler fra SDK-loghjælperen, som siden er fjernet):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Hele suiten blev kørt igen med resultatet ovenfor. Den tidligere dokumentation fra Inspector
er stadig uafhængig; Inspector blev ikke kørt igen for denne rettelse af Python-klienten.

## Ikke verificeret, udtrykkeligt

- **Aktiv PostgreSQL/pgvector/RLS:** ingen konfigureret, præudfyldt testdatabase.
  `test_live_database.py` springes udtrykkeligt over uden `TEST_DATABASE_URL`.
  Mocks og SQL-parseren tæller ikke som dokumentation for RLS.
- **Foundry:** intet aktivt slutpunkt, ingen implementering eller Azure-legitimationsoplysninger; faktisk dataindlæsning,
  udbyderautorisation, lighedskvalitet, latenstid og kvoteadfærd er ikke verificeret.
- **VS Code:** ingen interaktion med skrivebordet eller test af interoperabilitet med en nøjagtig værtsversion.
- **Containere:** ingen Docker-build/kørsel eller validering af/basisafbildningens platform.
- **Cloud:** ingen Azure-implementering eller test af HTTP-autorisation-serverens/gateway,
  PostgreSQL HA-/failover, modtagelse i Application Insights eller måling af cloudomkostninger.
- **Belastning/sikkerhedskopi:** ingen benchmark i produktionsskala eller test af aktiv gendannelse/fra sikkerhedskopi.

Dette er eksterne accepttest med tydelige forudsætninger, ikke grunde
til at lade den kørbare MCP-app bruge en ældre protokol. Lektionens
[kilde-/kort](../README.md) skelner mellem implementering og vejledt
operatørarbejde.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->