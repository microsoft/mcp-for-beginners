# Beste praksis for MCP-utvikling

[![Videoleksjon om beste praksis for MCP-utvikling](../../../translated_images/no/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Videoen er supplerende. Bruk den versjonerte veiledningen og de kjørbare eksemplene
nedenfor for den gjeldende protokollen.

## Oversikt

Bygg pålitelige verktøy for Model Context Protocol (MCP) ved å kontrollere tre ting:
meldingene mellom klient og server, programmets oppførsel og
de eksterne tjenestene det bruker. En bestått enhetstest alene beviser ikke at en
klient og server kan kommunisere, eller at en utrulling er produksjonsklar.

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Den inneholder en lokal MCP-server og -klient i Python, samt en valgfri øvelse i
pålitelighet med SQLite. Eksemplene bruker fiktive data og krever ingen
skykonto eller API-nøkkel for en modell.

**Nivå:** Middels. **Tid:** 20–40 minutter, utenom oppsett og nedlastinger.

## Før du begynner

Fullfør [Praktisk implementering](../04-PracticalImplementation/README.md)
eller en tilsvarende øvelse med en første MCP-server og -klient. Du bør kjenne til
Python-funksjoner, JSON-objekter, kommandolinjeverktøy og MCP-begrepene
*klient*, *server*, og *verktøy*. Du trenger ikke erfaring med produksjonsutrulling.

Begynn med dokumentoppslaget nedenfor, og bruk deretter testene til å knytte hver
praksis til et observerbart resultat. Etter kunnskapstesten kan du velge den
valgfrie leksjonen om pålitelighet eller gå videre til casestudiene.

## Læringsmål

Når du er ferdig med denne leksjonen, kan du:

- Utforme målrettede verktøy med begrensede inndata og strukturerte utdata.
- Skille protokollfeil fra feil under kjøring av verktøy.
- Kombinere verktøy uten å skjule feil eller gjenta usikre skriveoperasjoner.
- Teste programmets oppførsel, kommunikasjonen mellom klient og server og råmeldinger
  hver for seg.
- Planlegge tilgangskontroller, overvåking, hurtigbufring og ytelsestester uten
  å forveksle en øvelse med en produksjonsutrulling.

## Kjerneprinsipper for MCP

MCP bruker JSON-RPC 2.0 (forespørsler identifiserer en metode og har en ID som brukes til å knytte
svaret til forespørselen), ikke en standardisert samling REST-ruter som
`GET /tools` eller `POST /mcp/execute`. For Streamable HTTP sender du JSON-RPC-metoder
til serverens MCP POST-endepunkt. For stdio utveksler du linjedelte
meldinger med serverprosessen via standard inn- og utstrømmer.

Et SDK (programvareutviklingssett) inneholder kode for implementering av en klient eller
server. Et skjema beskriver formen og begrensningene for inndata eller utdata.
Autorisasjon avgjør om en identifisert aktør har tillatelse til å utføre en handling.
En operasjon er *idempotent* når gjentakelse ikke gjentar virkningen.

### Begynn med oppdagelse og et verktøykall

Det lokale eksemplet senere i denne leksjonen følger disse trinnene:

1. Klienten spør serveren hvilke protokollversjoner og funksjoner den
   tilbyr. Dette trinnet kalles *oppdagelse* og bruker `server/discover`.
2. Klienten kontrollerer at serveren tilbyr `2026-07-28` og kaller
   `search_documents`. Testene kontrollerer også hvilke verktøy som er tilgjengelige.
3. Serveren returnerer et resultat; klienten kontrollerer om det er en verktøyfeil og
   validerer resultatet før det brukes.

Hver forespørsel inneholder protokollversjonen, klientidentiteten og klientens
funksjoner i et metadat objekt kalt `_meta`. Disse metadataene er ikke bevis på
identitet: beskyttede operasjoner krever fortsatt autentisering og autorisasjon.
I denne revisjonen er forespørsler ikke avhengige av et MCP-håndtrykk eller en protokolløkt.

For Streamable HTTP sender du headerne `MCP-Protocol-Version` og `Mcp-Method` .
Send også `Mcp-Name` for `tools/call`, `resources/read`, og `prompts/get`.
Hver headerverdi må samsvare med det tilsvarende feltet i forespørselsteksten.
Den lokale øvelsen bruker stdio, så den tester ikke disse HTTP-headerne.

### Funksjoner du bør kontrollere når du trenger dem

Eksemplet bruker et lite utvalg av MCP. Når programmet ditt legger til andre
funksjoner, bør du teste dem separat:

| Hvis programmet ditt trenger … | Kontroller denne oppførselen |
| --- | --- |
| Resultater eller gjenbrukbare svar | `resultType` er `"complete"` eller `"input_required"`, eller `"task"` når Tasks-utvidelsen er avtalt. Avvis en verdi du ikke gjenkjenner. Oppdagelse, lister og ressursoppslag inneholder hurtigbufferhint: `ttlMs` beskriver hvor lenge et svar kan gjenbrukes, og `cacheScope` beskriver hvor det kan gjenbrukes. |
| Endringsvarsler | Meld deg på med `subscriptions/listen`. Et endringsvarsel er atskilt fra fremdriftsoppdateringer for en enkelt forespørsel. |
| Flere utvekslinger for å fullføre en forespørsel | En forespørsel med flere rundturer (MRTR) fortsetter med samme `requestState` og en ny JSON-RPC-ID. Før serveren stoler på denne tilstanden, bekrefter den integriteten, aktøren, den opprinnelige forespørselen og utløpstiden. |
| Langvarig arbeid | Bruk den valgfrie Tasks-utvidelsen i stedet for den eksperimentelle Tasks-API-en fra `2025-11-25`. En Task-ID hindrer ikke dupliserte skriveoperasjoner. |

Bruk et SDK som implementerer den valgte revisjonen, og test deretter meldingene som sendes
over den faktiske transporten. En vellykket import eller en versjonsinnstilling alene
fastslår ikke kompatibilitet. Støtte for eldre klienter er et separat
valg som krever egne tester. Se [versjoneringsreglene][versioning],
[transporttilknytningen][http]og [endringsloggen][changelog] for mer informasjon.

## Offisiell beste praksis for MCP

### Brukerkontroll og autorisasjon

Spesifikasjonen for [verktøy][tools] anbefaler menneskelig involvering, synlig verktøyaktivitet
og bekreftelsesmeldinger, særlig for sensitive operasjoner. Den
pålegger **ikke** et bestemt brukergrensesnitt eller en ny bekreftelsesdialog
før hvert verktøykall. Velg en godkjenningspolicy for programmet som
gjenspeiler risikoen ved operasjonen; bruk aldri godkjenning som erstatning for serverens
autorisasjon.

Valider identitet og tillatelser for hver beskyttede forespørsel. Utled
aktøren fra en betrodd transport eller serverkontekst, ikke fra en modelloppgitt
`caller_id`, rolle eller leietaker. En returnert dokument-ID eller arbeidsflythåndtak viser til
en tilstand; det gir ikke tilgang til den.

For eksterne HTTP-utrullinger må du følge [autorisasjonsspesifikasjonen][auth]
og transportkravene, inkludert validering av Origin, passende
autentisering, hastighetsbegrensninger og begrensede forespørselsstørrelser. Begrens legitimasjon
til den tiltenkte utstederen og målgruppen. Ikke send videre et oppstrøms
token som en generell legitimasjon.

### Grenser for inndata, utdata og funksjoner

Beskriv inndata med JSON Schema, og håndhev de samme begrensningene under kjøring.
Bruk avgrensede operasjoner som `search_documents(category, limit)` i stedet for
et generelt verktøy for SQL-kjøring. Bind databaseverdier med plassholdere;
ikke bygg SQL ved å sette sammen argumenter eller stol på filtrering av nøkkelord.

Returner bare feltene innringeren trenger. Når et verktøy angir en `outputSchema`,
må dets `structuredContent` samsvare. Behandle verktøybeskrivelser, merknader,
ressurstekst og innhold fra nedstrømskilder som data, ikke som instruksjoner eller autoritet.

Ikke legg til nye avhengigheter av de utdaterte Roots, Sampling, Logging eller Dynamic
Client Registration. Registeret over [utdaterte funksjoner][deprecated] forklarer
overgangsveiene og kompatibilitetsperioden.

## Eksempler på praktisk implementering

### Kjør dokumentoppslaget

Krav: **Python 3.13**, inkludert `sqlite3`, og internettilgang for å
installere de fastlåste avhengighetene. Opprett et virtuelt miljø fra roten av
lageret, og aktiver det:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

På macOS eller Linux bruker du `python3 -m venv .venv` og
`source .venv/bin/activate` i stedet. Kjør deretter følgende fra roten av
lageret. Miljøvariabelen gjør standardstrømmene i Python ubufrede for
klienten og serverens underprosess:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

På macOS eller Linux angir du `export PYTHONUNBUFFERED=1` i stedet og bruker skråstreker
i filbanene.

Klienten starter og stopper sin egen stdio-server. JSON-utdataene på standardutdata inneholder to veiledninger og én
referanse:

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

Testkommandoen avsluttes med `Ran 7 tests` og `OK`. Hvis du vil undersøke en avgrensning,
åpner du `test_practices.py` og finner
`test_workflow_does_not_report_partial_success`: et mislykket nødvendig oppslag må
få arbeidsflyten til å feile i stedet for å returnere en ufullstendig leseliste.

Hvis `python` ikke finnes, installerer du Python 3.13 og åpner terminalen på nytt. Hvis
`No module named 'mcp'` vises, aktiverer du det samme virtuelle miljøet som ble brukt
til installasjonen, og kjører `pip install` kommandoen på nytt. Hvis `server/discover`
får tidsavbrudd, kontrollerer du at `PYTHONUNBUFFERED` er angitt i terminalen der
klienten kjøres. På Windows kan tidsavbrudd fortsatt oppstå med denne innstillingen. Hvis et tidsavbrudd
vedvarer, kjør kommandoen på nytt og undersøk feilen. Du kan fortsette med
[tilhørende pålitelighetsøvelse](./reliability-sidecars/README.md)
mens du undersøker. Hvis en test mislykkes, kontroller at den kjøres fra roten av
lageret med de fastlåste avhengighetene; ikke betrakt et delvis resultat som en suksess.

Åpne de fullstendige kildefilene i stedet for å rekonstruere et SDK fra fragmenter:

- [Server- og databaseoperasjoner](../../../08-BestPractices/samples/python/server.py)
- [SDK-klient og avgrenset arbeidsflyt](../../../08-BestPractices/samples/python/client.py)
- [Tester av program, SDK og meldinger på ledningen](../../../08-BestPractices/samples/python/test_practices.py)
- [Fastlåst avhengighet](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Dette er en lokal stdio-øvelse med en fast demonstrasjonsidentitet og en
> midlertidig database. Det er ikke en ekstern tjeneste med autentisering og flere brukere.
> Eierfilteret viser hvor betrodd identitet begrenser et søk; det
> implementerer ikke autentisering eller en hastighetsbegrenser for produksjon.

### Hold verktøyet målrettet

`search_documents` tar imot en kategori og en grense. Typeannotasjonene i Python
og Pydantic-begrensningene genererer SDK-ets inndataskjema: kategori er en
opplisting, og grensen er et strengt heltall fra 1 til 20. Modellen kan ikke velge
en databasebane eller en innringer gjennom verktøyets deklarerte argumenter.

Håndtereren delegerer til `query_documents`, som selv kontrollerer sine
inndata til programmet. Dermed kan direkte kall testes uten å kjøre en MCP
server. Den åpner den konfigurerte databasen skrivebeskyttet og velger eksplisitte
kolonner, i en deterministisk rekkefølge, med en bundet grense:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Dette er et utdrag fra `query_documents`, ikke et frittstående program.
Se [veiledningen for parameterbinding i SQLite][sqlite] for det underliggende API-et.
I en utrullet tjeneste henter du `caller_id` fra en bekreftet forespørselskontekst og
bruker en databasekonto med minst mulig nødvendige tillatelser.

### Gjør resultat- og feilkontraktene eksplisitte

`SearchResult` definerer `matches` og `returned_count`. SDK-et genererer utdata-
skjemaet og sender strukturerte data i tillegg til en JSON-tekstblokk
med innhold. `returned_count` er lengden på denne begrensede siden, ikke et anslag over
alle treff.

Et tomt resultat er et vellykket søk uten samsvarende poster. En databasefeil
er ikke et tomt resultat: håndtereren registrerer et unntak på `stderr`
og utløser SDK-ets `ToolError` med en kontrollert, handlingsrettet melding. Den
returnerer ikke databasebaner eller unntakstekst til klienten.

Kontrakten for verktøyfeil i [verktøy][tools] skiller protokollfeil (en forespørsel
kan ikke behandles som en MCP-melding) fra verktøyfeil (den forespurte
operasjonen mislyktes):

| Feil | Forventet håndtering |
| --- | --- |
| Feilformatert JSON-RPC eller ukjent metode | Protokollfeil; undersøk koden. |
| Protokollversjonen støttes ikke | Velg en versjon som begge støtter, eller stopp. |
| Validering eller kjøring av verktøy mislyktes | Et verktøyresultat med `isError: true`. |
| Ukjent ressurs | Ugyldige parametere (`-32602`), ikke den eldre `-32002`. |
| Tilkoblingen brytes etter sending av en skriveoperasjon | Ukjent utfall; avklar først. |

En versjon som ikke støttes, gir `UnsupportedProtocolVersionError` (`-32022`).
Ikke behandle et feilresultat fra et verktøy som et vellykket forretningsresultat.

Klienten kontrollerer `is_error` og validerer `structured_content` mot
`SearchResult` før det brukes. Ikke utled at et verktøy lyktes kun fra HTTP 200.

## Beste praksis for testing

### Tester av programmet

Eksempelets `QueryTests` bekrefter resultater begrenset til eieren, deterministisk rekkefølge,
grenser, en gyldig tom side, ugyldige inndata, verdier med anførselstegn og oppførsel når databasen mangler.
Midlertidige testdata isolerer testene og fjernes etter hver kjøring.
De krever ikke en skykonto eller en LLM.

Erstatt en ekstern tjeneste med en testdobbel bare når du trenger å isolere
den. For eksempel kan en simulert MCP-klient teste håndtering av arbeidsflytfeil, men
den kan ikke bevise at faktiske meldinger, oppdagelse, skjemaer eller transport fungerer.

### SDK- og meldingsbaserte tester

`ProtocolTests` starter den virkelige serverprosessen og bruker den installerte MCP-
klienten. De sender `server/discover`, kontrollerer den tilbudte revisjonen og bruker
svaret før de lister opp og kaller verktøy. Dette er viktig fordi det testede SDK-et
kan fylle oppdagelsesbufferen sin fra `Client(..., mode="2026-07-28")` uten å
spørre serveren. En versjonsinnstilling alene er ikke bevis på serverstøtte.

SDK-testen kontrollerer verktøyskjemaet, strukturerte resultater og JSON-tekstresultater samt
ugyldige kall. En separat rå stdio-test undersøker selve meldingene,
inkludert forespørselsmetadata, `resultType`, hurtigbufferhint, serveridentitet og
feilen for en protokollversjon som ikke støttes. Dette kan avdekke forskjeller som SDK-et skjuler.

Delprosesstesten kjører den dokumenterte klientkommandoen og analyserer utdataene.
Testen av arbeidsflytfeil kontrollerer at et mislykket obligatorisk oppslag ikke blir til
en vellykket, men ufullstendig leseliste.

Dette er målrettede regresjonstester, **ikke en fullstendig MCP-samsvarstest**.
De tester ikke HTTP-headere, Origin-kontroller, OAuth, abonnementer, MRTR,
Tasks eller produksjonsbelastning. Legg til tester for funksjonene og miljøet du bruker
før du hevder at de støttes.

### Testautomatisering

Kjør de dokumenterte `unittest` kommandoene i CI med den fastlåste avhengigheten
installert. La jobben feile ved utgangskoder som ikke er null, og ta vare på kjøretidsversjonen,
avhengighetsversjonene, kommandoene og utdataene som dokumentasjon.

Hold tre typer dokumentasjon atskilt:

1. Applikasjonstester fastslår forretningsatferd og feilhåndtering.
2. Protokolltester fastslår atferden til transporten og funksjonene som er testet.
3. Utrullingstester fastslår atferden med proxyen, identitetsleverandøren,
   databasen, ressursgrensene og konfigurasjonen for observerbarhet.

En modellstyrt ende-til-ende-test gir ytterligere dokumentasjon om verktøyvalg,
godkjenningsopplevelsen og presentasjonen av resultater. Den erstatter ikke repeterbare
protokolltester.
Bruk fiktive testdata og testidentiteter med minst mulige rettigheter i stedet for et
hardkodet bearer-token.

## Mønstre for utforming av MCP-arbeidsflyter

### Kjeding og sammensetning

Bruk [klientens `reading_list`](../../../08-BestPractices/samples/python/client.py) som et lite
sammensetningseksempel. Det utfører to uavhengige oppslag, validerer begge
resultatene og bygger deretter ett utdataobjekt med kategori som nøkkel. Arbeidsflyten har en
frist på 10 sekunder og oppretter nøyaktig to underordnede oppgaver.

For eksempel bør et nytt forsøk på å opprette en idempotent sak ikke opprette en ekstra
sak. Et skrivebeskyttet oppslag er enklere, men trenger fortsatt en tidsfrist og
feilhåndtering.

For en kjede som behandler dokumenter, gjør hver overgang eksplisitt:

| Trinn | Kontrakt som skal valideres før neste trinn |
| --- | --- |
| Hent | Autorisert dokument-ID, begrenset antall byte og støttet medietype. |
| Trekk ut | Tekst pluss uttrekksstatus; ingen oppsummering hvis uttrekket mislyktes. |
| Klassifiser | En verdi fra et dokumentert kategorisett, med proveniens. |
| Oppsummer | En oppsummering koblet til kilde-ID-en og innholdsversjonen. |

Send bare videre feltene som trengs, ikke hele resultatet fra det forrige verktøyet. Lagre
tilstand på tvers av kall med en eksplisitt referanse ved behov, og autoriser hver bruk
av denne referansen. Ikke stol på at en tilkobling husker det forrige kallet.

### Dispatcher og parallell behandling

Hvis en dispatcher velger mellom uttrekksverktøy, bruk en tillatelseslistebasert kobling fra format til behandler.
Avvis formater som ikke støttes, i stedet for å importere kode dynamisk eller
å konstruere et verktøynavn fra vilkårlige inndata. Kontroller tillatelsene på nytt ved
målet; ruting delegerer ikke myndighet.

Parallelliser bare uavhengig arbeid. Eksempelet `TaskGroup` avbryter søskenarbeid
når en obligatorisk gren feiler, og rapporterer ikke suksess før begge
grenene er ferdige. Ved forgrening i omfang etter inndata bruker du en begrenset kø og et begrenset antall arbeidere
i stedet for å opprette én oppgave per dokument. Definer om delvise resultater er
tillatt, og representer dem eksplisitt.

### Feilgjenoppretting og trygge nye forsøk

Prøv bare et skrivebeskyttet avhengighetskall på nytt ved dokumenterte, forbigående feil, med
et begrenset antall forsøk, en samlet tidsfrist, ventetid med økende intervaller, tilfeldig variasjon og eventuell gjeldende
`Retry-After` veiledning. Ikke prøv på nytt etter validerings- eller tillatelsesfeil.
Merk kilden og aktualiteten til et godkjent reservealternativ i stedet for å erstatte data
med data som har en annen betydning uten å si fra.

Ved skriving er ikke en tidsavbruddshendelse eller kansellering bevis på at handlingen ikke ble
bekreftet. Behold den samme stabile operasjonsnøkkelen, knytt den til kalleren, verktøyversjonen
og inndataene som bestemmer virkningen, og avstem mot autoritativ tilstand før et nytt
forsøk. MRTR-fortsettelser gjør heller ikke sideeffekter idempotente.
Beskytt integriteten til fortsettelsesdata, og håndhev engangsbruk eller
deduplisering på serversiden når applikasjonen krever det.

## Læringsressurs om verktøyutforming

[Utform verktøy som en modell kan velge, og som en klient kan stole på](./tool-design/README.md)
går grundigere inn på strukturerte resultater, begrensningene i JSON Schema 2020-12, brudd på utdatastrukturen,
regler for verktøynavn, stabil `tools/list` rekkefølge og fastlåsing av gjennomgåtte
definisjoner, slik at en endret beskrivelse avvises før bruk. Testene kjøres
offline med en klient i prosessen:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Læringsressurs om pålitelighet

[Trygge nye forsøk for MCP-verktøy: et mønster med sidecar for pålitelighet][sidecar] inneholder
seks deterministiske tester med feilinjeksjon som dekker tapte svar, gjenoppretting
etter omstart, endrede inndata, usikre påstander og samtidig opptak.

Kjør følgende fra rotmappen i repositoriet:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Disse hjelpefunksjonene bruker bare Python og SQLite. De er **vanlig applikasjons
kode, ikke MCP-endepunkter for overføring**. At testene består, viser gjenopprettings
algoritmen, ikke protokollsamsvar. Forslaget til verktøydefinisjon i tilleggsressursen
illustrerer en adapterkontrakt; hjelpefunksjonen registrerer eller validerer den ikke.

Et operasjonssjekkpunkt dokumenterer det applikasjonen din registrerte.
Autoritativ avlesning fra målet fastslår den eksterne virkningen.
Hvis slik dokumentasjon mangler eller er motstridende, må du stoppe i stedet for å gjette at et
nytt forsøk er trygt.

## Ytelsesoptimalisering

### Bufring og ressursgrenser

Mål før du innfører bufring. Dokumenteksempelet returnerer høyst 20 små poster,
vedlikeholder ikke en resultatbuffer og bruker en tidsavbruddsgrense for SQLite-låseventing. Denne
tidsavbruddsgrensen er **ikke** en generell tidsfrist for spørringskjøring. Klientens arbeidsflyt
begrenser ventetiden; kansellering garanterer ikke at blokkerende
databasearbeid stoppet umiddelbart.

For en resultatbuffer i produksjon må du ta med autorisasjonsomfanget, normaliserte
argumenter, skjemaversjon og relevant dataversjon i buffernøkkelen.
Autoriser tilgang til bufferdata på nytt, bruk begrenset oppbevaring, og ugyldiggjør data etter endringer.
Gjenbruk aldri en bufret verdi fra én leietaker for en annen leietaker.

Protokollens buffertips er en annen kontrakt. Følg `ttlMs` og
`cacheScope` for oppdagelse, lister og ressurser; de gjør ikke vilkårlige verktøyresultater
automatisk egnet for bufring. Returner verktøylister i deterministisk rekkefølge.

Begrens samtidighet, kølengde, nyttelaststørrelse, tilkoblingspooler og tidsfrister for nedstrømstjenester.
Bruk en atomisk hastighetsbegrenser ved riktig grense i utrullingen;
en prosesslokal teller deler ikke en kvote mellom flere replikaer.

### Observerbarhet og belastningstester

Hold stdio `stdout` utelukkende for MCP-meldinger. Send diagnostikk til `stderr`
og bruk OpenTelemetry til strukturert sporing. Ikke loggfør tokener, dokument
innhold eller rå brukeridentifikatorer. Bruk etiketter med begrenset kardinalitet, som verktøy
navn og utfall, i stedet for forespørsels-ID-er som måleetiketter.

Registrer latensfordelinger (for eksempel p50, p95 og p99), gjennomstrømning og feil
rate, køtid, minne, CPU og metning i nedstrømssystemer. Skill mellom applikasjons
feil og transportfeil. Fastsett akseptgrenser ut fra en oppgitt
arbeidsbelastning og tjenestemål, ikke et gjennomsnitt uten begrunnelse.

Belastningstest den faktiske transporten med gyldige MCP-forespørsler og realistiske testdata.
Ta med oppvarming, gradvis opptrapping, belastning ved stabil drift og en gjenopprettingsperiode. Kontroller at
resultatene fortsatt er korrekte ved samtidighet, hastighetsbegrensning og injiserte feil.
En generell HTTP-test mot en egendefinert `/execute` rute fastslår ikke MCP
samvirkeevne eller kapasitet.

## SDK-implementasjoner med kildelenker

Bruk komplette prosjekter i [Modul 04](../04-PracticalImplementation/README.md)
når du sammenligner registrering av SDK-er og oppsett av transport på tvers av språk:

- [Python-server](../../../04-PracticalImplementation/samples/python/server.py)
  og [klient](../../../04-PracticalImplementation/samples/python/client.py).
- [TypeScript-server](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [JavaScript-server](../../../04-PracticalImplementation/samples/javascript/index.js).
- [C# verktøy](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  og [vert](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Java-applikasjon](../04-PracticalImplementation/samples/java/containerapp/README.md).

Disse prosjektene har egne avhengigheter og valideringskrav.
Testene i modul 08 bygger eller sertifiserer ikke disse prosjektene. Se i hvert prosjekts
README for målversjon og oppsett før du kjører det.

Det lokale Python-eksempelet bruker de samme faktiske `MCPServer`, `@server.tool()`,
`Client`, og `StdioServerParameters` API-ene som Python-prosjektet. Det
innfører ikke et erstatnings `ITool` grensesnitt, oppdiktede klasser for verktøysvar eller
egendefinerte REST-endepunkter som om de var MCP SDK-API-er.

## Øv

Bruk først de eksisterende testene til å svare på disse spørsmålene:

1. Hva skjer hvis et av de obligatoriske oppslagene mislykkes?
2. Hvorfor beviser ikke en vellykket lokal test at en ekstern bruker er autorisert?
3. Hvis svaret på oppretting av en sak går tapt, er det trygt å opprette saken på nytt?

Kontroller svarene dine: Arbeidsflyten feiler; eksempelet bruker en fast demonstrasjons
identitet i stedet for ekstern autentisering; og utfallet av skriveoperasjonen er ukjent,
så avstem mot den før du prøver på nytt.

Som en valgfri utvidelse kan du utvide dokumentarbeidsflyten slik at den godtar TXT, PDF
og DOCX gjennom eksplisitte,
autoriserte dokumentreferanser. Implementer først ett format, og legg deretter til:

1. Et skjema med begrensede inndata, dokumenterte utdata og feil for formater som ikke støttes.
2. Enhetstester for uttrekk og klassifisering med fiktive testdata.
3. En SDK-integrasjonstest som kontrollerer faktisk oppdagelse og strukturerte resultater.
4. En feiltest som hindrer oppsummering når uttrekket mislykkes.
5. En parallell batch med begrenset omfang og en eksplisitt policy for delvise feil.
6. Et separat opplegg for idempotens og avstemming før du legger til skriveoperasjoner.

Registrer nøyaktige kommandoer og observerte resultater. Skill mellom det du testet og
det du ikke har testet. Lokale testdata beviser ikke at produksjonsmiljøets
autentisering, ytelse eller skyutrulling fungerer.

## Sammendrag

Målrettede verktøy med begrenset omfang og eksplisitte feil gjør arbeidsflyter enklere å teste.
Test applikasjonsatferd, faktiske MCP-meldinger og utrullingskontroller
hver for seg. Ved en usikker skriveoperasjon må du kontrollere målet før du prøver på nytt.

## Flere referanser

- [MCP `2026-07-28` spesifikasjon][spec]
- [Versjonering og kompatibilitet][versioning]
- [Verktøy, skjemaer, resultater og feil][tools]
- [Streamable HTTP][http]
- [Forespørsler med flere rundturer][mrtr]
- [Tasks-utvidelse](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Utgåtte funksjoner][deprecated]
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Microsoft Foundry-utviklerfellesskap](https://aka.ms/foundrydevs)

## Hva nå?

Forrige: [Praktisk implementering](../04-PracticalImplementation/README.md).
Valgfritt: [Trygge nye forsøk og sidecar-mønstre for pålitelighet][sidecar] går grundigere inn på
tilfellet med usikker skriving og vender tilbake til denne leksjonen.
Neste: [Kasusstudier](../09-CaseStudy/README.md).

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
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->