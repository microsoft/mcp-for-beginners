# Laboratoare MCP pentru baze de date și regăsire

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Această cale opțională, avansată, urmează modulului 10 și aplică conceptele MCP anterioare
într-un scenariu de retail. Construiește un server de analiză retail cu acces doar pentru citire, folosind PostgreSQL,
securitate la nivel de rând (RLS), și regăsirea produselor folosind Azure OpenAI în Microsoft
Foundry. Folosește **CPython 3.13.17**, **mcp 2.3.0**, și, opțional,
**MCP Inspector 2.18.0**.
Dependențele [fixate la versiuni](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) și
[soluția executabilă](./solution/README.md) fac parte din acest curriculum.
Generarea augmentată prin regăsire (RAG) folosește datele regăsite pentru a fundamenta răspunsul unui model.
O cerere cu mai multe runde de comunicare (MRTR) permite unui server să solicite clientului
date de intrare lipsă înainte de finalizarea unei operațiuni.

## Alege următorul laborator

Aceste 13 laboratoare folosesc o singură aplicație comună; nu sunt servere separate. Alocă
45–90 de minute pentru fiecare laborator, fără a include configurarea, descărcările și furnizarea resurselor cloud.
Laboratoarele inițiale explică proiectarea; cele ulterioare se bazează pe configurare și pe lucrul cu baza de date.
Exercițiile cloud și cele pentru gazdă sunt opționale și necesită servicii suplimentare.
Acest exemplu didactic nu reprezintă o certificare pentru producție.

| Lecție | Subiect principal | Sursă sau exercițiu |
| --- | --- | --- |
| [00 Introducere](./00-Introduction/README.md) | Avantajele MCP, cerințe pentru retail, arhitectură, modele pentru întreprinderi, tehnologii | Caz de afaceri și limite de încredere |
| [01 Arhitectură](./01-Architecture/README.md) | Straturi, multi-tenancy, grupuri de conexiuni, durata de viață a resurselor, erori și compromisuri | `server.py`, `retail.py`, `schema.sql` |
| [02 Securitate](./02-Security/README.md) | RLS, identitate Azure, autorizare, audit, testare și răspuns la amenințări | Verificări ale identității principale, context local tranzacției, proiectarea actuală a autorizării HTTP |
| [03 Configurare](./03-Setup/README.md) | Instrumente, furnizarea resurselor Azure, containere, conectivitate, depanare, flux de lucru | Mai întâi configurarea offline; servicii opționale controlate de operator |
| [04 Bază de date](./04-Database/README.md) | Schemă retail, pgvector, RLS, date sintetice, performanță, backup și recuperare | `schema.sql`, `seed.sql`, verificarea unei baze de date reale |
| [05 Server](./05-MCP-Server/README.md) | Server SDK, grupuri de conexiuni, introspecție, execuție de interogări, context, stare de sănătate, testare locală | Oficiale `MCPServer`, descoperire, compunere stdio |
| [06 Instrumente](./06-Tools/README.md) | Validare, interogări sigure, introspecție, analiză, erori, optimizare | Cinci instrumente rutate și selectarea magazinului prin MRTR |
| [07 Căutare](./07-Semantic-Search/README.md) | Încorporări, pgvector, semantică/căutare hibridă, optimizare, recomandări | Adaptor pentru furnizor, ingestie, clasare și instrumente de recomandare |
| [08 Testare](./08-Testing/README.md) | unitare/teste de integrare, depanare, încărcare realistă, monitorizare, CI | offline ale SDK-ului/teste de protocol, plus test RLS live cu activare opțională |
| [09 VS Code](./09-VS-Code/README.md) | Setări pentru gazdă, chat, depanare, prompturi, spațiu de lucru și mai multe servere | Configurație stdio actuală și argumente explicite pentru cereri |
| [10 Implementare](./10-Deployment/README.md) | Container cu mai multe etape, Container Apps, rețelistică, PostgreSQL HA, CI/CD, scalare, monitorizare | Container stdio și exercițiu opțional de implementare la distanță, cu acces condiționat [laborator cu două replici](./10-Deployment/two-replicas/README.md) |
| [11 Monitorizare](./11-Monitoring/README.md) | Application Insights, jurnale, valori, alerte, tablouri de bord, proceduri operaționale | Telemetrie locală și exerciții opționale de observabilitate în cloud |
| [12 Bune practici](./12-Best-Practices/README.md) | Performanță, consolidarea securității, scalare, operațiuni, costuri, comunitate | Proiect final măsurabil și criterii de acceptare pentru producție |

## Începe aici

**Parcursul anterior:** [modulul 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Dacă ai deja experiență echivalentă în rularea unui server și a unui client MCP,
continuă cu această etapă opțională. Sunt utile cunoștințe de Python, utilizarea unui terminal, noțiuni de bază
despre SQL și variabile de mediu.
Citește [introducerea](./00-Introduction/README.md), apoi parcurge laboratoarele
în ordine. Începe cu [testele offline](./solution/README.md#run-without-external-services)
înainte de a furniza orice resurse. Sunt necesare Python și descărcarea dependențelor;
Azure, PostgreSQL, Docker și VS Code nu sunt necesare pentru testele offline.

Aplicația expune operațiuni de citire denumite și parametrizate, nu interogări SQL arbitrare redactate de model.
Lecția despre interogări sigure tratează totuși introspecția și
analiza fără a sugera că filtrarea după cuvinte-cheie SQL constituie o limită de securitate.
Selectarea magazinului este explicită la fiecare apel; o selecție lipsă folosește o
cerere cu mai multe runde de comunicare (MRTR), nu starea conexiunii.

## Alege verificările potrivite

Testele offline exercită **SDK-ul oficial propriu-zis**, descoperirea, stdio JSON-RPC,
obligatorii `resultType`, respingerea versiunilor, toate cele cinci instrumente, MRTR, validarea
argumentelor, jurnalizarea operatorului pe stderr și limitele injectate ale/furnizorului bazei de date.
Ele **nu** dovedesc RLS în PostgreSQL, calitatea clasării pgvector, identitatea Azure,
disponibilitatea implementării Foundry, interoperabilitatea cu VS Code, compilarea containerelor
sau infrastructura Azure.

Testul bazei de date live rulează numai dacă `TEST_DATABASE_URL` identifică o bază de date de laborator deja
furnizată, populată cu date și de unică folosință. Fără această setare, pytest omite
testul live; folosește o bază de date reală pentru a verifica RLS. Comanda implicită de testare
nu implementează resurse cloud, nu pornește Docker și nu generează costuri cloud.

## Referințe oficiale

- [Jurnalul modificărilor reviziei](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Bune practici de securitate](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Comunitatea MCP](https://modelcontextprotocol.io/community/communication)

După proiectul final, continuă cu [modulul 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->