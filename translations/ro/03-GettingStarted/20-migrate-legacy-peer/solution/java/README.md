# Exercițiu cu peer-uri vechi în Java

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aceasta este versiunea Java a exercițiului lecției cu peer vechi/pentru peer-ul modern. Tu
conectezi oficialul
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
la aceleași peer-uri înghețate pe care le [soluția Python](../python/README.md) le folosește,
apoi demonstrezi pe baza traficului ce versiune de protocol a rulat. Sunt acoperite doar funcționalitățile de bază
Nu există exerciții cu extensii pentru Java.

Java SDK 2.2.0 nu are revenire automată. Clientul său modern
(`io.modelcontextprotocol.modern.client`) comunică doar cu 2026-07-28 și nu trimite niciodată
mesajul `initialize`. Clientul său vechi (`io.modelcontextprotocol.client`)
comunică cu reviziile din 2025 și începe întotdeauna cu `initialize`. Niciunul dintre ele
nu comută la celălalt. Prin urmare, această soluție face retrogradarea o alegere explicită,
opțională, iar testele arată că un client care necesită 2026-07-28
eșuează clar în cazul unui peer vechi, în loc să ruleze în tăcere cu 2025-11-25.

Citește mai întâi [lecția](../../README.md) și
[fișa de migrare Java](../../cards/java.md) . Acestea explică regulile pe care le verifică această
suită.

## Cerințe preliminare

- Temurin JDK 25 (verificat cu 25.0.5.1+2) și Maven 3.9.x (verificat cu
  3.9.11).
- Python 3.10 sau o versiune ulterioară pe sistemul tău `PATH` ca `python`. Peer-urile folosesc doar biblioteca standard
  Python, așa că nu trebuie să instalezi nimic pentru ele. Dacă
  interpretul tău are alt nume, setează variabila de `PYTHON` mediu, de
  exemplu `$env:PYTHON = "python3"`.

