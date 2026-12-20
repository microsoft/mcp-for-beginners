# Abonări și evenimente de modificare

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Învață să afli despre modificări în loc să le verifici periodic. Un client deschide un
`subscriptions/listen` flux, precizează ce modificări îl interesează și solicită din nou
datele doar când serverul raportează o modificare. Vei afla și ce să faci când
fluxul se încheie, deoarece evenimentele pe care le ratezi nu sunt redate niciodată.

Gândește-te la o abonare ca la o notificare de livrare. Nu verifici întruna
pragul ușii. Aștepți mesajul, apoi mergi să iei coletul. Dacă telefonul era
oprit, verifici pragul o singură dată după ce îl pornești din nou.

## Obiective de învățare

- Deschide un `subscriptions/listen` flux cu un filtru de notificări.
- Verifică filtrul confirmat și ID-ul abonării.
- Solicită din nou o resursă când sosește un `ResourceUpdated` eveniment și înțelege de ce
  SDK-ul elimină mai întâi copia din cache.
- Distinge o închidere normală de un flux întrerupt.
- Ascultă din nou și solicită datele din nou după încheierea oricărui flux.
- Distinge fluxul de ascultare de un apel separat care raportează progresul,
  folosind o urmă de trafic înregistrată.
- Reîncearcă o scriere al cărei răspuns s-a pierdut fără să o aplici de două ori, folosind o
  cheie de operație la nivelul aplicației.

## Cerințe preliminare

Parcurge [lecția despre client](../02-client/README.md) și
[cererile fără stare](../17-stateless-core/README.md).
[Laboratorul despre memorarea în cache](../../04-PracticalImplementation/caching/README.md) explică
`ttlMs` și `cache_mode`, pe care le folosește această lecție.

| Limbaj | Mediu de execuție | SDK fixat la versiune | Instrucțiuni |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Soluția Python](solution/python/README.md) |

Nu sunt necesare resurse cloud sau acreditări pentru modele. Laboratorul folosește doar transportul
stdio. Versiunile TypeScript și C# nu sunt implementate aici; absența lor
nu indică o limitare a SDK-ului.

## Cum funcționează o abonare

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

Clientul alege evenimentele dorite cu aceste câmpuri de filtrare. Toate sunt
opționale; dacă omiți unul, nu vei primi evenimentul respectiv.

| Câmpul filtrului | Evenimentul primit de client |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` pentru URI-urile enumerate |

Specificația [abonărilor](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
stabilește aceste reguli:

- Serverul **nu trebuie** să trimită un tip de notificare pe care clientul nu l-a solicitat.
- Serverul **trebuie** să trimită `notifications/subscriptions/acknowledged` mai întâi.
  Filtrul său este submulțimea pe care serverul a acceptat să o respecte. Clientul **ar trebui**
  să-l compare cu ceea ce a solicitat.
- Fiecare mesaj de pe flux conține
  `io.modelcontextprotocol/subscriptionId` în `_meta`. Valoarea sa este ID-ul JSON-RPC al
  cererii. Pe stdio, clienții `subscriptions/listen` îl
  **trebuie** să-l folosească pentru a asocia notificările cu abonarea lor.
- Un client **poate** avea mai multe abonări simultan.
- Un server care încheie singur o abonare **ar trebui** să răspundă cererii originale cu un
  `subscriptions/listen` rezultat. Aceasta este o închidere `complete` normală
  .
- Pe stdio, după reconectare, clientul **trebuie** să trimită
  `subscriptions/listen` din nou. Serverul nu păstrează starea abonării.

## Rulează laboratorul

Urmează instrucțiunile din [README-ul soluției Python](solution/python/README.md). Clientul
pornește serverul ca proces secundar, apoi:

1. Citește tabla goală.
2. Ascultă actualizările pentru `board://tasks`.
3. Adaugă o sarcină, așteaptă evenimentul și citește din nou tabla.
4. Apelează `import_tasks` cu un callback de progres, în timp ce fluxul de ascultare rămâne
   deschis. Progresul sosește odată cu apelul; un eveniment de modificare sosește pe
   fluxul de ascultare.
5. Apelează `drain_subscriptions`, ceea ce determină serverul să închidă normal toate fluxurile
   deschise, așa cum s-ar putea întâmpla în timpul unei implementări.
6. Adaugă o altă sarcină când nu ascultă nimeni.
7. Ascultă din nou, apoi citește tabla de două ori: o dată din cache și o dată
   folosind `cache_mode="refresh"`.

