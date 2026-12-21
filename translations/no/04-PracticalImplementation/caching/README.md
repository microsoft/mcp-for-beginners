# Bufre en katalog uten å dele en leietakers data

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Middels. **Estimert tid:** 45–60 minutter, uten oppsett
og nedlastinger. Bruk CPython `3.13.17` og den offisielle `mcp` SDK-en `2.3.0`.

Før du begynner, fullfør [leksjonen om paginering](../pagination/README.md).
Den bruker samme katalogidé og de samme kommandoene.

Lær hvordan en server forteller klienter hvor lenge et resultat er ferskt, og hvem som kan
gjenbruke det. Se deretter SDK-klienten levere gjentatte lesinger fra hurtigbufferen. Den kjørbare
serveren [server](../../../../04-PracticalImplementation/caching/server.py) og [klient](../../../../04-PracticalImplementation/caching/client.py) bruker den offisielle SDK-en.
En [TypeScript-port](typescript/README.md) kjører de samme scenariene med
TypeScript-SDK-en.

## Læringsmål

- Angi `ttlMs` og `cacheScope` for et resultat, eller hent verdiene fra et hint som gjelder hele serveren.
- Forutsi hvilke klientkall som når serveren, og hvilke som leveres fra hurtigbufferen,
  og bevis det ved å telle forespørsler.
- Velg `cache_mode` verdier for ett enkelt kall: `use`, `refresh`, eller `bypass`.
- Hold private resultater innenfor én autorisasjonskontekst når et
  hurtigbufferlager deles.
- Ugyldiggjør en fersk oppføring når det kommer et endringsvarsel, og bufre aldri
  et nytt forsøk med (MRTR) flere tur-returer.
- Mål stabiliteten til promptprefikset separat fra treffraten for kataloghurtigbufferen.

## Hvorfor hurtigbufre?

En klient ber ofte om den samme listen eller ressursen mange ganger: før hver
modellrunde, etter en ny tilkobling eller når en bruker åpner et panel. Hvis svaret
ikke har endret seg, sløser hver forespørsel med tid og serverkapasitet. Den
[spesifikasjonen for hurtigbufring](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) lar serveren knytte to hint til et komplett resultat:

| Felt | Betydning | Eksempel i denne leksjonen |
| --- | --- | --- |
| `ttlMs` | Hvor mange millisekunder klienten kan regne resultatet som ferskt. `0` betyr at det blir foreldet umiddelbart. | Katalogliste: `60000`. Direktestatus: `0`. |
| `cacheScope` | `"public"` hvis resultatet ikke inneholder brukerspesifikke data, `"private"` hvis det gjør det. | Katalogelementer: `public`. Profil: `private`. |

Servere **MÅ** inkludere disse hintene i komplette resultater fra
`server/discover`, de fire listemetodene, og `resources/read`. Et
`input_required` resultat fra en
[utveksling med flere tur-returer](../../03-GettingStarted/18-multi-round-trip/README.md)
kan ikke bufres.

### En TTL er ikke et intervall for avspørring

Tenk på `ttlMs` som en «best før»-dato, ikke en vekkerklokke. Klienten kontrollerer
ferskheten når den trenger dataene, og henter dem på nytt bare hvis kopien er foreldet.
Spesifikasjonen sier at klienter **IKKE BØR** behandle TTL som et intervall for avspørring
som utløser automatisk ny henting i bakgrunnen. Implementasjoner som likevel velger
å foreta avspørringer **MÅ** bruke jitter og eksponentiell forsinkelse.

Testen for kald, varm og utløpt hurtigbuffer kontrollerer dette: Når en oppføring utløper,
endres ikke antallet forespørsler før koden leser oppføringen på nytt.

## Kjør hele eksemplet