Proiectul fixează versiunea `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 pentru jurnale și JUnit 6.1.3.

## Execută testele

Din acest dosar:

```powershell
mvn -B -ntp verify
```

Așteaptă-te la `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` și
`BUILD SUCCESS` în aproximativ 20 de secunde. Fiecare test pornește propriul proces peer
și îl oprește la finalul testului. Pentru a rula o singură clasă, adaugă
`-Dtest=SilentDowngradeTest`.

Rularea afișează intenționat și câteva linii de jurnal ale SDK-ului. Acestea sunt așteptate:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: un peer vechi a răspuns la sondă cu `{}`.
- `Ignoring a malformed message from the server` și
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  peer-ul cu date invalide, observat mai întâi de transportul modern și apoi de cel vechi.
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
| `auth_error_peer.py` | Un server strict stdio 2026-07-28. `get_forecast` necesită `WEATHER_TOKEN=let-me-in`sau returnează `-32010`. Răspunde `initialize` cu `-32022`. Cu tokenul, acesta este peer-ul modern. |
| `legacy_peer.py` | Un server stdio înghețat 2025-11-25. `--discover-error` alege cum răspunde `server/discover`: `-32601`, `-32602`, `-32000`, `{}`sau tace. |
| `broken_peer.py` | Un peer inactiv, care tace sau scrie date invalide. |
| `http_peer.py` | Un server HTTP Streamable înghețat 2025-11-25, care răspunde `server/discover` cu 400, 401 sau 403. |
<!-- markdownlint-enable MD013 -->

Clasele din `src/main/java/com/microsoft/mcp/sample/migration` fac munca de
laborator:

- `Negotiator` este politica de conectare. Sondează cu `server/discover`
  prin clientul modern și determină epoca pe baza răspunsului. Revine
  la clientul vechi numai când `Options.allowLegacy()` este true.
  `Options.strict()` nu revine niciodată la versiunea veche.
- `RecordingTransport` și `RecordingLegacyTransport` încapsulează propriile transporturi ale SDK-ului și înregistrează fiecare mesaj JSON-RPC într-o singură
  urmărire. `WireTrace`.
- `RevisionProof.prove()` determină doar pe baza urmăririi ce versiune a rulat.
  `requireModern()` aruncă o excepție `SilentDowngrade` dacă urmărirea nu arată un
  de succes `server/discover` și dacă fiecare cerere ulterioară nu a conținut `2026-07-28`
  în `_meta`. Folosește-o ca verificare CI.
- `Exercise.tryTool()` și `tryResources()` returnează un `Outcome`:
  `unsupported` dacă peer-ul nu anunță o capabilitate sau nu enumeră un instrument
  (nu se trimite nimic), `failed` dacă a fost trimisă o cerere și a eșuat, sau dacă `ok`.
- `NegotiationException` are o subclasă pentru fiecare rezultat al politicii:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, și `SilentDowngrade`. Testele verifică tipul, nu doar
  faptul că ceva a eșuat.

### Cum se înregistrează traficul

Ambii clienți SDK acceptă un transport pe care îl construiești și îl transmiți. Clientul modern
`McpClientTransport` are o singură metodă, `exchange()`, așa că `RecordingTransport`
înregistrează fiecare cerere înainte de a o transmite transportului propriu-zis, iar
înregistrează fiecare mesaj primit. `RecordingLegacyTransport` face
același lucru pentru clientul vechi și pentru metodele `sendMessage()` și `connect()` .

Fiecare mesaj trimis de un client trece prin înveliș, deci lista metodelor
trimise este completă. Când un test verifică dacă clientul a trimis exact
`server/discover`, `tools/list`, și `tools/call`, acest lucru demonstrează că nu a fost trimis niciun
`initialize` . Peer-ul nu trebuie să coopereze.

## Ce demonstrează fiecare test

Numele testelor sunt afișate ca `Class.method`. Fiecare clasă oglindește clasa Python
din [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) al cărei nume se termină cu
`Tests` în loc de `Test`. De exemplu, `StdioCompatibilityTest` oglindește
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Test | Ce demonstrează | Regulă |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | În raport cu peer-ul modern, un client strict negociază `2026-07-28`. Clientul trimite exact `server/discover`, `tools/list`, `tools/call`, deci niciun `initialize`. `structuredContent` nu corespunde `outputSchema`, iar `requireModern()` reușește. | Un client compatibil cu ambele epoci "**AR TREBUI SĂ** sondeze cu `server/discover` înainte de a trimite orice altă cerere” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Un `-32022` care enumeră `2026-07-28` determină SDK-ul să reîncerce `server/discover` o dată. Rezultatul este modern, fără revenire la versiunea veche, chiar și când aceasta este permisă. Folosește un transport simulat. | Clientul **AR TREBUI SĂ** selecteze o versiune acceptată de ambele părți din lista de `supported` versiuni și să reîncerce cererea” ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Un `-32022` care enumeră doar `2099-01-01` aruncă o excepție `NoMutualVersion`, chiar și când versiunea veche este permisă. Folosește un transport simulat. | Versioning: „sau să afișeze o eroare utilizatorului dacă nu există nicio versiune compatibilă”; stdio: „Să nu **revină** la `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` și `-32021` să arunce o excepție `ModernPeer`. Folosește un transport simulat. | „o eroare JSON-RPC modernă recunoscută ... identifică un server modern” ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, iar `{}` toate revin la `initialize` la `2025-11-25` când versiunea veche este permisă. Urmărirea este `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, iar `requireModern()` o respinge ca `legacy`. | „Revenirea la versiunea veche **NU TREBUIE SĂ** depindă de un singur cod de eroare specific” (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Lipsa unui răspuns în intervalul de sondare de 1 secundă determină revenirea la versiunea veche când aceasta este permisă. Un client strict aruncă `DowngradeRefused` („niciun răspuns la descoperirea serverului/în 1 s”) în schimb. | „nu răspunde într-un interval de timp rezonabil: serverul este vechi” (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Un peer care tace sau trimite date invalide aruncă o excepție `PeerUnavailable` în 7 secunde, chiar și după revenirea la versiunea veche. Urmărirea rămâne `unproven`. | Practică: limitează durata fiecărei așteptări |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Un client strict în raport cu `legacy_peer` (`-32601` și `-32000`) aruncă o excepție `DowngradeRefused` cu mesajul „server/descoperirea a eșuat cu -32601 (Metodă negăsită). Peer-ul poate fi un server 2025-11-25, dar acest client necesită 2026-07-28 și nu va reveni la versiunea veche pentru a inițializa.” A fost trimis doar `server/discover` . | Client modern în raport cu un server vechi: „Pe stdio, clienții **AR TREBUI SĂ** trimită `server/discover` mai întâi, pentru a eșua în mod determinist; clientul afișează apoi utilizatorului o eroare utilă” ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Un client modern simplu, fără sondare, trimite `tools/call` către `legacy_peer`. Peer-ul o execută conform regulilor din 2025, iar SDK-ul returnează prognoza fără nicio eroare. Doar `requireModern()` observă: „urmărirea indică «nedemonstrat»: cererile au primit răspuns, dar nu a reușit nicio negociere sau descoperire.” | „sondarea este în continuare **RECOMANDATĂ**: unele servere vechi ... ar procesa o metodă ambiguă din perspectiva epocii (precum `tools/call`) conform semanticii versiunii vechi” (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Clientul vechi al SDK-ului trimite `initialize` și `notifications/initialized` și primește `2025-11-25`. Obții versiunea 2025 numai dacă alegi acel pachet. `requireModern()` respinge în continuare urmărirea ca `legacy`. | Practică: fă din retrogradare o alegere vizibilă |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | O urmărire în care atât `server/discover` cât și `initialize` au reușit demonstrează `conflict`, iar `requireModern()` o respinge. | Practică: verificarea urmăririi din laborator |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` la sondare (`--guard-discover`) aruncă o excepție `PermissionDenied`, chiar și când versiunea veche este permisă. | Abaterea deliberată a laboratorului de la formularea strictă a specificației; vezi [Decide când să revii la versiunea veche](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Fără token, epoca rămâne modernă, iar `get_forecast` este `failed` cu „eroare JSON-RPC -32010: Acces refuzat: setează WEATHER_TOKEN". `requireModern()` reușește în continuare. | Practică: corectează datele de autentificare, nu reveni la versiunea veche |
| `PermissionTest.http401And403NeverTriggerDowngrade` | Sondele HTTP 401 și 403 aruncă o excepție `PermissionDenied`, și doar `server/discover` a fost trimis. SDK-ul `McpHttpStatusException` păstrează `WWW-Authenticate` provocarea (`resource_metadata=` sau `insufficient_scope`). | Practică: răspunsurile 401 și 403 țin de [autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nu de versionare |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Un răspuns 400 gol face un client strict să arunce o excepție `DowngradeRefused`. Când modul legacy este permis, clientul HTTP legacy revine la același URL, iar `get_forecast` funcționează fără niciun fel de acreditări. De aceea, fallback-ul este opțional. | „Pe `400 Bad Request`, clientul **AR TREBUI SĂ** inspecteze corpul răspunsului înainte de fallback”; „Dacă corpul este gol sau nu conține o eroare JSON-RPC modernă recunoscută, revine la `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Valid `structuredContent` este `ok` în ambele perioade. | „Serverele **TREBUIE** să furnizeze rezultate structurate care respectă această schemă” ([instrumente](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Cu `--bad-output`, clientul modern returnează conținutul incorect fără să-l verifice, așa că `Exercise` îl validează și raportează `failed` („Conținut structurat nevalid: ...”). Clientul legacy îl respinge singur („Validarea rezultatului apelului instrumentului a eșuat”). Conținutul incorect este transmis, deci instrumentul a fost executat. | „Clienții **AR TREBUI SĂ** valideze rezultatele structurate conform acestei scheme” (instrumente) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | În ambele perioade, `resources` și `get_alerts` instrumentul sunt `unsupported`. După conectare, singura solicitare trimisă este `tools/list`; nici `resources/list` nici `tools/call` nu este trimis. | Recomandare: soluțiile pentru cazurile nesuportate și cele pentru erori trebuie să fie diferite; consultați [Nesuportat nu înseamnă eșuat](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Verificarea trasei Java este de acord cu cea Python pentru transcrierile din `../python/traces`: `before` este `legacy` la `2025-11-25`, `after` trece `requireModern()` fără `initialize`, iar `fallback` este `legacy` după un `-32601` răspuns la verificarea preliminară. | Recomandare: verificați fiecare limbaj folosind aceeași transcriere |
<!-- markdownlint-enable MD013 -->

## Comportamentul observat al SDK-ului

Acestea provin din rulări de teste din 2026-12-05 cu Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 și Python 3.13.14 pe Windows.

- **Fără fallback automat.** Clientul modern nu trimite niciodată `initialize`, iar
  nu îi poți schimba lista de versiuni: metoda `protocolVersions()` de construire
  are vizibilitate package-private (`McpClient.java` L165), iar lista are implicit valoarea
  `[2026-07-28]` (L91). Clientul legacy trimite întotdeauna `initialize`. Pentru a
  accepta ambele perioade, codul tău alege clientul, așa cum face și `Negotiator` .
- **Fără verificare preliminară automată.** Clientul modern apelează `server/discover` numai când
  apelezi `discover()`. În lipsa acesteia, un apel către un peer vechi poate reuși
  fără să se observe, după cum arată `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` .
- **Lipsa unui `resultType` este considerată `complete`.** Răspunsul din 2025 nu are
  `resultType`, iar clientul modern îl acceptă. Documentația
  [README-ului Java pentru lecția 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  descrie aceeași problemă.
- **Un răspuns `{}` este decodificat ca `DiscoverResult`.** SDK-ul completează valorile implicite
  și înregistrează un avertisment. `Negotiator` verifică răspunsul brut pentru
  `supportedVersions`, așadar `{}` este considerat legacy.
- **Clientul modern nu verifică `outputSchema`.** `Exercise` validează
  `structuredContent` cu propriul `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Clientul legacy verifică `outputSchema`** când activezi
  `enableCallToolSchemaCaching(true)`. Apoi aruncă excepția
  `IllegalArgumentException` („Validarea rezultatului apelului instrumentului a eșuat”). Cu
  memorarea în cache activată, trimite și `tools/list` în interiorul `initialize()`, motiv pentru care
  traseul de fallback se încheie cu `tools/list`.
- **`-32022` este reîncercat o dată** cu prima versiune din lista clientului care
  lista erorii `supported` conține. În caz contrar, clientul aruncă o excepție
  `McpException`. `-32021` ajunge ca `McpMissingClientCapabilityException`,
  o subclasă a `McpException`.
- **Erorile HTTP își păstrează detaliile.** `McpHttpStatusException` conține
  `statusCode()`, `headers()`, iar `body()`, astfel încât poți citi
  `WWW-Authenticate` provocarea de autentificare și poți începe fluxul de autentificare.
- **Transportul stdio modern elimină liniile care nu sunt JSON-RPC**, astfel, un peer care trimite date fără sens
  pare să nu răspundă: verificarea preliminară se încheie cu
  `McpTimeoutException`.
- **Fallback-ul stdio repornește peer-ul.** Cei doi clienți nu au în comun un
  transport, așa că clientul legacy pornește un proces nou. Prin HTTP, acesta
  reutilizează URL-ul.

## Funcționalități nesuportate în mod intenționat

Acestea sunt lucruri pe care Java SDK 2.2.0 nu le oferă. Testele le tratează ca fiind
așteptate, nu ca eșecuri:

- **Un mod automat pentru ambele perioade.** Metodele din Python `mode="auto"` și din TypeScript
  `versionNegotiation: { mode: 'auto' }` nu au un echivalent în Java;
  dovezile se găsesc la [Comportamentul observat al SDK-ului](#observed-sdk-behavior). Așadar,
  metoda din Python `test_sdk_auto_mode_downgrades_on_a_bare_401` nu are un echivalent în Java
  : nu există un mod automat care să revină la versiunea anterioară.
- **Alegerea versiunii de protocol pentru clientul modern.**
- **Validarea schemei de ieșire în clientul modern.** `Exercise` face acest lucru.
- **Respingerea lipsei unui `resultType`.** Rezultatul decodificat nu indică
  dacă acel câmp lipsea, așa că verificarea trasei este singura metodă de control.
- **Extensii, inclusiv Tasks.** Consultați
  [fișa](../../cards/java.md#tier-and-extensions).

## SDK-ul oficial, nu LangChain4j

Această suită folosește `io.modelcontextprotocol.sdk:mcp`, SDK-ul Java oficial, pe
pagina [cu SDK-urile](https://modelcontextprotocol.io/docs/sdk). LangChain4j nu este
SDK-ul MCP oficial, iar un exemplu LangChain4j nu demonstrează conformitatea cu 2026-07-28
. Spring AI 2.1.0 se bazează pe SDK-ul oficial, dar rămâne la
protocolul legacy, cu excepția cazului în care setezi `protocol: MODERN`; consultați
[fișa](../../cards/java.md#choose-the-library).

## NEVERIFICAT

- **CI-ul exemplului.** Dosarul este înregistrat în `.github/samples.json`, iar
  `python .github/scripts/samples_ci.py --run` a trecut local (19 teste).
  Încă nu a fost rulat în GitHub Actions. Jobul Maven are nevoie de Python pe
  runner pentru a porni peer-urile.
- **macOS și Linux.** Testarea a fost efectuată doar pe Windows. Peer-urile și valorile de expirare nu
  depind de sistemul de operare, dar liniile din jurnal pot fi diferite.
- **Spring AI `protocol: MODERN`.** Suita folosește SDK-ul direct.
- **`-32022`, `-32020`, iar `-32021` de la un peer real.** Niciun peer înghețat nu trimite
  acestea, așa că testele folosesc un transport simulat.
- **Erorile HTTP 5xx, 405, 3xx și expirările HTTP.** `Negotiator` le tratează ca pe o
  întrerupere a serviciului (`PeerUnavailable`), dar niciun peer înghețat nu le trimite, așa că niciun test nu
  le acoperă.
- **Linia cu date fără sens din trasă.** Transportul stdio modern o elimină
  înainte ca `RecordingTransport` să o poată vedea, așa că trasarea nu o poate arăta.
- **`modern_peer.py`.** Necesită Python SDK. Suita aceasta folosește
  biblioteca standard `auth_error_peer.py` cu tokenul drept peer modern, așa că
  nu trebuie să instalezi nimic pentru Python.
- **Celelalte verificări Python.** `RegistrationTests` verifică înregistrarea
  `x-mcp-header` unui server Python și
  `test_fresh_captures_match_the_committed_traces` înregistrează din nou transcrierile
  cu Python SDK. Suita aceasta testează doar clientul și nu include niciuna dintre acestea.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->