# Cachelagra en katalog utan att dela en hyresgästs data

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Medel. **Beräknad tid:** 45–60 minuter, exklusive konfiguration
och nedladdningar. Använd CPython `3.13.17` och den officiella `mcp` SDK:n `2.3.0`.

Innan du börjar slutför du [lektionen om sidnumrering](../pagination/README.md).
Den använder samma katalogidé och samma kommandon.

Lär dig hur en server talar om för klienter hur länge ett resultat är färskt och vem som får
återanvända det. Se sedan SDK-klienten leverera upprepade läsningar från sin cache. Den körbara
servern [servern](../../../../04-PracticalImplementation/caching/server.py) och [klienten](../../../../04-PracticalImplementation/caching/client.py) använder den officiella SDK:n.
En [TypeScript-port](typescript/README.md) kör samma scenarier med
TypeScript-SDK:n.

## Lärandemål

- Ange `ttlMs` och `cacheScope` för ett resultat, eller hämta värdena från en ledtråd som gäller hela servern.
- Förutsäg vilka klientanrop som når servern och vilka som besvaras från cachen,
  och bevisa det genom att räkna förfrågningar.
- Välj `cache_mode` värden för ett enskilt anrop: `use`, `refresh`, eller `bypass`.
- Håll privata resultat inom en och samma auktoriseringskontext när ett cacheminne
  delas.
- Ogiltigförklara en färsk post när en ändringsavisering anländer och cachelagra aldrig
  en (MRTR-) återförsök med flera turer.
- Mät stabiliteten hos promptprefix separat från träfffrekvensen i katalogcachen.

## Varför cachelagra?

En klient frågar ofta efter samma lista eller resurs många gånger: före varje
modelltur, efter en återanslutning eller när en användare öppnar en panel. Om svaret
inte har ändrats slösar varje förfrågan tid och serverkapacitet. Specifikationen
[om cachelagring](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) låter servern bifoga två ledtrådar till ett fullständigt resultat:

| Fält | Betydelse | Exempel i den här lektionen |
| --- | --- | --- |
| `ttlMs` | Hur många millisekunder klienten får betrakta resultatet som färskt. `0` betyder att resultatet omedelbart är inaktuellt. | Kataloglista: `60000`. Live-status: `0`. |
| `cacheScope` | `"public"` om resultatet inte innehåller användarspecifika data, `"private"` om det gör det. | Katalogobjekt: `public`. Profil: `private`. |

Servrar **måste** inkludera dessa ledtrådar i fullständiga resultat från
`server/discover`, de fyra listmetoderna och `resources/read`. Ett
`input_required` resultat från ett
[utbyte med flera turer](../../03-GettingStarted/18-multi-round-trip/README.md)
kan inte cachelagras.

### En TTL är inte ett intervall för avfrågning

Se `ttlMs` som ett bäst före-datum, inte en väckarklocka. Klienten kontrollerar
aktualiteten när den behöver data och hämtar på nytt endast om kopian är inaktuell.
Specifikationen säger att klienter **BÖR INTE** behandla TTL som ett intervall för avfrågning
som utlöser automatiska bakgrundshämtningar. Implementeringar som ändå väljer
att avfråga **MÅSTE** använda jitter och exponentiell backoff.

Testet med kallt, varmt och utgånget kontrollerar detta: när en post går ut
ändras inte antalet förfrågningar förrän koden läser posten igen.

## Kör hela exemplet

