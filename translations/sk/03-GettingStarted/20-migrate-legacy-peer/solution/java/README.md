# Cvičenie so starým peerom v Jave

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto je javová verzia cvičenia so starým peerom/moderným peerom z lekcie. Vy
pripojíte oficiálny
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
k tým istým zmrazeným peerom, ktoré používa [riešenie v Pythone](../python/README.md) ,
a potom na základe komunikácie dokážete, ktorá revízia protokolu sa použila. Zahŕňa iba základné funkcie
. Java nemá cvičenia s rozšíreniami.

Java SDK 2.2.0 nemá automatický fallback. Jeho moderný klient
(`io.modelcontextprotocol.modern.client`) komunikuje iba cez 2026-07-28 a nikdy
neodosiela `initialize`. Jeho starší klient (`io.modelcontextprotocol.client`)
komunikuje s revíziami z roku 2025 a vždy začína `initialize`. Ani jeden z nich
neprepína na druhý. Toto riešenie preto robí downgrade explicitnou,
voliteľnou voľbou a testy dokazujú, že klient vyžadujúci 2026-07-28
pri starom peerovi zlyhá s jasnou chybou namiesto toho, aby potichu spustil 2025-11-25.

Najprv si prečítajte [lekciu](../../README.md) a
[kartu migrácie pre Javu](../../cards/java.md) . Vysvetľujú pravidlá, ktoré táto
testovacia sada overuje.

## Predpoklady

- Temurin JDK 25 (overené s verziou 25.0.5.1+2) a Maven 3.9.x (overené s verziou
  3.9.11).
- Python 3.10 alebo novší vo vašom `PATH` ako `python`. Peery používajú iba štandardnú knižnicu Pythonu, takže pre ne nemusíte nič inštalovať. Ak má váš
  interpret iný názov, nastavte
  premennú prostredia, napríklad `PYTHON` napríklad
  napríklad `$env:PYTHON = "python3"`.

Projekt fixuje verziu `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 pre logovanie a JUnit 6.1.3.

## Spustenie testov

V tomto priečinku:

```powershell
mvn -B -ntp verify
```

Očakávajte `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` a
`BUILD SUCCESS` približne za 20 sekúnd. Každý test spustí vlastný proces peeru
a ukončí ho po skončení testu. Ak chcete spustiť jednu triedu, pridajte
`-Dtest=SilentDowngradeTest`.

Spustenie tiež zámerne vypíše niekoľko riadkov denníka SDK. Sú očakávané:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: starý peer odpovedal na sondu pomocou `{}`.
- `Ignoring a malformed message from the server` a
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  poškodený peer, ako ho vidí najprv moderný a potom starší transport.
- `Tool call result validation failed`: starší klient odmietol
  `--bad-output`.
- `MCP server process failed with code 1`: Windows hlási tento návratový kód
  keď starší klient zastaví peer.

## Ako funguje testovacia sada

Testovacia sada neobsahuje server MCP. Testy spúšťajú peery v Pythone
z `../python` pomocou `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | Čo to je |
| --- | --- |
| `auth_error_peer.py` | Prísny server stdio pre 2026-07-28. `get_forecast` vyžaduje `WEATHER_TOKEN=let-me-in`, inak vráti `-32010`. Odpovedá `initialize` pomocou `-32022`. S tokenom ide o moderný peer. |
| `legacy_peer.py` | Zmrazený server stdio pre 2025-11-25. `--discover-error` vyberá spôsob odpovede `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, alebo neodpovedá. |
| `broken_peer.py` | Nečinný peer, ktorý mlčí alebo zapisuje poškodené údaje. |
| `http_peer.py` | Zmrazený server Streamable HTTP pre 2025-11-25, ktorý odpovedá `server/discover` stavovým kódom 400, 401 alebo 403. |
<!-- markdownlint-enable MD013 -->

Triedy v `src/main/java/com/microsoft/mcp/sample/migration` zabezpečujú prácu
laboratória:

- `Negotiator` je politika pripojenia. Sonduje pomocou `server/discover`
  cez moderného klienta a podľa odpovede určuje éru. Prejde
  na staršieho klienta iba vtedy, keď `Options.allowLegacy()` je true.
  `Options.strict()` nikdy nepoužije fallback.
- `RecordingTransport` a `RecordingLegacyTransport` oba obalia vlastné transporty SDK a zaznamenávajú každú správu JSON-RPC do jedného
  rozhoduje iba na základe trasovania, ktorá revízia sa použila. `WireTrace`.
- `RevisionProof.prove()` vyhodí výnimku
  `requireModern()` ak trasovanie neukazuje `SilentDowngrade` úspešné
  a každá neskoršia požiadavka neobsahovala `server/discover` v `2026-07-28`
  . Použite ho ako kontrolu CI. `_meta`a
- `Exercise.tryTool()` vracajú `tryResources()` v prípade, že peer neoznamuje schopnosť alebo nevypíše nástroj `Outcome`:
  `unsupported` nič sa neodošle
  (keď bola požiadavka odoslaná a zlyhala, alebo), `failed` má jednu podtriedu pre každý výsledok politiky: `ok`.
- `NegotiationException` , a
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`. Testy overujú typ, nielen `SilentDowngrade`to, že sa niečo nepodarilo.
  Ako sa zaznamenáva komunikácia

