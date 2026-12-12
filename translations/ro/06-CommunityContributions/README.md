# Comunitate și contribuții

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Timp estimat:** 20–40 de minute, fără timpul de configurare.
Activitatea opțională [de lucru practic cu CSV](samples/python/README.md) durează aproximativ
45–90 de minute, fără timpul de configurare.

**Înainte de a începe:** Parcurgeți [Subiectele avansate din modulul 05](../05-AdvancedTopics/README.md),
sau revizuiți lecțiile acestuia după cum este necesar. Ar trebui să știți cum un client MCP apelează un
instrument al serverului și să vă simțiți confortabil citind funcții Python și JSON. Pentru
exercițiul opțional, aveți nevoie și de un terminal și de Python; README-ul de exemplu
oferă instrucțiuni de configurare.

[![Cum să contribui la MCP: instrumente, documentație, cod și multe altele](../../../translated_images/ro/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Selectați imaginea pentru a viziona lecția. Utilizați sursa cu versiuni de mai jos atunci când
videoclipul prezintă o sintaxă SDK mai veche sau proceduri de contribuție.

## Prezentare generală

Contribuiți la Protocolul de context al modelului (MCP) prin documentație, probleme
raportate, kit de dezvoltare software (SDK) cu remedieri și servere întreținute independent
servere. Această lecție asociază îndrumările comunității cu un instrument executabil pentru
valori separate prin virgulă (CSV), un format text pentru date tabelare.

Un SDK este o bibliotecă ce te ajută să implementezi protocolul. Exemplul folosește
Python SDK `mcp==2.3.0` și CPython `3.13.17`. Versiunea pachetului și
revizia protocolului sunt identificatori diferiți.

## Obiective de învățare

La sfârșitul acestei lecții, vei putea să:

- Găsește comunitatea MCP și canalul de contribuție potrivite.
- Fă distincția între modificările aduse specificației și contribuțiile la SDK-uri și servere.
- Rulează și explorează un instrument MCP personalizat.
- Pregătește o contribuție bine delimitată, cu dovezi reproductibile.
- Explică cum să partajezi un server fără a inventa un API pentru pachete la nivel de protocol.

## Ecosistemul comunității MCP

Responsabilii de întreținerea protocolului, responsabilii de întreținerea SDK-urilor, autorii serverelor, furnizorii de integrări,
și utilizatorii contribuie în repoziitoare diferite. Începeți cu ghidul de contribuție al proiectului,
în loc să presupuneți că același proces se aplică pretutindeni.
Un **tichet** descrie o problemă sau o propunere; o **cerere de integrare (PR)** propune
o modificare specifică pe care ceilalți să o revizuiască. Un server expune operațiuni numite
**instrumente**, iar un client solicită aceste operațiuni în numele gazdei sale.

### Canale și resurse oficiale

- [Organizația GitHub MCP](https://github.com/modelcontextprotocol)
- [Documentația MCP](https://modelcontextprotocol.io/)
- [Specificația MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Canalele de comunicare MCP](https://modelcontextprotocol.io/community/communication)
- [Grupuri de lucru și de interes](https://modelcontextprotocol.io/community/working-interest-groups)
- [Servere de referință](https://github.com/modelcontextprotocol/servers)
- [Prezentare generală a SDK-urilor oficiale](https://modelcontextprotocol.io/docs/sdk)
- [Registrul MCP](https://modelcontextprotocol.io/registry/about)

### Resurse comunitare

Directoare întreținute de comunitate, precum
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) și
[PulseMCP](https://www.pulsemcp.com/) te ajută să descoperi proiecte. Acestea nu sunt
dovezi că un server este sigur, întreținut sau compatibil cu gazda ta.
Verifică-i codul sursă, istoricul lansărilor, permisiunile solicitate și dovezile testării.
Folosește pagina oficială de comunicare pentru a găsi canalele actuale de discuție
în loc să te bazezi pe o invitație sau etichetă neverificată.

## Contribuind la MCP

### Alege contribuția potrivită

O **schemă** descrie structura datelor. Un **test de regresie** detectează o
problemă observată anterior dacă reapare.

| Contribuție | Dovezi de inclus |
| --- | --- |
| Specificație sau schemă | Problemă, revizie, discuție de grup, prototip |
| Remediere a unei erori în SDK | Versiune exactă, pași de reproducere, test de regresie eșuat |
| Documentație | Corectare susținută de surse, linkuri, exemple executabile |
| Instrument sau server nou | Versiuni, scheme, limite, teste, instalare |
| Asistență comunitară | Detalii de reproducere fără date private |

Folosiți ghidul de contribuții la specificație pentru modificările de protocol și trackerul de probleme al
SDK-ului afectat pentru erorile SDK-ului, precum și ghidul depozitului de documentație
pentru remedierile documentației. Serverele noi pot fi găzduite în depozite proprii.

Documentația, trierea problemelor, testarea, mentoratul și îmbunătățirile privind accesibilitatea
sunt și contribuții valoroase. Respectați codul de conduită al fiecărui repository,
licența, cerințele privind contribuțiile și politica de divulgare a utilizării asistenței AI.

### Procesul de contribuție la specificație

Ghidul [oficial de contribuții](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
solicită dovezi concrete privind implementarea și direcționează propunerile prin
[Propunere de îmbunătățire a specificației (SEP) proces](https://modelcontextprotocol.io/community/sep-guidelines).
Discutați o propunere cu grupul de lucru relevant înainte de a o redacta și
obțineți sponsorizarea înainte de a marca o cerere pull SEP ca fiind gata pentru evaluare.

La data verificării, doar membrii organizației `modelcontextprotocol` GitHub
pot deschide cereri pull către depozitul specificației.
Cei care nu sunt membri ar trebui să folosească șabloanele de issue sau grupurile de lucru ale acesteia pentru ca o modificare să fie
luată în considerare. Această restricție nu este o regulă generală pentru SDK-uri sau depozitele independente ale serverelor;
citiți propriile ghiduri.

### Configurați depozitul țintă

Pentru lucrul la specificații, urmați versiunea curentă a
[instrucțiunilor de configurare](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Folosiți setarea sa `.nvmrc` (versiunea Node) și fișierul lock (versiunile dependențelor), nu cerințele de
rulare ale unui SDK fără legătură. Numele scripturilor de mai jos au fost verificate în raport cu
[`package.json` la `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Sarcină | Script din amonte |
| --- | --- |
| Validează sursa schemei TypeScript | `npm run check:schema:ts` |
| Regenerează artefactele schemei | `npm run generate:schema` |
| Verifică documentația | `npm run check:docs` |
| Formatează codul sursă și documentația | `npm run format` |
| Previzualizează documentația | `npm run serve:docs` |

Exercițiul CSV local nu rulează aceste comenzi din amonte. Unele necesită un
shell compatibil POSIX, cum ar fi Bash; consultați ghidul proiectului upstream pentru
mediul dvs. Nu editați manual artefactele de schemă generate.

## Exercițiu de contribuție: un server CSV local

Un instrument MCP este o operațiune expusă de un server, nu o subclasă dintr-o
„bibliotecă standard” definită de protocol. Acest exemplu creat pentru programa de studiu folosește
SDK-ul oficial Python pentru `MCPServer` și `@mcp.tool()` API-uri.

Deschideți [exemplul care poate fi rulat și instrucțiunile de configurare](samples/python/README.md).
Exercițiul este opțional: puteți citi ghidul de contribuție și continua
către Modulul 07 fără să instalați nimic. Acesta comunică prin intermediul fluxurilor standard de
intrare și ieșire (stdio), un canal local de comunicare între procese.
Sursele complete sunt:

- [Server](../../../06-CommunityContributions/samples/python/csv_server.py): rezumați CSV-ul, filtrați rândurile după un
  șir literal sau convertiți rândurile în înregistrări compatibile cu JSON.
- [Client](../../../06-CommunityContributions/samples/python/client.py): lansați serverul prin stdio, trimiteți
  cererea de descoperire, listați instrumentul acestuia și testați fiecare operație.
- [Teste](../../../06-CommunityContributions/samples/python/test_csv_server.py): verificați comportamentul CSV, intrările cu dimensiuni
  limitate, erorile vizibile și solicitările reale de protocol.

Exercițiul acceptă doar text CSV. Nu preia URL-uri, nu citește fișiere locale,
nu încarcă modele și nu necesită pandas. Intrarea este limitată la 16.384 de octeți UTF-8
(o codificare de caractere), 100 de rânduri de date și 32 de coloane. Respinge
antetele duplicate sau goale și rândurile cu număr neuniform de valori. Valorile CSV rămân
șiruri de caractere: conversia nu deduce
tipuri numerice, nu execută formule și nu modifică fișiere.

### Contribuie cu o remediere a unei erori

Să presupunem că un filtru CSV tratează incorect valoarea de căutare a unui utilizator ca pe un șablon regulat de
expresii. O valoare literală `.` ar corespunde aproape fiecărui rând în locul unui
punct. Apelul din exemplu
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) surprinde comportamentul intenționat
cu un apel real de instrument. Acesta este un exercițiu didactic, nu o afirmație
că un SDK oficial conține acea eroare.

Pentru o contribuție la un proiect existent:

1. Reproduceți comportamentul raportat folosind o versiune exactă.
2. Adăugați un test de regresie specific, care eșuează înainte de remediere.
3. Faceți cea mai mică modificare posibilă și rulați verificările prescrise de proiect.
4. Descrieți cauza, comportamentul așteptat și rezultatele observate în PR-ul dvs.

### Extinde instrumentul

Alegeți o îmbunătățire, cum ar fi selectarea unui subset de coloane. Definiți contractul de
intrare/ieșire, păstrați limitele existente, respingeți coloanele necunoscute,
și adăugați un test real al clientului înainte de a modifica implementarea. Nu returnați
un mesaj de succes pentru o operațiune care nu a fost implementată.

Serverul implementează deja rezumarea, filtrarea și conversia. O transformare
nu este anunțată în mod intenționat; adăugarea uneia este o sarcină de extindere,
nu o cale neterminată ascunsă în spatele unui răspuns de succes.

### Înțelegeți comportamentul actual al protocolului

MCP `2026-07-28` transmite versiunea, identitatea și capabilitățile în fiecare solicitare;
nu folosește o negociere de inițializare sau un ID de sesiune MCP. Consultați
[versionarea și compatibilitatea](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Clientul demonstrativ solicită `server/discover` pentru a întreba serverul ce versiuni de protocol
și capabilități acceptă. Validează răspunsul și selectează
revizia țintă. În caz contrar, clientul Python fixat poate folosi un rezultat de descoperire creat local
așadar, solicitarea explicită verifică serverul real. Apoi
listează instrumentul și efectuează apeluri stdio reale.

SDK-ul generează și validează schema de intrare a instrumentului (o descriere a
argumentelor acceptate) din semnătura funcției sale adnotate. Validarea aplicației
impune în continuare limitele privind octeții UTF-8 și numărul de rânduri.
CSV-ul invalid returnează un rezultat de eroare al instrumentului, nu date fabricate sau un răspuns de succes
gol. Testele verifică, de asemenea, respingerea unei revizii de protocol nesuportate.

## Crearea și partajarea serverelor MCP

### Utilizați un SDK oficial

Prezentarea generală a [SDK-ului](https://modelcontextprotocol.io/docs/sdk) oferă linkuri către implementări pentru
limbaje și nivelurile lor de asistență. Pentru un alt limbaj, începeți cu
exemplele sale actuale și manifestele pachetelor, în loc să traduceți numele claselor Python
în API-uri presupuse.

Exemplul executabil al acestui modul este în Python. Pentru un alt limbaj, urmați
ghidul de contribuție pentru SDK și verificați versiunea aleasă înainte de publicare.

### Partajați codul și instrucțiunile de instalare

Partajați un depozit de server cu o licență, dependențe fixate și cod sursă executabil
teste și un fișier README. Documentați transportul și reviziile protocolului acceptate,
scheme de intrare/scheme de ieșire, cazurile de eroare, permisiunile și limitele de resurse.
Faceți distincția între un proces local stdio și un serviciu la distanță.

Dacă distribuiți un pachet Python, urmați
[Ghidul utilizatorului pentru împachetarea pachetelor Python](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Folosiți fluxul său actual `pyproject.toml` de lucru și testați instalarea artefactului compilat
artefactului într-un mediu curat. Nu presupuneți că importarea unui pachet fictiv
`mcp_tools` sau `mcp_server` implementează SDK-ul MCP. SDK-ul oficial
Dependența SDK-ului oficial utilizată aici este `mcp`.

Acest exercițiu nu publică un pachet, nu trimite o înregistrare în registru și nu implementează
un serviciu la distanță. Publicarea necesită propria identitate de pachet, date de autentificare,
și o revizuire a lansării. Nu introduceți niciodată date de autentificare în codul sursă sau în jurnale.

### Utilizați registrul MCP existent

Registrul [MCP oficial](https://modelcontextprotocol.io/registry/about)
oferă deja descoperirea metadatelor serverelor. Indică pachete sau servere la distanță;
nu este o gazdă de pachete și nici un registru de apeluri individuale ale instrumentelor.
În prezent, este documentat ca versiune preliminară, așadar verificați schema actuală și
[ghidul de publicare](https://modelcontextprotocol.io/registry/quickstart)
înainte de a trimite metadatele.

Pentru un proiect comunitar, luați în considerare îmbunătățirea documentației sau construirea unui
director cu acces doar pentru citire, pe baza API-ului său documentat. Nu confundați o demonstrație CRUD care funcționează în memorie
cu un registru de producție. Publicarea și ștergerea necesită o identitate
verificată, autorizare, stocare durabilă, măsuri de prevenire a abuzurilor și un
responsabil operațional. O listare în registru nu înlocuiește o evaluare a serverului.

### Laborator: a descoperi nu este același lucru cu a avea încredere

[A descoperi nu înseamnă a avea încredere](discover-vs-trust/README.md) (45–60 min,
plus o sesiune opțională de 15 minute) compară o listare în Registry, un Server
Card, `server/discover`, și `tools/list`. Validați un element local `server.json`
folosind o schemă fixată și metadatele pachetului, fixați definițiile instrumentelor astfel încât o
descriere modificată să necesite o nouă aprobare și păstrați descoperirea separată de
permisiune. Comparația [extensiilor](discover-vs-trust/extensions-comparison.md)
marchează Skills, Server Cards și Events cu etapa publicată a ciclului lor de viață.
Nimic nu este publicat într-un registru real.

## Bune practici pentru colaborare și partajare

Mențineți solicitările de integrare bine delimitate și răspundeți constructiv la recenzii. O evaluare utilă
verifică:

- **Claritate:** poate un alt contributor să instaleze și să înțeleagă exemplul?
- **Corectitudine:** acoperă testele comportamentul real al protocolului și căile de eșec?
- **Compatibilitate:** sunt specificate explicit SDK-ul, mediul de execuție și revizia protocolului?
- **Permisiuni:** sunt clare accesarea datelor, apelurile externe și efectele secundare?
- **Completitudine:** sunt documentate dependențele, limitările și comenzile?

Raportați în mod privat problemele de securitate prin canalul proiectului vizat, conform
politicii de securitate. Nu includeți detalii care nu au fost dezvăluite, tokenuri, date CSV private sau sensibile
jurnale de reproducere într-o problemă publică sau într-un PR public.

## Idei-cheie

- Alegeți depozitul potrivit și urmați procesul actual de contribuție.
- Folosiți API-urile oficiale ale SDK-ului și identificați cu onestitate exemplele din programa de studiu.
- Testați operațiunile reușite și eșecurile prin transportul real.
- Partajați dovezi reproductibile, nu afirmații că exemplele neexecutate funcționează.
- Separați distribuirea pachetului, descoperirea serverului și invocarea instrumentelor.

## Verificați-vă înțelegerea

1. Un server returnează rândurile greșite pentru un filtru literal. Unde ai raporta
   problema și ce dovezi l-ar ajuta pe un responsabil cu mentenanța să o reproducă?
2. De ce nu este o listare în registru o dovadă că un server poate fi rulat în siguranță?
3. De ce solicită explicit exemplul `server/discover`?

<details>
<summary>Răspunsuri sugerate</summary>

1. Folosiți sistemul de raportare a problemelor al serverului respectiv și includeți versiunea acestuia, o mostră mică și neconfidențială de
   date de intrare, rezultatul așteptat, rezultatul efectiv și pașii de reproducere.
2. O listare descrie un server; nu îi validează în mod independent codul,
   permisiunile, mentenanța sau compatibilitatea.
3. Solicitarea verifică versiunile și capabilitățile anunțate de serverul real,
   în loc să se bazeze pe rezultatul de descoperire creat local de client.

</details>

Pentru exersare, parcurgeți [exercițiul opțional CSV](samples/python/README.md), apoi
încercați îmbunătățirea din [Extindeți instrumentul](#extend-the-tool). Dacă distribuiți o
modificare, respectați politica de contribuții a proiectului țintă.

## Resurse suplimentare

- [SDK-ul Python `v2.3.0` sursă](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Ghid de contribuție la SDK-ul Python](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [Proiecte comunitare MCP](https://github.com/topics/model-context-protocol)

## Ce urmează

Anterior: [Subiecte avansate](../05-AdvancedTopics/README.md) |
Exercițiu opțional: [Exemplu CSV local](samples/python/README.md) |
Următorul: [Lecții din adoptarea timpurie](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->