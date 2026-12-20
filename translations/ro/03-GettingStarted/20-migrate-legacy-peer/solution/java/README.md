# Exercițiu cu peer-uri vechi în Java

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aceasta este versiunea Java a exercițiului cu peer vechi/și peer modern din lecție. Vei
conecta versiunea oficială
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
la aceleași peer-uri fixe pe care le [soluția Python](../python/README.md) le folosește,
apoi vei demonstra din traficul transmis ce revizie a protocolului a fost utilizată. Sunt acoperite doar funcționalitățile de bază
Nu există exerciții pentru extensii în Java.

Java SDK 2.2.0 nu are revenire automată. Clientul său modern
(`io.modelcontextprotocol.modern.client`) folosește doar versiunea 2026-07-28 și nu trimite niciodată
niciun `initialize`. Clientul său vechi (`io.modelcontextprotocol.client`)
folosește reviziile din 2025 și începe întotdeauna cu `initialize`. Niciunul dintre ele nu
comută la celălalt. Prin urmare, această soluție face din retrogradare o alegere explicită,
opțională, iar testele demonstrează că un client care necesită versiunea 2026-07-28
eșuează clar în fața unui peer vechi, în loc să ruleze în tăcere versiunea 2025-11-25.

Citește mai întâi [lecția](../../README.md) și
[fișa de migrare Java](../../cards/java.md) Mai întâi. Acestea explică regulile pe care le verifică această
suită.

## Cerințe preliminare

- Temurin JDK 25 (verificat cu versiunea 25.0.5.1+2) și Maven 3.9.x (verificat cu versiunea
  3.9.11).
- Python 3.10 sau o versiune ulterioară pe sistemul tău `PATH` sub numele `python`. Peer-urile folosesc doar biblioteca
  standard Python, deci nu trebuie să instalezi nimic pentru ele. Dacă
  interpretorul tău are alt nume, setează variabila de mediu `PYTHON` ; de
  exemplu `$env:PYTHON = "python3"`.

