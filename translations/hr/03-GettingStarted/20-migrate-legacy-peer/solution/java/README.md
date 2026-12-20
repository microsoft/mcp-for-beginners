# Vježba sa starim peerom u Javi

> Ova lekcija cilja na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ovo je Java verzija vježbe lekcije sa starim peerom/i modernim peerom. Vi
povezujete službeni
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
s istim zamrznutim peerovima koje koristi [Python rješenje](../python/README.md) ,
a zatim iz prometa dokazujete koja je revizija protokola pokrenuta. Obrađuje samo osnovne značajke
Nema vježbi s proširenjima za Javu.

Java SDK 2.2.0 nema automatsko prebacivanje na rezervnu mogućnost. Njegov moderni klijent
(`io.modelcontextprotocol.modern.client`) govori samo 2026-07-28 i nikad ne
šalje `initialize`. Njegov naslijeđeni klijent (`io.modelcontextprotocol.client`)
govori revizije iz 2025. i uvijek započinje s `initialize`. Nijedan od njih
ne prelazi na drugi. Stoga ovo rješenje čini vraćanje na stariju verziju izričitim
izbornim odabirom, a testovi pokazuju da klijent koji zahtijeva 2026-07-28
glasno javlja pogrešku sa starim peerom umjesto da neprimjetno pokrene 2025-11-25.

Najprije pročitajte [lekciju](../../README.md) i
[Java migracijsku karticu](../../cards/java.md) . U njima su objašnjena pravila koja ovaj skup
provjerava.

## Preduvjeti

- Temurin JDK 25 (provjereno s 25.0.5.1+2) i Maven 3.9.x (provjereno s
  3.9.11).
- Pythonom 3.10 ili novijim na vašem `PATH` kao `python`. Peerovi koriste samo
  standardnu biblioteku Pythona, pa za njih ne morate ništa instalirati. Ako vaš
  interpreter ima drugi naziv, postavite varijablu `PYTHON` okruženja, na primjer
  primjer `$env:PYTHON = "python3"`.

