# Lecții din adoptarea timpurie

[![Videoclip introductiv despre lecțiile primilor utilizatori MCP](../../../translated_images/ro/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Folosiți sursa versiunii de mai jos dacă videoclipul prezintă sintaxa mai veche a SDK-ului.

MCP standardizează accesul la instrumente, resurse și prompturi. Nu selectează un
model, nu impune conformitatea cu standardele din industrie și nu garantează, de unul singur, că acțiunile unui instrument sunt sigure.
Acest modul distinge între **scenarii de învățare ilustrative** și **proiecte externe
documentate**, apoi transformă scenariile într-o aplicație locală executabilă.

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar, cu îndrumări accesibile începătorilor. **Durată:** 20–40 de minute
pentru lecția de bază și exercițiul local, fără a include configurarea și descărcările. Proiectele
opționale necesită mai mult timp.

## Înainte de a începe

Continuați de la [Modulul 06: Comunitate și contribuții](../06-CommunityContributions/README.md).
Recapitulați conceptele și asigurați-vă că știți cum se îmbină o gazdă, un client, un server, un instrument, o resursă și un
prompt.
Dacă acestea nu vă sunt familiare, recitiți [Conceptele de bază](../01-CoreConcepts/README.md).
Exercițiul local necesită Python și un terminal; instrucțiunile de
[configurare](samples/python/README.md) enumeră versiunile. Nu este nevoie de un cont
cloud sau de date reale ale clienților.

În această lecție, un **set de date fix** înseamnă date de testare fixe, **rutarea modelelor** înseamnă
alegerea furnizorului de modele care gestionează o solicitare, iar **autorizarea** înseamnă
verificarea dacă unei identități i se permite să efectueze o acțiune.
Un **SDK** este un kit de dezvoltare software, o **schemă** descrie structura
datelor, iar un **transport** transportă mesaje între un client și un server.
**JSON-RPC** este formatul de mesaje pe care MCP îl folosește pentru solicitări, răspunsuri și
notificări; **metadatele** sunt informații suplimentare atașate unui mesaj.
Un **cache** stochează temporar rezultate pentru reutilizare; un **locatar** este o
organizație sau un alt client izolat.

Urmați acest traseu: rulați clientul local, citiți cele trei scenarii, verificați-vă
înțelegerea, apoi decideți dacă doriți să explorați
[ghidul serverelor Microsoft](microsoft-mcp-servers.md). Ghidul este o
ramificație opțională înainte de a continua cu [Modulul 10: Crearea fluxurilor de lucru MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Obiectivele de învățare

La sfârșitul acestui modul, veți putea:

- Să analizați cerințele de integrare pentru asistența clienților, domeniul medical și cel financiar.
- Să creați și să testați o aplicație MCP cu instrumente, resurse și prompturi.
- Să distingeți capabilitățile protocolului de politicile gazdei, ale furnizorului și de autorizare.
- Să evaluați o implementare externă pe baza surselor și a dovezilor executabile.
- Să concepeți experimente pentru rutare, gestionarea prompturilor și generarea supusă revizuirii.

## Rulați aplicația de învățare

Începeți cu exemplul [Python](samples/python/README.md). Folosește doar
`mcp==2.3.0` SDK-ul oficial și date sintetice. Nu sunt necesare cont, cheie API, descărcare de model,
fișă de pacient, bază de date sau resursă contra cost.

Serverul [server](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) expune trei instrumente doar pentru citire, o resursă
și un prompt. Clientul [client](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) pornește serverul prin
intrare și ieșire standard (stdio), îi descoperă capabilitățile și apelează fiecare
funcționalitate. Urmați README-ul exemplului pentru a-l rula o dată, apoi păstrați deschisă ieșirea JSON
în timp ce citiți scenariile de mai jos. Dacă descoperirea expiră, consultați
secțiunea de depanare a exemplului și folosiți valorile așteptate enumerate pentru a urmări
conceptele în timp ce investigați eroarea.

Un singur limbaj executabil face ca lecțiile din domeniu să fie comparabile. Pentru alte limbaje,
studiați implementările funcționale din versiunile
[C# ale exemplului](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
și [Java](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Acestea sunt artefacte distincte ale Modulului 04, nu implementări în C sau#/Java ale
scenariilor din Modulul 07.

### Ce s-a schimbat în protocol

Jurnalul de modificări [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
descrie modificările relevante pentru aceste exemple. SDK-ul gestionează mesajele protocolului,
permițând codului aplicației să se concentreze asupra instrumentelor și datelor sale.

- Solicitările moderne sunt autonome; nu necesită o
  `initialize`/`notifications/initialized` negociere inițială sau o sesiune la nivelul protocolului.
- `server/discover` anunță versiunile și capabilitățile acceptate.
- Fiecare solicitare include versiunea protocolului și capabilitățile clientului în `_meta`.
  Rezultatele includ `resultType` pentru a-și indica tipul. Pentru rezultatele care pot fi memorate în cache,
  `ttlMs` indică timpul de prospețime în milisecunde, iar `cacheScope` arată
  dacă răspunsul este destinat să fie public sau privat.
- Resursele lipsă folosesc JSON-RPC `-32602`; reviziile neacceptate folosesc `-32022`.
- Solicitările Streamable HTTP necesită `Mcp-Method` și, după caz, `Mcp-Name`.
  Acest exemplu folosește stdio și **nu testează antetele HTTP sau autorizarea la distanță**.
- Aplicațiile noi nu ar trebui să adopte Roots, Sampling sau Logging, care sunt învechite.
  Păstrați apelurile către furnizorii de modele în aplicație, iar mesajele de diagnosticare stdio pe stderr.

SDK-ul gestionează plicurile. Python `Client(mode="2026-07-28")` de unul singur nu constituie
dovadă a descoperirii: acel mod inițializează un rezultat local de descoperire. Exemplul
trimite explicit cererea de descoperire către procesul secundar și adoptă răspunsul validat.
SDK-ul poate accepta și clienți mai vechi; acesta nu este un exemplu de respingere a versiunilor vechi.

## Trei scenarii ilustrative

Acestea sunt **scenarii de instruire inventate**, nu relatări despre clienți nominalizați sau anonimi
. Nu există dovezi privind reducerea costurilor, îmbunătățiri clinice,
accelerarea implementării sau certificarea conformității.

### Scenariul 1: Asistență pentru clienții unei întreprinderi

**Problemă:** Echipe diferite de asistență doresc răspunsuri consecvente, experimentând în același timp
cu furnizori diferiți de modele. Cunoștințele comune nu ar trebui să depindă de datele de
antrenare ale unui model și nici să-i permită acestuia să actualizeze conturile clienților.

**Proiectarea aplicației:** Puneți articolele de asistență aprobate la dispoziție printr-un instrument doar pentru citire,
faceți vizibile reviziile lor și expuneți un prompt de revizuire reutilizabil. Gazda
alege modelul și prezintă răspunsul propus unui evaluator. Un instrument separat pentru
scrierea tichetelor, dacă va fi adăugat ulterior, necesită propria politică de autorizare și confirmare;
un prompt care solicită aprobare nu este un mecanism de aplicare a regulilor.

**Încercați:** În ieșirea clientului, găsiți `support`. Clientul apelează
`lookup_support_article` cu `topic="billing"`.
Rezultatul conține articolul `KB-DEMO-001`, revizia acestuia, îndrumările fixe și
`requires_human_review=true`. Subiectul `account_access` avertizează să nu se solicite
parole sau tokenuri de acces. Subiectele necunoscute generează erori explicite ale instrumentului.

Promptul `review_support_response` include articolul și revizia selectate.
Preluarea unui prompt nu rulează un model și nu trimite un răspuns clientului. Resursa
`training://scenarios` descrie setul de date fix și limitele datelor.

**Lecție:** MCP standardizează interfața pentru contextul aprobat. Rutarea modelelor,
stocarea acreditărilor, izolarea cache-ului, aplicarea revizuirii și
permisiunile sistemului de tichete rămân responsabilități ale aplicației. Adnotările instrumentelor sunt indicii,
nu controale de acces.

**Exercițiu de proiectare:** Propuneți o cheie de cache care să conțină locatarul, revizia articolului,
contextul de autorizare și configurația modelului. Explicați cum revocarea accesului
invalidează răspunsurile din cache. Nu memorați în cache textul clienților doar pentru că două
solicitări par similare.

**Măsurați înainte de a afirma că există o îmbunătățire:** Folosiți aceleași întrebări sintetice și
aceleași criterii de evaluare pentru fiecare furnizor. Înregistrați separat corectitudinea răspunsurilor, atribuirea surselor,
latența, numărul de tokenuri și datele efective de tarifare. Exemplul nu face apeluri către modele,
deci nu oferă dovezi despre costurile modelelor sau calitatea răspunsurilor.

### Scenariul 2: Referințe medicale și evaluare umană

**Problemă:** O echipă clinică dorește să exerseze evaluarea rezumatelor generate de IA
fără a expune date despre pacienți sau a confunda preluarea referințelor cu diagnosticul.

**Proiectarea aplicației:** Începeți cu un caz fictiv fix și cu proveniența precizată explicit.
O implementare reală ar necesita verificarea identității, autorizarea la nivel de dosar,
accesul limitat la strictul necesar, reguli de păstrare și evenimente de audit
protejate corespunzător. O organizație medicală trebuie să evalueze independent cerințele juridice,
clinice și contractuale aplicabile; o setare a SDK-ului nu poate certifica
conformitatea cu HIPAA.

**Încercați:** Găsiți `healthcare` în ieșirea clientului. Clientul apelează
`get_training_case` cu `case_id="DEMO-001"` și returnează un
flux de lucru fictiv și trei pași de revizuire: confirmați setul de date fix, comparați-l cu
o sursă aprobată și solicitați o evaluare clinică de specialitate pentru interpretare.
Nu acceptă simptome, antecedente, identificatori de pacienți sau interogări arbitrare.
Alte ID-uri de caz și argumentele obligatorii lipsă generează erori.

**Lecție:** Definiți limitele datelor înainte de a adăuga un conector pentru dosare electronice de sănătate
(DES) . Acest exemplu preia o referință de instruire; nu
diagnostichează, nu recomandă tratament, nu se integrează cu un DES și nu demonstrează
eficacitatea clinică.

**Exercițiu de proiectare:** Desenați limitele autorizării dintre gazdă, serverul MCP
și depozitul DES. Decideți unde se verifică accesul profesionistului care face solicitarea
la **fiecare solicitare**. Descrieți evenimente de audit utile fără a include
textul pacientului în jurnalele de diagnosticare.

**Măsurați înainte de a afirma că există o îmbunătățire:** Cu seturi de date sintetice
aprobate de clinicieni, evaluați fidelitatea față de sursă și informațiile omise. Exemplul nu
demonstrează siguranța clinică, eficacitatea în condiții reale sau conformitatea legală: nu au fost realizate
studii clinice, implementări reale sau evaluări ale conformității.

### Scenariul 3: Calcule aritmetice pentru riscuri financiare

**Problemă:** Mai multe departamente au nevoie de un calcul reproductibil, cu date de intrare explicite
și o formulă trasabilă, nu de cifre generate de un model și neverificate.

**Proiectarea aplicației:** Păstrați calculele deterministe în codul aplicației.
Expuneți prin MCP date de intrare limitate și rezultate structurate. Versiunea formulei
trebuie gestionată independent de protocol, iar proveniența trebuie păstrată suficient pentru evaluare.

**Încercați:** Găsiți `finance` în ieșirea clientului. Clientul apelează
`estimate_demo_expected_loss` cu aceste argumente de tip șir:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

Formula demonstrativă este expunerea înmulțită cu probabilitatea de neplată,
înmulțită cu unu minus rata de recuperare. Pierderea așteptată este de `"12.00"` USD.
Rezultatul include șirurile de intrare, `formula_version="demo-el-v1"`,
`synthetic=true`și o limitare care precizează că acesta nu este un model de risc
calibrat și nici consultanță financiară.

Sumele sunt șiruri zecimale între zero și `999999999.99`, cu cel mult două
zecimale. Probabilitățile și ratele de recuperare sunt între zero și unu, cu
cel mult patru zecimale. Notația științifică, valorile nefinite și
valorile din afara intervalului sunt respinse. `Decimal` aritmetica evită erorile de precizie ale
virgulei mobile binare; suma finală se rotunjește la cenți, jumătatea în sus.

**Lecție:** O formulă reproductibilă nu demonstrează calibrarea modelului,
echitatea, aprobarea de reglementare sau adecvarea pentru creditare ori investiții.
Acestea necesită dovezi și guvernanță independente.

**Exercițiu de proiectare:** Adăugați o a doua versiune a formulei folosind seturi de date sintetice.
Solicitați selectarea explicită a versiunii și cazuri de regresie pentru limitele de rotunjire.
Explicați cum ar putea un auditor să distingă între o formulă modificată și date de intrare modificate.

**Măsurați înainte de a afirma că există o îmbunătățire:** Verificați rezultatele cunoscute, cazurile-limită
și comportamentul la respingere. Testele verifică aritmetica și comportamentul transportului,
nu acuratețea predictivă a riscului, detectarea fraudei sau conformitatea cu reglementările.

## Învățați din proiecte externe documentate

Citiți [ghidul serverelor MCP Microsoft](microsoft-mcp-servers.md) pentru a consulta sursele,
limitele configurării și starea compatibilității fiecărui server. Un depozit public
sau o pagină web accesibilă nu demonstrează `2026-07-28` compatibilitatea la nivel de protocol.

### Automatizarea browserului cu Playwright MCP

Sursa [Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
descrie instrumente pentru browser care folosesc instantanee structurate de accesibilitate.
O instantanee de accesibilitate reprezintă elementele accesibile ale paginii și
relațiile dintre acestea sub formă de date structurate.
Folosiți implementarea editorului, în loc să o reconstruiți cu un API
inventat `createServer` .

Pentru un experiment de învățare, folosiți un profil de browser izolat și o pagină locală temporară.
Solicitați mai întâi navigarea și inspectarea, apoi comparați orice test generat
cu aserțiuni explicite. Tratați conținutul paginilor ca intrare nefiabilă.
Accesul la browser poate expune acreditări și poate efectua modificări; MCP în sine nu
izolează un browser într-un sandbox și nu face fiecare interacțiune auditabilă.

Înainte de a vă baza pe Playwright MCP, verificați reviziile de protocol acceptate și
comportamentul browserului pentru versiunea folosită; evaluați separat efectele asupra
productivității.

### Azure MCP și găzduirea sunt aspecte diferite

README-ul [Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
descrie instrumente pentru serviciile Azure și opțiuni distincte de găzduire la distanță.
Azure MCP Server nu este sinonim cu găzduirea gestionată a unor aplicații MCP arbitrare.
Dacă decideți să implementați, folosiți șabloanele de implementare documentate;
în această lecție nu există nicio resursă `mcp.microsoft.com/v1` personalizată executabilă.

Pentru un experiment, identificați o singură operațiune doar pentru citire și rolul cu cele mai mici privilegii
necesare înainte de a conecta un cont. Nu activați operațiuni de scriere
doar pentru a explora catalogul.

Verificați accesul la serviciile Azure, implementarea, configurarea identității, limitele
permisiunilor cloud și reviziile protocolului pentru mediul dumneavoastră.

### NLWeb și Foundry

README-ul [NLWeb](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
descrie interfețe conversaționale pentru site-uri web, care folosesc conținut web structurat și
o capabilitate compatibilă cu MCP `ask` . Prezintă implementări demonstrative de concept,
nu o garanție generală pentru fiecare implementare.

Vechiul depozit experimental [Foundry](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
îndrumă acum utilizatorii către o versiune preliminară a serverului MCP Foundry la distanță. Nu urmați
vechile instrucțiuni experimentale de lansare ca și cum ar descrie serviciul actual.

Verificați compatibilitatea cu protocolul și pregătirea pentru producție pentru o anumită implementare;
nu presupuneți că vreunul dintre proiecte a măsurat rezultatele pentru clienți.

## Proiecte practice

Acestea sunt exerciții de extindere, nu exemple suplimentare finalizate sau testate.
Începeți local, folosind seturi de date sintetice și furnizori simulați.

### Proiectul 1: Creați rutarea între mai mulți furnizori

**Obiectiv:** Păstrați o singură interfață MCP, comparând în același timp trei adaptoare de modele.

Implementați o politică de rutare pe partea gazdei, cu ID-uri explicite pentru furnizori și modele.
Începeți cu trei substituenți locali deterministici, apoi testați furnizorii indisponibili,
expirarea timpului de așteptare și formatele de răspuns diferite. Păstrați acreditările furnizorilor în afara
solicitărilor și a sistemului de control al versiunilor. Adăugați o memorie cache cu separare pe chiriași numai după ce specificați regulile de
invalidare. Raportați deciziile de rutare, latența și erorile fără a
înregistra corpurile solicitărilor care conțin informații sensibile.

**Dovezi de acceptare:** Rulați același set de cazuri de testare prin fiecare adaptor; arătați
care furnizor a gestionat fiecare solicitare, testați propagarea expirării timpului de așteptare și demonstrați
că o intrare din memoria cache nu poate fi partajată între chiriași sau peste limitele de autorizare. Un tablou de bord
este util numai dacă reflectă aceste măsurători, nu economii inventate.

### Proiectul 2: Gestionarea versiunilor aprobate ale solicitărilor

**Obiectiv:** Gestionați versiunile, revizuiți și preluați solicitările printr-un API consecvent.

Extindeți scenariul de asistență cu un depozit de solicitări cu versiuni. Separați versiunile ciornă de cele
aprobate, impuneți aprobarea în codul aplicației și autorizați separat citirile
și modificările. Includeți versiunea solicitării în înregistrările evaluărilor.
Pentru MCP modern, nu faceți catalogul de instrumente dependent de solicitările anterioare ale unei conexiuni;
impuneți accesul la datele protejate în momentul execuției.

**Dovezi de acceptare:** Arătați că o modificare neautorizată eșuează, că o versiune neaprobată
nu poate fi furnizată ca aprobată și că o evaluare poate fi reprodusă
pentru o versiune specificată. Folosiți numai un depozit local de testare.

### Proiectul 3: Generarea de conținut cu revizuire

**Obiectiv:** Construiți un flux de lucru pentru generare, cu revizuire, feedback și proveniență.

Folosiți instrumentul și solicitarea de asistență pentru a pregăti contextul pentru un substituent local de model.
Păstrați conținutul preluat separat de instrucțiunile de încredere. Stocați revizia sursei,
configurația modelului și decizia recenzentului împreună cu fiecare ciornă.
Faceți din publicare o operație separată, autorizată explicit; nu adăugați scrieri reale
de e-mailuri, tichete sau postări pe rețelele sociale în acest exercițiu.

**Dovezi de acceptare:** Demonstrați generarea ciornelor, fluxurile de revizuire respinse și aprobate
și o intrare care conține instrucțiuni încorporate înșelătoare.
Măsurați concordanța factuală cu articolele prestabilite, nu doar fluența răspunsului.

## Direcții viitoare și cercetare

Tratați-le ca întrebări de investigat, nu ca garanții implementate ale protocolului:

- Cum ar trebui să interacționeze autorizarea și prospețimea memoriei cache între organizații?
- Ce fluxuri de lucru multimodale beneficiază de resurse MCP în locul intrărilor instrumentelor?
- Cum poate o gazdă să compare modificările de schemă, permisiuni și versiuni înainte de a activa
  un server actualizat?
- Ce dovezi ar trebui să solicite un registru, pe lângă descrierea editorului?
- Cum ar trebui ca o implementare la marginea rețelei să echilibreze limitele de resurse cu latența răspunsului?

Comparați propunerile cu
[specificația actuală](https://modelcontextprotocol.io/specification/2026-07-28/)
și [extensiile](https://modelcontextprotocol.io/extensions/overview).
Nu descrieți o extensie de conformitate propusă sau un proces de certificare ca pe o
funcționalitate care există deja.

## Verificați-vă înțelegerea

1. În rezultatul clientului, ce câmp arată că exemplul din domeniul sănătății este
   sintetic? De ce nu demonstrează acest rezultat eficacitatea clinică?
2. Verificați dacă `finance.expected_loss_usd` este `"12.00"`. Calculați
   1,000 × 0.02 × (1 − 0.40) și comparați-l cu rezultatul.
3. Dacă o solicitare cere aprobarea unei persoane, ce altceva trebuie să facă aplicația
   înainte de a publica un răspuns?

**Verificați:** Obiectul din domeniul sănătății are câmpul `synthetic` cu valoarea `true`; un caz de testare fictiv
nu este un studiu clinic. Calculul este de 12 USD. Aplicația
trebuie să impună ea însăși revizuirea și autorizarea: doar textul solicitării nu
împiedică o scriere.

## Exerciții suplimentare

1. Înlocuiți politica aplicației dintr-un scenariu, păstrând interfața MCP.
   Identificați testele care ar trebui să se schimbe și pe cele care ar trebui să rămână neschimbate.
2. Scrieți o specificație tehnică pentru unul dintre proiectele practice, incluzând limitele
   datelor, comportamentul în caz de eșec și criterii de acceptare executabile.
3. Alegeți un server extern din ghidul însoțitor. Înregistrați versiunea exactă,
   versiunea gazdei, transportul, răspunsul de descoperire și rezultatul unui instrument cu acces doar pentru citire.
   Înregistrați orice pas pe care nu îl puteți executa și explicați de ce.
4. Propuneți un experiment într-o altă industrie. Separați obiectivele ilustrative de
   rezultatele măsurate și precizați ce v-ar infirma ipoteza.

## Resurse suplimentare

- [SDK-ul Python oficial v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [Ciclul de viață din 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Autorizarea din 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Directorul de proiecte MCP al Microsoft](https://github.com/microsoft/mcp)

## Rezumat și pașii următori

Exemplul folosește MCP pentru a expune referințe sintetice și operații aritmetice
deterministe. Aplicația rămâne responsabilă de permisiuni, revizuire și orice apeluri
către modele. Descrierile surselor serverelor externe nu demonstrează compatibilitatea
sau siguranța.

Opțional, explorați [ghidul serverelor Microsoft](microsoft-mcp-servers.md), sau
continuați parcursul ghidat cu [Modulul 10: Construirea fluxurilor de lucru MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->