Rezultatul așteptat, cu spațiile albe reduse. Valoarea `revision` unei table este numărul de sarcini:
Acesta este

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

| Rezultatul | Ce arată |
| --- | --- |
| `honored` | Serverul a acceptat întregul filtru. Compară-l cu solicitarea ta. |
| `board_after_event` | Valoarea `ttlMs` tablei este de 60 de secunde, dar citirea a returnat date actualizate. SDK-ul a eliminat tabla din cache înainte de a-ți transmite evenimentul. |
| `import_progress` | `[done, total]` Perechile provin din `notifications/progress`. Ele aparțin `import_tasks` apelului, nu abonării. |
| `import_event` | Lotul a produs un eveniment de modificare pe fluxul de ascultare. |
| `first_stream_end` | Bucla s-a încheiat fără eroare, deci serverul a închis fluxul intenționat. |
| `cached_board_revision` | A patra sarcină a fost adăugată când nu asculta nimeni. Nu a sosit niciun eveniment, așa că în cache se află încă revizia 3. |
| `refetched_board` | Solicitarea din nou a datelor după reluarea ascultării returnează modificarea ratată. |

## Deosebește fluxul de ascultare de fluxul apelului

O abonare și un apel care raportează progresul sunt cereri separate și fiecare
are propriile mesaje. Nu le confunda:

| Ce vrei să afli | Solicită folosind | Mesajele conțin |
| --- | --- | --- |
| „Anunță-mă când se modifică tabla” | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, egal cu ID-ul cererii de ascultare |
| „Anunță-mă cum decurge această cerere” | Orice cerere cu `_meta.progressToken` | `params.progressToken`, egal cu tokenul trimis de acea cerere |

Înregistrează traficul real pentru a-l vedea. `--record` pornește serverul în spatele
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), un proxy stdio care
scrie câte un obiect JSON pentru fiecare mesaj:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Acest extras dintr-o rulare înregistrată arată cele două fluxuri intercalate pe aceeași
conexiune stdio, condensate la un singur rând per mesaj:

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

Verificatorul respinge urma dacă unei cereri, alta decât `server/discover` , îi lipsește
versiunea protocolului `2026-07-28`, dacă confirmarea nu conține un ID de abonare, dacă
o actualizare nu este corelată cu cererea de ascultare, dacă apelul care raportează progresul
reutilizează ID-ul de ascultare, dacă progresul conține un ID de abonare sau dacă
apelul nu returnează niciodată un rezultat. Ultima linie a unei urme complete este adesea o eroare
pentru cererea `listen-2` deschisă: `-32000 Connection closed`clientul a închis
conexiunea fără să încheie mai întâi acea ascultare.

Înregistratorul funcționează cu orice limbaj. Plasează-l în fața comenzii serverului
lansate de clientul tău:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Reîncearcă o scriere pierdută fără a o duplica

Transporturile din 2026-07-28 nu reiau un răspuns pierdut. Când un răspuns nu
sosește, clientul nu poate decât să trimită din nou cererea, iar o reîncercare este o cerere **nouă
cu un ID JSON-RPC nou**. Protocolul nu îi poate spune clientului dacă
prima încercare a fost deja executată. Pentru o citire, nu este o problemă. Pentru o scriere, poate
aplica modificarea de două ori.

`add_task` acceptă un `operation_key` opțional, format din 8 până la 128 de caractere.
Clientul creează o cheie pentru fiecare modificare pe care intenționează să o facă și trimite aceeași cheie la
fiecare reîncercare a acelei modificări. Serverul înregistrează rezultatul pentru fiecare cheie. O
repetare returnează `Already applied: <original message>` și nu scrie și nici nu
publică din nou.

Testele simulează un răspuns pierdut: releul de înregistrare elimină primul
`add_task` răspuns, așa că clientul expiră după o secundă cu
`MCPError(-32001, "Request 'tools/call' timed out")`, iar SDK-ul trimite
`notifications/cancelled`. Scrierea a avut deja loc. Apoi clientul reîncearcă:

