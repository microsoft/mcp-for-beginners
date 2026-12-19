# Paginering og store resultatsæt

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mellemniveau. **Anslået tid:** 45–90 minutter, eksklusive opsætning
og downloads. Brug CPython `3.13.17` og det officielle `mcp` SDK `2.3.0`.

Før du begynder, skal du gennemføre [praktisk implementering](../README.md) eller være
fortrolig med at køre en Python-klient og -server via standard input/output
(`stdio`). En cursor er et bogmærke fra serveren til den næste side; en
uigennemsigtig cursor er en, som klienten behandler som en ufortolket værdi.

Lær at returnere afgrænsede sider, videreføre en uigennemsigtig cursor, bevare en stabil sortering
og afvise ugyldige cursors. Den kørbare
[server](../../../../04-PracticalImplementation/pagination/server.py) og [klient](../../../../04-PracticalImplementation/pagination/client.py) bruger det officielle SDK.

## Hvorfor paginere?

Hvis du returnerer en hel database eller mappe, kan det opbruge hukommelsen, forsinke det første
nyttige svar og overskride klientens kontekst- eller anmodningsbudget. Hent og
behandl én afgrænset side ad gangen.

MCP understøtter cursor-paginering på `tools/list`, `resources/list`,
`prompts/list`, og `resources/templates/list`. En side indeholder poster og,
hvis der findes endnu en side, `nextCursor`. Klienten sender præcis denne værdi som
`cursor` i den næste forespørgsel. En udeladt eller null `nextCursor` afslutter gennemgangen.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Kør det komplette eksempel

Brug Python fra denne mappe `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Klienten starter sin egen underproces og udskriver navnene på alle tolv elementer som JSON.
Testpakken dækker dette katalog, en fixture med tom cursor, cache-øvelsen
og det praktiske Python-eksempel.
Se efter `"items": ["Item 001", ... "Item 012"]` og
`"supported_versions"` med indholdet `2026-07-28`. Den nøjagtige JSON udskrives på
én linje. Tryk på Ctrl+C for at stoppe før tid.

Hvis PowerShell blokerer aktivering, kan du i stedet bruge fortolkeren direkte:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
derefter `.\.venv\Scripts\python.exe client.py` og
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` efter
installationen. Hvis en import mislykkes, skal du kontrollere, at installationskommandoen lykkedes
i det aktive miljø.

**Fejlfinding i Windows:** Opdagelse kan få timeout, selv med
`PYTHONUNBUFFERED=1`. Hvis klienten eller testene får timeout, mens de venter på
`server/discover`, skal du kontrollere dine versioner af Python og `mcp` , registrere fejlen
og ikke gå ud fra, at kataloget blev gennemgået.

Kataloget er offentligt, uforanderligt og bevidst lille: tolv ressourcer
leveret i sider med fire. Det demonstrerer ikke databaseydelse eller
autorisation. Begge slutpunkter er lokale stdio-processer, ikke fjerntliggende tjenester.

## Forstå implementeringen

### Server-callbacks

[server.py](../../../../04-PracticalImplementation/pagination/server.py) bruger SDK'ets lavniveau- `on_list_resources` callback
fordi den skal styre pagineringen eksplicit. En callback er en funktion, som
SDK'et kalder, når en forespørgsel ankommer. Denne callback modtager paginerings-
parametre og returnerer en `ListResourcesResult`. SDK'et tilføjer serverens
detaljer og cachetip: private betyder, at resultatet ikke er beregnet til en delt cache,
og en levetid på nul betyder, at det ikke bør genbruges som et friskt resultat.

