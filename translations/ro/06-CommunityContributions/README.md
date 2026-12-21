# Comunitatea și contribuțiile

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Timp estimat:** 20–40 de minute, fără timpul de configurare.
Opționalul [exercițiu practic cu CSV](samples/python/README.md) durează un
timp estimat de 45–90 de minute, fără timpul de configurare.

**Înainte de a începe:** Parcurgeți [subiectele avansate din modulul 05](../05-AdvancedTopics/README.md),
sau recapitulați lecțiile după cum este necesar. Ar trebui să știți cum un client MCP apelează un
instrument al serverului și să vă simțiți confortabil să citiți funcții Python și JSON. Pentru
exercițiul opțional, aveți nevoie și de un terminal și de Python; fișierul README de exemplu
oferă instrucțiuni de configurare.

[![Cum să contribui la MCP: instrumente, documentație, cod și altele](../../../translated_images/ro/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Selectați imaginea pentru a urmări lecția. Folosiți sursa cu versiuni de mai jos când
videoclipul prezintă o sintaxă SDK mai veche sau proceduri de contribuție.

## Prezentare generală

Contribuiți la Protocolul de Context al Modelului (MCP) prin documentație, rapoarte privind
problemele, kitul de dezvoltare software (SDK) cu remedieri și întreținere independentă a
serverelor. Această lecție combină îndrumările comunității cu un instrument care poate fi rulat pentru
valori separate prin virgulă (CSV), un format text pentru date tabelare.

Un SDK este o bibliotecă care vă ajută să implementați protocolul. Exemplul folosește
Python SDK `mcp==2.3.0` și CPython `3.13.17`. Versiunea pachetului său și
revizia protocolului sunt identificatori diferiți.

## Obiective de învățare

La sfârșitul acestei lecții, vei putea:

- Găsește comunitatea MCP și canalul de contribuție potrivite.
- Distinge modificările specificației de contribuțiile la SDK și la servere.
- Rulează și explorează un instrument MCP personalizat.
- Pregătește o contribuție bine delimitată, însoțită de dovezi reproductibile.
- Explică modul de partajare a unui server fără a inventa un API de pachete la nivel de protocol.

## Ecosistemul comunității MCP

Responsabilii de protocol, responsabilii SDK-urilor, autorii serverelor, furnizorii de integrări,
iar utilizatorii contribuie în depozite diferite. Începeți cu
ghidul de contribuție al proiectului, în loc să presupuneți că se aplică peste tot un singur proces.
Un **tichet** descrie o problemă sau o propunere; o **cerere de integrare (PR)** propune
o modificare specifică pe care ceilalți să o revizuiască. Un server expune operațiuni numite
**instrumente**, iar un client solicită acele operațiuni în numele gazdei sale.

### Canale și resurse oficiale

- [Organizația MCP de pe GitHub](https://github.com/modelcontextprotocol)
- [Documentația MCP](https://modelcontextprotocol.io/)
- [Specificația MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Canalele de comunicare MCP](https://modelcontextprotocol.io/community/communication)
- [Grupuri de lucru și de interes](https://modelcontextprotocol.io/community/working-interest-groups)
- [Servere de referință](https://github.com/modelcontextprotocol/servers)
- [Prezentare generală a SDK-urilor oficiale](https://modelcontextprotocol.io/docs/sdk)
- [Registrul MCP](https://modelcontextprotocol.io/registry/about)

### Resurse comunitare

Directoarele întreținute de comunitate, precum
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) și
[PulseMCP](https://www.pulsemcp.com/) te ajută să descoperi proiecte. Nu sunt
dovezi că un server este sigur, întreținut sau compatibil cu gazda ta.
Verifică-i codul sursă, istoricul versiunilor, permisiunile solicitate și dovezile testării.
Folosește pagina oficială de comunicare pentru a găsi canalele actuale de discuție
în loc să te bazezi pe o invitație sau o etichetă neverificată.

## Contribuind la MCP

### Alege contribuția potrivită

O **schemă** descrie structura datelor. Un **test de regresie** detectează o
problemă observată anterior dacă reapare.

| Contribuție | Dovezi de inclus |
| --- | --- |
| Specificație sau schemă | Problemă, revizie, discuție de grup, prototip |
| Remedierea unei erori în SDK | Versiune exactă, pași de reproducere, test de regresie eșuat |
| Documentație | Corectură susținută de surse, linkuri, exemple executabile |
| Instrument sau server nou | Versiuni, scheme, limite, teste, instalare |
| Sprijin comunitar | Detalii de reproducere fără date private |

Folosiți ghidul de contribuții la specificație pentru modificările de protocol; pentru SDK-ul afectat,
consultați trackerul de probleme al acestuia și ghidul din depozitul de documentație
pentru remedieri ale documentației. Serverele noi pot avea propriile depozite.

Documentarea, trierea problemelor, testarea, mentoratul și îmbunătățirile privind accesibilitatea
sunt și ele contribuții valoroase. Respectați codul de conduită al fiecărui depozit de cod,
licența, cerințele privind contribuțiile și politica de declarare a asistenței AI.

### Procesul de contribuție la specificație

Ghidul [oficial de contribuție](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
necesită dovezi concrete ale implementării și direcționează propunerile prin
[Propunerea de îmbunătățire a specificației (SEP) — procesul](https://modelcontextprotocol.io/community/sep-guidelines).
Discutați propunerea cu grupul de lucru relevant înainte de a o redacta și
obțineți sponsorizarea înainte de a marca o cerere pull SEP ca fiind gata pentru revizuire.

La data verificării, doar membrii organizației `modelcontextprotocol` GitHub
pot deschide cereri de integrare către depozitul specificației.
Cei care nu sunt membri ar trebui să folosească șabloanele pentru probleme sau grupurile de lucru ale acesteia pentru ca o modificare să fie
luată în considerare. Această restricție nu este o regulă generală pentru SDK-uri sau depozite independente de
server; consultați propriile ghiduri.

### Configurați depozitul țintă

Pentru lucrul la specificații, urmați instrucțiunile actuale
[de configurare](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Folosiți câmpul său `.nvmrc` (versiunea Node) și fișierul lockfile (versiunile dependențelor), nu
cerințele de execuție ale unui SDK fără legătură. Numele scripturilor de mai jos au fost verificate în raport cu
[`package.json` în `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Sarcină | Script din amonte |
| --- | --- |
| Validați sursa schemei TypeScript | `npm run check:schema:ts` |
| Regenerați artefactele schemei | `npm run generate:schema` |
| Verificați documentația | `npm run check:docs` |
| Formatați sursa și documentația | `npm run format` |
| Previzualizați documentația | `npm run serve:docs` |

Exercițiul local cu CSV nu rulează aceste comenzi din amonte. Unele necesită un
shell compatibil cu POSIX, precum Bash; consultați ghidul din amonte pentru
mediul dvs. Nu modificați manual artefactele de schemă generate.

## Exercițiu de contribuție: un server CSV local

Un instrument MCP este o operațiune expusă de un server, nu o subclasă dintr-o
„bibliotecă standard” definită de protocol. Acest exemplu creat pentru curriculum folosește
SDK-ul oficial Python, prin `MCPServer` și `@mcp.tool()` API-uri.

Deschideți [exemplul executabil și instrucțiunile de configurare](samples/python/README.md).
Exercițiul este opțional: puteți citi ghidul de contribuții și continua
până la Modulul 07 fără să instalați nimic. Acesta comunică prin fluxurile standard de
intrare și ieșire (stdio), un canal local de comunicare între procese.
Sursele complete sunt:

- [Server](../../../06-CommunityContributions/samples/python/csv_server.py): rezumă CSV-ul, filtrează rândurile după un
  subșir literal sau convertește rândurile în înregistrări compatibile cu JSON.
- [Client](../../../06-CommunityContributions/samples/python/client.py): lansează serverul prin stdio, trimite
  solicitarea de descoperire, enumeră instrumentul său și testează fiecare operațiune.
- [Teste](../../../06-CommunityContributions/samples/python/test_csv_server.py): verifică comportamentul CSV, cu limite pentru
  intrări, erori vizibile și solicitări reale de protocol.

Exercițiul acceptă doar text CSV. Nu preia URL-uri, nu citește fișiere locale,
nu încarcă modele și nu necesită pandas. Intrarea este limitată la 16.384 de octeți UTF-8
(o codificare a caracterelor), 100 de rânduri de date și 32 de coloane. Respinge
antetele duplicate sau goale și lățimile inconsistente ale rândurilor. Valorile CSV rămân
șiruri de caractere: conversia nu deduce
tipuri numerice, nu execută formule și nu modifică fișiere.

### Contribuiți cu o corectare de eroare

Să presupunem că un filtru CSV tratează incorect valoarea de căutare a unui utilizator ca pe o regulată
expresie. Un caracter literal `.` s-ar potrivi atunci cu aproape fiecare rând în locul unui
punct. Exemplul
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) redă comportamentul intenționat
prin intermediul unui apel real al instrumentului. Acesta este un exercițiu didactic, nu o afirmație
că un SDK oficial conține acea eroare.

Pentru a contribui la un proiect existent:

1. Reproduceți comportamentul raportat folosind o versiune exactă.
2. Adăugați un test de regresie specific, care eșuează înainte de remediere.
3. Faceți cea mai mică modificare corectivă și rulați verificările prevăzute de proiect.
4. Descrieți cauza, comportamentul așteptat și rezultatele observate în PR-ul dvs.

### Extinde instrumentul

Alegeți o îmbunătățire, cum ar fi selectarea unui subset de coloane. Definiți contractul de
intrare/ieșire, păstrați limitele existente, respingeți coloanele necunoscute,
și adăugați un test real pentru client înainte de a modifica implementarea. Nu returnați
un mesaj de succes pentru o operațiune care nu a fost implementată.

Serverul implementează deja rezumarea, filtrarea și conversia. O operațiune de transformare
nu este anunțată în mod intenționat; adăugarea uneia este o sarcină de extindere,
nu o cale neterminată ascunsă în spatele unui răspuns de succes.

### Înțelegerea comportamentului actual al protocolului

MCP `2026-07-28` include versiunea, identitatea și capabilitățile în fiecare solicitare;
nu folosește un handshake de inițializare sau un ID de sesiune MCP. Consultați
[versionarea și compatibilitatea](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Clientul demonstrativ solicită `server/discover` pentru a întreba serverul ce protocol
versiuni și capabilități acceptă. Validează răspunsul și selectează
revizia țintă. Clientul Python fixat poate folosi în caz contrar un rezultat de descoperire
creat local, așa că solicitarea explicită verifică serverul real. Apoi
listează instrumentul și efectuează apeluri stdio reale.

SDK-ul generează și validează schema de intrare a instrumentului (o descriere a
argumentelor acceptate) din semnătura adnotată a funcției sale. Aplicația
validarea impune în continuare limitele pentru octeții UTF-8 și numărul de rânduri.
Un CSV invalid returnează un rezultat de eroare al instrumentului, nu date fabricate sau un răspuns de succes care este
gol. Testele verifică și respingerea unei revizii de protocol neacceptate.

## Crearea și partajarea serverelor MCP

### Utilizați un SDK oficial

Această [prezentare generală a SDK-ului](https://modelcontextprotocol.io/docs/sdk) face trimitere la implementările pentru limbaje și la nivelurile lor de asistență. Pentru un alt limbaj, începeți cu
??
??
??

Exemplul executabil al acestui modul este în Python. Pentru alt limbaj, urmați
ghidul de contribuție pentru SDK și verificați versiunea aleasă înainte de publicare.

### Partajați codul și instrucțiunile de instalare

Partajează un depozit de server cu o licență, dependențe fixate, cod sursă executabil
sursă, teste și un fișier README. Documentează transportul, reviziile de protocol acceptate, schemele de intrare
și de ieșire, cazurile de eroare, permisiunile și limitele de resurse./schemele de ieșire, cazurile de eroare, permisiunile și limitele de resurse.
Diferențiază un proces local stdio de un serviciu la distanță.

Dacă distribuiți un pachet Python, urmați
[Ghidul utilizatorului pentru împachetarea Python](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Folosiți actualul `pyproject.toml` flux de lucru și testați instalarea construitului
artefact într-un mediu curat. Nu presupuneți că importarea unui fictiv
`mcp_tools` sau `mcp_server` pachet implementează SDK-ul MCP. SDK-ul oficial
dependența utilizată aici este `mcp`.

Acest exercițiu nu publică un pachet, nu trimite o listare în registru și nu implementează
un serviciu la distanță. Publicarea necesită propria identitate a pachetului, date de autentificare și revizuirea lansării.
Nu introduceți niciodată date de autentificare în codul sursă sau în jurnale.

### Utilizați Registrul MCP existent

Acest [registru oficial MCP](https://modelcontextprotocol.io/registry/about)
oferă deja descoperirea metadatelor serverelor. Indică pachete sau servere la distanță
; nu este o gazdă de pachete sau un registru de apeluri individuale de instrumente.
În prezent, este documentat ca versiune preliminară, așadar verificați schema actuală și
[ghidul de publicare](https://modelcontextprotocol.io/registry/quickstart)
înainte de a trimite metadatele.

Pentru un proiect comunitar, luați în considerare îmbunătățirea documentației sau crearea unui
director doar pentru citire, conform API-ului documentat. Nu confundați o
demonstrație CRUD în memorie cu un registru de producție. Publicarea și ștergerea necesită identitate
verificată, autorizare, stocare durabilă, măsuri de prevenire a abuzurilor și un
responsabil operațional. O listare într-un registru nu înlocuiește o evaluare a serverului.

### Laborator: descoperirea nu este același lucru cu încrederea

[Descoperirea nu este același lucru cu încrederea](discover-vs-trust/README.md) (45–60 min,
plus un modul opțional de 15 minute) compară o listare din Registry, un Server
Card, `server/discover`, și `tools/list`. Validezi un element local `server.json`
în raport cu o schemă fixată și metadatele pachetului său, fixezi definițiile instrumentelor astfel încât o
descriere modificată să necesite o nouă aprobare și menții descoperirea separată de
permisiune. Comparația [extensiilor](discover-vs-trust/extensions-comparison.md)
etichetează Skills, Server Cards și Events cu etapa publicată a ciclului lor de viață.
Nimic nu este publicat într-un registru real.

## Cele mai bune practici pentru colaborare și partajare

Păstrați cererile de integrare concentrate și răspundeți constructiv la revizuire. O utilă
revizuire verifică:

- **Claritate:** poate un alt colaborator să instaleze și să înțeleagă exemplul?
- **Corectitudine:** acoperă testele comportamentul real al protocolului și cazurile de eșec?
- **Compatibilitate:** sunt precizate clar SDK-ul, mediul de execuție și versiunea protocolului?
- **Permisiuni:** sunt clare accesul la date, apelurile externe și efectele secundare?
- **Completitudine:** sunt documentate dependențele, limitările și comenzile?

Raportați în privat problemele de securitate prin canalul de securitate al proiectului țintă, conform
politicii. Nu includeți detalii nedivulgate, tokenuri, date CSV private sau sensibile
jurnale de reproducere într-un tichet public sau într-un PR.

## Idei principale

- Alegeți depozitul potrivit și urmați procesul actual de contribuție.
- Folosiți API-urile oficiale ale SDK-ului și identificați cu onestitate exemplele de curriculum.
- Testați operațiunile reușite și eșecurile prin transportul real.
- Distribuiți dovezi reproductibile, nu afirmații că exemplele neexecutate funcționează.
- Separați distribuirea pachetelor, descoperirea serverului și invocarea instrumentelor.

## Verificați-vă înțelegerea

1. Un server returnează rândurile greșite pentru un filtru literal. Unde ați raporta
   problema și ce dovezi l-ar ajuta pe responsabilul de mentenanță să o reproducă?
2. De ce faptul că un server este listat într-un registru nu dovedește că este sigur de rulat?
3. De ce solicită exemplul în mod explicit `server/discover`?

<details>
<summary>Răspunsuri sugerate</summary>

1. Folosește sistemul de urmărire a problemelor al serverului respectiv și include versiunea acestuia, un exemplu mic și neconfidențial de
   date de intrare, rezultatul așteptat, rezultatul efectiv și pașii de reproducere.
2. O listare descrie un server; nu îi validează în mod independent codul,
   permisiunile, mentenanța sau compatibilitatea.
3. Cererea verifică versiunile și capabilitățile declarate de serverul efectiv,
   în loc să se bazeze pe rezultatul de descoperire creat local de client.

</details>

Pentru exersare, efectuați [exercițiul opțional CSV](samples/python/README.md), apoi
încercați îmbunătățirea din [Extindeți instrumentul](#extend-the-tool). Dacă distribuiți o
modificare, respectați politica de contribuție a proiectului vizat.

## Resurse suplimentare

- [Python SDK `v2.3.0` sursă](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Ghid de contribuție pentru Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [Proiecte comunitare MCP](https://github.com/topics/model-context-protocol)

## Ce urmează

Anterior: [Subiecte avansate](../05-AdvancedTopics/README.md) |
Exercițiu opțional: [Exemplu de fișier CSV local](samples/python/README.md) |
Următorul: [Lecții din adoptarea timpurie](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->