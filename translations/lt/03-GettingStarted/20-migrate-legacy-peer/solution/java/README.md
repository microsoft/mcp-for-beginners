# Senesnio lygiaverčio mazgo pratimas Java kalba

> Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tai Java versija pamokos apie senesnio lygiaverčio mazgo ir/šiuolaikinio lygiaverčio mazgo pratimą. Jūs
prijungiate oficialųjį
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
prie tų pačių nekintančių lygiaverčių mazgų, kuriuos naudoja [Python sprendimas](../python/README.md) ir
pagal perduotus duomenis įrodote, kuri protokolo versija buvo naudojama. Aptariamos tik pagrindinės funkcijos
Java kalbai skirtų plėtinių pratimų nėra.

Java SDK 2.2.0 neturi automatinio atsarginio perėjimo. Jo šiuolaikinis klientas
(`io.modelcontextprotocol.modern.client`) naudoja tik 2026-07-28 versiją ir niekada
nesiunčia `initialize`. Jo senasis klientas (`io.modelcontextprotocol.client`)
naudoja 2025 m. versijas ir visada pradeda nuo `initialize`. Nė vienas jų
nepersijungia į kitą. Todėl šiame sprendime ankstesnės versijos pasirinkimas yra aiškus,
sąmoningai įjungiamas pasirinkimas, o testai parodo, kad klientas, kuriam būtina 2026-07-28 versija,
senajame lygiaverčiame mazge aiškiai pateikia klaidą, užuot tyliai naudojęs 2025-11-25 versiją.

Pirmiausia perskaitykite [pamoką](../../README.md) ir
[Java perkėlimo kortelę](../../cards/java.md) . Jose paaiškinamos taisyklės, kurias tikrina šis
testų rinkinys.

## Būtinosios sąlygos

- Temurin JDK 25 (patikrinta su 25.0.5.1+2) ir Maven 3.9.x (patikrinta su
  3.9.11).
- Python 3.10 arba naujesnę versiją savo `PATH` kaip `python`. Lygiaverčiai mazgai naudoja tik
  Python standartinę biblioteką, todėl jų paruošimui nieko diegti nereikia. Jei jūsų
  interpretatorius vadinamas kitaip, nustatykite aplinkos `PYTHON` kintamąjį, pavyzdžiui,
  taip `$env:PYTHON = "python3"`.