Använd Python från den här katalogen `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Klienten startar servern som en underprocess, läser vissa resurser mer än
en gång och skriver ut vad som kom tillbaka. Varje serversvar innehåller ett tal som
ökar för varje läsning som når servern. Samma tal betyder att klienten levererade läsningen
från sin cache:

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

Den faktiska utdata är indenterad över fler rader. Tolka den så här:

- Den andra läsningen av objektet är en cacheträff och upprepar därför svar 1.
- Live-status har `ttlMs: 0`, så båda läsningarna når servern.
- Den tredje profilavläsningen använder `cache_mode="refresh"`. Den hämtar svar 5
  och lagrar det, så den fjärde läsningen återanvänder svar 5.

Om PowerShell blockerar aktiveringen kör du `.\.venv\Scripts\python.exe` i stället för
för varje kommando. `python` för varje kommando.

## Förstå servern

[server.py](../../../../04-PracticalImplementation/caching/server.py) använder SDK:ns lågnivå-API `Server` och anger ledtrådar på två
sätt:

- **Ledtråd för hela servern.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  fyller i båda fälten på varje `resources/list` sida. Specifikationen kräver att
  varje sida i en lista använder samma `cacheScope`, och en ledtråd för hela servern
  ser till att det stämmer.
- **Värden per resultat.** Hanteraren `resources/read` returnerar `ttl_ms` och
  `cache_scope` för varje `ReadResourceResult`, eftersom varje URI behöver
  olika värden. Ett fält som hanteraren anger har alltid företräde framför en ledtråd
  för hela servern.

| Resurs | `ttlMs` | `cacheScope` | Varför |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Samma för alla och ändras sällan. |
| `account://profile` | `30000` | `private` | Innehållet beror på vem som frågar. |
| `status://live` | `0` | `private` | Ändras vid varje läsning. |
| `report://export` | `30000` | `private` | Begär ett format genom ett utbyte med flera turer först. Klienten cachelagrar det aldrig, oavsett vad ledtrådarna säger. |

`resources/list` returnerar dessa sex resurser tre åt gången, så den andra
sidan har markören `catalog-v1:3`. Profil- och rapporttexten anger den
anropare som `build_server(caller=...)` tar emot resultatet. Argumentet står för
identiteten som din autentiseringsmiddleware fastställer; standardvärdet är ”den
inloggade användaren”.

Välj `public` endast när resultatet inte innehåller något som är specifikt för anroparen.
En delad gateway eller proxy kan leverera ett offentligt resultat till alla användare, även om
den ursprungliga förfrågan var autentiserad.

## Förstå klienten

SDK:n `Client` cachelagrar som standard. `Client(server, mode="2026-07-28")` Den använder ett
privat cacheminne i minnet för den klienten och följer serverns ledtrådar. Behåll
dess auktoriseringskontext oförändrad under klientens livstid, även utan ett
delat cacheminne. Skicka `cache=None` för att stänga av cachelagring.

Klienten cachelagrar endast:

- Den **första sidan** av `tools/list`, `prompts/list`, `resources/list`, och
  `resources/templates/list`. Fortsättningssidor med en markör når alltid
  servern. En tom sträng som markör räknas som en markör, inte som den första
  sidan.
- `resources/read` resultat, nycklade efter URI.

Ett anrop som skickar `meta` når alltid servern och ersätter sedan den
cachelagrade posten.

### Cachelagra aldrig ett MRTR-återförsök

Ett [utbyte med flera turer](../../03-GettingStarted/18-multi-round-trip/README.md)
besvarar en förfrågan med `resultType: "input_required"`, sedan försöker klienten igen
med `inputResponses` och `requestState`. Specifikationen säger att mellanliggande
resultat med `resultType: "input_required"` inte kan cachelagras och saknar
cacheledtrådar. Den säger också att resultat som skapas genom att försöka igen med en förfrågan via
mekanismen för förfrågningar med flera turer – det vill säga förfrågningar som innehåller
`inputResponses` eller `requestState`—**FÅR INTE** cachelagras, eftersom de beror på
indata som inte ingår i cache-nyckeln.

`report://export` visar varför. Det slutliga resultatet innehåller `ttlMs: 30000` och
`cacheScope: "private"`, men texten beror på vilket format användaren valde.
Om klienten cachelagrade resultatet enbart under URI:n skulle nästa läsning återanvända
det föregående svaret utan att fråga igen.

Python SDK-klienten följer regeln åt dig. Den cachelagrar aldrig ett resultat
som nås via `input_required`, och ett anrop som du initierar med
`input_responses` eller `request_state` når alltid servern utan att
läsa eller skriva i cachen. Varje omgång räknas som en riktig förfrågan: två
läsningar av `report://export` når servern fyra gånger.

### Välj ett cacheläge

Varje anrop som kan cachelagras godtar en `cache_mode`:

