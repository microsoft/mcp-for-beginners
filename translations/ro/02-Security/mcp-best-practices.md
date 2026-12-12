# Ghid rapid privind securitatea MCP

Această lecție vizează [specificația MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivel:** Referință intermediară. **Durată estimată:** 30 de minute, fără a include
configurarea.

**Condiții preliminare:** Parcurgeți mai întâi [lecția despre securitate](./README.md) . O
audiență **a tokenului** identifică serviciul căruia îi este destinat; **domeniul de aplicare**
numește o operațiune permisă. Consultați [termenii avansați](./README.md#terms-for-the-advanced-references)
pentru terminologia OAuth și a solicitărilor.

## Obiective de învățare

După ce parcurgeți această referință, veți putea:

- Să identificați verificările de autentificare, autorizare și gestionare a intrărilor pentru un instrument.
- Să explicați de ce un identificator de stare sau un filtru de conținut nu acordă permisiuni.

## Cum se utilizează această referință

Pentru o primă evaluare, concentrați-vă asupra controalelor obligatorii, validării intrărilor,
autentificării și stării aplicației. Secțiunile rămase conțin idei opționale
pentru implementări mai complexe, nu o listă de produse pe care trebuie să le instalați.
De exemplu, dacă un instrument citește un fișier, verificați dacă apelantul are permisiunea să citească acel fișier
și dacă calea rezolvată rămâne în directorul permis.

**Verificare:** Este suficient un identificator de fișier imprevizibil pentru a autoriza citirea?
Nu. Verificați apelantul și accesul acestuia la fișierul respectiv la fiecare solicitare.
Utilizați [referința privind controalele](./mcp-security-controls.md) pentru o analiză mai aprofundată.

Acest ghid cuprinzător prezintă cele mai importante bune practici de securitate pentru
implementarea sistemelor Model Context Protocol (MCP) bazate pe
**Specificația MCP 2026-07-28** și pe standardele actuale din industrie. Aceste
practici abordează atât problemele tradiționale de securitate, cât și amenințările specifice IA
caracteristice implementărilor MCP.

Utilizați [specificația `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/),
[cerințele de autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
și [îndrumările oficiale privind securitatea](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
ca surse ale cerințelor de protocol.

## Modelul actual al solicitărilor

Trimiteți versiunea de protocol rezervată, identitatea clientului și capabilitățile în
`_meta` la fiecare solicitare. HTTP impune și `MCP-Protocol-Version`,
`Mcp-Method`, precum și `Mcp-Name` pentru operațiunile denumite. Utilizați `server/discover`;
nu există o negociere inițială sau o sesiune de protocol. Validați Host și Origin înainte de
a direcționa solicitarea. Utilizați `resultType` și instrucțiuni de cache privat pentru datele care depind de apelant.

Utilizați MRTR pentru intrări suplimentare, reautorizați fiecare reîncercare și asociați datele protejate
`requestState` cu identitatea principală, operațiunea și expirarea acestora. Tratați rezultatele instrumentelor și
textul resurselor ca date nefiabile. Pentru starea aplicației, utilizați argumente explicite și identificatori
asociați identității principale, nu o conexiune. Consultați
[lista completă de verificare a modelului solicitărilor](./README.md#secure-the-current-request-model)
și [exemplul de autorizare](./samples/cimd-dcr-auth/README.md).

## Cerințe critice de securitate

### Controale de securitate obligatorii (Cerințe MUST)

1. **Validarea tokenurilor**: Serverele MCP **NU TREBUIE SĂ** accepte tokenuri care nu au fost emise în mod explicit pentru serverul MCP însuși
2. **Verificarea autorizării**: Serverele MCP care implementează autorizarea **TREBUIE SĂ** verifice TOATE solicitările primite
3. **Consimțământul utilizatorului**: Serverele proxy MCP care utilizează ID-uri statice ale unor clienți terți **TREBUIE SĂ** obțină consimțământ explicit pentru fiecare client MCP înainte de a redirecționa un flux de autorizare
4. **Securitatea identificatorului de stare**: Serverele MCP **NU TREBUIE SĂ** trateze deținerea unui
	identificator de stare al aplicației drept autentificare și **TREBUIE SĂ** autorizeze fiecare
	solicitare care îl utilizează

## Practici esențiale de securitate

### 1. Validarea și igienizarea intrărilor
- **Validarea intrărilor**: Validați argumentele instrumentelor în raport cu schemele și regulile de business. Tratați conținutul recuperat ca nefiabil; validarea singură nu poate preveni toate atacurile de injectare a prompturilor.
- **Aplicarea schemei parametrilor**: Implementați validarea strictă a schemei JSON pentru toți parametrii instrumentelor și intrările API
- **Filtrarea conținutului**: Utilizați instrumente de detectare precum Microsoft Prompt Shields și Azure Content Safety, dacă este cazul; un rezultat favorabil nu garantează că un conținut este sigur
- **Igienizarea rezultatelor**: Validați și igienizați toate rezultatele modelului înainte de a le prezenta utilizatorilor sau sistemelor din aval

### 2. Excelență în autentificare și autorizare  
- **Furnizori de identitate externi**: Delegați autentificarea unor furnizori de identitate consacrați (Microsoft Entra ID, furnizori OAuth 2.1) în loc să implementați o autentificare personalizată
- **Înregistrarea clientului**: Preferați documentele de metadate ale ID-ului clientului sau preînregistrarea; utilizați înregistrarea dinamică a clientului, depreciată, doar pentru compatibilitate
- **Descoperirea OAuth**: Publicați metadatele resursei RFC 9728 și o
  `resource_metadata` provocare. Includeți RFC 8707 `resource` atât în
  solicitările de autorizare, cât și în cele de token
- **PKCE și validarea răspunsului**: Utilizați S256. Validați valoarea RFC 9207 `iss`
  dacă este prezentă, prin comparare exactă înainte de schimbul tokenului, chiar și fără anunțarea suportului;
  respingeți o valoare `iss` lipsă atunci când suportul a fost anunțat
- **Date de autentificare asociate emitentului**: Asociați înregistrările și tokenurile cu emitentul;
  înregistrați-vă din nou când schimbați serverele de autorizare
- **Preluarea metadatelor**: Aplicați validarea identității CIMD/a redirecționărilor și protecția împotriva SSRF
  pentru adresele rezolvate, redirecționări, modificări DNS, dimensiuni și perioade de expirare
- **Permisiuni granulare**: Implementați permisiuni granulare, specifice fiecărui instrument, respectând principiul privilegiului minim
- **Gestionarea ciclului de viață al tokenurilor**: Utilizați tokenuri de acces cu durată scurtă, rotație sigură și validarea corectă a audienței
- **Autentificare multifactor**: Solicitați MFA pentru accesul administrativ uman; utilizați acreditări noninteractive adecvate pentru sarcinile serviciilor

### 3. Protocoale de comunicație securizate
- **Securitatea nivelului de transport**: Utilizați HTTPS cu validarea corectă a certificatelor
	pentru comunicațiile MCP HTTP la distanță; pentru serverele locale stdio, utilizați izolarea proceselor și acreditări
	de mediu
- **Criptare de la un capăt la altul**: Implementați straturi suplimentare de criptare pentru datele extrem de sensibile, atât în tranzit, cât și în repaus
- **Gestionarea certificatelor**: Asigurați gestionarea corectă a ciclului de viață al certificatelor, cu procese automate de reînnoire
- **Aplicarea versiunii protocolului**: Utilizați MCP `2026-07-28`, includeți metadatele de
	versiune obligatorii în fiecare solicitare și respingeți versiunile nesuportate

### 4. Limitarea avansată a ratei și protejarea resurselor
- **Limitarea ratei pe mai multe niveluri**: Implementați limitarea ratei în funcție de utilizator, acreditare,
  operațiune, instrument și resursă, pentru a preveni abuzurile
- **Limitarea adaptivă a ratei**: Utilizați limitarea ratei bazată pe învățare automată, care se adaptează la tiparele de utilizare și la indicatorii de amenințare
- **Gestionarea cotelor de resurse**: Stabiliți limite adecvate pentru resursele de calcul, utilizarea memoriei și durata execuției
- **Protecție împotriva DDoS**: Implementați sisteme cuprinzătoare de protecție împotriva DDoS și de analiză a traficului

### 5. Înregistrare și monitorizare cuprinzătoare
- **Jurnalizare structurată de audit**: Implementați jurnale detaliate și ușor de căutat pentru toate operațiunile MCP, execuțiile instrumentelor și evenimentele de securitate
- **Monitorizare de securitate în timp real**: Implementați sisteme SIEM cu detectarea anomaliilor bazată pe IA pentru sarcinile de lucru MCP
- **Jurnalizare care respectă confidențialitatea**: Înregistrați evenimentele de securitate respectând cerințele și reglementările privind confidențialitatea datelor
- **Integrarea răspunsului la incidente**: Conectați sistemele de jurnalizare la fluxuri automatizate de răspuns la incidente

### 6. Practici îmbunătățite de stocare securizată
- **Module de securitate hardware**: Utilizați stocarea cheilor protejată de HSM (Azure Key Vault, AWS CloudHSM) pentru operațiuni criptografice esențiale
- **Gestionarea cheilor de criptare**: Implementați rotația, separarea și controalele de acces corespunzătoare pentru cheile de criptare
- **Gestionarea secretelor**: Stocați toate cheile API, tokenurile și acreditările în sisteme dedicate de gestionare a secretelor
- **Clasificarea datelor**: Clasificați datele în funcție de nivelul de sensibilitate și aplicați măsurile de protecție adecvate

### 7. Gestionarea avansată a tokenurilor
- **Prevenirea retransmiterii tokenurilor**: Interziceți în mod explicit tiparele de retransmitere a tokenurilor care eludează controalele de securitate
- **Validarea audienței**: Verificați întotdeauna dacă revendicările de audiență ale tokenului corespund identității serverului MCP vizat
- **Autorizare bazată pe revendicări**: Implementați autorizarea granulară pe baza revendicărilor tokenului și a atributelor utilizatorului
- **Asocierea tokenurilor**: Validați dacă tokenurile vizează resursa MCP dorită și
	asociați pe server identificatorii de stare ai aplicației cu identitatea principală autentificată

### 8. Securizarea stării aplicației

- **Identificatori criptografici de stare**: Generați identificatori opaci, nedeterministici
	pentru starea care persistă între solicitări
- **Asociere specifică utilizatorului**: Asociați fiecare identificator pe server cu identitatea principală autentificată
	; nu aveți încredere într-un ID de utilizator furnizat de client
- **Controale privind ciclul de viață**: Expirați și revocați identificatorii și definiți modul în care apelanții
	recuperează starea expirată
- **Autorizare la fiecare solicitare**: Verificați din nou autorizarea ori de câte ori este prezentat un identificator
	; un identificator este un nume, nu o acreditare

### 9. Controale de securitate specifice IA
- **Apărarea împotriva injectării prompturilor**: Implementați Microsoft Prompt Shields folosind tehnici de evidențiere, delimitare și marcare a datelor
- **Prevenirea otrăvirii instrumentelor**: Validați metadatele instrumentelor, monitorizați modificările dinamice și verificați integritatea instrumentelor
- **Validarea rezultatelor modelului**: Scanați rezultatele modelului pentru posibile scurgeri de date, conținut dăunător sau încălcări ale politicilor de securitate
- **Protejarea ferestrei de context**: Implementați controale pentru a preveni otrăvirea ferestrei de context și atacurile de manipulare

### 10. Securitatea executării instrumentelor
- **Izolarea execuției**: Executați instrumentele în medii izolate, containerizate și cu limite de resurse
- **Izolarea sistemului de fișiere**: Canonizați căile și rezolvați legăturile simbolice înainte de a aplica
  directorul permis; un parametru de cale sau un URI de resursă nu constituie autorizare
- **Separarea privilegiilor**: Executați instrumentele cu privilegiile minime necesare și conturi de serviciu separate
- **Izolarea rețelei**: Implementați segmentarea rețelei pentru mediile de execuție a instrumentelor
- **Monitorizarea execuției**: Monitorizați execuția instrumentelor pentru comportamente anormale, utilizarea resurselor și încălcări ale securității

### 11. Validare continuă a securității
- **Testare automatizată de securitate**: Integrați testarea de securitate în fluxurile/CI/CD, utilizând instrumente precum GitHub Advanced Security
- **Gestionarea vulnerabilităților**: Scanați periodic toate dependențele, inclusiv modelele IA și serviciile externe
- **Testarea de penetrare**: Efectuați evaluări regulate de securitate care vizează în mod specific implementările MCP
- **Evaluări de securitate a codului**: Impuneți evaluări de securitate pentru toate modificările codului asociat MCP

### 12. Securitatea lanțului de aprovizionare pentru IA
- **Verificarea componentelor**: Verificați proveniența, integritatea și securitatea tuturor componentelor IA (modele, încorporări, API-uri)
- **Gestionarea dependențelor**: Mențineți inventare actualizate ale tuturor dependențelor software și IA, urmărind vulnerabilitățile
- **Depozite de încredere**: Utilizați surse verificate și de încredere pentru toate modelele IA, bibliotecile și instrumentele
- **Monitorizarea lanțului de aprovizionare**: Monitorizați continuu furnizorii de servicii IA și depozitele de modele pentru a detecta compromiterea acestora

## Modele avansate de securitate

### Note despre funcționalități vechi

[Roots, Sampling, Logging și DCR sunt depreciate, nu eliminate](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Preferați argumentele explicite, API-urile directe ale furnizorilor LLM, stderr/OpenTelemetry,
și CIMD sau preînregistrarea. Jurnalizarea protocolului păstrată utilizează elemente per solicitare
`_meta["io.modelcontextprotocol/logLevel"]`, nu `logging/setLevel`.

### Arhitectură Zero Trust pentru MCP
- **Nu aveți niciodată încredere, verificați întotdeauna**: Implementați verificarea continuă pentru toți participanții MCP
- **Microsegmentare**: Izolați componentele MCP prin controale granulare de rețea și identitate
- **Acces condiționat**: Implementați controale de acces bazate pe risc, care se adaptează la context și comportament
- **Evaluarea continuă a riscurilor**: Evaluați dinamic postura de securitate pe baza indicatorilor actuali de amenințare

### Implementarea IA care protejează confidențialitatea
- **Minimizarea datelor**: Expuneți doar datele strict necesare pentru fiecare operațiune MCP
- **Confidențialitate diferențială**: Implementați tehnici de protejare a confidențialității pentru prelucrarea datelor sensibile
- **Criptare homomorfă**: Utilizați tehnici avansate de criptare pentru calcule securizate asupra datelor criptate
- **Învățare federată**: Implementați abordări de învățare distribuită care păstrează localitatea și confidențialitatea datelor

### Răspunsul la incidente pentru sistemele IA
- **Proceduri de incident specifice IA**: Elaborați proceduri de răspuns la incidente adaptate amenințărilor specifice IA și MCP
- **Răspuns automatizat**: Implementați izolarea și remedierea automatizate pentru incidentele comune de securitate IA  
- **Capacități criminalistice**: Mențineți pregătirea pentru investigații criminalistice în cazul compromiterii sistemelor IA și al încălcării securității datelor
- **Proceduri de recuperare**: Stabiliți proceduri de recuperare după otrăvirea modelelor IA, atacuri de injectare a prompturilor și compromiterea serviciilor

## Resurse și standarde pentru implementare

### 🏔️ Instruire practică în securitate
- **[Atelierul MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** - Atelier practic cuprinzător pentru securizarea serverelor MCP în Azure
- **[Ghidul OWASP pentru securitatea MCP în Azure](https://microsoft.github.io/mcp-azure-security-guide/)** - Arhitectură de referință și îndrumări de implementare pentru OWASP MCP Top 10

### Documentația oficială MCP
- [Specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Specificația actuală a protocolului MCP
- [Bune practici de securitate MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Îndrumări oficiale privind securitatea
- [Specificația de autorizare MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - Tipare de autorizare HTTP
- [Transporturile MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Cerințe privind transportul

### Soluții de securitate Microsoft
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Protecție avansată împotriva injectării prompturilor
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Filtrare cuprinzătoare a conținutului IA
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Gestionarea identității și accesului la nivel de întreprindere
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Gestionare securizată a secretelor și acreditărilor
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Scanarea securității lanțului de aprovizionare și a codului

### Standarde și cadre de securitate
- [Bune practici de securitate OAuth 2.1](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Îndrumări actuale privind securitatea OAuth
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Riscuri de securitate ale aplicațiilor web
- [OWASP Top 10 pentru LLM-uri](https://genai.owasp.org/download/43299/?tmstv=1731900559) - Riscuri de securitate specifice IA
- [Cadrul NIST de gestionare a riscurilor AI](https://www.nist.gov/itl/ai-risk-management-framework) - Gestionarea cuprinzătoare a riscurilor AI
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Sisteme de management al securității informațiilor

### Ghiduri și tutoriale de implementare
- [Azure API Management ca gateway de autentificare MCP](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Modele de autentificare pentru întreprinderi
- [Microsoft Entra ID cu servere MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Integrarea furnizorilor de identitate
- [Implementarea stocării securizate a tokenurilor](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Cele mai bune practici de gestionare a tokenurilor
- [AI confidențială](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Protejați datele și modelele în timpul utilizării, cu ajutorul calculului confidențial

### Resurse avansate de securitate
- [Ciclul de viață al dezvoltării securizate Microsoft](https://www.microsoft.com/sdl) - Practici de dezvoltare securizată
- [Ghid pentru echipele roșii AI](https://learn.microsoft.com/security/ai-red-team/) - Testare de securitate specifică AI
- [Modelarea amenințărilor pentru sistemele AI](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Metodologie de modelare a amenințărilor AI
- [Ingineria confidențialității pentru AI](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Tehnici AI care protejează confidențialitatea

### Conformitate și guvernanță
- [Conformitatea AI cu GDPR](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Conformitatea sistemelor AI cu cerințele de confidențialitate
- [Cadru de guvernanță AI](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Implementarea AI responsabile
- [SOC 2 pentru serviciile AI](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Controale de securitate pentru furnizorii de servicii AI
- [Conformitatea AI cu HIPAA](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Cerințe de conformitate pentru AI în domeniul sănătății

### DevSecOps și automatizare
- [Flux DevSecOps pentru AI](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Fluxuri securizate de dezvoltare AI
- [Testare automatizată de securitate](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Validare continuă a securității
- [Securitatea infrastructurii ca și cod](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Implementarea securizată a infrastructurii
- [Securitatea containerelor pentru AI](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Securitatea containerizării sarcinilor de lucru AI

### Monitorizare și răspuns la incidente  
- [Azure Monitor pentru sarcini de lucru AI](https://learn.microsoft.com/azure/azure-monitor/overview) - Soluții cuprinzătoare de monitorizare
- [Răspuns la incidente de securitate AI](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Proceduri de răspuns la incidente specifice AI
- [SIEM pentru sisteme AI](https://learn.microsoft.com/azure/sentinel/overview) - Gestionarea informațiilor și evenimentelor de securitate
- [Informații despre amenințări în Microsoft Sentinel](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Integrați fluxuri de informații despre amenințări în monitorizarea securității

## 🔄 Îmbunătățire continuă

### Țineți pasul cu evoluția standardelor
- **Actualizări ale specificației MCP**: Urmăriți modificările oficiale ale specificației MCP și avizele de securitate
- **Informații despre amenințări**: Abonați-vă la fluxuri de informații despre amenințările de securitate AI și la baze de date privind vulnerabilitățile  
- **Implicarea comunității**: Participați la discuțiile și grupurile de lucru ale comunității privind securitatea MCP
- **Evaluare periodică**: Evaluați trimestrial nivelul de securitate și actualizați practicile în consecință

### Contribuția la securitatea MCP
- **Cercetare în domeniul securității**: Contribuiți la cercetarea în domeniul securității MCP și la programele de dezvăluire a vulnerabilităților
- **Partajarea celor mai bune practici**: Împărtășiți comunității implementările de securitate și lecțiile învățate
- **Dezvoltarea standardelor**: Participați la dezvoltarea specificației MCP și la crearea standardelor de securitate
- **Dezvoltarea instrumentelor**: Dezvoltați și distribuiți instrumente și biblioteci de securitate pentru ecosistemul MCP

---

*Acest document prezintă cele mai bune practici de securitate MCP valabile la 9 septembrie 2026,
pe baza Specificației MCP `2026-07-28`. Practicile de securitate ar trebui revizuite în mod regulat
pe măsură ce protocolul și peisajul amenințărilor evoluează.*

## Concluzie

Autorizați fiecare operațiune în mod independent, considerați conținutul extern ca fiind de neîncredere
și protejați starea fără a vă baza pe deținerea unui identificator.

## Ce urmează

- Anterior: [Lecție de securitate](./README.md)
- Următorul opțional: [Cele mai bune practici de securitate MCP](./mcp-security-best-practices.md)
- Reveniți la: [Prezentarea generală a modulului de securitate](./README.md)
- Continuați parcursul principal: [Autentificare simplă](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->