# Testing og feilsøking

Denne leksjonen er rettet mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk CPython **3.13.17**, **mcp 2.3.0**, og den valgfrie Inspector. **2.18.0**.
Testkatalogen [testkatalogen](../../../../11-MCPServerHandsOnLabs/solution/tests) inneholder kjørbar kildekode, ikke pseudokode.
Beregn 45–90 minutter, utenom oppsett. Fullfør
[verktøyutvikling](../06-Tools/README.md) og
[frakoblet oppsett](../solution/README.md#run-without-external-services).
Kontrollene av den aktive databasen og leverandøren krever de valgfrie tjenestene i lab 04
og 07; du kan likevel fullføre den frakoblede delen uten dem.

## Læringsmål

- Implementere enhetstest- og integrasjonstestpakker.
- Velge passende grenser for verktøy-/og databasetester.
- Feilsøke protokoll-, applikasjons-, database- og leverandørfeil.
- Validere ytelsen under realistisk belastning.
- Overvåke resultater med handlingsrettet telemetri.
- Automatisere deterministiske kontroller i CI.

## Kjør den frakoblede testpakken

Fra `solution`, etter installering av `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Testfil | Dokumentasjon | Fastslår ikke |
| --- | --- | --- |
| `test_protocol.py` | Ekte offisiell klient/serverruting, alle verktøy, deterministisk listerekkefølge, MRTR, validering, nektede lagre, avhengighetsfeil | Kjøring av databasepolicy |
| `test_stdio.py` | Ekte JSON-RPC-delprosesstransport, oppdaging, `resultType`, versjonsfeil, feil ved manglende ressurs, MRTR, stderr-logging uten protokollens loggvarsler | HTTP-autorisasjon eller interoperabilitet med verten |
| `test_database.py` | Transaksjonslokale innstillinger, parameterbinding, tilbakerulling/utgivelseskontrakt | RLS-håndheving av PostgreSQL |
| `test_embeddings.py` | Ekte HTTP-klient med en injisert transport, distribusjons-/brødtekst/målgruppekontrakt, leverandørfeil | En aktiv Foundry-forespørsel |
| `test_documents.py` | Gjeldende målsetninger, Python-/SQL-syntaks, JSON-former, kildeutdrag, lokale lenker | Skyens/konfigurasjonsatferd under kjøring |
| `test_live_database.py` | Ekte RLS med begrenset rolle og gjenbruk av tilkoblingspool når dette er konfigurert | Sky-HA eller produksjonsskala |

Teststubbene implementerer de eksterne repository-/og leverandørgrensesnittene. Appen
har ingen mock-modus eller omgåelsesflagg. Wire-testselen kjører en testspesifikk
komposisjonsrot med samme verktøyregistrering og ekte SDK.

## Undersøk atferd med flere tur-retur-utvekslinger

Den manuelle MRTR-testen undersøker mellomliggende `InputRequiredResult`, bekrefter
metodens/skjemastruktur og prøver på nytt med `ElicitResult`. Den prøver også et
svar om uautorisert lagring og avslag/på kansellering. JSON-RPC-testen
observerer den samme flyten gjennom en ekte stdio-pipe.

Testklienten bruker gjeldende modus og sender uttrykkelig `server/discover`,
validerer og godtar svaret, og kontrollerer den valgte protokollversjonen.
En regresjonstest kjører eksempelklientens inngangspunkt gjennom ekte SDK-ruting
og krever en oppdagingsforespørsel til tross for den syntetiske oppdagingsbufferen i fast modus.
Den initialiserer ikke en eldre sesjon eller utleder protokollstøtte kun fra en pakke-
versjon.
`input_required` er et mellomliggende resultat, ikke en vellykket fullført rapport.

## Kontroller PostgreSQL separat i et ekte miljø

Klargjør og fyll en dedikert database som beskrevet i
[lab 04](../04-Database/README.md). Angi `TEST_DATABASE_URL` den begrensede
påloggingen for kjøretidsmiljøet, og kjør deretter:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Testen oppretter eller sletter aldri en database. Den godtar ikke superbruker- eller
`BYPASSRLS` legitimasjon som gyldig dokumentasjon. Den bruker en pool med én tilkobling for å
teste gjenbruk av kontekst, verifiserer kjente totaler for Seattle/og Redmond, kontrollerer avslag uten kontekst, tvinger frem tilbakerulling og forsøker en forbudt skriving.
Uten denne DSN-en hopper pytest over live-kontrollen. Resten av testpakken

fastslår ikke at PostgreSQL håndhevet RLS. Bruk en midlertidig, fylt database, ikke
produksjonslegitimasjon.
Feilsøk etter grense

## Start med

for forretningsatferd, og bruk deretter `test_protocol.py` for `test_stdio.py` serialisering og
innramming. Ved feil i et aktivt miljø kontrollerer du databasetilkoblingen med den/begrensede påloggingen før du starter en MCP-vert. Kontroller leverandørkonfigurasjonen
uavhengig ved hjelp av godkjente verktøy og sanerte logger.
Bruk bruddpunkter i

, repository-transaksjonen og leverandør- `operation`adapteren. Loggfør verktøynavn, resultat og varighet, ikke inndata eller tilgangstokener.
Gjør stderr synlig for operatøren; legg aldri til diagnostiske
kall i `print` stdio-serverens stdout.
Serveren logger via Pythons

modul til stderr. MCP-protokoll `logging` logging er avviklet i 2026-07-28, så eksempelet kaller ikke SDK-ens
hjelper for loggvarsler. Wire-testen kontrollerer at en forespørsel som sender med
metadata-nøkkelen
likevel ikke får `io.modelcontextprotocol/logLevel` , at operatørens logglinje vises på stderr, og
`notifications/message`at stdout forblir ren JSON-RPC. Den kaller ikke den fjernede, vedvarende
metoden for loggnivå. Kjør testpakken med advarsler som feil for å bevise at appen ikke bruker
noen avviklet SDK-hjelper:
Utform meningsfulle belastningstester

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Ventetid er tiden en forespørsel bruker. p95-ventetiden er verdien som 95 % av de observerte forespørselsventetidene er lik eller lavere enn. En jobb for kontinuerlig integrasjon

CI
kjører automatisk kontroller ved endringer. (Bruk syntetiske data og separate belastningsidentiteter. Øk samtidigheten trinnvis,)
og hold et fast korpus for spørrings-

relevans. Mål p50-
p95-/og p99-ventetid, tidsavbrudds-/rate, ventetid i poolen, CPU-bruk i databasen/I
O, struping hos leverandøren og korrekthet på tvers av lagre. Ta med kansellering, leverandørfeil 429/og 5xx, kalde cacher og én treg/spørring mens et annet lager er aktivt.
Oppgi datasettstørrelse, poolgrenser, indekskonfigurasjon, maskinvare-/og tjenestenivå,
forespørselsmiks og observert varighet. En rask, mock-basert løkke med verktøykall er en ruting-

mikrobenchmark, ikke et resultat for produksjonsgjennomstrømning eller isolering av leietakere./CI-kontrakt
CI bør bruke CPython 3.13.17, installere
og kjøre

## fra

. Jobben skal feile ved en avslutningskode som ikke er null. `solution/requirements-test.txt`Ingen aktive legitimasjonsopplysninger er nødvendige for standardkontroller. Begrens integrasjonslegitimasjon
`python -m pytest -q` til en beskyttet, valgfri jobb; ikke eksponer den for kode som ikke er tiltrodd. `solution`Bygging av containere, skyimplementering og brukergrensesnittinteraksjon er egne kontroller
og ikke forutsetninger som følger av en vellykket enhetstest.
Øv på

Legg inn et feilaktig lager i en testforespørsel og et feilformatert leverandør-
svar i mock-transporten. Bekreft at hver feil oppdages ved forventet grense.

## Fjern deretter endringene og kjør på nytt. Skriv ned hvilken dokumentasjon som trengs

for å kontrollere hver ekstern avhengighet i et ekte miljø.
Kontroller forståelsen: At
består
viser den mockede transaksjonskontrakten, ikke faktisk RLS-håndheving. Den konfigurerte testen mot en aktiv database

er nødvendig for å kontrollere selve policyen. `test_database.py` Dette har du lært
Tester fastslår bare egenskaper ved grensene de faktisk kjører gjennom.
Forrige: semantisk søk

## Neste: VS Code-integrasjon

søk
[integrasjon](../07-Semantic-Search/README.md) |
[.](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->