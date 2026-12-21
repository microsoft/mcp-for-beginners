# Laboratorul 4: Automatizați un flux de lucru GitHub și VS Code

Creați instrumente MCP care clonează un depozit GitHub autorizat explicit și deschid
folderul rezultat în VS Code cu MCP SDK **2.3.0**.
Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Nivel:** Intermediar. **Durată:** 45–90 de minute, fără a include configurarea, descărcările,
și alocarea resurselor cloud.

## Obiective de învățare

- Separați intenția modelului de autorizarea operatorului.
- Limitați accesul la sistemul de fișiere și la procese înainte de a adăuga instrumente unui agent.
- Returnați rezultate tipizate și erori explicite de execuție.
- Testați instrumentele cu efecte secundare prin rute MCP reale, folosind fixture-uri izolate.
- Deosebiți codul didactic local de un serviciu de producție autentificat.

## Cerințe preliminare

Parcurgeți [Laboratoarele 1–3](../README.md#learning-path). Instalați CPython **3.13.17**
și Git. Pentru lansarea editorului este necesar și VS Code sau VS Code
Insiders, precum și aprobarea explicită a operatorului. Depanarea folosește opțional debugpy
**1.8.22** și [Inspector **2.18.0**](../inspector/README.md).
Pentru teste nu este necesar un abonament la un model.

## Proiectarea instrumentelor

Citiți [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Acesta oferă
`git_clone_repo` și `open_in_vscode`; instrumentul meteo copiat a fost eliminat.
Instrumentele returnează modele Pydantic, astfel încât clienții să primească rezultate care pot fi citite automat.

Operatorul (persoana care rulează serverul) configurează un director existent dedicat
`MCP_WORKSPACE`. O listă de permisiuni este un set explicit de valori permise.
Fiecare director solicitat trebuie să se afle strict în interiorul acestuia după rezolvarea căii. Clonarea necesită, în plus,
un URL HTTPS GitHub exact în `MCP_ALLOWED_REPOSITORIES`.
Țintele existente sunt respinse. Procesul Git nu recurge la submodule
și are un timeout limitat. Nu se folosește un shell.

Deschiderea unui proiect este un efect secundar separat. Este necesar `MCP_ALLOW_EDITOR=1`
și un executabil nativ de încredere în `MCP_VSCODE_EXE` sau
`MCP_VSCODE_INSIDERS_EXE`. Instrumentele nu transformă o cale furnizată de model într-o
comandă shell și nu se bazează pe asocierile de fișiere din Windows.

O adnotare precum `destructiveHint: false` este metadată descriptivă, nu
o autorizație. O implementare autentificată are nevoie în continuare de permisiuni
pentru fiecare utilizator și de un flux de confirmare înainte de clonare sau de lansarea unui editor.

## Rulați exemplul

Urmați [instrucțiunile exacte de configurare și comenzile din exemplu](code/github_mcp_server/README.md).
În mod implicit, descoperirea funcționează, dar ambele instrumente refuză efectele secundare. Păstrați această
setare implicită în timp ce explorați schemele și rezultatele erorilor în Inspector.
Încercați `git_clone_repo` cu un URL HTTPS GitHub și un director relativ nou
fără a configura o listă de permisiuni. Așteptați-vă la o eroare care indică faptul că depozitul nu se află
în `MCP_ALLOWED_REPOSITORIES`; clonarea nu ar trebui să înceapă.

Pentru Agent Builder de desktop sau modul agent Copilot, adăugați manual punctul final local
Streamable HTTP sau configurați procesul stdio. Folosiți numai o versiune gazdă
care acceptă protocolul vizat și aprobați doar instrumentele dorite.
Alegeți un model disponibil în contul dvs.; nu vă bazați pe un nume de model din
atelierul vechi.

După ce operatorul configurează spațiul de lucru, lista de permisiuni pentru depozite și editorul,
un exemplu de prompt este:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Prompturile pentru instrumente nu înlocuiesc confirmarea impusă de gazdă. Nu furnizați
date de autentificare și nu executați acest prompt cu un depozit real în timpul
validării automate.

## Testare fără modificări externe

Din [mediul de validare de la rădăcina modulului](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Testul Git creează și clonează un depozit local temporar. Acesta înlocuiește doar
sursa GitHub la distanță, astfel încât comportamentul real al Git și al sistemului de fișiere este testat
în fixture. Testul editorului captează exact invocarea procesului nativ
fără a deschide o aplicație. Cazurile cu ținte repetate, URL-uri invalide, evadarea din cale,
permisiuni și timeout returnează erori explicite prin MCP.

Aceste teste nu demonstrează că o clonare GitHub reală sau o interfață grafică de desktop funcționează. Efectuați astfel de
verificări numai cu permisiune separată, într-un director dedicat. Consultați
[limitele pentru producție](../README.md#connect-and-deploy-safely) înainte de a implementa
orice serviciu care lansează procese.

## Verificări și depanare

De ce nu este promptul exemplu o autorizare suficientă? Modelul poate solicita
un instrument, dar serverul impune spațiul de lucru, lista de permisiuni pentru URL-uri și
editorul; o gazdă de producție are nevoie și de confirmare specifică utilizatorului. Dacă un apel
este refuzat după aprobare, verificați URL-ul exact, spațiul de lucru existent și
directorul relativ folosind [instrucțiunile din exemplu](code/github_mcp_server/README.md#troubleshooting).

## Rezultatele atelierului

Ați exersat selectarea modelelor, descoperirea modernă a instrumentelor, automatizarea browserului,
capabilități meteo tipizate și instrumente pentru fluxuri de lucru care țin cont de autorizare.
Anterior: [Laboratorul 3: Creați și depanați un server meteo](../lab3/README.md).
Continuați la
[Modulul 11](../../11-MCPServerHandsOnLabs/README.md), sau reveniți la prezentarea generală a
[Modulului 10](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->