Bruk Python fra denne katalogen `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Klienten starter serveren som en underprosess, leser noen ressurser mer enn
én gang og skriver ut hva den fikk tilbake. Hvert serversvar inneholder et tall som
øker for hver lesing som når serveren. Gjentatte tall betyr at
klienten leverte lesingen fra hurtigbufferen:

```json
{
  "supported_versions": ["2026-07-28"],
  "catalog": {"ttl_ms": 60000, "cache_scope": "public"},
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ]
}
```

Det faktiske resultatet er fordelt over flere linjer med innrykk. Slik leser du det:

- Den andre lesingen av elementet er et hurtigbuffertreff, så den gjentar svar 1.
- Direktestatus har `ttlMs: 0`, så begge lesingene når serveren.
- Den tredje profil-lesingen bruker `cache_mode="refresh"`. Den henter svar 5
  og lagrer det, så den fjerde lesingen bruker svar 5 på nytt.

Hvis PowerShell blokkerer aktivering, kjør `.\.venv\Scripts\python.exe` i stedet
for `python` for hver kommando.

## Forstå serveren

[server.py](../../../../04-PracticalImplementation/caching/server.py) bruker SDK-en på lavt nivå `Server` og angir hint på to
måter:

- **Hint for hele serveren.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  fyller ut begge feltene på hver `resources/list` side. Spesifikasjonen krever at
  hver side i én liste bruker samme `cacheScope`, og et hint for hele serveren
  sørger for det.
- **Verdier per resultat.** Behandleren `resources/read` returnerer `ttl_ms` og
  `cache_scope` for hver `ReadResourceResult`, fordi hver URI trenger
  forskjellige verdier. Et felt som behandleren angir, overstyrer alltid et hint for hele serveren.
  hint.

| Ressurs | `ttlMs` | `cacheScope` | Hvorfor |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Lik for alle og endres sjelden. |
| `account://profile` | `30000` | `private` | Innholdet avhenger av hvem som spør. |
| `status://live` | `0` | `private` | Endres ved hver lesing. |
| `report://export` | `30000` | `private` | Ber først om et format gjennom en utveksling med flere tur-returer. Klienten bufre det aldri, uansett hva hintene sier. |

`resources/list` returnerer disse seks ressursene tre om gangen, så den andre
siden har markøren `catalog-v1:3`. Profil- og rapportteksten angir
innringeren som `build_server(caller=...)` mottar den. Dette argumentet står i stedet for
identiteten som autentiseringsmellomvaren din slår opp; standardverdien er «den
innloggede brukeren».

Velg `public` bare når resultatet ikke inneholder noe som er spesifikt for innringeren.
En delt gateway eller proxy kan levere et offentlig resultat til enhver bruker, selv om
den opprinnelige forespørselen var autentisert.

## Forstå klienten

SDK-en `Client` bufrer som standard. `Client(server, mode="2026-07-28")` bruker et
privat hurtigbufferlager i minnet for den klienten og følger serverens hint. Hold
autorisasjonskonteksten fast i hele klientens levetid, også uten et
delt lager. Send `cache=None` for å slå av hurtigbufring.

Klienten bufre bare:

- Den **første siden** av `tools/list`, `prompts/list`, `resources/list`, og
  `resources/templates/list`. Fortsettelsessider med en markør når alltid
  serveren. En tom streng som markør regnes som en markør, ikke som den første
  siden.
- `resources/read` resultater, med URI som nøkkel.

Et kall som sender `meta` når alltid serveren og erstatter deretter den
bufrede oppføringen.

### Bufr aldri et MRTR-nytt forsøk

En [utveksling med flere tur-returer](../../03-GettingStarted/18-multi-round-trip/README.md)
besvarer en forespørsel med `resultType: "input_required"`, og klienten prøver deretter på nytt
med `inputResponses` og `requestState`. Spesifikasjonen sier at mellomliggende
resultater med `resultType: "input_required"` ikke kan bufres og ikke inneholder
hurtigbufferhint. Den sier også at resultater fra gjentatte forespørsler gjennom
mekanismen for forespørsler med flere tur-returer – det vil si forespørsler som inneholder
`inputResponses` eller `requestState`—**IKKE MÅ** bufres, fordi de avhenger av
inndata som ikke inngår i hurtigbuffernøkkelen.

`report://export` viser hvorfor. Det endelige resultatet inneholder `ttlMs: 30000` og
`cacheScope: "private"`, men teksten avhenger av formatet brukeren valgte.
Hvis klienten bufret det bare under URI-en, ville neste lesing gjenbrukt
det forrige svaret uten å spørre på nytt.

Python SDK-klienten følger regelen for deg. Den bufrer aldri et resultat
som ble nådd via `input_required`, og et kall som du starter med
`input_responses` eller `request_state` når alltid serveren uten å
lese fra eller skrive til hurtigbufferen. Hver runde teller som en reell forespørsel: to
lesinger av `report://export` når serveren fire ganger.

### Velg en hurtigbuffermodus

Hvert kall som kan bufres, godtar en `cache_mode`:

