# Cvičenie so starým peerom v Jave

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto je javovská verzia cvičenia lekcie so starým peerom a/cvičenia s moderným peerom. Vy
sa pripájate k oficiálnemu
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
a k tým istým zmrazeným peerom, ktoré [používa riešenie v Pythone](../python/README.md) ,
a potom z komunikácie po sieti dokazujete, ktorá revízia protokolu sa použila. Pokrýva iba základné funkcie
. V Jave nie sú žiadne cvičenia s rozšíreniami.

Java SDK 2.2.0 nemá automatický návrat k staršej verzii. Jeho moderný klient
(`io.modelcontextprotocol.modern.client`) hovorí iba protokolom 2026-07-28 a nikdy
neposiela `initialize`. Jeho starší klient (`io.modelcontextprotocol.client`)
hovorí revíziami z roku 2025 a vždy začína s `initialize`. Ani jeden z nich
neprepína na druhý. Toto riešenie preto umožňuje návrat k staršej verzii výslovne,
ako voliteľnú možnosť, a testy ukazujú, že klient, ktorý vyžaduje 2026-07-28,
pri starom peerovi zlyhá s jasnou chybou namiesto toho, aby potichu používal 2025-11-25.

Najprv si prečítajte [lekciu](../../README.md) a
[kartu migrácie v Jave](../../cards/java.md) . Vysvetľujú pravidlá, ktoré táto
sada testov overuje.

## Predpoklady

- Temurin JDK 25 (overené s verziou 25.0.5.1+2) a Maven 3.9.x (overené s verziou
  3.9.11).
- Python 3.10 alebo novší vo vašom `PATH` ako `python`. Peerom stačí štandardná knižnica Pythonu, takže pre ne nemusíte nič inštalovať. Ak má váš
  interpret iný názov, nastavte
  premennú prostredia `PYTHON` , napríklad
  takto `$env:PYTHON = "python3"`.

