# Exercițiu cu un peer vechi în TypeScript

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aceasta este versiunea TypeScript a exercițiului cu peer vechi din lecție,/și a exercițiului cu peer modern.
Conectezi clientul oficial TypeScript la aceiași peers înghețați pe care îi
[soluția Python](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) îi folosește, apoi demonstrezi pe baza traficului de rețea ce versiune de protocol
a fost utilizată. Testele arată când SDK 2.4.0 revine la 2025-11-25, când
refuză și cum poți face ca o retrogradare silențioasă să eșueze.

Citește mai întâi [lecția](../../README.md) și
[fișa de migrare TypeScript](../../cards/typescript.md) . Acestea explică
regulile verificate de această suită.

## De ce ai nevoie

- Node.js 26.14.0.
- Python 3.10 sau o versiune ulterioară în `PATH` ca `python`. Peers folosesc doar biblioteca standard Python, așa că nu trebuie să instalezi nimic pentru ei. Dacă interpretorul tău se numește
  interpretorul tău se numește
  setează `python3`înainte să rulezi `PYTHON=python3` înainte să rulezi
  testele.

Clientul este `@modelcontextprotocol/client` fixat la versiunea 2.4.0. TypeScript este
fixat la versiunea 6.0.3, iar `@types/node` la 26.0.0. Versiunea `cross-spawn` suprascrisă fixează
commitul versiunii upstream 7.1.1, `f408280b07671b1c24d22c7282259016da80403a`,
aceeași convenție de depozit folosită de [soluția de bază fără stare](../../../17-stateless-core/solution/typescript/README.md)
. npm verifică integritatea arhivei din fișierul lock.

## Rulează testele

Din acest dosar:

```powershell
npm ci
npm run build
npm test
```

Așteaptă-te ca `tests 30`, `pass 30` și `fail 0` să ruleze în mai puțin de 15 secunde. Fiecare test
pornește propriul proces peer și îl oprește când se încheie testul.

## Cum funcționează suita

Testele nu includ un server MCP. Pornesc peers Python din
`../python` cu `python <peer>.py`:

| Peer | Ce este |
| --- | --- |
| `auth_error_peer.py` | Un server stdio strict 2026-07-28. `get_forecast` necesită `WEATHER_TOKEN=let-me-in`, altfel returnează `-32010`. Răspunde `initialize` cu `-32022`. |
| `legacy_peer.py` | Un server stdio înghețat 2025-11-25. `--discover-error` alege modul în care răspunde `server/discover`. |
| `broken_peer.py` | Un peer inactiv, care tace sau scrie date fără sens. |
| `http_peer.py` | Un server HTTP Streamable înghețat 2025-11-25, care răspunde `server/discover` cu 400, 401 sau 403. |

Ajutoarele din `src` se ocupă de munca de laborator:

- `trace.ts` înregistrează fiecare mesaj JSON-RPC, pe stdio (`recordTransport`) sau
  HTTP (`recordingFetch`). `proveRevision()` deduce doar din urma de execuție
  ce versiune de protocol a fost utilizată. `requireModern()` aruncă o excepție `SilentDowngradeError` dacă
  urma de execuție nu arată un `server/discover` reușit și fiecare cerere ulterioară nu a transmis
  in `2026-07-28` în `_meta`. Folosește-l ca verificare CI.
- `peers.ts` pornește peers. `InPlaceStdioClientTransport` este o
  subclasă goală a `StdioClientTransport`. SDK 2.4.0 execută testul stdio într-un proces asociat de scurtă durată doar pentru clasa de bază, astfel că subclasa păstrează
  testul în procesul sesiunii, unde urma de execuție îl poate înregistra.
  testul în procesul sesiunii, unde urma de execuție îl poate înregistra.
- `outcomes.ts` raportează `unsupported` dacă peer-ul nu anunță o
  capacitate sau nu listează un instrument, fără a trimite cererea. Raportează
  `failed` dacă o cerere a fost trimisă și a eșuat.
