# MCP în acțiune: studii de caz din lumea reală

[![MCP în acțiune: studii de caz din lumea reală](../../../translated_images/ro/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_

Model Context Protocol (MCP) transformă modul în care aplicațiile AI interacționează cu datele, instrumentele și serviciile. Această secțiune prezintă studii de caz din lumea reală, care demonstrează aplicații practice ale MCP în diverse scenarii de întreprindere.

## Prezentare generală

Această secțiune prezintă exemple concrete de implementări MCP și evidențiază modul în care organizațiile folosesc acest protocol pentru a rezolva provocări complexe de afaceri. Analizând aceste studii de caz, veți înțelege versatilitatea, scalabilitatea și avantajele practice ale MCP în scenarii reale.

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Serverele externe pot accepta o altă revizie; verificați compatibilitatea acestora
înainte de conectare. Exemplul din documentația locală acceptă revizia vizată.

## Parcursul dvs. printre cazuri

După [modulul 8](../08-BestPractices/README.md), începeți cu
[cazul documentației](./docs-mcp/README.md): exercițiul offline necesită Python,
dar nu și un cont cloud. Apoi alegeți un caz care vă interesează. Celelalte cazuri
sunt în principal analize de proiectare; fluxurile de lucru opționale în timp real necesită
servicii externe și pot implica costuri.

| Caz | Ce veți exersa | Nivel și durată |
|---|---|---|
| [Regăsirea documentației](./docs-mcp/README.md) | Rulați un client local și comparați rezultatele offline cu documentația online. | Intermediar, 45–90 de minute |
| [Agenți de turism](./travelagentsample.md) | Urmăriți o solicitare printr-o aplicație și instrumentele MCP. | Intermediar, 20–40 de minute |
| [Azure DevOps și YouTube](./UpdateADOItemsFromYT.md) | Proiectați o actualizare aprobată și verificată în raport cu revizia. | Intermediar, 20–40 de minute |
| [API Management](./apimsample.md) | Expuneți o operațiune REST ca instrument și luați în considerare controalele de acces. | Intermediar, 20–40 de minute |
| [Publicare pe rețelele sociale](./publora-social-publishing.md) | Proiectați măsuri de protecție pentru un instrument care modifică date externe. | Intermediar, 20–40 de minute |
| [Directorul GitHub MCP](#7-github-mcp-registry--accelerating-agentic-integration) | Evaluați o integrare înainte de a avea încredere în ea. | Intermediar, 20–40 de minute |

Estimările nu includ instalarea, descărcările, configurarea contului și
provisionarea în cloud. Indexul servește la navigare, nu este o lecție suplimentară cu durată estimată.
Înainte de a începe, parcurgeți exercițiile de bază pentru server și client din
[modulul 3](../03-GettingStarted/README.md) și consultați
[securitatea](../02-Security/README.md). O *gazdă* MCP este aplicația care
folosește un client MCP pentru a comunica cu un server; un *instrument* este o operațiune pe care un
server o expune. Consultați [conceptele de bază](../01-CoreConcepts/README.md) pentru o recapitulare.

## Obiective-cheie de învățare

Analizând aceste studii de caz, veți putea:

- Înțelege cum poate fi aplicat MCP pentru a rezolva probleme specifice de afaceri
- Afla despre diferite modele de integrare și abordări arhitecturale
- Recunoaște cele mai bune practici pentru implementarea MCP în medii de întreprindere
- Înțelege provocările și soluțiile întâlnite în implementări din lumea reală
- Identifica oportunități de a aplica modele similare în propriile proiecte

## Studii de caz prezentate

### 1. [Agenți de turism Azure AI – implementare de referință](./travelagentsample.md)

Urmăriți o solicitare de călătorie printr-un orchestrator de aplicații și instrumente MCP
găzduite separat. Orchestratorul coordonează agenții; MCP asigură
limita client-server pentru instrumente.

### 2. [Actualizarea elementelor Azure DevOps pe baza datelor YouTube](./UpdateADOItemsFromYT.md)

Planificați o actualizare aprobată a unui element de lucru Azure DevOps folosind numărul de vizualizări YouTube.
Înainte de orice scriere, verificați sursa, numărul, marcajul temporal și revizia elementului.

### 3. [Regăsirea documentației în timp real cu MCP](./docs-mcp/README.md)

Rulați un client Python împotriva unui server local de documentație selectată. Opțional,
comparați rezultatul cu o căutare în timp real în Microsoft Learn, folosind compatibilitatea
explicită cu versiunile anterioare.

### 4. [Generator interactiv de planuri de studiu cu MCP](./docs-mcp/README.md)

În același caz al documentației, introduceți un subiect și o durată pentru a crea secțiuni săptămânale
din rezultatele căutării. Rezultatul nu este un răspuns generat de un LLM și nici o
programă de certificare verificată.

### 5. [Documentație în editor cu un server MCP în VS Code](./docs-mcp/README.md)

Același caz al documentației include un ghid opțional pentru VS Code. Configurați
serverul la distanță, solicitați o căutare doar în citire și verificați sursele.

### 6. [Crearea unui server APIM MCP](./apimsample.md)

Alegeți o operațiune API pe care să o expuneți ca instrument și luați în considerare controalele de acces.
Un ghid opțional folosește Azure API Management (APIM), ceea ce poate implica costuri.

### 7. [Registrul GitHub MCP — accelerarea integrării agentice](https://github.com/mcp)

Directorul GitHub MCP vă ajută să găsiți integrări de servere.

#### Prezentare generală
Serverele conectează aplicațiile la instrumente și date externe. Un director vă poate ajuta
să găsiți opțiuni; acesta nu le atestă siguranța sau compatibilitatea.

#### Enunțarea problemei
Serverele diferă prin editor, permisiuni, calitate și versiunea de protocol acceptată.
O integrare necunoscută trebuie verificată înainte de conectare.

#### Arhitectura soluției
Examinați listarea, sursa editorului și instrucțiunile de configurare. Verificați
permisiunile solicitate și compatibilitatea cu clientul înainte de conectare.

#### Avantaje potențiale
Listările pot facilita găsirea detaliilor de configurare. Ele sunt puncte de
plecare pentru evaluare, nu recomandări.

#### Valoare strategică
Notați versiunea și permisiunile pe care le-ați verificat, astfel încât o altă persoană să poată
repeta evaluarea.

#### Încercați: evaluați o listare

Deschideți [directorul GitHub MCP](https://github.com/mcp), alegeți o listare
și notați editorul, depozitul sursă, permisiunile solicitate și
versiunea de protocol documentată. Nu o instalați pentru acest exercițiu. Dacă vreuna dintre
aceste informații lipsește, marcați-o ca necunoscută și consultați documentația
editorului înainte de conectare. O listare într-un director ajută la descoperire, dar nu
dovedește că un server este sigur sau acceptă o anumită revizie a protocolului.

### 8. [Publicarea pe rețelele sociale prin intermediul unui agent](./publora-social-publishing.md)

Acest studiu de caz explorează un **server MCP la distanță cu capacități de scriere** — unul ale cărui instrumente
pot efectua acțiuni externe — folosind publicarea pe rețelele sociale ca exemplu practic. Acesta
analizează o ciornă, aprobarea umană și programarea, fără a necesita o publicare reală.

Luați în considerare autorizarea, aprobarea umană, reîncercările sigure și testarea izolată.
Adnotările instrumentelor sunt indicii, nu mecanisme de aplicare a permisiunilor.

## Concluzie

Aceste cazuri prezintă diferite utilizări ale MCP: citirea documentației, conectarea
API-urilor existente și coordonarea activităților care pot modifica date externe. Folosiți modelele
ca puncte de plecare, nu ca certificări privind pregătirea pentru producție.
Verificați revizia de protocol, SDK-ul, comportamentul furnizorului și autorizarea selectate
în mediul în care intenționați să rulați fiecare integrare.

## Resurse suplimentare

- [Depozitul GitHub Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Instrumentul Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Instrumentul Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Serverul Microsoft Docs MCP](https://github.com/MicrosoftDocs/mcp)
- [Registrul GitHub MCP — accelerarea integrării agentice](https://github.com/mcp)
- [Exemple din comunitatea MCP](https://github.com/microsoft/mcp)

## Verificați-vă înțelegerea

Alegeți un caz și explicați ce aplicație coordonează activitatea, care
operațiune este un instrument MCP și de ce permisiune are nevoie instrumentul. De exemplu, în
cazul documentației, clientul Python apelează un instrument de căutare doar în citire;
serverul nu coordonează un plan de studiu.

## Ce urmează

- Anterior: [Modulul 8: Cele mai bune practici](../08-BestPractices/README.md)
- Începeți: [Regăsirea documentației](./docs-mcp/README.md)
- După cazuri: [Modulul 5: Subiecte avansate](../05-AdvancedTopics/README.md)
- Laborator opțional ulterior: [Modulul 10: Fluxuri de lucru AI](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->