Projekt používa konkrétnu verziu `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 na zaznamenávanie logov a JUnit 6.1.3.

## Spustenie testov

V tomto priečinku:

```powershell
mvn -B -ntp verify
```

Očakávajte výstup `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` a
`BUILD SUCCESS` približne za 20 sekúnd. Každý test spustí vlastný proces peera
a po skončení testu ho zastaví. Ak chcete spustiť jednu triedu, pridajte
`-Dtest=SilentDowngradeTest`.

Spustenie zámerne vypisuje aj niekoľko riadkov logu SDK. Sú očakávané:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: starý peer odpovedal na sondu pomocou `{}`.
- `Ignoring a malformed message from the server` a
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  chybný peer, ako ho postupne videli moderný a potom starý transport.
- `Tool call result validation failed`: starý klient odmietol
  `--bad-output`.
- `MCP server process failed with code 1`: Windows hlási tento ukončovací kód
  keď starý klient zastaví peer.

## Ako sada testov funguje

Sada neobsahuje server MCP. Testy spúšťajú peerov v Pythone
z `../python` pomocou `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | Čo to je |
| --- | --- |
| `auth_error_peer.py` | Prísny server stdio pre 2026-07-28. `get_forecast` vyžaduje `WEATHER_TOKEN=let-me-in`, inak vráti `-32010`. Odpovedá `initialize` pomocou `-32022`. S tokenom ide o moderný peer. |
| `legacy_peer.py` | Zmrazený server stdio pre 2025-11-25. `--discover-error` určuje, ako odpovedá `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, prípadne mlčí. |
| `broken_peer.py` | Neaktívny peer, ktorý mlčí alebo odosiela chybný obsah. |
| `http_peer.py` | Zmrazený server Streamable HTTP pre 2025-11-25, ktorý odpovedá `server/discover` kódom 400, 401 alebo 403. |
<!-- markdownlint-enable MD013 -->

Triedy v `src/main/java/com/microsoft/mcp/sample/migration` vykonávajú prácu
praktického cvičenia:

- `Negotiator` je politika pripojenia. Pomocou `server/discover`
  sonduje cez moderného klienta a podľa odpovede určuje obdobie. K starému klientovi sa
  vráti iba vtedy, keď `Options.allowLegacy()` je pravdivé.
  `Options.strict()` sa nikdy nevráti k staršej verzii.
- `RecordingTransport` a `RecordingLegacyTransport` obalia vlastné
  transporty SDK a zaznamenávajú každú správu JSON-RPC do jedného `WireTrace`.
- `RevisionProof.prove()` určuje iba podľa stopy, ktorá revízia sa použila.
  `requireModern()` vyhodí výnimku `SilentDowngrade` ak stopa nepreukazuje
  úspešné `server/discover` a každá nasledujúca požiadavka neobsahovala `2026-07-28`
  v `_meta`. Použite ho ako kontrolu v CI.
- `Exercise.tryTool()` a `tryResources()` vracajú `Outcome`:
  `unsupported` ak peer neoznamuje určitú schopnosť alebo neuvádza nástroj
  (nič sa neodošle), `failed` ak bola požiadavka odoslaná a zlyhala, alebo `ok`.
- `NegotiationException` má jednu podtriedu pre každý výsledok politiky:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, a `SilentDowngrade`. Testy overujú typ, nielen
  to, že niečo zlyhalo.

### Ako sa zaznamenáva komunikácia po sieti

Obaja klienti SDK prijímajú transport, ktorý vytvoríte a odovzdáte im. Moderný klient
`McpClientTransport` má jednu metódu, `exchange()`preto `RecordingTransport`
zaznamenáva každú požiadavku pred jej odovzdaním skutočnému transportu a
zaznamenáva každú prijatú správu. `RecordingLegacyTransport` Rovnakým spôsobom
postupuje aj starý klient pri metódach `sendMessage()` a `connect()` .

Každá správa odoslaná klientom prechádza obalom, takže zoznam odoslaných
metód je úplný. Keď test overí, že klient odoslal presne
`server/discover`, `tools/list`a `tools/call`, dokazuje to, že sa neodoslala žiadna
`initialize` . Peer nemusí spolupracovať.

## Čo jednotlivé testy dokazujú

Názvy testov sú uvedené ako `Class.method`. Každá trieda zodpovedá triede v Pythone
v [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) , ktorej názov sa končí na
`Tests` namiesto na `Test`. Napríklad `StdioCompatibilityTest` zodpovedá triede
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Test | Čo dokazuje | Pravidlo |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Pri modernom peerovi prísny klient vyjednáva `2026-07-28`. Klient odošle presne `server/discover`, `tools/list`, `tools/call`, teda žiadnu `initialize`. `structuredContent` zodpovedá `outputSchema`a `requireModern()` prejde. | Klient podporujúci obe éry "**MAL BY** odoslať sondu pomocou `server/discover` pred odoslaním akejkoľvek inej požiadavky" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Odpoveď `-32022` uvádzajúca `2026-07-28` prinúti SDK zopakovať `server/discover` požiadavku raz. Výsledkom je moderná verzia bez návratu k staršej, aj keď je stará verzia povolená. Používa sa tu transportový stub. | „Klient **MAL BY** vybrať vzájomne podporovanú verziu zo `supported` zoznamu a zopakovať požiadavku“ ([verziovanie](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Odpoveď `-32022` uvádzajúca iba `2099-01-01` vyvolá výnimku `NoMutualVersion`, aj keď je stará verzia povolená. Používa sa stub. | Verziovanie: „alebo zobraziť používateľovi chybu, ak neexistuje kompatibilná verzia“; stdio: „Ne **vracať** sa k `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` a `-32021` vyvolá `ModernPeer`. Používa sa stub. | „rozpoznaná moderná chyba JSON-RPC ... označuje moderný server“ ([verziovanie](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, a `{}` všetky sa vrátia k `initialize` v čase `2025-11-25` keď je povolená stará verzia. Stopa je `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, a `requireModern()` odmietne ju ako `legacy`. | „Návrat k staršej verzii **NESMIE** závisieť od jediného konkrétneho kódu chyby“ (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Ak do uplynutia 1-sekundového časového limitu sondy nepríde odpoveď, pri povolenom návrate sa použije stará verzia. Prísny klient vyvolá výnimku `DowngradeRefused` („server neodpovedal na/discover do 1 s“) namiesto toho. | „neodpovedá v primeranom časovom limite: server používa starú verziu“ (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Pri tichom peerovi alebo peerovi odosielajúcom chybný obsah sa vyvolá výnimka `PeerUnavailable` do 7 sekúnd, aj po návrate k staršej verzii. Stopa zostáva `unproven`. | Odporúčanie: stanovte časový limit pre každé čakanie |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Prísny klient pri použití s `legacy_peer` (`-32601` a `-32000`) vyvolá výnimku `DowngradeRefused` so správou „server/discover zlyhalo s kódom -32601 (Metóda sa nenašla). Peer môže byť serverom pre 2025-11-25, no tento klient vyžaduje 2026-07-28 a neprejde k inicializácii ako náhradnému riešeniu.“ Odošle sa iba `server/discover` . | Moderný klient pri použití so starým serverom: „Pri stdio by klienti **MALI** najprv odoslať `server/discover` aby sa chyba dala deterministicky vyvolať; klient potom používateľovi zobrazí zrozumiteľnú chybu s ďalšími krokmi“ ([verziovanie](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Základný moderný klient bez sondy odošle `tools/call` do `legacy_peer`. Peer ju spracuje podľa pravidiel z roku 2025 a SDK bez chyby vráti predpoveď počasia. Iba `requireModern()` upozorní: „stopa ukazuje neoverený stav: požiadavky dostali odpoveď, ale neuspelo ani nadviazanie spojenia, ani zisťovanie“ | „sondovanie sa stále **ODPORÚČA**: niektoré staré servery ... by spracovali metódu s nejednoznačnou érou (ako napríklad `tools/call`) podľa sémantiky staršej verzie“ (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Starý klient SDK odošle `initialize` a `notifications/initialized` a dostane `2025-11-25`. Verziu 2025 získate iba výberom tohto balíka. `requireModern()` napriek tomu odmietne stopu ako `legacy`. | Odporúčanie: návrat k staršej verzii musí byť výslovnou voľbou |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Stopa, v ktorej obe požiadavky `server/discover` a `initialize` uspeli, dokazuje `conflict`, a `requireModern()` ju odmietne. | Odporúčanie: strážna kontrola stopy v praktickom cvičení |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` pri sonde (`--guard-discover`) vyvolá výnimku `PermissionDenied`, aj keď je povolená stará verzia. | Zámerná odchýlka praktického cvičenia od presného znenia špecifikácie; pozrite si časť [Rozhodnite, kedy sa vrátiť k staršej verzii](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Bez tokenu zostáva éra moderná a `get_forecast` je `failed` správa „Chyba JSON-RPC -32010: Povolenie odmietnuté: nastavte WEATHER_TOKEN". `requireModern()` stále prejde. | Odporúčanie: opravte poverenia, nikdy neprechádzajte na staršiu verziu |
| `PermissionTest.http401And403NeverTriggerDowngrade` | Pri sonde vyvolá HTTP 401 a 403 výnimku `PermissionDenied`, pričom sa odoslala iba `server/discover` . SDK `McpHttpStatusException` zachováva `WWW-Authenticate` výzvu (`resource_metadata=` alebo `insufficient_scope`). | Odporúčanie: odpovede 401 a 403 znamenajú problém s [autorizáciou](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nie s verziovaním |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Prázdna odpoveď 400 spôsobí, že prísny klient vyhodí výnimku `DowngradeRefused`Keď je povolený legacy režim, legacy HTTP klient prejde na rovnakú URL a `get_forecast` funguje úplne bez prihlasovacích údajov. Preto je prechod na legacy režim voliteľný. | „Pri `400 Bad Request`by mal klient **skontrolovať** telo odpovede pred prechodom na fallback“; „Ak je telo prázdne alebo nejde o rozpoznanú modernú chybu JSON-RPC, prejdite späť na `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Platné `structuredContent` je `ok` v oboch obdobiach. | „Servery **MUSIA** poskytovať štruktúrované výsledky, ktoré zodpovedajú tejto schéme“ ([nástroje](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Pri `--bad-output`moderný klient vráti chybný obsah bez kontroly, takže `Exercise` ho overí a nahlási `failed` („Neplatný štruktúrovaný obsah: ...“). Legacy klient ho odmietne sám („Overenie výsledku volania nástroja zlyhalo“). Chybný obsah je prenesený po sieti, takže nástroj sa skutočne spustil. | „Klienti **BY MALI** overovať štruktúrované výsledky podľa tejto schémy“ (nástroje) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | V oboch obdobiach `resources` aj `get_alerts` nástroj sú `unsupported`. Po pripojení sa odošle iba požiadavka `tools/list`ani `resources/list` ani `tools/call` sa neodošle. | Odporúčanie: nepodporované a neúspešné prípady si vyžadujú odlišné riešenia; pozri [Nepodporované neznamená neúspešné](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Kontrola trasovania v Jave sa zhoduje s kontrolou v Pythone v prípade prepisov v `../python/traces`: `before` je `legacy` na `2025-11-25`, `after` prejde `requireModern()` bez `initialize`, a `fallback` je `legacy` po `-32601` odpovedi na sondu. | Odporúčanie: skontrolujte každý jazyk pomocou jedného prepisu |
<!-- markdownlint-enable MD013 -->

## Pozorované správanie SDK

Tieto výsledky pochádzajú zo skúšobných behov z 2026-12-05 s Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 a Python 3.13.14 v systéme Windows.

- **Žiadny automatický prechod na legacy režim.** Moderný klient nikdy neodosiela `initialize`, a
  zoznam verzií zmeniť nemôžete: metóda `protocolVersions()` builder
  má viditeľnosť package-private (`McpClient.java` L165), pričom zoznam predvolene obsahuje
  `[2026-07-28]` (L91). Legacy klient odosiela vždy `initialize`. Ak chcete
  podporovať obe obdobia, váš kód vyberie klienta, rovnako ako `Negotiator` to robí.
- **Žiadna automatická sonda.** Moderný klient zavolá `server/discover` iba vtedy, keď
  zavoláte `discover()`. Bez nej môže volanie starého partnera uspieť
  potichu, ako ukazuje `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` .
- **Chýbajúce `resultType` sa považuje za `complete`.** V odpovedi z roku 2025 chýba
  `resultType`, a moderný klient ju prijme. Rovnakú medzeru opisuje
  [súbor README k lekcii 18 pre Javu](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  .
- **Odpoveď `{}` sa dekóduje ako `DiscoverResult`.** SDK doplní predvolené hodnoty
  a zaznamená upozornenie. `Negotiator` kontroluje nespracovanú odpoveď kvôli
  `supportedVersions`, takže `{}` sa považuje za legacy.
- **Moderný klient nekontroluje `outputSchema`.** `Exercise` overuje
  `structuredContent` pomocou vlastného `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Legacy klient kontroluje `outputSchema`** keď zapnete
  `enableCallToolSchemaCaching(true)`. Potom vyhodí výnimku
  `IllegalArgumentException` („Overenie výsledku volania nástroja zlyhalo“). Keď je zapnuté
  ukladanie do vyrovnávacej pamäte, odošle aj `tools/list` vnútri `initialize()`, preto
  trasovanie fallbacku končí na `tools/list`.
- **`-32022` sa zopakuje raz** s prvou verziou klienta, ktorá
  obsahuje v zozname `supported` . V opačnom prípade klient vyhodí výnimku
  `McpException`. `-32021` prichádza ako `McpMissingClientCapabilityException`,
  podtrieda `McpException`.
- **Chyby HTTP zachovávajú svoje podrobnosti.** `McpHttpStatusException` obsahuje
  `statusCode()`, `headers()`, a `body()`, takže si môžete prečítať
  `WWW-Authenticate` výzvu a spustiť tok overenia totožnosti.
- **Moderný prenos stdio zahadzuje riadky, ktoré nie sú JSON-RPC**, takže
  chybný partner vyzerá ako partner, ktorý mlčí: sonda sa končí na
  `McpTimeoutException`.
- **Fallback stdio reštartuje partnera.** Obaja klienti nezdieľajú
  prenos, takže legacy klient spustí nový proces. Pri HTTP znova
  použije URL.

## Očakávané nepodporované funkcie

Toto sú funkcie, ktoré Java SDK 2.2.0 neponúka. Testy ich považujú za
očakávané, nie za zlyhania:

- **Automatický režim pre obe obdobia.** Pythonove `mode="auto"` a TypeScriptove
  `versionNegotiation: { mode: 'auto' }` nemajú v Jave ekvivalent;
  dôkazy sú v časti [Pozorované správanie SDK](#observed-sdk-behavior). Preto
  Pythonov `test_sdk_auto_mode_downgrades_on_a_bare_401` nemá v Jave
  protějšok: neexistuje automatický režim na prechod na staršiu verziu.
- **Výber verzie protokolu v modernom klientovi.**
- **Overovanie výstupnej schémy v modernom klientovi.** `Exercise` to zabezpečuje.
- **Odmietnutie chýbajúceho `resultType`.** Z dekódovaného výsledku nemožno zistiť
  či pole chýbalo, takže kontrola trasovania je jedinou možnosťou overenia.
- **Rozšírenia vrátane úloh.** Pozrite si
  [kartu](../../cards/java.md#tier-and-extensions).

## Oficiálne SDK, nie LangChain4j

Táto testovacia sada používa `io.modelcontextprotocol.sdk:mcp`, oficiálne Java SDK na
zozname [SDK](https://modelcontextprotocol.io/docs/sdk). LangChain4j nie je
oficiálne MCP SDK a ukážka LangChain4j nedokazuje zhodu s požiadavkami z 2026-07-28
. Spring AI 2.1.0 je postavené na oficiálnom SDK, no zostáva pri
legacy protokole, pokiaľ nenastavíte `protocol: MODERN`; pozri
[kartu](../../cards/java.md#choose-the-library).

## NEOVERENÉ

- **Ukážková CI.** Priečinok je zaregistrovaný v `.github/samples.json`, a
  `python .github/scripts/samples_ci.py --run` lokálne prešlo (19 testov).
  Zatiaľ sa nespustilo v GitHub Actions. Na spustenie partnerov potrebuje úloha Maven v
  behovom prostredí Python.
- **macOS a Linux.** Testovalo sa iba v systéme Windows. Partneri a časové limity nie sú
  závislé od operačného systému, no riadky v protokole sa môžu líšiť.
- **Spring AI `protocol: MODERN`.** Testovacia sada používa SDK priamo.
- **`-32022`, `-32020`, a `-32021` od skutočného partnera.** Žiadny zmrazený partner ich neodosiela
  a preto tieto testy používajú stubovací prenos.
- **HTTP 5xx, 405, 3xx a časové limity HTTP.** `Negotiator` považuje ich za
  výpadok (`PeerUnavailable`), no žiadny zmrazený partner ich neodosiela, takže ich netestuje žiadny test
  .
- **Chybný riadok v trasovaní.** Moderný prenos stdio ho zahodí
  skôr, než `RecordingTransport` ho uvidí, takže trasovanie ho nemôže zobraziť.
- **`modern_peer.py`.** Vyžaduje Python SDK. Táto testovacia sada používa
  štandardnú knižnicu `auth_error_peer.py` s tokenom ako moderným partnerom, takže
  na používanie Pythonu nemusíte nič inštalovať.
- **Ďalšie kontroly Pythonu.** `RegistrationTests` kontroluje registráciu
  `x-mcp-header` servera Python a
  `test_fresh_captures_match_the_committed_traces` znovu zaznamenáva prepisy
  pomocou Python SDK. Táto testovacia sada testuje iba klienta a nemá ani jednu z týchto funkcií.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->