| `cache_mode` | Leser fra hurtigbufferen? | Skriver til hurtigbufferen? | Brukes når |
| --- | --- | --- | --- |
| `"use"` (standard) | Ja | Ja | Vanlige lesinger. |
| `"refresh"` | Nei | Ja | Du vet at dataene er endret, for eksempel etter din egen skriving. |
| `"bypass"` | Nei | Nei | Du trenger et ferskt svar én gang, uten å påvirke hurtigbufferen. |

### Når oppføringer fjernes

En TTL er ikke den eneste grunnen til at en oppføring blir foreldet. Klienten fjerner også oppføringer:

- En listes første side når en fortsettelsesmarkør returnerer `-32602`
  (`Invalid Params`). Spesifikasjonen sier at hvis en markør blir
  ugyldig, **BØR** klienten forkaste alle bufrede sider og hente dem på nytt fra
  begynnelsen.
- En liste eller ressurs når en tilhørende endringshendelse kommer via en
  `subscriptions/listen` strøm. Leksjonen om
  [abonnementer](../../03-GettingStarted/19-subscriptions/README.md)
  viser selve strømmen.

### Ugyldiggjør hurtigbufferen ved et endringsvarsel

Spesifikasjonen sier at når et relevant varsel mottas mens et bufret svar fortsatt er
ferskt, **ugyldiggjør** varselet det bufrede
svaret, som da skal regnes som umiddelbart foreldet. I `2026-07-28`, kommer endringsvarsler via en
strøm, så du mottar dem bare `subscriptions/listen` mens en
blokk er åpen. `client.listen(...)` I Python SDK-en er denne ugyldiggjøringen

automatisk **Du skriver ingen**. kode for fjerning. Mens en lyttestrøm er åpen, fjerner klienten de tilhørende
oppføringene før løkken din mottar hendelsen:
Hendelse

| Oppføringer SDK-en fjerner | Verktøylisten er endret |
| --- | --- |
| Den bufrede | første siden. `tools/list` Promptlisten er endret |
| Den bufrede | første siden. `prompts/list` Ressurslisten er endret |
| Den bufrede | og `resources/list` første siden. En listeendring fjerner ikke `resources/templates/list` oppføringer. `resources/read` Ressurs oppdatert |
| Den bufrede | oppføringen bare for den URI-en. `resources/read` Dermed når neste lesing etter hendelsen serveren nøyaktig én gang, og |

lesingen etter det blir varm igjen. Hvis du får vite om en endring på en annen måte,
for eksempel via en webhook, sender du
ved neste lesing selv. `cache_mode="refresh"` kobler en

`build_server(bus=...)` behandler til en `subscriptions/listen` hendelsesbuss i minnet, slik at testene kan publisere en endring mens en oppføring
fortsatt er fersk.
Del et hurtigbufferlager på en trygg måte

## En gateway eller vert for flere brukere som deler et lager, må skille mellom

autorisasjons **kontekster
– ikke bare brukere. Samme subjekt kan ha forskjellige omfang,**, leietakere, legitimasjoner eller gjeldende tillatelser. Spesifikasjonen sier at private
hurtigbuffere
ikke må **deles på tvers av autorisasjonskontekster, inkludert** forskjellige tilgangstokener.
Den

hjelperen i `AuthorizationContext` client.py [oppretter en partisjon](../../../../04-PracticalImplementation/caching/client.py) basert på utsteder, subjekt, leietaker, målgruppe, gjeldende omfang, legitimasjons
identitet og revisjon av autorisasjonspolicyen. Den sorterer omfangene før feltene hashes,
slik at rekkefølgen på omfangene ikke endrer partisjonen.
Dette kjørbare konfigurasjonseksemplet bruker

testdata **ikke ekte**, autentisering. I en applikasjon fyller du ut hvert felt fra pålitelig
autentiserings- og autorisasjonsmellomvare etter at den har validert legitimasjonen
og slått opp gjeldende tillatelser:
er obligatorisk med et tilpasset lager. Bruk aldri bare hovedidentifikatoren

```python
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from client import AuthorizationContext

context = AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://contoso.example/mcp",
    scopes=frozenset({"profile:read"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)
store = InMemoryResponseCacheStore()
cache = CacheConfig(
    store=store,
    partition=context.cache_partition(),
    target_id="https://contoso.example/mcp",
)
```

- `partition` eller stol på
  , et verktøyargument eller uvaliderte tokenkrav for å `clientInfo`velge den. Hashing av felter validerer ikke legitimasjon eller gir tillatelser.
  er en ugjennomsiktig identifikator som pålitelig mellomvare tildeler til
