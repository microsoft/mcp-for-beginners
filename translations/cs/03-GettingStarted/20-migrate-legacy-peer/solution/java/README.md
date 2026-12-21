# Cvičení se starým peerem v Javě

> Tato lekce se zaměřuje na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto je Java verze cvičení se starým peerem/a moderním peerem. Vy
se připojíte k oficiálnímu
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ke stejným zmrazeným peerům, které používá [řešení v Pythonu](../python/README.md) ,
a pak podle komunikace prokážete, která revize protokolu byla použita. Pokrývá pouze základní funkce
Pro Javu nejsou připravena žádná cvičení s rozšířeními.

Java SDK 2.2.0 nemá automatický fallback. Jeho moderní klient
(`io.modelcontextprotocol.modern.client`) komunikuje pouze v revizi 2026-07-28 a nikdy
neodesílá `initialize`. Jeho starší klient (`io.modelcontextprotocol.client`)
komunikuje v revizích z roku 2025 a vždy začíná s `initialize`. Ani jeden z nich
nepřepne na druhý. Toto řešení proto volbu downgrade výslovně
umožňuje a testy ukazují, že klient vyžadující 2026-07-28
na starém peeru skončí chybou místo toho, aby tiše použil 2025-11-25.

Nejdřív si přečtěte [lekci](../../README.md) a
[migrační kartu Javy](../../cards/java.md) . Vysvětlují pravidla, která tato
sada testů ověřuje.

## Předpoklady

- Temurin JDK 25 (ověřeno s verzí 25.0.5.1+2) a Maven 3.9.x (ověřeno s verzí
  3.9.11).
- Python 3.10 nebo novější na vašem `PATH` jako `python`. Peery používají pouze
  standardní knihovnu Pythonu, takže pro ně nemusíte nic instalovat. Pokud má váš
  interpret jiný název, nastavte proměnnou prostředí `PYTHON` na hodnotu
  například `$env:PYTHON = "python3"`.

