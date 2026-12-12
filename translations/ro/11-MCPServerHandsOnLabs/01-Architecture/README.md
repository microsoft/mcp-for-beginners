# Concepte de arhitectură de bază

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
Aceasta este o lecție de arhitectură pentru [aplicația partajată](../solution/README.md),
nu un al doilea server autonom.
Alocați 45–90 de minute, fără a include configurarea și descărcările. Citiți mai întâi
[introducerea](../00-Introduction/README.md) ; exercițiul offline
necesită și [configurarea soluției](../solution/README.md#run-without-external-services).

## Obiective de învățare

- Analizați straturile de protocol, de business, de date și de infrastructură.
- Explicați responsabilitatea fiecărei componente.
- Proiectați o schemă relațională multi-locatar.
- Implementați gestionarea pool-urilor și a duratei de viață a resurselor.
- Aplicați modele de tratare a erorilor și de înregistrare în jurnal.
- Evaluați compromisurile arhitecturale.

## Urmăriți graful dependențelor

| Fișier | Responsabilitate | Consultați-l pentru |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, instrumente, verificări ale principalului, MRTR | Limitele cererilor |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Setări, protocoale pentru depozit și generatorul de vectori, adaptoare reale | Durata de viață a resurselor și SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Tabelele de retail, chei, RLS și indexuri | Integritatea datelor |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Client oficial, descoperire și apeluri explicite | Fluxul protocolului pe partea gazdei |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Ingestia de vectori, rezervată operatorului | Separarea autorității de citire de cea de scriere |

`create_server(repository, embedder, principal)` combină SDK-ul oficial cu
dependențe externe injectate. În producție, adaptoarele reale sunt construite în
`dependencies`; testele construiesc substitute în pachetul de teste. Nu există o variabilă de mediu de producție
care să dezactiveze securitatea sau să înlocuiască baza de date cu date fictive.

La pornire, aplicația de producție deschide un pool și un client HTTP, pe care le închide la
oprire. Fiecare operație cu baza de date își obține propria conexiune și tranzacție.
Nu păstrați o conexiune împrumutată, selecția magazinului sau un token bearer într-un obiect global de proces de tip
„utilizator curent”.

## Separați durata de viață a transportului de autoritate

Cererile MCP 2026-07-28 sunt autonome. Reutilizarea unei conexiuni HTTP sau a unui flux stdio
nu autentifică o operație nouă. Principalul procesului local este
stabilit de operatorul de încredere, în timp ce fiecare apel de instrument furnizează magazinul și
parametrii interogării.

Pentru operarea de la distanță cu mai mulți utilizatori, derivați un principal dintr-un token validat la
**fiecare cerere HTTP**, apoi folosiți principalul limitat la acea cerere în aceeași
limită a serviciului. Nu faceți principalul `ALLOWED_STORES` controlat de client și nu folosiți un antet redirecționat
drept identitate fără un contract protejat și autentificat pentru gateway.

Nu este necesar niciun identificator de aplicație comun mai multor apeluri pentru aceste interogări cu domeniu limitat. Dacă
adăugați paginare sau o sarcină de raportare, faceți identificatorul explicit, opac, cu durată de viață scurtă,
revocabil și asociat apelantului autentificat, locatarului, operației și
argumentelor normalizate. Reautorizați fiecare căutare. Un identificator nu este o acreditare
bearer și nici o permisiune de a schimba magazinul.

## Proiectați stratul bazei de date

Fiecare tabel deținut de un locatar include `store_id`. Cheile străine compuse împiedică
un element de linie dintr-un magazin să facă referire la produsul sau vânzarea altui magazin.
Interogările includ un predicat explicit pentru magazin **și** folosesc RLS ca strat suplimentar de apărare.

`PostgresRepository.connection` deschide `transaction(readonly=True)` și apelează
`set_config('app.store_id', $1, true)`. Valoarea `true` face contextul
local tranzacției. Commit-ul, rollback-ul și anularea trebuie toate să elibereze
conexiunea fără a lăsa magazinul apelantului următor atașat.

Rolul de execuție nu este proprietarul unui tabel, superutilizator sau `BYPASSRLS` rol. Are doar privilegii
SELECT. Pool-ul limitează la cinci numărul conexiunilor concurente și
impune un timeout de comandă de zece/secunde pentru instrucțiuni. Acestea sunt limite de exemplu,
nu recomandări universale de dimensionare.

## Alegeți erori și telemetrie utile

Erorile așteptate de intrare, autorizare și dependență devin erori ale instrumentului,
nu rapoarte de succes goale. Detaliile bazei de date/și ale furnizorului rămân în diagnosticele operatorului
doar sub forma unor tipuri de eșec sanitizate. Numele instrumentelor și timpul scurs sunt
etichete operaționale sigure; solicitările brute, valorile SQL, tokenurile și rândurile clienților
nu sunt.

Instrumentul de raportare scrie un număr de rânduri sanitizat în stderr prin modulul Python
`logging` modulul. Nu trimite notificări de jurnal MCP: înregistrarea în jurnal la nivel de protocol
(`logging/setLevel`, `notifications/message`) este depreciată în 2026-07-28, așa că
exemplul nu depinde de funcția ajutătoare depreciată pentru jurnal din SDK. O cerere care
furnizează cheia de `io.modelcontextprotocol/logLevel` metadate tot nu primește nicio notificare de jurnal la nivel de
protocol. Jurnalele operatorului rămân pe stderr, astfel încât stdout să rămână MCP
JSON-RPC.

## Exercițiu

Rulați [suita offline](../solution/README.md#run-without-external-services).
Urmăriți în codul sursă și în teste un raport reușit și o eroare a bazei de date.
Apoi schițați propria limită între straturi pentru un principal autentificat de la distanță cu token,
fără a modifica interfața depozitului.

Comparați o arhitectură RLS cu schemă partajată și baze de date separate pentru fiecare locatar. Discutați
numărul de conexiuni, migrările, recuperarea copiilor de rezervă, greșelile operatorilor și
raza de impact. Explicați de ce forțarea scanărilor de index sau mărirea unui pool fără măsurători
poate înrăutăți performanța.

Verificați-vă răspunsul: o setare a magazinului locală tranzacției expiră la încheierea tranzacției,
în timp ce pool-ul poate reutiliza conexiunea. O bază de date separată pentru fiecare locatar oferă
o limită de izolare diferită, dar adaugă muncă de configurare și migrare.

## Ce ați învățat

Partajați infrastructura, nu autoritatea implicită asupra utilizatorilor.
[Anterior: introducere](../00-Introduction/README.md) |
[Următorul: securitate și multi-locatar](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->