- `credential_id` én validert legitimasjon. Endre den ved tokenrotasjon, selv om subjektet
  og omfangene er uendret. Ikke legg bærertokener i hurtigbuffernøkler eller logger.
  endres når gjeldende autorisasjon endres, for eksempel ved
- `policy_revision` tilbaketrekking av en tillatelse uten et nytt token. Dette eksemplet bruker en policy basert på omfang;
  ta med eventuelle flere roller eller krav som policyen din er avhengig av, eller
  deaktiver gjenbruk av hurtigbufferen hvis du ikke kan identifisere tilsvarende kontekster pålitelig.
  Opprett en ny
- med den nye partisjonen hver gang `Client` noen av disse **feltene for** konteksten endres, inkludert reduserte omfang for samme subjekt.
  Ikke gjenbruk den gamle klienten etter en autorisasjonsendring.
  Ikke gjenbruk den gamle klienten etter en autorisasjonsendring.
- `target_id` identifiserer serveren. Det er påkrevd med et egendefinert lager når
  serveren ikke er en URL, for eksempel en stdio-underprosess.

Autentiser og autoriser før du slår opp bufrede private data. En TTL
forlenger ikke gyldigheten til en legitimasjon, og `cacheScope` erstatter ikke
tilgangskontroller per ressurs. Profilteksten og kontekstverdiene i dette laboratoriet er
testdata; laboratoriet implementerer ikke en tokenvalidator eller en autorisasjonstjeneste.

> [!WARNING]
> `share_public=True` deler oppføringer som serveren har merket som `"public"` til hver
> partisjon som også aktiverer dette. Aktiver det bare for servere du stoler på at
> merker resultatene riktig. Et privat resultat med feil merking ville lekke
> mellom brukere. Private oppføringer deles aldri, uansett denne innstillingen.

## Tell forespørslene som når serveren

En hurtigbuffertest som bare inspiserer klienttilstanden, kan bestå selv om klienten fortsatt
kaller serveren, eller serverer én innringers data til en annen. Serveren i laboratoriet
registrerer alle forespørslene som behandlerne mottar, som `(method, cursor or
URI)` par i `Counters.requests`. TypeScript-porteringen beholder den samme registreringen
i `RequestLog`. Hver test kontrollerer denne registreringen og bruker en testklokke
i stedet for å vente på at en TTL skal utløpe.