### Obaja klienti SDK prijímajú transport, ktorý vytvoríte a odovzdáte im. Moderný

má jednu metódu,
`McpClientTransport` , takže `exchange()`zaznamenáva každú požiadavku pred odovzdaním skutočnému transportu a `RecordingTransport`
zaznamenáva každú prijatú správu.
Robí to isté `RecordingLegacyTransport` pre staršieho klienta
a jeho `sendMessage()` metódy. `connect()` Každá správa odoslaná klientom prechádza cez obal, takže zoznam odoslaných

metód je úplný. Keď test overí, že klient odoslal presne
, a
`server/discover`, `tools/list`, dokazuje to, že nebola odoslaná žiadna `tools/call`. Peer nemusí spolupracovať.
`initialize` Čo dokazuje každý test

## Názvy testov sú uvedené ako

. Každá trieda zodpovedá triede v Pythone `Class.method`v
ktorej názov končí na [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) namiesto
`Tests` . Napríklad `Test`zodpovedá `StdioCompatibilityTest` Test
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Čo dokazuje | Pravidlo | Proti modernému peeru prísny klient dohodne verziu |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | . Klient odošle presne `2026-07-28`, takže žiadna `server/discover`, `tools/list`, `tools/call`nezodpovedá `initialize`. `structuredContent` a `outputSchema`prejde. `requireModern()` Klient pre obe éry | MAL BY "**odoslať sondu pomocou** pred odoslaním akejkoľvek inej požiadavky" `server/discover` stdio ([A](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | ktorá uvádza `-32022` spôsobí, že SDK raz zopakuje požiadavku. Výsledkom je moderná verzia bez fallbacku, aj keď je povolený starší režim. Používa sa testovací transport. `2026-07-28` „Klient `server/discover` BY MAL | vybrať vzájomne podporovanú verziu zo **zoznamu a zopakovať požiadavku“** správy o verziách `supported` A ([ktorá uvádza iba](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | vyhodí výnimku `-32022` , aj keď je povolený starší režim. Používa sa testovací transport. `2099-01-01` Verziovanie: „alebo používateľovi zobrazte chybu, ak neexistuje kompatibilná verzia“; stdio: „Nesmie `NoMutualVersion`prejsť späť na | a **vyhodiť výnimku** . Používa sa testovací transport. `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` „rozpoznaná moderná chyba JSON-RPC ... identifikuje moderný server“ `-32021` správy o verziách `ModernPeer`, a | všetky prejdú späť na ([pri](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`keď je povolený starší režim. Trasovanie je `{}` , a `initialize` odmietne ju ako `2025-11-25` „Fallback `server/discover`, `initialize`, `notifications/initialized`, `tools/list`NESMIE `requireModern()` byť viazaný na jeden konkrétny kód chyby“ `legacy`. | stdio **Ak do 1-sekundového časového limitu sondy nepríde odpoveď, pri povolenom režime sa použije fallback. Prísny klient vyhodí výnimku** „žiadna odpoveď na zisťovanie servera do 1 s“ (namiesto toho.) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | „neodpovedá v primeranom časovom limite: server je starý“ `DowngradeRefused` (stdio/Nečinný alebo poškodený peer vyvolá výnimku) do 7 sekúnd, aj po použití fallbacku. Trasovanie zostane | Praktická zásada: ohraničte každé čakanie (Prísny klient voči) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | a `PeerUnavailable` vyhodí výnimku `unproven`. | so správou „server |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | discover failed with -32601 `legacy_peer` (`-32601` Method not found `-32000`) . Peer môže byť serverom pre 2025-11-25, ale tento klient vyžaduje 2026-07-28 a nepoužije fallback na initialize.“ Odošle sa iba `DowngradeRefused` ./Moderný klient voči starému serveru: „V prípade stdio (BY MALI)najprv odoslať `server/discover` aby zlyhanie nastalo deterministicky; klient potom používateľovi zobrazí konkrétnu chybu“ | správy o verziách **Holý moderný klient bez sondy odošle** do `server/discover` . Peer ho spracuje podľa pravidiel z roku 2025 a SDK bez chyby vráti predpoveď. Iba ([zaznamená: „trasovanie ukazuje nepreukázaný stav: požiadavky dostali odpoveď, ale handshake ani zisťovanie neboli úspešné“.](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | „sondovanie sa stále `tools/call` ODPORÚČA `legacy_peer`niektoré staršie servery ... môžu spracovať metódu nejednoznačnú z hľadiska éry `requireModern()` ako napríklad | podľa starších pravidiel“ **stdio**: Starší klient SDK odošle (a `tools/call`) a dostane (. Verziu 2025 získate iba výberom tohto balíka.) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | stále odmietne trasovanie ako `initialize` Praktická zásada: zviditeľnite voľbu downgrade `notifications/initialized` Trasovanie, v ktorom boli úspešné obe metódy `2025-11-25`a `requireModern()` dokazuje `legacy`. | , a |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | ho odmietne. `server/discover` Praktická zásada: ochranná kontrola trasovania v laboratóriu `initialize` pri sonde `conflict`vyhodí výnimku `requireModern()` , aj keď je povolený starší režim. | Zámerný odklon laboratória od doslovného znenia špecifikácie; pozrite si |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` Rozhodnite, kedy použiť fallback (`--guard-discover`) Bez tokenu zostane éra moderná a `PermissionDenied`je | so správou „JSON-RPC error -32010: Permission denied: set [stále prejde.](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Praktická zásada: opravte prihlasovacie údaje, nikdy nepoužívajte downgrade `get_forecast` HTTP 401 a 403 pri sonde vyhodia výnimku `failed` , a odošle sa iba WEATHER_TOKEN". `requireModern()` . SDK | zachová |
| `PermissionTest.http401And403NeverTriggerDowngrade` | výzvu `PermissionDenied`alebo `server/discover` Praktická zásada: kódy 401 a 403 pochádzajú z `McpHttpStatusException` autorizácie `WWW-Authenticate` , nie z verziovania. (`resource_metadata=` Praktická zásada: kódy 401 a 403 pochádzajú z `insufficient_scope`). | autorizácie [, nie z verziovania](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Prázdna odpoveď 400 spôsobí, že prísny klient vyhodí výnimku `DowngradeRefused`. Keď je povolený legacy režim, legacy HTTP klient použije záložný postup na rovnakej URL a `get_forecast` funguje úplne bez prihlasovacích údajov. Preto je záložný postup predvolene vypnutý. | „Pri `400 Bad Request`, klient **BY MAL** pred použitím záložného postupu skontrolovať telo odpovede“; „Ak je telo prázdne alebo nejde o rozpoznanú modernú chybu JSON-RPC, prejdite na `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Platný `structuredContent` je `ok` v oboch obdobiach. | „Servery **MUSIA** poskytovať štruktúrované výsledky, ktoré zodpovedajú tejto schéme“ ([nástroje](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Pri `--bad-output`, moderný klient vráti chybný obsah bez kontroly, takže `Exercise` ho overí a nahlási `failed` („Neplatný štruktúrovaný obsah: ...“). Legacy klient ho odmietne sám („Overenie výsledku volania nástroja zlyhalo“). Chybný obsah je na linke, takže nástroj sa spustil. | „Klienti **BY MALI** overovať štruktúrované výsledky podľa tejto schémy“ (nástroje) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | V oboch obdobiach, `resources` a `get_alerts` nástroj sú `unsupported`. Po pripojení sa odošle jediná požiadavka `tools/list`; neodošle sa ani `resources/list` ani `tools/call` . | V praxi: nepodporované a neúspešné vyžadujú odlišné riešenia; pozrite si [Nepodporované neznamená neúspešné](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Stopovacia ochrana v Jave sa zhoduje s tou v Pythone pri prepisoch v `../python/traces`: `before` je `legacy` na `2025-11-25`, `after` prejde `requireModern()` bez `initialize`a `fallback` je `legacy` po `-32601` odpovedi sondy. | V praxi: overte každý jazyk podľa jedného prepisu |
<!-- markdownlint-enable MD013 -->

## Pozorované správanie SDK

Tieto údaje pochádzajú zo spustení testov 2026-12-05 s Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 a Python 3.13.14 v systéme Windows.

- **Žiadny automatický záložný postup.** Moderný klient nikdy neodosiela `initialize`, a
  zoznam verzií nemožno zmeniť: metóda `protocolVersions()` nástroja na vytvorenie
  je package-private (`McpClient.java` L165), pričom zoznam má predvolene hodnotu
  `[2026-07-28]` (L91). Legacy klient vždy odosiela `initialize`. Ak chcete
  podporovať obe obdobia, váš kód vyberie klienta, ako to robí `Negotiator` .
- **Žiadna automatická sonda.** Moderný klient volá `server/discover` iba vtedy,
  keď zavoláte `discover()`. Bez neho môže volanie starého partnera úspešne prebehnúť
  potichu, ako ukazuje `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` .
- **Chýbajúci `resultType` sa považuje za `complete`.** Odpoveď z roku 2025 neobsahuje
  `resultType`, a moderný klient ju akceptuje. Rovnakú medzeru opisuje
  [Java README lekcie 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  .
- **Odpoveď `{}` sa dekóduje ako `DiscoverResult`.** SDK doplní predvolené hodnoty
  a zaznamená varovanie. `Negotiator` kontroluje surovú odpoveď, či obsahuje
  `supportedVersions`, takže `{}` sa považuje za legacy.
- **Moderný klient nekontroluje `outputSchema`.** `Exercise` overuje
  `structuredContent` pomocou vlastného SDK `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Legacy klient kontroluje `outputSchema`** keď zapnete
  `enableCallToolSchemaCaching(true)`. Potom vyhodí výnimku
  `IllegalArgumentException` („Overenie výsledku volania nástroja zlyhalo“). Keď je zapnuté
  ukladanie do vyrovnávacej pamäte, odošle aj `tools/list` vnútri `initialize()`, preto
  stopa záložného postupu končí `tools/list`.
- **`-32022` sa zopakuje raz** s prvou verziou klienta, ktorá
  obsahuje zoznam chýb. Inak klient vyhodí výnimku `supported` .
  `McpException`. `-32021` príde ako `McpMissingClientCapabilityException`,
  podtrieda `McpException`.
- **Chyby HTTP zachovávajú svoje podrobnosti.** `McpHttpStatusException` má
  `statusCode()`, `headers()`, a `body()`, takže môžete prečítať
  `WWW-Authenticate` výzvu a spustiť proces overenia.
- **Moderný prenos stdio zahadzuje riadky, ktoré nie sú JSON-RPC,**, takže
  chybný peer vyzerá ako nečinný: sonda končí
  `McpTimeoutException`.
- **Záložný postup pre stdio reštartuje peer.** Títo dvaja klienti nezdieľajú
  prenos, preto legacy klient spustí nový proces. Pri HTTP znovu
  použije URL.

## Očakávané nepodporované funkcie

Ide o funkcie, ktoré Java SDK 2.2.0 neposkytuje. Testy ich považujú za
očakávané, nie za zlyhania:

- **Automatický režim pre obe obdobia.** Python `mode="auto"` a TypeScript
  `versionNegotiation: { mode: 'auto' }` nemajú ekvivalent v Jave; dôkazy sú v
  časti [Pozorované správanie SDK](#observed-sdk-behavior). Preto
  Python `test_sdk_auto_mode_downgrades_on_a_bare_401` nemá v Jave
  zodpovedajúcu funkciu: neexistuje automatický režim na prechod na staršiu verziu.
- **Výber verzie protokolu v modernom klientovi.**
- **Overovanie výstupnej schémy v modernom klientovi.** `Exercise` to vykonáva.
- **Odmietnutie chýbajúceho `resultType`.** Dekódovaný výsledok neuvádza
  či pole chýbalo, takže kontrola stopy je jedinou možnosťou.
- **Rozšírenia vrátane Tasks.** Pozrite si
  [kartu](../../cards/java.md#tier-and-extensions).

## Oficiálne SDK, nie LangChain4j

Táto sada používa `io.modelcontextprotocol.sdk:mcp`, oficiálne Java SDK pre
MCP [zoznam SDK](https://modelcontextprotocol.io/docs/sdk). LangChain4j nie je
oficiálne MCP SDK a ukážka LangChain4j nepreukazuje zhodu s požiadavkami z 2026-07-28
. Spring AI 2.1.0 je postavené na oficiálnom SDK, ale zostáva pri
staršom protokole, pokiaľ nenastavíte `protocol: MODERN`; pozrite si
[kartu](../../cards/java.md#choose-the-library).

## NEOVERENÉ

- **Ukážkové CI.** Priečinok je zaregistrovaný v `.github/samples.json`, a
  `python .github/scripts/samples_ci.py --run` lokálne prešlo (19 testami).
  Zatiaľ sa nespustilo v GitHub Actions. Úloha Maven vyžaduje Python na
  spustenie peerov v runneri.
- **macOS a Linux.** Testovalo sa iba v systéme Windows. Peeri a časové limity
  nezávisia od OS, ale riadky v protokole sa môžu líšiť.
- **Spring AI `protocol: MODERN`.** Sada používa SDK priamo.
- **`-32022`, `-32020`, a `-32021` od skutočného peeru.** Žiadny zmrazený peer ich neodosiela
  , preto tieto testy používajú náhradný transport.
- **HTTP 5xx, 405, 3xx a časové limity HTTP.** `Negotiator` považuje za
  výpadok (`PeerUnavailable`), ale žiadny zmrazený peer ich neodosiela, takže ich nepokrýva žiadny test.
  Riadok s chybným obsahom v stope
- **Moderný prenos stdio ho zahadzuje.** skôr, než
  ho `RecordingTransport` zaznamená, takže stopa ho nemôže zachytiť.
- **`modern_peer.py`.** Vyžaduje Python SDK. Táto sada používa
  štandardnú knižnicu `auth_error_peer.py` s tokenom ako moderným peerom, takže
  na používanie Pythonu nemusíte nič inštalovať.
- **Ďalšie kontroly Pythonu.** `RegistrationTests` kontrolujú registráciu servera v Pythone
  `x-mcp-header` a
  `test_fresh_captures_match_the_committed_traces` znova zaznamenávajú prepisy
  pomocou Python SDK. Táto sada testuje iba klienta a nemá ani jednu z týchto funkcií.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->