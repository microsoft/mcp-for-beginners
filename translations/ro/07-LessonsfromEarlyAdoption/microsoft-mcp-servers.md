# Servere MCP Microsoft: capabilități și experimente sigure

Folosiți acest ghid pentru a alege o integrare documentată și a concepe un prim
experiment sigur. Nu este o certificare pentru producție, o matrice de compatibilitate derivată
din execuție sau un clasament bazat pe productivitatea măsurată.

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar, cu îndrumări accesibile începătorilor. **Durată:** 20–40 de minute
pentru a compara integrări și a planifica un experiment, fără a include configurarea, descărcările
și furnizarea resurselor cloud.

## Înainte de a începe

Parcurgeți mai întâi [Lecții din adoptarea timpurie](README.md) și rulați
[exemplul local](samples/python/README.md). Ar trebui să recunoașteți o gazdă MCP,
un client, un server și un instrument și să înțelegeți că permisiunile sunt aplicate în afara
protocolului. Acest ghid este o ramură opțională; citirea și compararea
surselor nu necesită un cont sau instalare.

Un **punct final** este o adresă pe care un client o folosește pentru a accesa un serviciu. O
**schemă** descrie intrările și ieșirile așteptate, iar un **locatar** este o
organizație sau un alt client izolat. Un **transport** transmite mesaje
între un client și un server. Un domeniu de **autorizare** descrie accesul
solicitat pentru o operațiune.

Testele exemplului local nu stabilesc dacă integrările externe sau răspunsurile lor de
descoperire acceptă `2026-07-28`. Verificați documentația editorului
și testați versiunea specifică pe care intenționați să o utilizați.

## Obiective de învățare

- Corelați scopul documentat al unui instrument cu o sarcină de dezvoltare.
- Deosebiți dovezile din surse, instalarea, compatibilitatea protocolului și rezultatele.
- Configurați o gazdă fără a acorda acces inutil la date sau drepturi de scriere.
- Planificați o verificare reproductibilă, doar pentru citire, a integrării.

## Înțelegeți delimitările

O gazdă MCP se conectează la servere pentru a descoperi și apela instrumente sau a prelua context.
Modelul poate propune o acțiune, însă gazda, serverul și serviciul din spate
trebuie să aplice permisiunile corespunzătoare. Mesajele standardizate nu fac
servere diferite la fel de demne de încredere, sigure, actuale sau interschimbabile.

De exemplu, „rezumă problemele deschise din acest depozit de testare” și „închide acele
probleme” au consecințe diferite. Începeți cu solicitarea doar pentru citire și
confirmați ce cont, depozit și instrument vor fi folosite. Tratați textul problemelor
preluate, documentele și paginile web ca date nefiabile, nu ca instrucțiuni.

## Conectați-vă prin gazda dvs.

