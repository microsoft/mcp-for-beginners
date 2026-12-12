# Interacțiune cu utilizatorul în mai multe runde

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Cereți unui utilizator să aleagă un stil de notiță fără a menține deschisă cererea inițială a instrumentului
deschisă. Serverul returnează `input_required`; clientul obține o decizie și
reîncearcă cu un ID de cerere nou. Instrumentul doar previzualizează textul: nu apelează un
model, nu salvează un fișier și nu efectuează nicio acțiune în lumea reală.

## Obiective de învățare

- Anunțați suportul pentru solicitarea de informații în capacitățile clientului la fiecare cerere.
- Recunoașteți `input_required`, `inputRequests`, și `requestState`.
- Păstrați starea ecou neschimbată cu `inputResponses` și un ID JSON-RPC nou.
- Gestionați acceptarea, refuzul, anularea, răspunsurile malformate și expirarea stării.
- Asociați o continuare apelantului și argumentelor sale fără a pretinde că preveniți reluarea
  sau că tratați inputul utilizatorului drept autorizare.
- Respingeți o `resultType` pe care clientul nu o recunoaște, în loc să o tratați
  ca fiind completă.
- Colectați un secret folosind solicitarea de informații în modul URL: afișați destinația exactă, cereți
  consimțământul, nu preîncărcați niciodată pagina și reîncercați cererea inițială pentru a afla rezultatul.

## Cerințe preliminare

Parcurgeți [lecția pentru client](../02-client/README.md) și
[cererile fără stare](../17-stateless-core/README.md). Alegeți o implementare:

| Limbaj | Mediu de execuție | SDK fixat la versiune | Instrucțiuni |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Soluție Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Pachete modulare 2.4.0; adaptor Node 2.1.2 | [Soluție TypeScript](solution/typescript/README.md) |
| C# | SDK .NET 10.0.404, `net10.0` | `ModelContextProtocol` și integrarea ASP.NET Core 2.4.1 | [Soluție# C](solution/dotnet/README.md) |

