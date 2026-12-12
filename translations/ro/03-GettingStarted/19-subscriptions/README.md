# Abonamente și evenimente de modificare

Acest capitol vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Învață să primești notificări despre modificări în loc să le verifici periodic. Un client deschide un
`subscriptions/listen` flux, indică modificările care îl interesează și preia din nou
datele numai când serverul raportează o modificare. Înveți și ce să faci când
fluxul se închide, deoarece evenimentele pierdute nu sunt niciodată retransmise.

Gândește-te la un abonament ca la o notificare de livrare. Nu verifici mereu
pragul. Aștepți mesajul, apoi mergi să iei coletul. Dacă telefonul era oprit,
verifici pragul o dată când îl pornești din nou.

## Obiective de învățare

- Deschide un `subscriptions/listen` flux cu un filtru de notificări.
- Verifică filtrul confirmat și ID-ul abonamentului.
- Preia din nou o resursă când sosește un `ResourceUpdated` eveniment și înțelege de ce
  SDK-ul elimină mai întâi copia din cache.
- Distinge o închidere normală de un flux întrerupt.
- Conectează-te din nou și preia datele după încheierea oricărui flux.
- Distinge fluxul de ascultare de un apel separat care raportează progresul,
  folosind o urmă de trafic înregistrată.
- Reîncearcă o scriere al cărei răspuns s-a pierdut fără să o aplici de două ori, folosind o
  cheie de operație la nivelul aplicației.

## Cerințe preliminare

Parcurge [lecția despre client](../02-client/README.md) și
[solicitările fără stare](../17-stateless-core/README.md).
[Laboratorul despre memorarea în cache](../../04-PracticalImplementation/caching/README.md) explică
`ttlMs` și `cache_mode`, folosit în acest capitol.

| Limbaj | Mediu de execuție | SDK fixat la versiune | Instrucțiuni |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Soluția Python](solution/python/README.md) |

Nu sunt necesare resurse cloud sau acreditări pentru modele. Laboratorul folosește doar transportul
stdio. Versiunile TypeScript și C# nu sunt implementate aici; absența lor
nu este o dovadă a unei limitări a SDK-ului.

