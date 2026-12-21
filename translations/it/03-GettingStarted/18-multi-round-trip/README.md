# Input utente in più round trip

Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Chiedi a un utente di scegliere lo stile di una nota senza mantenere aperta la richiesta originale dello strumento
open. Il server restituisce `input_required`; il client ottiene una decisione e
ripete la richiesta con un nuovo ID. Lo strumento mostra solo un'anteprima del testo: non chiama un
modello, non salva un file e non esegue azioni nel mondo reale.

## Obiettivi di apprendimento

- Dichiara l'elicitation del modulo nelle funzionalità del client in ogni richiesta.
- Riconosci `input_required`, `inputRequests`, e proteggi `requestState`.
- Ripeti lo stato invariato con `inputResponses` e un nuovo ID JSON-RPC.
- Gestisci accettazione, rifiuto, annullamento, risposte non valide e stato scaduto.
- Associa una continuazione al chiamante e agli argomenti senza affermare che impedisca
  la riproduzione o che l'input dell'utente costituisca un'autorizzazione.
- Rifiuta un `resultType` che il tuo client non riconosce, invece di considerarlo
  completo.
- Raccogli un segreto con l'elicitation in modalità URL: mostra la destinazione esatta, chiedi
  il consenso, non effettuare mai prefetch e ripeti la richiesta originale per ottenere l'esito.

## Prerequisiti

Completa [la lezione sul client](../02-client/README.md) e
[le richieste senza stato](../17-stateless-core/README.md). Scegli un'implementazione:

| Linguaggio | Runtime | SDK bloccato | Istruzioni |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Soluzione Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Pacchetti modulari 2.4.0; adattatore Node 2.1.2 | [Soluzione TypeScript](solution/typescript/README.md) |
| C# | SDK .NET 10.0.404, `net10.0` | `ModelContextProtocol` e integrazione ASP.NET Core 2.4.1 | [Soluzione# C](solution/dotnet/README.md) |

