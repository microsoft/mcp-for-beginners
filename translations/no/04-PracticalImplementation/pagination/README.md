# Paginering og store resultater

Denne leksjonen retter seg mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Middels. **Estimert tid:** 45–90 minutter, utenom oppsett
og nedlastinger. Bruk CPython `3.13.17` og den offisielle `mcp` SDK-en `2.3.0`.

Før du begynner, fullfør [praktisk implementering](../README.md) eller vær
komfortabel med å kjøre en Python-klient og -server via standard inndata/utdata
(`stdio`). En markør er et bokmerke fra serveren for neste side; en
ugjennomsiktig markør er en markør som klienten behandler som en ufortolket verdi.

Lær å returnere avgrensede sider, videreføre en ugjennomsiktig markør, bevare stabil sortering
og avvise ugyldige markører. Den kjørbare
[serveren](../../../../04-PracticalImplementation/pagination/server.py) og [klienten](../../../../04-PracticalImplementation/pagination/client.py) bruker den offisielle SDK-en.

## Hvorfor paginere?

Hvis du returnerer en hel database eller katalog, kan det fylle opp minnet, forsinke det første
nyttige svaret og overskride klientens kontekst- eller forespørselsbudsjett. Hent og
behandle én avgrenset side om gangen.

MCP støtter markørbasert paginering for `tools/list`, `resources/list`,
`prompts/list`og `resources/templates/list`. En side inneholder oppføringer og
når det finnes en side til, `nextCursor`. Klienten sender denne nøyaktige verdien som
`cursor` i neste forespørsel. En fraværende eller null `nextCursor` avslutter gjennomgangen.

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

## Kjør hele eksemplet

Bruk Python fra denne katalogen `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Klienten starter sin egen underprosess og skriver ut navnene på alle de tolv elementene i JSON.
Testpakken dekker denne katalogen, en test med tom markør, hurtigbufringsøvelsen
og det praktiske Python-eksemplet.
Se etter `"items": ["Item 001", ... "Item 012"]` og
`"supported_versions"` som inneholder `2026-07-28`. Den nøyaktige JSON-en skrives ut på
én linje. Trykk Ctrl+C for å stoppe før tiden.

Hvis PowerShell blokkerer aktivering, bruker du tolken direkte i stedet:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
deretter `.\.venv\Scripts\python.exe client.py` og
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` etter
installasjonen. Hvis en import feiler, må du kontrollere at installasjonskommandoen ble fullført
i det aktive miljøet.

**Feilsøking i Windows:** Oppdagelse kan få tidsavbrudd selv med
`PYTHONUNBUFFERED=1`. Hvis klienten eller testene får tidsavbrudd mens de venter på
`server/discover`, kontrollerer du versjonene av Python og `mcp` , noterer feilen
og antar ikke at hele katalogen ble gjennomgått.

Katalogen er offentlig, uforanderlig og bevisst liten: tolv ressurser
som leveres i sider på fire. Den viser ikke databaseytelse eller
autorisasjon. Begge endepunktene er lokale stdio-prosesser, ikke fjerntjenester.

## Forstå implementeringen

### Tilbakekall i serveren

[server.py](../../../../04-PracticalImplementation/pagination/server.py) bruker SDK-ens lavnivå- `on_list_resources` tilbakekall
fordi den må styre pagineringen eksplisitt. Et tilbakekall er en funksjon som
SDK-en kaller når en forespørsel kommer inn. Dette tilbakekallet mottar paginerings-
parametere og returnerer en `ListResourcesResult`. SDK-en legger til serverens
detaljer og hurtigbufringstips: privat betyr at resultatet ikke er ment for en delt hurtigbuffer,
og null levetid betyr at det ikke skal gjenbrukes som et nytt resultat.

