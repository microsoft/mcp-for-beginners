# Lecții din adoptarea timpurie

[![Videoclip introductiv despre lecțiile învățate de primii utilizatori MCP](../../../translated_images/ro/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Folosiți sursa cu versiune de mai jos dacă videoclipul prezintă sintaxa mai veche a SDK-ului.

MCP standardizează accesul la instrumente, resurse și prompturi. Nu selectează un
model, nu impune conformitatea cu standardele din industrie și nici nu face, de unul singur, ca acțiunile unui instrument să fie sigure.
Acest modul face distincția între **scenarii didactice ilustrative** și **proiecte externe documentate
—**, apoi transformă scenariile într-o aplicație locală executabilă.

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar, cu îndrumare accesibilă începătorilor. **Durată:** 20–40 de minute
pentru lecția principală și exercițiul local, fără a include configurarea și descărcările. Proiectele
opționale necesită mai mult timp.

## Înainte de a începe

Continuați de la [Modulul 06: Comunitate și contribuții](../06-CommunityContributions/README.md).
Recapitulați conceptele și asigurați-vă că știți cum se îmbină o gazdă, un client, un server, un instrument, o resursă și un
prompt.
Dacă nu vă sunt familiare, recapitulați [Conceptele de bază](../01-CoreConcepts/README.md).
Exercițiul local necesită Python și un terminal; instrucțiunile de
[configurare](samples/python/README.md) indică versiunile necesare. Nu este nevoie de un cont în cloud
sau de date reale despre clienți.

În această lecție, un **set de date fix** înseamnă date de testare fixe, **rutarea modelelor** înseamnă
alegerea furnizorului de modele care gestionează o solicitare, iar **autorizarea** înseamnă
verificarea faptului că unei identități i se permite să efectueze o acțiune.
Un **SDK** este un kit de dezvoltare software, o **schemă** descrie structura
datelor, iar un **transport** transmite mesaje între un client și un server.
**JSON-RPC** este formatul de mesaje pe care MCP îl folosește pentru solicitări, răspunsuri și
notificări; **metadatele** sunt informații suplimentare atașate unui mesaj.
Un **cache** stochează temporar rezultate pentru reutilizare; un **locatar** este o
organizație sau un alt client izolat.

Urmați acest traseu: rulați clientul local, citiți cele trei scenarii, verificați-vă
înțelegerea, apoi alegeți dacă doriți să explorați
[ghidul serverului Microsoft](microsoft-mcp-servers.md). Ghidul este o
ramificație opțională înainte de a continua la [Modulul 10: Creați fluxuri de lucru MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Obiectivele de învățare

La finalul acestui modul, veți putea:

- Să analizați cerințele de integrare pentru asistența clienților, sănătate și finanțe.
- Să creați și să testați o aplicație MCP cu instrumente, resurse și prompturi.
- Să distingeți capabilitățile protocolului de politicile gazdei, furnizorului și autorizării.
- Să evaluați o implementare externă folosind surse și dovezi executabile.
- Să proiectați experimente pentru rutare, gestionarea prompturilor și generarea supusă verificării.

## Rulați aplicația didactică

Începeți cu exemplul [Python](samples/python/README.md). Acesta folosește
`mcp==2.3.0` SDK-ul oficial și doar date sintetice. Nu este nevoie de cont, cheie API, descărcare de model,
fișă medicală, bază de date sau resursă contra cost.

Serverul [expune trei instrumente doar pentru citire, o resursă,](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) și un prompt. Clientul
pornește acel server prin [clientul](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) intrare și ieșire standard
și (stdio), descoperă capabilitățile acestuia și apelează fiecare
funcționalitate. Urmați instrucțiunile din README-ul exemplului pentru a-l rula o dată, apoi păstrați deschis rezultatul JSON în timp ce citiți scenariile de mai jos. Dacă descoperirea expiră, consultați
secțiunea de depanare a exemplului și folosiți valorile așteptate indicate pentru a urmări
conceptele în timp ce investigați eroarea.
O singură limbă de programare executabilă menține comparabile lecțiile despre domeniu. Pentru alte limbaje,

studiați implementările funcționale din versiunile
exemplelor
[C# și](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
exemplului [Java](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Acestea sunt artefacte separate din Modulul 04, nu implementări C#/Java ale
scenariilor din Modulul 07.

### Ce s-a schimbat în protocol

Jurnalul de modificări din [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
descrie schimbările relevante pentru aceste exemple. SDK-ul gestionează mesajele protocolului, astfel încât codul aplicației să se poată concentra asupra instrumentelor și datelor sale.
Solicitările moderne sunt autonome; nu necesită o

- negociere inițială sau o sesiune la nivel de protocol.
  `initialize`/`notifications/initialized` anunță versiunile și capabilitățile acceptate.
- `server/discover` Fiecare solicitare include versiunea protocolului și capabilitățile clientului în
- Rezultatele includ `_meta`.
  pentru a-și indica tipul. Pentru rezultatele care pot fi stocate în cache, `resultType` indică timpul de valabilitate în milisecunde, iar
  `ttlMs` specifică `cacheScope` dacă răspunsul este destinat să fie public sau privat.
  Resursele inexistente folosesc codul JSON-RPC
- ; reviziile neacceptate folosesc `-32602`. Solicitările HTTP Streamable necesită `-32022`.
- și, acolo unde este cazul, `Mcp-Method` Acest exemplu folosește stdio și `Mcp-Name`.
  nu testează antetele HTTP sau autorizarea la distanță **Aplicațiile noi nu ar trebui să adopte Roots, Sampling sau Logging, care sunt depreciate.**.
- Păstrați apelurile către furnizorii de modele în aplicație și diagnosticele stdio pe stderr.
  SDK-ul gestionează plicurile. Python

singur nu reprezintă `Client(mode="2026-07-28")` o dovadă a descoperirii: acel mod inițializează un rezultat local de descoperire. Exemplul
trimite explicit solicitarea de descoperire către subproces și adoptă răspunsul validat.
SDK-ul poate accepta și clienți mai vechi; acesta nu este un exemplu de respingere a versiunilor vechi.
Trei scenarii ilustrative

## Acestea sunt

scenarii de instruire inventate **, nu relatări despre clienți nominalizați sau anonimi.**, Nu există rezultate măsurate privind reducerea costurilor, îmbunătățirea clinică,
accelerarea implementării sau certificarea conformității care să le susțină.
Scenariul 1: Asistență pentru clienții unei întreprinderi

### Problemă

**Echipe diferite de asistență doresc răspunsuri consecvente în timp ce experimentează:** cu furnizori de modele diferiți. Cunoștințele comune nu ar trebui să depindă de datele de
antrenare ale unui model și nici să îi permită acestuia să actualizeze conturile clienților.
Proiectarea aplicației

**Puneți articolele de asistență aprobate în spatele unui instrument doar pentru citire,:** faceți vizibile reviziile acestora și expuneți un prompt de revizuire reutilizabil. Gazda
alege modelul și prezintă răspunsul propus unui evaluator. Un instrument separat
pentru redactarea tichetelor, dacă va fi adăugat ulterior, are nevoie de propria politică de autorizare și confirmare;
un prompt care cere aprobare nu este un mecanism de aplicare a regulilor.
Încercați

**În rezultatul clientului, găsiți:** . Clientul apelează `support`cu
`lookup_support_article` Rezultatul conține articolul `topic="billing"`.
, revizia sa, îndrumări fixe și `KB-DEMO-001`.
`requires_human_review=true`Subiectul avertizează să nu se solicite `account_access` parole sau tokenuri de acces. Subiectele necunoscute produc erori explicite ale instrumentului.
Promptul

include articolul selectat și revizia acestuia. `review_support_response` Preluarea unui prompt nu rulează un model și nu trimite un răspuns clientului. Resursa
descrie setul de date fix și limitele datelor.
`training://scenarios` Lecție

**MCP standardizează interfața pentru contextul aprobat. Rutarea modelelor,:** stocarea acreditărilor, izolarea cache-ului, aplicarea verificărilor și
permisiunile sistemului de tichete rămân responsabilități ale aplicației. Adnotările instrumentelor sunt indicii,
nu controale de acces.
Exercițiu de proiectare

**Propuneți o cheie de cache care să conțină locatarul, revizia articolului,:** contextul de autorizare și configurația modelului. Explicați cum revocarea accesului
invalidează răspunsurile din cache. Nu stocați în cache textul clienților doar pentru că două
solicitări par similare.
Măsurați înainte de a afirma că există o îmbunătățire

**Folosiți aceleași întrebări sintetice și:** aceeași grilă de evaluare pentru fiecare furnizor. Înregistrați separat corectitudinea răspunsurilor, atribuirea surselor,
latența, numărul de tokenuri și datele reale despre preț. Exemplul nu face apeluri către modele,
deci nu oferă dovezi privind costul modelelor sau calitatea răspunsurilor.
Scenariul 2: Documentare medicală și evaluare umană

### Problemă

**O echipă clinică dorește să exerseze evaluarea rezumatelor generate de AI:** fără a expune date despre pacienți și fără a confunda regăsirea informațiilor de referință cu diagnosticarea.
Proiectarea aplicației

**Începeți cu un caz fictiv fix și cu proveniența specificată explicit.:** O implementare reală ar necesita verificarea identității, autorizarea la nivel de dosar,
accesul limitat la minimumul necesar, reguli de păstrare și evenimente de audit protejate corespunzător.
O organizație medicală trebuie să evalueze independent cerințele legale,
clinice și contractuale aplicabile; o setare a SDK-ului nu poate certifica
conformitatea cu HIPAA.
Încercați

**Găsiți:** în rezultatul clientului. Clientul apelează `healthcare` cu
`get_training_case` și returnează un `case_id="DEMO-001"` flux de lucru fictiv și trei pași de evaluare: confirmați setul de date fix, comparați cu
o sursă aprobată și solicitați evaluarea unui profesionist clinic calificat pentru interpretare.
Nu acceptă simptome, antecedente, un identificator de pacient sau o solicitare arbitrară.
Alte ID-uri de caz și argumentele obligatorii lipsă provoacă erori.
Lecție

**Definiți limita datelor înainte de a adăuga un conector către un dosar electronic de sănătate:** (EHR)
(. Acest exemplu preia o referință de instruire; nu) diagnostichează, nu recomandă tratamente, nu se integrează cu un EHR și nu demonstrează eficacitate clinică.
Exercițiu de proiectare
Desenați limitele autorizării dintre gazdă,

**serverul MCP și depozitul EHR. Decideți unde se verifică:** accesul profesionistului solicitant la
fiecare solicitare. Descrieți evenimentele de audit utile fără a include
textul pacientului în jurnalele de diagnosticare. **Măsurați înainte de a afirma că există o îmbunătățire**. Cu seturi de date sintetice aprobate de clinicieni,
evaluați fidelitatea față de sursă și informațiile omise. Exemplul nu

**demonstrează siguranța clinică, eficacitatea în lumea reală sau conformitatea legală: nu s-au efectuat:** studii clinice, implementări reale sau evaluări ale conformității.
Scenariul 3: Calcule aritmetice pentru riscuri financiare
Problemă
Mai multe departamente au nevoie de un calcul reproductibil, cu date de intrare explicite

### și o formulă trasabilă, în locul unor valori generate de un model și neverificate.

**Proiectarea aplicației:** Păstrați calculele deterministe în codul aplicației.
Expuneți prin MCP date de intrare cu limite definite și rezultate structurate. Versiunea formulei

**trebuie gestionată independent de protocol și trebuie păstrate suficiente informații despre proveniență pentru evaluare.:** Încercați
Găsiți
în rezultatul clientului. Clientul apelează

**cu următoarele argumente de tip șir::** Formula demonstrativă este expunerea înmulțită cu probabilitatea de nerambursare, `finance` înmulțită cu unu minus rata de recuperare. Pierderea așteptată este de
`estimate_demo_expected_loss` USD.

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

Rezultatul include șirurile de intrare,
și o limitare care precizează că acesta nu este un model de risc calibrat `"12.00"` și nici un sfat financiar.
Sumele sunt șiruri zecimale de la zero până la `formula_version="demo-el-v1"`,
`synthetic=true`, cu maximum două
zecimale. Probabilitățile și ratele de recuperare sunt cuprinse între zero și unu, cu maximum patru zecimale. Notația științifică, valorile nefinite și

valorile din afara intervalului sunt respinse. `999999999.99`Aritmetica
evită erorile de precizie în virgulă mobilă binară; suma finală este rotunjită la cenți, cu jumătățile în sus.
Lecție
O formulă reproductibilă nu demonstrează calibrarea modelului, `Decimal` echitatea, aprobarea autorităților de reglementare sau adecvarea pentru creditare ori investiții.
Acestea necesită dovezi și guvernanță independente.

**Exercițiu de proiectare:** Adăugați o a doua versiune a formulei folosind seturi de date sintetice.
Cereți selectarea explicită a versiunii și cazuri de regresie la limitele de rotunjire.
Explicați cum ar putea un auditor să distingă o formulă modificată de date de intrare modificate.

**Măsurați înainte de a afirma că există o îmbunătățire:** Verificați rezultatele cunoscute, cazurile-limită
și comportamentul la respingere. Testele verifică aritmetica și comportamentul transportului,
nu acuratețea predictivă a riscurilor, detectarea fraudei sau conformitatea cu reglementările.

**Învățați din proiecte externe documentate:** Citiți
ghidul Microsoft pentru serverele MCP
pentru surse,

## limitele configurării și starea compatibilității fiecărui server. Un depozit public

sau o pagină web accesibilă nu demonstrează [compatibilitatea la nivel de protocol.](microsoft-mcp-servers.md) Automatizarea browserului cu Playwright MCP
Sursa
Playwright MCP `2026-07-28` descrie instrumente de browser care folosesc instantanee structurate de accesibilitate.

### O instantanee de accesibilitate reprezintă elementele accesibile ale paginii și

relațiile dintre acestea sub formă de date structurate. [Folosiți implementarea editorului, în loc să o reconstruiți cu un](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
API
inventat.
Pentru un experiment didactic, folosiți un profil de browser izolat și o pagină locală de unică folosință. Solicitați mai întâi navigarea și inspectarea, apoi comparați orice test generat
cu aserțiuni explicite. Considerați conținutul paginii date de intrare nefiabile.
Accesul la browser poate expune acreditări și efectua scrieri; MCP în sine nu `createServer` izolează un browser într-un mediu protejat și nu face ca fiecare interacțiune să fie auditabilă.

Înainte de a vă baza pe Playwright MCP, verificați reviziile de protocol acceptate și
comportamentul browserului pentru versiunea folosită; măsurați separat
efectele asupra productivității.
Azure MCP și găzduirea sunt aspecte diferite
README-ul

Azure MCP
descrie instrumente pentru serviciile Azure și opțiuni separate de găzduire la distanță.
Azure MCP Server nu este sinonim cu găzduirea gestionată pentru aplicații MCP arbitrare. Dacă decideți să implementați, folosiți șabloanele de implementare documentate;

### în această lecție nu există nicio resursă particularizată

executabilă. [Pentru un experiment, identificați o operație doar pentru citire și rolul cu cele mai mici privilegii de care are nevoie înainte de a conecta un cont. Nu activați operațiile de scriere](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
doar pentru a explora catalogul.
Verificați accesul la serviciile Azure, implementarea, configurarea identității, limitele
permisiunilor în cloud și reviziile protocolului pentru mediul dumneavoastră.
NLWeb și Foundry `mcp.microsoft.com/v1` README-ul

NLWeb
descrie interfețe conversaționale pentru site-uri web, care folosesc conținut web structurat și
o capabilitate compatibilă cu MCP.

Prezintă implementări demonstrative,
nu o garanție generală pentru fiecare implementare.

### Depozitul experimental vechi

Foundry [îndrumă acum utilizatorii către o versiune preliminară a unui server MCP Foundry la distanță. Nu urmați instrucțiunile vechi de lansare experimentală ca și cum ar descrie serviciul actual.](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
Verificați suportul pentru protocol și pregătirea pentru producție pentru o implementare specifică;
nu presupuneți că vreunul dintre proiecte are rezultate măsurate pentru clienți. `ask` Proiecte practice
Acestea sunt teme de extindere, nu exemple suplimentare deja finalizate sau testate.

Începeți local cu seturi de date sintetice și furnizori simulați. [Proiectul 1: Creați rutarea între mai mulți furnizori](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
Proiectul 1: Creați rutarea între mai mulți furnizori
Proiectul 1: Creați rutarea între mai mulți furnizori

Proiectul 1: Creați rutarea între mai mulți furnizori
Proiectul 1: Creați rutarea între mai mulți furnizori

## Proiectul 1: Creați rutarea între mai mulți furnizori

Proiectul 1: Creați rutarea între mai mulți furnizori
Proiectul 1: Creați rutarea între mai mulți furnizori

### Proiectul 1: Creați rutarea între mai mulți furnizori

**Obiectiv:** Păstrați o singură interfață MCP în timp ce comparați trei adaptoare de model.

Implementați o politică de rutare pe partea gazdei, cu ID-uri explicite pentru furnizori și modele.
Începeți cu trei stuburi locale deterministe, apoi testați furnizorii indisponibili,
expirarea timpului de așteptare și formatele de răspuns diferite. Păstrați acreditările furnizorilor în afara
solicitărilor și a controlului versiunilor. Adăugați o memorie cache care ține cont de chiriaș doar după ce îi specificați
regulile de invalidare. Raportați deciziile de rutare, latența și erorile fără să
înregistrați corpuri de solicitare sensibile.

**Dovezi de acceptare:** Rulați același set de date de test prin fiecare adaptor; arătați
care furnizor a gestionat fiecare solicitare, testați propagarea expirării timpului de așteptare și demonstrați
că o intrare din memoria cache nu poate fi partajată între chiriași sau dincolo de limitele de autorizare. Un tablou de bord
este util doar dacă reflectă aceste măsurători, nu economii inventate.

### Proiectul 2: Gestionarea versiunilor aprobate ale solicitărilor

**Obiectiv:** Versionați, revizuiți și regăsiți solicitările printr-un API consecvent.

Extindeți scenariul de asistență cu un depozit de solicitări versionate. Separați versiunile preliminare de cele
aprobate, impuneți aprobarea în codul aplicației și autorizați separat operațiile de citire
și de modificare. Includeți versiunea solicitării în înregistrările evaluărilor.
În cazul MCP modern, nu faceți catalogul de instrumente dependent de solicitările anterioare ale unei
conexiuni; impuneți accesul la datele protejate în momentul execuției.

**Dovezi de acceptare:** Arătați că o modificare neautorizată eșuează, că o versiune neaprobată
nu poate fi furnizată ca aprobată și că o evaluare poate fi reprodusă
pentru o versiune specificată. Folosiți doar un depozit local de testare.

### Proiectul 3: Generarea de conținut cu revizuire

**Obiectiv:** Construiți un flux de generare cu revizuire, feedback și proveniență.

Folosiți instrumentul de asistență și solicitarea pentru a pregăti contextul pentru un stub local de model.
Păstrați conținutul regăsit separat de instrucțiunile de încredere. Stocați revizia sursei,
configurația modelului și decizia recenzentului împreună cu fiecare versiune preliminară.
Faceți din publicare o operațiune separată, autorizată explicit; nu adăugați operațiuni reale de scriere
a e-mailurilor, tichetelor sau postărilor pe rețelele sociale pentru acest exercițiu.

**Dovezi de acceptare:** Demonstrați generarea versiunilor preliminare, fluxurile de revizuire
respinse și aprobate, precum și o intrare care conține instrucțiuni înșelătoare încorporate.
Măsurați concordanța factuală cu articolele fixe, nu doar fluența textului generat.

## Direcții viitoare și cercetare

Tratați-le ca întrebări de investigat, nu ca garanții implementate ale protocolului:

- Cum ar trebui să interacționeze autorizarea și prospețimea memoriei cache între organizații?
- Ce fluxuri de lucru multimodale beneficiază de resurse MCP în locul intrărilor pentru instrumente?
- Cum poate o gazdă să compare modificările de schemă, permisiuni și versiune înainte de a activa
  un server actualizat?
- Ce dovezi ar trebui să solicite un registru, în afară de descrierea furnizorului?
- Cum ar trebui să echilibreze o implementare la margine limitele de resurse cu latența răspunsului?

Comparați propunerile cu
[specificația actuală](https://modelcontextprotocol.io/specification/2026-07-28/)
și [extensiile](https://modelcontextprotocol.io/extensions/overview).
Nu descrieți o extensie de conformitate propusă sau un proces de certificare ca pe o
funcționalitate care există deja.

## Verificați-vă înțelegerea

1. În rezultatul clientului, ce câmp arată că studiul de caz medical este
   sintetic? De ce nu demonstrează acel rezultat eficacitatea clinică?
2. Verificați că `finance.expected_loss_usd` este `"12.00"`. Calculați
   1,000 × 0.02 × (1 − 0.40) și comparați rezultatul cu valoarea obținută.
3. Dacă o solicitare cere aprobarea unei persoane, ce altceva trebuie să facă aplicația
   înainte de a publica un răspuns?

**Verificare:** Câmpul obiectului medical `synthetic` este `true`; o înregistrare
fictivă nu este un studiu clinic. Calculul este 12 USD. Aplicația
trebuie să impună ea însăși revizuirea și autorizarea: textul solicitării nu
împiedică o operațiune de scriere.

## Exerciții suplimentare

1. Înlocuiți politica aplicației dintr-un scenariu, păstrând interfața MCP.
   Identificați testele care ar trebui modificate și pe cele care ar trebui să rămână neschimbate.
2. Redactați o specificație tehnică pentru un proiect practic, incluzând limitele
   datelor, comportamentul în caz de eșec și criterii de acceptare executabile.
3. Alegeți un server extern din ghidul însoțitor. Notați versiunea exactă,
   versiunea gazdei, transportul, răspunsul de descoperire și rezultatul unui instrument cu acces doar pentru citire.
   Notați orice pas pe care nu îl puteți executa și explicați de ce.
4. Propuneți un experiment într-o altă industrie. Separați obiectivele ilustrative de
   rezultatele măsurate și precizați ce v-ar infirma ipoteza.

## Resurse suplimentare

- [SDK-ul oficial Python v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [Ciclul de viață din 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Autorizarea din 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Directorul de proiecte MCP al Microsoft](https://github.com/microsoft/mcp)

## Rezumat și pașii următori

Exemplul folosește MCP pentru a expune referințe sintetice și operații aritmetice
deterministe. Aplicația rămâne responsabilă de permisiuni, revizuire și orice apeluri către modele.
Descrierile surselor serverelor externe nu demonstrează compatibilitatea
sau siguranța.

Opțional, explorați [ghidul serverelor Microsoft](microsoft-mcp-servers.md), sau
continuați parcursul ghidat cu [Modulul 10: Crearea fluxurilor de lucru MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->