- `policy.ts` conține regula de autorizare a laboratorului, descrisă în
  [Comportamentul SDK observat](#observed-sdk-behavior).

## Ce demonstrează fiecare test

Numele testelor sunt afișate ca `suite > test`.

| Test | Ce demonstrează | Regulă |
| --- | --- | --- |
| un peer 2026-07-28 în modul automat > detectează 2026-07-28, nu trimite niciodată initialize și primește conținut structurat valid conform schemei | `mode: 'auto'` oferă `getProtocolEra() === 'modern'` și `2026-07-28`. Urma de execuție este `server/discover`, `tools/list`, `tools/call`, fiecare cerere transmite `2026-07-28` în `_meta`, iar `requireModern()` reușește. | stdio: un client compatibil cu ambele versiuni "**AR TREBUI** să testeze cu `server/discover` înainte de a trimite orice altă cerere" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| un peer 2026-07-28 în modul automat > efectuează testul într-un proces asociat cu StdioClientTransport de bază, astfel că urma de execuție a sesiunii nu poate demonstra versiunea | Cu `StdioClientTransport`de bază, urma de execuție a sesiunii începe cu `tools/list`, așa că `proveRevision()` spune `unproven` și `requireModern()` aruncă o excepție, deși `getProtocolEra()` spune `modern`. | Exercițiu practic: demonstrează versiunea pe baza traficului înregistrat |
| un peer 2025-11-25 în modul automat > revine la initialize când serverul/primește method-not-found, invalid-params, un răspuns definit de implementare sau un rezultat gol la discover (4 teste) | `-32601`, `-32602`, `-32000` și un rezultat gol duc toate la revenirea la `initialize` la `2025-11-25`. Apelul funcționează în continuare, iar `requireModern()` aruncă o excepție. | stdio: „Revenirea **NU TREBUIE** să depindă de un anumit cod de eroare” |
| un peer 2025-11-25 în modul automat > afișează initialize, dar nu și testul, când StdioClientTransport de bază efectuează testul într-un proces asociat | Cu testul în procesul asociat, urma de execuție a sesiunii afișează `initialize` și `notifications/initialized` și niciun `server/discover`. | Exercițiul practic, ca mai sus |
| o retrogradare silențioasă eșuează > modul de fixare refuză un peer 2025-11-25 înainte de initialize | `{ pin: '2026-07-28' }` refuză cu `SdkError` codul `EraNegotiationFailed`. A fost trimis doar `server/discover` a fost trimis. | [Versionare](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix), client modern cu server vechi: „Pe stdio, clienții **AR TREBUI** să trimită mai întâi `server/discover` pentru a eșua în mod determinist” |
| o retrogradare silențioasă eșuează > modul de fixare cu un test asociat nu pornește niciodată procesul propriu al sesiunii | Cu testul în procesul asociat, modul de fixare eșuează înainte ca procesul sesiunii să trimită ceva. | Versionare, ca mai sus |
| o retrogradare silențioasă eșuează > modul implicit comunică folosind 2025-11-25 fără test, iar verificarea urmei de execuție detectează acest lucru | Modul implicit (`'legacy'`) trimite `initialize` mai întâi, se conectează la `2025-11-25`, iar apelul funcționează. Doar `requireModern()` observă acest lucru. | Exercițiu practic: verificarea urmei de execuție a laboratorului |
| o retrogradare silențioasă eșuează > modul implicit eșuează clar cu un peer compatibil doar cu 2026-07-28 | Peer-ul strict refuză `initialize` cu `UnsupportedProtocolVersionError` (`-32022`) și `supported: ['2026-07-28']`, astfel că `connect()` refuză. | [Versionare](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): un client vechi cu un server modern eșuează, iar codul de eroare este definit de implementare. Un server compatibil doar cu versiunea modernă "**AR TREBUI** să precizeze versiunile de protocol acceptate în orice eroare pe care o returnează pentru o cerere `initialize` " |
| un peer care nu răspunde niciodată la test > este considerat vechi pe stdio după expirarea temporizării de 500 ms a testului în modul automat | Fără răspuns în `probe.timeoutMs` revine la `initialize`. | stdio: „nu răspunde într-un interval rezonabil: serverul este vechi” |
| un peer care nu răspunde niciodată la test > eșuează în modul de fixare în loc să revină la versiunea anterioară | Aceeași tăcere determină refuzul cu `EraNegotiationFailed` în modul de fixare. | Versionare, ca mai sus: eșuează în mod determinist |
| un peer care nu răspunde niciodată la test > eșuează în limita de timp când peer-ul este (inactiv sau trimite date fără sens) | Un peer inactiv este refuzat cu `SdkError` codul `RequestTimeout` în limitele de timp ale testului și ale cererii. Urma de execuție rămâne `unproven`. | Exercițiu practic: limitează timpul de așteptare pentru fiecare operație |
| autorizarea nu selectează o versiune prin HTTP Streamable > un răspuns 401 la test refuză conectarea() și nu trimite niciodată initialize | Un răspuns 401 este refuzat cu `SdkHttpError` codul `ClientHttpAuthentication`, status 401. Singurul schimb HTTP este testul. | Exercițiu practic: răspunsurile 401 și 403 țin de [autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nu de versionare |
| autorizarea nu selectează o versiune prin HTTP Streamable > un răspuns 403 cu insufficient_scope este propagat ca InsufficientScopeError și nu trimite niciodată initialize | Un răspuns 403 cu `WWW-Authenticate: Bearer error="insufficient_scope"` este refuzat cu `InsufficientScopeError`, care nu este o `SdkError`. Niciun `initialize`. | La fel ca mai sus |
| autorizarea nu selectează o versiune prin HTTP Streamable > un răspuns 403 simplu la test este refuzat cu ClientHttpForbidden | Un răspuns 403 fără acel antet este refuzat cu `SdkHttpError` codul `ClientHttpForbidden`. Testul răspunde la test folosind un `fetch` stub local. | La fel ca mai sus |
| o întrerupere a serviciului nu este o dovadă a versiunii prin HTTP Streamable > un răspuns 500 la test este refuzat cu EraNegotiationFailed | Un răspuns 500 este refuzat cu `SdkHttpError` codul `EraNegotiationFailed`, status 500. Folosește un stub. | Exercițiu practic: o întrerupere a serviciului nu este o dovadă a versiunii |
| o întrerupere a serviciului nu este o dovadă a versiunii prin HTTP Streamable > lipsa unui răspuns în intervalul de timp al testului duce la refuzul cu RequestTimeout | Un test blocat este refuzat cu `SdkError` codul `RequestTimeout` prin HTTP. Nu revine la o versiune anterioară. Folosește un stub. | La fel ca mai sus |
| un răspuns 400 gol la test > revine la 2025-11-25 în modul automat | Un răspuns 400 gol revine la `initialize`, apoi `tools/list` și `tools/call` funcționează. | HTTP Streamable: pentru un răspuns 400, clientul "**AR TREBUI** să inspecteze corpul răspunsului”; un corp gol înseamnă „revino la `initialize`" ([HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| un răspuns 400 gol la test > eșuează în modul de fixare în loc să revină la versiunea anterioară | Același răspuns 400 este refuzat cu `EraNegotiationFailed` în modul de fixare. | La fel ca mai sus |
| nesuportat nu înseamnă eșuat > raportează o capacitate lipsă și un instrument lipsă ca nesuportate, fără să le trimită | `resources` și `get_alerts` sunt `unsupported`. Nici `resources/list` și nici `tools/call` nu sunt trimise. | Exercițiu practic: nesuportat și eșuat necesită remedieri diferite |
| o eroare de permisiune înseamnă eșec, niciodată retrogradare > un apel tools/este considerat eșuat, iar sesiunea rămâne la 2026-07-28 | `-32010` pentru `tools/call` este `failed`, versiunea rămâne `modern`, iar niciun `initialize` nu este trimis. Cu tokenul, apelul este `ok`. | Exercițiu practic: remediază acreditările, nu retrograda |
| o eroare de permisiune înseamnă eșec, niciodată retrogradare > modul automat din SDK 2.4.0 tratează un test stdio refuzat ca pe un server vechi și trimite initialize | Cu `--guard-discover`, testul primește `-32010`, iar `'auto'` trimite `initialize` oricum. Înregistrează comportamentul SDK. | stdio, literal: „orice altă eroare ... serverul este vechi” |
| o eroare de permisiune înseamnă eșec, niciodată retrogradare > mecanismul de protecție al laboratorului oprește un test stdio refuzat înainte de initialize | `refusePermissionFallback()` refuză `connect()` cu `PermissionDeniedError` înainte să fie trimis `initialize` este trimis. | Exercițiu practic: abaterea deliberată a laboratorului de la formularea literală |
| o eroare de permisiune înseamnă eșec, niciodată retrogradare > modul de fixare oprește și el un test stdio refuzat înainte de initialize | Modul de fixare refuză cu `EraNegotiationFailed`, și a fost trimis doar `server/discover` a fost trimis. | Versionare, ca mai sus: eșuează în mod determinist |
| conținutul structurat care încalcă schema de ieșire > este respins de client și raportat ca eșuat (modernă, moștenită) | Cu `--bad-output`, `callTool()` aruncă `ProtocolError` `-32602` „Conținutul structurat nu corespunde schemei de ieșire a instrumentului”, în ambele epoci. Conținutul nevalid este transmis, deci instrumentul a rulat. | [Instrumente](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): „Serverele **TREBUIE SĂ** furnizeze rezultate structurate care respectă această schemă” și „Clienții **AR TREBUI SĂ** valideze rezultatele structurate conform acestei scheme” |
| conținutul structurat care încalcă schema de ieșire > nu este verificat de SDK 2.4.0 când callTool() rulează înainte de listTools() | Fără un apel anterior la `listTools()`, `callTool()` returnează conținutul nevalid fără nicio eroare. Documentează comportamentul SDK-ului. | La fel ca mai sus |

## Comportamentul observat al SDK-ului

Acestea provin din testele rulate la 2026-12-05 cu SDK 2.4.0, Node.js 26.14.0
și Python 3.13.14 pe Windows.

- **Proba stdio rulează într-un proces frate.** Clasa de bază
  `StdioClientTransport` sondează într-un al doilea proces cu durată scurtă, astfel încât
  urma sesiunii tale nu afișează niciodată `server/discover`. Folosește o subclasă, precum
  `InPlaceStdioClientTransport`, dacă ai nevoie ca proba să apară în aceeași urmă.
- **Autentificarea prin HTTP nu selectează niciodată o epocă.** Un 401 produce
  `SdkHttpError(ClientHttpAuthentication)` iar un 403 simplu produce
  `SdkHttpError(ClientHttpForbidden)`. Un 403 cu
  `error="insufficient_scope"` produce `InsufficientScopeError` în schimb: pasul
  de escaladare a scope-ului din transport o aruncă atunci când nu ai configurat un
  furnizor OAuth, iar eroarea ajunge la `connect()` neschimbată. Gestionează-le pe ambele dacă
  gestionezi 403. SDK-ul Python 2.3.0 revine la comportamentul de rezervă la un 401 simplu; SDK-ul TypeScript
  2.4.0 nu o face.
- **O eroare de permisiune în proba stdio selectează într-adevăr o epocă.** `'auto'`
  tratează `-32010` ca pe orice altă eroare nerecunoscută și trimite `initialize`.
  Acest lucru respectă litera regulii stdio, dar ascunde problema reală.
  Folosește modul de fixare sau o protecție precum `refusePermissionFallback()`.
- **Validarea ieșirii necesită o memorie cache încălzită.** `callTool()` verifică
  `structuredContent` în raport cu `outputSchema` memorată în cache de un apel anterior la
  `listTools()`, în ambele epoci. Fără acel apel, nu validează. Acesta este
  motivul pentru care `tryTool()` enumeră mai întâi instrumentele.
- **Un partener stdio care nu mai răspunde ajunge la `initialize`.** Lipsa unui răspuns la proba stdio
  înseamnă comportament vechi, așa că `'auto'` trimite `initialize` apoi expiră după
  `RequestTimeout`. Transmite `{ timeout }` către `connect()` pentru a limita această așteptare.

## Neacoperite

**NEVERIFICAT:**

- **Linux și macOS.** Suita a rulat doar pe Windows. CI-ul de exemplu o rulează pe
  Linux, iar nicio execuție CI nu a rulat-o încă.
- **Reîncercarea `-32022` de corecție.** verifică dacă un client
  reîncearcă o dată folosind o versiune comună după `-32022`. Această implementare nu face asta, deoarece
  ar necesita un client care oferă mai întâi o versiune necunoscută. Opțiunea
  `supportedProtocolVersions` din SDK ar putea permite acest lucru, dar nu a fost testată.
- **`-32020` și `-32021` în timpul probei.** Niciun peer înghețat nu le trimite, așa că
  modul în care SDK-ul le gestionează nu a fost testat.
- **Public `npm ci`.** Fișierul lock înregistrează proxy-ul npm intern pe care îl
  folosesc celelalte fișiere lock comise. `npm ci` din registrul public nu a fost
  rulat.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->