| `cache_mode` | Läser från cachen? | Skriver till cachen? | Använd när |
| --- | --- | --- | --- |
| `"use"` (standard) | Ja | Ja | Vanliga läsningar. |
| `"refresh"` | Nej | Ja | Du vet att data har ändrats, till exempel efter en egen skrivning. |
| `"bypass"` | Nej | Nej | Du behöver ett enstaka färskt svar utan att påverka cachen. |

### När poster tas bort

En TTL är inte det enda som kan göra en post inaktuell. Klienten tar också bort:

- Den första sidan i en lista när en fortsättningsmarkör returnerar `-32602`
  (`Invalid Params`). Specifikationen säger att om en markör blir
  ogiltig bör klienten **BÖR** kasta alla cachelagrade sidor och hämta på nytt från
  början.
- En lista eller resurs när en matchande ändringshändelse anländer via en
  `subscriptions/listen` ström. Lektionen om
  [prenumerationer](../../03-GettingStarted/19-subscriptions/README.md)
  visar själva strömmen.

### Ogiltigförklara vid en ändringsavisering

Specifikationen säger att när en relevant avisering tas emot medan ett
cachelagrat svar fortfarande är färskt, **ogiltigförklarar aviseringen** det cachelagrade
svaret, som då ska betraktas som omedelbart inaktuellt. I `2026-07-28`, kommer ändringsaviseringar via en
ström, så du får dem bara `subscriptions/listen` medan ett
block är öppet. `client.listen(...)` I Python SDK:n är den här ogiltigförklaringen

automatisk **Du behöver inte skriva någon**. kod för borttagning. Medan en lyssningsström är öppen tar klienten bort matchande
poster innan loopen tar emot händelsen:
Händelse

| Poster som SDK:n tar bort | Verktygslistan ändrad |
| --- | --- |
| Den cachelagrade | första sidan. `tools/list` Promptlistan ändrad |
| Den cachelagrade | första sidan. `prompts/list` Resurslistan ändrad |
| Den cachelagrade | och `resources/list` första sidan. En liständring tar inte bort `resources/templates/list` poster. `resources/read` Resurs uppdaterad |
| Den cachelagrade | posten endast för den URI:n. `resources/read` Så den första läsningen efter händelsen når servern exakt en gång, och |

läsningen efter den blir varm igen. Om du får kännedom om en ändring på något annat sätt,
till exempel via en webhook, skickar du
vid nästa läsning själv. `cache_mode="refresh"` kopplar en

`build_server(bus=...)` hanterare till en `subscriptions/listen` händelsebuss i minnet, så att testerna kan publicera en ändring medan en post fortfarande är
färsk.
Dela ett cacheminne på ett säkert sätt

## En gateway eller värd för flera användare som delar ett cacheminne måste separera

auktoriserings **kontexter
– inte bara användare. Samma subjekt kan ha olika omfång,**, hyresgäster, autentiseringsuppgifter eller gällande behörigheter. Specifikationen säger att privata
cacheminnen
inte får **delas mellan auktoriseringskontexter, inklusive** olika åtkomsttoken.
Hjälpfunktionen

i `AuthorizationContext` client.py [skapar en partition](../../../../04-PracticalImplementation/caching/client.py) utifrån utfärdare, subjekt, hyresgäst, målgrupp, gällande omfång, autentiseringsuppgiftens
identitet och auktoriseringsprincipens version. Den sorterar omfången före hashningen
av fälten, så ordningen på omfången ändrar inte partitionen.
Det här körbara konfigurationsexemplet använder

testfixturer **och inte riktig**, autentisering. I en applikation fyller du i varje fält från betrodd
autentiserings- och auktoriseringsmiddleware efter att den har validerat autentiseringsuppgiften
och fastställt de gällande behörigheterna:
krävs med ett anpassat cacheminne. Använd aldrig endast huvudmannens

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

- `partition` ID och lita inte på
  , ett verktygsargument eller ovaliderade tokenanspråk för att `clientInfo`välja det. Hashning av fält validerar inte autentiseringsuppgifter och beviljar inte behörighet.
  är en ogenomskinlig identifierare som betrodd middleware tilldelar
- `credential_id` en validerad autentiseringsuppgift. Ändra den vid tokenrotation, även om subjekt
  och omfång är oförändrade. Lägg inte åtkomsttoken i cache-nycklar eller loggar.
  ändras när den gällande auktoriseringen ändras, till exempel vid
