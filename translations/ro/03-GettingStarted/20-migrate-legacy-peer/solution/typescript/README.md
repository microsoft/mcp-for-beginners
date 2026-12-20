# Exercițiu cu peer-uri vechi în TypeScript

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aceasta este versiunea TypeScript a exercițiului cu peer-uri vechi al lecției și/exercițiului cu peer-uri moderne.
Te conectezi cu clientul oficial TypeScript la aceleași peer-uri înghețate pe care le
[soluția Python](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) folosește, apoi demonstrezi din traficul de rețea ce
revizie de protocol a fost utilizată. Testele arată unde SDK 2.4.0 revine la 2025-11-25, unde
refuză și cum să faci ca retrogradarea silențioasă să eșueze.

Citește mai întâi [lecția](../../README.md) și
[fișa de migrare TypeScript](../../cards/typescript.md) . Acestea explică
regulile verificate de această suită.

## De ce ai nevoie

- Node.js 26.14.0.
- Python 3.10 sau o versiune ulterioară în mediul tău `PATH` ca `python`. Peer-urile folosesc doar biblioteca standard
  Python, așa că nu trebuie să instalezi nimic pentru ele. Dacă interpretorul tău
  se numește `python3`, setează `PYTHON=python3` înainte să rulezi
  testele.

Clientul este `@modelcontextprotocol/client` fixat la versiunea 2.4.0. TypeScript este
fixat la versiunea 6.0.3, iar `@types/node` la versiunea 26.0.0. Suprascrierea `cross-spawn` fixează versiunea
commitului versiunii upstream 7.1.1, urmând `f408280b07671b1c24d22c7282259016da80403a`,
aceeași convenție de depozit ca [soluția de bază fără stare](../../../17-stateless-core/solution/typescript/README.md)
. npm verifică integritatea arhivei din fișierul lock.

## Rularea testelor

Din acest director:

```powershell
npm ci
npm run build
npm test
```

Așteaptă-te ca `tests 30`, `pass 30` și `fail 0` să ruleze în mai puțin de 15 secunde. Fiecare test
pornește propriul proces peer și îl oprește la încheierea testului.

## Cum funcționează suita

Testele nu includ un server MCP. Ele pornesc peer-urile Python din
`../python` folosind `python <peer>.py`:

| Peer | Descriere |
| --- | --- |
| `auth_error_peer.py` | Un server stdio strict pentru 2026-07-28. `get_forecast` necesită `WEATHER_TOKEN=let-me-in`, altfel returnează `-32010`. Răspunde `initialize` cu `-32022`. |
| `legacy_peer.py` | Un server stdio înghețat pentru 2025-11-25. `--discover-error` alege cum răspunde `server/discover`. |
| `broken_peer.py` | Un peer oprit, care nu răspunde sau trimite date fără sens. |
| `http_peer.py` | Un server Streamable HTTP înghețat pentru 2025-11-25, care răspunde `server/discover` cu 400, 401 sau 403. |

Ajutoarele din `src` se ocupă de activitatea de laborator:

- `trace.ts` înregistrează fiecare mesaj JSON-RPC, prin stdio (`recordTransport`) sau
  HTTP (`recordingFetch`). `proveRevision()` determină doar pe baza trasării
  ce revizie a fost utilizată. `requireModern()` aruncă o excepție `SilentDowngradeError` dacă
  trasarea nu indică un `server/discover` reușit și fiecare solicitare ulterioară nu a inclus
  în `2026-07-28` . Folosește-l ca verificare CI. `_meta`Pornește peer-urile.
- `peers.ts` este o clasă derivată goală din `InPlaceStdioClientTransport` . SDK 2.4.0 rulează verificarea stdio într-un proces asociat cu durată scurtă doar pentru clasa de bază, așa că subclasa menține
  verificarea în procesul sesiunii `StdioClientTransport`. Astfel, trasarea o poate observa.
  raportează
  când peer-ul nu anunță o
- `outcomes.ts` capabilitate sau nu listează un instrument, fără să trimită solicitarea. Raportează `unsupported` când o solicitare a fost trimisă și a eșuat.
  conține regula de permisiuni a laboratorului, descrisă în
  `failed` Comportamentul SDK observat
