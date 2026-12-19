# Test og fejlsøgning

Denne lektion retter sig mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug CPython **3.13.17**, **mcp 2.3.0**, og valgfri Inspector **2.18.0**.
Den [testmappe](../../../../11-MCPServerHandsOnLabs/solution/tests) er eksekverbar kildekode, ikke pseudokode.
Afsæt 45–90 minutter, eksklusive opsætning. Gennemfør
[værktøjsudvikling](../06-Tools/README.md) og
[offlineopsætning](../solution/README.md#run-without-external-services).
Kontrol af live-databasen og udbyderen kræver de valgfrie tjenester fra øvelse 04
og 07; du kan stadig gennemføre offlineforløbet uden dem.

## Læringsmål

- Implementer enheds- og integrationstestpakker.
- Vælg passende værktøjs-/databasetestgrænser.
- Fejlsøg protokol-, applikations-, database- og udbyderfejl.
- Valider ydeevnen under realistisk belastning.
- Overvåg resultater med handlingsrettet telemetri.
- Automatiser deterministiske kontroller i CI.

## Kør offline-testpakken

Fra `solution`, efter installation af `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Testfil | Dokumentation | Fastslår ikke |
| --- | --- | --- |
| `test_protocol.py` | Officiel klient i virkeligt miljø/serverrouting, alle værktøjer, deterministisk listerækkefølge, MRTR, validering, afviste lagre, afhængighedsfejl | Udførelse af databasepolitikker |
| `test_stdio.py` | Ægte JSON-RPC-underprocestransport, opdagelse, `resultType`versionsfejl, fejl ved manglende ressource, MRTR, stderr-logning uden protokollognotifikationer | HTTP-godkendelse eller værtsinteroperabilitet |
| `test_database.py` | Transaktionslokale indstillinger, parameterbinding, rollback/udgivelseskontrakt | RLS-håndhævelse i PostgreSQL |
| `test_embeddings.py` | Ægte HTTP-klient med injiceret transport, udrulnings-/indhold/og modtagerkontrakt, udbyderfejl | En live-anmodning til Foundry |
| `test_documents.py` | Aktuelle målsætninger, Python/SQL-syntaks, JSON-former, kildeuddrag, lokale links | Cloud/konfigurationens runtime-adfærd |
| `test_live_database.py` | RLS for reel begrænset rolle og genbrug af pool, når det er konfigureret | Cloud-HA eller produktionsskala |

Testfakes implementerer de eksterne repository-/udbydergrænseflader. Appen
indeholder ikke en mocktilstand eller et bypass-flag. Wire-testharnessen kører en testeksklusiv
kompositionsrod med samme værktøjsregistrering og ægte SDK.

## Undersøg adfærd med flere rundrejser

Den manuelle MRTR-test undersøger det mellemliggende `InputRequiredResult`, bekræfter
metode-/skemastrukturen og prøver igen med `ElicitResult`. Den prøver også et
svar fra et uautoriseret lager og afvisnings-/annulleringsudfald. JSON-RPC-testen
observerer det samme forløb over en ægte stdio-pipe.

Testklienten bruger den aktuelle tilstand og sender udtrykkeligt `server/discover`,
validerer og anvender svaret og kontrollerer den valgte protokolversion.
En regressionstest kører eksempelklientens indgangspunkt gennem ægte SDK-routing
og kræver en opdagelsesanmodning på trods af den syntetiske opdagelsescache i fast tilstand.
Den initialiserer ikke en ældre session eller udleder protokolunderstøttelse alene ud fra en pakke-
version.
`input_required` er et mellemliggende resultat, ikke en vellykket, fuldført rapport.

## Verificér PostgreSQL separat i et virkeligt miljø

Klargør og seed en dedikeret database som beskrevet i
[øvelse 04](../04-Database/README.md). Indstil `TEST_DATABASE_URL` til den begrænsede
runtime-loginbruger, og kør derefter:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Testen opretter eller sletter aldrig en database. Den nægter at betragte superbruger- eller
`BYPASSRLS` legitimationsoplysninger som gyldig dokumentation. Den bruger en pool med én forbindelse til
Seattle-/Redmond-totaler, kontrollerer afvisning uden kontekst, fremtvinger rollback og forsøger en forbudt skrivning.
Uden denne DSN springer pytest live-kontrollen over. Resten af testpakken fastslår ikke, at PostgreSQL håndhævede RLS. Brug en separat, seedet database, ikke produktionslegitimationsoplysninger.

Uden denne DSN springer pytest live-kontrollen over. Resten af testpakken fastslår ikke
at PostgreSQL håndhævede RLS. Brug en separat, seedet database, ikke
produktionslegitimationsoplysninger.

## Fejlsøg ved grænserne

Start med `test_protocol.py` for forretningsadfærd, derefter `test_stdio.py` for
serialisering/framing. Ved live-fejl skal du kontrollere databaseforbindelsen med det
begrænsede login, før du starter en MCP-vært. Verificér udbyderkonfigurationen
separat ved hjælp af godkendte værktøjer og anonymiserede logfiler.

Brug breakpoints i `operation`, repository-transaktionen og udbyder-
adapteren. Log værktøjsnavn, udfald og varighed, ikke inputværdier eller adgangstokens.
Sørg for, at stderr er synlig for operatøren; tilføj aldrig diagnostiske `print` kald til
stdio-serverens stdout.

Serveren logger via Pythons `logging` modul til stderr. MCP-protokollogning
er forældet fra 2026-07-28, så eksemplet kalder ikke SDK'ets
lognotifikationshjælper. Wire-testen kontrollerer, at en anmodning, der angiver
nøglen `io.modelcontextprotocol/logLevel` metadata, stadig ikke får nogen
`notifications/message`, at operatørens loglinje vises på stderr, og
at stdout forbliver ren JSON-RPC. Den kalder ikke den fjernede vedvarende
logniveau-metode. Kør testpakken med advarsler som fejl for at bevise, at appen ikke bruger
nogen forældet SDK-hjælper:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Design meningsfulde belastningstests

Ventetid er den tid, en anmodning tager. p95-ventetiden er den værdi, ved eller under
hvilken 95 % af de observerede anmodningsventetider ligger. Et CI- ((CI))
job kører automatisk kontroller ved ændringer.

Brug syntetiske data og separate belastningsidentiteter. Øg samtidigheden trinvist,
og fasthold et fast forespørgsels-/relevanskorpus. Mål p50-/p95-/og p99-ventetid, timeout-
rate, ventetid i poolen, database-CPU/I/O, udbyderbegrænsning og korrekthed på tværs af lagre.
Medtag korrekthed, annullering og udbyderfejl 429/5xx-fejl, kolde caches og én langsom forespørgsel, mens et andet lager er aktivt.
forespørgsel, mens et andet lager er aktivt.

Angiv datasættets størrelse, poolgrænser, indekskonfiguration, hardware/serviceniveau,
anmodningsmix og observeret varighed. En hurtig mocket værktøjsløkke er en routing-
mikrobenchmark, ikke et resultat for produktionsgennemløb eller tenantisolering.

## CI-kontrakt

CI bør bruge CPython 3.13.17, installere `solution/requirements-test.txt`, og køre
`python -m pytest -q` fra `solution`. Lad jobbet fejle ved en exitkode, der ikke er nul.
Der kræves ingen live-legitimationsoplysninger til standardkontroller. Begræns integrationslegitimationsoplysninger
til et beskyttet job, der tilvælges; eksponér dem ikke for ikke-betroet kode.

Container-builds, cloud-udrulning og brugergrænsefladeinteraktion er separate kontroller
snarere end antagelser, der følger med en grøn enhedstest.

## Afprøv

Indfør et forkert lager i en testanmodning og et fejlformet udbydersvar
i mocktransporten. Bekræft, at hver fejl opstår ved den forventede grænse.
Fjern derefter ændringerne, og kør igen. Skriv ned, hvilken dokumentation der skulle til
for at kontrollere hver ekstern afhængighed i et virkeligt miljø.

Kontrollér din forståelse: bestået `test_database.py` viser den mockede
transaktionskontrakt, ikke faktisk RLS-håndhævelse. Den konfigurerede live-database-
test er nødvendig for at kontrollere selve politikken.

## Det, du har lært

Tests fastslår kun egenskaber ved de grænser, de udfører.
[Forrige: semantisk søgning](../07-Semantic-Search/README.md) |
[Næste: VS Code-integration](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->