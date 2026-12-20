# Studiu de caz: Agenți de călătorie Azure AI

## Prezentare generală

[Agenți de călătorie Azure AI](https://github.com/Azure-Samples/azure-ai-travel-agents)
este o aplicație de referință cu mai mulți agenți. Orchestratorul interpretează o solicitare de călătorie
și apelează instrumente specializate prin intermediul clienților MCP. MCP standardizează aceste
interacțiuni cu instrumentele; nu orchestrează el însuși agenți și nu stochează conversații.

Această lecție vizează [Specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Durată:** 20–40 de minute, fără a include configurarea, descărcările,
și provisionarea în cloud. Completați [cazul din documentație](./docs-mcp/README.md)
mai întâi. Această investigație necesită un browser și sursa asociată; rularea
aplicației este opțională.

Un *orchestrator* este cod de aplicație care coordonează pașii. Un client MCP
conectează aplicația respectivă la un server, care expune operațiuni numite instrumente.

Această descriere urmează README-ul upstream
[la revizia c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
revizuit la 3 decembrie 2026. Compatibilitatea aplicației externe cu
MCP 2026-07-28 nu a fost verificată aici. O descriere a arhitecturii nu este o dovadă a
suportului pentru protocol sau a pregătirii pentru producție.

## Obiective de învățare

- Distingeți orchestrarea aplicației de accesul la instrumentele MCP.
- Urmăriți o solicitare a utilizatorului prin servicii specializate și înapoi la interfața utilizatorului.
- Comparați cadrele de orchestrare, păstrând consecventă delimitarea accesului la instrumente.
- Identificați unde se încadrează implementarea, identitatea, inferența modelului și observabilitatea.

## Arhitectură

![Interfața aplicației de călătorii, orchestratoare și servere MCP de instrumente găzduite independent](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

Aplicația din amonte documentează trei opțiuni de orchestrare de sine stătătoare:
**LangChain.js**, **LlamaIndex.TS**, și **Microsoft Agent Framework**. Fiecare
orchestrator coordonează agenți și clienți MCP. Serverele MCP sunt implementate
independent în Python, Node.js, Java și .NET.

Responsabilitățile documentate ale agentului sunt:

| Componentă | Responsabilitate |
|---|---|
| Înțelegerea solicitării clientului | Extrage preferințele de călătorie din cererea utilizatorului. |
| Recomandarea destinațiilor | Sugerează destinații pe baza acestor preferințe. |
| Planificarea itinerariului | Alcătuiește un itinerar și un plan de călătorie. |
| Echo Ping | Oferă un exemplu simplu de server MCP pentru verificări de conectivitate. |

Containerele acceptă implementarea în Azure Container Apps. README-ul din amonte
descrie, de asemenea, instrumentarea OpenTelemetry și Aspire Dashboard. Orchestratorul,
furnizorul modelului și serverele MCP sunt aspecte separate: schimbarea unui
endpoint al modelului nu trebuie să modifice schema de intrare a unui instrument.

Nu presupuneți că fiecare implementare include Azure AI Search, că un
server MCP gestionează conversația sau că mecanismele de control al identității sunt activate doar
pentru că aplicația rulează în Azure. Inspectați varianta upstream selectată
și configurația implementării pentru aceste proprietăți.

## Urmați o solicitare de călătorie

Luați în considerare solicitarea: „Planificați o vizită de trei zile la Paris, cu muzee și transport public
transport.”

1. Interfața de utilizator trimite solicitarea orchestratorului aplicației selectate.
2. Componenta de înțelegere a interogării extrage destinația, durata și
   preferințele. Gazda păstrează orice stare a conversației de care are nevoie.
3. Orchestratorul utilizează clienți MCP pentru a apela instrumentele corespunzătoare pentru destinație și
   instrumentele pentru itinerar. Fiecare server își validează independent argumentele instrumentelor.
4. Orchestratorul combină rezultatele instrumentelor cu rezultatul modelului și returnează un plan
   către interfața de utilizator.
5. Observabilitatea înregistrează apelurile individuale, astfel încât erorile să poată fi
   deosebite de o recomandare incompletă sau neacceptată.

Aceasta este o trasare conceptuală a componentelor documentate, nu o
execuție capturată. Recomandările de călătorie nu sunt rezervări confirmate. Orice extensie
care efectuează rezervări sau plăți necesită aprobare explicită și autorizare pe partea serverului;
adnotările instrumentelor sunt indicii, nu mecanisme de aplicare a permisiunilor.

## Investigație practică

Urmați instrucțiunile upstream
[de configurare și arhitectură](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
pentru revizia aleasă, în loc să copiați un script vechi de implementare.

1. În README-ul asociat, găsește diagrama de arhitectură și selectează un
   orchestrator. Identifică interfața de utilizator, orchestratorul și serverele de instrumente din diagramă.
2. Notează traseul cererii din Paris de la utilizator la serviciul de itinerarii
   și înapoi. Compară-l cu [urma conceptuală de mai sus](#follow-a-travel-request).
3. Opțional: inspectează implementarea aleasă pentru a urmări schema și
   implementarea unui instrument. Notează intrările, ieșirile, sursele de date și erorile acestuia.
4. Dacă îl rulezi în propriul mediu, inspectează revizia efectivă a protocolului.
   Pentru MCP 2026-07-28, trimite o solicitare cu `2026-07-28` ca versiune în
   `_meta` (de exemplu `server/discover`, apoi verifică `supportedVersions`),
   apoi enumeră și apelează un instrument doar pentru citire. Un `initialize` handshake reușit dovedește
   doar interoperabilitatea cu versiunile vechi, nu compatibilitatea cu protocolul actual.
5. Compară aceeași limită a instrumentului într-o altă variantă de orchestrare. Separă
   starea specifică cadrului de lucru de mesajele protocolului și de logica de business.

Previzualizarea locală din upstream folosește Docker Model Runner și un model de mari dimensiuni; aceasta este
în afara suitei de teste Python offline a acestui modul. Implementarea în Azure poate crea
resurse facturabile. Consultați condițiile prealabile, estimările costurilor, setările de identitate,
și instrucțiunile de curățare înainte de a o rula.

Dacă o cale sursă s-a schimbat, folosiți README-ul fixat mai sus, în loc să presupuneți
că ramura cea mai recentă este identică. Dacă un model local sau un container nu pornește,
verificați cerințele preliminare și jurnalele din proiectul upstream; exercițiul cu diagrama nu
necesită o punere în funcțiune.

## Verifică-ți înțelegerea

Ce componentă coordonează agenții? Orchestratorul; MCP transportă
solicitările de instrumente client-server. O recomandare nu este o rezervare confirmată.
Pentru un instrument de rezervare, solicitați aprobarea explicită și aplicați autorizarea pe
server, nu doar în prompt.

## Modele transferabile

Păstrați orchestrarea în aplicație, expuneți interfețe restrânse pentru instrumente și
validați datele la limita serverului. Folosiți identitatea și autorizarea pentru fiecare solicitare
pentru instrumentele HTTP protejate, în loc să vă bazați pe o conexiune anterioară sau pe un
identificator de sesiune. Preferați
[fluxul actual de autorizare MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
pentru serverele la distanță protejate; preluați acreditările stdio din mediu.

Acestea sunt recomandări de proiectare pentru implementarea dvs., nu afirmații că
fiecare variantă din amonte le implementează deja.

## Referințe

- [Codul sursă pentru agenții de călătorie Azure AI](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Versiunea MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Client local modern pentru documentația MCP](./docs-mcp/solution/python/README.md)

## Ce urmează

- Anterior: [Recuperarea documentației](./docs-mcp/README.md)
- Următorul caz opțional: [Actualizarea elementelor Azure DevOps din YouTube](./UpdateADOItemsFromYT.md)
- Înapoi la: [Prezentarea generală a studiilor de caz](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->