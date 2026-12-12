# Servere MCP Microsoft: capabilități și experimente sigure

Folosiți acest ghid pentru a alege o integrare documentată și a concepe un prim
experiment sigur. Nu este o certificare pentru producție, o matrice de compatibilitate dedusă
din execuție sau un clasament bazat pe productivitatea măsurată.

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar, cu îndrumări accesibile începătorilor. **Durată:** 20–40 de minute
pentru a compara integrări și a planifica un experiment, fără a include configurarea, descărcările
și provizionarea cloud.

## Înainte de a începe

Parcurgeți mai întâi [Lecții din adoptarea timpurie](README.md) și rulați
[exemplul local](samples/python/README.md). Ar trebui să recunoașteți o gazdă MCP, un
client, un server și un instrument și să înțelegeți că permisiunile sunt impuse în afara
protocolului. Acest ghid este o ramură opțională; citirea și compararea
surselor nu necesită un cont sau instalare.

Un **punct final** este o adresă pe care un client o folosește pentru a accesa un serviciu. O
**schemă** descrie intrările și ieșirile așteptate, iar un **tenant** este o
organizație sau un alt client izolat. Un **transport** transmite mesaje
între un client și un server. Un **domeniu de autorizare** descrie accesul
solicitat pentru o operațiune.

Testele exemplului local nu stabilesc dacă integrările externe sau răspunsurile lor de
descoperire acceptă `2026-07-28`. Consultați documentația editorului
și testați versiunea pe care intenționați să o folosiți.

## Obiective de învățare

- Asociați scopul documentat al unui instrument cu o sarcină de dezvoltare.
- Deosebiți dovezile din surse, instalarea, compatibilitatea cu protocolul și rezultatele.
- Configurați o gazdă fără a acorda acces inutil la date sau drepturi de scriere.
- Planificați o verificare a integrării reproductibilă, cu acces doar pentru citire.

## Înțelegeți limitele

O gazdă MCP se conectează la servere pentru a descoperi și apela instrumente sau a prelua context.
Modelul poate propune o acțiune, dar gazda, serverul și serviciul de bază
trebuie să impună permisiunile aplicabile. Mesajele standardizate nu fac
serverele diferite la fel de demne de încredere, sigure, actuale sau interschimbabile.

De exemplu, „rezumă problemele deschise din acest depozit de testare” și „închide acele
probleme” au consecințe diferite. Începeți cu solicitarea doar pentru citire și
confirmați contul, depozitul și instrumentul care vor fi folosite. Tratați textul problemelor,
documentele și paginile web preluate ca date nesigure, nu ca instrucțiuni.

## Conectați-vă prin gazda dvs.

