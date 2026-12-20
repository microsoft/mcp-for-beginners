# Cele mai bune practici și optimizare

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosește CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
Finalizează [soluția partajată](../solution/README.md) înainte de proiectul final.
Rezervă 45–90 de minute, fără a include configurarea și pregătirea infrastructurii. Consultă laboratoarele precedente
mai întâi. Sarcinile practice de regăsire live, baze de date, împachetare și cloud necesită
dependențele opționale corespunzătoare.

## Obiective de învățare

- Aplicați optimizări de performanță bazate pe măsurători.
- Întăriți limitele de securitate ale aplicației, identității, rețelei și bazei de date.
- Proiectați modele scalabile de implementare.
- Stabiliți proceduri de monitorizare, întreținere și recuperare.
- Controlați costurile fără a ascunde defecțiunile.
- Contribuiți cu îmbunătățiri reproductibile comunității MCP.

## Optimizează pe baza dovezilor

Păstrați intacte limitele interogărilor denumite și ale tenantului în timpul ajustării. Începeți cu
planurile de interogare, timpul de așteptare în pool și latența furnizorului pe un set de date cunoscut. Păstrați exact
rezultatele și izolarea tenantului atunci când comparați o modificare a indexului, a cache-ului sau a clasamentului.

Nu dezactivați scanările secvențiale la nivel global, nu setați parametri privilegiați ai serverului pentru
conexiunile obișnuite din pool și nu măriți limitele pool-ului doar în funcție de numărul de procesoare. Luați în calcul
fiecare replică, proces de ingestie, sarcină de mentenanță și cotă din sistemele din aval.
Expirarea timpului și anularea trebuie să anuleze tranzacția și să elibereze conexiunile.

Memorarea în cache adaugă o nouă limită de date. Cheia rezultatelor după tenant și informații relevante pentru autorizare:
identitate/versiune de politică, argumente de interogare și model/versiunea corpusului, după caz.
Limitați dimensiunea și durata de viață a cache-ului. Revocarea și actualizările datelor necesită invalidare.
Aplicația didactică evită în mod intenționat un cache global la nivel de proces pentru rezultate/de embeddinguri,
astfel încât niciun cache ascuns să nu poată scurge rezultatele unui depozit de date către altul.

## Păstrați intact modelul de securitate

Consultați [laboratorul de securitate](../02-Security/README.md) înainte de a expune orice rețea
endpoint. O listă de verificare pentru producție include metadatele OAuth actuale/PKCE/indicatori de resurse
validarea exactă a răspunsului emitentului, verificări ale audienței, fără transmiterea mai departe a tokenului
transmitere mai departe, Host/Origin/protecție DNS, privilegiul minim, SQL parametrizat,
chei sigure la nivel de tenant și teste negative reale pentru RLS.

Niciun model/argument de instrument nu acordă acces la stocare. Un identificator de continuare trebuie să fie
explicit, legat de apelant, cu domeniu de aplicare, cu expirare și revocabil, cu autorizarea
verificată din nou la fiecare utilizare. Nu transformați niciodată requestState, descoperirea, o setare a bazei de date,
sau o conexiune persistentă într-un credențial de identitate.

Păstrați separate identitățile pentru execuție, ingestie, migrare, backup și implementare.
Rotiți acreditările folosind fluxul de lucru aprobat pentru operatori și verificați dacă vechile
referințe la acreditări/nu mai funcționează. Nu rotiți acreditările reale și nu slăbiți
setările de securitate ca parte a comenzii de testare implicite dintr-un tutorial.

## Planificați operațiuni fiabile

Promovați artefacte imuabile împreună cu revizia sursă, rezolvarea dependențelor,
dovezile testelor executate și lacunele cunoscute. Verificați din nou comportamentul protocolului după actualizările SDK
: descoperirea, tipurile de rezultate obligatorii, erorile de versiune, MRTR și metadatele cererii
sunt comportamente observabile, nu o bifă pentru versiunea pachetului.

Mențineți o procedură testată de backup/restaurare, plan de failover, artefact de rollback,
responsabil de gardă, politică de păstrare și politică de reîncercare cu limite. Bugetați pentru jurnale,
stocarea bazei de date/indexuri, embeddings, rețea și capacitate inactivă. O
eroare a furnizorului nu permite returnarea unor embeddings inventate sau susținerea că un rezultat gol
este un rezultat reușit.

Implementarea în cloud, interoperabilitatea gazdelor și obiectivele la nivel de serviciu necesită
verificări în mediul corespunzător.

## Evaluare integratoare finală

| Sarcină | Dovezi de acceptare |
| --- | --- |
| Lansați clientul oficial | Descoperirea curentă plus un raport structurat cu totalurile așteptate ale datelor inițiale |
| Demonstrați MRTR | Rundă de întrebări fără operațiuni asupra bazei de date; rezultate de acceptare și anulare |
| Respingeți un magazin neautorizat | Fără repository/apel la furnizor și o eroare explicită |
| Verificați legarea SQL/contextul | Teste de contract offline plus un test RLS real cu un pool de o singură conexiune |
| Comparați recuperarea | semantică autorizată/rezultate hibride și un set de relevanță măsurat folosind embeddings reale |
| Optimizați o interogare | Înainte/planuri ulterioare, aceeași corectitudine, date de latență realiste |
| Împachetați aplicația | Conținutul imaginii verificat, execuție fără privilegii de root, fără acreditări încorporate |
| Proiectați implementarea la distanță | Token testat/Origine/limita dintre locatari înainte de expunerea la ingress |
| Exersați operațiunile | Rezultatul restaurării, criterii de revenire, responsabil pentru alerte și telemetrie cu date sensibile redactate |

Finalizează fiecare verificare aplicabilă înainte de a considera proiectul finalizat.
Trecerea doar a suitei offline nu demonstrează comportamentul bazei de date live/comportamentul în cloud
sau pregătirea pentru producție.

## Contribuiți în mod responsabil

Deschideți modificările cu o reproducere minimă, SDK-ul curent/revizia specificației, explicite
comenzi de testare și sursa fiecărui exemplu. Folosiți ghidul de
[contribuții](../../CONTRIBUTING.md) și
[politica de securitate](../../SECURITY.md) pentru canalul de raportare adecvat.

Pentru lucrări ulterioare, adăugați un raport de afaceri cu domeniu bine delimitat sau evaluați o altă
strategie de regăsire. Nu extindeți serverul pentru a accepta SQL arbitrar doar pentru a face
demonstrația mai flexibilă.

## Ce ai învățat

Întregul parcurs combină mecanismele MCP actuale, autoritatea explicită și un model coerent de
bază de date, adaptoare reale de recuperare și operațiuni bazate pe dovezi.
[Anterior: monitorizare](../11-Monitoring/README.md) |
[Următorul: modulul 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->