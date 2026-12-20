# Cele mai bune practici de securitate MCP

Această lecție are ca referință [specificația MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivel:** Referință de nivel intermediar-avansat. **Timp estimat:** 30 de minute,
fără timpul de configurare.

**Cerințe preliminare:** Parcurgeți mai întâi [lecția despre securitate](./README.md) . Un
**JWT** este un format de token care conține afirmații; audiența sa indică
serviciul vizat, iar domeniul său indică operațiile permise.
[Termenii avansați](./README.md#terms-for-the-advanced-references) explică MRTR,
PKCE și înregistrarea clienților.

## Obiective de învățare

După parcurgerea acestei referințe, veți putea:

- Să distingeți între validarea tokenurilor, proprietatea asupra stării și verificările conținutului instrumentelor.
- Să alegeți secțiunile listei de verificare a securității aplicabile la evaluarea unui server.

## Alegeți o cale de evaluare

Începeți cu securitatea tokenurilor, identificatorii de stare, amenințările specifice AI și permisiunile
(secțiunile 1–4). Secțiunile 5–12 acoperă practici operaționale și de întreprindere
opționale. Pentru fiecare control, identificați componenta care îl aplică și
dovezile pe care le-ați inspecta; o listă de verificare singură nu securizează un server.

**Verificare:** Dacă un apelant prezintă un token valid pentru un alt server, ar trebui
acest server să îl accepte? Nu. Un token trebuie să fie emis pentru acest server și să îndeplinească
cerințele sale de autorizare, inclusiv orice domeniu de acces necesar.

> **Important:** Acest document reflectă
> [Specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> și documentul oficial
> [Cele mai bune practici de securitate MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Urmați [specificația de autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
și [lista actuală de verificare a modelului de cerere](./README.md#secure-the-current-request-model).
Folosiți [exemplul executabil de autorizare](./samples/cimd-dcr-auth/README.md) pentru a
exersa validarea JWT la fiecare cerere și domeniile de acces specifice operațiilor.

## Limitele actuale ale protocolului

MCP `2026-07-28` este fără stare: nu există `initialize`, antete de sesiune ale protocolului sau
flux GET independent. Descoperiți capabilitățile cu `server/discover` și trimiteți
câmpurile rezervate `_meta` cu fiecare cerere. În HTTP, reflectați versiunea,
metoda și operația numită în `MCP-Protocol-Version`, `Mcp-Method`, și
`Mcp-Name`. Validați `Host` și, dacă este prezent, `Origin`.

Rezultatele conțin `resultType`; păstrați private indicațiile de cache dependente de apelant și
reautorizați citirile din cache. Datele suplimentare folosesc MRTR, nu cereri independente
inițiate de server. Asociați elementele `requestState` protejate prin verificarea integrității cu
apelantul, operația inițială și momentul expirării; reautorizați reîncercările și impuneți
utilizarea unică atunci când este necesar.

## 🏔️ Instruire practică în domeniul securității

Pentru experiență practică de implementare, vă recomandăm **[Atelierul MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** - o expediție ghidată cuprinzătoare pentru securizarea serverelor MCP în Azure. Atelierul acoperă toate riscurile din OWASP MCP Top 10 prin metodologia „vulnerabil → exploatare → remediere → validare”.

Toate practicile din acest document sunt aliniate cu **[Ghidul de securitate OWASP MCP pentru Azure](https://microsoft.github.io/mcp-azure-security-guide/)** pentru îndrumări de implementare specifice Azure.

## Practici esențiale de securitate pentru implementările MCP

Model Context Protocol introduce provocări de securitate unice, care depășesc
securitatea software tradițională. Aceste practici abordează cerințele
fundamentale și amenințările specifice MCP, inclusiv injectarea de prompturi,
compromiterea instrumentelor, deturnarea identificatorilor de stare, problemele de tip confused deputy și vulnerabilitățile
de transmitere directă a tokenurilor.

### **Cerințe de securitate OBLIGATORII** 

**Cerințe critice din specificația MCP:**

> **INTERZIS**: Serverele MCP **NU TREBUIE** să accepte tokenuri care nu au fost emise explicit pentru serverul MCP
> 
> **OBLIGATORIU**: Serverele MCP care implementează autorizarea **TREBUIE** să verifice TOATE cererile primite
>  
> **INTERZIS**: Serverele MCP **NU TREBUIE** să trateze deținerea unui identificator de stare drept autentificare
>
> **OBLIGATORIU**: Serverele proxy MCP care folosesc un ID de client static al unei terțe părți **TREBUIE**
> să obțină consimțământul pentru fiecare client MCP înainte de a retransmite autorizarea

---

## 1. **Securitatea tokenurilor și autentificarea**

**Controale de autentificare și autorizare:**
   - **Evaluare riguroasă a autorizării**: Efectuați audituri cuprinzătoare ale logicii de autorizare a serverului MCP pentru a vă asigura că numai utilizatorii și clienții vizați pot accesa resursele
   - **Integrarea furnizorilor externi de identitate**: Folosiți furnizori de identitate consacrați, precum Microsoft Entra ID, în loc să implementați autentificare personalizată
   - **Validarea audienței tokenului**: Validați întotdeauna că tokenurile au fost emise explicit pentru serverul dumneavoastră MCP - nu acceptați niciodată tokenuri din amonte
   - **Gestionarea corectă a ciclului de viață al tokenurilor**: Implementați rotația securizată a tokenurilor și politici de expirare și preveniți atacurile prin reutilizarea tokenurilor
   - **Descoperirea resurselor**: Publicați metadate RFC 9728 și o provocare `resource_metadata`
     ; includeți `resource` conform RFC 8707 în cererile de autorizare și de token
   - **Asocierea cu emitentul**: Stocați înregistrările și tokenurile folosind emitentul drept cheie și
     înregistrați-vă din nou la un server de autorizare nou selectat

**Stocarea protejată a tokenurilor:**
   - Folosiți Azure Key Vault sau depozite securizate similare pentru toate secretele
   - Implementați criptarea tokenurilor atât în repaus, cât și în tranzit
   - Rotiți periodic credențialele și monitorizați accesul neautorizat

## 2. **Securitatea identificatorilor de stare și a transportului**

**Practici de securizare a stării aplicației:**

- **Identificatori de stare opaci**: Folosiți identificatori securizați, nedeterminiști, pentru
   starea aplicației care persistă între cereri
- **Asociere specifică utilizatorului**: Asociați identificatorii pe server cu
   identitatea autentificată și respingeți reutilizarea de către alți utilizatori
- **Gestionarea ciclului de viață**: Expirați și revocați identificatorii pentru a limita perioadele
   de vulnerabilitate
- **Autorizare pentru fiecare cerere**: Nu tratați niciodată un identificator de stare drept autentificare;
   autorizați fiecare cerere care prezintă unul

**Securitatea stratului de transport:**

- Impuneți HTTPS pentru transporturile HTTP la distanță în producție
- Folosiți izolarea proceselor și credențiale de mediu pentru serverele stdio locale
- Configurați o versiune modernă de TLS, cu rotația și validarea corespunzătoare a certificatelor

## 3. **Protecție împotriva amenințărilor specifice AI** 🤖

**Apărare împotriva injectării de prompturi:**
   - **Microsoft Prompt Shields**: Implementați AI Prompt Shields pentru detectarea și filtrarea avansată a instrucțiunilor malițioase
   - **Validarea datelor de intrare**: Validați argumentele și impuneți autorizarea; validarea datelor de intrare singură nu previne toate atacurile prin injectare de prompturi sau de tip confused deputy
   - **Limitele conținutului**: Tratați rezultatele instrumentelor, textul resurselor și metadatele ca
     date de neîncredere. Delimitatorii și clasificatorii nu sunt controale de autorizare

**Prevenirea compromiterii instrumentelor:**
   - **Validarea metadatelor instrumentelor**: Implementați verificări de integritate pentru definițiile instrumentelor și monitorizați modificările neașteptate
   - **Monitorizarea dinamică a instrumentelor**: Monitorizați comportamentul în timpul execuției și configurați alerte pentru tipare de execuție neașteptate
   - **Fluxuri de aprobare**: Solicitați aprobarea explicită a utilizatorului pentru modificările instrumentelor și ale capabilităților

## 4. **Controlul accesului și permisiuni**

**Principiul privilegiului minim:**
   - Acordați serverelor MCP doar permisiunile minime necesare pentru funcționalitatea dorită
   - Implementați controlul accesului bazat pe roluri (RBAC) cu permisiuni granulare
   - Revizuiți periodic permisiunile și monitorizați continuu escaladarea privilegiilor

**Controale ale permisiunilor în timpul execuției:**
   - Aplicați limite de resurse pentru a preveni atacurile de epuizare a resurselor
   - Folosiți izolarea prin containere pentru mediile de execuție ale instrumentelor  
   - Restricționați accesul la sistemul de fișiere într-un mediu izolat după canonicalizare și rezolvarea legăturilor simbolice;
     argumentele explicite de cale și URI-urile resurselor nu acordă permisiuni
   - Implementați acces la cerere pentru funcțiile administrative

## 5. **Siguranța conținutului și monitorizarea**

**Implementarea siguranței conținutului:**
   - **Integrarea Azure Content Safety**: Folosiți Azure Content Safety pentru a detecta conținutul dăunător, încercările de ocolire a restricțiilor și încălcările politicilor
   - **Analiza comportamentală**: Implementați monitorizarea comportamentală în timpul execuției pentru a detecta anomalii în execuția serverului MCP și a instrumentelor
   - **Jurnalizare cuprinzătoare**: Înregistrați toate încercările de autentificare, apelurile instrumentelor și evenimentele de securitate într-un spațiu de stocare securizat și protejat împotriva modificării

**Monitorizare continuă:**
   - Generați alerte în timp real pentru tipare suspecte și încercări de acces neautorizat  
   - Integrați sistemele SIEM pentru gestionarea centralizată a evenimentelor de securitate
   - Efectuați periodic audituri de securitate și teste de penetrare ale implementărilor MCP

## 6. **Securitatea lanțului de aprovizionare**

**Verificarea componentelor:**
   - **Scanarea dependențelor**: Folosiți scanarea automată a vulnerabilităților pentru toate dependențele software și componentele AI
   - **Validarea provenienței**: Verificați originea, licențierea și integritatea modelelor, surselor de date și serviciilor externe
   - **Pachete semnate**: Folosiți pachete semnate criptografic și verificați semnăturile înainte de implementare

**Pipeline de dezvoltare securizat:**
   - **GitHub Advanced Security**: Implementați scanarea secretelor, analiza dependențelor și analiza statică CodeQL
   - **CI/Securitatea CD**: Integrați validarea securității în toate etapele pipeline-urilor de implementare automată
   - **Integritatea artefactelor**: Implementați verificarea criptografică a artefactelor și configurațiilor implementate

## 7. **Securitatea OAuth și prevenirea problemelor de tip confused deputy**

**Implementarea OAuth 2.1:**

- **PKCE**: Folosiți fluxul de cod de autorizare cu **S256**
- **Înregistrarea clienților**: Preferați Client ID Metadata Documents sau
  preînregistrarea; folosiți Dynamic Client Registration, care este învechită, doar ca
  soluție de rezervă pentru compatibilitate
- **Consimțământ explicit**: Proxy-urile MCP care folosesc un ID de client static al unei terțe părți trebuie
  să obțină consimțământul pentru fiecare client MCP înainte de a retransmite autorizarea
- **Validarea URI-ului de redirecționare**: Impuneți verificarea exactă a URI-ului de redirecționare și a ID-ului de client
- **Emitentul răspunsului**: Comparați exact valoarea RFC 9207 `iss` dacă este prezentă, cu
  emitentul validat, înregistrat înainte de redirecționare, chiar dacă nu a fost anunțată.
  Respingeți lipsa valorii `iss` atunci când suportul a fost anunțat, înainte de schimbul codului
- **SSRF în CIMD și descoperire**: Validați identitatea din metadate și URI-urile de redirecționare.
  Restricționați traficul de ieșire, IP-urile rezolvate, redirecționările, modificările DNS, dimensiunile răspunsurilor și
  timpii de așteptare; nu presupuneți că preluarea unui URL HTTPS este sigură

### Note despre funcționalitățile învechite

[Roots, Sampling, Logging și DCR sunt învechite](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
dar nu au fost eliminate din această revizie. Preferați argumente explicite de cale într-un mediu izolat,
API-uri directe ale furnizorilor, stderr/OpenTelemetry și CIMD sau preînregistrarea.
Dacă se păstrează jurnalizarea protocolului, setați `io.modelcontextprotocol/logLevel` în
câmpul fiecărei cereri `_meta`; nu folosiți o setare persistentă a nivelului de jurnalizare.

**Securitatea proxy-ului:**

- Preveniți ocolirea autorizării prin exploatarea ID-urilor de client statice
- Implementați fluxuri corespunzătoare de consimțământ pentru accesul la API-urile terților
- Monitorizați furtul codurilor de autorizare și accesul neautorizat la API-uri

## 8. **Răspunsul la incidente și recuperarea**

**Capabilități de răspuns rapid:**
   - **Răspuns automatizat**: Implementați sisteme automate pentru rotația credențialelor și limitarea amenințărilor
   - **Proceduri de revenire**: Asigurați posibilitatea de a reveni rapid la configurații și componente cunoscute ca fiind funcționale
   - **Capabilități de analiză criminalistică**: Asigurați piste de audit detaliate și jurnalizare pentru investigarea incidentelor

**Comunicare și coordonare:**
   - Stabiliți proceduri clare de escaladare pentru incidentele de securitate
   - Asigurați integrarea cu echipele organizației de răspuns la incidente
   - Organizați periodic simulări de incidente de securitate și exerciții teoretice

## 9. **Conformitate și guvernanță**

**Conformitate cu reglementările:**
   - Asigurați-vă că implementările MCP îndeplinesc cerințele specifice domeniului (GDPR, HIPAA, SOC 2)
   - Implementați clasificarea datelor și controale de confidențialitate pentru prelucrarea datelor AI
   - Mențineți documentație cuprinzătoare pentru auditul de conformitate

**Gestionarea schimbărilor:**
   - Stabiliți procese formale de evaluare a securității pentru toate modificările sistemului MCP
   - Folosiți controlul versiunilor și fluxuri de aprobare pentru modificările configurației
   - Efectuați evaluări periodice ale conformității și analize ale lacunelor

## 10. **Controale avansate de securitate**

**Arhitectură Zero Trust:**
   - **Nu acordați niciodată încredere, verificați întotdeauna**: Verificați continuu utilizatorii, dispozitivele și conexiunile
   - **Microsegmentare**: Aplicați controale granulare de rețea care izolează componentele MCP individuale
   - **Acces condiționat**: Aplicați controale de acces bazate pe risc, adaptate contextului și comportamentului curent

**Protecția aplicațiilor în timpul execuției:**
   - **Autoprotecția aplicațiilor în timpul execuției (RASP)**: Implementați tehnici RASP pentru detectarea amenințărilor în timp real
   - **Monitorizarea performanței aplicațiilor**: Monitorizați anomaliile de performanță care pot indica atacuri
   - **Politici dinamice de securitate**: Implementați politici de securitate care se adaptează la peisajul actual al amenințărilor

## 11. **Integrarea cu ecosistemul de securitate Microsoft**

**Securitate Microsoft cuprinzătoare:**
   - **Microsoft Defender for Cloud**: Gestionarea posturii de securitate în cloud pentru sarcinile de lucru MCP
   - **Azure Sentinel**: Capabilități SIEM și SOAR native în cloud pentru detectarea avansată a amenințărilor
   - **Microsoft Purview**: Guvernanța datelor și conformitatea pentru fluxurile de lucru AI și sursele de date

**Gestionarea identității și a accesului:**
   - **Microsoft Entra ID**: Gestionarea identității la nivel de întreprindere cu politici de acces condiționat
   - **Privileged Identity Management (PIM)**: Acces la cerere și fluxuri de aprobare pentru funcțiile administrative
   - **Protecția identității**: Acces condiționat bazat pe risc și răspuns automatizat la amenințări

## 12. **Evoluția continuă a securității**

**Menținerea la curent:**
   - **Monitorizarea specificației**: Revizuiți periodic actualizările specificației MCP și modificările îndrumărilor de securitate
   - **Informații despre amenințări**: Integrați fluxuri de informații despre amenințări specifice AI și indicatori de compromitere
   - **Implicarea în comunitatea de securitate**: Participați activ în comunitatea de securitate MCP și la programele de divulgare a vulnerabilităților

**Securitate adaptivă:**
   - **Securitate bazată pe învățare automată**: Folosiți detectarea anomaliilor bazată pe ML pentru a identifica noi tipare de atac
   - **Analiză predictivă de securitate**: Implementați modele predictive pentru identificarea proactivă a amenințărilor
   - **Automatizarea securității**: Actualizați automat politicile de securitate pe baza informațiilor despre amenințări și a modificărilor specificației

---

## **Resurse esențiale de securitate**

### **Documentația oficială MCP**
- [Specificația MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Cele mai bune practici de securitate MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Specificația de autorizare MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Resurse OWASP pentru securitatea MCP**
- [Ghidul OWASP pentru securitatea MCP în Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Top 10 cuprinzător OWASP pentru MCP, cu implementare în Azure
- [Top 10 OWASP pentru MCP](https://owasp.org/www-project-mcp-top-10/) - Riscurile oficiale de securitate MCP
- [Atelierul Summitului de securitate MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - Instruire practică în securitatea MCP pentru Azure

### **Soluții de securitate Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Securitatea Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Standarde de securitate**
- [Cele mai bune practici de securitate OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [Top 10 OWASP pentru modelele lingvistice mari](https://genai.owasp.org/)
- [Cadrul NIST de gestionare a riscurilor IA](https://www.nist.gov/itl/ai-risk-management-framework)

### **Ghiduri de implementare**
- [Gateway de autentificare MCP pentru Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID cu servere MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Notă de securitate:** Practicile de securitate MCP evoluează rapid. Verificați întotdeauna
> versiunea actuală a [specificației MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
> și [documentația oficială de securitate](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> înainte de implementare.

## Concluzie

Validarea tokenurilor, deciziile privind accesul, verificările deținătorului stării și inspecția conținutului
protejează limite diferite. Niciuna nu le înlocuiește pe celelalte.

## Ce urmează

- Anterior: [Referință rapidă privind securitatea](./mcp-best-practices.md)
- Următorul opțional: [Controale de securitate MCP](./mcp-security-controls.md)
- Reveniți la: [Prezentarea generală a modulului de securitate](./README.md)
- Continuați parcursul principal: [Autentificare simplă](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->