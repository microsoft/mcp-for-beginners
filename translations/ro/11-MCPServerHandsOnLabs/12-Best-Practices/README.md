# Cele mai bune practici și optimizare

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
Finalizați [soluția comună](../solution/README.md) înainte de proiectul final.
Rezervați 45–90 de minute, fără a include configurarea și furnizarea resurselor. Revedeți
mai întâi laboratoarele precedente. Sarcinile de regăsire live, de baze de date, de împachetare și cele cloud necesită
dependențele opționale corespunzătoare.

## Obiective de învățare

- Aplică optimizări de performanță bazate pe măsurători.
- Întărește măsurile de securitate la nivelul aplicației, identității, rețelei și bazei de date.
- Proiectează modele scalabile de implementare.
- Stabilește proceduri de monitorizare, întreținere și recuperare.
- Controlează costurile fără a ascunde defecțiunile.
- Contribuie cu îmbunătățiri reproductibile comunității MCP.

## Optimizează pe baza dovezilor

Păstrează intacte limitele interogărilor denumite și ale tenantului în timpul optimizării. Începe cu
planurile de interogare, timpul de așteptare în pool și latența furnizorului, pe un set de date cunoscut. Păstrează rezultate exacte
și izolarea tenantului când compari o modificare de index, cache sau clasare.

Nu dezactivați scanările secvențiale la nivel global, nu setați parametri privilegiați ai serverului
pentru conexiunile obișnuite din pool și nu măriți limitele pool-ului doar pe baza numărului de procesoare. Luați în calcul
fiecare replică, proces de ingestie, sarcină de mentenanță și cotă din sistemele din aval.
Expirarea timpului și anularea trebuie să anuleze tranzacția și să elibereze conexiunile.

Memorarea în cache adaugă o nouă graniță a datelor. Cheiați rezultatele după locatar și, pentru autorizare, în funcție de
identitate/versiunea politicii, argumentele interogării și modelul/și versiunea corpusului, după caz.
Limitați dimensiunea și durata de viață a cache-ului. Revocarea și actualizările datelor necesită invalidare.
Aplicația educațională evită intenționat un cache global la nivel de proces pentru/vectorizarea rezultatelor,
astfel încât niciun cache ascuns să nu poată divulga rezultatele unui depozit către altul.

## Păstrați intact modelul de securitate

Examinați [laboratorul de securitate](../02-Security/README.md) înainte de a expune orice rețea
endpoint. O listă de verificare pentru producție include metadatele OAuth actuale/PKCE/resursă
indicatori, validarea exactă a răspunsului emitentului, verificări ale audienței, fără token
passthrough, Host/Origin/protecție DNS, privilegiul minim, SQL parametrizat,
chei sigure pentru chiriași și teste negative RLS reale.

Niciun model/argument de instrument nu acordă acces la stocare. Un identificator de continuare trebuie să fie
explicit, legat de apelant, cu domeniul de aplicare delimitat, cu expirare și revocabil, iar autorizarea
să fie reverificată la fiecare utilizare. Nu transforma niciodată requestState, descoperirea, o setare a bazei de date,
sau o conexiune persistentă într-un credential de identitate.

Păstrați separate identitățile pentru execuție, ingestie, migrare, backup și implementare.
Rotiți acreditările folosind fluxul de lucru aprobat pentru operatori și verificați dacă vechile
acreditări/nu mai funcționează. Nu rotiți acreditări reale și nu slăbiți
setările de securitate ca parte a comenzii implicite de testare a unui tutorial.

## Planifică operațiuni fiabile

Promovați artefacte imuabile împreună cu revizia sursă, rezolvarea dependențelor,
dovezile testelor executate și lacunele cunoscute. Verificați din nou comportamentul protocolului după actualizările SDK
: descoperirea, tipurile de rezultate obligatorii, erorile de versiune, MRTR și metadatele cererii
constituie un comportament observabil, nu o bifă pentru versiunea pachetului.

Mențineți un ghid testat de backup/restaurare, un plan de failover, un artefact de rollback,
un responsabil de gardă, o politică de retenție și o politică de reîncercare cu limite. Alocați buget pentru jurnale,
stocarea bazei de date/indexuri, embeddinguri, rețelistică și capacitate neutilizată. Un furnizor
O eroare nu justifică returnarea unor embeddinguri inventate sau declararea unui rezultat gol drept
reușit.

Implementarea în cloud, interoperabilitatea gazdei și obiectivele privind nivelul serviciilor necesită
verificări în mediul corespunzător.

## Evaluare finală

| Sarcină | Dovezi de acceptare |
| --- | --- |
| Lansați clientul oficial | Descoperirea curentă plus un raport structurat cu totalurile așteptate ale datelor inițiale |
| Demonstrați MRTR | Rundă de întrebări fără operațiuni asupra bazei de date; rezultate pentru acceptare și anulare |
| Respingeți un magazin neautorizat | Niciun apel către repository/apel către provider și o eroare explicită |
| Verificați asocierea SQL/context | Teste de contract offline plus un test RLS real cu un pool cu o singură conexiune |
| Comparați recuperarea | rezultate semantice autorizate/rezultate hibride și un set de relevanță măsurat folosind embeddings reale |
| Ajustați o interogare | Înainte/planuri ulterioare, aceeași corectitudine, date realiste privind latența |
| Împachetați aplicația | Conținutul imaginii verificat, runtime fără root, fără acreditări încorporate |
| Proiectați implementarea la distanță | Token testat/Origin/limita dintre tenanturi înainte de expunerea ingressului |
| Exersați operațiunile | Rezultatul restaurării, criteriile de rollback, responsabilul pentru alerte și telemetrie cu date redactate |

Finalizează fiecare verificare aplicabilă înainte de a considera proiectul capstone complet.
Trecerea doar a suitei offline nu stabilește comportamentul bazei de date live/în cloud
sau pregătirea pentru producție.

## Contribuiți în mod responsabil

Deschideți modificările cu o reproducere minimă, versiunea curentă a SDK-ului/revizia specificației, explicite
comenzi de test și sursa fiecărui exemplu. Folosiți ghidul de contribuție al depozitului
[ghidul de contribuție](../../CONTRIBUTING.md) și
[politica de securitate](../../SECURITY.md) pentru canalul de raportare adecvat.

Pentru dezvoltări ulterioare, adăugați un raport de afaceri cu domeniu bine definit sau evaluați o altă
strategie de recuperare. Nu extindeți serverul pentru a permite SQL arbitrar doar pentru a face
demonstrația mai flexibilă.

## Ce ai învățat

Parcursul complet combină mecanismele MCP actuale, autoritatea explicită și un model coerent de
bază de date, adaptoare reale de regăsire și operațiuni bazate pe dovezi.
[Anterior: monitorizare](../11-Monitoring/README.md) |
[Următorul: modulul 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->