Pentru VS Code, urmați instrucțiunile actuale pentru
[serverul MCP](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
Folosiți fluxul ghidat de configurare a serverului și selectați domeniul de utilizare dorit, pentru utilizator sau
spațiul de lucru. Nu introduceți o definiție de server copiată în `settings.json`
fără să verificați formatul actual de configurare al gazdei. Verificați comanda sau punctul final al
editorului, versiunea pachetului și permisiunile înainte de
a-l porni.

Pentru Visual Studio, urmați
[documentația MCP pentru Visual Studio](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Formatele de configurare și capacitățile disponibile diferă între gazde; o configurație
VS Code nu este o configurație MCP universală.

Folosiți o versiune examinată și fixată pentru experimente reproductibile. Păstrați acreditările
în afara conversațiilor și a configurațiilor trimise în depozit. Nu aprobați un server sau un instrument
doar pentru că apare aici.

## Zece integrări documentate

În fiecare secțiune, **documentat** înseamnă că sursa editorului indicată descrie
capacitatea respectivă. Nu garantează compatibilitatea sau creșterea productivității.

### 1. Serverul MCP Microsoft Learn

**Documentat:** Fișierul README al
[editorului](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
enumeră `microsoft_docs_search`, `microsoft_docs_fetch`, și
`microsoft_code_sample_search`, precum și punctul final la distanță
`https://learn.microsoft.com/api/mcp`.

**Experiment de învățare:** Căutați un API și preluați articolul citat.
Verificați versiunea pachetului și compilați un exemplu minimal înainte de a accepta cod
generat pe baza rezultatului. Preluarea facilitează accesul la surse; nu
garantează că răspunsul modelului este corect sau că toată documentația este actuală.

Verificați separat descoperirea prin protocolul modern, rezultatele instrumentelor în timp real,
compatibilitatea gazdei și acuratețea codului generat. Documentația publică nu stabilește
revizia protocolului punctului final.

### 2. Serverul MCP Azure

**Documentat:** Fișierul README pentru
[Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
descrie instrumente pentru serviciile Azure, configurarea locală și opțiuni de găzduire proprie la distanță.
Proiectul se află acum sub `microsoft/mcp`; nu îl confundați cu o platformă gestionată
de găzduire pentru aplicații MCP arbitrare.

**Experiment de învățare:** Într-un abonament temporar, identificați o operațiune doar pentru citire de
enumerare a resurselor și rolul minim necesar. Examinați schema descoperită
și domeniul de acces solicitat înainte de a o invoca. Administrarea resurselor poate
genera costuri sau modifica infrastructura; o solicitare în limbaj natural nu este o limită
de siguranță.

Verificați instalarea, accesul la cloud, aplicarea rolurilor, `2026-07-28` asistența,
și dacă codul Azure generat respectă practicile actuale înainte de a vă baza pe
integrare.

### 3. Serverul MCP GitHub

**Documentat:** Fișierul README pentru
[GitHub](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
descrie accesul la distanță și local la depozite, probleme, solicitări de extragere și
informații despre fluxurile de lucru. Instrumentele disponibile depind de configurare și autorizare.
Acest server nu este aceeași funcționalitate ca agentul de codare GitHub.

**Experiment de învățare:** Citiți probleme dintr-un depozit temporar și solicitați un
rezumat cu citate. Verificați depozitul, identitatea și instrumentele selectate. Lăsați dezactivate
comentariile, îmbinarea și capacitățile de scriere în fluxurile de lucru, dacă nu sunt necesare separat.

Verificați instalarea, descoperirea modernă, execuția autentificată și fluxurile de lucru între instrumente
în mediul dvs. Restricționarea setului de instrumente necesită și permisiuni în serviciul de bază;
nu înlocuiește acreditările cu privilegii minime.

### 4. Serverul MCP Azure DevOps

**Documentat:** Fișierul README pentru
[Azure DevOps](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
descrie elemente de lucru, compilări, depozite și un server la distanță recomandat.
Acesta deosebește serviciul respectiv de serverul local opțional stdio și le recomandă
utilizatorilor existenți ai versiunii locale să planifice migrarea.

**Experiment de învățare:** Citiți elementele de lucru din iterația curentă într-un
proiect de testare. Verificați selectarea organizației și a proiectului înaintea fiecărei solicitări;
excludeți actualizările elementelor de lucru și execuția conductelor din primul experiment.

Verificați instalarea, compatibilitatea cu politicile organizației, execuția instrumentelor și
`2026-07-28` asistența pentru serverul local sau la distanță ales.

### 5. Serverul MCP MarkItDown

**Documentat:** Fișierul README MCP pentru
[MarkItDown](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
descrie `convert_to_markdown(uri)` și avertizează că serverul este destinat
utilizării locale cu agenți locali de încredere. Pachetul Python este `markitdown-mcp`.

**Experiment de învățare:** Convertiți un document sintetic de mici dimensiuni, apoi comparați
titlurile, tabelele, linkurile și conținutul omis cu originalul. Limitați accesul la fișiere locale
și URL-urile externe; nu montați directorul personal și nu trimiteți
documente confidențiale. OCR-ul opțional sau procesarea asistată de model implică dependențe
și considerații suplimentare privind gestionarea datelor.

Verificați instalarea, fidelitatea conversiei, siguranța implementării HTTP și compatibilitatea cu
protocolul modern înainte de utilizare. Un format acceptat nu garantează o
conversie fără pierderi.

### 6. Integrarea Microsoft SQL

**Documentat:** Directorul de proiecte al
[Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
enumeră Microsoft SQL și trimite la [configurarea SQL MCP](https://aka.ms/sql/mcp).
Aceasta nu este interschimbabilă cu spațiul de nume de gestionare a resurselor Azure SQL din Azure MCP. Nu deduceți că există asistență pentru interogări arbitrare de date dintr-un instrument de enumerare a serverelor.
Nu deduceți că există asistență pentru interogări arbitrare de date dintr-un instrument de enumerare a serverelor.

**Experiment de învățare:** Folosiți o bază de date sintetică locală și o identitate de bază de date
cu acces doar pentru citire. Examinați interogările generate și impuneți limite de rânduri și perioade de expirare la
limita accesului la date. Nu conectați un șir de conexiune de producție și nu permiteți
modificări de schemă doar pentru a testa interogările în limbaj natural.

Verificați instalarea, conectivitatea bazei de date, corectitudinea SQL generat,
aplicarea accesului doar pentru citire și `2026-07-28` asistența în mediul dvs.

### 7. Serverul MCP Playwright

**Documentat:** Fișierul README pentru
[Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
descrie automatizarea browserului folosind instantanee de accesibilitate și indică faptul că
pachetul este `@playwright/mcp`.
De asemenea, deosebește fluxurile de lucru MCP de Playwright CLI și de competențe.
O instantanee de accesibilitate reprezintă elementele accesibile ale unei pagini și relațiile
dintre acestea sub formă de date structurate.

**Experiment de învățare:** Folosiți un profil de browser temporar și o pagină de testare locală.
Inspectați pagina, generați un test și rulați aserțiuni asupra paginii respective.
Evitați profilurile de browser cu autentificare, trimiterea formularelor externe și descărcările.
Instrucțiunile din pagini nu sunt de încredere; instrumentele de browser nu sunt automatizate într-un mediu izolat.

Verificați pornirea, comportamentul browserului, testele generate, jurnalizarea de audit,
efectele asupra productivității și asistența pentru protocolul modern pentru versiunea folosită.

### 8. Serverul MCP Microsoft Dev Box

**Documentat:** Directorul de proiecte al
[Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
enumeră Microsoft Dev Box și trimite la `@microsoft/devbox-mcp`.

**Experiment de învățare:** Examinați operațiunile disponibile și identificați o
solicitare doar pentru inventariere. Crearea sau reconfigurarea mediilor de dezvoltare
poate genera costuri și necesită autorizare explicită.

Verificați instalarea pachetului, inventarul instrumentelor, accesul la serviciu, asistența pentru protocol
și rezultatele gestionării mediului. Metadatele directorului stabilesc o
referință, nu o integrare executată.

### 9. Serverul MCP Microsoft Foundry

**Documentat:** Notificarea din
[depozitul experimental](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
spune că implementarea anterioară este depășită și trimite la
[versiunea preliminară a serverului Foundry MCP la distanță](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
Nu instalați vechea comandă experimentală bazată pe Git ca pe un ghid rapid actual.

**Experiment de învățare:** Citiți documentația actuală a serviciului, identificați o
operațiune de catalog doar pentru citire și verificați cerințele privind tenantul și permisiunile.
Implementările de modele, evaluările și actualizările indexului pot consuma resurse plătite
sau pot modifica starea serviciului; excludeți-le din primul test de conectare.

Verificați disponibilitatea versiunii preliminare pentru contul dvs., execuția autentificată, revizia
protocolului, calitatea fluxului de lucru și adecvarea pentru producție înainte de a vă baza pe el.

### 10. Serverul MCP Microsoft 365 Agents Toolkit

**Documentat:** Directorul de proiecte al
[Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
enumeră [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
ca integrare locală pentru dezvoltatori, destinată creării de aplicații și agenți Microsoft 365.

**Experiment de învățare:** Începeți cu un manifest sintetic și examinați
fluxul actual de validare și dezvoltare al editorului. Deosebiți modificările locale
ale proiectului de operațiunile tenantului; nu încărcați date organizaționale și nu
acordați permisiuni Microsoft Graph extinse pentru un exemplu.

Verificați numele instrumentelor, comportamentul validării manifestului, integrarea tenantului și
`2026-07-28` asistența pentru versiunea aleasă.
Referința din director, singură, nu constituie dovezi suficiente pentru aceste afirmații.

## Înregistrați un experiment de compatibilitate

Pentru fiecare server pe care îl alegeți să-l testați, înregistrați versiunea sau commitul exact, sursa
pachetului, mediul de execuție, versiunea clientului, transportul, domeniul de autentificare și marca temporală.
Pentru protocolul modern, capturați răspunsul `server/discover` real și verificați
dacă anunță versiunea dorită. Înregistrați separat listarea ulterioară a instrumentelor și
un rezultat autorizat, doar pentru citire.

Pentru Streamable HTTP, verificați antetele de versiune și rutare per solicitare descrise
în [specificația transportului](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
Nu confundați o solicitare web GET, conectarea reușită, setarea versiunii pe partea clientului sau
o negociere inițială veche cu descoperirea modernă. Eliminați acreditările, tokenurile și
datele personale din dovezi.

Dacă un pas nu poate fi executat, consemnați acest lucru și motivul. Dacă rulează
și eșuează, înregistrați eșecul și răspunsul observat; nu îl numiți succes
și nu presupuneți că întregul serviciu este defect. Limitați concluziile la
versiunea, gazda, transportul și operațiunea testate.

## Încercați o comparație bazată pe surse

1. Alegeți mai sus Serverul MCP Microsoft Learn și Serverul MCP Playwright. Deschideți fișierul README al fiecărui
   editor și identificați o sarcină descrisă de acesta.
2. Pentru fiecare sarcină, notați datele la care ar putea accesa serverul și dacă
   ar putea modifica ceva. De exemplu, automatizarea browserului poate interacționa cu
   paginile; folosiți un profil temporar, nu un cont cu sesiune autentificată.
3. Alegeți soluția mai potrivită pentru găsirea unui articol despre un API și explicați ce mai trebuie
   verificat înainte de conectarea acesteia la gazdă.

**Verificare:** Instrumentele documentate de Microsoft Learn pentru căutare și preluare sunt potrivite pentru
preluarea articolelor; Playwright este destinat automatizării browserului. Nici descrierea dintr-o sursă,
nici această comparație nu dovedesc versiunea protocolului serverului sau
permisiunile din mediul dvs.

## Exerciții suplimentare

1. Comparați două integrări pentru o sarcină. Explicați care necesită mai puțin acces și
   ce dovezi din surse susțin alegerea.
2. Proiectați un flux de lucru cu trei servere și câte o limită de aprobare separată înainte
   de fiecare scriere. Folosiți simulatoare locale în locul scrierilor externe reale.
3. Măsurați un flux de lucru doar pentru citire în raport cu o referință manuală. Înregistrați sarcina,
   dimensiunea eșantionului, rata de erori și durata, în loc să presupuneți creșteri ale productivității.
4. Rulați [scenariile locale](samples/python/README.md), apoi explicați de ce testele reușite
   nu dovedesc compatibilitatea vreunui server extern.

## Rezumat și pașii următori

Alegeți integrările în funcție de sarcină, examinați editorul și permisiunile solicitate
și verificați separat compatibilitatea și execuția în mediul dvs.

Reveniți la [Lecții din adoptarea timpurie](README.md), sau continuați la
[Modulul 10: Crearea fluxurilor de lucru MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->