- `policy_revision` återkallad behörighet utan en ny token. Det här exemplet använder en omfångsbaserad
  princip; ta med eventuella ytterligare roller eller anspråk som principen beror på, eller
  stäng av återanvändning av cache om du inte på ett tillförlitligt sätt kan identifiera likvärdiga kontexter.
  Skapa en ny
- med den nya partitionen när `Client` något **av dessa** kontextfält ändras, inklusive minskade omfång för samma subjekt.
  Återanvänd inte den gamla klienten efter en ändring av auktoriseringen.
  Använd inte den gamla klienten igen efter en ändring av auktoriseringen.
- `target_id` identifierar servern. Det krävs tillsammans med ett anpassat lager när
  servern inte är en URL, till exempel en stdio-underprocess.

Autentisera och auktorisera innan du slår upp cachade privata data. En TTL
förlänger inte en autentiseringsuppgifts giltighet och `cacheScope` ersätter inte
åtkomstkontroller per resurs. Profiltexten och kontextvärdena i det här labbet är
testdata; labbet implementerar ingen tokenvalidator eller behörighetstjänst.

> [!WARNING]
> `share_public=True` visar poster som servern har markerat `"public"` för varje
> partition som också aktiverar det. Aktivera det bara för servrar som du litar på när det gäller att
> märka sina resultat korrekt. Ett felmärkt privat resultat skulle läcka
> mellan användare. Privata poster delas aldrig, oavsett den här inställningen.

## Räkna begärandena som når servern

Ett cachetest som bara granskar klientens tillstånd kan godkännas trots att klienten fortfarande
anropar servern, eller visar en anropares data för en annan. Servern i labbet
registrerar varje begäran som dess hanterare tar emot, som `(method, cursor or
URI)` par i `Counters.requests`. TypeScript-porten behåller samma registrering
i `RequestLog`. Varje test kontrollerar den registreringen och använder en testklocka
i stället för att vänta på att en TTL ska löpa ut.