| Scenario | Forespørsler som når serveren | Python-test | TypeScript-test |
| --- | --- | --- | --- |
| Kald lesing | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Varm lesing innenfor TTL-en | 0 flere | Samme test | Samme test |
| Utløpt lesing | 1 til ved neste lesing. Utløp alene sender ingenting. | Samme test | Samme test |
| Ulike markører | 1 for den første siden, deretter 1 for hvert fortsettelseskall, også når en markør gjentas | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Tom markør `""` | 1, sendt som en markør. Den bufrede første siden serveres ikke. | Samme Python-test, og [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Bytte av innringer i et delt lager | 1 per autorisasjonskontekst for den private profilen, altså 2 for to innringere. Ingen av innringerne ser noen gang den andres oppføring. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Ressurslisten endres mens listen er fersk | 1 til, én gang. Senere lesinger er varme igjen, og leste oppføringer forblir bufret. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Ressurs oppdatert | 1 til, bare for den URI-en | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR-utveksling eller forhåndsdefinert nytt forsøk | Hver runde, hver gang: 2 per fullført lesing, 1 per forhåndsdefinert nytt forsøk | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

TypeScript-porteringen [TypeScript-porteringen](typescript/README.md) har noen forskjeller som du kan
se i antallene. Klienten går gjennom hver side ved et kall uten markør og bufrer den sammensatte listen, så en kald liste sender to
`listResources()` forespørsler her. Den fjerner ikke bufrede sider ved
, så laboratoriet oppdaterer `-32602`dem selv. Den
bufrer også et resultat som er nådd via `readResource()` så TypeScript-laboratoriet kjører MRTR-rundene utenfor hurtigbufferen.
`input_required`Mål stabiliteten til promptprefikset separat

### Mål stabiliteten til promptprefikset separat

Et treff i katalogbufferen sparer en MCP-forespørsel. En promptbuffer hos en modelltilbyder
sparer noe annet: den gjenbruker bare arbeid når starten av prompten er
identisk byte for byte med forrige gang. Dette er to ulike tall, så
mål dem separat.

[client.py](../../../../04-PracticalImplementation/caching/client.py) gjengir katalogen for en modellprompt med
`catalog_prompt_prefix()`. Den beholder serverens rekkefølge og utelater
alt som endres ved hver henting. Over fem modellrunder (kald, varm, utløpt,
etter en listeendring og deretter varm igjen),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
registrerer begge tallene:

| Måling | Resultat over fem runder | Hvorfor |
| --- | --- | --- |
| Treffrate for katalogbufferen | 2 av 5 lesinger av første side | Utløp og listeendringen tvinger begge fram en ny henting. |
| Stabilt promptprefiks | 1 unikt prefiks | Kataloginnholdet endret seg ikke, så en ny henting gjengir de samme bytene. |
| Prefiks med hentetidspunkt | 5 unike prefikser | Én flyktig verdi hindrer gjenbruk av promptbufferen, selv ved et buffertreff. |

Lav treffrate for katalogen trenger ikke å koste deg gjenbruk av promptbufferen, og en
høy treffrate garanterer det ikke. Øvelse: gjengi modellvendt tekst kun fra
kataloginnholdet, i en stabil rekkefølge, og hold tidsstempler og forespørsels-ID-er
ute av promptprefikset. Promptbufring hører til hos modelltilbyderen,
ikke MCP, og dette laboratoriet kaller ikke en modell eller måler en tilbyders buffer.

### Vis at isolasjonstesten kan feile

Øvelse: Når du har skrevet en isolasjonstest, ødelegg koden den beskytter, og
kontroller at testen feiler av den forventede grunnen. I
[client.py](../../../../04-PracticalImplementation/caching/client.py), la `cache_partition()` returnere den samme strengen for
hver kontekst, og kjør deretter:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob mottar nå Alices bufrede profil, og testen feiler. Utdataene
inneholder:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Angre endringen og kjør testen igjen før du fortsetter. En test som fortsatt
består med en konstant partisjon, viser ikke at innringerne holdes adskilt.

## Valider oppførselen

Bufringstestene [bufringstestene](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) kjører ekte SDK-klienter
mot denne serveren. De bruker en testklokke i stedet for å vente. De
bekrefter at:

- Hintet for listen følges helt til nøyaktig `ttlMs` har gått, og deretter hentes listen på nytt.
- Fortsettelsessider når alltid serveren, og en foreldet markør fjerner den
  bufrede første siden.
- `ttlMs: 0`, `refresh`og `bypass` oppfører seg som beskrevet i tabellen ovenfor.
- I et delt lager henter en ny hovedidentitet private resultater på nytt. Når
  `share_public` er aktivert hos begge klientene, gjenbrukes offentlige resultater, men
  private resultater gjør det ikke.
- Samme subjekt gjenbruker en privat oppføring bare med samme autorisasjons
  kontekst. Reduserte omfang, en rotert legitimasjon, en endret policyrevisjon
  eller en annen leietaker tvinger alle fram en ny lesing, selv med `share_public=True`.
- Kalde, varme og utløpte lesinger, ulike markører, bytte av innringer, en liste
  endret, en ressursoppdatering og MRTR-runder sender nøyaktig forespørslene i
  [tabellen over forespørselstelling](#count-the-requests-that-reach-the-server).
- Stabiliteten til promptprefikset måles separat fra treff
  raten for katalogbufferen: ett prefiks over fem runder, mens bare to av dem treffer hurtigbufferen.
- Den dokumenterte klienten skriver ut resultatet som vises tidligere.

Pagineringstestene [pagineringstestene](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) kontrollerer at
en tom markør og en utelatt markør håndteres hver for seg.

Kjør Python-testpakken fra denne katalogen:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Hvis du vil kjøre de samme scenarioene i TypeScript, følger du
[TypeScript-porteringen](typescript/README.md).

## Fortsett læringen

**Kontroller:** En server returnerer `ttlMs: 300000` for `tools/list`. Bør klienten din
kalle `tools/list` hvert femte minutt? Nei. TTL-en forteller klienten hvor
lenge kopien forblir fersk. Hent listen på nytt neste gang du trenger den, hvis
kopien er foreldet.

Deretter kan du lære hvordan endringshendelser erstatter polling i
[leksjonen om abonnementer](../../03-GettingStarted/19-subscriptions/README.md), eller
gå tilbake til [praktisk implementering](../README.md).

## Kildeproveniens

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`, og `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` og `@modelcontextprotocol/server@2.4.0`
  for [TypeScript-porteringen](typescript/README.md).
- [Bufringsspesifikasjon](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  og [endringsloggen for 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Pagineringens spesifikasjon](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->