Pentru VS Code, urmați instrucțiunile actuale pentru
[serverul MCP](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
Folosiți fluxul ghidat de configurare a serverului și selectați domeniul dorit pentru utilizator sau
spațiul de lucru. Nu introduceți o definiție de server copiată în `settings.json`
fără a verifica formatul actual de configurare al gazdei. Verificați comanda sau punctul final al
editorului, versiunea pachetului și permisiunile înainte de
a-l porni.

Pentru Visual Studio, urmați
[documentația MCP pentru Visual Studio](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Formatele de configurare și capacitățile disponibile diferă între gazde; o configurație
VS Code nu este o configurație MCP universală.

Folosiți o versiune publicată, verificată și fixată pentru experimente reproductibile. Păstrați datele de autentificare
în afara conversațiilor și a configurațiilor comise în depozit. Nu aprobați un server sau un instrument
doar pentru că apare aici.

## Zece integrări documentate

În fiecare secțiune, termenul **documentat** înseamnă că sursa editorului indicată descrie
capacitatea. Nu garantează compatibilitatea sau creșterea productivității.

### 1. Microsoft Learn MCP Server

**Documentat:** Fișierul README al
[editorului](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
enumeră `microsoft_docs_search`, `microsoft_docs_fetch`, precum și
`microsoft_code_sample_search`, și punctul final la distanță
`https://learn.microsoft.com/api/mcp`.

**Experiment de învățare:** Căutați un API și preluați articolul citat.
Verificați versiunea pachetului și compilați un exemplu minimal înainte de a accepta codul
generat pe baza rezultatului. Preluarea facilitează accesul la surse; nu
garantează că răspunsul modelului este corect sau că toată documentația este actuală.

Verificați separat descoperirea prin protocolul modern, rezultatele instrumentelor în timp real, compatibilitatea gazdei și
acuratețea codului generat. Documentația publică nu stabilește
revizia protocolului punctului final.

### 2. Azure MCP Server

**Documentat:** Fișierul README pentru
[Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
descrie instrumente pentru serviciile Azure, configurarea locală și opțiuni de găzduire autonomă la distanță.
Proiectul se află acum în `microsoft/mcp`; nu îl confundați cu o platformă gestionată de
găzduire pentru aplicații MCP arbitrare.

**Experiment de învățare:** Într-un abonament temporar, identificați o operațiune doar pentru citire de
enumerare a resurselor și rolul minim necesar. Verificați schema descoperită
și domeniul de acces solicitat înainte de a o invoca. Administrarea resurselor poate
genera costuri sau modifica infrastructura; o solicitare în limbaj natural nu reprezintă o
barieră de siguranță.

Verificați instalarea, accesul la cloud, aplicarea rolurilor, `2026-07-28` compatibilitatea
și dacă codul Azure generat respectă practicile actuale înainte de a vă baza pe
integrare.

### 3. GitHub MCP Server

**Documentat:** Fișierul README pentru
[GitHub](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
descrie accesul la distanță și local la depozite, probleme, cereri de extragere și
informații despre fluxurile de lucru. Instrumentele disponibile depind de configurare și autorizare.
Acest server nu este aceeași funcționalitate ca agentul de programare GitHub.

**Experiment de învățare:** Citiți probleme dintr-un depozit temporar și solicitați un
rezumat cu citări. Verificați depozitul, identitatea și instrumentele selectate. Lăsați dezactivate funcțiile de comentare,
îmbinare și scriere în fluxurile de lucru, cu excepția cazului în care sunt necesare separat.

Verificați instalarea, descoperirea modernă, execuția autentificată și fluxurile de lucru între instrumente
în mediul dvs. Limitarea setului de instrumente necesită și permisiuni la nivelul serviciului
din spate; nu înlocuiește datele de autentificare cu privilegii minime.

### 4. Azure DevOps MCP Server

**Documentat:** Fișierul README pentru
[Azure DevOps](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
descrie elemente de lucru, compilări, depozite și un server la distanță recomandat.
Face distincția între acel serviciu și serverul local opțional stdio și le recomandă
utilizatorilor locali existenți să planifice migrarea.

**Experiment de învățare:** Citiți elementele de lucru din iterația curentă într-un proiect
de testare. Verificați selectarea organizației și a proiectului înainte de fiecare solicitare;
excludeți actualizarea elementelor de lucru și executarea pipeline-urilor din primul experiment.

Verificați instalarea, compatibilitatea cu politicile organizației, execuția instrumentelor și
`2026-07-28` compatibilitatea cu serverul local sau la distanță ales.

### 5. MarkItDown MCP Server

**Documentat:** Fișierul README pentru
[MarkItDown MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
descrie `convert_to_markdown(uri)` și avertizează că serverul este destinat
utilizării locale cu agenți locali de încredere. Pachetul Python este `markitdown-mcp`.

**Experiment de învățare:** Convertiți un document sintetic de mici dimensiuni, apoi comparați
titlurile, tabelele, linkurile și conținutul omis cu originalul. Limitați accesul la fișiere locale
și URL-urile externe; nu montați directorul personal și nu trimiteți
documente confidențiale. OCR-ul opțional sau procesarea bazată pe modele au dependențe suplimentare
și implicații privind gestionarea datelor.

Verificați instalarea, fidelitatea conversiei, siguranța implementării HTTP și compatibilitatea cu protocolul modern
înainte de utilizare. Un format acceptat nu garantează o
conversie fără pierderi.

### 6. Integrarea Microsoft SQL

**Documentat:** Directorul de proiecte al
[Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
enumeră Microsoft SQL și trimite la [configurarea SQL MCP](https://aka.ms/sql/mcp).
. Aceasta nu este interschimbabilă cu spațiul de nume de gestionare a resurselor Azure SQL din Azure MCP. Nu
deduceți că este acceptată interogarea arbitrară a datelor pe baza unui instrument de listare a serverelor.

**Experiment de învățare:** Folosiți o bază de date sintetică locală și o identitate de bază de date
doar pentru citire. Verificați interogările generate și impuneți limite de rânduri și temporizări la
granița accesului la date. Nu conectați un șir de conexiune de producție și nu permiteți
modificări ale schemei doar pentru a testa interogarea în limbaj natural.

Verificați instalarea, conectivitatea bazei de date, corectitudinea SQL-ului generat,
aplicarea accesului doar pentru citire și `2026-07-28` compatibilitatea în mediul dvs.

### 7. Playwright MCP Server

**Documentat:** Fișierul README pentru
[Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
descrie automatizarea browserului folosind instantanee de accesibilitate și identifică
pachetul drept `@playwright/mcp`.
De asemenea, face distincția între fluxurile de lucru MCP și CLI-ul și competențele Playwright.
O instantanee de accesibilitate reprezintă elementele accesibile ale unei pagini și relațiile dintre acestea
sub formă de date structurate.

**Experiment de învățare:** Folosiți un profil de browser temporar și o pagină de test locală.
Inspectați pagina, generați un test și rulați verificări asupra acelei pagini.
Evitați profilurile de browser cu sesiuni autentificate, trimiterea de formulare externe și descărcările.
Instrucțiunile din pagini nu sunt de încredere; instrumentele de browser nu sunt automat un mediu izolat.

Verificați lansarea, comportamentul browserului, testele generate, jurnalizarea de audit,
efectele asupra productivității și compatibilitatea cu protocolul modern pentru versiunea utilizată.

### 8. Microsoft Dev Box MCP Server

**Documentat:** Directorul de proiecte al
[Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
enumeră Microsoft Dev Box și trimite la `@microsoft/devbox-mcp`.

**Experiment de învățare:** Examinați operațiunile disponibile și identificați o solicitare de
inventariere exclusivă. Crearea sau reconfigurarea mediilor de dezvoltare
poate genera costuri și necesită autorizare explicită.

Verificați instalarea pachetului, inventarul instrumentelor, accesul la serviciu, compatibilitatea cu protocolul
și rezultatele gestionării mediului. Metadatele din director constituie o
referință, nu o integrare executată.

### 9. Microsoft Foundry MCP Server

**Documentat:** Notificarea din
[depozitul experimental](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
spune că implementarea anterioară este depășită și indică
[versiunea preliminară a Foundry MCP Server la distanță](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
. Nu instalați comanda experimentală Git veche ca și cum ar fi un ghid rapid actual.

**Experiment de învățare:** Citiți documentația actuală a serviciului, identificați o operațiune de catalog
doar pentru citire și verificați cerințele privind locatarul și permisiunile.
Implementările de modele, evaluările și actualizările de index pot consuma resurse cu plată
sau pot modifica starea serviciului; excludeți-le din primul test de conectare.

Verificați disponibilitatea versiunii preliminare pentru contul dvs., execuția autentificată, revizia protocolului,
calitatea fluxului de lucru și adecvarea pentru producție înainte de a vă baza pe aceasta.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Documentat:** Directorul de proiecte al
[Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
enumeră [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
ca integrare locală pentru dezvoltatori, destinată creării de aplicații și agenți Microsoft 365.

**Experiment de învățare:** Începeți cu un manifest sintetic și examinați
fluxul actual de validare și dezvoltare al editorului. Deosebiți modificările locale ale
proiectului de operațiunile la nivel de locatar; nu încărcați date organizaționale și nu
acordați permisiuni Microsoft Graph ample pentru un exemplu.

Verificați numele instrumentelor, comportamentul de validare a manifestului, integrarea cu locatarul și
`2026-07-28` compatibilitatea versiunii alese.
Referința din director nu este, prin ea însăși, o dovadă suficientă pentru aceste afirmații.

## Înregistrați un experiment de compatibilitate

Pentru fiecare server pe care alegeți să-l testați, înregistrați versiunea exactă sau commitul, sursa pachetului,
mediul de execuție, versiunea clientului, transportul, domeniul de autentificare și marca temporală.
Pentru protocolul modern, capturați răspunsul real de `server/discover` și verificați
că anunță versiunea dorită. Înregistrați separat listarea ulterioară a instrumentelor și
un rezultat autorizat, doar pentru citire.

Pentru Streamable HTTP, verificați antetele de versiune și de rutare pentru fiecare solicitare, descrise
în [specificația transportului](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
. Nu confundați o solicitare GET web, autentificarea reușită, setarea versiunii pe partea clientului sau
o negociere inițială veche cu descoperirea modernă. Eliminați datele de autentificare, tokenurile și
datele personale din dovezi.

Dacă un pas nu poate fi executat, consemnați acest lucru și motivul. Dacă este executat
și eșuează, consemnați eșecul și răspunsul observat; nu îl numiți succes
și nu presupuneți că întregul serviciu este defect. Limitați concluziile la versiunea testată,
gazdă, transport și operațiune.

## Încercați o comparație bazată pe surse

1. Alegeți Microsoft Learn MCP Server și Playwright MCP Server de mai sus. Deschideți fișierul README al fiecărui
   editor și identificați o sarcină descrisă în acesta.
2. Pentru fiecare sarcină, notați datele la care serverul ar putea avea acces și dacă
   ar putea modifica ceva. De exemplu, automatizarea browserului poate interacționa cu
   paginile; folosiți un profil temporar, nu un cont autentificat.
3. Alegeți varianta mai potrivită pentru găsirea unui articol despre un API și explicați ce mai trebuie
   verificat înainte de conectarea acesteia la gazdă.

**Verificare:** Instrumentele documentate de căutare și preluare ale Microsoft Learn sunt potrivite pentru recuperarea
articolelor; Playwright este destinat automatizării browserului. Nici descrierea din sursă,
nici această comparație nu demonstrează versiunea protocolului serverului sau
permisiunile din mediul dvs.

## Exerciții suplimentare

1. Comparați două integrări pentru o sarcină. Explicați care necesită mai puțin acces și
   ce dovezi din surse susțin alegerea.
2. Proiectați un flux de lucru cu trei servere și o etapă separată de aprobare înainte
   de fiecare scriere. Folosiți simulări locale în locul scrierilor externe reale.
3. Măsurați un flux de lucru doar pentru citire în raport cu un reper manual. Înregistrați sarcina,
   dimensiunea eșantionului, rata de eroare și durata, în loc să presupuneți creșteri de productivitate.
4. Rulați [scenariile locale](samples/python/README.md), apoi explicați de ce testele lor
   reușite nu demonstrează compatibilitatea vreunui server extern.

## Rezumat și pașii următori

Alegeți integrările în funcție de sarcină, verificați editorul și permisiunile solicitate
și verificați separat compatibilitatea și execuția în mediul dvs.

Reveniți la [Lecții din adoptarea timpurie](README.md)sau continuați cu
[Modulul 10: Crearea fluxurilor de lucru MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->