Projekte naudojama `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 žurnalams ir JUnit 6.1.3.

## Testų vykdymas

Šiame aplanke paleiskite:

```powershell
mvn -B -ntp verify
```

Tikėkitės `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` ir
`BUILD SUCCESS` maždaug per 20 sekundžių. Kiekvienas testas paleidžia atskirą lygiaverčio mazgo procesą
ir jį sustabdo pasibaigus testui. Norėdami paleisti vieną klasę, pridėkite
`-Dtest=SilentDowngradeTest`.

Vykdant taip pat specialiai išvedamos kelios SDK žurnalo eilutės. Tai tikėtina:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: senasis lygiavertis mazgas atsakė į patikrą su `{}`.
- `Ignoring a malformed message from the server` ir
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  netinkamų duomenų lygiavertį mazgą, kaip jį mato iš pradžių šiuolaikinė, o paskui senoji transporto priemonė.
- `Tool call result validation failed`: senasis klientas atmeta
  `--bad-output`.
- `MCP server process failed with code 1`: Windows pateikia šį išėjimo kodą
  kai senasis klientas sustabdo lygiavertį mazgą.

## Kaip veikia testų rinkinys

Testų rinkinyje nėra MCP serverio. Testai paleidžia Python lygiaverčius mazgus
iš `../python` naudodami `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Lygiavertis mazgas | Kas tai |
| --- | --- |
| `auth_error_peer.py` | Griežtas 2026-07-28 stdio serveris. `get_forecast` reikalauja `WEATHER_TOKEN=let-me-in`, antraip grąžina `-32010`. Jis atsako `initialize` su `-32022`. Jei pateikiamas prieigos raktas, tai šiuolaikinis lygiavertis mazgas. |
| `legacy_peer.py` | Nekintantis 2025-11-25 stdio serveris. `--discover-error` pasirenka, kaip atsakyti `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, arba tylėti. |
| `broken_peer.py` | Neveikiantis lygiavertis mazgas, kuris tyli arba siunčia netinkamus duomenis. |
| `http_peer.py` | Nekintantis 2025-11-25 Streamable HTTP serveris, atsakantis `server/discover` kodu 400, 401 arba 403. |
<!-- markdownlint-enable MD013 -->

Klasės, esančios `src/main/java/com/microsoft/mcp/sample/migration` , atlieka
praktinio darbo dalį:

- `Negotiator` apibrėžia ryšio politiką. Ji atlieka patikrą `server/discover`
  per šiuolaikinį klientą ir pagal atsakymą nustato versijų laikotarpį. Ji pereina
  prie senojo kliento tik tada, kai `Options.allowLegacy()` yra true.
  `Options.strict()` niekada nepereina prie atsarginio kliento.
- `RecordingTransport` ir `RecordingLegacyTransport` apgaubia paties SDK
  transporto priemones ir įrašo kiekvieną JSON-RPC pranešimą į vieną žurnalą `WireTrace`.
- `RevisionProof.prove()` vien pagal seką nustato, kuri versija buvo naudojama.
  `requireModern()` išmeta klaidą `SilentDowngrade` nebent seka rodo
  sėkmingą `server/discover` ir kiekvienoje vėlesnėje užklausoje buvo `2026-07-28`
  reikšmė `_meta`. Naudokite tai kaip CI patikrą.
- `Exercise.tryTool()` ir `tryResources()` grąžina `Outcome`:
  `unsupported` jei lygiavertis mazgas nepateikia galimybės arba įrankių sąrašo
  (nieko nesiunčiama), `failed` kai išsiųsta užklausa nepavyko arba `ok`.
- `NegotiationException` turi po poklasį kiekvienam politikos rezultatui:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, ir `SilentDowngrade`. Testai tikrina tipą, o ne vien
  tai, kad įvyko klaida.

### Kaip įrašomi perduodami duomenys

Abu SDK klientai priima transporto priemonę, kurią sukuriate ir perduodate jiems. Šiuolaikinis klientas
`McpClientTransport` turi vieną metodą, `exchange()`, todėl `RecordingTransport`
įrašo kiekvieną užklausą prieš perduodamas ją tikrajai transporto priemonei ir
įrašo kiekvieną gautą pranešimą. `RecordingLegacyTransport` taip pat
daro su senuoju klientu `sendMessage()` ir `connect()` metodais.

Kiekvienas kliento siunčiamas pranešimas pereina per apvalkalą, todėl išsiųstų
metodų sąrašas yra išsamus. Kai testas patvirtina, kad klientas išsiuntė tiksliai
`server/discover`, `tools/list`, ir `tools/call`, tai įrodo, kad nebuvo išsiųsta jokia
`initialize` . Lygiaverčiam mazgui nereikia bendradarbiauti.

## Ką įrodo kiekvienas testas

Testų pavadinimai pateikiami kaip `Class.method`. Kiekviena klasė atitinka Python klasę
esančią [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) , kurios pavadinimas baigiasi
`Tests` vietoj `Test`. Pavyzdžiui, `StdioCompatibilityTest` atitinka
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Testas | Ką įrodo | Taisyklė |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Šiuolaikinio lygiaverčio mazgo atveju griežtas klientas suderina `2026-07-28`. Klientas siunčia tiksliai `server/discover`, `tools/list`, `tools/call`, taigi jokio `initialize`. `structuredContent` atitinka `outputSchema`, ir `requireModern()` pavyksta. | Dvejopų versijų laikotarpių klientas "**TURĖTŲ** atlikti patikrą siųsdamas `server/discover` prieš siųsdamas bet kurią kitą užklausą" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | A `-32022` kuriame pateiktas `2026-07-28` priverčia SDK vieną kartą pakartoti užklausą. Rezultatas – šiuolaikinė versija, be atsarginio perėjimo, net kai senasis režimas leidžiamas. Naudojama transporto priemonės imitacija. `server/discover` "Klientas | TURĖTŲ **pasirinkti bendrai palaikomą versiją iš** sąrašo ir pakartoti užklausą" `supported` versijų valdymas ([A](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | kuriame pateikta tik `-32022` išmeta klaidą `2099-01-01` , net kai senasis režimas leidžiamas. Naudojama imitacija. `NoMutualVersion`Versijų valdymas: „arba parodyti naudotojui klaidą, jei nėra suderinamos versijos“; stdio: „Negalima | grįžti **prie** ir `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` išmesti klaidą `-32021` . Naudojama imitacija. `ModernPeer`„atpažinta šiuolaikinė JSON-RPC klaida ... nurodo, kad serveris yra šiuolaikinis“ | versijų valdymas ([, ir](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`visais atvejais grįžta prie `{}` tada, kai `initialize` leidžiamas senasis režimas. Seka yra `2025-11-25` , o `server/discover`, `initialize`, `notifications/initialized`, `tools/list`atmeta jį kaip `requireModern()` „Atsarginis perėjimas `legacy`. | NETURI **priklausyti nuo vieno konkretaus klaidos kodo“** stdio (Negavus atsakymo per 1 sekundės patikros skirtąjį laiką, leidžiamas atsarginis perėjimas. Griežtas klientas išmeta klaidą) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | „negauta atsakymo į serverio `DowngradeRefused` (aptikimo užklausą per 1 s“/vietoj to.) „neatsako per pagrįstą laiką: serveris yra senasis“ | stdio (Tylus arba netinkamus duomenis siunčiantis lygiavertis mazgas priverčia klientą išmesti klaidą) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | per 7 sekundes, net ir po atsarginio perėjimo. Seka lieka `PeerUnavailable` Geroji praktika: apribokite kiekvieną laukimą `unproven`. | Griežtas klientas, jungdamasis prie |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | ir `legacy_peer` (`-32601` išmeta klaidą `-32000`) su pranešimu „serverio `DowngradeRefused` aptikimas nepavyko, klaidos kodas -32601/Metodas nerastas (. Lygiavertis mazgas gali būti 2025-11-25 serveris, tačiau šiam klientui būtina 2026-07-28 versija, todėl jis nepereis prie initialize.“ Išsiųsta tik). `server/discover` Šiuolaikinis klientas ir senasis serveris: „Naudodami stdio, klientai | TURĖTŲ **pirmiausia siųsti** kad nesėkmė būtų nuspėjama; tada klientas pateikia naudotojui aiškų veiksmų nurodantį klaidos pranešimą“ `server/discover` versijų valdymas ([Paprastas šiuolaikinis klientas, neatliekantis patikros, siunčia](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | į `tools/call` . Lygiavertis mazgas apdoroja jį pagal 2025 m. taisykles, o SDK be klaidos grąžina prognozę. Tik `legacy_peer`parodo: „seka pažymėta kaip neįrodyta: į užklausas atsakyta, tačiau nepavyko nei susitarti dėl parametrų, nei sėkmingai aptikti serverio“. `requireModern()` „patikrą vis tiek | REKOMENDUOJAMA **kai kurie senieji serveriai ... apdorotų dviprasmiškos versijos metodą**: pavyzdžiui, (pagal senojo režimo semantiką“ `tools/call`) stdio (SDK senasis klientas siunčia) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | ir `initialize` ir gauna `notifications/initialized` . 2025 m. versija naudojama tik pasirinkus šį paketą. `2025-11-25`vis tiek atmeta seką kaip `requireModern()` Geroji praktika: padarykite ankstesnės versijos pasirinkimą aiškų `legacy`. | Seka, kurioje pavyko ir |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | ir `server/discover` , įrodo `initialize` , todėl `conflict`ją atmeta. `requireModern()` Geroji praktika: praktinio darbo sekos tikrintuvas | patikros metu |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` išmeta klaidą (`--guard-discover`) , net kai senasis režimas leidžiamas. `PermissionDenied`Sąmoningas praktinio darbo sprendimas, neatitinkantis pažodinės specifikacijos formuluotės; žr. | Sprendimas, kada pereiti prie atsarginio varianto [Be prieigos rakto versijų laikotarpis lieka šiuolaikinis, o](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | yra `get_forecast` su pranešimu „JSON-RPC klaida -32010: Leidimas atmestas: nustatykite `failed` ir vis tiek pavyksta. WEATHER_TOKEN". `requireModern()` Geroji praktika: taisykite prisijungimo duomenis, o ne pereikite prie senesnės versijos | HTTP 401 ir 403 atsakymai į patikrą išmeta klaidą |
| `PermissionTest.http401And403NeverTriggerDowngrade` | , ir buvo išsiųsta tik `PermissionDenied`. SDK `server/discover` išsaugo `McpHttpStatusException` iššūkį `WWW-Authenticate` arba (`resource_metadata=` Geroji praktika: 401 ir 403 atsiranda dėl `insufficient_scope`). | autorizacijos [, o ne dėl versijų valdymo](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Tuščias atsakymas 400 priverčia griežtą klientą išmesti išimtį `DowngradeRefused`. Kai leidžiamas senasis režimas, senasis HTTP klientas tame pačiame URL pereina prie senojo režimo, o `get_forecast` veikia visiškai be prisijungimo duomenų. Todėl atsarginis perėjimas įjungiamas tik pasirinktinai. | „Naudojant `400 Bad Request`, klientas **TURĖTŲ** prieš pereidamas prie atsarginio varianto patikrinti atsakymo turinį“; „Jei turinys tuščias arba jame nėra atpažįstamos šiuolaikinės JSON-RPC klaidos, pereikite prie `initialize`" ([Srautinio HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Galiojantis `structuredContent` yra `ok` abiejuose laikotarpiuose. | „Serveriai **PRIVALO** pateikti struktūrizuotus rezultatus, atitinkančius šią schemą“ ([įrankiai](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Naudojant `--bad-output`, šiuolaikinis klientas grąžina netinkamą turinį jo nepatikrinęs, todėl `Exercise` jį patikrina ir praneša `failed` („Neteisingas struktūrizuotas turinys: ...“). Senasis klientas jį atmeta pats („Įrankio iškvietimo rezultato tikrinimas nepavyko“). Netinkamas turinys perduodamas, vadinasi, įrankis buvo paleistas. | „Klientai **TURĖTŲ** tikrinti struktūrizuotus rezultatus pagal šią schemą“ (įrankius) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | Abiem laikotarpiais, `resources` ir `get_alerts` įrankis yra `unsupported`. Prisijungus siunčiama tik viena užklausa: `tools/list`nei `resources/list` nei `tools/call` neišsiunčiama. | Praktika: nepalaikomas ir nepavykęs reikalauja skirtingų pataisymų; žr. [Nepalaikomas nereiškia nepavykęs](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Java sekos apsauga sutampa su Python sekos apsauga pagal sekas, pateiktas `../python/traces`: `before` yra `legacy` ties `2025-11-25`, `after` perduoda `requireModern()` be `initialize`, o `fallback` yra `legacy` po `-32601` zondo atsakymo. | Praktika: patikrinkite kiekvieną kalbą pagal tą pačią seką |
<!-- markdownlint-enable MD013 -->

## Pastebėta SDK veikimo elgsena

Tai gauta 2026-12-05 vykdant bandymus su Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 ir Python 3.13.14 sistemoje Windows.

- **Automatinio atsarginio perėjimo nėra.** Šiuolaikinis klientas niekada nesiunčia `initialize`, ir
  negalite pakeisti jo versijų sąrašo: metodas `protocolVersions()` kūrimo priemonės
  yra paketo vidinis (`McpClient.java` L165), o sąrašo numatytoji reikšmė yra
  `[2026-07-28]` (L91). Senasis klientas visada siunčia `initialize`. Norėdami
  palaikyti abu laikotarpius, savo kode pasirenkate klientą, kaip tai daro `Negotiator` ir.
- **Automatinio zondavimo nėra.** Šiuolaikinis klientas iškviečia `server/discover` tik tada, kai
  iškviečiate `discover()`. Be to, iškvietimas senam lygiaverčiam mazgui gali pavykti
  nepastebimai, kaip rodo `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` .
- **Trūkstama `resultType` laikoma `complete`.** Atsakyme iš 2025 m. nėra
  `resultType`, ir šiuolaikinis klientas jį priima. Tą pačią spragą aprašo
  [18 pamokos Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  .
- **Atsakymas `{}` dekoduojamas kaip `DiscoverResult`.** SDK užpildo numatytąsias reikšmes
  ir įrašo įspėjimą. `Negotiator` tikrina neapdorotą atsakymą, ar jame yra
  `supportedVersions`, todėl `{}` laikoma senuoju režimu.
- **Šiuolaikinis klientas netikrina `outputSchema`.** `Exercise` tikrina
  `structuredContent` naudodamas paties SDK `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Senasis klientas tikrina `outputSchema`** kai įjungiate
  `enableCallToolSchemaCaching(true)`. Tada jis išmeta
  `IllegalArgumentException` („Įrankio iškvietimo rezultato tikrinimas nepavyko“). Kai įjungta spartinančioji atmintinė, jis taip pat siunčia
  joje `tools/list` viduje `initialize()`, todėl
  atsarginio perėjimo seka baigiasi `tools/list`.
- **`-32022` pakartojamas vieną kartą** su pirmąja kliento versija, kuri įtraukta į
  klaidos palaikomų versijų `supported` sąrašą. Kitu atveju klientas išmeta
  `McpException`. `-32021` gaunama kaip `McpMissingClientCapabilityException`,
  poklasis `McpException`.
- **HTTP klaidos išsaugo savo išsamią informaciją.** `McpHttpStatusException` turi
  `statusCode()`, `headers()`, ir `body()`, todėl galite perskaityti
  `WWW-Authenticate` autentifikavimo iššūkį ir pradėti autentifikavimo eigą.
- **Šiuolaikinis stdio transportas atmeta eilutes, kurios nėra JSON-RPC**, todėl
  netvarkingas lygiavertis mazgas atrodo tylus: zondas baigiasi
  `McpTimeoutException`.
- **Stdio atsarginis perėjimas paleidžia lygiavertį mazgą iš naujo.** Bendro transporto
  klientai neturi, todėl senasis klientas paleidžia naują procesą. Per HTTP jis
  pakartotinai naudoja URL.

## Tikėtina, kad nepalaikoma

Tai funkcijos, kurių Java SDK 2.2.0 nesiūlo. Testuose jos laikomos
tikėtinomis, o ne klaidomis:

- **Automatinis abiejų laikotarpių režimas.** Python `mode="auto"` ir TypeScript
  `versionNegotiation: { mode: 'auto' }` neturi atitikmens Java; įrodymai pateikti skiltyje
  apie [pastebėtą SDK veikimo elgseną](#observed-sdk-behavior). Taigi
  Python `test_sdk_auto_mode_downgrades_on_a_bare_401` neturi atitikmens Java
  : nėra automatinio režimo, kuris pereitų prie senesnės versijos.
- **Protokolo versijos pasirinkimas šiuolaikiniame kliente.**
- **Išvesties schemos tikrinimas šiuolaikiniame kliente.** `Exercise` tai atlieka.
- **Trūkstamo `resultType`.** Dekoduotame rezultate nenurodoma,
  ar lauko nebuvo, todėl sekos apsauga yra vienintelis patikrinimas.
- **Plėtiniai, įskaitant Tasks.** Žr.
  [kortelę](../../cards/java.md#tier-and-extensions).

## Oficialus SDK, ne LangChain4j

Šiame rinkinyje naudojamas `io.modelcontextprotocol.sdk:mcp`, oficialus Java SDK, įtrauktas į
oficialų [SDK sąrašą](https://modelcontextprotocol.io/docs/sdk). LangChain4j nėra
oficialus MCP SDK, o LangChain4j pavyzdys neįrodo atitikties 2026-07-28
. Spring AI 2.1.0 kuriamas ant oficialaus SDK, tačiau naudoja
senąjį protokolą, nebent nustatote `protocol: MODERN`; žr.
[kortelę](../../cards/java.md#choose-the-library).

## NEPATIKRINTA

- **Pavyzdžių CI.** Aplankas užregistruotas `.github/samples.json`, o
  `python .github/scripts/samples_ci.py --run` vietoje sėkmingai išlaikė (19 testų).
  „GitHub Actions“ dar nebuvo vykdyta. Maven užduočiai reikia Python
  vykdymo aplinkoje, kad būtų paleisti lygiaverčiai mazgai.
- **macOS ir Linux.** Bandymai atlikti tik sistemoje Windows. Lygiaverčiai mazgai ir skirtieji laikai
  nepriklauso nuo OS, tačiau žurnalo eilutės gali skirtis.
- **Spring AI `protocol: MODERN`.** Šiame rinkinyje SDK naudojamas tiesiogiai.
- **`-32022`, `-32020`, o `-32021` iš tikro lygiaverčio mazgo.** Joks fiksuotas lygiavertis mazgas jų nesiunčia
  , todėl šiuose bandymuose naudojamas transporto pakaitalas.
- **HTTP 5xx, 405, 3xx ir HTTP skirtieji laikai.** `Negotiator` laiko juos
  sutrikimu (`PeerUnavailable`), tačiau joks fiksuotas lygiavertis mazgas jų nesiunčia, todėl nė vienas bandymas
  jų neapima.
- **Netvarkinga eilutė sekoje.** Šiuolaikinis stdio transportas ją atmeta
  prieš tai, kai `RecordingTransport` ją pamato, todėl sekoje jos parodyti neįmanoma.
- **`modern_peer.py`.** Tam reikia Python SDK. Šiame rinkinyje naudojamas
  standartinės bibliotekos transportas `auth_error_peer.py` su prieigos raktu kaip šiuolaikinis lygiavertis mazgas, todėl
  Python nieko diegti nereikia.
- **Kiti Python patikrinimai.** `RegistrationTests` tikrina Python serverio
  `x-mcp-header` registraciją ir
  `test_fresh_captures_match_the_committed_traces` iš naujo įrašo sekas
  su Python SDK. Šis rinkinys skirtas tik klientui ir neturi nei vieno, nei kito.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->