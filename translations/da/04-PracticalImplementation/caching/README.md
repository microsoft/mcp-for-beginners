# Cache et katalog uden at dele en tenants data

Denne lektion er målrettet [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mellemniveau. **Anslået tid:** 45–60 minutter, eksklusive opsætning
og downloads. Brug CPython `3.13.17` og det officielle `mcp` SDK `2.3.0`.

Gennemfør [lektionen om paginering](../pagination/README.md).
før du begynder. Den bruger den samme katalogidé og de samme kommandoer.

Lær, hvordan en server fortæller klienter, hvor længe et resultat er aktuelt, og hvem der må
genbruge det. Se derefter SDK-klienten levere gentagne læsninger fra sin cache. Den kørbare
server [server](../../../../04-PracticalImplementation/caching/server.py) og [klient](../../../../04-PracticalImplementation/caching/client.py) bruger det officielle SDK.
En [TypeScript-port](typescript/README.md) kører de samme scenarier med
TypeScript SDK'et.

## Læringsmål

- Angiv `ttlMs` og `cacheScope` for et resultat, eller udfyld dem ud fra et hint, der gælder for hele serveren.
- Forudsig, hvilke klientkald der når serveren, og hvilke der leveres fra cachen,
  og bevis det ved at tælle anmodninger.
- Vælg `cache_mode` værdier for et enkelt kald: `use`, `refresh`, eller `bypass`.
- Hold private resultater inden for én autorisationskontekst, når et cachelager
  deles.
- Ugyldiggør en aktuel post, når der kommer en ændringsmeddelelse, og cache aldrig
  en (MRTR) genanmodning med flere rundrejser.
- Mål stabiliteten af promptpræfikser separat fra katalogcache-hit-raten.

## Hvorfor cache?

En klient beder ofte om den samme liste eller ressource mange gange: før hver
modelrunde, efter en genforbindelse eller når en bruger åbner et panel. Hvis svaret
ikke har ændret sig, spilder hver anmodning tid og serverkapacitet.
[Cachespecifikationen](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) lader serveren knytte to hints til et fuldstændigt resultat:

| Felt | Betydning | Eksempel i denne lektion |
| --- | --- | --- |
| `ttlMs` | Hvor mange millisekunder klienten må betragte resultatet som aktuelt. `0` betyder, at det straks er forældet. | Katalogliste: `60000`. Live-status: `0`. |
| `cacheScope` | `"public"` hvis resultatet ikke indeholder brugerspecifikke data, `"private"` hvis det gør. | Katalogelementer: `public`. Profil: `private`. |

Servere **SKAL** medtage disse hints i fuldstændige resultater fra
`server/discover`, de fire listemetoder og `resources/read`. Et
`input_required` resultat fra en
[udveksling med flere rundrejser](../../03-GettingStarted/18-multi-round-trip/README.md)
kan ikke caches.

### En TTL er ikke et pollinginterval

Betragt `ttlMs` som en sidste anvendelsesdato, ikke et vækkeur. Klienten kontrollerer
aktualiteten, når den har brug for dataene, og henter kun igen, hvis kopien er forældet.
Specifikationen siger, at klienter **BØR IKKE** behandle TTL som et pollinginterval
der udløser automatisk genhentning i baggrunden. Implementeringer, der vælger
at polle, **SKAL** anvende jitter og backoff.

Testen med kold, varm og udløbet cache kontrollerer dette: Når en post udløber, ændres
antallet af anmodninger ikke, før din kode læser posten igen.

## Kør hele eksemplet

Brug Python fra denne mappe `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Klienten starter serveren som en underproces, læser nogle ressourcer mere end
én gang og udskriver det, der kom tilbage. Hvert serversvar indeholder et tal, som
stiger for hver læsning, der når serveren. Et gentaget tal betyder, at
klienten leverede læsningen fra sin cache:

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

Det faktiske output er indrykket over flere linjer. Læs det sådan her:

- Den anden læsning af elementet er et cachehit, så den gentager svar 1.
- Live-status har `ttlMs: 0`, så begge læsninger når serveren.
- Den tredje profillæsning bruger `cache_mode="refresh"`. Den henter svar 5
  og gemmer det, så den fjerde læsning genbruger svar 5.

Hvis PowerShell blokerer aktivering, skal du køre `.\.venv\Scripts\python.exe` i stedet
for `python` for hver kommando.

## Forstå serveren

[server.py](../../../../04-PracticalImplementation/caching/server.py) bruger SDK'et på lavt niveau `Server` og angiver hints på to
måder:

- **Hint på serverniveau.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  udfylder begge felter på hver `resources/list` side. Specifikationen kræver, at
  hver side af én liste bruger den samme `cacheScope`, og et hint på serverniveau
  sikrer dette.
- **Værdier pr. resultat.** Handleren `resources/read` returnerer `ttl_ms` og
  `cache_scope` på hver `ReadResourceResult`, fordi hver URI kræver
  forskellige værdier. Et felt, som handleren angiver, har altid forrang frem for et hint på serverniveau.
  Et hint på serverniveau.

| Ressource | `ttlMs` | `cacheScope` | Hvorfor |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Ens for alle og ændres sjældent. |
| `account://profile` | `30000` | `private` | Indholdet afhænger af, hvem der spørger. |
| `status://live` | `0` | `private` | Ændres ved hver læsning. |
| `report://export` | `30000` | `private` | Anmoder først om et format via en udveksling med flere rundrejser. Klienten cacher det aldrig, uanset hvad hintsene siger. |

`resources/list` returnerer disse seks ressourcer tre ad gangen, så den anden
side har markøren `catalog-v1:3`. Profil- og rapportteksten angiver
den kaldende `build_server(caller=...)` part, som
modtager. Argumentet står for
den identitet, som din godkendelsesmiddleware finder frem til; standardværdien er "den

Vælg `public` kun, når resultatet ikke indeholder noget, der er specifikt for den kaldende part.
En delt gateway eller proxy kan levere et offentligt resultat til enhver bruger, selvom
den oprindelige anmodning blev godkendt.

## Forstå klienten

SDK'et `Client` cacher som standard. `Client(server, mode="2026-07-28")` Det bruger et
privat lager i hukommelsen for den pågældende klient og følger serverens hints. Behold
dens autorisationskontekst uændret i hele klientens levetid, også uden et
delt lager. Send `cache=None` for at slå caching fra.

Klienten cacher kun:

- Den **første side** af `tools/list`, `prompts/list`, `resources/list`, samt
  `resources/templates/list`. Fortsættelsessider med en markør når altid
  serveren. En tom streng som markør tæller som en markør, ikke som den første
  side.
- `resources/read` resultater, indekseret efter URI.

Et kald, der angiver `meta` når altid serveren og erstatter derefter den
cachede post.

### Cache aldrig en MRTR-genanmodning

En [udveksling med flere rundrejser](../../03-GettingStarted/18-multi-round-trip/README.md)
besvarer en anmodning med `resultType: "input_required"`, hvorefter klienten prøver igen
med `inputResponses` og `requestState`. Specifikationen siger, at mellemliggende
resultater med `resultType: "input_required"` ikke kan caches og ikke indeholder
cachehints. Den siger også, at resultater, der produceres ved at prøve en anmodning igen via
mekanismen for anmodninger med flere rundrejser – dvs. anmodninger, der indeholder
`inputResponses` eller `requestState`—**MÅ IKKE** caches, da de afhænger af
input, der ikke indgår i cache-nøglen.

`report://export` viser hvorfor. Det endelige resultat indeholder `ttlMs: 30000` og
`cacheScope: "private"`, men teksten afhænger af det format, brugeren har valgt.
Hvis klienten cachede det alene under URI'en, ville den næste læsning genbruge
det forrige svar uden at spørge igen.

Python SDK-klienten følger reglen for dig. Den cacher aldrig et resultat, der
er nået via `input_required`, og et kald, som du starter med
`input_responses` eller `request_state` , når altid serveren uden at
læse eller skrive i cachen. Hver runde tæller som en reel anmodning: To
læsninger af `report://export` når serveren fire gange.

### Vælg en cachetilstand

Hvert kald, der kan caches, accepterer en `cache_mode`:

| `cache_mode` | Læser fra cachen? | Skriver til cachen? | Brug den, når |
| --- | --- | --- | --- |
| `"use"` (standard) | Ja | Ja | Normale læsninger. |
| `"refresh"` | Nej | Ja | Du ved, at dataene er ændret, f.eks. efter din egen skrivning. |
| `"bypass"` | Nej | Nej | Du har brug for et enkelt, friskt svar uden at forstyrre cachen. |

### Når poster fjernes

En TTL er ikke den eneste måde, en post bliver forældet på. Klienten fjerner også:

- En listes første side, når en fortsættelsesmarkør returnerer `-32602`
  (`Invalid Params`). Specifikationen siger, at hvis en markør bliver
  ugyldig, **BØR** klienten kassere alle cachede sider og hente igen
  fra begyndelsen.
- En liste eller ressource, når en matchende ændringshændelse ankommer på en
  `subscriptions/listen` stream. Lektionen om
  [abonnementer](../../03-GettingStarted/19-subscriptions/README.md)
  viser selve streamen.

### Ugyldiggør ved en ændringsmeddelelse

Specifikationen siger, at når der modtages en relevant meddelelse, mens et
cachet svar stadig er aktuelt, **ugyldiggør meddelelsen** det cachede
svar, som derfor straks skal betragtes som forældet. I `2026-07-28`kommer ændringsmeddelelser
via en `subscriptions/listen` stream, så du kun modtager dem,
mens en `client.listen(...)` blok er åben.

I Python SDK'et håndteres denne ugyldiggørelse **automatisk**. Du behøver ikke skrive nogen
kode til fjernelse af poster. Mens en lytstream er åben, fjerner klienten de matchende
poster, før din løkke modtager hændelsen:

| Hændelse | Poster, som SDK'et fjerner |
| --- | --- |
| Værktøjslisten ændret | Den cachede `tools/list` første side. |
| Promptlisten ændret | Den cachede `prompts/list` første side. |
| Ressourcelisten ændret | De cachede `resources/list` og `resources/templates/list` første sider. En listeændring fjerner ikke `resources/read` poster. |
| Ressource opdateret | Den cachede `resources/read` post kun for den pågældende URI. |

Så når den næste læsning efter hændelsen serveren præcis én gang, og
læsningen efter den er varm igen. Hvis du får kendskab til en ændring på en anden måde,
f.eks. via et webhook, skal du selv angive `cache_mode="refresh"` ved den næste læsning.

`build_server(bus=...)` tilknytter en `subscriptions/listen` handler til en
hændelsesbus i hukommelsen, så testene kan publicere en ændring, mens en post
stadig er aktuel.

## Del et cachelager sikkert

En gateway eller vært med flere brugere, der deler et lager, skal adskille **autorisations
kontekster**, og ikke kun brugere. Samme subjekt kan have forskellige scopes,
lejere, legitimationsoplysninger eller effektive tilladelser. Specifikationen siger, at private
cacher **ikke må** deles på tværs af autorisationskontekster, herunder
forskellige adgangstokens.

Hjælpefunktionen `AuthorizationContext` i [client.py](../../../../04-PracticalImplementation/caching/client.py) opretter en partition
ud fra udsteder, subjekt, lejer, målgruppe, effektive scopes, identiteten af
legitimationsoplysningerne og revisionen af autorisationspolitikken. Den sorterer scopes, før den hasher
felterne, så rækkefølgen af scopes ikke ændrer partitionen.

Dette kørbare konfigurationseksempel bruger **test-fixtures,**, ikke rigtige
godkendelsesdata. I en applikation skal du udfylde hvert felt fra betroet
godkendelses- og autorisationsmiddleware, efter at den har valideret legitimationsoplysningerne
og fundet frem til de effektive tilladelser:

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

- `partition` kræves med et brugerdefineret lager. Brug aldrig kun principalens
  ID, og stol ikke på `clientInfo`, et værktøjsargument eller uvaliderede tokenkrav til at
  vælge den. Hashing af felter validerer ikke legitimationsoplysninger eller giver tilladelser.
- `credential_id` er en uigennemsigtig identifikator, som betroet middleware tildeler
  én valideret legitimationsoplysning. Ændr den ved tokenrotation, selv når subjekt
  og scopes er uændrede. Læg ikke bearer-tokens i cache-nøgler eller logs.
- `policy_revision` ændres, når den effektive autorisation ændres, f.eks. ved
  tilbagekaldelse af en tilladelse uden et nyt token. Dette eksempel bruger en politik baseret på scopes;
  medtag eventuelle yderligere roller eller krav, som din politik afhænger af, eller
  deaktivér genbrug af cache, hvis du ikke pålideligt kan identificere tilsvarende kontekster.
- Opret en ny `Client` med den nye partition, når **et hvilket som helst** af disse
  kontekstfelter ændres, også hvis scopes reduceres for det samme subjekt.
  Genbrug ikke den gamle klient efter en ændring af autorisationen.
- `target_id` identificerer serveren. Det er påkrævet med et brugerdefineret lager, når
  serveren ikke er en URL, f.eks. en stdio-underproces.

Godkend og autorisér, før du slår private data op i cachen. En TTL
forlænger ikke en legitimations gyldighed og `cacheScope` erstatter ikke
adgangskontrol pr. ressource. Profilteksten og kontekstværdierne i dette lab er
testdata; labbet implementerer ikke en tokenvalidator eller en tilladelsestjeneste.

> [!WARNING]
> `share_public=True` leverer poster, som serveren har markeret `"public"` til hver
> partition, der også har funktionen aktiveret. Aktivér den kun for servere, du har tillid til, så de
> mærker deres resultater korrekt. Et forkert markeret privat resultat ville blive lækket
> mellem brugere. Private poster deles aldrig, uanset denne indstilling.

## Tæl de anmodninger, der når frem til serveren

En cachetest, der kun undersøger klienttilstanden, kan bestå, selvom klienten stadig
kalder serveren eller leverer én brugers data til en anden. Serveren i labbet
registrerer hver anmodning, som dens behandlere modtager, som `(method, cursor or
URI)` par i `Counters.requests`. TypeScript-porten opbevarer den samme registrering
i `RequestLog`. Hver test kontrollerer denne registrering og bruger et testur
i stedet for at vente på, at en TTL udløber.

| Scenarie | Anmodninger, der når frem til serveren | Python-test | TypeScript-test |
| --- | --- | --- | --- |
| Kold læsning | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Varm læsning inden for TTL'en | 0 flere | Samme test | Samme test |
| Udløbet læsning | 1 mere ved næste læsning. Udløb sender ikke noget i sig selv. | Samme test | Samme test |
| Forskellige markører | 1 for den første side, derefter 1 for hvert fortsættelseskald, også når en markør gentages | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Tom markør `""` | 1, sendt som en markør. Den første side fra cachen leveres ikke. | Samme Python-test samt [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Skift af bruger på et delt lager | 1 pr. autorisationskontekst for den private profil, altså 2 for to brugere. Ingen af brugerne ser nogensinde den andens post. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Listen over ressourcer ændres, mens listen er frisk | 1 mere, én gang. Senere læsninger er varme igen, og læste poster forbliver i cachen. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Ressource opdateret | 1 mere, kun for den URI | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR-udveksling eller seedet gentagelse | Hver runde, hver gang: 2 pr. fuldført læsning, 1 pr. seedet gentagelse | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

TypeScript- [porten](typescript/README.md) har et par forskelle, som du kan
se i tællingerne. Klienten gennemgår alle sider ved et kald uden markør
`listResources()` og cacher den samlede liste, så en kold liste sender to
anmodninger her. Den fjerner ikke sider fra cachen ved `-32602`, så labbet opdaterer
dem selv. Dens `readResource()` cacher også et resultat, der er hentet via
`input_required`, så TypeScript-labbet udfører MRTR-runder uden for cachen.

### Mål stabiliteten af promptpræfikset separat

Et cachehit for kataloget sparer en MCP-anmodning. En promptcache hos en modeludbyder
sparer noget andet: den genbruger kun arbejde, når begyndelsen af prompten er
byte for byte identisk med sidste gang. Det er to forskellige tal, så
mål dem separat.

[client.py](../../../../04-PracticalImplementation/caching/client.py) gengiver kataloget til en modelprompt med
`catalog_prompt_prefix()`. Den bevarer serverens rækkefølge og udelader
alt, der ændres fra hentning til hentning. Over fem modelrunder (kold, varm, udløbet,
efter en ændring af listen og derefter varm igen),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
registreres begge tal:

| Måling | Resultat over fem runder | Hvorfor |
| --- | --- | --- |
| Hitrate for katalogcachen | 2 af 5 læsninger af den første side | Udløb og ændringen af listen tvinger begge en ny hentning frem. |
| Stabilt promptpræfiks | 1 forskelligt præfiks | Katalogets indhold ændrede sig ikke, så en ny hentning gengiver de samme bytes. |
| Præfiks med et hentningstidspunkt | 5 forskellige præfikser | Én variabel værdi forhindrer genbrug af promptcachen, selv ved et cachehit. |

En lav hitrate for kataloget behøver ikke at koste dig genbrug af promptcachen, og en
høj hitrate garanterer det ikke. Øvelse: gengiv modelrettet tekst kun ud fra
katalogets indhold i en stabil rækkefølge, og udelad tidsstempler og anmodnings-
ID'er fra promptpræfikset. Promptcaching håndteres af modeludbyderen,
ikke af MCP, og dette lab kalder ikke en model eller måler en udbyders cache.

### Bevis, at isolationstesten kan fejle

Øvelse: Når du har skrevet en isolationstest, så bryd den kode, testen beskytter, og
kontrollér, at testen fejler af den forventede årsag. I
[client.py](../../../../04-PracticalImplementation/caching/client.py)skal du få `cache_partition()` til at returnere den samme streng for
alle kontekster og derefter køre:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob modtager nu Alices profil fra cachen, og testen fejler. Outputtet
indeholder:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Fortryd ændringen, og kør testen igen, før du fortsætter. En test, der stadig
består med en konstant partition, beviser ikke, at brugerne holdes adskilt.

## Validér funktionsmåden

De [cachetests](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) kører rigtige SDK-
klienter mod denne server. De bruger et testur i stedet for at vente. De
kontrollerer, at:

- Listen følger hintet, indtil præcis `ttlMs` er gået, hvorefter den hentes igen.
- Fortsættelsessider når altid frem til serveren, og en forældet markør fjerner den
  første side fra cachen.
- `ttlMs: 0`, `refresh`samt `bypass` opfører sig som beskrevet i tabellen ovenfor.
- I et delt lager henter en anden principal private resultater igen. Når
  `share_public` er aktiveret på begge klienter, genbruges offentlige resultater, men
  private resultater gør ikke.
- Det samme subjekt genbruger kun en privat post med den samme
  autorisationskontekst. Begrænsede tilladelser, en roteret legitimationsoplysning, en ændret politikrevision
  eller en anden lejer medfører hver især en ny læsning, selv med `share_public=True`.
- Kolde, varme og udløbne læsninger, forskellige markører, et brugerskift, en ændring af listen, en ressourceopdatering og MRTR-runder sender præcis det antal anmodninger, der er angivet i
  tabellen over
  [anmodningstællinger](#count-the-requests-that-reach-the-server).
- Stabiliteten af promptpræfikset måles separat fra hitraten for katalogcachen:
  ét præfiks på tværs af fem runder, mens kun to af dem rammer cachen.
- Den dokumenterede klient udskriver outputtet, der blev vist tidligere.

De [paginationstests](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) kontrollerer, at
en tom markør og en udeladt markør håndteres hver for sig.

Kør Python-testpakken fra denne mappe:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Følg
[TypeScript-porten](typescript/README.md).

## Fortsæt med at lære

**Kontrollér:** En server returnerer `ttlMs: 300000` for `tools/list`. Skal din
klient kalde `tools/list` hvert femte minut? Nej. TTL'en fortæller klienten, hvor
længe dens kopi forbliver frisk. Hent listen igen, når du næste gang har brug for den, hvis
kopien er forældet.

Lær derefter, hvordan ændringshændelser erstatter polling i
[abonnementslektionen](../../03-GettingStarted/19-subscriptions/README.md), eller
gå [tilbage til praktisk implementering](../README.md).

## Kildeoprindelse

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`og `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` og `@modelcontextprotocol/server@2.4.0`
  for [TypeScript-porten](typescript/README.md).
- [Cachespecifikation](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  og [ændringsloggen for 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Paginationsspecifikation](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->