# Subiecte avansate în MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Exemplele Python folosesc versiunea **3.13.17** și SDK-ul oficial `mcp` SDK **2.3.0**.
Exemplul OAuth folosește Java **25.0.5.1+2**, Spring AI **2.1.0**, și SDK-ul Java MCP
SDK **2.2.0**. Consultați [exemplele care pot fi rulate](./samples/README.md) pentru toate versiunile fixe ale dependențelor
și [configurarea OAuth](./mcp-oauth2-demo/README.md) pentru versiunile Maven și Spring Boot.

[![MCP Avansat: Agenți AI Securizați, Scalabili și Multi-modali](../../../translated_images/ro/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Selectați imaginea pentru a viziona videoclipul lecției.

Explorați integrarea multimodală, scalabilitatea, securitatea și la nivel de întreprindere
integrarea în Model Context Protocol (MCP) aplicații.

## Unde se încadrează acest modul

Numerele modulelor nu indică ordinea în care se citește fiecare lecție. Revino la acest
index în două momente ale parcursului ghidat:

1. **Etapa 3: autorizare.** Parcurgeți [Securitatea modulului 02](../02-Security/README.md)
   și [autentificarea simplă](../03-GettingStarted/11-simple-auth/README.md).
   Apoi parcurgeți [OAuth](./mcp-oauth2-demo/README.md) și
   [Microsoft Entra ID](./mcp-security-entra/README.md), în această ordine. Reveniți
   la [testare](../03-GettingStarted/08-testing/README.md) și implementare.
2. **Etapa 5: subiecte avansate.** După [Modulul 09](../09-CaseStudy/README.md),
   reveniți aici și alegeți celelalte lecții în funcție de obiectivele dvs. Începeți cu
   [integrarea](./mcp-integration/README.md), sau alegeți un subiect din tabel.

Lecțiile despre OAuth și Entra sunt de nivel intermediar; celelalte lecții sunt avansate.
Planificați aproximativ **60–120 de minute pentru fiecare lecție**, fără a include configurarea, descărcările,
și furnizarea resurselor cloud. Indexul este destinat navigării, nu reprezintă o lecție cronometrată.

## Prezentare generală

Folosiți exemplele locale pentru a învăța comportamentul protocolului, apoi evaluați identitatea,
disponibilitatea serviciului și capacitatea separat înainte de implementare.

Lecțiile executabile folosesc mecanisme moderne de descoperire și metadate specifice fiecărei solicitări, fără o
negociere de inițializare sau sesiune de protocol. Exemplele Roots și Sampling depreciate
au fost înlocuite cu un context explicit și apeluri directe către furnizor.
Tasks sunt o extensie opțională, nu o funcționalitate experimentală de bază.
O solicitare cu mai multe schimburi (MRTR) permite unui server să solicite date suplimentare și
clientului să reîncerce operațiunea cu răspunsul.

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
| [5.3 Exemplu MCP OAuth2](./mcp-oauth2-demo/README.md) | Demonstrație OAuth2 | Autorizare locală, legată de resurse, și instrumente MCP reale; implementarea în Azure necesită configurare și validare separate. |
| [5.4 Context explicit](./mcp-root-contexts/README.md) | Context explicit | Transmiteți contextul prin argumente, URI-uri de resurse și identificatori gestionați de server, autorizați |
| [5.5 Rutare](./mcp-routing/README.md) | Rutare | Aflați despre diferite tipuri de rutare |
| [5.6 Apelarea directă a unui model](./mcp-sampling/README.md) | Apelarea directă a unui model | Înlocuiți Sampling, învechit, cu apeluri la furnizor configurate explicit și cu limite definite |
| [5.7 Scalare](./mcp-scaling/README.md) | Scalare | Aflați despre scalare |
| [5.8 Securitate](./mcp-security/README.md) | Securitate | Securizați serverul MCP |
| [5.9 Exemplu de căutare web](./web-search-mcp/README.md) | Căutare web MCP | Server și client MCP în Python care se integrează cu SerpAPI pentru căutare web, de știri și de produse în timp real, precum și pentru întrebări și răspunsuri. Demonstrează orchestrarea mai multor instrumente, integrarea API-urilor externe și gestionarea robustă a erorilor. |
| [5.10 Streaming în timp real](./mcp-realtimestreaming/README.md) | Streaming | Streamingul de date în timp real a devenit esențial în lumea actuală bazată pe date, în care companiile și aplicațiile au nevoie de acces imediat la informații pentru a lua decizii la timp. |
| [5.11 Căutare web în timp real](./mcp-realtimesearch/README.md) | Căutare web | Căutarea web în timp real: cum transformă MCP căutarea web în timp real, oferind o abordare standardizată pentru gestionarea contextului între modelele AI, motoarele de căutare și aplicații. |
| [5.12 Autentificare Entra ID pentru serverele Model Context Protocol](./mcp-security-entra/README.md) | Autentificare Entra ID | Microsoft Entra ID oferă o soluție robustă, bazată pe cloud, pentru gestionarea identității și accesului, contribuind la asigurarea faptului că numai utilizatorii și aplicațiile autorizate pot interacționa cu serverul MCP. |
| [5.13 Integrarea agenților Microsoft Foundry](./mcp-foundry-agent-integration/README.md) | Integrare cu Microsoft Foundry | Aflați cum să integrați serverele Model Context Protocol cu agenții Microsoft Foundry, permițând o orchestrare puternică a instrumentelor și capabilități AI pentru întreprinderi, prin conexiuni standardizate la surse de date externe. |
| [5.14 Ingineria contextului](./mcp-contextengineering/README.md) | Ingineria contextului | Oportunitățile viitoare oferite de tehnicile de inginerie a contextului pentru serverele MCP, inclusiv optimizarea contextului, gestionarea dinamică a contextului și strategii pentru ingineria eficientă a prompturilor în cadrele MCP. |
| [5.15 Transport MCP personalizat](./mcp-transport/README.md) | Transport personalizat | Aflați cum să implementați mecanisme de transport personalizate pentru scenarii specializate de comunicare MCP. |
| [5.16 Analiză aprofundată a funcționalităților protocolului](./mcp-protocol-features/README.md) | Funcționalități ale protocolului | Stăpâniți funcționalitățile avansate ale protocolului, inclusiv notificările de progres, anularea solicitărilor, șabloanele de resurse și modelele de gestionare a erorilor. |
| [5.17 Raționament adversarial între mai mulți agenți](./mcp-adversarial-agents/README.md) | Agenți adversariali | Folosiți doi agenți cu poziții opuse, care partajează același set de instrumente MCP, pentru a detecta halucinațiile, a evidenția cazurile-limită și a obține rezultate mai bine calibrate prin dezbateri structurate. |
| [5.18 Agent găzduit cu Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Opțional – este necesar cloudul.** Construiți un agent găzduit în Python sau .NET care își obține instrumentele dintr-un Microsoft Foundry toolbox; solicitați aprobarea utilizatorului înainte de folosirea instrumentelor care o necesită, fixați versiunile toolbox-ului și utilizați căutarea instrumentelor. Necesită resurse Azure (cu plată). |
| [5.19 Extensii beta](./mcp-beta-extensions/README.md) | Extensii | **Opțional.** Comparați Skills, Server Cards și Events în funcție de etapa ciclului de viață și de dată, apoi rulați local o configurație de test Events în modul de interogare periodică. Niciuna dintre acestea nu este obligatorie pentru funcționalitatea de bază. |
| [5.20 Extensia Tasks: returnați o sarcină, nu o promisiune](./mcp-tasks/README.md) | Extensii | Negociați extensia Beta Tasks, returnați un identificator de sarcină persistent pentru un apel lung al unui instrument, apoi interogați periodic, furnizați date de intrare cu `tasks/update`, anulați și reluați după o repornire. Tasks rămâne neutilizată dacă nu este activată explicit. |
| [5.21 Politica gateway-ului: autorizați solicitarea pe care gateway-ul o transmite efectiv](./mcp-gateway-policy/README.md) | Gateway-uri | Verificați rutarea și `Mcp-Param-*` antetele în raport cu corpul, autorizați pe baza tokenului, solicitați niveluri suplimentare de acces, propagați contextul de urmărire W3C și reîncercați în siguranță operațiile de scriere pierdute. Python și TypeScript, cu o politică APIM opțională. |
| [5.22 Autentificare pentru întreprinderi: cine a emis acest token și pentru cine?](./mcp-enterprise-auth/README.md) | Autorizare pentru întreprinderi (opțional) | Comparați delegarea utilizatorului, acreditările clientului și schimbul Enterprise-Managed Authorization ID-JAG în funcție de emitent și publicul-țintă, folosind numai emitenți locali. Python, TypeScript. |
## Rulare și validare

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

Clientul afișează protocolul selectat, instrumentele, o resursă și un rezultat limitat al
observației. Comanda de testare raportează un rezumat de reușită/eșec. Dacă o
Dacă politica PowerShell împiedică activarea, utilizați `.\.venv\Scripts\python.exe`
în locul `python` în fiecare comandă. Dacă nu se poate instala o dependență,
verificați versiunea Python și eroarea pachetului înainte de a rula din nou.

Pe Windows cu Python 3.13.14, clientul stdio și notebookul offline au expirat
în timpul descoperirii fără `PYTHONUNBUFFERED=1`; setarea acesteia conform indicațiilor a permis
ambelor să ruleze. Cauza de bază este necunoscută, iar soluția temporară se poate comporta
diferit cu Python 3.13.17. Dacă procesul de descoperire tot expiră, folosiți
exercițiul cu coada în proces și raportați eșecul, în loc să îl considerați o
rulare reușită.

Indexul [de exemple](./samples/README.md) asociază fiecare lecție cu sursa executabilă.
Testele folosesc clienți MCP oficiali reali, cu limitele furnizorilor cloud/simulate.
Acest [notebook offline](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
nu necesită acreditări cloud. Pentru integrarea agenților, utilizați puntea Python
și exercițiul de protocol offline.

**NEVERIFICAT:** Live Azure/Foundry, furnizorii externi de identitate, SerpAPI,
iar implementarea brokerului nu au fost testate aici, deoarece resursele necesare
și acreditările nu erau disponibile. Caracteristicile de încărcare nu au fost măsurate;
măsurați-le în raport cu implementarea dvs.
Datele locale sintetice sunt etichetate explicit și
nu reprezintă niciodată o alternativă pentru producție. Exemplele HTTP locale de aritmetică nu sunt implementări securizate;
utilizați exemplul OAuth pentru un transport protejat și consultați cerințele actuale de
[autorizare](./mcp-security/README.md) .

## Referințe suplimentare

Pentru cele mai actualizate informații despre subiecte avansate MCP, consultați:

- [Documentația MCP](https://modelcontextprotocol.io/)
- [Specificația MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Depozitul GitHub](https://github.com/modelcontextprotocol)
- [Proiectul deschis mondial pentru securitatea aplicațiilor (OWASP) riscuri][owasp] -
  Riscuri de securitate și măsuri de atenuare
- [Atelierul de securitate Sherpa](https://azure-samples.github.io/sherpa/) -
  Instruire practică în securitate

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Idei principale

- Implementările MCP multimodale extind capabilitățile AI dincolo de procesarea textului
- Extindeți implementările la nivel de întreprindere prin scalare orizontală și verticală măsurată
- Măsurile cuprinzătoare de securitate protejează datele și asigură un control adecvat al accesului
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

În etapa 3, începeți cu [OAuth](./mcp-oauth2-demo/README.md). În etapa 5,
începeți cu [integrarea](./mcp-integration/README.md) sau folosiți tabelul lecțiilor
pentru a selecta un subiect avansat. După ce ați terminat subiectele alese, continuați la
[contribuțiile comunității](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->