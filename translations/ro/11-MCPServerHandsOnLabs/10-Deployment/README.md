# Strategii de implementare

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
Această etapă împachetează [aplicația locală partajată](../solution/README.md), apoi
definește un exercițiu separat de acceptanță pentru implementarea la distanță.
Alocați 45–90 de minute, fără a include configurarea și alocarea resurselor. Citiți mai întâi
[testarea](../08-Testing/README.md) . Construirea imaginii opționale necesită
Docker; accesul real la baza de date necesită laboratorul 04. Implementarea la distanță este un exercițiu de proiectare
care necesită implementare suplimentară și resurse Azure aprobate.

## Obiective de învățare

- Împachetați serverul folosind o compilare de container în mai multe etape.
- Planificați implementarea în Azure Container Apps cu rețelistică securizată.
- Configurați disponibilitatea și recuperarea PostgreSQL.
- Proiectați conducte de implementare și porți de promovare.
- Scalați pe baza limitelor de resurse măsurate.
- Monitorizați implementările și exersați revenirea la versiunea anterioară.

## Împachetați aplicația stdio

Citiți [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) și
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Compilarea folosește CPython 3.13.17,
instalează dependențele directe fixate într-un mediu virtual din etapa de compilare,
și copiază doar codul sursă necesar la rulare în imaginea finală, non-root. Exclude `.env`,
fișierele de testare, cache-urile și mediul virtual local.

De la `solution`, pe o mașină pe care ați ales să instalați Docker:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

A doua comandă este un proces stdio care așteaptă un client MCP. Nu
publică un port și nu creează un serviciu HTTP. Lăsați o gazdă compatibilă să îl lanseze
`docker run --rm --interactive` cu transmiterea variabilelor de mediu sau trimiteți-i solicitări
printr-un client de testare. Nu folosiți un pseudo-TTY, deoarece poate corupe încadrarea stdio.

Ruta către baza de date trebuie să fie accesibilă **din container**; containerul
`localhost` nu este ascultătorul PostgreSQL al gazdei. Folosiți o conexiune privată aprobată
și o configurare TLS adecvată. Nu expuneți o bază de date partajată pe
toate interfețele doar pentru a face exemplul să se conecteze.

Instrumentele pentru schema/de/vânzări și pentru verificarea stării nu au nevoie de acreditări de furnizor. Căutarea în container
necesită suplimentar acreditări Entra aprobate, care funcționează fără interacțiune, sau o identitate gestionată pe o gazdă adecvată. Autentificarea Azure CLI de pe gazda unui dezvoltator
nu este disponibilă automat în imagine. Nu includeți niciodată acreditări în straturile imaginii.
Construiți, rulați și scanați containerul în mediul dvs. Un Dockerfile valid sintactic

nu demonstrează că imaginea de bază, pachetele binare wheel sau rețeaua containerului
funcționează pe toate platformele.
Proiectați o implementare la distanță în Container Apps

## Azure Container Apps se așteaptă la o încărcătură de lucru cu un ascultător de intrare

; un proces stdio/nu este un server de rețea. Nu implementați această imagine în spatele unei intrări publice și
nu o prezentați drept un punct final MCP funcțional.
Intrarea **este ruta prin care solicitările de rețea** ajung la un serviciu; un
ascultător **acceptă aceste solicitări pe un port.** Pentru exercițiul de extensie la distanță, implementați și testați mai întâi

