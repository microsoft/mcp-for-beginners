# Laboratoare MCP despre baze de date și recuperare

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Această etapă opțională, avansată, urmează modulului 10 și aplică conceptele MCP anterioare
într-un scenariu de retail. Construiți un server de analiză retail cu acces doar pentru citire, folosind PostgreSQL,
securitate la nivel de rând (RLS), precum și recuperarea produselor cu Azure OpenAI în Microsoft
Foundry. Folosiți **CPython 3.13.17**, **mcp 2.3.0**, și, opțional,
**MCP Inspector 2.18.0**.
Dependențele [fixate](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) și
[soluția care poate fi rulată](./solution/README.md) fac parte din acest curriculum.
Generarea augmentată prin recuperare (RAG) folosește datele recuperate pentru a fundamenta răspunsul unui model
răspuns. O solicitare cu mai multe runde de comunicare (MRTR) permite unui server să ceară unui client
datele lipsă înainte de a finaliza o operațiune.

## Alegeți următorul laborator

Aceste 13 laboratoare folosesc o singură aplicație partajată; nu sunt servere separate. Planificați
45–90 de minute pentru fiecare laborator, fără a include configurarea, descărcările și furnizarea resurselor cloud.
Primele laboratoare explică proiectarea; cele ulterioare se bazează pe configurare și lucrul cu baza de date.
Exercițiile despre cloud și gazdă sunt opționale și necesită servicii suplimentare.
Acest exemplu didactic nu este o certificare pentru producție.

| Lecție | Subiect | Sursă sau exercițiu |
| --- | --- | --- |
| [00 Introducere](./00-Introduction/README.md) | Beneficiile MCP, cerințe pentru retail, arhitectură, modele enterprise, tehnologii | Argumentarea de afaceri și limitele de încredere |
| [01 Arhitectură](./01-Architecture/README.md) | Straturi, multi-tenancy, grupare de conexiuni, durata de viață a resurselor, erori și compromisuri | `server.py`, `retail.py`, `schema.sql` |
| [02 Securitate](./02-Security/README.md) | RLS, identitate Azure, autorizare, audit, testare și răspuns la amenințări | Verificări ale principalului, context limitat la tranzacție, proiectarea actuală a autorizării HTTP |
| [03 Configurare](./03-Setup/README.md) | Instrumente, furnizarea resurselor Azure, containere, conectivitate, depanare, flux de lucru | Mai întâi, configurare offline; servicii opționale controlate de operator |
| [04 Bază de date](./04-Database/README.md) | Schemă de retail, pgvector, RLS, date sintetice, performanță, backup și recuperare | `schema.sql`, `seed.sql`, verificarea bazei de date reale |
| [05 Server](./05-MCP-Server/README.md) | Server SDK, grupare de conexiuni, introspecție, executarea interogărilor, context, verificarea stării, testare locală | Oficial `MCPServer`, descoperire, compoziție stdio |
| [06 Instrumente](./06-Tools/README.md) | Validare, interogări sigure, introspecție, analiză, erori, optimizare | Cinci instrumente direcționate și selectarea magazinului prin MRTR |
| [07 Căutare](./07-Semantic-Search/README.md) | Încorporări, pgvector, semantică/căutare hibridă, optimizare, recomandări | Adaptor de furnizor, ingestie, clasare și instrumente de recomandare |
| [08 Testare](./08-Testing/README.md) | Teste unitare/de integrare, depanare, încărcare realistă, monitorizare, CI | Teste offline SDK/de protocol, plus test RLS live cu activare opțională |
| [09 VS Code](./09-VS-Code/README.md) | Setări ale gazdei, chat, depanare, prompturi, spațiu de lucru și mai multe servere | Configurația stdio actuală și argumente explicite ale solicitării |
| [10 Implementare](./10-Deployment/README.md) | Container în mai multe etape, Container Apps, rețelistică, PostgreSQL HA, CI/CD, scalare, monitorizare | Container stdio și exercițiu opțional de implementare la distanță, cu acces condiționat; opțional [laborator cu două replici](./10-Deployment/two-replicas/README.md) |
| [11 Monitorizare](./11-Monitoring/README.md) | Application Insights, jurnale, valori, alerte, tablouri de bord, proceduri operaționale | Telemetrie locală și exerciții opționale de observabilitate în cloud |
| [12 Bune practici](./12-Best-Practices/README.md) | Performanță, consolidare a securității, scalare, operațiuni, costuri, comunitate | Proiect final măsurabil și criterii de acceptare pentru producție |

## Începeți aici

**Parcursul anterior:** [modulul 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Dacă aveți deja experiență echivalentă în rularea unui server și a unui client MCP,
continuați cu această etapă opțională. Sunt utile cunoștințe de Python, terminal, SQL de bază
și variabile de mediu.
Citiți [introducerea](./00-Introduction/README.md), apoi parcurgeți laboratoarele
în ordine. Începeți cu [testele offline](./solution/README.md#run-without-external-services)
înainte de a furniza resurse. Sunt necesare Python și descărcarea dependențelor;
Azure, PostgreSQL, Docker și VS Code nu sunt necesare pentru testele offline.

Aplicația expune operațiuni de citire denumite și parametrizate, nu SQL nerestricționat scris de model.
Lecția despre interogări sigure tratează totuși introspecția și analiza
fără a sugera că filtrarea după cuvinte-cheie SQL constituie o limită de securitate.
Selectarea magazinului este explicită pentru fiecare apel; dacă lipsește, se folosește o solicitare cu
mai multe runde de comunicare (MRTR), nu starea conexiunii.

## Alegeți verificările potrivite

Testele offline verifică **SDK-ul oficial propriu-zis**, descoperirea, stdio JSON-RPC,
obligatorie `resultType`, respingerea versiunilor, toate cele cinci instrumente, MRTR, validarea argumentelor, jurnalizarea operațională stderr și limitele furnizorului de bază de date
injectat./Acestea nu
dovedesc **că** RLS PostgreSQL, calitatea clasării pgvector, identitatea Azure,
disponibilitatea implementării Foundry, interoperabilitatea cu VS Code, compilările containerelor
sau infrastructura Azure.

Testul bazei de date live rulează numai când `TEST_DATABASE_URL` identifică o bază de date de laborator deja
furnizată, populată cu date și dispensabilă. Fără această setare, pytest omite testul live; folosiți
o bază de date reală pentru a verifica RLS. Comanda de testare implicită nu
implementează resurse cloud, nu pornește Docker și nu generează costuri cloud.

## Referințe oficiale

- [Jurnalul reviziilor](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Bune practici de securitate](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Comunitatea MCP](https://modelcontextprotocol.io/community/communication)

După proiectul final, continuați cu [modulul 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->