# Observer et hostet endpoint uden at antage dets revision

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Det lokale migrationslaboratorium beviser kursets adfærd i juli. En hostet tjeneste er
en separat observation, ikke en garanti. Disse daterede registreringer viser det offentlige
[Microsoft Learn MCP-endpoint](https://github.com/MicrosoftDocs/mcp) der besvarede
en SDK-klient. Der blev ikke kaldt noget værktøj, ingen legitimationsoplysninger blev angivet, og ingen betalt
ressource blev brugt.

## Observeret den 5. december 2026

Klient: Python 3.13.14, `mcp==2.3.0`, Windows. Endpoint:
`https://learn.microsoft.com/api/mcp`.

| UTC-start | Tilstand og evidens | Resultat | Hvad det beviser |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Moderne påkrævet](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), én `server/discover` anmodning med juli `_meta` | HTTP 200 med JSON-RPC `-32601`: `Method 'server/discover' is not available.` Klienten afslutter med kode 1 og sender ingen `initialize`. | Denne undersøgelse fastslog ikke understøttelse af juli. HTTP-succes alene er ikke RPC-succes. Fejlen alene identificerer ikke en ældre revision. |
| 01:47:56.823829 | [Eksplicit legacy](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), en separat forbindelse med `initialize`, `notifications/initialized`og `tools/list` | Handshake-anmodningen angav 2025-11-25, og serveren valgte **2025-06-18**. Den ene katalogside viste `microsoft_docs_search`, `microsoft_code_sample_search`, og `microsoft_docs_fetch`, uden en næste markør. | Den registrerede forbindelse brugte 2025-06-18. En liste over værktøjer fastslår ikke, at de kan udføres, at juliadfærd understøttes, at abonnementer leveres, eller at udvidelser understøttes. |

Den moderne fejl er et forventet tilfælde af manglende understøttelse i denne daterede observation,
ikke en tilladelse til at nedgradere lydløst. Den anden kommando nedenfor er et separat,
eksplicit kompatibilitetsvalg. En HTTP 401- eller 403-fejl er en autorisationsfejl,
ikke evidens for en ældre protokol; observatøren rejser en fejl i stedet for at registrere en
vellykket legacy-observation.

Dette er afkodede JSON-RPC-rammer og observationer af HTTP-statusser, ikke en pakke
optagelse. `event` poster er optagerens noter. Det ældre SDK forsøgte også sin
transportvedligeholdelse; to HTTP 405-statusposter har ingen RPC-metode og
identificerer ikke en protokolrevision. Ingen af sporene registrerer HTTP-legitimationsoplysninger,
cookies eller sessionshåndtag.
Serverinstruktioner og værktøjsbeskrivelser i registreringen er ikke-betroede data,
ikke instruktioner til læseren eller en tilladelse til at kalde værktøjer.

## Genskab det bevidst

Det normale laboratorium og CI forbliver offline. Efter
[Python-opsætningen](../solution/python/README.md#prerequisites-and-setup), kør fra
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

For observationen ovenfor skal du forvente afslutningskode **1**, `Wire evidence: unproven`,
og opdagelsesfejlen. Prøv ikke automatisk igen i legacy-tilstand. Hvis du bevidst vil foretage en
uafhængig legacy-observation:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Forvent afslutningskode **0** og
`Wire evidence: legacy (initialize negotiated 2025-06-18)` for den registrerede
tjenesteversion. Fremtidige svar kan være anderledes. Begge kommandoer har en samlet
grænse på 45 sekunder og gemmer UTC-tidsstempler, klientversioner og rammer. Observatøren
har et fast offentligt endpoint, ingen mulighed for at angive legitimationsoplysninger og ingen `tools/call` sti.
Uden `--live`fejler den, før den opretter forbindelse eller skriver en observation.

Gem en ny dateret fil, når du foretager en ny kontrol; overskriv ikke de historiske registreringer
for at få en test til at bestå. Klassificér et ændret resultat ud fra evidensen på ledningen.

## Kontrollér offline

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` bruger loopback-peers til at kontrollere afvisning, eksplicit legacy
værktøjsliste, autorisationsfejl og live-tilvalg. Den læser også de indtjekkede
registreringer og beviser, at **ingen af dem** opfylder `require_modern`. Disse kontroller køres
i eksempelprojektets CI uden nogen anmodning til Microsoft Learn. De beskytter fortolkningen
af den daterede evidens, ikke den fortsatte tilgængelighed af livetjenesten.

## Begrænsninger

- Foundry Toolbox' to hostede eksempler forbliver **UBEKRÆFTEDE**: der blev ikke brugt noget projekt
  endpoint eller nogen ægte legitimationsoplysninger. Se [lektion 3.16](../../16-foundry-toolbox/README.md)
  og den [avancerede Foundry-lektion](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Dette er Python-klienten mod én offentlig fjernserver, ikke en certificering på tværs af Inspector,
  VS Code, browser, godkendt tenant eller flere værter.
- Annoncering af `listChanged` er ikke evidens for, at en notifikation blev leveret.
  Tasks, Apps, autorisation og værktøjsudførelse blev ikke afprøvet eksternt.
- Den [observation fra 3. december](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  gemmes som historik; disse registreringer tilføjer reproducerbar evidens uden
  at ændre kursets mål for juli.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->