| Reîncercare | Tabla după aceea | Actualizări transmise | Răspunsul reîncercării |
| --- | --- | --- | --- |
| Cu `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Fără cheie | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> SDK-ul Python combină evenimentele identice pe care încă nu le-ai citit, așa că fluxul de
> ascultare a furnizat un singur eveniment în **ambele** rulări, deși serverul a trimis două
> fără cheie. Tratează un eveniment ca pe un indiciu pentru a solicita din nou datele, nu ca pe un jurnal de modificări.
> Numără modificările din date sau din traficul transmis, niciodată din evenimentele furnizate.

Acestea sunt bune practici de inginerie, nu reguli ale protocolului:

- Reîncearcă după expirarea timpului de așteptare și după întreruperea conexiunii, folosind aceeași cheie. Nu reîncerca automat
  erorile de autentificare sau autorizare. Un rezultat al instrumentului cu
  `isError: true` înseamnă că apelul a fost executat; nu-l reîncerca orbește.
- Anularea este o solicitare, nu o garanție. Serverul poate finaliza scrierea
  înainte să o primească pe `notifications/cancelled`.
- Această tablă are un singur utilizator, așa că cheile sale sunt valabile pentru întreaga tablă. Un serviciu real atribuie
  cheile apelantului și instrumentului, le expiră după o perioadă de păstrare și
  stochează fiecare cheie în aceeași tranzacție cu scrierea.

## Gestionează toate modurile în care se poate încheia un flux

Evenimentele nu sunt redate niciodată, așa că orice încheiere duce la aceeași recuperare: ascultă
din nou, apoi solicită din nou orice date de care depinzi, ocolind copia din cache. Singura
diferență este felul în care afli că fluxul s-a încheiat.

| Cum se încheie | Ce face SDK-ul Python | Ce faci tu |
| --- | --- | --- |
| Închidere normală: serverul trimite un `complete` rezultat | Bucla `async for` se încheie normal | Ascultă din nou când ești gata, apoi solicită din nou datele |
| Flux întrerupt: conexiunea eșuează fără rezultat | Bucla generează `SubscriptionLost` | Reconectează-te dacă este necesar, ascultă din nou, apoi solicită din nou datele |
| Codul tău iese din blocul `async with` de context | SDK-ul anulează `subscriptions/listen` cererea | Nimic, cu excepția cazului în care încă ai nevoie de evenimente |
| Peste 1.024 de evenimente necitite | SDK-ul încheie fluxul ca pierdut și generează `SubscriptionLost` | Citește evenimentele fără întârziere; ascultă din nou și solicită din nou datele |

Nu apela în mod repetat `listen()` pe un client deconectat. Testul de
[conexiune întreruptă](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) demonstrează
secvența de recuperare:

1. Observă `SubscriptionLost` când ieșirea de transport a serverului se închide fără un
   rezultat `subscriptions/listen` final.
2. Ieși din vechile contexte de abonare și client pentru ca sarcinile lor să fie curățate.
3. Deschide un transport și un client **noi**. Un cache de răspunsuri partajat poate conține în continuare o tablă
   care pare actualizată, dar este învechită; reconectarea nu o actualizează.
4. Trimite `subscriptions/listen` din nou și verifică noua confirmare și noul filtru.
5. Citește tabla folosind `cache_mode="refresh"` pentru a reconcilia modificările ratate.
6. Gestionează evenimentele ulterioare în mod obișnuit. SDK-ul elimină intrarea corespunzătoare înainte
   să-ți transmită fiecare eveniment, așa că aceste citiri nu au nevoie de `refresh`.

Testul păstrează tabla în memorie în timp ce înlocuiește conexiunea. Închide
un transport SDK de tip flux de memorie pentru a produce EOF, în loc să injecteze
`SubscriptionLost` sau să apeleze instrumentul de închidere normală a primului flux.
Apoi face o modificare cât timp conexiunea este întreruptă, demonstrează că niciun eveniment ratat nu este
redat și primește o actualizare nouă după recuperare. Acesta este un test determinist de
pierdere a transportului, nu un test de eșec TCP sau de repornire a procesului secundar.

O buclă de recuperare pentru producție ar trebui să raporteze deconectarea, să aplice o
așteptare exponențială limitată, cu variație aleatorie, și să respecte anularea. Nu reîncerca în mod silențios erorile de autentificare
sau autorizare. Revalidează contextul de autorizare înainte de a reutiliza
un cache partajat; [partiționarea cache-ului](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
rămâne valabilă și după reconectare.

> [!TIP]
> Solicită din nou datele *după* confirmarea noului flux, nu înainte. Altfel, o modificare făcută
> între solicitarea din nou a datelor și confirmare ar fi ratată.

## Înțelege serverul

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) folosește nivelul inferior `Server` astfel încât să poată
păstra o referință la gestionarul său de ascultare:

- `InMemorySubscriptionBus` transportă evenimente în interiorul unui singur proces. `add_task`
  publică `ResourceUpdated(uri="board://tasks")` pe acesta după modificarea
  tablei.
- `ListenHandler(bus)` oferă `subscriptions/listen`. Trimite
  confirmarea, filtrează evenimentele pentru fiecare flux și marchează fiecare cadru cu
  ID-ul abonării. `drain_subscriptions` apelează metoda sa `close()` , care
  începe închiderea normală a fiecărui flux și nu așteaptă să se încheie.
- Rezultatul tabloului are `ttlMs: 60000`. Evenimentele de actualizare livrate elimină copia clientului din cache înainte de expirare, însă evenimentele pierdute nu pot face acest lucru. Reîmprospătați după ce ascultați din nou.
  înainte de expirare, însă evenimentele pierdute nu pot face acest lucru. Reîmprospătați după ce ascultați din nou.

`MCPServer` creează pentru dvs. un autobuz și un gestionar. Publicați dintr-un instrument cu
`await ctx.notify_resource_updated(uri)` sau
`await ctx.notify_tools_changed()`. Transmiteți `subscriptions=False` pentru a dezactiva
`subscriptions/listen` .

Tabloul și autobuzul sunt în memorie: repornirea subprocessului exemplului pierde
sarcinile. Folosiți stocarea persistentă a aplicației dacă trebuie să recuperați starea după o
repornire a serverului; simpla reconectare nu face datele persistente.

Un autobuz în memorie ajunge doar la clienții conectați la același proces. Dacă
rulați mai multe replici în spatele unui echilibrator de sarcină, transmiteți `MCPServer` sau
`ListenHandler` un `SubscriptionBus` susținut de un serviciu comun de publicare-abonare
astfel încât fiecare replică să primească fiecare eveniment.

## Verificați comportamentul

Din [`solution/python`](solution/python/README.md), rulați cele 14 teste din
`test_subscriptions.py`. Acestea folosesc clienți SDK reali și verifică faptul că:

- Confirmarea conține un ID de abonare și filtrul solicitat.
- Un eveniment de actualizare elimină tabloul din cache, astfel încât următoarea citire ajunge la server.
- Fără un abonament, tabloul din cache rămâne învechit până la expirarea TTL-ului
  sau până când îl reîmprospătați.
- Un eveniment ajunge doar la fluxurile al căror filtru se potrivește cu acesta.
- O închidere controlată încheie bucla fără eroare; a doua ascultare primește un ID
  nou, iar reîncărcarea returnează modificarea pierdută.
- Închiderea neașteptată a transportului ridică `SubscriptionLost`. Un client și un transport noi
  se abonează din nou cu un ID nou, reîmprospătează tabloul încă păstrat în cache, nu primesc redarea evenimentelor pierdute
  și primesc în mod normal actualizările ulterioare.
- Progresul de la `import_tasks` transmite jetonul de progres al apelului și nu transmite niciun
  ID de abonare, în timp ce evenimentul de modificare sosește pe fluxul de ascultare.
- O reîncercare după pierderea unui răspuns folosește un ID JSON-RPC nou. Cu o cheie de operație,
  tabloul conține o singură sarcină, iar pe fir este transmisă o singură actualizare. Fără o cheie,
  tabloul conține două sarcini, iar pe fir sunt transmise două actualizări.
- Verificatorul urmei respinge o actualizare necorelată, un progres care conține un
  ID de abonare și o solicitare care declară `2025-11-25`.
- `add_task` respinge un titlu gol și o cheie de operație mai scurtă de opt
  caractere; `import_tasks` respinge un lot gol.
- Clientul documentat afișează rezultatul prezentat mai devreme, iar urma sa
  stdio înregistrată trece verificarea.

## Ce înlocuiește aceasta

`subscriptions/listen` înlocuiește `resources/subscribe`,
`resources/unsubscribe`, precum și fluxul de evenimente HTTP GET autonom. Prin HTTP,
fiecare solicitare de ascultare primește propriul flux de răspuns, iar clientul îl anulează
închizându-l. Pe o conexiune care a negociat o versiune anterioară a protocolului,
SDK-ul Python ridică `ListenNotSupportedError` și vă îndrumă către API-ul mai vechi
`subscribe_resource()` . Consultați
[jurnalul de modificări din 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
și [ce s-a schimbat în 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Proveniența surselor

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`, și
  `src/mcp/server/mcpserver/context.py`.
- Testul pentru pierderea transportului folosește
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Specificația abonamentelor](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Reveniți la [traseul de învățare al modulului](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->