Nu sunt necesare resurse cloud sau acreditări pentru modele. Acestea sunt versiunile fixate de
ținta depozitului, nu cele mai vechi versiuni cu suport; consultați tabelul
[cu versiunile minime acceptate](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java are doar un client pentru modul URL; consultați
[exercițiul de paritate (Java)](#parity-exercise-java). Rust nu este implementat aici;
absența sa nu dovedește o limitare a funcționalităților SDK.

## Rulați și observați schimbul

Urmați instrucțiunile README ale limbajului. În mod implicit, clientul pornește un server STDIO real.
Pentru HTTP, porniți serverul cu `--http`, apoi transmiteți
`--url http://127.0.0.1:8018/mcp` clientului.

| Etapă | Comportament efectiv |
| --- | --- |
| Înainte de input | Clientul apelează `preview_note` cu `topic: "MCP"` și metadate privind capacitatea de solicitare de informații în formulare. |
| Este necesar input | Serverul încheie cererea respectivă cu `resultType: "input_required"`, o `style` cerere de input cu metoda `elicitation/create`și stare de continuare protejată. |
| Decizia utilizatorului | Clientul cere `brief`, `detailed`, `decline`, sau `cancel`. Un input nerecunoscut nu înseamnă aprobare. Serverul nu trimite nicio cerere către client. |
| Reîncercare | Clientul apelează același instrument cu aceleași argumente, un ID JSON-RPC nou, exact `requestState`, și `inputResponses.style`. Toate metadatele necesare sunt trimise din nou. |
| Finalizare | Serverul validează starea și răspunsul, apoi returnează `resultType: "complete"`. Acceptarea `brief` produce `brief note about MCP`; refuzul/sau anularea produce un rezultat de eroare fără notiță. |

Python și TypeScript afișează explicit cele două apeluri. C# folosește
gestionarea solicitărilor de informații din SDK și reîncercarea automată; testele la nivel de protocol verifică ID-ul nou,
starea neschimbată, argumentele și răspunsul de input, în loc să le presupună.

Solicitarea inputului prin formular fără această capacitate returnează `-32021`. Python și C#
o verifică explicit la fiecare apel de instrument. Ajutorul pentru solicitări de informații din TypeScript verifică
la returnarea unei cereri de input, inclusiv la repetarea solicitării după un răspuns lipsă.
Nu este necesară solicitarea de informații pentru a returna o previzualizare deja completă. Toți cei trei
clienți SDK continuă să anunțe capacitatea pentru formulare la reîncercări.

### Verificați `resultType` înainte de a acționa

Protocolul [de bază](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
stabilește trei reguli pentru rezultate:

- Un rezultat **TREBUIE** să includă `resultType`. Un server care folosește revizia 2026-07-28
  și omite acest câmp a trimis un rezultat invalid.
- O `resultType` valoare pe care clientul nu o recunoaște **TREBUIE** considerată
  invalidă. Setul acceptat cuprinde valorile de bază, `complete` și
  `input_required`, precum și valorile din extensiile anunțate prin
  capabilități. Acest client nu anunță niciuna.
- Clienții **TREBUIE** să trateze un `resultType` absent `complete` ca fiind
  acceptabil numai pentru compatibilitate retroactivă cu serverele care folosesc revizii anterioare ale protocolului și
  nu trimit acest câmp.

SDK-ul Python respinge un rezultat de instrument fără `resultType` într-o conexiune 2026-07-28,
dar acceptă un șir necunoscut, precum `"mystery"`. Clienții Python
acoperă această lacună printr-o mică `known()` verificare care generează o eroare
în loc să afișeze un rezultat. `test_result_type.py` demonstrează ambele cazuri folosind
serverul real.

## Protejați starea de continuare

> [!WARNING]
> Modul HTTP folosește identități demonstrative publice `Bearer local-alice` și
> `Bearer local-bob`. Acestea nu oferă autentificare pentru producție: un alt utilizator local
> se poate da drept oricare dintre ele. Ascultătoarele se leagă la interfața loopback, restricționează Host
> și resping antetele Origin ale browserului. Nu le expuneți și nu creați tuneluri către ele.

Serverul stabilește identitatea la această limită locală, niciodată din `clientInfo`
sau dintr-un argument al instrumentului. STDIO folosește limita procesului, iar `local-process`.
implementările de producție necesită acreditări validate independent și autorizare
pentru fiecare apel.

| Implementare | Protejarea stării |
| --- | --- |
| Python | `RequestStateSecurity` cu o cheie aleatorie locală procesului, expirare, asocierea cererii SDK și un callback pentru asocierea apelantului. |
| TypeScript | `createRequestStateCodec` cu o cheie aleatorie și expirare; asocierea apelantului la metoda semnată/și valorile protejate pentru instrument/și subiect, verificate la reîncercare. Tokenul este semnat, **nu criptat**. |
| C# | Protecția datelor efemeră, cu durată limitată, din ASP.NET Core; apelantul, metoda, instrumentul și subiectul sunt protejate și verificate la reîncercare. Nu se scriu chei în profilul utilizatorului. |

Starea expiră după zece minute. Testele setează `SAMPLE_STATE_TTL_SECONDS=1` la
pentru a verifica expirarea fără a aștepta mult. Toate implementările își pierd cheile la
repornire. O implementare reală cu mai multe instanțe necesită chei partajate în siguranță și o
limită de identitate consecventă.

Păstrați tokenurile opace pentru clienți și nu includeți secrete în ele. Integritatea și
expirarea nu fac ca un token să poată fi folosit o singură dată. Testul reia intenționat o continuare validă
și primește aceeași previzualizare inofensivă. Un instrument care modifică date ar
avea nevoie de idempotență durabilă, asociată apelantului, sau de consumarea tranzacțională a unui nonce.
Validarea inputului și consimțământul utilizatorului nu înlocuiesc autorizarea.

## Verificați comportamentul

Fiecare limbaj rulează aceleași cinci teste pe serverul său SDK real. Acestea acoperă
ambele transporturi, clienți SDK reali, capacitățile declarate, acceptarea/refuzul/
anularea, stilurile invalide, răspunsurile lipsă, falsificarea, modificările apelantului/și subiectului,
expirarea și reluarea în siguranță. Un înregistrator HTTP de redirecționare verifică ID-ul nou al reîncercării clientului SDK și ecoul exact al stării. Testele furnizează răspunsuri deterministe
numai clientului pornit de test; clientul obișnuit așteaptă alegerea utilizatorului.
Utilizați Inspector 2.18.0 în modul modern pentru a descoperi fiecare server și a lista

instrumentele. `preview_note`.
Verificarea înregistrată cu Inspector 2.17.0 a acoperit **descoperirea instrumentelor,**, nu finalizarea interactivă MRTR;
folosiți clientul SDK sau testele pentru întregul schimb de input.

Testele HTTP pornesc numai după ce serverul răspunde unei `server/discover`
cereri reale. Ajutorul comun `readiness.py` reîncearcă cu pauze crescătoare timp de până la 20 de
secunde, apoi eșuează cu ultima eroare, astfel încât o mașină lentă să nu provoace un
eșec fals. De asemenea, serverele încep să asculte înainte de a-și afișa URL-ul.

## Solicitați input în browser fără a expune acreditările

Un formular e ca și cum ai răspunde cu voce tare la întrebarea unui recepționer: recepționerul
îți aude răspunsul și îl transmite mai departe. Modul URL e ca și cum recepționerul te-ar îndruma
către o cabină privată aparținând băncii. Îți introduci PIN-ul în
cabină, iar recepționerul nu îl aude niciodată. Când te întorci,
recepționerul întreabă din nou banca, iar banca spune dacă ai terminat.

În acest laborator, recepționerul este clientul MCP, cabina este o pagină mică găzduită de
server la `127.0.0.1`, iar întrebarea adresată din nou este o reîncercare a apelului inițial al instrumentului.
Instrumentul `demo_forecast` are nevoie de o cheie API fictivă înainte să returneze o prognoză
fictivă. Cheia nu ajunge niciodată la client, în jurnalele sale sau la un model.
Această parte este implementată doar în Python.

### Alegeți modul formular sau modul URL

| | Modul formular (`preview_note`) | Modul URL (`demo_forecast`) |
| --- | --- | --- |
| Serverul trimite | `mode: "form"`, `message`, și `requestedSchema` | `mode: "url"`, `message`, și `url`; fără câmpuri |
| Persoana răspunde | În interfața proprie a clientului | Pe pagina serverului, într-un browser |
| Clientul returnează | `accept` cu `content`, `decline`, sau `cancel` | `accept` (numai consimțământul), `decline`, sau `cancel`; fără conținut |
| Cine vede răspunsul | Clientul, apoi serverul | Numai serverul |
| Folosiți-l pentru | Alegeri nesensibile, precum stilul unei notițe | Parole, chei API, tokenuri de acces, acreditări de plată |
| Acordul explicit al clientului | `elicitation.form` (un obiect `elicitation` gol înseamnă, de asemenea, formular) | `elicitation.url` |

> [!IMPORTANT]
> Serverele **NU TREBUIE** să folosească modul formular pentru a solicita parole, chei API, tokenuri de acces
> sau acreditări de plată și **TREBUIE** să folosească modul URL pentru acestea
> ([Solicitarea de informații: modelul de interacțiune cu utilizatorul](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Nu adăugați niciodată un câmp pentru parolă într-un formular, nici măcar într-o demonstrație.

### Parcurgeți schimbul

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

1. **Activați explicit.** Clientul declară
   `{"elicitation": {"form": {}, "url": {}}}` în fiecare cerere, în câmpul
   `_meta["io.modelcontextprotocol/clientCapabilities"]`. Serverele **NU TREBUIE**
   să trimită un mod pe care clientul nu îl acceptă
   ([capabilități](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Fără `url`, serverul returnează eroarea `-32021` cu
   `data.requiredCapabilities` și nu creează niciun link. Nu există alternativă cu formularul,
   deoarece secretele nu pot fi solicitate prin formular. SDK-ul Python anunță ambele moduri
   ori de câte ori îi transmiteți orice `elicitation_callback`, astfel încât `url_client.py` anulările
   cererilor prin formular pe care nu le afișează.
2. **Asociați opac.** Linkul se termină cu un ID aleatoriu de 32 de caractere. Acesta nu conține
   nume de utilizator, oraș sau cheie. Serverul păstrează proprietarul și expirarea în propria
   memorie și include același ID în `requestState`, care `MCPServer` îl sigilează, astfel încât
   clientul să nu îl poată citi sau modifica.
3. **Cereți consimțământul.** Clientul afișează serverul care solicită, motivul,
   URL-ul complet și evidențiază gazda, precum și avertismente privind Punycode, textul
   dinaintea `@`și paginile non-HTTPS. Numai `open` deschide browserul; orice alt
   răspuns înseamnă anulare. Clientul nu accesează niciodată URL-ul și nici metadatele acestuia.
4. **Finalizați în afara benzii.** Pagina acceptă cheia numai de la aceeași persoană
   care a inițiat cererea, numai din propria sa origine și o singură dată.
5. **Reîncercați pentru a afla rezultatul.** `accept` înseamnă „Mi-am dat consimțământul”, nu „Am terminat”.
   Clientul reîncearcă apelul inițial al `tools/call` cu un ID JSON-RPC nou,
   aceleași argumente, exact `requestState`, și `inputResponses.connect`.
   Serverul verifică propriul depozit. Dacă pagina nu este finalizată, serverul
   returnează încă un `input_required` cu același link, iar clientul nu
   cere din nou consimțământul
   ([cereri în modul URL](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Revizia 2026-07-28 a eliminat `notifications/elicitation/complete` și câmpul
`elicitationId` . Clientul află rezultatul reîncercând cererea inițială,
iar serverele care trebuie să coreleze reîncercările includ propriul identificator în
`requestState` ([elementul 11 din jurnalul modificărilor](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Nu așteptați o notificare de finalizare.

### Execută laboratorul în modul URL

În `solution/python`, cu mediul din
[soluția Python](solution/python/README.md) activă:

```powershell
python -W error url_client.py
```

Tastează `open`. Pagina se deschide în browserul implicit. Conectează-te ca `local-process`,
introdu o cheie fictivă, de exemplu `demo-key-12345` (8–64 de litere, cifre, cratime sau
liniuțe de subliniere), apoi selectează **Conectare**. Revino la terminal și apasă Enter.
Portul și ID-ul linkului diferă la fiecare execuție:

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

Dacă apeși Enter înainte să termini, vei vedea o a doua
`input_required` linie și `The server says the browser step isn't finished yet.`
Execută din nou și tastează `decline` pentru a vedea un rezultat clar de eșec:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Folosește `--no-browser` pentru a afișa URL-ul în loc să deschizi un browser. Pentru HTTP,
rulează `python -W error url_server.py --http` într-un terminal și
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` în altul.
Clientul trimite `Bearer local-alice`, așadar conectează-te la pagină ca `local-alice`.
Aceste autentificări demonstrative sunt publice; o pagină reală folosește propria autentificare, cum ar fi
o sesiune OpenID Connect.

### Cum respectă laboratorul regulile de securitate

Toate regulile provin din
[pagina de solicitare](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
dacă nu se menționează altceva.

| Regulă | Forță | În acest laborator |
| --- | --- | --- |
| Afișează serverul care solicită informații | Client **TREBUIE** | Solicitarea indică serverul și transportul acestuia. |
| Oferă opțiuni clare de refuz și anulare | Client **TREBUIE** | `decline` și `cancel` în solicitare; `cancel` în așteptare. |
| Nu prelua în avans URL-ul sau metadatele acestuia | Client **NU TREBUIE** | Clientul nu se conectează niciodată la pagină; testele numără fiecare solicitare către pagină. |
| Nu deschide URL-ul fără consimțământ explicit | Client **NU TREBUIE** | Doar `open` deschide browserul. |
| Afișează URL-ul complet înainte de consimțământ | Client **TREBUIE** | `Full URL:` linie, cu caracterele non-ASCII escapate. |
| Evidențiază domeniul; avertizează cu privire la Punycode | Client **AR TREBUI** | `Destination: >>> host <<<` și avertismente. |
| Deschide URL-ul astfel încât clientul și modelul să nu poată vedea conținutul sau datele introduse | Client **TREBUIE** | URL-ul este deschis în browserul sistemului; clientul nu citește niciodată pagina. |
| Fără date ale utilizatorului final sau acces preautentificat în URL | Server **NU TREBUIE** | Linkul conține doar un ID aleatoriu; pagina necesită în continuare autentificare. |
| Utilizatorul care finalizează pasul este același cu cel care l-a inițiat | Server **TREBUIE** | Autentificarea pe pagină trebuie să corespundă apelantului care a creat linkul. |
| Asociază solicitarea cu identitatea clientului și a utilizatorului | Server **TREBUIE** | Linkul și `requestState` sigilat sunt asociate apelantului. |
| Datele de autentificare nu tranzitează clientul; serverul nu le trimite clientului | **TREBUIE** ([secțiunea despre fluxurile OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Rezultatul instrumentului indică doar că cheia a rămas pe server. |
| Gestionează refuzul și anularea | Server **TREBUIE** | Serverul elimină linkul și returnează un rezultat de eroare. |
| Folosește HTTPS în afara mediului de dezvoltare | Server **AR TREBUI** | HTTP pe loopback este doar pentru acest laborator. |

Aceste alegeri sunt exerciții practice, nu reguli de protocol: fiecare link funcționează o singură dată și
expiră odată cu starea solicitării după zece minute, iar pagina verifică `Host`
și `Origin` și trimite `no-store` și o politică strictă de securitate a conținutului.
Modul URL se conectează la un serviciu terț; nu reprezintă autentificarea la serverul MCP.
Serverele **NU TREBUIE** să se bazeze pe modul URL pentru a-și autoriza utilizatorii.

### Verifică modul URL

În `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Așteaptă-te la `Ran 27 tests` și `OK`. Testele răspund în numele persoanei prin callbackuri injectate și acționează ca browser folosind un client HTTP local, astfel încât niciun browser real nu
se
deschide.

| Ce se verifică | Testele din `test_url_mode.py` dacă nu se menționează altceva |
| --- | --- |
| Activare explicită locală | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Destinație exactă și consimțământ | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Fără preluare în avans | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Corelare opacă | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Secretul rămâne în afara clientului | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Reîncercare pentru rezultat; fără `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Formular versus URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Refuzul produce un rezultat clar de eșec | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Același utilizator începe și finalizează | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Necunoscut `resultType` este nevalid | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Exercițiu de compatibilitate (Java)

Portarea clientului în modul URL la API-ul modern al SDK-ului Java
(`io.modelcontextprotocol.modern`). Un exemplu complet este în
[clientul Java în modul URL](solution/java/README.md). Este doar un client; comunică
cu Python `url_server.py`.

1. Anunță `elicitation.url` în capabilitățile clientului pentru fiecare solicitare.
2. Când un instrument returnează `input_required` cu o solicitare în modul URL, afișează
   numele serverului, URL-ul complet și gazda, apoi citește `open`, `decline`, sau
   `cancel`.
3. Deschide URL-ul numai după `open`, folosind `java.awt.Desktop.browse` sau prin
   afișarea acestuia. Nu trimite nicio solicitare HTTP către el din client.
4. Reîncearcă solicitarea inițială `tools/call` cu un ID de solicitare nou, aceleași
   argumente, exact `requestState`, și `inputResponses.connect`.
5. Respinge orice `resultType` altă valoare decât `complete` sau `input_required`.
6. Indică `url_server.py --http` și verifică dacă afișează aceleași linii
   `complete:` și `error: decline:` ca și clientul Python.

Exemplul complet are 4 teste JUnit, iar `parity_check.py` rulează 6 scenarii
care compară linie cu linie transcrierile Java și Python. Rămâne o lacună:
SDK-ul Java 2.2.0 acceptă un rezultat fără `resultType` ca `complete`, chiar și de la un server
2026-07-28, iar un test de compatibilitate consemnează acest lucru. Deschiderea unui browser real este
**NEVERIFICATĂ**; verificările automate folosesc `--no-browser`.

## Ce înlocuiește aceasta

Solicitarea folosește modelul curent
[MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Aceasta nu transformă payloadurile Sampling sau Roots depreciate în API-uri recomandate.
Pentru generarea de modele, folosește clienții existenți
[cu furnizor direct](../03-llm-client/README.md) sau
[apelează direct un model (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Pentru context, folosește [argumente de documente permise](../17-stateless-core/README.md).
Vezi [unde lecția 3.14 a mutat](../14-sampling/README.md) și
[registrul depreciat](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Proveniența surselor

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  și `src/mcp/server/mcpserver/tools/base.py`;
  [ghidul MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  și `packages/server/src/server/requestStateCodec.ts`
  ([sursa](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  și `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([sursa](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- Modul URL folosește tipurile instalate `mcp==2.3.0` tipuri `ElicitRequestURLParams` și
  `InputRequiredResult` (`mcp_types/_types.py`). Capabilitatea clientului provine
  din `ClientSession` (`mcp/client/session.py`), care declară împreună modurile formular și URL ori de câte ori este setat un
  este setat. `elicitation_callback` specificație
- Specificație: [solicitare](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [solicitări multi-round-trip (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` reguli](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  și [jurnalul modificărilor](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Execuțiile înregistrate și limitările sunt prezentate în [raportul de migrare](../../working/mcp-2026-07-28-migration.md).
Revino la [traseul de învățare al modulului](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->