Non sono necessarie risorse cloud né credenziali per i modelli. Si tratta delle versioni fissate dal repository
, non delle prime versioni compatibili; consulta la
[tabella delle versioni minime supportate](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java dispone solo di un client in modalità URL; consulta
[l'esercizio di compatibilità (Java)](#parity-exercise-java). Rust non è implementato qui;
la sua assenza non dimostra una limitazione delle funzionalità dell'SDK.

## Esegui e osserva lo scambio

Segui il README del tuo linguaggio. Per impostazione predefinita, il client avvia un server STDIO reale.
Per HTTP, avvia il server con `--http`, poi passa
`--url http://127.0.0.1:8018/mcp` al client.

| Fase | Comportamento effettivo |
| --- | --- |
| Prima dell'input | Il client chiama `preview_note` con `topic: "MCP"` e i metadati delle funzionalità di elicitation del modulo. |
| Input richiesto | Il server completa la richiesta con `resultType: "input_required"`, una `style` richiesta di input con metodo `elicitation/create`e stato di continuazione protetto. |
| Decisione dell'utente | Il client chiede di `brief`, `detailed`, `decline`, oppure di `cancel`. Un input non riconosciuto non equivale ad approvazione. Il server non invia richieste al client. |
| Nuovo tentativo | Il client chiama lo stesso strumento con gli stessi argomenti, un nuovo ID JSON-RPC, l'esatto `requestState`e `inputResponses.style`. Tutti i metadati richiesti vengono inviati di nuovo. |
| Completamento | Il server convalida lo stato e la risposta, poi restituisce `resultType: "complete"`. L'accettazione `brief` produce `brief note about MCP`; il rifiuto/e l'annullamento producono un risultato di errore senza nota. |

Gli esempi Python e TypeScript mostrano esplicitamente le due chiamate. C# usa il gestore di elicitation del proprio SDK
e il nuovo tentativo automatico; i test del protocollo verificano il nuovo ID,
lo stato invariato, gli argomenti e la risposta di input, invece di darli per scontati.

La richiesta di input del modulo senza questa funzionalità restituisce `-32021`. Python e C#
la verificano esplicitamente a ogni chiamata dello strumento. L'helper di elicitation di TypeScript la verifica
quando restituisce una richiesta di input, anche in caso di nuova richiesta dopo una risposta mancante.
Non è necessario ricorrere all'elicitation per restituire un'anteprima già completa. Tutti e tre i
client SDK continuano a dichiarare la funzionalità del modulo anche nei nuovi tentativi.

### Verifica `resultType` prima di agire

Il [protocollo di base](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
stabilisce tre regole per i risultati:

- Un risultato **DEVE** includere `resultType`. Un server con revisione 2026-07-28
  che lo omette ha inviato un risultato non valido.
- Un `resultType` valore che il client non riconosce **DEVE** essere considerato
  non valido. L'insieme supportato comprende i valori di base, `complete` e
  `input_required`, oltre ai valori delle estensioni dichiarate tramite le
  funzionalità. Questo client non ne dichiara alcuna.
- I client **DEVONO** considerare un `resultType` assente `complete` come
  solo per
  garantire la compatibilità con le versioni precedenti dei server, che

non inviano il campo. `resultType` L'SDK Python rifiuta un risultato dello strumento senza
su una connessione 2026-07-28, ma accetta una stringa sconosciuta come `"mystery"`. I client Python
colmano questa lacuna con un piccolo `known()` controllo che genera un errore
invece di mostrare un risultato. `test_result_type.py` verifica entrambi i casi con
il server reale.

## Proteggi lo stato di continuazione

> [!WARNING]
> La modalità HTTP usa identità didattiche pubbliche `Bearer local-alice` e
> `Bearer local-bob`. Non costituiscono un'autenticazione di produzione: un altro utente locale
> può impersonare entrambi. I listener si associano all'interfaccia loopback, limitano Host
> e rifiutano le intestazioni Origin del browser. Non esporli né creare tunnel verso di essi.

Il server ricava l'identità da questo confine locale, mai da `clientInfo`
o da un argomento dello strumento. STDIO usa il confine del processo e `local-process`.
Le implementazioni di produzione richiedono credenziali convalidate in modo indipendente e autorizzazione per ogni chiamata.
.

| Implementazione | Protezione dello stato |
| --- | --- |
| Python | `RequestStateSecurity` con una chiave casuale locale al processo, scadenza, associazione della richiesta SDK e callback di associazione al chiamante. |
| TypeScript | `createRequestStateCodec` con una chiave casuale e scadenza; associazione del chiamante al metodo firmata/e valori protetti di tool/e topic verificati al nuovo tentativo. Il token è firmato, **non crittografato**. |
| C# | protezione dei dati temporanea e a scadenza ASP.NET Core; chiamante, metodo, strumento e topic protetti e verificati al nuovo tentativo. Le chiavi non vengono scritte nel profilo dell'utente. |

Lo stato scade dopo dieci minuti. I test impostano `SAMPLE_STATE_TTL_SECONDS=1` su
per verificare la scadenza senza attendere a lungo. Tutte le implementazioni perdono le chiavi al
riavvio. Una vera distribuzione con più istanze richiede chiavi condivise in modo sicuro e un
confine d'identità coerente.

Mantieni opachi i token per i client e non inserirvi segreti. Integrità e
scadenza non rendono un token utilizzabile una sola volta. Il test riproduce intenzionalmente una continuazione valida
e riceve la stessa anteprima innocua. Uno strumento che modifica dati avrebbe
bisogno di idempotenza durevole associata al chiamante o di consumo transazionale del nonce.
La convalida dell'input e il consenso dell'utente non sostituiscono l'autorizzazione.

## Verifica il comportamento

Ogni linguaggio esegue gli stessi cinque test sul proprio server SDK reale. I test coprono
entrambi i trasporti, i client SDK reali, le funzionalità dichiarate, accettazione/rifiuto/
annullamento, stili non validi, risposte mancanti, manomissioni, cambiamenti di chiamante/e topic,
scadenza e riproduzione sicura. Un registratore HTTP intermedio verifica il nuovo ID del
tentativo del client SDK e la ripetizione esatta dello stato. I test forniscono risposte deterministiche solo
al client avviato dal test; il client normale attende la scelta dell'utente.

Usa Inspector 2.18.0 in modalità moderna per individuare ogni server ed elencare `preview_note`.
La verifica registrata con Inspector 2.17.0 riguardava **l'individuazione degli strumenti,**, non il completamento interattivo MRTR;
per l'intero scambio di input usa il client SDK o i test.

I test HTTP iniziano solo dopo che il server risponde a una vera `server/discover`
richiesta. L'helper `readiness.py` condiviso ripete il tentativo con backoff per un massimo di 20
secondi, poi fallisce riportando l'ultimo errore: così una macchina lenta non causa un
falso errore. Inoltre, i server iniziano ad ascoltare prima di stampare il proprio URL.

## Chiedi tramite browser senza esporre le credenziali

Un modulo è come rispondere ad alta voce alla domanda di un receptionist: il receptionist
sente la risposta e la inoltra. La modalità URL è come se il receptionist ti indicasse
una cabina riservata della banca. Inserisci il PIN nella
cabina e il receptionist non lo sente mai. Quando torni, il
receptionist chiede di nuovo alla banca, che conferma se hai terminato.

In questo laboratorio, il receptionist è il client MCP, la cabina è una piccola pagina ospitata dal
server su `127.0.0.1`e chiedere di nuovo equivale a ripetere la chiamata dello strumento originale.
Lo `demo_forecast` strumento richiede una chiave API inventata prima di restituire una
previsione inventata. La chiave non raggiunge mai il client, i suoi log o un modello.
Questa parte è implementata solo in Python.

### Scegli la modalità form o URL

| | Modalità form (`preview_note`) | Modalità URL (`demo_forecast`) |
| --- | --- | --- |
| Il server invia | `mode: "form"`, `message`, e `requestedSchema` | `mode: "url"`, `message`, e `url`; nessun campo |
| La persona risponde | Nell'interfaccia del client | Nella pagina del server, in un browser |
| Il client restituisce | `accept` con `content`, `decline`, oppure `cancel` | `accept` (solo il consenso), `decline`, oppure `cancel`; nessun contenuto |
| Chi vede la risposta | Prima il client, poi il server | Solo il server |
| Usala per | Scelte non sensibili, come lo stile di una nota | Password, chiavi API, token di accesso, credenziali di pagamento |
| Consenso del client | `elicitation.form` (anche un oggetto `elicitation` vuoto indica la modalità form) | `elicitation.url` |

> [!IMPORTANT]
> I server **NON DEVONO** usare la modalità form per richiedere password, chiavi API, token di
> accesso o credenziali di pagamento, e **DEVONO** usare la modalità URL per questi dati
> ([Elicitation: modello di interazione con l'utente](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Non aggiungere mai un campo password a un modulo, nemmeno per una demo.

### Segui lo scambio

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **Acquisisci il consenso.** Il client dichiara
   `{"elicitation": {"form": {}, "url": {}}}` in ogni richiesta, nelle proprie
   `_meta["io.modelcontextprotocol/clientCapabilities"]`. I server **NON DEVONO**
   inviare una modalità non supportata dal client
   ([funzionalità](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Senza `url`, il server restituisce l'errore `-32021` con
   `data.requiredCapabilities` e non crea alcun link. Non è previsto un ripiego sul modulo,
   perché un segreto non può usare la modalità form. L'SDK Python dichiara entrambe le modalità
   ogni volta che passi un qualsiasi `elicitation_callback`, quindi `url_client.py` annulla le richieste
   form che non visualizza.
2. **Correla in modo opaco.** Il link termina con un ID casuale di 32 caratteri. Non contiene
   nome utente, città o chiave. Il server conserva in memoria il proprietario e la scadenza e inserisce lo stesso ID in
   , che `requestState`sigilla affinché `MCPServer` il client non possa leggerlo o modificarlo.
   .
3. **Chiedi il consenso.** Il client mostra quale server lo sta richiedendo, il motivo,
   l'URL completo e l'host evidenziato, oltre agli avvisi per Punycode, il testo
   prima di `@`e le pagine non HTTPS. Solo `open` apre il browser; qualsiasi altra
   risposta equivale a un annullamento. Il client non recupera mai l'URL né i relativi metadati.
4. **Completa fuori banda.** La pagina accetta la chiave solo dalla stessa persona
   che ha avviato la richiesta, solo dalla propria origine e una sola volta.
5. **Ripeti la richiesta per ottenere l'esito.** `accept` significa «Ho acconsentito», non «Ho finito».
   Il client ripete la chiamata originale dello `tools/call` strumento con un nuovo ID JSON-RPC, gli
   stessi argomenti, l'esatto `requestState`e `inputResponses.connect`.
   Il server controlla il proprio archivio. Se la pagina non è pronta, il server
   restituisce un'altra `input_required` con lo stesso link e il client non
   chiede di nuovo il consenso
   ([richieste in modalità URL](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

La revisione 2026-07-28 ha rimosso `notifications/elicitation/complete` e il campo
`elicitationId` . Il client conosce l'esito ripetendo la
richiesta originale; i server che devono correlare i nuovi tentativi inseriscono il proprio identificatore nel
`requestState` ([elemento 11 del changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Non attendere una notifica di completamento.

### Esegui il laboratorio in modalità URL

In `solution/python`, con l'ambiente della
[soluzione Python](solution/python/README.md) attivo:

```powershell
python -W error url_client.py
```

Digita `open`. Si aprirà la pagina nel browser predefinito. Accedi come `local-process`,
inserendo una chiave inventata, ad esempio `demo-key-12345` (da 8 a 64 lettere, cifre, trattini o
caratteri di sottolineatura)e seleziona **Connetti**. Torna al terminale e premi Invio.
La porta e l'ID del link cambiano a ogni esecuzione:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

Se premi Invio prima di aver finito, vedrai una seconda
`input_required` riga e `The server says the browser step isn't finished yet.`
Esegui di nuovo e digita `decline` per vedere un esito chiaramente non positivo:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Usa `--no-browser` per stampare l'URL invece di aprire un browser. Per HTTP,
esegui `python -W error url_server.py --http` in un terminale e
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` in un altro.
Il client invia `Bearer local-alice`, quindi accedi alla pagina come `local-alice`.
Questi accessi a scopo didattico sono pubblici; una pagina reale usa il proprio sistema di accesso, ad esempio
una sessione OpenID Connect.

### Come il laboratorio soddisfa le regole di sicurezza

Tutte le regole provengono dalla
[pagina di elicitazione](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
salvo diversa indicazione.

| Regola | Forza | In questo laboratorio |
| --- | --- | --- |
| Mostrare quale server richiede informazioni | Client **MUST** | La richiesta indica il nome del server e il trasporto usato. |
| Offrire opzioni chiare per rifiutare e annullare | Client **MUST** | `decline` e `cancel` nella richiesta; `cancel` durante l'attesa. |
| Non precaricare l'URL né i relativi metadati | Client **MUST NOT** | Il client non si connette mai alla pagina; i test conteggiano ogni richiesta alla pagina. |
| Non aprire l'URL senza consenso esplicito | Client **MUST NOT** | Solo `open` avvia il browser. |
| Mostrare l'URL completo prima di ottenere il consenso | Client **MUST** | `Full URL:` riga, con i caratteri non ASCII rappresentati con escape. |
| Evidenziare il dominio; avvisare in caso di Punycode | Client **SHOULD** | `Destination: >>> host <<<` e gli avvisi. |
| Aprire l'URL in modo che client e modello non possano vedere i contenuti né i dati inseriti | Client **MUST** | L'URL viene aperto nel browser di sistema; il client non legge mai la pagina. |
| Nessun dato dell'utente finale né accesso preautenticato nell'URL | Server **MUST NOT** | Il link contiene solo un ID casuale; per accedere alla pagina è comunque necessario autenticarsi. |
| L'utente che completa il passaggio è lo stesso che l'ha avviato | Server **MUST** | L'utente autenticato sulla pagina deve corrispondere al chiamante che ha creato il link. |
| Associare l'elicitazione all'identità del client e dell'utente | Server **MUST** | Il link e il valore sigillato `requestState` sono associati al chiamante. |
| Le credenziali non transitano dal client; il server non le invia al client | **MUST** ([sezione sui flussi OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Il risultato dello strumento indica soltanto che la chiave è rimasta sul server. |
| Gestire il rifiuto e l'annullamento | Server **MUST** | Il server scarta il link e restituisce un risultato di errore. |
| Usare HTTPS al di fuori dello sviluppo | Server **SHOULD** | HTTP su loopback è previsto solo per questo laboratorio. |

Queste scelte sono esercitazioni, non regole del protocollo: ogni link è valido una sola volta e
scade insieme allo stato della richiesta dopo dieci minuti; inoltre, la pagina verifica `Host`
e `Origin` e invia `no-store` e una Content Security Policy restrittiva.
La modalità URL si connette a un servizio di terze parti; non è un accesso al server MCP.
I server **MUST NOT** fare affidamento sulla modalità URL per autorizzare i propri utenti.

### Verificare la modalità URL

In `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Aspettati `Ran 27 tests` e `OK`. I test rispondono per conto della persona tramite callback inserite e agiscono da browser con un client HTTP locale, quindi non si apre alcun browser reale.
I test rispondono per conto della persona tramite callback inserite e agiscono da browser con un client HTTP locale, quindi non si apre alcun browser reale.
viene aperto.

| Cosa viene dimostrato | Test in `test_url_mode.py` salvo diversa indicazione |
| --- | --- |
| Consenso esplicito locale | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Destinazione esatta e consenso | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Nessun prefetch | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Correlazione opaca | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Il segreto non arriva al client | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Nuovo tentativo per l'esito; nessun `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Modulo o URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Il rifiuto produce un esito chiaramente non positivo | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Lo stesso utente avvia e completa | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Sconosciuto `resultType` non è valido | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Esercizio di parità (Java)

Porta il client in modalità URL all'API moderna dell'SDK Java
(`io.modelcontextprotocol.modern`). Una soluzione svolta è disponibile nel
[client Java in modalità URL](solution/java/README.md). È solo un client; comunica
con il server Python `url_server.py`.

1. Dichiara `elicitation.url` nelle capacità client di ogni richiesta.
2. Quando uno strumento restituisce `input_required` con una richiesta in modalità URL, stampa il
   nome del server, l'URL completo e l'host, quindi leggi `open`, `decline`, oppure
   `cancel`.
3. Apri l'URL solo dopo `open`, tramite `java.awt.Desktop.browse` o stampandolo
   . Non inviare richieste HTTP all'URL dal client.
4. Riprova la `tools/call` originale con un nuovo ID di richiesta, gli stessi
   argomenti, l'esatto `requestState`e `inputResponses.connect`.
5. Rifiuta qualsiasi `resultType` valore diverso da `complete` o `input_required`.
6. Indirizzalo a `url_server.py --http` e verifica che stampi le stesse righe
   `complete:` e `error: decline:` del client Python.

La soluzione svolta include 4 test JUnit e `parity_check.py` esegue 6 scenari
che confrontano riga per riga le trascrizioni Java e Python. Rimane una lacuna:
Java SDK 2.2.0 accetta un risultato senza `resultType` come `complete`, anche da un server
del 2026-07-28, e un test di parità lo registra. L'apertura di un browser reale è
**NON VERIFICATA**; i controlli automatizzati usano `--no-browser`.

## Cosa sostituisce

L'elicitazione usa l'attuale
[schema MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Non trasforma i payload deprecati di Sampling o Roots in API consigliate.
Per la generazione di modelli, usa i client esistenti
[diretti verso i provider](../03-llm-client/README.md) oppure
[chiama direttamente un modello (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Per il contesto, usa [argomenti di documenti consentiti](../17-stateless-core/README.md).
Vedi [dove è stato spostato il contenuto della lezione 3.14](../14-sampling/README.md) e il
[registro deprecato](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Provenienza delle fonti

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  e `src/mcp/server/mcpserver/tools/base.py`;
  [guida MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  e `packages/server/src/server/requestStateCodec.ts`
  ([fonte](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  e `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([fonte](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- La modalità URL usa i `mcp==2.3.0` tipi `ElicitRequestURLParams` installati e
  `InputRequiredResult` (`mcp_types/_types.py`). La capacità del client proviene da
  che dichiara congiuntamente le modalità modulo e URL ogni volta che è impostato un `ClientSession` (`mcp/client/session.py`), che dichiara congiuntamente le modalità modulo e URL ogni volta che è impostato un
  è impostato. `elicitation_callback` valore
- Specifica: [elicitazione](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [richieste multi round-trip (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` regole](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  e il [registro delle modifiche](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Le esecuzioni registrate e le limitazioni sono descritte nel [rapporto di migrazione](../../working/mcp-2026-07-28-migration.md).
Torna al [percorso di apprendimento del modulo](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->