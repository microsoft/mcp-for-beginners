# Studiu de Caz: Actualizarea Elementelor Azure DevOps cu Date YouTube folosind MCP

> **Declinare de responsabilitate:** Există unelte și rapoarte online existente care pot automatiza procesul de actualizare a elementelor Azure DevOps cu date provenite de pe platforme precum YouTube. Scenariul următor este oferit pur și simplu ca un exemplu pentru a ilustra cum pot fi aplicate uneltele MCP pentru automatizare și sarcini de integrare.

## Prezentare generală

Acest studiu de caz demonstrează un exemplu despre cum Model Context Protocol (MCP) și uneltele sale pot fi folosite pentru a automatiza procesul de actualizare a elementelor de lucru Azure DevOps (ADO) cu informații preluate de pe platforme online, cum ar fi YouTube. Scenariul descris este doar o ilustrare a capacităților mai largi ale acestor unelte, care pot fi adaptate la multe alte nevoi similare de automatizare.

Această lecție vizează [Specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Durată:** 20–40 de minute, fără configurarea și
aprovizionarea. Parcurgeți [cazul de documentație](./docs-mcp/README.md) și
revizuiți [securitatea MCP](../02-Security/README.md). Exercițiul de mai jos este un
exercițiu de proiectare pe hârtie: nu sunt necesare conturi sau modificări. Un element de lucru este o
înregistrare Azure DevOps, iar revizia acesteia identifică versiunea pe care ați citit-o.

## Obiective de învățare

- Urmăriți datele de la un element de lucru printr-un instrument de browser și înapoi la o modificare propusă.
- Explicați de ce verificările de aprobare și de revizie sunt importante pentru o operațiune de scriere.

În acest exemplu, un Advocate urmărește sesiunile online folosind elementele ADO, unde fiecare element include un URL către un videoclip YouTube. Folosind uneltele MCP, Advocate poate menține elementele ADO actualizate cu cele mai recente metrici video, cum ar fi numărul de vizualizări, într-un mod repetabil și automatizat. Această abordare poate fi generalizată pentru alte cazuri de utilizare în care informațiile de pe surse online trebuie integrate în ADO sau alte sisteme.

## Scenariu

Un Advocate este responsabil pentru monitorizarea impactului sesiunilor online și a implicării comunității. Fiecare sesiune este înregistrată ca un element de lucru ADO în proiectul 'DevRel', iar elementul de lucru conține un câmp pentru URL-ul videoclipului YouTube. Pentru a raporta corect acoperirea sesiunii, Advocate trebuie să actualizeze elementul ADO cu numărul curent de vizualizări ale videoclipului și data la care această informație a fost obținută.

## Unelte utilizate

Acesta este un flux de lucru conceptual pentru un serviciu extern, nu un exemplu executabil.
Nu s-a verificat aici dacă acestea acceptă revizia protocolului vizată.
Urmați instrucțiunile lor de configurare și verificați compatibilitatea înainte de conectare.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Permite accesul programatic și actualizările elementelor de lucru ADO prin MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Automatizează acțiunile în browser pentru extragerea datelor actuale de pe paginile web, cum ar fi statisticile videoclipurilor YouTube.

## Flux de lucru pas cu pas

1. **Identificați elementul de lucru ADO**: Începeți cu ID-ul elementului de lucru ADO (de ex., 1234) din proiectul „DevRel”.
2. **Preluați URL-ul YouTube**: Folosiți instrumentul Azure DevOps MCP pentru a obține URL-ul YouTube din elementul de lucru.
3. **Extrageți numărul de vizualizări ale videoclipului**: Folosiți instrumentul Playwright MCP pentru a accesa URL-ul YouTube și a extrage numărul actual de vizualizări.
4. **Examinați și actualizați elementul ADO**: Afișați numărul preluat, URL-ul sursă,
   marcajul temporal al preluării și modificarea propusă a câmpului pentru aprobare înainte de a scrie
   prin instrumentul Azure DevOps. Păstrați conținutul fără legătură al elementului de lucru și
   folosiți verificarea reviziei API-ului pentru a evita suprascrierea modificărilor simultane. Dacă
   numărul de vizualizări nu poate fi citit în mod fiabil, raportați-l ca indisponibil, în loc să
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
  pentru Azure DevOps și Playwright. MCP oferă acces la instrumentele fiecărui server;
  nu programează el însuși fluxurile de lucru și nu face dintr-un server orchestratorul.
- **Limită de încredere**: Tratați paginile browserului și textul elementelor de lucru ca date care nu sunt de încredere,
  nu ca instrucțiuni. Limitați navigarea browserului la sursa publică a videoclipului așteptată
  și acordați doar permisiunile necesare pentru elementele de lucru, pentru editarea aprobată.
- **Automatizare**: Procesul poate fi declanșat manual sau programat să ruleze la intervale regulate pentru a menține elementele ADO actualizate.
- **Extensibilitate**: Același tipar poate fi extins pentru a actualiza elementele ADO cu alte valori online (de ex., aprecieri, comentarii) sau de pe alte platforme.

## Exersează și verifică

Fără a vă conecta la niciunul dintre servicii, redactați o propunere de actualizare pentru elementul `1234`:
includeți un URL sursă, un număr observat, momentul preluării acestuia și revizia elementului
Folosiți valori inventate și etichetați-le ca atare. Dacă numărul lipsește,
propunerea dvs. ar trebui să spună „indisponibil” și să nu efectueze nicio actualizare. Dacă revizia
s-a modificat după ce ați citit-o, citiți-o din nou și obțineți aprobarea pentru propunerea revizuită.
Pentru o implementare live opțională, confirmați că instrumentul selectat acceptă
verificarea reviziei înainte de a permite scrierile; dacă nu o acceptă, nu continuați cu o actualizare
neprotejată.

## Rezumat

- **Eficiență**: Reduce efortul manual pentru susținători prin automatizarea preluării și actualizării valorilor privind videoclipurile.
- **Obiectiv de acuratețe**: Înregistrați numărul observat și timpul de preluare, în loc să
  pretindeți că este o valoare exactă în timp real. Modificările aspectului paginii, valorile abreviate și
  conținutul indisponibil pot împiedica extragerea; preferați un API de date structurat autorizat
  atunci când este disponibil.
- **Reproductibilitate**: Oferă un flux de lucru reutilizabil pentru scenarii similare care implică alte surse de date sau valori.

## Referințe

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Ce urmează

- Cazul opțional anterior: [Agenții de turism](./travelagentsample.md)
- Următorul caz opțional: [Gestionarea API-urilor](./apimsample.md)
- Înapoi la: [Prezentarea generală a studiilor de caz](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->