Serveren gjenkjenner bare de nøyaktige bokmerkene den kan utstede for katalog-
versjon `v1`. Den gjør aldri vilkårlige inndata om til en ukontrollert listeforskyvning.
En tom, feilformatert, utenfor gyldig område eller foreldet markør gir `-32602`
(`Invalid Params`)i stedet for at gjennomgangen i stillhet starter på nytt fra den første siden. Denne
serveren utsteder aldri `""`, så her er en tom markør ganske enkelt en markør den ikke
har utstedt. En annen server kan utstede `""` som en faktisk markør; se
[Skill en tom markør fra en som mangler](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` slår bare opp URI-er som finnes i den samme katalogen; et ukjent
element gir også `-32602`.

Strengrepresentasjonen av disse bokmerkene er ikke et klient-API. Klienter
må ikke analysere den, øke verdien eller lage egne bokmerker.

### Klientgjennomgang

[client.py](../../../../04-PracticalImplementation/pagination/client.py) velger gjeldende protokoll og sender
`server/discover` for å spørre hva serveren støtter. SDK-en har også et
forhåndsutfylt oppdagelsesresultat når en versjon velges. Dette lokale resultatet
beviser ikke alene at serveren mottok en forespørsel, så klienten kontrollerer og
bruker det faktiske svaret.

Gjennomgangen gjør deretter følgende:

1. Ber om den første siden uten en markør.
2. Behandler de returnerte oppføringene og leser ressursene deres.
3. Sender `next_cursor` videre uendret.
4. Stopper bare når det ikke finnes noen neste markør. Kontrollen bruker `cursor is None`, så
   en tom streng som markør fortsetter gjennomgangen.
5. Avviser en gjentatt markør i stedet for å gå i en evig løkke.

Hjelperen `iter_pages(client)` i [client.py](../../../../04-PracticalImplementation/pagination/client.py) implementerer trinn 1,
3, 4 og 5 og gir én side om gangen.

Denne lille demonstrasjonen samler navnene på tolv elementer for å gi lesbar utdata.
For store datasett bør du behandle eller gi videre hver side inne i løkken i stedet for å
beholde alle oppføringene. Sett også grenser for totalt antall sider, medgått tid og nedstrøms
ressurslesinger i henhold til programmets budsjett.

## Skill en tom markør fra en som mangler

En forespørsel uten `cursor` ber om den første siden. En forespørsel med
`cursor: ""` ber om siden serveren angav med den tomme strengen.
Dette er forskjellige forespørsler og må behandles forskjellig.

Pingerings- [spesifikasjonen](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
sier:

- Klienter **MÅ** behandle markører som ugjennomsiktige tokener.
- En tom streng er en gyldig markør og **MÅ IKKE** behandles som
  slutten på resultatene.
- Klienter **BØR** behandle en manglende `nextCursor` som slutten på resultatene.
- Ugyldige markører **BØR** føre til en feil med koden `-32602`.
- Klienter **MÅ IKKE** anta en fast sidestørrelse.

Hurtigbuffer- [spesifikasjonen](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
fastslår i tillegg at servere **MÅ** bruke den samme `cacheScope` på alle resultatsider
for én gitt listeforespørsel.

Øvelse: Sammenlign markøren i Python med `None`. `if not cursor` og
`if cursor:` begge behandler `""` som «ingen flere sider», så gjennomgangen stopper for tidlig
og utelater resten av listen i stillhet. I TypeScript bør du sammenligne med
`undefined` i stedet for å teste sannhetsverdien.

Pagineringstestene [pagination tests](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) bruker en liten
testserver der den første `nextCursor` er `""`. De kontrollerer hvert tilfelle
for seg:

| Test | Forespørsel | Hva det viser |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Ingen markør | Serveren returnerer den første siden, og dens `nextCursor` er `""`, som betyr at det følger flere resultater. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Serveren returnerer den andre siden, ikke den første. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Gjennomgangen sender ingen markør, deretter `""`, så `page-3`, returnerer alle fem elementene, og alle sidene har samme `ttlMs` og `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Hurtigbufret første side, deretter `cursor: ""` | SDK-klienten hurtigbufret bare siden uten markør. Forespørselen med `""` nådde likevel serveren. |

For å kontrollere testene selv kan du endre `if cursor is None` i `iter_pages` til
`if not cursor` og kjøre dem. Gjennomgangstesten feiler fordi bare den første
siden hentes. Angre endringen etterpå.

## Velg en strategi for markører

| Data | Egnet tilnærming | Viktig begrensning |
| --- | --- | --- |
| Uforanderlig katalog | Nøyaktige, versjonerte bokmerker | Avvis foreldede versjoner |
| Tabell i endring | Stabil nøkkel pluss utslagsgivende nøkkel | Definer hvordan innsettinger/og slettinger håndteres |
| Øyeblikksrapport, fastlagt på ett tidspunkt | Øyeblikksbilde-ID og siste nøkkel | Utløp for lagrede øyeblikksbilder |
| Privat spørring | Tilstand beskyttet og knyttet til innringeren | Autoriser på nytt for hver side |

Når rader deler en sorteringsverdi, er en utslagsgivende nøkkel en ekstra, unik verdi
som en element-ID, som gir dem en konsistent rekkefølge.

Ugjennomsiktig betyr ikke kryptert eller umulig å gjette. En markør er ikke autentisering
eller tillatelse til å lese et element. Base64 representerer data som tekst og kan enkelt
dekodes; det er ikke kryptering. Base64 alene gir verken integritet eller
konfidensialitet. For sensitive data må eventuell markørtilstand knyttes til den verifiserte
innringeren, spørringen, sorteringsrekkefølgen, datasettversjonen og utløpstiden. Avvis manipulert eller
utløpt tilstand, og unngå å legge hemmeligheter i markører.

For databaser bør sortering, filtrering og sidegrenser håndteres ved datakilden.
Å laste inn alle radene og deretter dele dem opp løser ikke minnepresset.
Ikke anta at rekkefølgen ved gjennomgang av en katalog er stabil mellom sideforespørsler.

## Valider atferden

Protokolltestene [bruker faktiske SDK-](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) klienter og underprosesser. De bekrefter at:
De verifiserer følgende:

- Alle de tre sidene er avgrenset, sortert, fullstendige og uten overlapp.
- Den siste siden har ingen fortsettelsesmarkør.
- En gjentatt forespørsel om den første siden gir samme resultat.
- Ugyldige og foreldede markører feiler i stedet for å returnere en side som ser vellykket ut.
- Oppføringer som er oppført, kan leses; ukjente oppføringer feiler.
- Gjeldende resultattyper og hurtigbufferfelter finnes.

Pagineringstestene [pagination tests](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) kontrollerer
markører som mangler og tomme strengmarkører hver for seg, som beskrevet under
[Skill en tom markør fra en som mangler](#tell-an-empty-cursor-from-an-omitted-one).
Kjør begge filene fra denne katalogen:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Med [oppsettet for Inspector CLI](../README.md#inspector-cli-setup)kjører du:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Inspektors listekommando kan følge markører automatisk og vise alle
de tolv oppføringene. Bruk SDK-testene til å undersøke de enkelte sidene med fire oppføringer.

## Fortsett læringen

**Tenk gjennom:** Hvorfor må en klient sende `nextCursor` tilbake uendret? Serveren
bestemmer hva bokmerket betyr; hvis du lager eller endrer det, kan du velge
feil side eller få en feil om ugyldig markør.

Du har fulgt tre avgrensede sider og lært at en markør ikke er en
autorisasjonstillatelse. Gå tilbake til [praktisk implementering](../README.md)eller
fortsett til [beste praksis](../../08-BestPractices/README.md) og
[kasusstudier](../../09-CaseStudy/README.md). For mer inngående informasjon om konteksthåndtering,
se den valgfrie leksjonen om [konteksteknikk](../../05-AdvancedTopics/mcp-contextengineering/README.md) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->