| Scenario | Begäranden som når servern | Python-test | TypeScript-test |
| --- | --- | --- | --- |
| Kall läsning | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Varm läsning inom TTL | 0 fler | Samma test | Samma test |
| Utgången läsning | 1 till vid nästa läsning. Utgången i sig skickar ingenting. | Samma test | Samma test |
| Olika markörer | 1 för den första sidan, sedan 1 för varje fortsättningsanrop, även med en upprepad markör | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Tom markör `""` | 1, skickas som en markör. Den första cachade sidan visas inte. | Samma Python-test, och [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Byte av anropare i ett delat lager | 1 per auktoriseringskontext för den privata profilen, alltså 2 för två anropare. Ingen av anroparna ser någonsin den andras post. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Resurslistan ändras medan listan fortfarande är färsk | 1 till, en gång. Senare läsningar är varma igen och lästa poster förblir cachade. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Resursen uppdaterades | 1 till, endast för den URI:n | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR-utbyte eller försådd återförsökning | Varje omgång, varje gång: 2 per slutförd läsning, 1 per försådd återförsökning | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

TypeScript-porten [TypeScript-porten](typescript/README.md) har några skillnader som du kan
se i antalen. Klienten går igenom varje sida vid ett anrop utan markör
`listResources()` och cachar den sammanslagna listan, så en kall listning skickar två
begäranden här. Den rensar inte cachade sidor vid `-32602`, så labbet uppdaterar
dem självt. Den `readResource()` cachar också ett resultat som nås via
`input_required`, så TypeScript-labbet utför MRTR-omgångarna utanför cachen.

### Mät stabiliteten hos promptprefixet separat

En träff i katalogcachen sparar en MCP-begäran. En promptcache hos en modellleverantör
sparar något annat: den återanvänder arbete bara när början av prompten är
identisk byte för byte med föregående gång. Det här är två olika värden, så
mät dem separat.

[client.py](../../../../04-PracticalImplementation/caching/client.py) återger katalogen för en modellprompt med
`catalog_prompt_prefix()`. Den behåller serverns ordning och utelämnar
allt som ändras vid varje hämtning. Under fem modellomgångar (kall, varm, utgången,
efter en liständring och sedan varm igen),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
registreras båda värdena:

| Mätvärde | Resultat under fem omgångar | Varför |
| --- | --- | --- |
| Träfffrekvens för katalogcachen | 2 av 5 läsningar av den första sidan | Både utgången och liständringen tvingar fram en ny hämtning. |
| Stabilt promptprefix | 1 unikt prefix | Kataloginnehållet ändrades inte, så en ny hämtning återger samma byte. |
| Prefix med hämtningstidstämpel | 5 unika prefix | Ett enda flyktigt värde förhindrar återanvändning av promptcachen, även vid en cacheträff. |

En låg träfffrekvens i katalogcachen behöver inte innebära att du förlorar möjligheten att återanvända promptcachen, och en
hög träfffrekvens garanterar det inte. Övning: återge texten som visas för modellen
enbart utifrån kataloginnehållet, i en stabil ordning, och håll tidsstämplar och begärande-ID:n
borta från promptprefixet. Promptcachelagring hör till modellleverantören,
inte till MCP, och det här labbet anropar ingen modell eller mäter en leverantörs cache.

### Visa att isoleringstestet kan misslyckas

Övning: när du har skrivit ett isoleringstest, ändra koden som det skyddar och
kontrollera att testet misslyckas av den anledning du förväntar dig. I
[client.py](../../../../04-PracticalImplementation/caching/client.py), ändra så att `cache_partition()` returnerar samma sträng för
varje kontext och kör sedan:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob får nu Alices cachade profil och testet misslyckas. Utdatan
innehåller:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Ångra ändringen och kör testet igen innan du fortsätter. Ett test som fortfarande
godkänns med en konstant partition bevisar inte att anropare hålls åtskilda.

## Verifiera beteendet

De [cachetesterna](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) kör riktiga SDK-klienter
mot den här servern. De använder en testklocka i stället för att vänta. De
verifierar att:

- Listtipset respekteras tills exakt `ttlMs` har passerat, varefter listan hämtas på nytt.
- Fortsättningssidor når alltid servern, och en inaktuell markör rensar den
  cachade första sidan.
- `ttlMs: 0`, `refresh`, och `bypass` fungerar enligt beskrivningen i tabellen ovan.
- I ett delat lager hämtar en andra principal privata resultat på nytt. Med
  `share_public` aktiverat hos båda klienterna återanvänds offentliga resultat, men
  privata resultat gör det inte.
- Samma subjekt återanvänder en privat post endast med samma auktoriserings-
  kontext. Begränsade omfång, en roterad autentiseringsuppgift, en ändrad policyrevision
  eller en annan klient tvingar alltid fram en ny läsning, även med `share_public=True`.
- Kalla, varma och utgångna läsningar, olika markörer, ett byte av anropare, en liständring, en resursuppdatering och MRTR-omgångar skickar exakt det antal begäranden som anges i
  tabellen över antal begäranden
  [tabellen över antal begäranden](#count-the-requests-that-reach-the-server).
- Promptprefixets stabilitet mäts separat från träfffrekvensen för
  katalogcachen: ett prefix under fem omgångar, medan bara två av dem ger en cacheträff.
- Den dokumenterade klienten skriver ut resultatet som visades tidigare.

De [pagineringstesterna](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) kontrollerar att
en tom markör och en utelämnad markör hanteras separat.

Kör Python-testsviten från den här katalogen:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Om du vill köra samma scenarier i TypeScript följer du
[TypeScript-porten](typescript/README.md).

## Fortsätt lära dig

**Kontrollera:** En server returnerar `ttlMs: 300000` för `tools/list`. Bör din
klient anropa `tools/list` var femte minut? Nej. TTL anger hur
länge dess kopia förblir aktuell. Hämta listan igen när du behöver den nästa gång, om
kopian då är inaktuell.

Lär dig härnäst hur ändringshändelser ersätter avfrågning i
[prenumerationslektionen](../../03-GettingStarted/19-subscriptions/README.md), eller
gå tillbaka till [praktisk implementering](../README.md).

## Källornas ursprung

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`, och `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` och `@modelcontextprotocol/server@2.4.0`
  för [TypeScript-porten](typescript/README.md).
- [Cachelagringsspecifikationen](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  och [ändringsloggen från 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Pagineringens specifikation](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->