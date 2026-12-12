# Cele mai bune practici de securitate MCP

Această lecție se adresează [specificației MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivel:** Referință de nivel intermediar spre avansat. **Timp estimat:** 30 de minute,
fără timpul de configurare.

**Cerințe preliminare:** Parcurgeți mai întâi [lecția de securitate](./README.md) . Un
**JWT** este un format de token care conține revendicări; audiența sa indică
serviciul vizat, iar domeniul său de aplicare indică operațiunile permise. Termenii
[avansați](./README.md#terms-for-the-advanced-references) explică MRTR,
PKCE și înregistrarea clientului.

## Obiective de învățare

După ce citiți această referință, veți putea să:

- Deosebiți validarea tokenurilor, deținerea stării și verificările conținutului instrumentelor.
- Alegeți secțiunile listei de verificare de securitate care se aplică evaluării unui server.

## Alegeți o cale de evaluare

Începeți cu securitatea tokenurilor, identificatorii de stare, amenințările specifice IA și permisiunile
(secțiunile 1–4). Secțiunile 5–12 acoperă practici operaționale și de întreprindere opționale
. Pentru fiecare măsură de control, identificați componenta care o aplică și
dovezile pe care le-ați examina; o listă de verificare, de una singură, nu securizează un server.

**Verificare:** Dacă un apelant prezintă un token valid pentru un alt server, ar trebui
acest server să îl accepte? Nu. Un token trebuie să fie emis pentru acest server și să îndeplinească cerințele sale de
autorizare, inclusiv orice domeniu de aplicare necesar.

> **Important:** Acest document reflectă
> [Specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> și documentul oficial
> [Cele mai bune practici de securitate MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Urmați [specificația de autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
și [lista de verificare actuală a modelului de solicitare](./README.md#secure-the-current-request-model).
Folosiți [exemplul executabil de autorizare](./samples/cimd-dcr-auth/README.md) pentru a
exersa validarea JWT pentru fiecare solicitare și domeniile de aplicare specifice operațiunilor.

## Limitele actuale ale protocolului

MCP `2026-07-28` este fără stare: nu există `initialize`, antete de sesiune de protocol sau un
flux GET autonom. Descoperiți capabilitățile cu `server/discover` și trimiteți
câmpurile rezervate `_meta` cu fiecare solicitare. Pentru HTTP, oglindiți versiunea,
metoda și operațiunea numită în `MCP-Protocol-Version`, `Mcp-Method`, precum și
`Mcp-Name`. Validați `Host` și un `Origin`.

Rezultatele conțin `resultType`; păstrați private indiciile de cache dependente de apelant și
reautorizați citirile din cache. Datele de intrare suplimentare folosesc MRTR, nu solicitări independente inițiate de server. Asociați elementul
protejat de integritate `requestState` cu
apelantul, operațiunea inițială și expirarea; reautorizați reîncercările și impuneți
utilizarea unică atunci când este necesar.

## 🏔️ Instruire practică în securitate

Pentru experiență practică de implementare, recomandăm **[Atelierul MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** - o expediție ghidată cuprinzătoare pentru securizarea serverelor MCP în Azure. Atelierul acoperă toate riscurile OWASP MCP Top 10 printr-o metodologie de tipul „vulnerabilitate → exploatare → remediere → validare”.

Toate practicile din acest document sunt aliniate cu **[Ghidul de securitate OWASP MCP pentru Azure](https://microsoft.github.io/mcp-azure-security-guide/)** pentru îndrumări de implementare specifice Azure.

## Practici esențiale de securitate pentru implementările MCP

Model Context Protocol introduce provocări unice de securitate, care depășesc
securitatea software tradițională. Aceste practici tratează cerințele fundamentale
și amenințările specifice MCP, inclusiv injectarea de prompturi, otrăvirea
instrumentelor, deturnarea identificatorilor de stare, problema deputatului confuz și
vulnerabilitățile de retransmitere a tokenurilor.

### **CERINȚE DE SECURITATE OBLIGATORII** 

**Cerințe esențiale din specificația MCP:**

> **NU TREBUIE**: serverele MCP **NU TREBUIE** să accepte tokenuri care nu au fost emise explicit pentru serverul MCP
> 
> **TREBUIE**: serverele MCP care implementează autorizarea **TREBUIE** să verifice TOATE solicitările primite
>  
> **NU TREBUIE**: serverele MCP **NU TREBUIE** să considere deținerea unui identificator de stare drept autentificare
>
> **TREBUIE**: serverele proxy MCP care folosesc un ID client static de la terți **TREBUIE**
> să obțină consimțământul fiecărui client MCP înainte de a retransmite autorizarea

---

## 1. **Securitatea tokenurilor și autentificarea**

**Măsuri de control pentru autentificare și autorizare:**
   - **Evaluare riguroasă a autorizării**: Efectuați audituri cuprinzătoare ale logicii de autorizare a serverului MCP pentru a vă asigura că numai utilizatorii și clienții vizați pot accesa resursele
   - **Integrarea furnizorilor externi de identitate**: Folosiți furnizori de identitate consacrați, precum Microsoft Entra ID, în loc să implementați autentificare personalizată
   - **Validarea audienței tokenului**: Validați întotdeauna că tokenurile au fost emise explicit pentru serverul MCP; nu acceptați niciodată tokenuri din amonte
   - **Gestionarea corectă a ciclului de viață al tokenurilor**: Implementați rotația securizată a tokenurilor și politici de expirare și preveniți atacurile de reluare a tokenurilor
   - **Descoperirea resurselor**: Publicați metadatele RFC 9728 și o `resource_metadata`
     provocare; includeți RFC 8707 `resource` în solicitările de autorizare și de token
   - **Asocierea emitentului**: Stocați înregistrările și tokenurile asociate emitentului și
     înregistrați din nou clientul cu un nou server de autorizare selectat

**Stocarea protejată a tokenurilor:**
   - Folosiți Azure Key Vault sau depozite securizate similare pentru acreditări, pentru toate secretele
   - Implementați criptarea tokenurilor atât în repaus, cât și în tranzit
   - Rotați regulat acreditările și monitorizați accesul neautorizat

## 2. **Securitatea identificatorilor de stare și a transportului**

**Practici securizate pentru starea aplicației:**

- **Identificatori opaci de stare**: Folosiți identificatori securizați, nedeterminiști pentru
   starea aplicației care persistă între solicitări
- **Asocierea specifică utilizatorului**: Asociați identificatorii pe partea serverului cu
   identitatea autentificată și respingeți reutilizarea între utilizatori
- **Gestionarea ciclului de viață**: Expirați și revocați identificatorii pentru a limita ferestrele
   de vulnerabilitate
- **Autorizare pentru fiecare solicitare**: Nu considerați niciodată un identificator de stare drept autentificare;
   autorizați fiecare solicitare care îl prezintă

**Securitatea nivelului de transport:**

- Solicitați HTTPS pentru transporturile HTTP la distanță în producție
- Folosiți izolarea proceselor și acreditări de mediu pentru serverele stdio locale
- Configurați TLS modern cu rotația și validarea corespunzătoare a certificatelor

## 3. **Protecție împotriva amenințărilor specifice IA** 🤖

**Apărare împotriva injectării de prompturi:**
   - **Microsoft Prompt Shields**: Implementați AI Prompt Shields pentru detectarea și filtrarea avansată a instrucțiunilor rău intenționate
   - **Validarea intrărilor**: Validați argumentele și impuneți autorizarea; validarea intrărilor, de una singură, nu previne toate atacurile de injectare de prompturi sau de tip deputat confuz
   - **Limitele conținutului**: Tratați rezultatele instrumentelor, textul resurselor și metadatele drept
     date nefiabile. Delimitatorii și clasificatoarele nu sunt măsuri de control al autorizării

**Prevenirea otrăvirii instrumentelor:**
   - **Validarea metadatelor instrumentelor**: Implementați verificări de integritate pentru definițiile instrumentelor și monitorizați modificările neașteptate
   - **Monitorizarea dinamică a instrumentelor**: Monitorizați comportamentul în timpul execuției și configurați alerte pentru tipare de execuție neașteptate
   - **Fluxuri de aprobare**: Solicitați aprobarea explicită a utilizatorului pentru modificările instrumentelor și ale capabilităților

## 4. **Controlul accesului și permisiunile**

**Principiul privilegiului minim:**
   - Acordați serverelor MCP numai permisiunile minime necesare funcționalității vizate
   - Implementați controlul accesului bazat pe roluri (RBAC) cu permisiuni detaliate
   - Revizuiți regulat permisiunile și monitorizați continuu escaladarea privilegiilor

**Controale ale permisiunilor în timpul execuției:**
   - Aplicați limite de resurse pentru a preveni atacurile de epuizare a resurselor
   - Folosiți izolarea containerelor pentru mediile de execuție a instrumentelor  
   - Restricționați accesul la sistemul de fișiere după canonizare și rezolvarea legăturilor simbolice;
     argumentele explicite de cale și URI-urile de resurse nu acordă permisiuni
   - Implementați accesul just-in-time pentru funcțiile administrative

## 5. **Siguranța conținutului și monitorizarea**

**Implementarea siguranței conținutului:**
   - **Integrarea Azure Content Safety**: Folosiți Azure Content Safety pentru a detecta conținutul dăunător, tentativele de jailbreak și încălcările politicilor
   - **Analiza comportamentală**: Implementați monitorizarea comportamentului în timpul execuției pentru a detecta anomalii în execuția serverului MCP și a instrumentelor
   - **Jurnalizare cuprinzătoare**: Înregistrați toate încercările de autentificare, invocările instrumentelor și evenimentele de securitate într-un depozit securizat, protejat împotriva modificărilor

**Monitorizare continuă:**
   - Alerte în timp real pentru tipare suspecte și încercări de acces neautorizat  
   - Integrarea cu sistemele SIEM pentru gestionarea centralizată a evenimentelor de securitate
   - Audituri de securitate și teste de penetrare regulate ale implementărilor MCP

## 6. **Securitatea lanțului de aprovizionare**

**Verificarea componentelor:**
   - **Scanarea dependențelor**: Folosiți scanarea automată a vulnerabilităților pentru toate dependențele software și componentele IA
   - **Validarea provenienței**: Verificați originea, licențierea și integritatea modelelor, surselor de date și serviciilor externe
   - **Pachete semnate**: Folosiți pachete semnate criptografic și verificați semnăturile înainte de implementare

**Conductă de dezvoltare securizată:**
   - **GitHub Advanced Security**: Implementați scanarea secretelor, analiza dependențelor și analiza statică CodeQL
   - **CI/Securitatea CD**: Integrați validarea de securitate în conductele automate de implementare
   - **Integritatea artefactelor**: Implementați verificarea criptografică a artefactelor și configurațiilor implementate

## 7. **Securitatea OAuth și prevenirea problemei deputatului confuz**

**Implementarea OAuth 2.1:**

- **PKCE**: Folosiți fluxul codului de autorizare cu **S256**
- **Înregistrarea clientului**: Preferați documentele Client ID Metadata sau
  preînregistrarea; folosiți înregistrarea dinamică a clientului, acum depreciată, doar ca opțiune de
  compatibilitate de rezervă
- **Consimțământ explicit**: Proxy-urile MCP care folosesc un ID client static de la terți trebuie să
  obțină consimțământul fiecărui client MCP înainte de a retransmite autorizarea
- **Validarea URI-ului de redirecționare**: Solicitați verificări exacte ale URI-ului de redirecționare și ale ID-ului clientului
- **Emitentul răspunsului**: Comparați valoarea RFC 9207 `iss` prezentă exact cu
  emitentul validat, înregistrat înainte de redirecționare, chiar dacă nu a fost anunțat.
  Respingeți o valoare `iss` lipsă atunci când suportul a fost anunțat, înainte de schimbul codului
- **CIMD și SSRF pentru descoperire**: Validați identitatea metadatelor și URI-urile de redirecționare.
  Restricționați traficul de ieșire, IP-urile rezolvate, redirecționările, modificările DNS, dimensiunile răspunsurilor și
  expirările; nu presupuneți că un URL HTTPS poate fi preluat în siguranță

### Note despre funcționalități vechi

[Roots, Sampling, Logging și DCR sunt depreciate](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
dar nu au fost eliminate din această revizie. Preferați argumente explicite de cale cu restricționare,
API-uri directe ale furnizorilor, stderr/OpenTelemetry și CIMD sau preînregistrarea.
Dacă se păstrează jurnalizarea protocolului, setați `io.modelcontextprotocol/logLevel` în
fiecare solicitare `_meta`; nu folosiți o setare persistentă a nivelului de jurnalizare.

**Securitatea proxy-urilor:**

- Preveniți ocolirea autorizării prin exploatarea unui ID client static
- Implementați fluxuri de consimțământ corespunzătoare pentru accesul la API-uri terțe
- Monitorizați furtul codurilor de autorizare și accesul neautorizat la API

## 8. **Răspunsul la incidente și recuperarea**

**Capacități de răspuns rapid:**
   - **Răspuns automatizat**: Implementați sisteme automatizate pentru rotația acreditărilor și limitarea amenințărilor
   - **Proceduri de revenire**: Posibilitatea de a reveni rapid la configurații și componente cunoscute ca fiind sigure
   - **Capacități criminalistice**: Jurnale de audit și înregistrări detaliate pentru investigarea incidentelor

**Comunicare și coordonare:**
   - Proceduri clare de escaladare pentru incidentele de securitate
   - Integrarea cu echipele organizaționale de răspuns la incidente
   - Simulări regulate ale incidentelor de securitate și exerciții de tip tabletop

## 9. **Conformitate și guvernanță**

**Conformitatea cu reglementările:**
   - Asigurați-vă că implementările MCP respectă cerințele specifice domeniului (GDPR, HIPAA, SOC 2)
   - Implementați clasificarea datelor și măsuri de protecție a confidențialității pentru procesarea datelor IA
   - Păstrați documentație cuprinzătoare pentru auditurile de conformitate

**Gestionarea modificărilor:**
   - Procese formale de revizuire a securității pentru toate modificările sistemelor MCP
   - Controlul versiunilor și fluxuri de aprobare pentru modificările configurației
   - Evaluări regulate ale conformității și analize ale lacunelor

## 10. **Măsuri avansate de securitate**

**Arhitectură Zero Trust:**
   - **Nu aveți niciodată încredere; verificați întotdeauna**: Verificarea continuă a utilizatorilor, dispozitivelor și conexiunilor
   - **Microsegmentare**: Controale de rețea granulare care izolează componentele MCP individuale
   - **Acces condiționat**: Controale de acces bazate pe risc, adaptate contextului și comportamentului actual

**Protecția aplicației în timpul execuției:**
   - **Autoprotecția aplicației în timpul execuției (RASP)**: Implementați tehnici RASP pentru detectarea amenințărilor în timp real
   - **Monitorizarea performanței aplicațiilor**: Monitorizați anomaliile de performanță care pot indica atacuri
   - **Politici de securitate dinamice**: Implementați politici de securitate care se adaptează pe baza peisajului actual al amenințărilor

## 11. **Integrarea cu ecosistemul de securitate Microsoft**

**Securitate Microsoft cuprinzătoare:**
   - **Microsoft Defender for Cloud**: Gestionarea poziției de securitate în cloud pentru sarcinile de lucru MCP
   - **Azure Sentinel**: Capabilități SIEM și SOAR native în cloud pentru detectarea avansată a amenințărilor
   - **Microsoft Purview**: Guvernanța datelor și conformitatea pentru fluxurile de lucru IA și sursele de date

**Gestionarea identității și a accesului:**
   - **Microsoft Entra ID**: Gestionarea identității la nivel de întreprindere cu politici de acces condiționat
   - **Privileged Identity Management (PIM)**: Acces just-in-time și fluxuri de aprobare pentru funcțiile administrative
   - **Identity Protection**: Acces condiționat bazat pe risc și răspuns automatizat la amenințări

## 12. **Evoluția continuă a securității**

**Menținerea la zi:**
   - **Monitorizarea specificației**: Revizuiți regulat actualizările specificației MCP și modificările îndrumărilor de securitate
   - **Informații despre amenințări**: Integrarea fluxurilor de informații despre amenințări specifice IA și a indicatorilor de compromitere
   - **Implicarea comunității de securitate**: Participarea activă în comunitatea de securitate MCP și în programele de divulgare a vulnerabilităților

**Securitate adaptivă:**
   - **Securitatea învățării automate**: Folosiți detectarea anomaliilor bazată pe ML pentru identificarea tiparelor de atac noi
   - **Analiza predictivă a securității**: Implementați modele predictive pentru identificarea proactivă a amenințărilor
   - **Automatizarea securității**: Actualizări automate ale politicilor de securitate pe baza informațiilor despre amenințări și a modificărilor specificației

---

## **Resurse esențiale de securitate**

### **Documentația oficială MCP**
- [Specificația MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Cele mai bune practici de securitate MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Specificația de autorizare MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Resurse OWASP pentru securitatea MCP**
- [Ghidul OWASP privind securitatea MCP în Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Top 10 OWASP cuprinzător pentru MCP, cu implementare în Azure
- [Top 10 OWASP pentru MCP](https://owasp.org/www-project-mcp-top-10/) - Riscuri oficiale de securitate MCP din partea OWASP
- [Atelierul Summitului de securitate MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - Instruire practică privind securitatea MCP în Azure

### **Soluții de securitate Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Securitatea Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Standarde de securitate**
- [Cele mai bune practici de securitate OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [Top 10 OWASP pentru modele lingvistice mari](https://genai.owasp.org/)
- [Cadrul NIST de gestionare a riscurilor AI](https://www.nist.gov/itl/ai-risk-management-framework)

### **Ghiduri de implementare**
- [Gateway de autentificare MCP pentru Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID cu servere MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Notă de securitate:** Practicile de securitate MCP evoluează rapid. Verificați întotdeauna
> conformitatea cu versiunea curentă a [specificației MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
> și [documentația oficială de securitate](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> înainte de implementare.

## Concluzie

Validarea tokenurilor, deciziile privind accesul, verificările privind deținerea stării și inspectarea conținutului
protejează limite diferite. Niciuna nu le înlocuiește pe celelalte.

## Ce urmează

- Anterior: [Referință rapidă pentru securitate](./mcp-best-practices.md)
- Următorul pas opțional: [Controale de securitate MCP](./mcp-security-controls.md)
- Reveniți la: [Prezentarea generală a modulului de securitate](./README.md)
- Continuați parcursul principal: [Autentificare simplă](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->