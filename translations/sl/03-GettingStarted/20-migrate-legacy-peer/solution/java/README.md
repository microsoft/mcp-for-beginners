# Vaja s starim vrstnikom v Javi

> Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

To je javanska različica vaje lekcije s starim vrstnikom//sodobnim vrstnikom. Vi
povežete uradni
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
z istimi zamrznjenimi vrstniki, ki jih uporablja [Pythonova rešitev](../python/README.md) ,
nato pa iz komunikacije dokažete, katera različica protokola je bila uporabljena. Obravnava samo osnovne funkcije
V Javi ni vaj z razširitvami.

Java SDK 2.2.0 nima samodejnega povratka na starejšo različico. Njegov sodobni odjemalec
(`io.modelcontextprotocol.modern.client`) govori samo različico 2026-07-28 in nikoli ne
pošlje `initialize`. Njegov odjemalec za starejše različice (`io.modelcontextprotocol.client`)
govori različice iz leta 2025 in se vedno začne z `initialize`. Nobeden od njiju se
ne preklopi na drugega. Zato ta rešitev prehod na starejšo različico izvede izrecno,
kot možnost, ki jo je treba izbrati, testi pa pokažejo, da odjemalec, ki zahteva različico 2026-07-28,
ob starem vrstniku jasno odpove, namesto da bi tiho deloval po pravilih različice 2025-11-25.

Najprej preberite [lekcijo](../../README.md) in
[kartico za selitev v Javo](../../cards/java.md) . V njih so pojasnjena pravila, ki jih preverja ta
zbirka testov.

## Predpogoji

- Temurin JDK 25 (preverjeno z različico 25.0.5.1+2) in Maven 3.9.x (preverjeno z različico
  3.9.11).
- Python 3.10 ali novejši v vašem sistemu `PATH` kot `python`. Vrstniki uporabljajo samo standardno knjižnico Pythona, zato vam zanje ni treba namestiti ničesar. Če se vaš
  tolmač imenuje drugače, nastavite
  spremenljivko okolja `PYTHON` , na primer
  na primer `$env:PYTHON = "python3"`.

