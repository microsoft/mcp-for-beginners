# Concepte de arhitectură de bază

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
Aceasta este o lecție de arhitectură pentru [aplicația partajată](../solution/README.md),
nu un al doilea server autonom.
Alocați 45–90 de minute, fără a include configurarea și descărcările. Citiți
[introducerea](../00-Introduction/README.md) mai întâi; exercițiul offline
necesită și [configurarea soluției](../solution/README.md#run-without-external-services).

## Obiective de învățare

- Analizați straturile de protocol, logică de business, date și infrastructură.
- Explicați responsabilitatea fiecărei componente.
- Proiectați o schemă relațională multi-tenant.
- Implementați gestionarea pool-ului și a duratei de viață a resurselor.
- Aplicați tipare de gestionare a erorilor și de jurnalizare.
- Evaluați compromisurile arhitecturale.

## Urmăriți graful dependențelor

| Fișier | Responsabilitate | Consultați-l pentru |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, instrumente, verificări ale principalului, MRTR | Limitele cererilor |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Setări, protocoale pentru repository și embedder, adaptoare reale | Durata de viață a resurselor și SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Tabele pentru retail, chei, RLS și indexuri | Integritatea datelor |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Client oficial, descoperire și apeluri explicite | Fluxul de protocol pe partea gazdei |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Ingestie de embeddings, disponibilă doar operatorului | Separarea autorității de citire de cea de scriere |

`create_server(repository, embedder, principal)` combină SDK-ul oficial cu
dependențe externe injectate. În producție se construiesc adaptoare reale în
`dependencies`; testele construiesc obiecte false în pachetul de teste. Nu există o variabilă de mediu de producție
care să dezactiveze securitatea sau să înlocuiască baza de date cu date false.

La pornirea aplicației, pool-ul și clientul HTTP sunt deschise o singură dată și închise la
oprire. Fiecare operație de bază de date obține propria conexiune și tranzacție.
Nu păstrați o conexiune împrumutată, magazinul selectat sau un token bearer într-un obiect global de proces „utilizator curent”.
obiect global de proces „utilizator curent”.

## Separați durata de viață a transportului de autoritate

Cererile MCP 2026-07-28 sunt autonome. Reutilizarea unei conexiuni HTTP sau a unei conducte stdio
nu autentifică o operație nouă. Principalul procesului local este
stabilit de operatorul de încredere, în timp ce fiecare apel de instrument furnizează magazinul și
parametrii interogării.

Pentru operarea de la distanță cu mai mulți utilizatori, derivați un principal dintr-un token validat la
**fiecare cerere HTTP**, apoi folosiți principalul specific acelei cereri în aceeași limită a serviciului
. Nu îl faceți `ALLOWED_STORES` controlabil de client și nu folosiți un antet redirecționat
drept identitate în lipsa unui contract protejat și autentificat cu gateway-ul.

Pentru aceste interogări cu domeniu limitat nu este necesar un handle de aplicație partajat între apeluri. Dacă
adăugați paginare sau o sarcină de raportare, faceți handle-ul explicit, opac, cu durată scurtă de viață,
revocabil și legat de apelantul autentificat, tenant, operație și
argumentele normalizate. Reautorizați fiecare căutare. Un handle nu este o credențială
bearer și nici permisiunea de a schimba magazinul.

## Proiectați stratul bazei de date

Fiecare tabel asociat unui tenant include `store_id`. Cheile externe compozite împiedică
unui articol dintr-o linie de vânzare dintr-un magazin să facă referire la produsul sau vânzarea altui magazin.
Interogările includ un predicat explicit pentru magazin **și** folosesc RLS ca măsură suplimentară de apărare.

`PostgresRepository.connection` deschide `transaction(readonly=True)` și apelează
`set_config('app.store_id', $1, true)`. Ultimul `true` face contextul
local tranzacției. Confirmarea, anularea și întreruperea trebuie toate să elibereze
conexiunea fără a lăsa magazinul apelantului următor atașat.

Rolul de execuție nu este proprietarul unui tabel, superutilizator sau `BYPASSRLS` rol. Are doar privilegii de
SELECT. Pool-ul limitează la cinci numărul conexiunilor simultane și
impune un timeout de zece secunde pentru comanda/de tip statement. Acestea sunt limite orientative,
nu recomandări universale de dimensionare.

## Alegeți erori și telemetrie utile

Erorile previzibile de intrare, autorizare și dependență devin erori ale instrumentului,
nu rapoarte goale prezentate drept rezultate reușite. Detaliile bazei de date/sau ale furnizorului apar în diagnosticele operatorului doar ca tipuri de eșec igienizate. Numele instrumentelor și timpul scurs sunt
etichete operaționale sigure; solicitările brute, valorile SQL, tokenurile și rândurile clienților
nu sunt.
nu sunt.

Instrumentul de raportare scrie un număr de rânduri igienizat în stderr prin modulul Python
`logging` . Nu trimite notificări MCP de jurnalizare: jurnalizarea de protocol
(`logging/setLevel`, `notifications/message`) este depreciată în 2026-07-28, așa că
exemplul nu depinde de funcția de jurnalizare depreciată din SDK. O cerere care
furnizează cheia de `io.modelcontextprotocol/logLevel` metadate tot nu primește nicio notificare de jurnalizare a protocolului.
Jurnalele operatorului rămân în stderr, astfel încât stdout să conțină în continuare JSON-RPC MCP.
JSON-RPC MCP.

## Exercițiu

Rulați [suita offline](../solution/README.md#run-without-external-services).
Urmăriți în codul sursă și teste un raport reușit și o eroare de bază de date.
Apoi desenați propria limită între straturi pentru un principal de la distanță, autentificat prin token,
fără a schimba interfața repository-ului.

Comparați o arhitectură RLS cu o schemă partajată cu baze de date separate pentru fiecare tenant. Discutați
numărul de conexiuni, migrările, recuperarea copiilor de siguranță, greșelile operatorilor și raza de impact.
Explicați de ce forțarea scanărilor de index sau mărirea pool-ului fără măsurători
poate înrăutăți performanța.

Verificați răspunsul: o setare a magazinului locală tranzacției expiră odată cu tranzacția,
în timp ce pool-ul poate reutiliza conexiunea. O bază de date separată pentru fiecare tenant oferă
o limită de izolare diferită, dar implică muncă suplimentară pentru aprovizionare și migrare.

## Ce ați învățat

Partajați infrastructura, nu autoritatea implicită asupra utilizatorilor.
[Anterior: introducere](../00-Introduction/README.md) |
[Următorul: securitate și multi-tenancy](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->