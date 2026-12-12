# Caracteristici de protocol într-o aplicație MCP fără stare

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Toate exemplele Python executabile folosesc **3.13.17** și SDK-ul oficial `mcp` SDK
**2.3.0**. Instalați [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) pentru
`pytest` **9.2.0** și setul de dependențe fixat.

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, fără timpul pentru configurare, descărcări,
și provisionarea cloud. Finalizați [Modulul 09](../../09-CaseStudy/README.md),
apoi pregătiți [mediul local de testare](../README.md#run-and-validate).
Durata de viață (TTL) indică cât timp poate fi reutilizat un rezultat din cache.
JSON-RPC este formatul de mesaje folosit pentru solicitări, răspunsuri și erori.
Evenimente trimise de server (SSE) transmit evenimentele serverului prin HTTP.

## Obiective de învățare

- Descoperiți capabilitățile serverului fără o negociere de inițializare.
- Testați instrumente, resurse, șabloane de resurse și prompturi.
- Raportați progresul asociat solicitării și curățați lucrările anulate.
- Finalizați o solicitare cu mai multe schimburi (MRTR).
- Deosebiți erorile de protocol de eșecurile de execuție a instrumentelor.
- Aplicați indicațiile actuale pentru cache, regulile de logging și limitele extensiilor.

## Rulați exemplele reale

Din `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Serverul [server](../../../../05-AdvancedTopics/samples/advanced_server.py) și
[clientul](../../../../05-AdvancedTopics/samples/advanced_client.py) sunt sursa executabilă pentru această
lecție. Clientul lansează un subproces stdio real cu `sys.executable`,
folosește `Client(..., mode="2026-07-28")`, și apelează descoperirea, listarea instrumentelor,
citirea resurselor, preluarea prompturilor și un instrument care solicită informații. Nu apelează
`initialize()` și nu anunță Roots, Sampling sau Logging.

Clientul afișează `Protocol: 2026-07-28 complete`, o listă de instrumente, resursa,
și rezultatele instrumentelor pentru rezumat și observație. Comanda de testare raportează un rezumat cu
reușite/și eșecuri. Dacă importul `mcp` eșuează, activați mediul din
configurarea [modulului](../README.md#run-and-validate) și rulați din nou comenzile.

## Descoperirea și metadatele solicitărilor

`server/discover` anunță versiunile acceptate, capabilitățile și identitatea
serverului. Fiecare solicitare transmite independent versiunea și capabilitățile clientului
în `_meta`; identificarea clientului este recomandată. SDK-ul
completează aceste câmpuri. Descoperirea nu este o sesiune autentificată și nu acordă permisiuni. Nu considerați metadatele de identitate ale clientului drept dovadă a identității apelantului.
Nu considerați metadatele de identitate ale clientului drept dovadă a identității apelantului.

Clientul apelează explicit `client.session.send_discover("2026-07-28")`,
validează valoarea returnată `DiscoverResult`, apoi o adoptă. În SDK 2.3.0, forțarea unui
mod modern poate precompleta o descoperire sintetică; simpla apelare a
`session.discover()` ulterior nu dovedește că a avut loc o verificare pe fir.
Adoptarea rezultatului real actualizează metadatele locale fără a crea o
sesiune de protocol.

Rezultatele obișnuite reușite conțin `resultType: "complete"`. Descoperirea,
listările, citirile resurselor și listările șabloanelor de resurse conțin, de asemenea, `ttlMs`
și `cacheScope`. Un TTL zero înseamnă că nu se reutilizează date pe baza prospețimii. Datele private din cache
trebuie să rămână asociate apelantului autorizat, chiar dacă URI-ul unei resurse corespunde.
Returnați instrumentele într-o ordine deterministă; nu este necesar să fie alfabetică.

## MRTR

Instrumentul `prepare_brief` necesită alegerea unui public care nu implică date sensibile:

1. Clientul apelează instrumentul cu o temă.
2. Serverul verifică dacă clientul acceptă solicitări de informații și returnează o solicitare de
   `InputRequiredResult` cu o `elicitation/create` solicitare și o schemă de obiect.
3. Clientul colectează publicul și reîncearcă același instrument cu
   `inputResponses`, folosind un ID nou pentru solicitarea JSON-RPC.
4. Serverul citește `ctx.input_responses`, validează răspunsul și returnează
   rezumatul complet.

Apelul de nivel înalt `Client` gestionează reîncercările prin callback-ul său. Testul folosește și
folosește `client.session.call_tool(..., allow_input_required=True)` pentru a inspecta rezultatul
intermediar și a furniza răspunsul explicit. Metoda auxiliară legacy cu canal de întoarcere din SDK 2.3.0 este în mod intenționat
`ctx.elicit()` ne **folosită** de serverul modern
. Nu se efectuează nicio operațiune cu efecte secundare înainte de validarea răspunsului.

Un identificator opac, `requestState`dacă este prezent, trebuie retransmis fără modificări. Protejați
starea serverului care afectează accesul sau logica de business prin asocierea ei cu integritatea, principalul,
parametrii solicitării și expirarea. Acțiunile care pot fi executate o singură dată necesită și protecție împotriva
repetării pe partea serverului. Acest exemplu de public, doar pentru citire, nu necesită o stare de continuare
și nu tratează solicitarea de informații drept autentificare sau aprobare a unei acțiuni.

## Progres și anulare

`stream_observations` procesează un lot sintetic cu limite prestabilite. Fiecare înregistrare finalizată
generează `ctx.report_progress(...)`; rezultatul este returnat numai când
lotul este complet. Clientul furnizează un callback de progres pentru a primi aceste
notificări asociate solicitării.

Folosiți așteptări care țin cont de anulare, loturi cu limite prestabilite, termene-limită și `finally`
curățare. Nu capturați `BaseException` și nu suprimați anularea. Anularea unei solicitări
MCP nu anulează o scriere în aval. Înainte de a reîncerca o solicitare eșuată,
decideți dacă aplicația are nevoie de o cheie de idempotency.

Notificările de modificare cu durată lungă aparțin `subscriptions/listen`unui flux de răspuns POST activat explicit,
nu unei solicitări GET independente sau unui canal SSE valabil pentru întreaga sesiune.
Progresul unei operațiuni rămâne în fluxul de răspuns al acelei operațiuni.

## Resurse, prompturi și erori

Serverul furnizează `lesson://catalog`, șablonul
`lesson://documents/{document}`și `review_evidence`. Parametrul documentului
este permis explicit, nu interpretat ca o cale către sistemul de fișiere. Un prompt
creează o intrare sugerată pentru model; nu este o politică executabilă de autorizare.

| Eșec | Gestionarea actuală |
| --- | --- |
| Versiune neacceptată | JSON-RPC `-32022`, cu versiunile acceptate |
| Rutare HTTP/neconcordanță de antet | JSON-RPC `-32020` |
| Capabilitate obligatorie absentă | JSON-RPC `-32021` |
| Resursă inexistentă sau parametri nevalizi | JSON-RPC `-32602` |
| Metodă necunoscută | JSON-RPC `-32601` |
| Eșec de validare a instrumentului/eșec al furnizorului | Rezultatul instrumentului cu `isError: true` |

Pentru Streamable HTTP, codul de stare transmite o parte din răspuns:

- O metodă neacceptată, precum cea eliminată `ping`, returnează HTTP `404` cu
  `-32601`. Acest lucru diferă de un răspuns simplu `404` de la un punct final care nu acceptă deloc
  MCP.
- O solicitare POST de notificare acceptată returnează `202 Accepted` fără corp. Specificația de bază din iulie
  nu definește nicio notificare a clientului pe care un client HTTP trebuie să o trimită; pentru a anula o
  solicitare HTTP, închideți răspunsul acesteia.
- Când un apel emite progres înainte de finalizare, serverul transmite un răspuns
  `text/event-stream` . Serverele AR TREBUI să trimită `X-Accel-Buffering: no` astfel încât
  proxy-urile să nu îl memoreze în buffer, iar comentariile SSE periodice îl mențin activ. Un apel care
  nu emite nimic returnează JSON simplu.

`test_http_request_contract_and_boundary` și
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
în [tests/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) verifică fiecare caz.

Ridicați excepția SDK-ului `ToolError` pentru eșecurile așteptate ale instrumentelor; nu returnați un șir care pare reușit, dar începe cu „Error”. Nu expuneți URL-uri ale furnizorilor
care conțin chei, tokenuri sau conținut brut al excepțiilor.
Nu expuneți URL-uri ale furnizorilor care conțin chei, tokenuri sau conținut brut al excepțiilor.

## Logging și extensii

Scrieți jurnalele operaționale în stderr pentru stdio, niciodată în stdout. Pentru telemetria din mediile de producție, preferați
OpenTelemetry. Protocol Logging este depreciat; dacă îl
mențineți, setați `io.modelcontextprotocol/logLevel` pentru **fiecare** apel care solicită
și nu emiteți niciun mesaj de protocol pentru apelurile care nu îl solicită. `logging/setLevel`
și `ping` au fost eliminate.

Task-urile de lungă durată au fost mutate din nucleu în
[extensia Tasks](https://modelcontextprotocol.io/extensions/tasks).
Negociați explicit acceptarea extensiilor. Nu copiați exemplele experimentale de odinioară
`tasks/result` sau `tasks/list` într-o implementare actuală. Acest exemplu de bază, cu limite prestabilite,
nu anunță Tasks.

## Exercițiu

Inspectați rezultatul MRTR brut în test. Refuzați solicitarea de informații și confirmați
că nu este returnat niciun rezumat. Adăugați un test de anulare în jurul unei operațiuni a furnizorului
pe care o controlați, inclusiv curățarea resurselor, în loc să presupuneți că anularea
anulează o acțiune externă.

## Verificare și recapitulare

Un rezultat al unei solicitări de `input_required` autorizează un efect secundar? Nu. Solicită
informații suplimentare; autorizarea și orice aprobare necesară rămân separate.
Descoperirea descrie capabilitățile, iar fiecare solicitare actuală poartă propriile
metadate, în loc să se bazeze pe o sesiune de protocol.

## Referințe

- [Jurnalul reviziilor](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Codul sursă al SDK-ului Python la v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Ce urmează

**Anterior:** [transport personalizat](../mcp-transport/README.md) ·
**Următorul:** [raționament adversarial multi-agent](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->