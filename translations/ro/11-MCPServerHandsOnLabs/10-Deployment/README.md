# Strategii de implementare

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilizați CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
Această etapă împachetează [aplicația locală partajată](../solution/README.md)apoi
definește un exercițiu separat de acceptare a implementării la distanță.
Alocați 45–90 de minute, fără a include configurarea și pregătirea resurselor. Citiți
[testarea](../08-Testing/README.md) mai întâi. Construirea imaginii opționale necesită
Docker; accesul real la baza de date necesită laboratorul 04. Implementarea la distanță este un exercițiu de proiectare
care necesită implementare suplimentară și resurse Azure aprobate.

## Obiective de învățare

- Împachetați serverul folosind o compilare de container în mai multe etape.
- Planificați implementarea în Azure Container Apps cu rețelistică securizată.
- Configurați disponibilitatea și recuperarea PostgreSQL.
- Proiectați pipeline-uri de implementare și porți de promovare.
- Scalați pe baza limitelor de resurse măsurate.
- Monitorizați implementările și exersați revenirea la versiunea anterioară.

## Împachetați aplicația stdio

Citiți [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) și
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Compilarea utilizează CPython 3.13.17,
instalează dependențele directe fixate într-un mediu virtual în etapa de compilare
și copiază numai codul sursă necesar la rulare în imaginea finală, fără privilegii root. Exclude `.env`,
fișierele de testare, cache-urile și mediul virtual local.

De la `solution`, pe o mașină pe care ați ales să instalați Docker:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

A doua comandă este un proces stdio care așteaptă un client MCP. Nu
publică un port și nu creează un serviciu HTTP. Solicitați unei gazde compatibile să-l lanseze
`docker run --rm --interactive` cu transmiterea variabilelor de mediu sau trimiteți-i cereri
printr-un client de testare. Nu utilizați un pseudo-TTY, care poate corupe încadrarea stdio.

Ruta către baza de date trebuie să fie accesibilă **din container**; containerul nu este ascultătorul PostgreSQL al gazdei. Utilizați o conexiune privată aprobată
`localhost` și o configurație TLS adecvată. Nu expuneți o bază de date partajată pe
toate interfețele doar pentru a face exemplul să se conecteze.
Instrumentele pentru

vânzări/schemă/verificarea stării nu necesită acreditări de la furnizor. Căutarea în container
necesită, în plus, o acreditare Entra aprobată, neinteractivă sau o
identitate gestionată pe o gazdă adecvată. Autentificarea Azure CLI de pe gazda unui dezvoltator
nu este disponibilă automat în imagine. Nu încorporați niciodată acreditări în straturile imaginii.

Compilați, rulați și scanați containerul în mediul dvs. Un Dockerfile valid
sintactic nu demonstrează că imaginea de bază, pachetele wheel binare sau rețeaua containerului
vor funcționa pe orice platformă.

## Proiectați o implementare la distanță în Container Apps

Azure Container Apps se așteaptă la o sarcină de lucru cu un listener de intrare; un proces stdio/nu este un server de rețea. Nu implementați această imagine în spatele unei intrări publice și
nu o prezentați drept un punct final MCP funcțional.
Intrarea **este ruta prin care solicitările din rețea** ajung la un serviciu; un
listener **acceptă aceste solicitări pe un port.** Pentru exercițiul de extindere la distanță, implementați și testați mai întâi limita de autorizare HTTP

