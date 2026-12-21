# Referință rapidă privind securitatea MCP

Această lecție se bazează pe [specificația MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivel:** Referință intermediară. **Durată estimată:** 30 de minute, fără a include
configurarea.

**Condiții preliminare:** Parcurgeți mai întâi [lecția despre securitate](./README.md) . Un
tokenului **identifică serviciul pentru care este destinat;** domeniul de aplicare **numește o operațiune permisă. Consultați**
termenii avansați [pentru terminologia OAuth și a solicitărilor.](./README.md#terms-for-the-advanced-references)
pentru terminologia OAuth și a solicitărilor.

## Obiective de învățare

După ce citiți această referință, veți putea:

- Identifica verificările de autentificare, autorizare și tratare a intrărilor pentru un instrument.
- Explica de ce un identificator de stare sau un filtru de conținut nu acordă permisiuni.

## Cum se utilizează această referință

Pentru o primă examinare, concentrați-vă asupra controalelor obligatorii, validării intrărilor,
autentificării și stării aplicației. Secțiunile rămase sunt idei opționale
pentru implementări mai complexe, nu o listă de produse pe care trebuie să le instalați.
De exemplu, dacă un instrument citește un fișier, verificați dacă apelantul are permisiunea de a-l citi
și dacă calea rezolvată rămâne în directorul permis.

**Verificare:** Este suficient un identificator de fișier imprevizibil pentru a autoriza citirea?
Nu. Verificați apelantul și accesul acestuia la fișierul respectiv la fiecare solicitare.
Consultați [referința privind controalele](./mcp-security-controls.md) pentru o examinare mai aprofundată.

Acest ghid cuprinzător prezintă cele mai importante practici de securitate
pentru implementarea sistemelor Model Context Protocol (MCP) bazate pe
**specificația MCP 2026-07-28** și standardele actuale din industrie. Aceste
practici abordează atât problemele tradiționale de securitate, cât și amenințările specifice inteligenței artificiale
caracteristice implementărilor MCP.

Utilizați [specificația `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/),
[cerințele de autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
și [îndrumările oficiale de securitate](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
ca sursă pentru cerințele protocolului.

## Modelul actual al solicitărilor

Trimiteți versiunea rezervată a protocolului, identitatea clientului și capabilitățile în
`_meta` la fiecare solicitare. HTTP impune, de asemenea, `MCP-Protocol-Version`,
`Mcp-Method`, iar `Mcp-Name` pentru operațiunile denumite. Utilizați `server/discover`;
nu există o negociere inițială sau o sesiune de protocol. Validați Host și Origin înainte de
expediere. Utilizați `resultType` și indicii de cache privat pentru datele care depind de apelant.

Utilizați MRTR pentru intrări suplimentare, reautorizați fiecare reîncercare și asociați datele protejate
`requestState` cu principalul, operațiunea și expirarea acestora. Tratați rezultatele instrumentelor și
textul resurselor ca date nefiabile. Pentru starea aplicației, utilizați argumente explicite și identificatori
asociați principalului, nu o conexiune. Consultați
[lista completă de verificare a modelului solicitărilor](./README.md#secure-the-current-request-model)
și [exemplul de autorizare](./samples/cimd-dcr-auth/README.md).

## Cerințe critice de securitate

### Controale obligatorii de securitate (Cerințe obligatorii)

1. **Validarea tokenului**: serverele MCP **NU TREBUIE** să accepte tokenuri care nu au fost emise explicit pentru serverul MCP însuși
2. **Verificarea autorizării**: serverele MCP care implementează autorizarea **TREBUIE** să verifice TOATE solicitările primite
3. **Consimțământul utilizatorului**: serverele proxy MCP care utilizează ID-uri statice de client terț **TREBUIE** să obțină consimțământul explicit pentru fiecare client MCP înainte de a redirecționa un flux de autorizare
4. **Securitatea identificatorului de stare**: serverele MCP **NU TREBUIE** să considere deținerea unui
	identificator de stare al aplicației drept autentificare și **TREBUIE** să autorizeze fiecare
	solicitare care îl utilizează

## Practici de bază pentru securitate

### 1. Validarea și igienizarea intrărilor
- **Validarea intrărilor**: Validați argumentele instrumentelor în raport cu schemele și regulile de afaceri. Tratați conținutul recuperat ca nefiabil; validarea singură nu poate preveni toate atacurile de tip prompt injection.
- **Aplicarea schemei parametrilor**: Implementați validarea strictă a schemelor JSON pentru toți parametrii instrumentelor și intrările API
- **Filtrarea conținutului**: Utilizați instrumente de detectare precum Microsoft Prompt Shields și Azure Content Safety, unde este cazul; un rezultat favorabil nu garantează că acel conținut este sigur
- **Igienizarea rezultatelor**: Validați și igienizați toate rezultatele modelului înainte de a le prezenta utilizatorilor sau sistemelor din aval

### 2. Excelență în autentificare și autorizare  
- **Furnizori externi de identitate**: Delegați autentificarea către furnizori de identitate consacrați (Microsoft Entra ID, furnizori OAuth 2.1) în loc să implementați autentificarea personalizată
- **Înregistrarea clienților**: Preferați Client ID Metadata Documents sau înregistrarea prealabilă; utilizați Dynamic Client Registration, depreciat, doar pentru compatibilitate
- **Descoperirea OAuth**: Publicați metadatele resursei RFC 9728 și o
  `resource_metadata` provocare. Includeți RFC 8707 `resource` atât în solicitările de
  autorizare, cât și în cele de token
- **PKCE și validarea răspunsului**: Utilizați S256. Validați un RFC 9207 prezent `iss`
  prin comparare exactă înainte de schimbul tokenului, chiar și fără anunțarea suportului;
  respingeți un `iss` lipsă atunci când suportul a fost anunțat
- **Acreditări asociate emitentului**: Asociați înregistrările și tokenurile cu emitentul;
  înregistrați-vă din nou la schimbarea serverelor de autorizare
- **Preluarea metadatelor**: Aplicați verificarea identității CIMD/a redirecționării și protecția SSRF
  pentru adresele rezolvate, redirecționări, modificări DNS, dimensiuni și limite de timp
- **Permisiuni detaliate**: Implementați permisiuni granulare, specifice fiecărui instrument, respectând principiul privilegiului minim
- **Gestionarea ciclului de viață al tokenurilor**: Utilizați tokenuri de acces cu durată scurtă, cu rotație sigură și validare corespunzătoare a audienței
- **Autentificare multifactor**: Impuneți MFA pentru accesul administrativ uman; utilizați acreditări adecvate, fără interacțiune, pentru sarcinile serviciilor

### 3. Protocoale de comunicații securizate
- **Securitatea nivelului de transport**: Utilizați HTTPS cu validarea corespunzătoare a certificatelor
	pentru comunicațiile MCP HTTP la distanță; pentru serverele stdio locale, utilizați izolarea proceselor și
	acreditări de mediu
- **Criptare de la un capăt la altul**: Implementați straturi suplimentare de criptare pentru datele extrem de sensibile aflate în tranzit și în repaus
- **Gestionarea certificatelor**: Asigurați gestionarea corespunzătoare a ciclului de viață al certificatelor, cu procese automate de reînnoire
- **Aplicarea versiunii protocolului**: Utilizați MCP `2026-07-28`, includeți metadatele de versiune
	obligatorii la fiecare solicitare și respingeți versiunile neacceptate

### 4. Limitarea avansată a ratei și protejarea resurselor
- **Limitarea ratei pe mai multe niveluri**: Implementați limitarea ratei în funcție de utilizator, acreditare,
  operațiune, instrument și resursă, pentru a preveni abuzurile
- **Limitarea adaptivă a ratei**: Utilizați limitarea ratei bazată pe învățare automată, care se adaptează la tiparele de utilizare și indicatorii de amenințare
- **Gestionarea cotelor de resurse**: Stabiliți limite adecvate pentru resursele de calcul, utilizarea memoriei și timpul de execuție
- **Protecție DDoS**: Implementați sisteme cuprinzătoare de protecție DDoS și analiză a traficului

### 5. Înregistrare și monitorizare cuprinzătoare
- **Înregistrarea structurată a auditurilor**: Implementați jurnale detaliate și interogabile pentru toate operațiunile MCP, execuțiile instrumentelor și evenimentele de securitate
- **Monitorizare de securitate în timp real**: Implementați sisteme SIEM cu detectarea anomaliilor bazată pe inteligență artificială pentru sarcinile MCP
- **Înregistrare conformă cu cerințele de confidențialitate**: Înregistrați evenimentele de securitate respectând cerințele și reglementările privind confidențialitatea datelor
- **Integrarea răspunsului la incidente**: Conectați sistemele de înregistrare la fluxurile automate de lucru pentru răspunsul la incidente

### 6. Practici îmbunătățite de stocare securizată
- **Module de securitate hardware**: Utilizați stocarea cheilor susținută de HSM (Azure Key Vault, AWS CloudHSM) pentru operațiuni criptografice esențiale
- **Gestionarea cheilor de criptare**: Implementați rotația, segregarea și controalele de acces corespunzătoare pentru cheile de criptare
- **Gestionarea secretelor**: Stocați toate cheile API, tokenurile și acreditările în sisteme dedicate de gestionare a secretelor
- **Clasificarea datelor**: Clasificați datele în funcție de nivelul de sensibilitate și aplicați măsurile de protecție adecvate

### 7. Gestionarea avansată a tokenurilor
- **Prevenirea transmiterii directe a tokenurilor**: Interziceți explicit tiparele de transmitere directă a tokenurilor care ocolesc controalele de securitate
- **Validarea audienței**: Verificați întotdeauna dacă revendicările audienței tokenului corespund identității serverului MCP vizat
- **Autorizarea bazată pe revendicări**: Implementați autorizarea detaliată pe baza revendicărilor tokenului și a atributelor utilizatorului
- **Asocierea tokenurilor**: Validați dacă tokenurile vizează resursa MCP dorită și
	asociați pe server identificatorii de stare ai aplicației cu principalul autentificat

### 8. Starea securizată a aplicației

- **Identificatori de stare criptografici**: Generați identificatori opaci, nedeterminiști
	pentru starea care persistă între solicitări
- **Asociere specifică utilizatorului**: Asociați fiecare identificator pe server cu principalul autentificat
	; nu aveți încredere într-un ID de utilizator furnizat de client
- **Controale ale ciclului de viață**: Expirați și revocați identificatorii și definiți modul în care apelanții
	recuperează datele de stare expirate
- **Autorizare la fiecare solicitare**: Verificați din nou autorizarea ori de câte ori este
	prezentat un identificator; acesta este un nume, nu o acreditare

### 9. Controale de securitate specifice IA
- **Apărare împotriva prompt injection**: Implementați Microsoft Prompt Shields cu tehnici de evidențiere, delimitare și marcare a datelor
- **Prevenirea otrăvirii instrumentelor**: Validați metadatele instrumentelor, monitorizați modificările dinamice și verificați integritatea instrumentelor
- **Validarea rezultatelor modelului**: Scanați rezultatele modelului pentru eventuale scurgeri de date, conținut dăunător sau încălcări ale politicilor de securitate
- **Protejarea ferestrei de context**: Implementați controale pentru a preveni atacurile de otrăvire și manipulare a ferestrei de context

### 10. Securitatea execuției instrumentelor
- **Izolarea execuției**: Executați instrumentele în medii izolate, containerizate și cu limite de resurse
- **Izolarea sistemului de fișiere**: Canonicizați căile și rezolvați legăturile simbolice înainte de a aplica
  restricția la directorul permis; un parametru de cale sau un URI de resursă nu reprezintă o autorizare
- **Separarea privilegiilor**: Executați instrumentele cu privilegiile minime necesare și cu conturi de serviciu separate
- **Izolarea rețelei**: Implementați segmentarea rețelei pentru mediile de execuție ale instrumentelor
- **Monitorizarea execuției**: Monitorizați execuția instrumentelor pentru comportamente anormale, utilizarea resurselor și încălcări ale securității

### 11. Validare continuă a securității
- **Testare automatizată a securității**: Integrați testarea de securitate în fluxurile CI/CD, folosind instrumente precum GitHub Advanced Security
- **Gestionarea vulnerabilităților**: Scanați periodic toate dependențele, inclusiv modelele IA și serviciile externe
- **Testare de penetrare**: Efectuați evaluări regulate de securitate care vizează în mod specific implementările MCP
- **Revizuiri de securitate a codului**: Impuneți revizuiri de securitate pentru toate modificările de cod asociate MCP

### 12. Securitatea lanțului de aprovizionare pentru IA
- **Verificarea componentelor**: Verificați proveniența, integritatea și securitatea tuturor componentelor IA (modele, reprezentări vectoriale, API-uri)
- **Gestionarea dependențelor**: Mențineți inventare actualizate ale tuturor dependențelor software și IA, urmărind vulnerabilitățile
- **Depozite de încredere**: Utilizați surse verificate și de încredere pentru toate modelele, bibliotecile și instrumentele IA
- **Monitorizarea lanțului de aprovizionare**: Monitorizați continuu furnizorii de servicii IA și depozitele de modele pentru a detecta compromiterea

## Modele avansate de securitate

### Note despre funcționalități vechi

[Roots, Sampling, Logging și DCR sunt depreciate, nu eliminate](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Preferați argumentele explicite, API-urile directe ale furnizorilor LLM, stderr/OpenTelemetry,
și CIMD sau înregistrarea prealabilă. Înregistrarea protocolului păstrată utilizează, pentru fiecare solicitare,
`_meta["io.modelcontextprotocol/logLevel"]`în loc de `logging/setLevel`.

### Arhitectură Zero Trust pentru MCP
- **Nu avea niciodată încredere, verifică întotdeauna**: Implementați verificarea continuă pentru toți participanții MCP
- **Microsegmentare**: Izolați componentele MCP prin controale granulare de rețea și identitate
- **Acces condiționat**: Implementați controale de acces bazate pe risc, care se adaptează contextului și comportamentului
- **Evaluarea continuă a riscului**: Evaluați dinamic postura de securitate pe baza indicatorilor de amenințare actuali

### Implementarea IA cu protejarea confidențialității
- **Minimizarea datelor**: Expuneți doar datele strict necesare pentru fiecare operațiune MCP
- **Confidențialitate diferențială**: Implementați tehnici de protejare a confidențialității pentru prelucrarea datelor sensibile
- **Criptare homomorfă**: Utilizați tehnici avansate de criptare pentru calcule securizate pe date criptate
- **Învățare federată**: Implementați abordări de învățare distribuită care păstrează localitatea și confidențialitatea datelor

### Răspunsul la incidente pentru sistemele IA
- **Proceduri de incident specifice IA**: Elaborați proceduri de răspuns la incidente adaptate amenințărilor specifice IA și MCP
- **Răspuns automatizat**: Implementați izolarea și remedierea automatizate pentru incidentele obișnuite de securitate IA  
- **Capacități criminalistice**: Mențineți capacitatea de pregătire criminalistică pentru compromiterea sistemelor IA și încălcările securității datelor
- **Proceduri de recuperare**: Stabiliți proceduri de recuperare după otrăvirea modelelor IA, atacuri de tip prompt injection și compromiterea serviciilor

## Resurse și standarde pentru implementare

### 🏔️ Instruire practică în securitate
- **[Atelierul MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** - Atelier practic cuprinzător pentru securizarea serverelor MCP în Azure
- **[Ghidul de securitate OWASP MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/)** - Arhitectură de referință și îndrumări de implementare pentru OWASP MCP Top 10

### Documentația oficială MCP
- [Specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Specificația actuală a protocolului MCP
- [Cele mai bune practici de securitate MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Îndrumări oficiale privind securitatea
- [Specificația de autorizare MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - Tipare de autorizare HTTP
- [Transporturi MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Cerințe privind transportul

### Soluții de securitate Microsoft
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Protecție avansată împotriva prompt injection
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Filtrare cuprinzătoare a conținutului IA
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Gestionarea identității și a accesului pentru întreprinderi
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Gestionarea securizată a secretelor și acreditărilor
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Scanarea securității lanțului de aprovizionare și a codului

### Standarde și cadre de securitate
- [Cele mai bune practici de securitate OAuth 2.1](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Îndrumări actuale privind securitatea OAuth
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Riscuri de securitate ale aplicațiilor web
- [OWASP Top 10 pentru LLM-uri](https://genai.owasp.org/download/43299/?tmstv=1731900559) - Riscuri de securitate specifice IA
- [Cadrul NIST de gestionare a riscurilor asociate IA](https://www.nist.gov/itl/ai-risk-management-framework) - Gestionarea cuprinzătoare a riscurilor asociate IA
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Sisteme de management al securității informațiilor

### Ghiduri și tutoriale de implementare
- [Azure API Management ca gateway de autentificare MCP](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Modele de autentificare pentru întreprinderi
- [Microsoft Entra ID cu servere MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Integrarea furnizorului de identitate
- [Implementarea stocării securizate a tokenurilor](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Cele mai bune practici pentru gestionarea tokenurilor
- [IA confidențială](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Protejați datele și modelele în timpul utilizării prin intermediul calculului confidențial

### Resurse avansate de securitate
- [Ciclul de viață al dezvoltării securizate Microsoft](https://www.microsoft.com/sdl) - Practici de dezvoltare securizată
- [Ghid pentru red teaming în IA](https://learn.microsoft.com/security/ai-red-team/) - Testare de securitate specifică IA
- [Modelarea amenințărilor pentru sistemele IA](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Metodologie de modelare a amenințărilor pentru IA
- [Ingineria confidențialității pentru IA](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Tehnici IA de protejare a confidențialității

### Conformitate și guvernanță
- [Conformitatea IA cu GDPR](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Conformitatea cu cerințele de confidențialitate în sistemele IA
- [Cadru de guvernanță a IA](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Implementarea IA responsabile
- [SOC 2 pentru serviciile IA](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Controale de securitate pentru furnizorii de servicii IA
- [Conformitatea IA cu HIPAA](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Cerințe de conformitate pentru IA în domeniul sănătății

### DevSecOps și automatizare
- [Flux DevSecOps pentru IA](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Fluxuri de dezvoltare IA securizate
- [Testare de securitate automatizată](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Validare continuă a securității
- [Securitatea infrastructurii ca și cod](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Implementarea securizată a infrastructurii
- [Securitatea containerelor pentru IA](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Securitatea containerizării sarcinilor de lucru IA

### Monitorizare și răspuns la incidente  
- [Azure Monitor pentru sarcini de lucru IA](https://learn.microsoft.com/azure/azure-monitor/overview) - Soluții complete de monitorizare
- [Răspuns la incidente de securitate IA](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Proceduri de gestionare a incidentelor specifice IA
- [SIEM pentru sisteme IA](https://learn.microsoft.com/azure/sentinel/overview) - Gestionarea informațiilor și evenimentelor de securitate
- [Microsoft Sentinel – informații despre amenințări](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Integrați fluxuri de informații despre amenințări în monitorizarea securității

## 🔄 Îmbunătățire continuă

### Fiți la curent cu evoluția standardelor
- **Actualizări ale specificației MCP**: Urmăriți modificările oficiale ale specificației MCP și recomandările de securitate
- **Informații despre amenințări**: Abonați-vă la fluxuri de informații despre amenințările la adresa IA și la baze de date cu vulnerabilități  
- **Implicarea comunității**: Participați la discuțiile și grupurile de lucru ale comunității de securitate MCP
- **Evaluare periodică**: Efectuați evaluări trimestriale ale nivelului de securitate și actualizați practicile în consecință

### Contribuiți la securitatea MCP
- **Cercetare în domeniul securității**: Contribuiți la cercetarea în domeniul securității MCP și la programele de divulgare a vulnerabilităților
- **Schimbul celor mai bune practici**: Împărtășiți comunității implementările de securitate și lecțiile învățate
- **Dezvoltarea standardelor**: Participați la elaborarea specificației MCP și la crearea standardelor de securitate
- **Dezvoltarea instrumentelor**: Dezvoltați și distribuiți instrumente și biblioteci de securitate pentru ecosistemul MCP

---

*Acest document prezintă cele mai bune practici de securitate MCP valabile la 9 septembrie 2026,
pe baza Specificației MCP `2026-07-28`. Practicile de securitate trebuie
revizuite periodic pe măsură ce evoluează protocolul și peisajul amenințărilor.*

## Concluzie

Autorizați fiecare operațiune în mod independent, considerați conținutul extern ca fiind de neîncredere
și protejați starea fără a vă baza pe deținerea unui identificator.

## Ce urmează

- Anterior: [Lecția de securitate](./README.md)
- Următorul opțional: [Cele mai bune practici de securitate MCP](./mcp-security-best-practices.md)
- Reveniți la: [Prezentarea generală a modulului de securitate](./README.md)
- Continuați parcursul de bază: [Autentificare simplă](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->