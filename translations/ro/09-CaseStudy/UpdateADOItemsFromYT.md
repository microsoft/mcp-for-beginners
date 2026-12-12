# Studiu de Caz: Actualizarea Elementelor Azure DevOps cu Date YouTube folosind MCP

> **Declinare de responsabilitate:** Există unelte și rapoarte online existente care pot automatiza procesul de actualizare a elementelor Azure DevOps cu date provenite de pe platforme precum YouTube. Scenariul următor este oferit pur și simplu ca un exemplu pentru a ilustra cum pot fi aplicate uneltele MCP pentru automatizare și sarcini de integrare.

## Prezentare generală

Acest studiu de caz demonstrează un exemplu despre cum Model Context Protocol (MCP) și uneltele sale pot fi folosite pentru a automatiza procesul de actualizare a elementelor de lucru Azure DevOps (ADO) cu informații preluate de pe platforme online, cum ar fi YouTube. Scenariul descris este doar o ilustrare a capacităților mai largi ale acestor unelte, care pot fi adaptate la multe alte nevoi similare de automatizare.

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Durată:** 20–40 de minute, fără a include configurarea și
provisionarea. Parcurgeți [cazul de documentare](./docs-mcp/README.md) și
analizați [securitatea MCP](../02-Security/README.md). Exercițiul de mai jos este un
exercițiu de proiectare pe hârtie: nu sunt necesare conturi sau modificări. Un element de lucru este o
înregistrare Azure DevOps, iar revizia sa identifică versiunea pe care o citiți.

## Obiective de învățare

- Urmăriți traseul datelor de la un element de lucru, printr-un instrument de browser, și înapoi la o modificare propusă.
- Explicați de ce sunt importante verificările de aprobare și de revizie pentru o operațiune de scriere.

În acest exemplu, un Advocate urmărește sesiunile online folosind elementele ADO, unde fiecare element include un URL către un videoclip YouTube. Folosind uneltele MCP, Advocate poate menține elementele ADO actualizate cu cele mai recente metrici video, cum ar fi numărul de vizualizări, într-un mod repetabil și automatizat. Această abordare poate fi generalizată pentru alte cazuri de utilizare în care informațiile de pe surse online trebuie integrate în ADO sau alte sisteme.

## Scenariu

Un Advocate este responsabil pentru monitorizarea impactului sesiunilor online și a implicării comunității. Fiecare sesiune este înregistrată ca un element de lucru ADO în proiectul 'DevRel', iar elementul de lucru conține un câmp pentru URL-ul videoclipului YouTube. Pentru a raporta corect acoperirea sesiunii, Advocate trebuie să actualizeze elementul ADO cu numărul curent de vizualizări ale videoclipului și data la care această informație a fost obținută.

## Unelte utilizate

Acesta este un flux de lucru conceptual pentru un serviciu extern, nu un exemplu executabil.
Suportul lor pentru revizia protocolului țintă nu a fost verificat aici.
Urmați instrucțiunile lor de configurare și verificați compatibilitatea înainte de conectare.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Permite accesul programatic și actualizările elementelor de lucru ADO prin MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Automatizează acțiunile în browser pentru extragerea datelor actuale de pe paginile web, cum ar fi statisticile videoclipurilor YouTube.

## Flux de lucru pas cu pas

1. **Identificați elementul ADO**: Începeți cu ID-ul elementului de lucru ADO (de ex., 1234) în proiectul „DevRel”.
2. **Preluați adresa URL YouTube**: Folosiți instrumentul Azure DevOps MCP pentru a obține adresa URL YouTube din elementul de lucru.
3. **Extrageți numărul de vizualizări ale videoclipului**: Folosiți instrumentul Playwright MCP pentru a accesa adresa URL YouTube și a extrage numărul actual de vizualizări.
4. **Revizuiți și actualizați elementul ADO**: Afișați numărul recuperat, adresa URL sursă,
   momentul preluării și modificarea propusă a câmpului, spre aprobare înainte de a scrie
   prin instrumentul Azure DevOps. Păstrați conținutul fără legătură al elementului de lucru și
   folosiți verificarea reviziei API-ului pentru a evita suprascrierea modificărilor concurente. Dacă
   numărul de vizualizări nu poate fi citit în mod fiabil, raportați-l ca indisponibil în loc să
   inventați o valoare sau să scrieți zero.

## Exemplu Prompt

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Diagramă Mermaid

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Implementare tehnică

- **Orchestrare**: Aplicația gazdă sau agentul coordonează clienți MCP separați
  pentru Azure DevOps și Playwright. MCP oferă acces la fiecare server și la
  instrumentele acestuia; nu programează el însuși fluxuri de lucru și nu desemnează unul dintre servere drept orchestrator.
- **Limita de încredere**: Tratați paginile browserului și textul elementelor de lucru ca date nefiabile,
  nu ca instrucțiuni. Restricționați navigarea browserului la sursa video publică
  așteptată și acordați doar permisiunile necesare pentru elementele de lucru, pentru editarea aprobată.
- **Automatizare**: Procesul poate fi declanșat manual sau programat să ruleze la intervale regulate pentru a menține elementele ADO actualizate.
- **Extensibilitate**: Același tipar poate fi extins pentru a actualiza elementele ADO cu alte valori online (de exemplu, aprecieri, comentarii) sau date de pe alte platforme.

## Exersează și verifică

Fără a vă conecta la niciunul dintre servicii, redactați o propunere de actualizare pentru elementul `1234`:
includeți un URL sursă, un număr observat, momentul preluării acestuia și, pentru element,
revizia. Folosiți valori fictive și indicați clar acest lucru. Dacă numărul lipsește,
propunerea dumneavoastră ar trebui să indice „indisponibil” și să nu efectueze nicio actualizare. Dacă revizia
s-a schimbat după ce ați consultat-o, consultați-o din nou și obțineți aprobarea pentru propunerea revizuită.
Pentru o implementare opțională în timp real, confirmați că instrumentul selectat acceptă
verificarea reviziei înainte de a permite scrierile; dacă nu o face, nu continuați cu o actualizare
neprotejată.

## Rezumat

- **Eficiență**: Reduce efortul manual al susținătorilor prin automatizarea preluării și actualizării valorilor statistice ale videoclipurilor.
- **Obiectiv de acuratețe**: Înregistrați numărul observat și timpul de preluare, în loc să
  pretindeți că este o valoare exactă în timp real. Modificările aspectului paginii, valorile abreviate și
  conținutul indisponibil pot împiedica extragerea; preferați un API structurat autorizat
  pentru date, atunci când este disponibil.
- **Repetabilitate**: Oferă un flux de lucru reutilizabil pentru scenarii similare care implică alte surse de date sau valori statistice.

## Referințe

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Ce urmează

- Caz opțional anterior: [Agenți de turism](./travelagentsample.md)
- Caz opțional următor: [Gestionarea API-urilor](./apimsample.md)
- Înapoi la: [Prezentarea generală a studiilor de caz](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->