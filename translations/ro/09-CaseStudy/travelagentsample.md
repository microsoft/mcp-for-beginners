# Studiu de caz: agenți de călătorie Azure AI

## Prezentare generală

[Agenți de călătorie Azure AI](https://github.com/Azure-Samples/azure-ai-travel-agents)
este o aplicație de referință multi-agent. Orchestratorul său interpretează o solicitare de călătorie
și apelează instrumente specializate prin intermediul clienților MCP. MCP standardizează aceste
interacțiuni cu instrumentele; acesta nu orchestrează în sine agenți și nu stochează conversații.

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Timp:** 20–40 de minute, fără a include configurarea, descărcările,
și furnizarea resurselor în cloud. Finalizați [cazul de documentare](./docs-mcp/README.md)
mai întâi. Această investigație necesită un browser și sursa asociată; rularea
aplicației este opțională.

Un *orchestrator* este cod de aplicație care coordonează pași. Un client MCP
conectează aplicația respectivă la un server, care expune operațiuni numite instrumente.

Această descriere urmează versiunea din amonte
[README-ul la revizia c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
revizuit la 3 decembrie 2026. Compatibilitatea aplicației externe cu
MCP 2026-07-28 nu a fost verificată aici. O descriere a arhitecturii nu este o dovadă a
suportului pentru protocol sau a pregătirii pentru producție.

## Obiective de învățare

- Distingeți orchestrarea aplicației de accesul la instrumentele MCP.
- Urmăriți o solicitare a utilizatorului prin servicii specializate și înapoi la interfața de utilizare.
- Comparați cadrele de orchestrare, păstrând consecventă delimitarea accesului la instrumente.
- Identificați unde se încadrează implementarea, identitatea, inferența modelului și observabilitatea.

## Arhitectură
![Interfața aplicației de călătorii, orchestratoare și servere de instrumente MCP găzduite independent](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

Aplicația din amonte documentează trei opțiuni independente de orchestrare:
**LangChain.js**, **LlamaIndex.TS**, și **Microsoft Agent Framework**. Fiecare
orchestrator coordonează agenți și clienți MCP. Serverele MCP sunt implementate
independent în Python, Node.js, Java și .NET.

Responsabilitățile documentate ale agentului sunt:

| Componentă | Responsabilitate |
|---|---|
| Înțelegerea solicitării clientului | Extrage preferințele de călătorie din solicitarea utilizatorului. |
| Recomandarea destinației | Sugerează destinații pe baza acestor preferințe. |
| Planificarea itinerariului | Alcătuiește un itinerariu și un plan de călătorie. |
| Echo Ping | Oferă un exemplu de server MCP simplu pentru verificări de conectivitate. |

Containerele permit implementarea în Azure Container Apps. README-ul proiectului sursă
descrie, de asemenea, instrumentarea OpenTelemetry și tabloul de bord Aspire. În ceea ce privește
orchestratorul, furnizorul de modele și serverele MCP, acestea sunt aspecte distincte: modificarea unui
endpoint de model nu trebuie să schimbe schema de intrare a unui instrument.

Nu presupuneți că fiecare implementare include Azure AI Search, că un server MCP
gestionează conversația sau că sunt activate controalele de identitate doar
pentru că aplicația rulează în Azure. Verificați varianta upstream selectată
și configurația implementării pentru aceste proprietăți.

## Urmărește o solicitare de călătorie

Luați în considerare solicitarea: „Planificați o vizită de trei zile la Paris, cu muzee și transport
public.”

1. Interfața de utilizator trimite cererea către orchestratorul aplicației selectate.
2. Componenta de înțelegere a interogării extrage destinația, durata și
   preferințele. Gazda păstrează orice stare a conversației de care are nevoie.
3. Orchestratorul folosește clienți MCP pentru a invoca instrumentele corespunzătoare pentru destinație și
   itinerariu. Fiecare server validează independent argumentele instrumentelor sale.
4. Orchestratorul combină rezultatele instrumentelor cu rezultatul modelului și returnează un plan
   interfeței de utilizator.
5. Observabilitatea înregistrează apelurile individuale, astfel încât erorile să poată fi
   deosebite de o recomandare incompletă sau nesusținută.

Aceasta este o urmărire conceptuală a componentelor documentate, nu o înregistrare a
execuției. Recomandările de călătorie nu sunt rezervări confirmate. Orice extensie
care efectuează rezervări sau plăți necesită aprobare explicită și autorizare pe server;
adnotările instrumentelor sunt indicii, nu mecanisme de aplicare a permisiunilor.

## Investigație practică

Folosiți instrucțiunile din amonte de
[configurare și arhitectură](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
pentru revizia aleasă, în loc să copiați un script de implementare vechi.

1. În fișierul README la care trimite linkul, găsește diagrama arhitecturii și alege un
   orchestrator. Identifică pe diagramă interfața UI, orchestratorul și serverele de instrumente.
2. Notează traseul cererii din Paris, de la utilizator la serviciul de itinerarii
   și înapoi. Compară-l cu [traseul conceptual de mai sus](#follow-a-travel-request).
3. Opțional: examinează implementarea aleasă pentru a urmări schema și
   implementarea unui instrument. Notează intrările, ieșirile, sursele de date și erorile acestuia.
4. Dacă îl rulezi în propriul mediu, verifică revizia efectivă a protocolului.
   Pentru MCP 2026-07-28, trimite o cerere cu `2026-07-28` versiunea în
   `_meta` (de exemplu `server/discover`, apoi verifică `supportedVersions`),
   apoi enumeră și apelează un instrument cu acces doar pentru citire. O `initialize` negociere reușită confirmă
   doar interoperabilitatea cu versiunile vechi, nu compatibilitatea cu protocolul actual.
5. Compară aceeași limită a instrumentului într-o altă variantă de orchestrare. Separă
   starea specifică frameworkului de mesajele protocolului și de logica de business.

Previzualizarea locală upstream utilizează Docker Model Runner și un model de mari dimensiuni; aceasta este
nu face parte din suita de teste Python offline a acestui modul. Implementarea în Azure poate crea
resurse care generează costuri. Verificați condițiile preliminare, estimările de cost, setările de identitate,
și instrucțiunile de curățare înainte de a o rula.

Dacă o cale sursă s-a schimbat, folosiți fișierul README fixat mai sus, în loc să presupuneți
că ramura cea mai recentă este identică. Dacă un model local sau un container nu pornește,
verificați cerințele preliminare din proiectul sursă și jurnalele; exercițiul cu diagrama nu
necesită o implementare.

## Verifică-ți înțelegerea

Ce componentă coordonează agenții? Orchestratorul se ocupă de asta; MCP transportă
cereri client-server pentru instrumente. O recomandare nu este o rezervare confirmată.
Pentru un instrument de rezervare, solicitați aprobarea explicită și impuneți autorizarea pe
server, nu doar în prompt.

## Modele transferabile

Păstrați orchestrarea în aplicație, expuneți interfețe restrânse pentru instrumente și
validați datele la limita serverului. Utilizați identitatea și autorizarea per solicitare
pentru instrumentele HTTP protejate, în loc să vă bazați pe o conexiune anterioară sau pe un
identificator de sesiune. Preferați
[fluxul actual de autorizare MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
pentru serverele la distanță protejate; preluați acreditările stdio din mediul de execuție.

Acestea sunt recomandări de proiectare pentru implementarea dumneavoastră, nu afirmații că
fiecare variantă din amonte le implementează deja.

## Referințe
- [Sursa Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Versionarea MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Client local modern pentru documentația MCP](./docs-mcp/solution/python/README.md)

## Ce urmează

- Anterior: [Regăsirea documentației](./docs-mcp/README.md)
- Următorul studiu de caz opțional: [Actualizarea elementelor Azure DevOps din YouTube](./UpdateADOItemsFromYT.md)
- Înapoi la: [Prezentare generală a studiilor de caz](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->