Proiectul fixează versiunea `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 pentru jurnale și JUnit 6.1.3.

## Rularea testelor

Din acest dosar:

```powershell
mvn -B -ntp verify
```

Așteaptă-te la `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` și
`BUILD SUCCESS` în aproximativ 20 de secunde. Fiecare test pornește propriul proces peer
și îl oprește la încheierea testului. Pentru a rula o singură clasă, adaugă
`-Dtest=SilentDowngradeTest`.

Rularea afișează intenționat și câteva linii de jurnal ale SDK-ului. Sunt așteptate:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: un peer vechi a răspuns la sondă cu `{}`.
- `Ignoring a malformed message from the server` și
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  peer-ul cu date corupte, observat mai întâi de transportul modern și apoi de cel vechi.
- `Tool call result validation failed`: clientul vechi respinge
  `--bad-output`.
- `MCP server process failed with code 1`: Windows raportează acest cod de ieșire
  când clientul vechi oprește un peer.

## Cum funcționează suita

Suita nu include un server MCP. Testele pornesc peer-urile Python
din `../python` cu `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | Descriere |
| --- | --- |
| `auth_error_peer.py` | Un server stdio strict pentru versiunea 2026-07-28. `get_forecast` necesită `WEATHER_TOKEN=let-me-in`, altfel returnează `-32010`. Răspunde `initialize` cu `-32022`. Cu tokenul, acesta este peer-ul modern. |
| `legacy_peer.py` | Un server stdio fix pentru versiunea 2025-11-25. `--discover-error` alege cum răspunde `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, sau nu răspunde. |
| `broken_peer.py` | Un peer inactiv, care nu răspunde sau trimite date corupte. |
| `http_peer.py` | Un server HTTP Streamable fix pentru versiunea 2025-11-25, care răspunde `server/discover` cu 400, 401 sau 403. |
<!-- markdownlint-enable MD013 -->

Clasele din `src/main/java/com/microsoft/mcp/sample/migration` realizează activitatea
de laborator:

- `Negotiator` este politica de conectare. Sondează prin `server/discover`
  clientul modern și stabilește perioada pe baza răspunsului. Revine
  la clientul vechi doar dacă `Options.allowLegacy()` este true.
  `Options.strict()` nu revine niciodată la versiunea veche.
- `RecordingTransport` și `RecordingLegacyTransport` încapsulează propriile transporturi ale SDK-ului și înregistrează fiecare mesaj JSON-RPC într-o
  singură `WireTrace`.
- `RevisionProof.prove()` stabilește doar pe baza urmei ce revizie a fost utilizată.
  `requireModern()` aruncă o excepție `SilentDowngrade` dacă urma nu indică o
  reușită `server/discover` și dacă fiecare solicitare ulterioară nu a inclus `2026-07-28`
  în `_meta`. Folosește-o ca verificare CI.
- `Exercise.tryTool()` și `tryResources()` returnează un `Outcome`:
  `unsupported` când peer-ul nu anunță o capabilitate sau nu enumeră un instrument
  (nu se trimite nimic), `failed` când o solicitare a fost trimisă și a eșuat, sau `ok`.
- `NegotiationException` are câte o subclasă pentru fiecare rezultat al politicii:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, și `SilentDowngrade`. Testele verifică tipul, nu doar
  faptul că ceva a eșuat.

### Cum se înregistrează traficul

Ambii clienți SDK acceptă un transport pe care îl construiești și îl transmiți. Clientul modern
`McpClientTransport` are o metodă, `exchange()`, așa că `RecordingTransport`
înregistrează fiecare solicitare înainte de a o transmite transportului real și
înregistrează fiecare mesaj primit ca răspuns. `RecordingLegacyTransport` face
același lucru pentru clientul vechi și metodele sale `sendMessage()` și `connect()` .

Fiecare mesaj trimis de un client trece prin înveliș, astfel încât lista metodelor
trimise este completă. Când un test verifică dacă clientul a trimis exact
`server/discover`, `tools/list`, și `tools/call`, acest lucru demonstrează că nu a fost trimis niciun
`initialize` . Peer-ul nu trebuie să coopereze.

## Ce demonstrează fiecare test

Numele testelor sunt afișate ca `Class.method`. Fiecare clasă corespunde clasei Python
din [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) al cărei nume se termină cu
`Tests` în loc de `Test`. De exemplu, `StdioCompatibilityTest` corespunde cu
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Test | Ce demonstrează | Regulă |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | În cazul peer-ului modern, un client strict negociază versiunea `2026-07-28`. Clientul trimite exact `server/discover`, `tools/list`, `tools/call`, deci niciun `initialize`. `structuredContent` nu corespunde cu `outputSchema`, iar `requireModern()` reușește. | Un client compatibil cu ambele perioade "**AR TREBUI SĂ** sondeze cu `server/discover` înainte de a trimite orice altă solicitare" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | O `-32022` care enumeră `2026-07-28` determină SDK-ul să reîncerce `server/discover` o dată. Rezultatul este modern, fără revenire la versiunea veche, chiar și atunci când aceasta este permisă. Folosește un transport simulativ. | Clientul **AR TREBUI SĂ** aleagă o versiune acceptată de ambele părți din lista de `supported` versiuni și să reîncerce solicitarea" ([versiuni](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | O `-32022` care enumeră doar `2099-01-01` aruncă o excepție `NoMutualVersion`, chiar și atunci când versiunea veche este permisă. Folosește un transport simulativ. | Versiuni: "sau să afișeze o eroare utilizatorului dacă nu există nicio versiune compatibilă"; stdio: "Nu **reveni** la versiunea `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` și `-32021` aruncă o excepție `ModernPeer`. Folosește un transport simulativ. | "o eroare JSON-RPC modernă recunoscută ... identifică un server modern" ([versiuni](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, iar `{}` toate revin la `initialize` la `2025-11-25` când versiunea veche este permisă. Urma este `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, iar `requireModern()` o respinge ca `legacy`. | Revenirea **NU TREBUIE SĂ** depindă de un singur cod de eroare specific" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Dacă nu primește răspuns în intervalul de sondare de 1 secundă, revine la versiunea veche când aceasta este permisă. Un client strict aruncă `DowngradeRefused` ("niciun răspuns la descoperirea serverului/într-o secundă") în schimb. | "nu răspunde într-un interval rezonabil: serverul este vechi" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Un peer care nu răspunde sau trimite date corupte determină o excepție `PeerUnavailable` în cel mult 7 secunde, chiar și după revenirea la versiunea veche. Urma rămâne `unproven`. | Bune practici: limitează durata fiecărei așteptări |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Un client strict conectat la `legacy_peer` (`-32601` și `-32000`) aruncă o excepție `DowngradeRefused` cu mesajul „descoperirea serverului/a eșuat cu -32601 (Metodă negăsită). Peer-ul poate fi un server 2025-11-25, dar acest client necesită versiunea 2026-07-28 și nu va reveni la initialize.” A fost trimis doar `server/discover` . | Client modern conectat la un server vechi: „În cazul stdio, clienții **AR TREBUI SĂ** trimită mai întâi `server/discover` pentru a eșua în mod determinist; apoi clientul afișează utilizatorului o eroare utilă” ([versiuni](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Un client modern simplu, fără sondare, trimite `tools/call` către `legacy_peer`. Peer-ul o execută conform regulilor din 2025, iar SDK-ul returnează prognoza fără nicio eroare. Doar `requireModern()` observă: „urma arată că nu s-a demonstrat nimic: solicitările au primit răspuns, dar nu a reușit niciun schimb de confirmare sau descoperire” | Sondarea este în continuare **RECOMANDATĂ**: unele servere vechi ... ar procesa o metodă ambiguă din perspectiva perioadei (precum `tools/call`) conform semanticii vechi" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Clientul vechi al SDK-ului trimite `initialize` și `notifications/initialized` și primește `2025-11-25`. Obții versiunea 2025 doar alegând acel pachet. `requireModern()` tot respinge urma ca `legacy`. | Bune practici: fă din retrogradare o alegere vizibilă |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | O urmă în care atât `server/discover` cât și `initialize` au reușit demonstrează `conflict`, iar `requireModern()` o respinge. | Bune practici: verificarea urmei în laborator |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` în timpul sondării (`--guard-discover`) aruncă o excepție `PermissionDenied`, chiar și când versiunea veche este permisă. | Abaterea deliberată a laboratorului de la formularea exactă a specificației; consultă [Decide când să revii la versiunea veche](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Fără token, perioada rămâne modernă, iar `get_forecast` este `failed` cu mesajul „eroare JSON-RPC -32010: Permisiune refuzată: setează WEATHER_TOKEN". `requireModern()` reușește în continuare. | Bune practici: repară acreditările, nu reveni la o versiune mai veche |
| `PermissionTest.http401And403NeverTriggerDowngrade` | Sondele HTTP 401 și 403 aruncă `PermissionDenied`, iar singurul `server/discover` trimis a fost `McpHttpStatusException` SDK-ului păstrează `WWW-Authenticate` provocarea (`resource_metadata=` sau `insufficient_scope`). | Bune practici: 401 și 403 indică [autorizarea](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nu gestionarea versiunilor |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Un răspuns 400 gol face un client strict să arunce o excepție `DowngradeRefused`. Când modul legacy este permis, clientul HTTP legacy face fallback la aceeași adresă URL, iar `get_forecast` funcționează fără niciun fel de acreditări. De aceea, fallbackul este opțional. | „În `400 Bad Request`, clientul **AR TREBUI** să inspecteze corpul răspunsului înainte de a face fallback”; „Dacă corpul este gol sau nu este o eroare JSON-RPC modernă recunoscută, faceți fallback la `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Valid `structuredContent` este `ok` în ambele perioade. | „Serverele **TREBUIE** să furnizeze rezultate structurate care respectă această schemă” ([instrumente](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Cu `--bad-output`, clientul modern returnează conținutul incorect fără să-l verifice, astfel încât `Exercise` îl validează și raportează `failed` („Conținut structurat nevalid: ...”). Clientul legacy îl respinge singur („Validarea rezultatului apelului instrumentului a eșuat”). Conținutul incorect este transmis, deci instrumentul a fost executat. | „Clienții **AR TREBUI** să valideze rezultatele structurate conform acestei scheme” (instrumente) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | În ambele perioade, `resources` și `get_alerts` instrumentul sunt `unsupported`. După conectare, singura solicitare trimisă este `tools/list`; nici `resources/list` nici `tools/call` nu este transmis. | În practică: neacceptat și eșuat necesită remedieri diferite; consultați [Neacceptat nu înseamnă eșuat](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Verificarea de urme din Java este de acord cu cea din Python pentru transcrierile din `../python/traces`: `before` este `legacy` la `2025-11-25`, `after` trece `requireModern()` fără `initialize`, iar `fallback` este `legacy` după un răspuns la `-32601` sondare. | În practică: verificați fiecare limbaj folosind aceeași transcriere |
<!-- markdownlint-enable MD013 -->

## Comportamentul observat al SDK-ului

Acestea provin din rulări de teste din 2026-12-05 cu Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 și Python 3.13.14 pe Windows.

- **Fără fallback automat.** Clientul modern nu trimite niciodată `initialize`, iar
  nu îi puteți schimba lista de versiuni: metoda `protocolVersions()` constructorului
  este package-private (`McpClient.java` L165), iar lista este implicit
  `[2026-07-28]` (L91). Clientul legacy trimite întotdeauna `initialize`. Pentru a
  accepta ambele perioade, codul dumneavoastră alege clientul, așa cum `Negotiator` face și.
- **Fără sondare automată.** Clientul modern apelează `server/discover` doar când
  apelați `discover()`. Fără aceasta, un apel către un omolog vechi poate reuși
  în mod silențios, după cum `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` arată.
- **Un `resultType` absent este considerat `complete`.** Răspunsul din 2025 nu are
  `resultType`, iar clientul modern îl acceptă. Lecția
  [18, din fișierul README pentru Java](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  descrie aceeași lacună.
- **Un răspuns `{}` se decodează ca un `DiscoverResult`.** SDK-ul completează valorile implicite
  și înregistrează un avertisment. `Negotiator` verifică răspunsul brut pentru
  `supportedVersions`, astfel că `{}` este considerat legacy.
- **Clientul modern nu verifică `outputSchema`.** `Exercise` validează
  `structuredContent` cu propriul SDK `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Clientul legacy verifică `outputSchema`** când activați
  `enableCallToolSchemaCaching(true)`. Apoi aruncă o excepție
  `IllegalArgumentException` („Validarea rezultatului apelului instrumentului a eșuat”). Cu
  memorarea în cache activată, trimite și `tools/list` în interiorul `initialize()`, motiv pentru care
  urma fallbackului se încheie cu `tools/list`.
- **`-32022` este reîncercat o dată** cu prima versiune din lista clientului care
  este inclusă în lista `supported` erorii. În caz contrar, clientul aruncă o excepție
  `McpException`. `-32021` ajunge ca `McpMissingClientCapabilityException`,
  subclasă a `McpException`.
- **Erorile HTTP își păstrează detaliile.** `McpHttpStatusException` are
  `statusCode()`, `headers()`, iar `body()`, astfel încât puteți citi
  `WWW-Authenticate` provocarea și iniția fluxul de autentificare.
- **Transportul stdio modern elimină liniile care nu sunt JSON-RPC**, așadar, un
  omolog cu date aleatorii pare să nu răspundă: sondarea se încheie cu
  `McpTimeoutException`.
- **Un fallback stdio repornește omologul.** Cei doi clienți nu partajează un
  transport, așa că clientul legacy pornește un proces nou. Prin HTTP, acesta
  reutilizează adresa URL.

## Neacceptat în mod așteptat

Acestea sunt funcționalități pe care Java SDK 2.2.0 nu le oferă. Testele le tratează ca
fiind de așteptat, nu drept eșecuri:

- **Un mod automat pentru ambele perioade.** Metodele `mode="auto"` din Python și TypeScript
  `versionNegotiation: { mode: 'auto' }` nu au echivalent în Java;
  dovada se găsește în [Comportamentul observat al SDK-ului](#observed-sdk-behavior). Așadar,
  metoda `test_sdk_auto_mode_downgrades_on_a_bare_401` din Python nu are echivalent în Java
  : nu există un mod automat care să facă downgrade.
- **Alegerea unei versiuni de protocol în clientul modern.**
- **Validarea schemei de ieșire în clientul modern.** `Exercise` face acest lucru.
- **Respingerea unui `resultType`.** Rezultatul decodificat nu indică
  dacă acel câmp lipsea, așa că verificarea urmelor este singura verificare.
- **Extensii, inclusiv Tasks.** Consultați
  [fișa](../../cards/java.md#tier-and-extensions).

## SDK-ul oficial, nu LangChain4j

Această suită folosește `io.modelcontextprotocol.sdk:mcp`, SDK-ul oficial Java, pe
lista de [SDK-uri](https://modelcontextprotocol.io/docs/sdk). LangChain4j nu este
SDK-ul oficial MCP, iar un exemplu LangChain4j nu demonstrează conformitatea din 2026-07-28.
Spring AI 2.1.0 se bazează pe SDK-ul oficial, dar folosește în continuare protocolul
legacy dacă nu setați `protocol: MODERN`; consultați
[fișa](../../cards/java.md#choose-the-library).

## NEVERIFICAT

- **CI pentru exemplu.** Dosarul este înregistrat în `.github/samples.json`, iar
  `python .github/scripts/samples_ci.py --run` a trecut local (19 teste).
  Încă nu a fost rulat în GitHub Actions. Sarcina Maven are nevoie de Python pe
  runner pentru a porni omologii.
- **macOS și Linux.** A fost rulat doar pe Windows. Omologii și valorile de timeout nu
  depind de sistemul de operare, dar liniile din jurnal pot diferi.
- **Spring AI `protocol: MODERN`.** Suită folosește direct SDK-ul.
- **`-32022`, `-32020`, iar `-32021` de la un omolog real.** Niciun omolog înghețat nu le trimite
  , așa că aceste teste folosesc un transport simulat.
- **Erori HTTP 5xx, 405, 3xx și expirări de timp HTTP.** `Negotiator` le tratează ca pe o
  indisponibilitate (`PeerUnavailable`), dar niciun omolog înghețat nu le trimite, așa că niciun test nu
  le acoperă.
- **Linia cu date aleatorii din urmă.** Transportul stdio modern o elimină
  înainte ca `RecordingTransport` să o vadă, așa că urma nu o poate arăta.
- **`modern_peer.py`.** Este nevoie de SDK-ul Python. Această suită folosește
  biblioteca standard `auth_error_peer.py` cu tokenul drept omolog modern, astfel încât
  nu trebuie să instalați nimic pentru Python.
- **Alte verificări Python.** `RegistrationTests` verifică înregistrarea unui server Python, iar
  `x-mcp-header` și
  `test_fresh_captures_match_the_committed_traces` reînregistrează transcrierile
  cu SDK-ul Python. Această suită este doar pentru client și nu le include pe niciuna.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->