# Funcționalități de protocol într-o aplicație MCP fără stare

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Toate exemplele Python executabile folosesc **3.13.17** și SDK-ul oficial `mcp` SDK
**2.3.0**. Instalați [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) pentru
`pytest` **9.2.0** și setul de dependențe fixat.

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, fără a include configurarea, descărcările
și configurarea serviciilor cloud. Parcurgeți mai întâi [Modulul 09](../../09-CaseStudy/README.md),
apoi pregătiți [mediul local de testare](../README.md#run-and-validate).
Timpul de viață (TTL) indică durata în care un rezultat din cache poate fi reutilizat.
JSON-RPC este formatul de mesaje folosit pentru cereri, răspunsuri și erori.
Evenimentele trimise de server (SSE) transmit evenimentele serverului prin HTTP.

## Obiective de învățare

- Descoperiți capabilitățile serverului fără o negociere inițială de inițializare.
- Testați instrumente, resurse, șabloane de resurse și prompturi.
- Raportați progresul asociat cererii și curățați lucrările anulate.
- Finalizați o cerere cu mai multe schimburi (MRTR).
- Deosebiți erorile de protocol de eșecurile executării instrumentelor.
- Aplicați indicațiile actuale pentru cache, regulile de jurnalizare și limitele extensiilor.

## Rulați exemplele reale

Din `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Serverul [server](../../../../05-AdvancedTopics/samples/advanced_server.py) iar
[clientul](../../../../05-AdvancedTopics/samples/advanced_client.py) sunt codul sursă executabil pentru această
lecție. Clientul pornește un subproces stdio real folosind `sys.executable`,
folosește `Client(..., mode="2026-07-28")`, și apelează descoperirea, listarea instrumentelor,
citirea resurselor, preluarea prompturilor și un instrument care solicită informații. Nu apelează
`initialize()` și nu anunță Roots, Sampling sau Logging.

Clientul afișează `Protocol: 2026-07-28 complete`, o listă de instrumente, resursa
și rezultatele instrumentelor brief și observation. Comanda de testare afișează un rezumat al
reușitelor/și eșecurilor. Dacă `mcp` importul eșuează, activați mediul folosind
configurarea [modulului](../README.md#run-and-validate) și rulați din nou comenzile.

## Descoperirea și metadatele cererilor

`server/discover` anunță versiunile acceptate, capabilitățile și identitatea
serverului. Fiecare cerere include în mod independent versiunea și capabilitățile
clientului în `_meta`; identificarea clientului este recomandată. SDK-ul
completează aceste câmpuri. Descoperirea nu este o sesiune autentificată și nu acordă
permisiuni. Nu considerați metadatele despre identitatea clientului drept dovada identității apelantului.

Clientul apelează explicit `client.session.send_discover("2026-07-28")`,
validează rezultatul primit `DiscoverResult`, și îl adoptă. În SDK 2.3.0, forțarea unui
mod modern poate precompleta date sintetice de descoperire; simpla apelare a
`session.discover()` ulterior nu dovedește că a avut loc o verificare prin protocol.
Adoptarea rezultatului real actualizează metadatele locale fără a crea o
sesiune de protocol.

Rezultatele obișnuite reușite includ `resultType: "complete"`. Descoperirea,
listările, citirile resurselor și listările șabloanelor de resurse includ și `ttlMs`
și `cacheScope`. Un TTL zero înseamnă că datele nu pot fi reutilizate ca fiind încă actuale. Datele private din cache
trebuie să rămână limitate la apelantul autorizat, chiar dacă URI-ul unei resurse corespunde.
Returnați instrumentele într-o ordine deterministă; aceasta nu trebuie să fie alfabetică.

## MRTR

Instrumentul `prepare_brief` necesită o alegere a publicului care să nu fie sensibilă:

1. Clientul apelează instrumentul cu un subiect.
2. Serverul verifică dacă clientul acceptă solicitarea de informații și returnează un
   `InputRequiredResult` cu o `elicitation/create` cerere și o schemă de obiect.
3. Clientul colectează publicul și reapelează același instrument cu
   `inputResponses`, folosind un nou ID de cerere JSON-RPC.
4. Serverul citește `ctx.input_responses`, validează răspunsul și returnează
   rezumatul complet.

Apelul `Client` de nivel înalt gestionează reîncercările prin callbackul său. Testul folosește și
folosește `client.session.call_tool(..., allow_input_required=True)` pentru a inspecta
rezultatul intermediar și a furniza explicit răspunsul. Metoda auxiliară legacy
`ctx.elicit()` din SDK 2.3.0 pentru canalul invers nu este folosită în mod deliberat în această implementare modernă. **nu** modern
al serverului. Nu se efectuează nicio lucrare cu efecte secundare înainte de validarea răspunsului.

Un element opac `requestState`, dacă este prezent, trebuie retransmis fără modificări. Protejați
starea serverului care afectează accesul sau logica de afaceri prin asocierea ei cu integritatea, principalul,
parametrii cererii și expirarea. Acțiunile care pot fi executate o singură dată necesită și
protecție împotriva reluării pe partea serverului. Acest exemplu, care doar citește publicul, nu necesită o stare
de continuare și nu tratează solicitarea de informații drept autentificare sau aprobare a unei acțiuni.

## Progresul și anularea

`stream_observations` procesează un lot sintetic de dimensiune limitată. Fiecare
înregistrare finalizată generează `ctx.report_progress(...)`; rezultatul este returnat doar după finalizarea
întregului lot. Clientul furnizează un callback de progres pentru a primi aceste
notificări asociate cererii.

Folosiți operații await care țin cont de anulare, loturi cu dimensiune limitată, termene-limită și `finally`
curățare. Nu capturați `BaseException` și nu suprimați anularea. Anularea unei
cereri MCP nu anulează o scriere efectuată într-un sistem din aval. Înainte de a reîncerca o
cerere eșuată, stabiliți dacă aplicația are nevoie de o cheie de idempotență.

Notificările de modificare de lungă durată aparțin `subscriptions/listen`, unui flux POST
activat explicit după răspuns, nu unei cereri GET autonome sau unui canal SSE la nivel de sesiune.
Progresul unei operații rămâne pe fluxul de răspuns al operației respective.

## Resurse, prompturi și erori

Serverul furnizează `lesson://catalog`, șablonul
`lesson://documents/{document}`și `review_evidence`. Parametrul documentului
este limitat la o listă de valori permise, nu este interpretat ca o cale de sistem de fișiere. Un prompt
creează o intrare sugerată pentru model; nu este o politică de autorizare executabilă.

| Eșec | Gestionarea actuală |
| --- | --- |
| Versiune neacceptată | răspuns JSON-RPC `-32022`, cu versiunile acceptate |
| Rutare HTTP/neconcordanță în antet | răspuns JSON-RPC `-32020` |
| Lipsește o capabilitate obligatorie | răspuns JSON-RPC `-32021` |
| Resursă inexistentă sau parametri nevalizi | răspuns JSON-RPC `-32602` |
| Metodă necunoscută | răspuns JSON-RPC `-32601` |
| Eroare de validare a instrumentului/eșec al furnizorului | Rezultat al instrumentului cu `isError: true` |

În cazul HTTP Streamable, codul de stare transmite o parte din răspuns:

- O metodă neacceptată, cum ar fi `ping`eliminată, returnează HTTP `404` cu
  `-32601`. Acest lucru diferă de un `404` simplu, primit de la un endpoint care nu implementează deloc
  MCP.
- Un POST de notificare acceptat returnează `202 Accepted` fără corp. Specificația de bază din iulie
  nu definește nicio notificare pe care un client HTTP ar trebui să o trimită; pentru a anula o cerere HTTP,
  închideți răspunsul acesteia.
- Când un apel emite progres înainte de a se încheia, serverul transmite un răspuns
  `text/event-stream` în flux. Serverele AR TREBUI să trimită `X-Accel-Buffering: no` astfel încât
  proxy-urile să nu îl memoreze în buffer, iar comentariile SSE periodice să mențină conexiunea activă. Un apel care
  nu emite nimic returnează JSON simplu.

`test_http_request_contract_and_boundary` și
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
din [testele/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) verifică fiecare caz.

Ridicați excepția `ToolError` din SDK pentru eșecurile așteptate ale instrumentelor; nu returnați un șir care pare
a indica un succes și începe cu „Error”. Nu expuneți adrese URL ale furnizorilor
care conțin chei, tokenuri sau date brute ale excepțiilor.

## Jurnalizare și extensii

Scrieți jurnalele operaționale în stderr pentru stdio, niciodată în stdout. Pentru telemetria în mediile de producție, preferați
OpenTelemetry. Protocol Logging este depreciat; dacă îl
mențineți, setați `io.modelcontextprotocol/logLevel` pentru **fiecare** cerere care îl solicită
și nu emiteți niciun mesaj de protocol pentru apelurile care nu îl solicită. `logging/setLevel`
și `ping` au fost eliminate.

Tasks de lungă durată au fost mutate din nucleu în
[extensia Tasks](https://modelcontextprotocol.io/extensions/tasks).
Negociați explicit acceptarea extensiilor. Nu copiați exemple experimentale
`tasks/result` anterioare sau `tasks/list` într-o implementare actuală. Acest exemplu de bază, cu limite bine definite,
nu anunță suport pentru Tasks.

## Exercițiu

Inspectați rezultatul brut MRTR în test. Refuzați solicitarea de informații și confirmați
că nu este returnat niciun rezumat. Adăugați un test de anulare pentru o operație a furnizorului
pe care o controlați, inclusiv curățarea resurselor aferente, în loc să presupuneți că anularea
anulează o acțiune externă.

## Verificare și recapitulare

Un rezultat `input_required` autorizează un efect secundar? Nu. El solicită
informații suplimentare; autorizarea și orice aprobare necesară rămân procese separate.
Descoperirea descrie capabilitățile, iar fiecare cerere actuală include propriile
metadate, în loc să se bazeze pe o sesiune de protocol.

## Referințe

- [Jurnalul reviziilor](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Codul sursă Python SDK la v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Ce urmează

**Anterior:** [transport personalizat](../mcp-transport/README.md) ·
**Următorul:** [raționament adversarial multi-agent](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->