Utilizați aplicația HTTP stateless Streamable actuală a SDK-ului oficial, cu identitate limitată la fiecare solicitare.
[Păstrați metadatele de autorizare publice, conform cerințelor, protejați rutele instrumentelor](../02-Security/README.md#design-a-remote-http-authorization-boundary).
și validați Host
Origin la nivelul adecvat. Nu utilizați o conexiune
cu afinitate, un cookie de sesiune sau un tenant global la nivel de instanță pentru a transmite autoritatea./Pentru a
utiliza instrumentele Azure aprobate și un șablon de infrastructură revizuit:

Selectați abonamentul

1. intenționat/grupul de resurse, regiunea, rețeaua privată,
   registrul și bugetul. Revizuiți modificările propuse înainte de a crea resurse.
1. Compilați/și scanați o imagine pentru extensia HTTP autentificată; înregistrați
   digestul imuabil, rezolvarea dependențelor, revizia codului sursă și dovezile protocolului.
1. Furnizați PostgreSQL Flexible Server cu conectivitate privată și TLS,
   activați o versiune aprobată a extensiei pgvector și separați identitățile pentru furnizare,
   ingestie și rularea cu acces numai pentru citire.
1. Configurați identitatea gestionată pentru accesul la Azure OpenAI și referințe la secrete pentru
   orice acreditări rămase. Nu stocați șiruri de conexiune în controlul versiunilor.
1. Configurați listenerul Container Apps/portul țintă, politica explicită de intrare,
   expirările solicitărilor, limitele de resurse și metadatele serverului de autorizare.
1. Implementați într-un mediu de testare cu acces restricționat și executați teste pentru protocol, token,
   Origin/Host, izolarea tenantului, anulare și eșecuri ale dependențelor.
1. Promovați numai după ce aceste verificări sunt trecute; păstrați imaginea și/configurația
   anterioare pentru revenire. Eliminați resursele neutilizate ale exercițiului folosind procedura aprobată.

Acestea sunt sarcini ghidate de un operator, nu comenzi de furnizare executate și nici un șablon de infrastructură
pregătit pentru producție. Testele implicite ale laboratorului nu creează nicio resursă Azure și nicio
implementare facturabilă.

## Limitați scalarea și asigurați disponibilitatea

Dimensionați numărul total potențial de conexiuni ca fiind **numărul de replici înmulțit cu limita maximă a pool-ului**,
lăsând o marjă pentru administrare, migrări și ingestie. Scalați în funcție
de activitatea concurentă măsurată, timpul de așteptare în pool, latență și cota furnizorului, nu doar
de numărul de CPU-uri. Evitați furtunile de reîncercări după limitarea solicitărilor de către furnizor sau după o comutare a bazei de date.

Activați setările de disponibilitate ridicată PostgreSQL impuse de organizație (HA),
recuperarea la un moment anterior,
fereastra de întreținere și păstrarea copiilor de rezervă. Testați restaurarea și comutarea în caz de defecțiune pentru
nivelul de serviciu efectiv; disponibilitatea HA nu garantează corectitudinea aplicației. Tranzacțiile aplicației cu acces numai pentru citire necesită în continuare politici sigure de
reîncercare și
anulare.

## Definiți un pipeline de implementare

Utilizați CI pentru instalarea/și testarea aplicației, analizarea SQL/și a configurației, compilarea și scanarea imaginii. Păstrați implementarea într-o etapă protejată
cu aprobarea explicită a mediului, o identitate cu domeniu de aplicare restrâns și criterii de revenire la versiunea anterioară.
Nu transmiteți secrete protejate către lucrări care rulează cod care nu este de încredere.
După implementare, monitorizați rata erorilor instrumentelor, latența p95, timpul de așteptare în pool-ul bazei de date,

limitarea solicitărilor de către furnizor și refuzurile de acces din cauza izolării magazinului de date. Verificați din nou revizia protocolului
la punctul real de intrare; un test local al SDK-ului nu demonstrează comportamentul gateway-ului.
Exersați

## Redactați un raport de acceptare pentru o implementare de testare: revizia codului sursă, digestul imaginii,

setările serviciului, emitentul de autentificare
publicul/domeniile de acces, rolul bazei de date, limitele replicilor/și ale conexiunilor, testele negative executate, dovezile restaurării și responsabilul pentru revenire. Nu descrieți implementarea drept pregătită pentru producție până când verificările necesare nu au fost
finalizate.
Verificați-vă înțelegerea: imaginea furnizată folosește stdio și nu are un
listener HTTP. Doar o intrare publică nu o poate transforma într-un server MCP autentificat.

Opțional: executați același apel pe două replici reale
Executați același apel pe două replici reale

## 45–60 min

[pornește două procese de server separate în spatele unui proxy round-robin cu un](two-replicas/README.md) (magazin de date partajat. Reciclați o replică la mijlocul secvenței, reîncercați în siguranță folosind o)
cheie de operație, urmăriți o singură trasă W3C pe ambele replici și transformați numărările măsurate
în date pentru calcularea costurilor. Șablonul Azure Container Apps este opțional și
are un buget plafonat; verificările evaluate se execută local.
Ce ați învățat
Împachetarea, servirea în rețea, autentificarea și operarea în cloud sunt sarcini diferite.

## Anterior: integrarea VS Code

Următorul: monitorizarea
Monitorizare [Anterior: integrarea VS Code](../09-VS-Code/README.md) |
[Următorul: monitorizare](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->