## Cum funcționează un abonament

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: subscriptions/listen (id: listen-1, resourceSubscriptions: [board://tasks])
    S-->>C: notifications/subscriptions/acknowledged (subscriptionId: listen-1)
    C->>S: tools/call add_task
    S-->>C: notifications/resources/updated (subscriptionId: listen-1)
    S-->>C: tools/call result
    C->>S: resources/read board://tasks
    S-->>C: fresh board
    Note over S: Server shuts down or drains
    S-->>C: subscriptions/listen result (resultType: complete)
```

Clientul alege evenimentele dorite folosind aceste câmpuri de filtrare. Toate sunt
opționale; dacă omiți un câmp, nu primești evenimentul respectiv.

| Câmpul filtrului | Evenimentul primit de client |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` pentru URI-urile enumerate |

Specificația pentru [abonamente](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
stabilește aceste reguli:

- Serverul **nu trebuie** să trimită un tip de notificare pe care clientul nu l-a solicitat.
- Serverul **trebuie** să trimită `notifications/subscriptions/acknowledged` mai întâi.
  Filtrul său este subsetul pe care serverul a fost de acord să-l respecte. Clientul **ar trebui**
  să-l compare cu ceea ce a solicitat.
- Fiecare mesaj din flux conține
  `io.modelcontextprotocol/subscriptionId` în `_meta`. Valoarea sa este
  ID-ul JSON-RPC al `subscriptions/listen` solicitării. În stdio, clienții
  **trebuie** să-l folosească pentru a asocia notificările cu abonamentul lor.
- Un client **poate** avea mai multe abonamente simultan.
- Un server care încheie el însuși un abonament **ar trebui** să răspundă solicitării inițiale cu un
  `subscriptions/listen` rezultat. Aceasta este o `complete` închidere normală
  .
- În stdio, după reconectare, clientul **trebuie** să trimită din nou
  `subscriptions/listen` . Serverul nu păstrează starea abonamentelor.

## Rulează laboratorul

Urmează instrucțiunile din [README-ul soluției Python](solution/python/README.md). Clientul
pornește serverul ca subproces, apoi:

1. Citește tabla goală.
2. Ascultă actualizările pentru `board://tasks`.
3. Adaugă o sarcină, așteaptă evenimentul și citește din nou tabla.
4. Apelează `import_tasks` cu un callback de progres, în timp ce fluxul de ascultare rămâne
   deschis. Progresul sosește odată cu apelul; un eveniment de modificare sosește pe
   fluxul de ascultare.
5. Apelează `drain_subscriptions`, ceea ce determină serverul să închidă normal fiecare
   flux deschis, așa cum s-ar putea întâmpla în timpul unei implementări.
6. Adaugă o altă sarcină în timp ce nimeni nu ascultă.
7. Ascultă din nou, apoi citește tabla de două ori: o dată din cache și o dată
   folosind `cache_mode="refresh"`.

Rezultatul așteptat, cu spațiile albe reduse. Valoarea `revision` unei table este numărul de sarcini:
count:

```json
{
  "initial_board": {"revision": 0, "tasks": []},
  "first_listen": {
    "subscription_id": "listen-1",
    "honored": {"resourceSubscriptions": ["board://tasks"]}
  },
  "event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_event": {"revision": 1, "tasks": ["Draft the lesson"]},
  "import_progress": [[1.0, 2.0], [2.0, 2.0]],
  "import_event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_import": 3,
  "events_after_close": [],
  "first_stream_end": "graceful",
  "second_listen": {"subscription_id": "listen-2"},
  "cached_board_revision": 3,
  "refetched_board": {
    "revision": 4,
    "tasks": ["Draft the lesson", "Edit", "Publish", "Review the lesson"]
  }
}
```

| Rezultat | Ce demonstrează |
| --- | --- |
| `honored` | Serverul a acceptat întregul filtru. Compară-l cu solicitarea ta. |
| `board_after_event` | Valoarea `ttlMs` tablei este de 60 de secunde, dar citirea a returnat date actualizate. SDK-ul a eliminat tabla din cache înainte să-ți transmită evenimentul. |
| `import_progress` | `[done, total]` perechi din `notifications/progress`. Acestea aparțin `import_tasks` apelului, nu abonamentului. |
| `import_event` | Lotul a generat un eveniment de modificare pe fluxul de ascultare. |
| `first_stream_end` | Bucla s-a încheiat fără eroare, deci serverul a închis fluxul intenționat. |
| `cached_board_revision` | A patra sarcină a fost adăugată în timp ce nimeni nu asculta. Nu a sosit niciun eveniment, așa că în cache se află încă revizia 3. |
| `refetched_board` | Preluarea datelor după ce te conectezi din nou la flux returnează modificarea ratată. |

## Deosebește fluxul de ascultare de fluxul apelului

Un abonament și un apel care raportează progresul sunt solicitări separate, iar fiecare
are propriile mesaje. Nu le confunda:

| Ce vrei să afli | Solicită cu | Mesajele conțin |
| --- | --- | --- |
| „Anunță-mă când se modifică tabla” | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, egal cu ID-ul solicitării de ascultare |
| „Spune-mi cum decurge această solicitare” | Orice solicitare cu `_meta.progressToken` | `params.progressToken`, egal cu tokenul trimis de solicitarea respectivă |

Înregistrează traficul real ca să vezi asta. `--record` pornește serverul în spatele
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), un proxy stdio care
scrie câte un obiect JSON pentru fiecare mesaj:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Acest fragment dintr-o rulare înregistrată arată cele două fluxuri intercalate pe o singură
conexiune stdio, condensată la câte un rând pentru fiecare mesaj:

```text
client  id=listen-1  subscriptions/listen                      resourceSubscriptions=[board://tasks]
server               notifications/subscriptions/acknowledged  subscriptionId=listen-1
client  id=3         tools/call add_task
server               notifications/resources/updated           subscriptionId=listen-1
server  id=3         result
client  id=6         tools/call import_tasks                   progressToken=6
server               notifications/progress (1 of 2)           progressToken=6
server               notifications/progress (2 of 2)           progressToken=6
server               notifications/resources/updated           subscriptionId=listen-1
server  id=6         result
```

Verificatorul respinge urma dacă unei solicitări, alta decât `server/discover` îi lipsește
versiunea protocolului `2026-07-28`, dacă confirmarea nu conține un ID de abonament, dacă
o actualizare nu este asociată solicitării de ascultare, dacă apelul de raportare a progresului
reutilizează ID-ul de ascultare, dacă progresul conține un ID de abonament sau dacă
apelul nu returnează niciodată un rezultat. Ultima linie dintr-o urmă completă este adesea o eroare
pentru solicitarea `listen-2` deschisă, `-32000 Connection closed`: clientul a închis
conexiunea fără să încheie mai întâi acea ascultare.

Înregistratorul funcționează cu orice limbaj. Pune-l înaintea comenzii serverului
lansat de clientul tău:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Reîncearcă o scriere cu răspuns pierdut fără a o duplica

Transporturile din 2026-07-28 nu reiau o solicitare al cărei răspuns s-a pierdut. Dacă răspunsul nu
sosește, clientul nu poate decât să trimită din nou solicitarea, iar o reîncercare este o **solicitare
nouă, cu un ID JSON-RPC nou**. Protocolul nu-i poate spune clientului dacă
prima încercare a fost deja executată. Pentru o citire, nu e o problemă. Pentru o scriere, modificarea poate fi
aplicată de două ori.

`add_task` acceptă un `operation_key` opțional, cuprins între 8 și 128 de caractere. Clientul
creează o cheie pentru fiecare modificare pe care intenționează să o facă și trimite aceeași cheie la
fiecare reîncercare a modificării respective. Serverul înregistrează rezultatul pentru fiecare cheie. O
repetare returnează `Already applied: <original message>` și nu scrie și nici nu
publică din nou.

Testele simulează un răspuns pierdut: releul de înregistrare elimină primul
`add_task` răspuns, astfel încât clientul expiră după o secundă cu
`MCPError(-32001, "Request 'tools/call' timed out")`, iar SDK-ul trimite
`notifications/cancelled`. Scrierea a fost deja efectuată. Clientul încearcă din nou:

| Reîncercare | Tabla ulterior | Actualizări transmise | Răspunsul la reîncercare |
| --- | --- | --- | --- |
| Cu `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Fără cheie | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> SDK-ul Python comasează evenimentele identice pe care încă nu le-ai citit, așa că fluxul
> de ascultare a returnat un singur eveniment în **ambele** rulări, deși serverul a trimis două
> fără cheie. Tratează un eveniment ca pe un indiciu pentru a prelua din nou datele, nu ca pe un jurnal de modificări.
> Numără modificările din date sau din traficul transmis, niciodată din evenimentele returnate.

Acestea sunt practici de inginerie, nu reguli ale protocolului:

- Reîncearcă după expirarea timpului sau pierderea conexiunii folosind aceeași cheie. Nu reîncerca în tăcere
  erorile de autentificare sau autorizare. Un rezultat al instrumentului cu
  `isError: true` înseamnă că apelul a fost executat; nu-l reîncerca orbește.
- Anularea este o solicitare, nu o garanție. Serverul poate termina scrierea
  înainte să primească `notifications/cancelled`.
- Această tablă are un singur utilizator, deci cheile sale sunt valabile la nivelul întregii table. Un serviciu real definește domeniul cheilor
  în funcție de apelant și instrument, le expiră după o perioadă de păstrare și
  stochează fiecare cheie în aceeași tranzacție cu scrierea.

## Gestionează toate modurile în care se poate încheia un flux

Evenimentele nu sunt niciodată retransmise, așa că orice încheiere duce la aceeași recuperare: reconectează-te la flux
apoi preia din nou datele de care depinzi, ocolind copia din cache. Singura
diferență este modul în care afli că fluxul s-a încheiat.

| Cum se încheie | Ce face SDK-ul Python | Ce faci tu |
| --- | --- | --- |
| Închidere normală: serverul trimite un `complete` rezultat | Bucla `async for` se încheie normal | Reconectează-te când ești gata, apoi preia din nou datele |
| Flux întrerupt: conexiunea eșuează fără rezultat | Bucla generează `SubscriptionLost` | Reconectează-te dacă este necesar, ascultă din nou, apoi preia din nou datele |
| Codul tău iese din blocul `async with` de context | SDK-ul anulează `subscriptions/listen` solicitarea | Nimic, dacă nu mai ai nevoie de evenimente |
| Peste 1.024 de evenimente necitite | SDK-ul încheie fluxul ca pierdut și generează `SubscriptionLost` | Citește evenimentele prompt; reconectează-te la flux și preia din nou datele |

Nu apela repetat `listen()` pe un client deconectat. Testul pentru
[conexiune întreruptă](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) demonstrează
secvența de recuperare:

1. Observă `SubscriptionLost` când ieșirea de transport a serverului se închide fără
   un rezultat `subscriptions/listen` final.
2. Părăsește contextele vechi ale abonamentului și clientului, pentru a curăța sarcinile asociate.
3. Deschide un **transport și client noi**. Un cache de răspunsuri partajat poate conține în continuare o tablă
   care pare actualizată, dar este învechită; reconectarea nu o actualizează.
4. Trimite din nou `subscriptions/listen` și verifică noua confirmare și filtrul.
5. Citește tabla folosind `cache_mode="refresh"` pentru a reconcilia modificările ratate.
6. Gestionează evenimentele ulterioare în mod normal. SDK-ul elimină intrarea corespunzătoare înainte
   să-ți transmită fiecare eveniment, așa că aceste citiri nu au nevoie de `refresh`.

Testul păstrează tabla în memorie în timp ce înlocuiește conexiunea. Închide
un transport SDK de tip flux de memorie pentru a produce EOF, în loc să injecteze
`SubscriptionLost` sau să apeleze instrumentul de închidere normală a primului flux.
Apoi face o modificare cât timp conexiunea este întreruptă, demonstrează că niciun eveniment ratat nu este
retransmis și primește o actualizare nouă după recuperare. Acesta este un test determinist de pierdere a
transportului, nu un test de eșec TCP sau de repornire a subprocesului.

O buclă de recuperare pentru producție ar trebui să raporteze deconectarea, să aplice o
întârziere progresivă limitată cu variație aleatorie și să respecte anularea. Nu reîncerca în tăcere erorile de autentificare
sau autorizare. Revalidează contextul de autorizare înainte să reutilizezi
un cache partajat; [partiționarea cache-ului](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
rămâne necesară și după reconectare.

> [!TIP]
> Preia din nou datele *după ce* noul flux este confirmat, nu înainte. Altfel, o modificare făcută
> între preluarea datelor și confirmare ar putea fi ratată.

## Înțelege serverul

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) folosește API-ul de nivel inferior `Server` pentru a putea
păstra o referință la handlerul său de ascultare:

- `InMemorySubscriptionBus` transportă evenimente în cadrul unui singur proces. `add_task`
  publică `ResourceUpdated(uri="board://tasks")` pe acesta după modificarea
  tablei.
- `ListenHandler(bus)` gestionează `subscriptions/listen`. Trimite
  confirmarea, filtrează evenimentele pentru fiecare flux și atașează fiecărui cadru
  ID-ul abonamentului. `drain_subscriptions` apelează metoda sa `close()` , care
  inițiază închiderea normală a fiecărui flux fără să aștepte încheierea acestora.
- Rezultatul panoului are `ttlMs: 60000`. Evenimentele de actualizare livrate elimină
  copia clientului înainte de expirare, însă evenimentele ratate nu o pot elimina. Reîmprospătați după ce vă abonați din nou.

`MCPServer` creează pentru dvs. un bus și un handler. Publicați dintr-un instrument folosind
`await ctx.notify_resource_updated(uri)` sau
`await ctx.notify_tools_changed()`. Transmiteți `subscriptions=False` pentru a dezactiva
`subscriptions/listen` dezactivarea.

Panoul și bus-ul sunt păstrate în memorie: repornirea subprocessului exemplului pierde
sarcinile. Folosiți stocarea persistentă a aplicației dacă trebuie să recuperați starea după o
repornire a serverului; reconectarea singură nu face datele persistente.

Un bus păstrat în memorie ajunge doar la clienții conectați la același proces. Dacă
rulați mai multe replici în spatele unui balansator de sarcină, transmiteți `MCPServer` sau
`ListenHandler` un `SubscriptionBus` susținut de un serviciu pub-sub partajat
astfel încât fiecare replică să primească fiecare eveniment.

## Verificați comportamentul

Din [`solution/python`](solution/python/README.md), executați cele 14 teste din
`test_subscriptions.py`. Acestea folosesc clienți SDK reali și verifică următoarele:

- Confirmarea conține un ID de abonare și filtrul solicitat.
- Un eveniment de actualizare elimină panoul din cache, astfel încât următoarea citire ajunge la server.
- Fără un abonament, panoul din cache rămâne învechit până când expiră TTL-ul
  sau îl reîmprospătați.
- Un eveniment ajunge doar la fluxurile al căror filtru se potrivește cu acesta.
- O închidere elegantă oprește bucla fără eroare; o a doua ascultare primește un ID
  nou, iar reîncărcarea returnează modificarea ratată.
- O închidere EOF a transportului generează `SubscriptionLost`. Un client și un transport noi
  se abonează din nou cu un ID nou, reîmprospătează panoul încă păstrat în cache, nu primesc reluarea
  evenimentelor ratate și primesc în mod normal actualizările ulterioare.
- Progresul de la `import_tasks` conține tokenul de progres al apelului și niciun
  ID de abonare, în timp ce evenimentul de modificare ajunge pe fluxul de ascultare.
- O reîncercare după pierderea unui răspuns folosește un ID JSON-RPC nou. Cu o cheie de operațiune,
  panoul conține o singură sarcină, iar pe fir se transmite o singură actualizare. Fără o cheie, panoul
  conține două sarcini, iar pe fir se transmit două actualizări.
- Verificatorul trasei respinge o actualizare necorelată, un progres care conține un
  ID de abonare și o solicitare care declară `2025-11-25`.
- `add_task` respinge un titlu necompletat și o cheie de operațiune mai scurtă de opt
  caractere; `import_tasks` respinge un lot gol.
- Clientul documentat afișează rezultatul prezentat mai sus, iar trasarea stdio înregistrată
  trece verificarea.

## Ce înlocuiește aceasta

`subscriptions/listen` înlocuiește `resources/subscribe`,
`resources/unsubscribe`, precum și fluxul de evenimente HTTP GET independent. În HTTP,
fiecare solicitare de ascultare primește propriul flux de răspuns, iar clientul îl anulează
închizându-l. Într-o conexiune care a negociat o versiune anterioară a protocolului,
SDK-ul Python generează `ListenNotSupportedError` și vă îndrumă către API-ul
`subscribe_resource()` mai vechi. Consultați
[jurnalul de modificări din 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
și [ce s-a schimbat în 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Proveniența sursei

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`, și
  `src/mcp/server/mcpserver/context.py`.
- Testul pentru pierderea transportului folosește
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [specificația abonamentelor](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Reveniți la [traseul de învățare al modulului](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->