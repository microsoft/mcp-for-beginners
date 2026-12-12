# Subiecte avansate în MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Exemplele Python folosesc **3.13.17** și oficialul `mcp` SDK **2.3.0**.
Exemplul OAuth folosește Java **25.0.5.1+2**, Spring AI **2.1.0**, și MCP Java
SDK **2.2.0**. Consultați [exemplele executabile](./samples/README.md) pentru toate versiunile fixate ale furnizorilor
și [configurarea OAuth](./mcp-oauth2-demo/README.md) pentru versiunile Maven și Spring Boot.

[![MCP Avansat: Agenți AI Securizați, Scalabili și Multi-modali](../../../translated_images/ro/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Selectați imaginea pentru a viziona videoclipul lecției.

Explorați integrarea multimodală, scalabilitatea, securitatea și integrarea la nivel de întreprindere
în Model Context Protocol (MCP) aplicații.

## Unde se încadrează acest modul

Numerele modulelor nu indică ordinea în care trebuie parcurse toate lecțiile. Revino la acest
index în două momente ale parcursului ghidat:

1. **Etapa 3: autorizare.** Finalizează [securitatea Modulului 02](../02-Security/README.md)
   și [autentificarea simplă](../03-GettingStarted/11-simple-auth/README.md).
   Apoi parcurge [OAuth](./mcp-oauth2-demo/README.md) și
   [Microsoft Entra ID](./mcp-security-entra/README.md), în această ordine. Revino
   la [testare](../03-GettingStarted/08-testing/README.md) și implementare.
2. **Etapa 5: subiecte avansate.** După [Modulul 09](../09-CaseStudy/README.md),
   revino aici și alege celelalte lecții în funcție de obiectivele tale. Începe cu
   [integrarea](./mcp-integration/README.md), sau alege un subiect din tabel.

Lecțiile despre OAuth și Entra sunt de nivel intermediar; celelalte lecții sunt de nivel avansat.
Planificați aproximativ **60–120 de minute pentru fiecare lecție**, fără a include configurarea, descărcările,
și provizionarea în cloud. Indexul servește la navigare, nu este o lecție cu durată fixă.

## Prezentare generală

Folosiți exemplele locale pentru a învăța comportamentul protocolului, apoi evaluați identitatea,
disponibilitatea serviciului și capacitatea separat înainte de implementare.

Lecțiile care pot fi rulate folosesc mecanisme moderne de descoperire și metadate pentru fiecare solicitare, fără o
negociere de inițializare sau o sesiune de protocol. Exemplele învechite Roots și Sampling
au fost înlocuite cu un context explicit și apeluri directe către furnizor.
Tasks este o extensie opțională, nu o funcționalitate experimentală de bază.
O solicitare cu mai multe schimburi de mesaje (MRTR) permite unui server să solicite informații suplimentare și
clientului să reîncerce operația cu răspunsul primit.

## Obiective de învățare

Până la finalul acestei lecții, vei putea:

- Implementa capabilități multi-modale în cadrul MCP
- Proiecta arhitecturi scalabile MCP pentru scenarii cu cerere ridicată
- Aplica cele mai bune practici de securitate aliniate cu principiile MCP
- Integra MCP cu sisteme și cadre AI din mediul enterprise
- Optimiza performanța și fiabilitatea în medii de producție

## Lecții și proiecte demonstrative

| Link | Titlu | Descriere |
| ------ | ------- | ------------- |
| [5.1 Integrarea cu Azure](./mcp-integration/README.md) | Integrare cu Azure | Aflați cum să integrați serverul MCP în Azure |
| [5.2 Exemplu multimodal](./mcp-multi-modality/README.md) | Exemple MCP multimodale | Exemple de răspunsuri audio, imagine și multimodale |
| [5.3 Exemplu MCP OAuth2](./mcp-oauth2-demo/README.md) | Demonstrație OAuth2 | Autorizare locală asociată resurselor și instrumente MCP reale; implementarea în Azure necesită configurare și validare separate. |
| [5.4 Context explicit](./mcp-root-contexts/README.md) | Context explicit | Transmiteți contextul prin argumente, URI-uri de resurse și identificatori autorizați generați de server |
| [5.5 Rutare](./mcp-routing/README.md) | Rutare | Aflați despre diferitele tipuri de rutare |
| [5.6 Apelarea directă a unui model](./mcp-sampling/README.md) | Apelarea directă a unui model | Înlocuiți Sampling, care este depreciat, cu apeluri către furnizori configurate explicit și cu limite definite |
| [5.7 Scalare](./mcp-scaling/README.md) | Scalare | Aflați despre scalare |
| [5.8 Securitate](./mcp-security/README.md) | Securitate | Securizați serverul MCP |
| [5.9 Exemplu de căutare pe web](./web-search-mcp/README.md) | MCP pentru căutare pe web | Server și client MCP în Python, integrate cu SerpAPI pentru căutare în timp real pe web, în știri și produse, precum și pentru întrebări și răspunsuri. Demonstrează orchestrarea mai multor instrumente, integrarea API-urilor externe și gestionarea robustă a erorilor. |
| [5.10 Streaming în timp real](./mcp-realtimestreaming/README.md) | Streaming | Streamingul de date în timp real a devenit esențial în lumea actuală, bazată pe date, în care companiile și aplicațiile au nevoie de acces imediat la informații pentru a lua decizii la timp. |
| [5.11 Căutare web în timp real](./mcp-realtimesearch/README.md) | Căutare web | Aflați cum transformă MCP căutarea web în timp real, oferind o abordare standardizată pentru gestionarea contextului între modele AI, motoare de căutare și aplicații. |
| [5.12 Autentificarea Entra ID pentru serverele Model Context Protocol](./mcp-security-entra/README.md) | Autentificare Entra ID | Microsoft Entra ID oferă o soluție robustă, bazată pe cloud, pentru gestionarea identității și a accesului, contribuind la asigurarea faptului că numai utilizatorii și aplicațiile autorizate pot interacționa cu serverul MCP. |
| [5.13 Integrarea cu agenții Microsoft Foundry](./mcp-foundry-agent-integration/README.md) | Integrarea cu Microsoft Foundry | Aflați cum să integrați serverele Model Context Protocol cu agenții Microsoft Foundry, activând orchestrarea puternică a instrumentelor și capabilitățile AI pentru companii, prin conexiuni standardizate la surse de date externe. |
| [5.14 Ingineria contextului](./mcp-contextengineering/README.md) | Ingineria contextului | Oportunitățile viitoare oferite de tehnicile de inginerie a contextului pentru serverele MCP, inclusiv optimizarea contextului, gestionarea dinamică a contextului și strategii de inginerie eficientă a prompturilor în cadrul MCP. |
| [5.15 Transport personalizat MCP](./mcp-transport/README.md) | Transport personalizat | Aflați cum să implementați mecanisme de transport personalizate pentru scenarii specializate de comunicare MCP. |
| [5.16 Analiză aprofundată a caracteristicilor protocolului](./mcp-protocol-features/README.md) | Caracteristicile protocolului | Stăpâniți caracteristicile avansate ale protocolului, inclusiv notificările de progres, anularea solicitărilor, șabloanele de resurse și tiparele de gestionare a erorilor. |
| [5.17 Raționament adversarial cu mai mulți agenți](./mcp-adversarial-agents/README.md) | Agenți adversariali | Folosiți doi agenți cu poziții opuse și același set de instrumente MCP pentru a depista halucinațiile, a evidenția cazurile-limită și a obține rezultate mai bine calibrate prin dezbateri structurate. |
| [5.18 Agent găzduit cu Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Opțional – necesită cloud.** Creați un agent găzduit în Python sau .NET, care își obține instrumentele dintr-un toolbox Microsoft Foundry, solicită aprobarea utilizatorului înainte de a folosi instrumentele care o necesită, fixează versiunile toolbox-ului și utilizează căutarea instrumentelor. Necesită resurse Azure (cu plată). |
| [5.19 Extensii beta](./mcp-beta-extensions/README.md) | Extensii | **Opțional.** Comparați Skills, Server Cards și Events în funcție de etapa ciclului de viață și de dată, apoi rulați local un set de testare Events în modul de interogare periodică. Niciuna dintre acestea nu face parte obligatoriu din nucleu. |
| [5.20 Extensia Tasks: returnați o sarcină, nu o promisiune](./mcp-tasks/README.md) | Extensii | Negociați extensia Beta Tasks, returnați un identificator persistent al sarcinii pentru un apel lung al unui instrument, apoi interogați periodic și furnizați intrarea folosind `tasks/update`, anulați și reluați după o repornire. Tasks rămâne neutilizată dacă nu este activată explicit. |
| [5.21 Politica gateway-ului: autorizați solicitarea pe care gateway-ul o redirecționează efectiv](./mcp-gateway-policy/README.md) | Gateway-uri | Verificați rutarea și `Mcp-Param-*` antetele în raport cu corpul solicitării, autorizați pe baza tokenului, solicitați domenii de acces suplimentare, propagați contextul de urmărire W3C și reîncercați în siguranță scrierile pierdute. Python și TypeScript, cu o politică APIM opțională. |
| [5.22 Autentificarea pentru companii: cine a emis acest token și pentru cine?](./mcp-enterprise-auth/README.md) | Autorizare pentru companii (opțional) | Comparați delegarea utilizatorului, acreditările clientului și schimbul ID-JAG pentru autorizarea gestionată de companie, în funcție de emitent și de publicul-țintă, folosind numai emitenți locali. Python, TypeScript. |
## Rulați și validați

Pentru exemplele Python locale, deschideți PowerShell în `05-AdvancedTopics` și
creați și activați un mediu virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

Clientul afișează protocolul selectat, instrumentele, o resursă și un rezultat de observație cu limite
rezultatul observației. Comanda de testare raportează un rezumat al reușitelor/eșecurilor. Dacă o
Dacă politica PowerShell împiedică activarea, folosește `.\.venv\Scripts\python.exe`
în loc de `python` în fiecare comandă. Dacă o dependență nu poate fi instalată,
verifică versiunea Python și eroarea pachetului înainte de a rula din nou.

Pe Windows cu Python 3.13.14, clientul stdio și notebook-ul offline au expirat
în timpul descoperirii fără `PYTHONUNBUFFERED=1`; setarea acestuia conform exemplului a permis
ca ambele să ruleze. Cauza de bază este necunoscută, iar soluția temporară s-ar putea comporta
diferit cu Python 3.13.17. Dacă descoperirea încă expiră, folosiți
exercițiul cu coada în același proces și raportați eșecul în loc să-l considerați o
rulare reușită.

Un [index de exemple](./samples/README.md) asociază fiecare lecție cu sursa executabilă.
Testele folosesc clienți MCP oficiali reali, cu limitele cloud/ale furnizorilor simulate.
Caietul [de lucru offline](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
nu necesită acreditări cloud. Pentru integrarea cu agenți, folosiți puntea Python
și exercițiul de protocol offline.

**NEVERIFICAT:** Azure în direct/Foundry, furnizori externi de identitate, SerpAPI,
iar implementările brokerului nu au fost testate aici deoarece resursele necesare
și acreditările nu erau disponibile. Caracteristicile de încărcare nu au fost măsurate;
măsurați-le în raport cu implementarea dvs.
Datele locale sintetice sunt etichetate explicit și nu sunt
niciodată o soluție de rezervă pentru producție. Exemplele HTTP de calcul local nu sunt implementări securizate;
utilizați exemplul OAuth pentru un transport protejat și consultați cerințele actuale de
[autorizare](./mcp-security/README.md) aplicabile.

## Referințe suplimentare

Pentru cele mai actualizate informații despre subiecte avansate MCP, consultați:
- [Documentația MCP](https://modelcontextprotocol.io/)
- [Specificația MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Depozitul GitHub](https://github.com/modelcontextprotocol)
- [Proiectul mondial deschis pentru securitatea aplicațiilor (OWASP) riscuri][owasp] -
  Riscuri de securitate și măsuri de atenuare
- [Atelierul de securitate Sherpa](https://azure-samples.github.io/sherpa/) -
  Instruire practică în domeniul securității

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Idei principale

- Implementările MCP multimodale extind capabilitățile AI dincolo de procesarea textului
- Scalați implementările la nivel de întreprindere folosind scalarea orizontală și verticală bazată pe măsurători
- Măsurile cuprinzătoare de securitate protejează datele și asigură controlul adecvat al accesului
- Integrați Azure OpenAI și Microsoft Foundry prin limite explicite
- Optimizați arhitectura și gestionați resursele în mod deliberat

## Exercițiu

Proiectați o implementare MCP de nivel enterprise pentru un caz de utilizare specific:

1. Identificați cerințele multimodale pentru cazul dvs. de utilizare
2. Evidențiați controlurile de securitate necesare pentru protejarea datelor sensibile
3. Proiectați o arhitectură scalabilă care poate gestiona încărcări variabile
4. Planificați punctele de integrare cu sistemele AI din întreprindere
5. Documentați potențialele blocaje de performanță și strategiile de atenuare

## Resurse suplimentare

- [Documentația Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Documentația Microsoft Foundry](https://learn.microsoft.com/azure/foundry/)

---

## Ce urmează

În etapa 3, începe cu [OAuth](./mcp-oauth2-demo/README.md). În etapa 5,
începe cu [integrarea](./mcp-integration/README.md) sau folosește tabelul lecțiilor
pentru a selecta un subiect avansat. După ce termini subiectele alese, continuă către
[contribuțiile comunității](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->