limita de autorizare HTTP
[. Folosiți aplicația Streamable HTTP fără stare curentă din SDK-ul oficial, cu identitate](../02-Security/README.md#design-a-remote-http-authorization-boundary).
specifică fiecărei solicitări. Păstrați metadatele de autorizare publice, conform cerințelor, protejați rutele instrumentelor
și validați Host
și Origin la nivelul adecvat. Nu folosiți afinitatea conexiunii, un cookie de sesiune/sau un tenant global la nivel de instanță pentru a transmite autoritatea.
Folosind instrumente Azure aprobate și un șablon de infrastructură revizuit:

Selectați abonamentul

1. grupul de resurse, regiunea, rețeaua privată,/registrul și bugetul dorite. Revizuiți modificările propuse înainte de a crea resurse.
   Construiți
1. și scanați o imagine pentru extensia HTTP autentificată; înregistrați/digestul imuabil, rezolvarea dependențelor, revizia codului sursă și dovezile de protocol.
   Furnizați PostgreSQL Flexible Server folosind conectivitate privată și TLS,
1. activați o versiune aprobată a extensiei pgvector și separați identitățile de furnizare,
   ingestie și execuție cu acces doar pentru citire.
   Configurați identitatea gestionată pentru accesul la Azure OpenAI și referințe la secrete pentru
1. orice acreditări rămase. Nu stocați șiruri de conexiune în controlul versiunilor.
   Configurați ascultătorul Container Apps,
1. portul-țintă, politica explicită de intrare,/expirările solicitărilor, limitele de resurse și metadatele serverului de autorizare.
   Implementați într-un mediu de staging restricționat și executați teste de protocol, token,
1. Origin,
   Host, izolare între tenanturi, anulare și eșec al dependențelor./Promovați numai după trecerea acestor verificări; păstrați imaginea anterioară și
1. configurația/pentru revenirea la versiunea anterioară. Eliminați resursele de exercițiu neutilizate folosind procesul aprobat.
   Acestea sunt sarcini ghidate de operator, nu comenzi de furnizare executate sau un

șablon de infrastructură pregătit pentru producție. Testele implicite ale laboratorului nu creează nicio resursă Azure și nicio
implementare facturabilă.
Limitați scalarea și asigurați disponibilitatea

## Dimensionați numărul total de conexiuni potențiale ca

numărul de replici înmulțit cu limita maximă a pool-ului, **lăsând rezervă pentru administrare, migrații și ingestie. Scalați pe baza**,
volumului concurent de lucru măsurat, a timpului de așteptare în pool, a latenței și a cotei furnizorului, nu doar
a numărului de CPU-uri. Evitați furtunile de reîncercări după limitarea solicitărilor de către furnizor sau după comutarea bazei de date la nodul de rezervă.
Activați disponibilitatea ridicată PostgreSQL cerută de organizație

(HA), (recuperarea la un anumit moment în timp,),
fereastra de mentenanță și păstrarea copiilor de rezervă. Testați restaurarea și comutarea la nodul de rezervă pentru
nivelul real al serviciului; disponibilitatea HA nu garantează corectitudinea aplicației.
Tranzacțiile aplicației cu acces doar pentru citire necesită, de asemenea, politici sigure de reîncercare și
anulare.
Definiți o conductă de implementare

## Folosiți CI pentru a instala

și testa aplicația, a analiza configurația SQL,/a construi și scana/imaginea și a publica un artefact imuabil. Păstrați implementarea într-o etapă protejată
cu aprobare explicită pentru mediu, identitate cu domeniu de aplicare limitat și criterii de revenire la versiunea anterioară.
Nu transmiteți secrete protejate către lucrări care rulează cod de încredere neconfirmată.
După implementare, monitorizați rata erorilor instrumentelor, latența p95, timpul de așteptare în pool-ul bazei de date,

limitarea solicitărilor de către furnizor și refuzurile cauzate de izolarea magazinului. Verificați din nou revizia protocolului
la intrarea efectivă; un test local al SDK-ului nu demonstrează comportamentul gateway-ului.
Exercițiu

## Întocmiți un proces-verbal de acceptanță pentru o implementare de staging: revizia codului sursă, digestul imaginii,

setările serviciului, emitentul de autentificare,
audiența,/domeniile de aplicare, rolul bazei de date, limitele replicilor/și ale conexiunilor, testele negative executate, dovezile restaurării și responsabilul pentru revenirea la versiunea anterioară. Nu descrieți implementarea ca fiind pregătită pentru producție înainte ca
verificările necesare să fie finalizate.
Verificați-vă înțelegerea: imaginea furnizată folosește stdio și nu are un
ascultător HTTP. O intrare publică, de una singură, nu o poate transforma într-un server MCP autentificat.

Opțional: efectuați același apel pe două replici reale
Efectuați același apel pe două replici reale

## 45–60 min

[pornește două procese de server separate în spatele unui proxy round-robin, cu un](two-replicas/README.md) (magazin partajat. Reporniți o replică la mijlocul secvenței, reîncercați în siguranță folosind o)
cheie de operație, urmăriți o singură urmă W3C pe ambele replici și transformați numărările măsurate
în date de intrare pentru costuri. Șablonul Azure Container Apps este opțional și
are un buget plafonat; verificările evaluate se execută local.
Ce ați învățat
Împachetarea, servirea în rețea, autentificarea și operațiunile în cloud sunt sarcini

## diferite.

Anterior: integrarea cu VS Code
Următorul: monitorizare [Anterior: integrarea cu VS Code](../09-VS-Code/README.md) |
[Următorul: monitorizare](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->