Projekt používá pevně danou verzi `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 pro logování a JUnit 6.1.3.

## Spuštění testů

V této složce spusťte:

```powershell
mvn -B -ntp verify
```

Očekávejte `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` a
`BUILD SUCCESS` přibližně za 20 sekund. Každý test spustí vlastní proces peeru
a po skončení testu jej ukončí. Chcete-li spustit jednu třídu, přidejte
`-Dtest=SilentDowngradeTest`.

Spuštění záměrně vypíše také několik řádků logu SDK. Jsou očekávané:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: starý peer odpověděl na sondu pomocí `{}`.
- `Ignoring a malformed message from the server` a
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  nefunkční peer, jak jej nejprve zaznamenal moderní a poté starší transport.
- `Tool call result validation failed`: starý klient odmítá
  `--bad-output`.
- `MCP server process failed with code 1`: Windows při ukončení peeru starším klientem hlásí tento návratový kód
  při ukončení peeru starším klientem.

## Jak sada testů funguje

Sada neobsahuje server MCP. Testy spouštějí peery v Pythonu
ze složky `../python` pomocí `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | Popis |
| --- | --- |
| `auth_error_peer.py` | Přísný server stdio pro 2026-07-28. `get_forecast` vyžaduje `WEATHER_TOKEN=let-me-in`, jinak vrací `-32010`. Odpovídá `initialize` pomocí `-32022`. S tokenem jde o moderní peer. |
| `legacy_peer.py` | Zmrazený server stdio pro 2025-11-25. `--discover-error` vybírá, jak odpoví `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, případně mlčí. |
| `broken_peer.py` | Neaktivní peer, který mlčí nebo zapisuje nesmysly. |
| `http_peer.py` | Zmrazený server Streamable HTTP pro 2025-11-25, který odpovídá `server/discover` kódem 400, 401 nebo 403. |
<!-- markdownlint-enable MD013 -->

Třídy v `src/main/java/com/microsoft/mcp/sample/migration` zajišťují práci
laboratoře:

- `Negotiator` určuje zásady připojení. Pomocí `server/discover`
  moderního klienta provede sondu a podle odpovědi určí období. Přepne
  na staršího klienta pouze tehdy, když `Options.allowLegacy()` je true.
  `Options.strict()` nikdy nepřepíná na staršího klienta.
- `RecordingTransport` a `RecordingLegacyTransport` obalují vlastní
  transporty SDK a zaznamenávají každou zprávu JSON-RPC do jednoho `WireTrace`.
- `RevisionProof.prove()` určuje pouze z trasování, která revize byla použita.
  `requireModern()` vyvolá výjimku `SilentDowngrade` pokud trasování neukazuje
  úspěšné `server/discover` a každý pozdější požadavek neobsahuje `2026-07-28`
  v `_meta`. Použijte ji jako kontrolu CI.
- `Exercise.tryTool()` a `tryResources()` vracejí `Outcome`:
  `unsupported` když peer neoznamuje schopnost nebo neuvádí nástroj
  (nic se neodesílá), `failed` když byl požadavek odeslán a selhal, nebo `ok`.
- `NegotiationException` má jednu podtřídu pro každý výsledek zásad:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, a `SilentDowngrade`. Testy ověřují typ, nejen
  to, že něco selhalo.

### Jak se zaznamenává komunikace

Oba klienti SDK přijímají transport, který vytvoříte a předáte jim. Moderní klient
`McpClientTransport` má jednu metodu, `exchange()`takže `RecordingTransport`
zaznamená každý požadavek ještě před předáním skutečnému transportu a
zaznamená každou vrácenou zprávu. `RecordingLegacyTransport` Totéž
dělá i pro staršího klienta `sendMessage()` a `connect()` metody.

Každá zpráva odeslaná klientem prochází obalem, takže seznam odeslaných
metod je úplný. Když test ověří, že klient odeslal přesně
`server/discover`, `tools/list`a `tools/call`, potvrzuje to, že nebylo odesláno žádné
`initialize` . Peer nemusí nijak spolupracovat.

## Co jednotlivé testy ověřují

Názvy testů jsou uvedeny jako `Class.method`. Každá třída odpovídá stejnojmenné třídě v Pythonu
v [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) , jejíž název končí na
`Tests` místo `Test`. Například `StdioCompatibilityTest` odpovídá
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Test | Co ověřuje | Pravidlo |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Proti modernímu peeru vyjedná přísný klient `2026-07-28`. Klient odešle přesně `server/discover`, `tools/list`, `tools/call`, takže žádné `initialize`. `structuredContent` odpovídá `outputSchema`a `requireModern()` projde. | Klient podporující obě období "**MĚL BY** provést sondu pomocí `server/discover` před odesláním jakéhokoli dalšího požadavku ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Odpověď `-32022` uvádějící `2026-07-28` způsobí, že SDK požadavek jednou zopakuje. Výsledkem je moderní režim bez fallbacku, i když je povolen starší režim. Používá se transport typu stub. `server/discover` „Klient | MĚL BY **vybrat vzájemně podporovanou verzi ze** seznamu a požadavek zopakovat `supported` správa verzí ([Odpověď](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | uvádějící pouze `-32022` způsobí vyvolání výjimky `2099-01-01` , i když je povolen starší režim. Používá se stub. `NoMutualVersion`Správa verzí: „nebo zobrazit uživateli chybu, pokud neexistuje žádná kompatibilní verze“; stdio: „Ne | přecházet **na** a `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` vyvolat výjimku `-32021` . Používá se stub. `ModernPeer`„rozpoznaná moderní chyba JSON-RPC ... označuje moderní server“ | správa verzí ([, a](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`všechny přepnou zpět na `{}` v okamžiku `initialize` pokud je povolen starší režim. Trasování je `2025-11-25` , a `server/discover`, `initialize`, `notifications/initialized`, `tools/list`odmítne ji jako `requireModern()` „Fallback `legacy`. | NESMÍ **být podmíněn jedním konkrétním kódem chyby** stdio (Pokud během časového limitu sondy 1 sekunda nepřijde odpověď, povolený fallback přepne do staršího režimu. Přísný klient vyvolá výjimku) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | „server neodpověděl na zjišťovací požadavek do 1 s“ `DowngradeRefused` (místo toho./„neodpovídá v přiměřeném časovém limitu: server je starší“) stdio | Tichý nebo nefunkční peer vyvolá výjimku (do 7 sekund, a to i po přepnutí zpět. Trasování zůstává) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Doporučení: omezte čekání `PeerUnavailable` Přísný klient vůči `unproven`. | a |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | vyvolá výjimku `legacy_peer` (`-32601` se zprávou „zjišťování serveru `-32000`) selhalo s chybou -32601 `DowngradeRefused` Metoda nebyla nalezena/. Peer může být server 2025-11-25, ale tento klient vyžaduje 2026-07-28 a nepřepne zpět na initialize.“ Odeslán byl pouze požadavek (.)Moderní klient vůči staršímu serveru: „Klienti by na stdio `server/discover` MĚLI | nejprve odeslat **pro deterministické selhání; klient pak uživateli zobrazí srozumitelnou chybu“** správa verzí `server/discover` Holý moderní klient bez sondy odešle ([na](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | . Peer jej zpracuje podle pravidel z roku 2025 a SDK vrátí předpověď bez chyby. Pouze `tools/call` zaznamená: „trasování ukazuje neověřený stav: na požadavky bylo odpovězeno, ale handshake ani zjišťování neproběhly úspěšně“ `legacy_peer`„sondování se stále `requireModern()` DOPORUČUJE | některé starší servery ... by zpracovaly metodu s nejednoznačným obdobím **například**: podle sémantiky staršího režimu“ (stdio `tools/call`) Starší klient SDK odešle (a) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | a obdrží `initialize` . Režim 2025 získáte pouze volbou tohoto balíčku. `notifications/initialized` trasování přesto odmítne jako `2025-11-25`Doporučení: zviditelněte volbu downgrade `requireModern()` Trasování, ve kterém byly úspěšné příkazy `legacy`. | a |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | , dokazuje `server/discover` , a `initialize` ho odmítne. `conflict`Doporučení: použijte kontrolu trasování laboratoře `requireModern()` na sondě vyvolá výjimku | , i když je povolen starší režim. |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` Záměrný odklon laboratoře od doslovného znění specifikace; viz (`--guard-discover`) Rozhodnutí, kdy přepnout zpět `PermissionDenied`Bez tokenu zůstává období moderní a | má hodnotu [s hlášením „chyba JSON-RPC -32010: Přístup odepřen: nastavte](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | stále projde. `get_forecast` Doporučení: opravte přihlašovací údaje, nikdy nesnižujte verzi `failed` Kódy HTTP 401 a 403 při sondě vyvolají výjimku WEATHER_TOKEN". `requireModern()` , a odešel pouze | . SDK zachová |
| `PermissionTest.http401And403NeverTriggerDowngrade` | výzvu `PermissionDenied`nebo `server/discover` Doporučení: kódy 401 a 403 pocházejí z `McpHttpStatusException` autorizace `WWW-Authenticate` , nikoli ze správy verzí (`resource_metadata=` . `insufficient_scope`). | . [.](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Prázdná odpověď 400 způsobí, že striktní klient vyhodí výjimku `DowngradeRefused`. Pokud je povolen starší režim, starší HTTP klient přejde na záložní variantu na stejné URL a `get_forecast` funguje zcela bez přihlašovacích údajů. Proto je záložní režim ve výchozím stavu vypnutý. | „V případě `400 Bad Request`, klient **MĚL BY** před přechodem na záložní variantu zkontrolovat tělo odpovědi“; „Pokud je tělo prázdné nebo nejde o rozpoznanou moderní chybu JSON-RPC, přejděte na `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Validní `structuredContent` je `ok` v obou obdobích. | Servery **MUSÍ** poskytovat strukturované výsledky odpovídající tomuto schématu“ ([nástroje](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | U `--bad-output`, moderní klient vrátí chybný obsah bez kontroly, takže `Exercise` jej ověří a nahlásí `failed` („Neplatný strukturovaný obsah: ...“). Starší klient jej odmítne sám („Ověření výsledku volání nástroje selhalo“). Chybný obsah je přenesen po síti, takže se nástroj spustil. | „Klienti **BY MĚLI** ověřovat strukturované výsledky podle tohoto schématu“ (nástroje) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | V obou obdobích, `resources` a `get_alerts` nástroj jsou `unsupported`. Po připojení se odešle jediný požadavek: `tools/list`; neodesílá se `resources/list` ani `tools/call` . | V praxi: nepodporované a neúspěšné volání vyžadují různá řešení; viz [Nepodporované neznamená neúspěšné](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Kontrola trasování v Javě se shoduje s tou v Pythonu u přepisů v `../python/traces`: `before` je `legacy` na `2025-11-25`, `after` projde `requireModern()` bez `initialize`a `fallback` je `legacy` po `-32601` odpovědi sondy. | V praxi: ověřte každý jazyk proti stejnému přepisu |
<!-- markdownlint-enable MD013 -->

## Pozorované chování SDK

Tyto poznatky vycházejí z testů provedených 2026-12-05 s Java SDK 2.2.0, JDK
25.0.5.1+2, Mavenem 3.9.11 a Pythonem 3.13.14 v systému Windows.

- **Bez automatického přechodu na záložní variantu.** Moderní klient nikdy neodesílá `initialize`, a
  seznam verzí změnit nemůžete: metoda `protocolVersions()` builder
  má viditelnost pouze v rámci balíčku (`McpClient.java` L165)a seznam je ve výchozím nastavení
  `[2026-07-28]` (L91). Starší klient odesílá vždy `initialize`. Chcete-li
  podporovat obě období, váš kód vybere klienta, stejně jako to `Negotiator` dělá.
- **Bez automatické sondy.** Moderní klient volá `server/discover` pouze tehdy, když
  zavoláte `discover()`. Bez toho může volání ke starému protějšku proběhnout úspěšně
  bez upozornění, jak ukazuje `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` .
- **Chybějící `resultType` se považuje za `complete`.** Odpověď z roku 2025 neobsahuje
  `resultType`a moderní klient ji přijme. Stejný nedostatek popisuje
  [soubor README k lekci 18 v Javě](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  .
- **Odpověď `{}` se dekóduje jako `DiscoverResult`.** SDK doplní výchozí hodnoty
  a zaznamená varování. `Negotiator` kontroluje nezpracovanou odpověď, zda obsahuje
  `supportedVersions`, takže `{}` se považuje za starší režim.
- **Moderní klient nekontroluje `outputSchema`.** `Exercise` ověřuje
  `structuredContent` pomocí vlastního `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Starší klient kontroluje `outputSchema`** po zapnutí
  `enableCallToolSchemaCaching(true)`. Pak vyhodí výjimku
  `IllegalArgumentException` („Ověření výsledku volání nástroje selhalo“). Při
  zapnutém ukládání do mezipaměti také odešle `tools/list` uvnitř `initialize()`, proto
  trasování záložního přechodu končí `tools/list`.
- **`-32022` se jednou opakuje** s první verzí klienta, kterou
  obsahuje seznam `supported` chybové zprávy. Jinak klient vyhodí výjimku
  `McpException`. `-32021` dorazí jako `McpMissingClientCapabilityException`,
  podtřída `McpException`.
- **Chyby HTTP zachovávají své podrobnosti.** `McpHttpStatusException` obsahuje
  `statusCode()`, `headers()`a `body()`, takže si můžete přečíst
  `WWW-Authenticate` výzvu a zahájit ověřování.
- **Moderní přenos stdio zahazuje řádky, které nejsou JSON-RPC**, takže
  protějšek posílající nesmysly vypadá jako neaktivní: sonda končí
  `McpTimeoutException`.
- **Záložní přechod stdio znovu spustí protějšek.** Oba klienti nesdílejí
  přenos, takže starší klient spustí nový proces. Přes HTTP znovu
  použije URL.

## Očekávané nepodporované funkce

Tohle Java SDK 2.2.0 nenabízí. Testy je považují za
očekávané, nikoli za chyby:

- **Automatický režim pro obě období.** Pythoní `mode="auto"` a TypeScriptí
  `versionNegotiation: { mode: 'auto' }` nemají v Javě ekvivalent; důkazy najdete v
  části [Pozorované chování SDK](#observed-sdk-behavior). Takže
  Pythoní `test_sdk_auto_mode_downgrades_on_a_bare_401` nemá v Javě
  protějšek: neexistuje automatický režim, který by přešel na starší variantu.
- **Výběr verze protokolu v moderním klientovi.**
- **Ověřování výstupního schématu v moderním klientovi.** `Exercise` to provádí.
- **Odmítnutí chybějícího `resultType`.** Dekódovaný výsledek neuvádí
  zda pole chybělo, takže kontrola trasování je jediným ověřením.
- **Rozšíření včetně Tasks.** Viz
  [kartu](../../cards/java.md#tier-and-extensions).

## Oficiální SDK, nikoli LangChain4j

Tato sada používá `io.modelcontextprotocol.sdk:mcp`, oficiální Java SDK, na
seznamu [SDK](https://modelcontextprotocol.io/docs/sdk). LangChain4j není
oficiální MCP SDK a ukázka LangChain4j nedokládá shodu s požadavky k 2026-07-28.
Spring AI 2.1.0 staví na oficiálním SDK, ale používá starší protokol, pokud nenastavíte
; viz `protocol: MODERN`kartu
[.](../../cards/java.md#choose-the-library).

## NEOVĚŘENO

- **Ukázková CI.** Složka je zaregistrována v `.github/samples.json`a
  `python .github/scripts/samples_ci.py --run` lokálně prošlo (19 testů).
  V GitHub Actions se zatím nespustila. Úloha Maven potřebuje v běhovém prostředí Python, aby spustila protějšky.
  běhové prostředí ke spuštění protějšků.
- **macOS a Linux.** Testovalo se pouze ve Windows. Protějšky a časové limity nejsou
  závislé na operačním systému, ale řádky v protokolu se mohou lišit.
- **Spring AI `protocol: MODERN`.** Sada používá SDK přímo.
- **`-32022`, `-32020`a `-32021` od skutečného protějšku.** Žádný zmrazený protějšek je neposílá
  , takže tyto testy používají přenosovou vrstvu se stubem.
- **HTTP 5xx, 405, 3xx a časové limity HTTP.** `Negotiator` považuje za
  výpadek (`PeerUnavailable`), ale žádný zmrazený protějšek je neposílá, takže žádný test je
  nepokrývá.
- **Řádek s nesmyslným obsahem v trasování.** Moderní přenos stdio jej zahodí
  dříve, než jej `RecordingTransport` uvidí, takže ho trasování nemůže zobrazit.
- **`modern_peer.py`.** Vyžaduje Python SDK. Tato sada používá
  standardní knihovnu `auth_error_peer.py` s tokenem jako moderním protějškem, takže
  kvůli Pythonu nemusíte nic instalovat.
- **Další kontroly v Pythonu.** `RegistrationTests` kontrolují registraci serveru v Pythonu a
  `x-mcp-header` znovu zaznamenávají přepisy
  `test_fresh_captures_match_the_committed_traces` pomocí Python SDK. Tato sada testuje pouze klienta a neobsahuje ani jednu z těchto věcí.
  pomocí Python SDK. Tato sada testuje pouze klienta a neobsahuje ani jednu z těchto věcí.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->