Serveren genkender kun de præcise bogmærker, den kan udstede for katalogets
version `v1`. Den konverterer aldrig vilkårligt input til et ukontrolleret listeindeks.
En tom, forkert formateret, uden for intervallet eller forældet cursor returnerer `-32602`
(`Invalid Params`), i stedet for lydløst at starte forfra på den første side. Denne
server udsteder aldrig `""`, så en tom cursor er her ganske enkelt en, den ikke har
udstedt. En anden server kan udstede `""` som en gyldig cursor; se
[Skeln mellem en tom cursor og en udeladt cursor](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` slår kun URI'er op, der findes i samme katalog; et ukendt
element returnerer også `-32602`.

Strengrepræsentationen af disse bogmærker er ikke en klient-API. Klienter
må ikke fortolke eller forøge den eller selv fremstille bogmærker.

### Klientgennemgang

[client.py](../../../../04-PracticalImplementation/pagination/client.py) vælger den aktuelle protokol og sender
`server/discover` for at spørge, hvad serveren understøtter. SDK'et indeholder også et
forudfyldt resultat for opdagelse, når en version vælges. Dette lokale resultat
beviser ikke i sig selv, at serveren modtog en forespørgsel, så klienten kontrollerer og
bruger det faktiske svar.

Gennemgangen gør derefter følgende:

1. Anmoder om den første side uden en cursor.
2. Behandler de returnerede poster og læser deres ressourcer.
3. Sender `next_cursor` uændret videre.
4. Stopper kun, når der ikke findes nogen næste cursor. Kontrollen er `cursor is None`, så
   en cursor med tom streng fortsætter gennemgangen.
5. Afviser en gentaget cursor i stedet for at gå i en uendelig løkke.

Hjælpefunktionen `iter_pages(client)` i [client.py](../../../../04-PracticalImplementation/pagination/client.py) implementerer trin 1,
3, 4 og 5 og giver én side ad gangen.

Denne lille demonstration samler navnene på tolv elementer for at gøre outputtet let at læse.
Ved store datasæt skal hver side behandles eller afgives inde i løkken i stedet for at
opbevare alle poster. Begræns også det samlede antal sider, den forløbne tid og efterfølgende
ressourcelæsninger i overensstemmelse med programmets budget.

## Skeln mellem en tom cursor og en udeladt cursor

En forespørgsel uden `cursor` beder om den første side. En forespørgsel med
`cursor: ""` beder om den side, serveren har angivet med den tomme streng.
Det er forskellige forespørgsler, så behandl dem forskelligt.

Paginerings- [specifikationen](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
siger:

- Klienter **SKAL** behandle cursors som uigennemsigtige tokens.
- En tom streng er en gyldig cursor og må derfor **IKKE** behandles som
  slutningen på resultaterne.
- Klienter **BØR** behandle en udeladt `nextCursor` som slutningen på resultaterne.
- Ugyldige cursors **BØR** medføre en fejl med koden `-32602`.
- Klienter **MÅ IKKE** antage en fast sidestørrelse.

Cache- [specifikationen](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
tilføjer, at servere **SKAL** anvende den samme `cacheScope` på alle svarssider
for en given listeforespørgsel.

Øvelse: Sammenlign cursoren i Python med `None`. `if not cursor` og
`if cursor:` behandler begge `""` som "ingen flere sider", så gennemgangen stopper for tidligt
og udelader lydløst resten af listen. I TypeScript skal du sammenligne med
`undefined` i stedet for at teste sandhedsværdien.

Paginerings- [testene](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) bruger en lille
fixture-server, hvis første `nextCursor` er `""`. De kontrollerer hvert tilfælde
for sig:

| Test | Forespørgsel | Hvad den beviser |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Ingen cursor | Serveren returnerer den første side, og dens `nextCursor` er `""`, hvilket betyder, at der følger flere resultater. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Serveren returnerer den anden side, ikke den første. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Gennemgangen sender ingen cursor, derefter `""`, derefter `page-3`, returnerer alle fem elementer, og hver side har samme `ttlMs` og `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Cachelagret første side, derefter `cursor: ""` | SDK-klienten cachelagrede kun siden uden cursor. Den `""` forespørgsel nåede stadig frem til serveren. |

Hvis du selv vil kontrollere testene, skal du ændre `if cursor is None` i `iter_pages` til
`if not cursor` og køre dem. Gennemgangstesten fejler, fordi kun den første
side hentes. Fortryd ændringen bagefter.

## Vælg en cursorstrategi

| Data | Passende tilgang | Vigtig begrænsning |
| --- | --- | --- |
| Uforanderligt katalog | Præcise versionsbestemte bogmærker | Afvis forældede versioner |
| Tabel under ændring | Stabil nøgle plus tie-breaker | Fastlæg adfærd ved indsættelse/og sletning |
| Øjebliksbillederapport, fastlagt på ét tidspunkt | ID for øjebliksbillede og sidste nøgle | Udløb for gemte øjebliksbilleder |
| Privat forespørgsel | Tilstand beskyttet og knyttet til den, der foretager forespørgslen | Godkend på ny for hver side |

Når rækker deler en sorteringsværdi, er en tie-breaker en ekstra unik værdi,
f.eks. et element-id, der giver dem en ensartet rækkefølge.

Uigennemsigtig betyder ikke krypteret eller umulig at gætte. En cursor er ikke godkendelse
eller tilladelse til at læse et element. Base64 repræsenterer data som tekst og kan let
afkodes; det er ikke kryptering. Base64 alene giver hverken integritet eller
fortrolighed. For følsomme data skal enhver cursor-tilstand knyttes til den verificerede
bruger, forespørgsel, sorteringsrækkefølge, datasætversion og udløbstid. Afvis manipuleret eller
udløbet tilstand, og undgå at lægge hemmeligheder i cursors.

For databaser skal sortering, filtrering og sidebegrænsninger anvendes ved datakilden.
At indlæse alle rækker og derefter udtage et udsnit løser ikke problemet med hukommelsesforbrug.
Antag ikke, at rækkefølgen ved gennemløb af en mappe er stabil mellem sideforespørgsler.

## Kontrollér adfærden

Protokol- [testene](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) bruger faktiske SDK-
klienter og underprocesser. De kontrollerer, at:

- Alle tre sider er afgrænsede, sorterede, komplette og ikke overlapper hinanden.
- Den sidste side ikke har nogen fortsættelses-cursor.
- En gentaget forespørgsel efter den første side er deterministisk.
- Ugyldige og forældede cursors fejler i stedet for at returnere en side, der ligner et vellykket svar.
- Oplistede ressourcer kan læses; ukendte ressourcer fejler.
- De aktuelle resultattyper og cachefelter er til stede.

Paginerings- [testene](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) kontrollerer
udeladte cursors og cursors med tom streng hver for sig, som beskrevet i
[Skeln mellem en tom cursor og en udeladt cursor](#tell-an-empty-cursor-from-an-omitted-one).
Kør begge filer fra denne mappe:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Med [opsætningen af Inspector CLI](../README.md#inspector-cli-setup), kør:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Inspectors listekommando kan automatisk følge cursors og vise alle
tolv poster. Brug SDK-testene til at undersøge de enkelte sider med fire poster.

## Fortsæt læringen

**Tænk over:** Hvorfor skal en klient sende `nextCursor` uændret videre? Det er serveren, der
bestemmer bogmærkets betydning; hvis du opretter eller ændrer det, kan du vælge den
forkerte side eller få en fejl om ugyldig cursor.

Du har gennemgået tre afgrænsede sider og lært, at en cursor ikke er en
autorisationstilladelse. Vend tilbage til [praktisk implementering](../README.md), eller
fortsæt til [bedste praksis](../../08-BestPractices/README.md) og
[casestudier](../../09-CaseStudy/README.md). Hvis du vil have mere kontekst om kontekststyring,
kan du se den valgfrie lektion om [kontekstudvikling](../../05-AdvancedTopics/mcp-contextengineering/README.md) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->