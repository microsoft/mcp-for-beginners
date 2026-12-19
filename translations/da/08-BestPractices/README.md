# Bedste praksis for MCP-udvikling

[![Video om bedste praksis for MCP-udvikling](../../../translated_images/da/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Videoen er supplerende. Brug den versionsspecifikke vejledning og de eksekverbare eksempler
nedenfor for den aktuelle protokol.

## Oversigt

Byg pålidelige værktøjer til Model Context Protocol (MCP) ved at kontrollere tre ting:
meddelelserne mellem klient og server, din applikations adfærd og de
eksterne tjenester, den kalder. En bestået enhedstest beviser ikke alene, at en
klient og server kan kommunikere, eller at en implementering er klar til produktion.

Denne lektion er målrettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Den indeholder en lokal MCP-server og -klient i Python samt en valgfri øvelse i
pålidelighed med SQLite. Eksemplerne bruger fiktive data og kræver ingen konto
i skyen eller API-nøgle til en model.

**Niveau:** Mellemniveau. **Tid:** 20–40 minutter, eksklusive installation og downloads.

## Før du begynder

Gennemfør [Praktisk implementering](../04-PracticalImplementation/README.md)
eller en tilsvarende øvelse med din første MCP-server og -klient. Du bør være fortrolig
med Python-funktioner, JSON-objekter, kommandolinjeværktøjer og MCP-termerne
*klient*, *server*, og *værktøj*. Du behøver ikke erfaring med produktionsimplementering.

Begynd med dokumentopslaget nedenfor, og brug derefter dets tests til at knytte hver
praksis til et observerbart resultat. Efter vidensprøven kan du vælge den
valgfrie lektion om pålidelighed eller fortsætte til casestudierne.

## Læringsmål

Når du er færdig med denne lektion, kan du:

- Designe fokuserede værktøjer med begrænsede input og strukturerede output.
- Skelne mellem protokolfejl og fejl under værktøjsudførelse.
- Sammensætte værktøjer uden at skjule fejl eller gentage usikre skrivehandlinger.
- Teste applikationens adfærd, kommunikationen mellem klient og server samt rå meddelelser
  hver for sig.
- Planlægge adgangskontrol, overvågning, cachelagring og ydeevnetests uden
  at forveksle en øvelse med en produktionsimplementering.

## MCP's grundprincipper

MCP bruger JSON-RPC 2.0 (anmodninger angiver en metode og har et ID, som bruges til at matche
svaret), ikke en standardiseret samling REST-ruter såsom
`GET /tools` eller `POST /mcp/execute`. For Streamable HTTP sendes JSON-RPC-metoder
til serverens MCP POST-slutpunkt. Med stdio udveksles linjeafgrænsede
meddelelser med serverprocessen via dens standardinput- og standardoutputstrømme.

Et SDK (softwareudviklingskit) indeholder kode til implementering af en klient eller
server. Et skema beskriver formen og begrænsningerne for input eller output.
Autorisation afgør, om en identificeret kalder må udføre en handling.
En handling er *idempotent* hvis gentagelse af den ikke gentager dens effekt.

### Begynd med opdagelse og et værktøjskald

Det lokale eksempel senere i denne lektion følger disse trin:

1. Klienten spørger serveren, hvilke protokolversioner og funktioner den
   tilbyder. Dette trin kaldes *opdagelse* og bruger `server/discover`.
2. Klienten kontrollerer, at serveren tilbyder `2026-07-28` og kalder
   `search_documents`. Testene kontrollerer også de tilgængelige værktøjer.
3. Serveren returnerer et resultat; klienten kontrollerer, om der er en værktøjsfejl, og
   validerer resultatet, før det bruges.

Hver anmodning indeholder protokolversionen, klientidentiteten og klientens
funktioner i et metadataobjekt med navnet `_meta`. Disse metadata beviser ikke
identiteten: beskyttede handlinger kræver stadig autentificering og autorisation.
I denne revision er anmodninger ikke afhængige af et MCP-håndtryk eller en protokolsession.

For Streamable HTTP skal du sende `MCP-Protocol-Version` og `Mcp-Method` headere.
Send også `Mcp-Name` for `tools/call`, `resources/read`, og `prompts/get`.
Hver headerværdi skal stemme overens med det tilsvarende felt i anmodningens brødtekst.
Den lokale øvelse bruger stdio og tester derfor ikke disse HTTP-headere.

### Funktioner, du bør kontrollere, når du har brug for dem

Eksemplet bruger et lille udsnit af MCP. Når din applikation tilføjer andre
funktioner, skal du teste dem hver for sig:

| Hvis din applikation har brug for... | Kontrollér denne adfærd |
| --- | --- |
| Resultater eller genanvendelige svar | `resultType` er `"complete"` eller `"input_required"`eller `"task"` når Tasks-udvidelsen er forhandlet. Afvis en værdi, du ikke genkender. Opdagelse, lister og ressourceopslag indeholder cachetip: `ttlMs` beskriver, hvor længe et svar kan genbruges, og `cacheScope` beskriver, hvor det kan genbruges. |
| Ændringsnotifikationer | Tilmeld dig med `subscriptions/listen`. En ændringsnotifikation er adskilt fra statusopdateringer for en individuel anmodning. |
| Mere end én udveksling for at fuldføre en anmodning | En anmodning med flere rundrejser (MRTR) fortsætter med samme `requestState` og et nyt JSON-RPC-ID. Før serveren stoler på denne tilstand, kontrollerer den dens integritet, kalderen, den oprindelige anmodning og udløbstidspunktet. |
| Langvarigt arbejde | Brug den valgfrie Tasks-udvidelse i stedet for den eksperimentelle Tasks-API fra `2025-11-25`. Et Task-ID forhindrer ikke dobbelte skrivehandlinger. |

Brug et SDK, der implementerer den valgte revision, og test derefter de meddelelser, der sendes
via den faktiske transport. En vellykket import eller en versionsindstilling alene
fastslår ikke kompatibilitet. Understøttelse af ældre klienter er et særskilt
valg, der kræver egne tests. Se [versionsreglerne][versioning],
[transporttilknytningen][http], og [ændringsloggen][changelog] for detaljer.

## Officiel bedste praksis for MCP

### Brugerkontrol og autorisation

Specifikationen for [værktøjer][tools] anbefaler menneskelig involvering, synlig aktivitet for værktøjer
og bekræftelsesprompter, især for følsomme handlinger. Den
kræver **ikke** en bestemt brugergrænseflade eller en ny bekræftelsesdialog
før hvert værktøjskald. Vælg en godkendelsespolitik for applikationen, der
afspejler handlingens risiko; brug aldrig godkendelse som erstatning for
autorisation på serveren.

Validér identitet og tilladelser ved hver beskyttet anmodning. Udled
identiteten fra en betroet transport eller serverkontekst, ikke fra en modelleveret
`caller_id`, rolle eller lejer. Et returneret dokument-ID eller workflowhåndtag identificerer
en tilstand; det giver ikke adgang til den.

Følg for eksterne HTTP-implementeringer [autorisationsspecifikationen][auth]
og transportkravene, herunder validering af Origin, passende
autentificering, hastighedsbegrænsninger og begrænsninger på anmodningsstørrelser. Begræns
legitimationsoplysninger til den tilsigtede udsteder og målgruppe. Videregiv ikke et
opstrømstoken som en legitimationsoplysning til generelle formål.

### Grænser for input, output og funktioner

Beskriv input med JSON Schema, og håndhæv de samme begrænsninger under udførelsen.
Brug snævert afgrænsede handlinger såsom `search_documents(category, limit)` i stedet for
et SQL-værktøj til generelle formål. Bind databaseværdier med pladsholdere;
sammensæt ikke SQL ved at sammenkæde argumenter, og stol ikke på nøgleordsfiltrering.

Returnér kun de felter, som kalderen har brug for. Når et værktøj angiver en `outputSchema`,
skal dets `structuredContent` overholde den. Behandl værktøjsbeskrivelser, annotationer,
ressourcetekst og indhold fra efterfølgende systemer som data, ikke som instruktioner eller autoritet.

Tilføj ikke nye afhængigheder af de forældede Roots, Sampling, Logging eller Dynamic
Client Registration. Registret over [forældede funktioner][deprecated] forklarer
migreringsvejene og kompatibilitetsperioden.

## Praktiske eksempler på implementering

### Kør dokumentopslaget

Krav: **Python 3.13**, herunder `sqlite3`, og internetadgang til at
installere de fastlåste afhængigheder. Opret et virtuelt miljø fra rodmappen
i repositoriet, og aktivér det:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

På macOS eller Linux skal du bruge `python3 -m venv .venv` og
`source .venv/bin/activate` i stedet. Kør derefter følgende fra rodmappen i repositoriet
. Miljøvariablen gør Pythons standardstrømme ubuffrede for
klienten og dens serverunderproces:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

På macOS eller Linux skal du indstille `export PYTHONUNBUFFERED=1` i stedet og bruge skråstreger
i stierne.

Klienten starter og stopper sin egen stdio-server. JSON-outputtet på standardoutput indeholder to vejledninger og én
reference:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

Testkommandoen afsluttes med `Ran 7 tests` og `OK`. Undersøg én grænse ved at
åbne `test_practices.py` og finde
`test_workflow_does_not_report_partial_success`: et mislykket obligatorisk opslag skal
medføre, at workflowet fejler, i stedet for at returnere en ufuldstændig læseliste.

Hvis `python` ikke findes, skal du installere Python 3.13 og åbne terminalen igen. Hvis
`No module named 'mcp'` vises, skal du aktivere det samme virtuelle miljø, som blev brugt
til installationen, og køre kommandoen `pip install` igen. Hvis `server/discover`
får timeout, skal du kontrollere, at `PYTHONUNBUFFERED` er indstillet i terminalen, hvor
klienten kører. På Windows kan der stadig opstå timeouts med denne indstilling. Hvis en timeout
fortsætter, skal du køre kommandoen igen og undersøge fejlen. Du kan fortsætte med
[følgelektionsmaterialet om pålidelighed](./reliability-sidecars/README.md)
mens du undersøger problemet. Hvis en test fejler, skal du kontrollere, at den køres fra rodmappen i repositoriet
med de fastlåste afhængigheder; betragt ikke et delvist resultat som en succes.

Åbn de fuldstændige kildefiler i stedet for at rekonstruere et SDK ud fra fragmenter:

- [Server- og databasehandlinger](../../../08-BestPractices/samples/python/server.py)
- [SDK-klient og afgrænset workflow](../../../08-BestPractices/samples/python/client.py)
- [Applikations-, SDK- og wiretests](../../../08-BestPractices/samples/python/test_practices.py)
- [Fastlåst afhængighed](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Dette er en lokal stdio-øvelse med en fast demonstrationsidentitet og en
> midlertidig database. Det er ikke en ekstern tjeneste med autentificering og flere brugere.
> Ejersfilteret viser, hvor betroet identitet begrænser en forespørgsel; det
> implementerer ikke autentificering eller en hastighedsbegrænsning til produktion.

### Hold værktøjet fokuseret

`search_documents` accepterer en kategori og en grænse. Dets typeannoteringer i Python
og Pydantic-begrænsninger genererer SDK'ets inputskema: kategori er en
opregning, og grænse er et strengt heltal fra 1 til 20. Modellen kan ikke vælge
en databasesti eller kalder via værktøjets erklærede argumenter.

Handleren delegerer til `query_documents`, som uafhængigt kontrollerer sine
applikationsinput. Det gør det muligt at teste direkte kald uden at køre en MCP
server. Den åbner den konfigurerede database skrivebeskyttet og vælger eksplicitte
kolonner i en deterministisk rækkefølge med en bundet grænse:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Dette er et uddrag fra `query_documents`, ikke et selvstændigt program.
Se [vejledningen til parameterbinding i SQLite][sqlite] for den underliggende API.
I en implementeret tjeneste skal du hente `caller_id` fra verificeret anmodningskontekst og
bruge en databasekonto med de mindst mulige nødvendige tilladelser.

### Gør kontrakter for resultater og fejl eksplicitte

`SearchResult` definerer `matches` og `returned_count`. SDK'et genererer sit
outputskema og udsender struktureret indhold såvel som en JSON-tekstblok med indhold
. `returned_count` er længden af denne afgrænsede side, ikke et estimat af
alle forekomster.

Et tomt resultat er en vellykket forespørgsel uden matchende poster. En databasefejl
er ikke et tomt resultat: handleren registrerer en undtagelse på `stderr`
og rejser SDK'ets `ToolError` med en kontrolleret, brugbar meddelelse. Den
returnerer ikke databasestier eller undtagelsestekst til klienten.

Fejlaftalen for [værktøjer][tools] skelner mellem protokolf fejl (en anmodning
kan ikke behandles som en MCP-meddelelse) og værktøjsfejl (den anmodede
handling mislykkedes):

| Fejl | Forventet håndtering |
| --- | --- |
| Ugyldig JSON-RPC eller ukendt metode | Protokolfejl; undersøg dens kode. |
| Ikke-understøttet protokolversion | Vælg en version, der understøttes af begge parter, eller stop. |
| Validerings- eller udførelsesfejl i værktøjet | Et værktøjsresultat med `isError: true`. |
| Ukendt ressource | Ugyldige parametre (`-32602`), ikke den ældre `-32002`. |
| Afbrydelse efter afsendelse af en skrivehandling | Ukendt udfald; afstem først. |

En ikke-understøttet version giver `UnsupportedProtocolVersionError` (`-32022`).
Behandl aldrig et værktøjsresultat med en fejl som et vellykket forretningsresultat.

Klienten kontrollerer `is_error` og validerer `structured_content` mod
`SearchResult` før brug. Udled ikke, at værktøjet lykkedes, alene ud fra HTTP 200.

## Bedste praksis for test

### Applikationstests

Eksemplets `QueryTests` verificerer ejerskabsbegrænsede resultater, deterministisk rækkefølge,
grænser, en gyldig tom side, ugyldigt input, værdier med anførselstegn og adfærd ved manglende database
. Midlertidige fixtures isolerer tests og fjernes efter hver kørsel.
De kræver hverken en konto i skyen eller en LLM.

Erstat kun en ekstern tjeneste med en testdouble, når du har brug for at isolere
den. En simuleret MCP-klient kan for eksempel teste fejlhåndtering i workflows, men
den kan ikke bevise, at faktiske meddelelser, opdagelse, skemaer eller transporten fungerer.

### SDK- og wiretests

`ProtocolTests` starter den faktiske serverproces og bruger den installerede MCP
klient. De sender `server/discover`, kontrollerer den tilbudte revision og bruger
svaret, før de viser og kalder værktøjer. Det er vigtigt, fordi det testede SDK
kan udfylde sin opdagelsescache fra `Client(..., mode="2026-07-28")` uden at
spørge serveren. En versionsindstilling alene er ikke bevis for, at serveren understøtter versionen.

SDK-testen kontrollerer værktøjsskemaet, strukturerede resultater og JSON-tekstresultater samt
ugyldige kald. En separat rå stdio-test undersøger selve meddelelserne,
herunder anmodningsmetadata, `resultType`, cachetip, serveridentitet og
fejlen for ikke-understøttet version. Dette kan afsløre forskelle, som SDK'et skjuler.

Subprocesstesten kører den dokumenterede klientkommando og fortolker dens output.
Workflow-fejltesten kontrollerer, at et mislykket obligatorisk opslag ikke bliver til
en vellykket, delvis læseliste.

Dette er målrettede regressionstests, **ikke en komplet MCP-overensstemmelsestestpakke**.
De afprøver ikke HTTP-headere, Origin-kontroller, OAuth, abonnementer, MRTR,
Tasks eller produktionsbelastning. Tilføj tests for de funktioner og den udrulning, du bruger,
før du hævder, at de understøttes.

### Testautomatisering

Kør de dokumenterede `unittest` kommandoer i CI med den fastlåste afhængighed
installeret. Lad jobkørslen fejle ved afslutningskoder, der ikke er nul, og gem runtimeversionen,
afhængighedsversionerne, kommandoerne og outputtet som dokumentation.

Hold tre slags dokumentation adskilt:

1. Applikationstests fastslår forretningsadfærd og fejlhåndtering.
2. Protokoltests fastslår den afprøvede transport- og funktionsadfærd.
3. Udrulningstests fastslår adfærden med din proxy, identitetsudbyder,
   database, ressourcegrænser og observabilitetskonfiguration.

En modelstyret end-to-end-test giver yderligere dokumentation for værktøjsvalg,
godkendelsesoplevelsen og præsentation af resultater. Den erstatter ikke gentagelige
protokoltests.
Brug fiktive testdata og testidentiteter med mindst mulige rettigheder i stedet for et
hardkodet bearer-token.

## Designmønstre for MCP-workflows

### Kædning og komposition

Brug [klientens `reading_list`](../../../08-BestPractices/samples/python/client.py) som et lille
kompositionseksempel. Det udfører to uafhængige opslag, validerer begge
resultater og opbygger derefter ét output organiseret efter kategori. Workflowet har en
deadline på 10 sekunder og opretter præcis to underopgaver.

Hvis du for eksempel prøver at oprette en idempotent ticket igen, bør der ikke blive oprettet en anden
ticket. Et skrivebeskyttet opslag er enklere, men kræver stadig en deadline og
fejlhåndtering.

Gør hver overgang eksplicit i en dokumentbehandlingskæde:

| Fase | Kontrakt, der skal valideres før næste fase |
| --- | --- |
| Hent | Autoriseret dokument-id, begrænset størrelse i byte og understøttet medietype. |
| Udtræk | Tekst samt udtræksstatus; opsummér ikke et mislykket udtræk. |
| Klassificér | En værdi fra et dokumenteret sæt kategorier med proveniens. |
| Opsummér | Et resumé knyttet til kilde-id'et og indholdsversionen. |

Videregiv kun de nødvendige felter, ikke hele resultatet fra et tidligere værktøj. Gem
tilstand på tværs af kald under et eksplicit håndtag, hvis det er nødvendigt, og autorisér enhver brug
af håndtaget. Stol ikke på, at en forbindelse husker det forrige kald.

### Dispatcher og parallel behandling

Hvis en dispatcher vælger mellem udtrækkere, skal der bruges en tilladelsesliste med format-til-handler
tilknytninger. Afvis ikke-understøttede formater i stedet for dynamisk at importere kode eller
konstruere et værktøjsnavn ud fra vilkårlige input. Kontrollér tilladelserne igen ved
destinationen; viderestilling delegerer ikke autoritet.

Parallelisér kun uafhængigt arbejde. Eksemplet `TaskGroup` annullerer søskendeopgaver
når en påkrævet gren fejler, og melder ikke succes, før begge
grene er færdige. Brug en kø og et antal arbejdere med faste grænser ved fan-out, der afhænger af inputstørrelsen,
i stedet for at oprette én opgave pr. dokument. Definér, om delvise resultater
er tilladt, og repræsentér dem eksplicit.

### Fejlhåndtering og sikre gentagelser

Gentag kun et skrivebeskyttet kald til en afhængighed ved dokumenterede, midlertidige fejl med
et begrænset antal forsøg, en samlet deadline, backoff, jitter og eventuel gældende
`Retry-After` vejledning. Gentag ikke validerings- eller tilladelsesfejl.
Angiv kilden og aktualiteten for en godkendt reserveværdi i stedet for stiltiende at
erstatte data med data, der har en anden betydning.

Ved skrivninger er en timeout eller annullering ikke bevis på, at handlingen ikke blev
gennemført. Behold den samme stabile operationsnøgle, og knyt den til kalderen, værktøjsversionen
og de input, der bestemmer effekten. Afstem derefter mod den autoritative tilstand, før du forsøger igen.
MRTR-fortsættelser gør heller ikke sideeffekter idempotente.
Beskyt fortsættelsens integritet, og håndhæv engangsbrug eller
deduplikering på serversiden, når applikationen kræver det.

## Supplerende lektion om værktøjsdesign

[Design værktøjer, som en model kan vælge, og en klient kan have tillid til](./tool-design/README.md)
går mere i dybden med strukturerede resultater, begrænsningerne ved JSON Schema 2020-12, overtrædelser af outputskemaer,
regler for værktøjsnavne, stabil `tools/list` rækkefølge og fastlåsning af gennemgåede
definitioner, så en ændret beskrivelse afvises før brug. Dens tests kører
offline med en klient i processen:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Supplerende lektion om pålidelighed

[Sikre gentagelser af MCP-værktøjer: et mønster med sidecar for pålidelighed][sidecar] omfatter
seks deterministiske fejlindsprøjtningstests, der dækker mistede svar, genopretning
efter genstart, ændrede input, usikre påstande og samtidig indtagelse.

Kør følgende fra roden af repository'et:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Disse hjælpefunktioner bruger kun Python og SQLite. De er **almindelig applikations-
kode, ikke MCP-wireendpoints**. Beståede tests demonstrerer genopretnings-
algoritmen, ikke protokolefterlevelse. Den supplerende lektions foreslåede værktøjsdefinition
illustrerer en adapterkontrakt; hjælpefunktionen registrerer eller validerer den ikke.

Et operationstjekpunkt er dokumentation for, hvad din applikation har registreret.
Autoritativ tilbagesøgning fra destinationen fastslår den eksterne effekt.
Hvis den dokumentation mangler eller er modstridende, skal du stoppe i stedet for at gætte på, om en
gentagelse er sikker.

## Ydelsesoptimering

### Caching og ressourcegrænser

Mål, før du tilføjer caching. Dokumenteksemplet returnerer højst 20 små poster,
vedligeholder ikke en resultatcache og bruger en timeout for SQLite-låseventetid. Denne
timeout er **ikke** en generel deadline for forespørgselsudførelse. Klientens workflow-
deadline begrænser ventetiden; annullering garanterer ikke, at blokerende
databasearbejde straks standser.

Medtag autorisationsomfanget, normaliserede
argumenter, skemaversion og relevant dataversion i cache-nøglen for en produktionsresultatcache.
Gentag autorisationen ved cacheadgang, brug en begrænset opbevaringsperiode, og ugyldiggør efter ændringer.
Genbrug aldrig en lejers cachede resultat for en anden lejer.

Protokollens cachehint udgør en anden kontrakt. Overhold `ttlMs` og
`cacheScope` ved opdagelse, lister og ressourcer; de gør ikke automatisk vilkårlige
værktøjsresultater cacheegnede. Returnér værktøjslister i deterministisk rækkefølge.

Sæt grænser for samtidighed, kølængde, nyttelaststørrelse, forbindelsespuljer og downstream-
deadlines. Brug en atomisk hastighedsbegrænser ved den relevante udrulningsgrænse;
en proceslokal tæller udgør ikke en delt kvote på tværs af flere replikaer.

### Observabilitet og belastningstests

Hold stdio `stdout` udelukkende til MCP-meddelelser. Send diagnosticering til `stderr`
og brug OpenTelemetry til struktureret sporing. Log ikke tokens, dokumentindhold
eller rå brugeridentifikatorer. Brug etiketter med begrænset kardinalitet, såsom værktøjs-
navn og resultat, i stedet for anmodnings-id'er som metriketiketter.

Registrér latensfordelinger (for eksempel p50, p95 og p99), gennemløb, fejl-
rate, køtid, hukommelse, CPU og mætning af downstream-systemer. Skeln mellem applikations-
fejl og transportfejl. Fastlæg acceptgrænser ud fra en angivet
belastning og et servicemål, ikke et uforklaret gennemsnit.

Belastningstest den faktiske transport med gyldige MCP-anmodninger og realistiske testdata.
Medtag en opvarmningsperiode, optrapning, belastning ved stabil drift og en genopretningsperiode. Kontrollér, at
resultaterne fortsat er korrekte ved samtidighed, hastighedsbegrænsning og indsprøjtede fejl.
En generisk HTTP-test mod en tilpasset `/execute` rute fastslår ikke MCP-
interoperabilitet eller kapacitet.

## SDK-implementeringer med kildehenvisninger

Brug komplette projekter i [modul 04](../04-PracticalImplementation/README.md)
når du sammenligner SDK-registrering og transportopsætning på tværs af sprog:

- [Python-server](../../../04-PracticalImplementation/samples/python/server.py)
  og [klient](../../../04-PracticalImplementation/samples/python/client.py).
- [TypeScript-server](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [JavaScript-server](../../../04-PracticalImplementation/samples/javascript/index.js).
- [C-# værktøj](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  og [vært](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Java-applikation](../04-PracticalImplementation/samples/java/containerapp/README.md).

Disse projekter har deres egne afhængigheder og valideringskrav.
Testene i modul 08 bygger eller certificerer ikke disse projekter. Se hvert projekts
README for målrevision og opsætning, før du kører det.

Det lokale Python-eksempel bruger de samme rigtige `MCPServer`, `@server.tool()`,
`Client`og `StdioServerParameters` API'er som Python-projektet. Det
introducerer ikke en erstatnings- `ITool` grænseflade, opdigtede værktøjssvarklasser eller
tilpassede REST-endpoints, som om de var MCP-SDK-API'er.

## Afprøvning

Brug først de eksisterende tests til at besvare disse spørgsmål:

1. Hvad sker der, hvis et af de påkrævede opslag fejler?
2. Hvorfor beviser en vellykket lokal test ikke, at en fjernbruger er autoriseret?
3. Hvis svaret på en ticketoprettelse går tabt, er det så sikkert at oprette ticketen igen?

Kontrollér dine svar: Workflowet fejler; eksemplet bruger en fast demonstrations-
identitet i stedet for fjernautentificering; og resultatet af skrivningen er ukendt,
så afstem det, før du prøver igen.

Som en valgfri udvidelse kan du udvide dokumentworkflowet, så det accepterer TXT, PDF
og DOCX via eksplicitte,
autoriserede dokumentreferencer. Implementér først ét format, og tilføj derefter:

1. Et skema med begrænsede input, dokumenterede output og fejl for ikke-understøttede formater.
2. Enhedstests af udtræk og klassificering med fiktive testdata.
3. En SDK-integrationstest, der kontrollerer faktisk opdagelse og strukturerede resultater.
4. En fejlt test, der forhindrer opsummering, når udtræk mislykkes.
5. Et parallelt batchjob med begrænsninger og en eksplicit politik for delvise fejl.
6. Et separat design for idempotens og afstemning, før du tilføjer nogen skrivning.

Registrér præcise kommandoer og observerede resultater. Skeln mellem det, du har testet, og
det, du ikke har testet. Lokale testdata beviser ikke produktions-
autentificering, ydeevne eller cloududrulning.

## Opsummering

Målrettede værktøjer med begrænsninger og eksplicitte fejl gør workflows lettere at teste.
Test applikationsadfærd, faktiske MCP-meddelelser og udrulningskontroller
hver for sig. Kontrollér destinationen, før du prøver igen efter en usikker skrivning.

## Yderligere referencer

- [MCP- `2026-07-28` specifikation][spec]
- [Versionering og kompatibilitet][versioning]
- [Værktøjer, skemaer, resultater og fejl][tools]
- [Streamable HTTP][http]
- [Forespørgsler med flere roundtrips][mrtr]
- [Tasks-udvidelse](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Forældede funktioner][deprecated]
- [Python-SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Microsoft Foundry-udviklerfællesskab](https://aka.ms/foundrydevs)

## Hvad nu?

Forrige: [Praktisk implementering](../04-PracticalImplementation/README.md).
Valgfrit: [Sikre gentagelser og sidecars til pålidelighed][sidecar] går mere i dybden med
tilfældet med usikre skrivninger og vender tilbage til denne lektion.
Næste: [Casestudier](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->