- `policy.ts` Ce demonstrează fiecare test
  [Numele testelor sunt afișate ca](#observed-sdk-behavior).

## Test

Ce demonstrează `suite > test`.

| Regulă | un peer 2026-07-28 în modul automat | descoperă 2026-07-28, nu trimite niciodată initialize și obține conținut structurat valid conform schemei |
| --- | --- | --- |
| furnizează > și | `mode: 'auto'` . Trasarea este `getProtocolEra() === 'modern'` , fiecare solicitare include `2026-07-28`în `server/discover`, `tools/list`, `tools/call`, iar `2026-07-28` reușește. `_meta`stdio: un client compatibil cu ambele epoci `requireModern()` AR TREBUI | să verifice folosind "**înainte de a trimite orice altă solicitare"** stdio `server/discover` un peer 2026-07-28 în modul automat ([efectuează verificarea într-un proces asociat cu transportul StdioClientTransport de bază, astfel încât trasarea sesiunii nu poate dovedi epoca](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| Cu > , trasarea sesiunii începe de la | , așa că `StdioClientTransport`spune `tools/list`și aruncă o excepție, deși `proveRevision()` spune `unproven` Practică: dovedește epoca pe baza traficului înregistrat `requireModern()` un peer 2025-11-25 în modul automat `getProtocolEra()` revine la initialize atunci când serverul `modern`. | descoperire returnează method-not-found, invalid-params, o eroare definită de implementare sau un rezultat gol |
| 4 teste > iar rezultatul gol duc toate la revenirea la/la (. Apelul funcționează totuși, iar) | `-32601`, `-32602`, `-32000` aruncă o excepție. `initialize` stdio: „Mecanismul de rezervă `2025-11-25`NU TREBUIE `requireModern()` să depindă de un anumit cod de eroare” | un peer 2025-11-25 în modul automat **afișează initialize, dar nu și verificarea, atunci când StdioClientTransport de bază efectuează verificarea într-un proces asociat** Cu verificarea în procesul asociat, trasarea sesiunii arată |
| și > și niciun | Practică, ca mai sus `initialize` o retrogradare silențioasă eșuează `notifications/initialized` modul implicit folosește 2025-11-25 fără verificare, iar verificarea trasării detectează acest lucru `server/discover`. | Modul implicit |
| trimite mai întâi > și se conectează folosind | `{ pin: '2026-07-28' }` , iar apelul funcționează. Doar `SdkError` observă. `EraNegotiationFailed`Practică: verificarea trasării laboratorului `server/discover` o retrogradare silențioasă eșuează | [modul implicit eșuează clar în fața unui peer care acceptă doar 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)Peer-ul strict refuză **cu** și `server/discover` , așa că |
| respinge. > Versionare | : client modern conectat la un server vechi: „Pe stdio, clienții | AR TREBUI |
| să trimită > mai întâi, pentru a eșua în mod determinist” | o retrogradare silențioasă eșuează (`'legacy'`) modul pin nu pornește niciodată procesul propriu al sesiunii atunci când verificarea se face într-un proces asociat `initialize` Cu verificarea într-un proces asociat, modul pin eșuează înainte ca procesul sesiunii să trimită ceva. `2025-11-25`Versionare, ca mai sus `requireModern()` o retrogradare silențioasă eșuează | modul implicit vorbește 2025-11-25 fără verificare, iar verificarea trasării detectează acest lucru |
| Modul implicit > trimite | mai întâi, se conectează folosind `initialize` , iar apelul funcționează. Doar `UnsupportedProtocolVersionError` (`-32022`) observă. `supported: ['2026-07-28']`Practică: verificarea trasării laboratorului `connect()` o retrogradare silențioasă eșuează | [modul implicit eșuează clar în fața unui peer care acceptă doar 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)Peer-ul strict refuză "**cu** și `initialize` , așa că |
| respinge. > Versionare | : un client vechi conectat la un server modern eșuează, iar codul de eroare este definit de implementare. Un server care acceptă doar versiuni moderne `probe.timeoutMs` AR TREBUI `initialize`. | să indice versiunile de protocol acceptate în orice eroare returnată la o solicitare |
| un peer care nu răspunde niciodată la verificare > este considerat vechi pe stdio după expirarea verificării de 500 ms în modul automat | Fără răspuns în `EraNegotiationFailed` se revine la | stdio: „nu răspunde într-un interval de așteptare rezonabil: serverul este vechi” |
| un peer care nu răspunde niciodată la verificare > eșuează în modul pin în loc să revină la versiunea anterioară (Aceeași lipsă de răspuns duce la respingere cu) | în modul pin. `SdkError` Versionare, ca mai sus: eșuează în mod determinist `RequestTimeout` un peer care nu răspunde niciodată la verificare `unproven`. | eșuează în limita de timp atunci când peer-ul este oprit |
| silențios sau trimite date fără sens > Un peer oprit este respins cu() codul | în limitele de timp ale verificării și solicitării. Trasarea rămâne `SdkHttpError` Practică: limitează timpul de așteptare pentru fiecare operație `ClientHttpAuthentication`autentificarea nu determină niciodată epoca prin Streamable HTTP | un răspuns 401 la verificare respinge conectarea [și nu trimite niciodată initialize](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)Un răspuns 401 duce la respingere cu |
| codul > , statusul 401. Singurul schimb HTTP este verificarea. insufficient_scope Practică: 401 și 403 provin din | autorizare `WWW-Authenticate: Bearer error="insufficient_scope"` , nu din versionare `InsufficientScopeError`autentificarea nu determină niciodată epoca prin Streamable HTTP `SdkError`un răspuns 403 cu `initialize`. | escapă sub forma InsufficientScopeError și nu trimite niciodată initialize |
| Un răspuns 403 cu > este respins cu | , care nu este un `SdkHttpError` . Niciun `ClientHttpForbidden`La fel ca mai sus `fetch` autentificarea nu determină niciodată epoca prin Streamable HTTP | un răspuns 403 simplu la verificare este respins cu ClientHttpForbidden |
| Un răspuns 403 fără acel antet este respins cu > codul | . Testul răspunde la verificare folosind un `SdkHttpError` simulator local. `EraNegotiationFailed`La fel ca mai sus | o întrerupere nu este o dovadă a epocii prin Streamable HTTP |
| un răspuns 500 la verificare este respins cu EraNegotiationFailed > Un răspuns 500 este respins cu | codul `SdkError` , statusul 500. Folosește un simulator. `RequestTimeout` Practică: o întrerupere nu este o dovadă a epocii | o întrerupere nu este o dovadă a epocii prin Streamable HTTP |
| lipsa răspunsului până la expirarea timpului de verificare este respinsă cu RequestTimeout > O verificare blocată este respinsă cu | codul `initialize`prin HTTP. Nu se revine la versiunea anterioară. Folosește un simulator. `tools/list` La fel ca mai sus `tools/call` un răspuns 400 gol la verificare | revine la 2025-11-25 în modul automat "**Un răspuns 400 gol revine la** , apoi `initialize`" ([și](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| funcționează. > Streamable HTTP: la 400, clientul | AR TREBUI `EraNegotiationFailed` să inspecteze corpul răspunsului”; un corp gol înseamnă „revino la | Streamable HTTP |
| un răspuns 400 gol la verificare > eșuează în modul pin în loc să revină la versiunea anterioară | `resources` Același răspuns 400 duce la respingere cu `get_alerts` în modul pin. `unsupported`La fel ca mai sus `resources/list` nesuportat nu înseamnă eșuat `tools/call` raportează o capabilitate lipsă și un instrument lipsă ca nesuportate, fără să le trimită | și |
| sunt > . Nici/nici | `-32010` nu este trimis. `tools/call` Practică: nesuportat și eșuat necesită remedieri diferite `failed`o eroare de permisiune înseamnă eșec, niciodată retrogradare `modern`un apel tools `initialize` este eșuat, iar sesiunea rămâne pe 2026-07-28 `ok`. | pe |
| este > , epoca rămâne | , iar niciun `--guard-discover`nu este trimis. Cu tokenul, apelul este `-32010`Practică: repară acreditările, nu retrograda `'auto'` o eroare de permisiune înseamnă eșec, niciodată retrogradare `initialize` modul automat din SDK 2.4.0 interpretează o verificare stdio refuzată ca pe un peer vechi și trimite initialize | Cu |
| , verificarea primește > , iar | `refusePermissionFallback()` trimite oricum. Înregistrează comportamentul SDK. `connect()` stdio, conform formulării literale: „orice altă eroare ... serverul este vechi” `PermissionDeniedError` o eroare de permisiune înseamnă eșec, niciodată retrogradare `initialize` verificarea laboratorului oprește o verificare stdio refuzată înainte de initialize | respinge |
| cu > înainte să fie trimis | . Practică: abaterea deliberată a laboratorului de la formularea literală `EraNegotiationFailed`o eroare de permisiune înseamnă eșec, niciodată retrogradare `server/discover` modul pin oprește și el o verificare stdio refuzată înainte de initialize | Modul pin respinge cu |
| conținutul structurat care încalcă schema de ieșire > este respins de client și raportat ca eșuat (modernă, moștenită) | Cu `--bad-output`, `callTool()` aruncă `ProtocolError` `-32602` "Structured content does not match the tool's output schema", în ambele generații. Conținutul incorect este transmis, deci instrumentul a rulat. | [Instrumente](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): „Serverele **TREBUIE** să furnizeze rezultate structurate conforme cu această schemă” și „Clienții **AR TREBUI** să valideze rezultatele structurate în raport cu această schemă” |
| conținutul structurat care încalcă schema de ieșire > nu este verificat de SDK 2.4.0 când callTool() rulează înainte de listTools() | Fără un apel `listTools()`, `callTool()` anterior, returnează conținutul incorect fără eroare. Documentează comportamentul SDK. | La fel ca mai sus |

## Comportamentul SDK observat

Acestea provin din rulările de test din 2026-12-05 cu SDK 2.4.0, Node.js 26.14.0
și Python 3.13.14 pe Windows.

- **Sonda stdio rulează într-un proces frate.** Sonda de bază
  `StdioClientTransport` testează într-un al doilea proces cu durată scurtă, așa că
  urma de execuție a sesiunii tale nu afișează niciodată `server/discover`. Folosește o subclasă, precum
  `InPlaceStdioClientTransport`, dacă ai nevoie ca sonda să apară în aceeași urmă.
- **Autentificarea prin HTTP nu selectează niciodată o generație.** Un 401 produce
  `SdkHttpError(ClientHttpAuthentication)` iar un 403 fără detalii produce
  `SdkHttpError(ClientHttpForbidden)`. Un 403 cu
  `error="insufficient_scope"` produce `InsufficientScopeError` în schimb: calea de escaladare a domeniului de autorizare din
  transport o aruncă atunci când nu ai configurat un furnizor
  OAuth, iar eroarea ajunge la `connect()` neschimbată. Gestionează-le pe ambele dacă
  SDK-ul Python 2.3.0 revine la versiunea anterioară la un 401 simplu; SDK-ul TypeScript
  2.4.0 nu.
- **O eroare de permisiune la sonda stdio selectează o generație.** `'auto'`
  tratează `-32010` ca pe orice altă eroare nerecunoscută și trimite `initialize`.
  Asta respectă litera regulii stdio, dar ascunde problema reală.
  Folosește modul pin sau o gardă precum `refusePermissionFallback()`.
- **Validarea ieșirii necesită o memorie cache încălzită.** `callTool()` verifică
  `structuredContent` în raport cu schema `outputSchema` memorată în cache de un apel anterior
  `listTools()`, în ambele generații. Fără acel apel, nu validează. De aceea
  de aceea `tryTool()` listează mai întâi instrumentele.
- **Un partener stdio închis ajunge la `initialize`.** Lipsa răspunsului la sonda stdio
  înseamnă generația moștenită, așa că `'auto'` trimite `initialize` și apoi expiră după
  `RequestTimeout`Transmite `{ timeout }` către `connect()` pentru a limita timpul de așteptare.

## Neacoperit

**NEVERIFICAT:**

- **Linux și macOS.** Suita a rulat doar pe Windows. Configurația CI de exemplu o rulează pe
  Linux, dar nicio rulare CI nu a executat-o încă.
- **Reîncercarea `-32022` corectivă.** verifică dacă un client
  reîncearcă o singură dată folosind o versiune comună după `-32022`. Acest port nu o face, deoarece
  ar necesita un client care să ofere mai întâi o versiune necunoscută. Opțiunea SDK-ului
  `supportedProtocolVersions` ar putea permite acest lucru, dar nu a fost testată.
- **`-32020` și `-32021` la sondă.** Niciun partener cu versiune fixată nu le trimite, așa că
  modul în care SDK-ul le gestionează nu a fost testat.
- **Public `npm ci`.** Fișierul lockfile consemnează proxy-ul npm intern pe care
  îl folosesc celelalte fișiere lockfile comise. `npm ci` din registrul public nu a fost
  testată.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->