Projekt fiksira verziju `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 za zapisnike i JUnit 6.1.3.

## Pokrenite testove

Iz ove mape:

```powershell
mvn -B -ntp verify
```

Očekujte `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` i
`BUILD SUCCESS` za otprilike 20 sekundi. Svaki test pokreće vlastiti proces peera
i zaustavlja ga kad test završi. Da biste pokrenuli jednu klasu, dodajte
`-Dtest=SilentDowngradeTest`.

Pokretanje namjerno ispisuje i neke retke zapisnika SDK-a. To je očekivano:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: stari peer odgovorio je na provjeru s `{}`.
- `Ignoring a malformed message from the server` i
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  peer s neispravnim podacima, kako su ga vidjeli najprije moderni, a zatim naslijeđeni transport.
- `Tool call result validation failed`: naslijeđeni klijent odbija
  `--bad-output`.
- `MCP server process failed with code 1`: Windows prijavljuje ovaj izlazni kôd
  kad naslijeđeni klijent zaustavi peer.

## Kako skup testova funkcionira

Skup testova ne sadrži MCP poslužitelj. Testovi pokreću Python peerove
iz `../python` s pomoću `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | Opis |
| --- | --- |
| `auth_error_peer.py` | Strogi stdio poslužitelj za 2026-07-28. `get_forecast` zahtijeva `WEATHER_TOKEN=let-me-in`, inače vraća `-32010`. Odgovara `initialize` s `-32022`. Uz token je to moderni peer. |
| `legacy_peer.py` | Zamrznuti stdio poslužitelj za 2025-11-25. `--discover-error` odabire kako će odgovoriti `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, ili će šutjeti. |
| `broken_peer.py` | Neispravan peer koji šuti ili šalje neispravne podatke. |
| `http_peer.py` | Zamrznuti poslužitelj Streamable HTTP za 2025-11-25 koji odgovara `server/discover` s 400, 401 ili 403. |
<!-- markdownlint-enable MD013 -->

Klase u `src/main/java/com/microsoft/mcp/sample/migration` obavljaju posao
laboratorijske vježbe:

- `Negotiator` je pravilo povezivanja. Provjerava pomoću `server/discover`
  putem modernog klijenta i na temelju odgovora određuje razdoblje. Vraća se
  na naslijeđeni klijent samo ako je `Options.allowLegacy()` istinito.
  `Options.strict()` nikad se ne vraća na stariju verziju.
- `RecordingTransport` i `RecordingLegacyTransport` obuhvaćaju vlastite transporte SDK-a i bilježe svaku JSON-RPC poruku u jednom
  zapisu `WireTrace`.
- `RevisionProof.prove()` određuje samo na temelju traga koja je revizija pokrenuta.
  `requireModern()` izbacuje pogrešku `SilentDowngrade` osim ako trag ne pokazuje
  uspješan `server/discover` i da je svaki kasniji zahtjev sadržavao `2026-07-28`
  u `_meta`. Upotrijebite ga kao CI zaštitu.
- `Exercise.tryTool()` i `tryResources()` vraćaju `Outcome`:
  `unsupported` kad peer ne oglašava mogućnost ili ne navodi alat
  (ništa se ne šalje), `failed` kad je zahtjev poslan i nije uspio, ili `ok`.
- `NegotiationException` ima podklasu za svaki ishod pravila:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, i `SilentDowngrade`. Testovi provjeravaju vrstu, a ne samo
  da nešto nije uspjelo.

### Kako se bilježi promet

Oba klijenta SDK-a prihvaćaju transport koji izradite i proslijedite im. Moderni
`McpClientTransport` ima jednu metodu, `exchange()`, pa `RecordingTransport`
bilježi svaki zahtjev prije nego što ga preda stvarnom transportu, a
bilježi svaku poruku koja stigne kao odgovor. `RecordingLegacyTransport` Isto
radi i za naslijeđene metode `sendMessage()` i `connect()` .

Svaka poruka koju klijent pošalje prolazi kroz omotač, pa je popis poslanih
metoda potpun. Kad test provjerava da je klijent poslao točno
`server/discover`, `tools/list`, i `tools/call`, to dokazuje da nijedan
`initialize` nije poslan. Peer ne mora surađivati.

## Što svaki test dokazuje

Nazivi testova prikazani su kao `Class.method`. Svaka klasa odražava Pythonovu klasu
u [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) čijem nazivu završetak glasi
`Tests` umjesto `Test`. Na primjer, `StdioCompatibilityTest` odražava
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Test | Što dokazuje | Pravilo |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | U odnosu na moderni peer, strogi klijent dogovara `2026-07-28`. Klijent šalje točno `server/discover`, `tools/list`, `tools/call`, pa nijedan `initialize`. `structuredContent` ne odgovara `outputSchema`, a `requireModern()` prolazi. | Klijent koji podržava oba razdoblja "**TREBAO BI** provjeriti podršku s pomoću `server/discover` prije slanja bilo kojeg drugog zahtjeva" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Odgovor `-32022` koji navodi `2026-07-28` uzrokuje da SDK ponovi zahtjev `server/discover` jednom. Rezultat je moderan, bez vraćanja na stariju verziju, čak i kad je naslijeđeni način dopušten. Koristi zamjenski transport. | „Klijent **TREBAO BI** odabrati uzajamno podržanu verziju s popisa `supported` i ponoviti zahtjev” ([verzioniranje](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Odgovor `-32022` koji navodi samo `2099-01-01` izbacuje pogrešku `NoMutualVersion`, čak i kad je naslijeđeni način dopušten. Koristi zamjenski transport. | Verzioniranje: „ili prikazati korisniku pogrešku ako ne postoji kompatibilna verzija”; stdio: „Nemojte **se** vraćati na `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` i `-32021` izbacite pogrešku `ModernPeer`. Koristi zamjenski transport. | „prepoznata moderna JSON-RPC pogreška ... ukazuje na moderni poslužitelj” ([verzioniranje](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, a `{}` svi se vraćaju na `initialize` u `2025-11-25` kad je naslijeđeni način dopušten. Trag je `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, a `requireModern()` odbacuje ga kao `legacy`. | „Vraćanje na stariju verziju **NE SMIJE** ovisiti o jednom određenom kodu pogreške” (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Ako nema odgovora unutar jedn sekunde za provjeru, dopušteno vraćanje na stariju verziju događa se; strogi klijent izbacuje pogrešku `DowngradeRefused` („nema odgovora na otkrivanje poslužitelja unutar 1 s”/„nema odgovora na otkrivanje poslužitelja unutar 1 s”) umjesto toga. | „ne odgovori unutar razumnog vremenskog ograničenja: poslužitelj je naslijeđeni” (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Tihi peer ili peer s neispravnim podacima izaziva pogrešku `PeerUnavailable` unutar 7 sekundi, čak i nakon vraćanja na stariju verziju. Trag ostaje `unproven`. | Dobra praksa: vremenski ograničite svako čekanje |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Strogi klijent u odnosu na `legacy_peer` (`-32601` i `-32000`) izbacuje pogrešku `DowngradeRefused` s porukom „otkrivanje poslužitelja/nije uspjelo s -32601 (Metoda nije pronađena)”. Peer može biti poslužitelj za 2025-11-25, ali ovaj klijent zahtijeva 2026-07-28 i neće se vratiti na initialize.” Poslan je samo `server/discover` . | Moderni klijent u odnosu na naslijeđeni poslužitelj: „Na stdio klijenti **TREBALI BI** najprije poslati `server/discover` kako bi deterministički izazvali pogrešku; klijent zatim korisniku prikazuje korisnu poruku o pogrešci” ([verzioniranje](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Jednostavan moderni klijent, bez provjere, šalje `tools/call` na `legacy_peer`. Peer ga obrađuje prema pravilima iz 2025., a SDK vraća prognozu bez pogreške. Samo `requireModern()` primjećuje: „trag pokazuje neprovjereno: zahtjevi su dobili odgovor, ali rukovanje ili otkrivanje nije uspjelo” | „provjera se i dalje **PREPORUČUJE**: neki naslijeđeni poslužitelji ... obradili bi metodu čije je razdoblje dvosmisleno (kao što je `tools/call`) prema naslijeđenoj semantici” (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Naslijeđeni klijent SDK-a šalje `initialize` i `notifications/initialized` te dobiva `2025-11-25`. Do verzije 2025. dolazite samo ako odaberete taj paket. `requireModern()` i dalje odbacuje trag kao `legacy`. | Dobra praksa: učinite vraćanje na stariju verziju vidljivim odabirom |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Trag u kojem su i `server/discover` i `initialize` uspjeli dokazuje `conflict`, a `requireModern()` ga odbacuje. | Dobra praksa: zaštita laboratorijskog traga |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` tijekom provjere (`--guard-discover`) izbacuje pogrešku `PermissionDenied`, čak i kad je naslijeđeni način dopušten. | Namjerno odstupanje laboratorijske vježbe od doslovnog teksta specifikacije; pogledajte [Odlučite kada se vratiti na stariju verziju](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Bez tokena razdoblje ostaje moderno, a `get_forecast` prolazi `failed` uz poruku „JSON-RPC pogreška -32010: Dozvola odbijena: postavite WEATHER_TOKEN". `requireModern()` i dalje prolazi. | Dobra praksa: ispravite vjerodajnice, nikad se ne vraćajte na stariju verziju |
| `PermissionTest.http401And403NeverTriggerDowngrade` | HTTP 401 i 403 tijekom provjere izazivaju pogrešku `PermissionDenied`, a poslan je samo `server/discover` . SDK-ov `McpHttpStatusException` zadržava `WWW-Authenticate` izazov (`resource_metadata=` ili `insufficient_scope`). | Dobra praksa: odgovori 401 i 403 potječu od [autorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), a ne od verzioniranja |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Prazan odgovor 400 uzrokuje iznimku u strogom klijentu `DowngradeRefused`. Kad je dopušten naslijeđeni način, naslijeđeni HTTP klijent koristi rezervni postupak na istom URL-u, a `get_forecast` radi i bez ikakvih vjerodajnica. Zato je rezervni postupak isključen prema zadanim postavkama. | „Na `400 Bad Request`, klijent **TREBAO BI** pregledati tijelo odgovora prije nego što prijeđe na rezervni postupak”; „Ako je tijelo prazno ili nije prepoznata moderna pogreška JSON-RPC-a, prijeđite na rezervni postupak za `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Valjani `structuredContent` jest `ok` u obje ere. | „Poslužitelji **MORAJU** pružiti strukturirane rezultate koji su u skladu s ovom shemom” ([alati](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Uz `--bad-output`, moderni klijent vraća neispravan sadržaj bez provjere, pa `Exercise` provjerava ga i prijavljuje `failed` („Nevaljan strukturirani sadržaj: ...”). Naslijeđeni klijent sam ga odbacuje („Provjera rezultata poziva alata nije uspjela”). Neispravan sadržaj je u prijenosu, dakle alat je pokrenut. | „Klijenti **TREBAJU** provjeravati strukturirane rezultate prema ovoj shemi” (alati) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | U obje ere, `resources` i `get_alerts` alat su `unsupported`. Nakon povezivanja šalje se samo zahtjev `tools/list`; ne šalje se ni `resources/list` ni `tools/call` . | Praktični savjet: nepodržano i neuspješno zahtijevaju različite popravke; pogledajte [Nepodržano nije neuspješno](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Java zaštita traga slaže se s Pythonovom za transkripte u `../python/traces`: `before` jest `legacy` na `2025-11-25`, `after` prolazi `requireModern()` bez `initialize`, a `fallback` jest `legacy` nakon `-32601` odgovora probe. | Praktični savjet: provjerite svaki jezik prema istom transkriptu |
<!-- markdownlint-enable MD013 -->

## Uočeno ponašanje SDK-a

Ovo proizlazi iz testnih izvođenja 2026-12-05 s Java SDK-om 2.2.0, JDK-om
25.0.5.1+2, Mavenom 3.9.11 i Pythonom 3.13.14 u sustavu Windows.

- **Nema automatskog rezervnog postupka.** Moderni klijent nikad ne šalje `initialize`, i
  ne možete mijenjati njegov popis verzija: metoda `protocolVersions()` graditelja
  ima vidljivost package-private (`McpClient.java` L165), a popis je prema zadanim postavkama
  `[2026-07-28]` (L91). Naslijeđeni klijent uvijek šalje `initialize`. Da biste
  podržali obje ere, vaš kod odabire klijenta, kao što `Negotiator` čini.
- **Nema automatske probe.** Moderni klijent poziva `server/discover` samo kad
  vi pozovete `discover()`. Bez toga poziv starom sugovorniku može uspjeti
  neprimjetno, kao što `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` pokazuje.
- **Nepostojeći `resultType` računa se kao `complete`.** Odgovor iz 2025. nema
  `resultType`, a moderni klijent ga prihvaća.
  [Java README za lekciju 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  opisuje isti nedostatak.
- **Odgovor `{}` dekodira se kao `DiscoverResult`.** SDK postavlja zadane vrijednosti
  i bilježi upozorenje. `Negotiator` provjerava sirovi odgovor radi
  `supportedVersions`, pa `{}` računa se kao naslijeđeni.
- **Moderni klijent ne provjerava `outputSchema`.** `Exercise` provjerava
  `structuredContent` pomoću vlastitog SDK-a `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Naslijeđeni klijent provjerava `outputSchema`** kad uključite
  `enableCallToolSchemaCaching(true)`. Zatim izbacuje iznimku
  `IllegalArgumentException` („Provjera rezultata poziva alata nije uspjela”). Kad je
  predmemoriranje uključeno, šalje i `tools/list` unutar `initialize()`, zbog čega
  trag rezervnog postupka završava s `tools/list`.
- **`-32022` ponovno se pokušava jednom** s prvom verzijom klijenta koja
  sadrži popis pogreške. U suprotnom klijent izbacuje iznimku `supported` stiže kao
  `McpException`. `-32021` dolazi kao `McpMissingClientCapabilityException`,
  podklasa od `McpException`.
- **HTTP pogreške zadržavaju pojedinosti.** `McpHttpStatusException` ima
  `statusCode()`, `headers()`, i `body()`, pa možete pročitati
  `WWW-Authenticate` izazov i pokrenuti tijek provjere autentičnosti.
- **Moderni stdio transport odbacuje retke koji nisu JSON-RPC**, pa
  neispravan sugovornik izgleda kao da šuti: proba završava s
  `McpTimeoutException`.
- **Rezervni postupak za stdio ponovno pokreće sugovornika.** Dva klijenta ne dijele
  transport, pa naslijeđeni klijent pokreće novi proces. Preko HTTP-a
  ponovno upotrebljava URL.

## Očekivano nepodržano

To su značajke koje Java SDK 2.2.0 ne nudi. Testovi ih smatraju
očekivanima, a ne neuspjesima:

- **Automatski način rada za obje ere.** Pythonov `mode="auto"` i TypeScriptov
  `versionNegotiation: { mode: 'auto' }` nemaju ekvivalent u Javi;
  dokazi su u [Uočeno ponašanje SDK-a](#observed-sdk-behavior). Dakle,
  Pythonov `test_sdk_auto_mode_downgrades_on_a_bare_401` nema ekvivalent u Javi
  nema automatskog načina rada za prelazak na stariju verziju.
- **Odabir verzije protokola u modernom klijentu.**
- **Provjera valjanosti izlazne sheme u modernom klijentu.** `Exercise` to radi.
- **Odbijanje nepostojećeg `resultType`.** Dekodirani rezultat ne govori
  je li polje izostalo, pa je zaštita traga jedina provjera.
- **Proširenja, uključujući Tasks.** Pogledajte
  [karticu](../../cards/java.md#tier-and-extensions).

## Službeni SDK, a ne LangChain4j

Ovaj paket koristi `io.modelcontextprotocol.sdk:mcp`, službeni Java SDK, na
službenom [popisu SDK-ova](https://modelcontextprotocol.io/docs/sdk). LangChain4j nije
službeni MCP SDK, a primjer LangChain4j ne dokazuje sukladnost s verzijom od 2026-07-28.
Spring AI 2.1.0 temelji se na službenom SDK-u, ali ostaje na
naslijeđenom protokolu osim ako ne postavite `protocol: MODERN`; pogledajte
[karticu](../../cards/java.md#choose-the-library).

## NEPROVJERENO

- **CI uzorka.** Mapa je registrirana u `.github/samples.json`, a
  `python .github/scripts/samples_ci.py --run` lokalno je prošlo (19 testova).
  Još nije pokrenuto u GitHub Actions. Mavenov posao treba Python na
  runneru za pokretanje sugovornika.
- **macOS i Linux.** Testirano je samo u sustavu Windows. Sugovornici i vremenska ograničenja ne
  ovise o operacijskom sustavu, ali retci zapisnika mogu se razlikovati.
- **Spring AI `protocol: MODERN`.** Paket izravno koristi SDK.
- **`-32022`, `-32020`, a `-32021` iz stvarnog sugovornika.** Nijedan zamrznuti sugovornik ne šalje
  ih, pa ti testovi koriste transportnu zamjenu.
- **HTTP 5xx, 405, 3xx i HTTP vremenska ograničenja.** `Negotiator` tretira ih kao
  prekid rada (`PeerUnavailable`), ali nijedan zamrznuti sugovornik ih ne šalje, pa nijedan test
  ih ne pokriva.
- **Neispravan redak u tragu.** Moderni stdio transport ga odbacuje
  prije nego što ga `RecordingTransport` vidi, pa ga trag ne može prikazati.
- **`modern_peer.py`.** Za to je potreban Python SDK. Ovaj paket koristi
  standardnu biblioteku `auth_error_peer.py` s tokenom kao modernim sugovornikom, pa
  ne morate ništa instalirati za Python.
- **Ostale Pythonove provjere.** `RegistrationTests` provjeravaju registraciju
  `x-mcp-header` poslužitelja u Pythonu i
  `test_fresh_captures_match_the_committed_traces` ponovno snimaju transkripte
  pomoću Python SDK-a. Ovaj je paket samo klijentski i nema ni jedno ni drugo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->