Projekt uporablja različico `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 za beleženje, JUnit pa različico 6.1.3.

## Zagon testov

V tej mapi zaženite:

```powershell
mvn -B -ntp verify
```

Pričakujte `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` in
`BUILD SUCCESS` v približno 20 sekundah. Vsak test zažene lasten proces vrstnika
in ga ustavi, ko se test konča. Če želite zagnati en razred, dodajte
`-Dtest=SilentDowngradeTest`.

Zagon namenoma izpiše tudi nekaj vrstic dnevnika SDK-ja. Te so pričakovane:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: stari vrstnik je na preverjanje odgovoril z `{}`.
- `Ignoring a malformed message from the server` in
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  pokvarjeni vrstnik, kot ga vidita najprej sodobni in nato še stari prenosni sloj.
- `Tool call result validation failed`: stari odjemalec zavrne
  `--bad-output`.
- `MCP server process failed with code 1`: Windows sporoči to izhodno kodo
  ko stari odjemalec ustavi vrstnika.

## Delovanje zbirke testov

Zbirka ne vključuje strežnika MCP. Testi zaženejo vrstnike Python
iz `../python` z `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Vrstnik | Opis |
| --- | --- |
| `auth_error_peer.py` | Strog strežnik stdio za 2026-07-28. `get_forecast` zahteva `WEATHER_TOKEN=let-me-in`, sicer vrne `-32010`. Odgovori `initialize` z `-32022`. S tem žetonom gre za sodobnega vrstnika. |
| `legacy_peer.py` | Zamrznjen strežnik stdio za 2025-11-25. `--discover-error` izbere način odgovora `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, sicer molči. |
| `broken_peer.py` | Odzivnik, ki ne deluje in molči ali pošilja pokvarjene podatke. |
| `http_peer.py` | Zamrznjen strežnik Streamable HTTP za 2025-11-25, ki odgovarja `server/discover` s statusno kodo 400, 401 ali 403. |
<!-- markdownlint-enable MD013 -->

Razredi v `src/main/java/com/microsoft/mcp/sample/migration` opravijo delo v
laboratorijski vaji:

- `Negotiator` je politika povezave. Sodobni odjemalec preveri `server/discover`
  in na podlagi odgovora določi obdobje. Na
  starejši odjemalec preklopi samo, če je `Options.allowLegacy()` resnično.
  `Options.strict()` Nikoli ne preklopi na starejšo različico.
- `RecordingTransport` ter `RecordingLegacyTransport` ovijeta lastne
  prenosne sloje SDK-ja in zabeležita vsako sporočilo JSON-RPC v en `WireTrace`.
- `RevisionProof.prove()` samo na podlagi sledi določi, katera različica je bila uporabljena.
  `requireModern()` sproži izjemo `SilentDowngrade` razen če sled prikazuje
  uspešno `server/discover` in vsak poznejši zahtevek vsebuje `2026-07-28`
  v `_meta`. Uporabite ga kot varovalo v CI.
- `Exercise.tryTool()` ter `tryResources()` vrneta `Outcome`:
  `unsupported` če vrstnik ne oglašuje zmožnosti ali ne navede orodja
  (ni poslano nič), `failed` ko je bil zahtevek poslan in se je končal z napako, ali `ok`.
- `NegotiationException` ima en podrazred za vsak izid politike:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, in `SilentDowngrade`. Testi preverjajo vrsto, ne zgolj tega,
  da je prišlo do napake.

### Kako se beleži komunikacija

Oba odjemalca SDK-ja uporabljata prenosni sloj, ki ga ustvarite in jima posredujete. Sodobni odjemalec
`McpClientTransport` ima eno metodo, `exchange()`, zato `RecordingTransport`
zabeleži vsak zahtevek, preden ga preda pravemu prenosnemu sloju, in
zabeleži vsako prejeto sporočilo. `RecordingLegacyTransport` Enako
naredi za starejši odjemalec `sendMessage()` in njegove `connect()` metode.

Vsako sporočilo, ki ga pošlje odjemalec, gre skozi ovoj, zato je seznam poslanih
metod popoln. Ko test preveri, da je odjemalec poslal natanko
`server/discover`, `tools/list`, in `tools/call`, s tem dokaže, da ni bil poslan noben
`initialize` . Vrstniku ni treba sodelovati.

## Kaj dokazuje posamezen test

Imena testov so prikazana kot `Class.method`. Vsak razred ustreza razredu Python
v [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) , katerega ime se konča z
`Tests` namesto z `Test`. Na primer, `StdioCompatibilityTest` ustreza
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Test | Kaj dokazuje | Pravilo |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | V povezavi s sodobnim vrstnikom strog odjemalec izpogaja različico `2026-07-28`. Odjemalec pošlje natanko `server/discover`, `tools/list`, `tools/call`, torej noben `initialize`. `structuredContent` se ujema z `outputSchema`, in `requireModern()` uspe. | Dvoobdobni odjemalec "**BI MORAL** pred pošiljanjem katerega koli drugega zahtevka preveriti z `server/discover` »stdio« ([stdia](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Odgovor `-32022` navaja `2026-07-28` povzroči, da SDK enkrat ponovi poskus. Rezultat je sodoben, brez prehoda na starejšo različico, tudi kadar je ta dovoljen. Uporablja se nadomestni prenosni sloj. `server/discover` »Odjemalec | BI MORAL **izbrati vzajemno podprto različico s seznama** in ponoviti zahtevek« `supported` različice ([različic](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Odgovor `-32022` navaja samo `2099-01-01` sproži izjemo `NoMutualVersion`, tudi kadar je prehod na starejšo različico dovoljen. Uporablja se nadomestni prenosni sloj. | Različice: »ali uporabniku prikaže napako, če združljiva različica ne obstaja«; stdio: »Ne **preklopi** na `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` in `-32021` sproži izjemo `ModernPeer`. Uporablja se nadomestni prenosni sloj. | »prepoznana sodobna napaka JSON-RPC ... prepozna sodoben strežnik« ([različic](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, in `{}` vsi preklopijo na `initialize` pri `2025-11-25` , kadar je prehod na starejšo različico dovoljen. Sled je `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, in `requireModern()` ga zavrne kot `legacy`. | »Prehod na starejšo različico **NE SME** biti vezan na eno določeno kodo napake« (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Če v 1-sekundnem časovnem intervalu za preverjanje ni odgovora, se ob dovoljenem prehodu uporabi starejša različica. Strogi odjemalec sproži izjemo `DowngradeRefused` (»strežnik se ni odzval na zahtevo za/odkrivanje v 1 s«) namesto tega. | »se ne odzove v razumnem časovnem intervalu: strežnik je zastarel« (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Tiha ali pokvarjena odzivna točka sproži izjemo `PeerUnavailable` v 7 sekundah, tudi po prehodu na starejšo različico. Sled ostane `unproven`. | Dobra praksa: omejite čakanje |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Strogi odjemalec v povezavi z `legacy_peer` (`-32601` in `-32000`) sproži izjemo `DowngradeRefused` s sporočilom »strežnik/pri odkrivanju ni našel metode -32601 (Metoda ni najdena). Vrstnik je morda strežnik za 2025-11-25, toda ta odjemalec zahteva 2026-07-28 in ne bo prešel na starejšo različico, da bi izvedel initialize.« Poslan je bil samo `server/discover` . | Sodobni odjemalec v povezavi s starim strežnikom: »Na stdio bi morali odjemalci **MORALI** najprej poslati `server/discover` , da bi napaka nastopila deterministično; odjemalec nato uporabniku prikaže uporabno sporočilo o napaki« ([različic](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Goli sodobni odjemalec brez preverjanja pošlje `tools/call` na `legacy_peer`. Vrstnik ga obdela po pravilih za leto 2025, SDK pa brez napake vrne napoved. Opazi samo `requireModern()` : »sled kaže nepreverjeno stanje: na zahtevke je bilo odgovorjeno, vendar rokovanje ali odkrivanje nista bila uspešna«. | »preverjanje je še vedno **PRIPOROČENO**: nekateri stari strežniki ... bi obdelali metodo, ki je dvoumna glede obdobja, (kot je `tools/call`) , po pravilih za starejšo različico« (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Stari odjemalec SDK-ja pošlje `initialize` in `notifications/initialized` ter prejme `2025-11-25`. Različico 2025 dobite samo, če izberete ta paket. `requireModern()` še vedno zavrne sled kot `legacy`. | Dobra praksa: prehod na starejšo različico naj bo izrecna izbira |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Sled, v kateri sta se oba `server/discover` in `initialize` uspešno izvedla, dokazuje `conflict`, in `requireModern()` jo zavrne. | Dobra praksa: varovalo za sled v laboratorijski vaji |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` pri preverjanju (`--guard-discover`) sproži izjemo `PermissionDenied`, tudi kadar je prehod na starejšo različico dovoljen. | Namerno odstopanje laboratorijske vaje od dobesednega besedila specifikacije; glejte [Odločitev o prehodu na starejšo različico](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Brez žetona obdobje ostane sodobno, `get_forecast` pa je `failed` s sporočilom »napaka JSON-RPC -32010: Dovoljenje zavrnjeno: nastavite WEATHER_TOKEN". `requireModern()` še vedno uspe. | Dobra praksa: popravite poverilnice, nikoli ne preklopite na starejšo različico |
| `PermissionTest.http401And403NeverTriggerDowngrade` | Preverjanje pri HTTP 401 in 403 sproži izjemo `PermissionDenied`, poslano pa je bilo samo `server/discover` . SDK-jev `McpHttpStatusException` ohrani `WWW-Authenticate` izziv (`resource_metadata=` ali `insufficient_scope`). | Dobra praksa: napaki 401 in 403 izhajata iz [avtorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), ne iz različic |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Prazna 400 povzroči, da strogi odjemalec sproži izjemo `DowngradeRefused`. Ko je dovoljen podedovani način, se podedovani odjemalec HTTP vrne na isti URL, in `get_forecast` deluje tudi brez kakršnih koli poverilnic. Zato je ta nadomestni način privzeto izklopljen. | »Pri `400 Bad Request`, odjemalec **MORA** pred vrnitvijo na prejšnji način pregledati telo odgovora«; »Če je telo prazno ali ne vsebuje prepoznane sodobne napake JSON-RPC, preklopi na `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Veljaven `structuredContent` je `ok` v obeh obdobjih. | »Strežniki **MORAJO** zagotoviti strukturirane rezultate, skladne s to shemo« ([orodja](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Z `--bad-output`, sodobni odjemalec vrne napačno vsebino brez preverjanja, zato jo `Exercise` preveri in sporoči `failed` (»Neveljavna strukturirana vsebina: ...«). Podedovani odjemalec jo zavrne sam (»Preverjanje rezultata klica orodja ni uspelo«). Napačna vsebina je bila poslana, torej se je orodje zagnalo. | »Odjemalci **BI MORALI** preverjati strukturirane rezultate glede na to shemo« (orodja) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | V obeh obdobjih, `resources` in `get_alerts` orodje sta `unsupported`. Po vzpostavitvi povezave se pošlje samo zahteva `tools/list`; ne pošlje se ne `resources/list` ne `tools/call` . | Praktični napotek: nepodprto in neuspešno zahtevata različne popravke; glejte [Nepodprto ne pomeni neuspešno](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Sledilni varovalni mehanizem v Javi se glede prepisov ujema s tistim v Pythonu v `../python/traces`: `before` je `legacy` pri `2025-11-25`, `after` prestane `requireModern()` brez `initialize`in `fallback` je `legacy` po `-32601` odgovoru na preizkus. | Praktični napotek: vsako jezikovno različico preverite glede na isti prepis |
<!-- markdownlint-enable MD013 -->

## Opaženo vedenje SDK-ja

To izhaja iz testnih zagonov 2026-12-05 z Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 in Python 3.13.14 v sistemu Windows.

- **Brez samodejnega preklopa.** Sodobni odjemalec nikoli ne pošlje `initialize`, in
  ne morete spremeniti njegovega seznama različic: metoda `protocolVersions()` gradnika
  je zasebna za paket (`McpClient.java` L165), seznam pa je privzeto nastavljen na
  `[2026-07-28]` (L91). Podedovani odjemalec vedno pošlje `initialize`. Za
  podporo obema obdobjema vaša koda izbere odjemalca, kot to počne `Negotiator` tudi.
- **Brez samodejnega preizkusa.** Sodobni odjemalec pokliče `server/discover` samo, ko
  pokličete `discover()`. Brez tega lahko klic starega sogovornika uspe
  tiho, kot prikazuje `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` .
- **Odsoten `resultType` šteje kot `complete`.** Odgovor iz leta 2025 nima polja
  `resultType`, sodobni odjemalec pa ga sprejme. Datoteka
  [Java README za lekcijo 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  opisuje isto vrzel.
- **Odgovor `{}` se dekodira kot `DiscoverResult`.** SDK vstavi privzete vrednosti
  in zabeleži opozorilo. `Negotiator` preveri surovi odgovor glede
  `supportedVersions`, zato `{}` šteje kot podedovani način.
- **Sodobni odjemalec ne preverja `outputSchema`.** `Exercise` preveri
  `structuredContent` z lastnim SDK-jem `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Podedovani odjemalec preverja `outputSchema`** ko omogočite
  `enableCallToolSchemaCaching(true)`. Nato sproži izjemo
  `IllegalArgumentException` (»Preverjanje rezultata klica orodja ni uspelo«). Ko je
  predpomnjenje vklopljeno, pošlje tudi `tools/list` znotraj `initialize()`, zato
  se sled nadomestnega preklopa konča z `tools/list`.
- **`-32022` se enkrat znova poskusi** s prvo različico odjemalca, ki jo
  vsebuje seznam `supported` napak. Sicer odjemalec sproži izjemo
  `McpException`. `-32021` prispe kot `McpMissingClientCapabilityException`,
  podrazred `McpException`.
- **Napake HTTP ohranijo svoje podrobnosti.** `McpHttpStatusException` ima
  `statusCode()`, `headers()`, in `body()`, zato lahko preberete
  `WWW-Authenticate` izziv in začnete postopek preverjanja pristnosti.
- **Sodobni prenos stdio zavrže vrstice, ki niso JSON-RPC**, zato
  pokvarjen sogovornik deluje kot tihi: preizkus se konča z
  `McpTimeoutException`.
- **Nadomestni način stdio znova zažene sogovornika.** Odjemalca si ne delita
  prenosa, zato podedovani odjemalec zažene nov proces. Prek HTTP znova
  uporabi URL.

## Pričakovano nepodprto

To so funkcije, ki jih Java SDK 2.2.0 ne ponuja. Testi jih obravnavajo kot
pričakovane in ne kot napake:

- **Samodejni način za obe obdobji.** Pythonov `mode="auto"` in TypeScriptov
  `versionNegotiation: { mode: 'auto' }` nimata ustreznice v Javi;
  dokazi so v [Opaženo vedenje SDK-ja](#observed-sdk-behavior). Torej
  Pythonov `test_sdk_auto_mode_downgrades_on_a_bare_401` nima ustreznice v Javi
  ustreznice: ni samodejnega načina za prehod na starejšo različico.
- **Izbira različice protokola v sodobnem odjemalcu.**
- **Preverjanje izhodne sheme v sodobnem odjemalcu.** `Exercise` to opravi.
- **Zavrnitev manjkajočega `resultType`.** Dekodirani rezultat ne pove
  ali polje manjka, zato je sledilni varovalni mehanizem edino preverjanje.
- **Razširitve, vključno z opravili.** Glejte
  [kartico](../../cards/java.md#tier-and-extensions).

## Uradni SDK, ne LangChain4j

Ta zbirka uporablja `io.modelcontextprotocol.sdk:mcp`, uradni Java SDK na
seznamu [SDK-jev](https://modelcontextprotocol.io/docs/sdk). LangChain4j ni
uradni MCP SDK, vzorec LangChain4j pa ne dokazuje skladnosti na dan 2026-07-28
temelji na uradnem SDK-ju, vendar ostaja pri
podedovanem protokolu, razen če nastavite `protocol: MODERN`; glejte
[kartico](../../cards/java.md#choose-the-library).

## NEPREVERJENO

- **Vzorčni CI.** Mapa je registrirana v `.github/samples.json`, in
  `python .github/scripts/samples_ci.py --run` je bilo lokalno uspešno opravljenih (19 testov).
  V GitHub Actions še ni bilo zagnano. Opravilo Maven potrebuje Python na
  izvajalniku, da zažene sogovornike.
- **macOS in Linux.** Preizkušen je bil samo Windows. Sogovorniki in časovne omejitve niso
  odvisni od operacijskega sistema, vendar se vrstice dnevnika lahko razlikujejo.
- **Spring AI `protocol: MODERN`.** Zbirka uporablja SDK neposredno.
- **`-32022`, `-32020`, in `-32021` od resničnega sogovornika.** Noben zamrznjen sogovornik ne pošilja
  jih, zato ti testi uporabljajo nadomestni prenos.
- **Napake HTTP 5xx, 405, 3xx in časovne omejitve HTTP.** `Negotiator` obravnava kot
  izpad (`PeerUnavailable`), vendar jih noben zamrznjen sogovornik ne pošilja, zato jih noben test
  ne preverja.
- **Napačna vrstica v sledi.** Sodobni prenos stdio jo zavrže
  še preden jo `RecordingTransport` vidi, zato je sled ne more prikazati.
- **`modern_peer.py`.** Potrebuje Python SDK. Ta zbirka uporablja
  standardno knjižnico `auth_error_peer.py` kot sodobnega sogovornika s tokenom, zato
  za Python vam ni treba ničesar namestiti.
- **Druga preverjanja v Pythonu.** `RegistrationTests` preverja registracijo
  `x-mcp-header` strežnika Python in
  `test_fresh_captures_match_the_committed_traces` znova posname prepise
  s Python SDK-jem. Ta zbirka je samo za odjemalca in nima ne enega ne drugega.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->