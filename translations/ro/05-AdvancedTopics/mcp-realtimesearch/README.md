# Proiectarea unei căutări în timp real, adaptată contextului

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți Python **3.13.17** și `mcp` **2.3.0**. Găsiți `httpx` versiunea din
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, fără a include configurarea, descărcările,
și configurarea serviciilor cloud. Parcurgeți [Modulul 09](../../09-CaseStudy/README.md)
și lecția despre [căutarea pe web](../web-search-mcp/README.md). Căutarea în timp real necesită
un cont SerpAPI; testele simulate nu.
Clasificarea semantică compară sensul; clasificarea hibridă combină semnalele semantice și
cele bazate pe cuvinte-cheie.
Falsificarea cererilor către server (SSRF) determină un server să acceseze o destinație de rețea neintenționată.
destinație de rețea.

## Obiective de învățare

- Conectați un furnizor de căutare prin intermediul instrumentelor MCP actuale.
- Deosebiți momentul interogării, momentul publicării, întârzierea indexării și autoritatea sursei.
- Construiți căutări etapizate, adaptate contextului, cu intrări explicite.
- Evaluați latența, acoperirea, proveniența, costul și rezistența la injectare.

## Rulați exemplul

Folosiți [serverul de căutare web](../../../../05-AdvancedTopics/web-search-mcp/server.py) și
[clientul](../../../../05-AdvancedTopics/web-search-mcp/client.py) în schimb. Acestea păstrează recuperarea generală, de știri,
de produse și a dovezilor din răspunsuri prin SerpAPI, folosind în același timp mecanisme moderne de
descoperire și SDK-ul oficial MCP.

Urmați pașii de [configurare a căutării](../web-search-mcp/README.md) pentru a furniza o cheie de furnizor
fără a o include în commit. Din `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

Gazda pornește propriul server stdio. Nu apelează `initialize()` și nici
nu pretinde că o sesiune de protocol MCP stochează contextul de cercetare al utilizatorului.

## Fluxul de căutare

Începeți cu întrebarea utilizatorului și cu constrângeri explicite, precum subiectul, intervalul
de date și tipurile de surse acceptabile. Apelați un instrument de căutare adecvat, din lista de permisiuni,
examinați dovezile returnate și lansați o interogare rafinată doar atunci când
primul set de rezultate lasă o lacună specifică.

Păstrați o evidență a interogării, a momentului recuperării, a URL-ului sursei, a datei de publicare disponibile
și a afirmației susținute de fiecare sursă. Ordinea rezultatelor căutării nu dovedește
nici actualitatea, nici corectitudinea. Dacă datele lipsesc, lăsați-le necunoscute; nu le
înlocuiți cu marcajul temporal al recuperării. Caseta de răspuns a furnizorului este o dovadă,
nu un răspuns final verificat independent.

Pentru starea cercetării între apeluri, utilizați argumente explicite sau un
[identificator autorizat](../mcp-root-contexts/README.md). Persistați preferințele doar
cu consimțământul și perioada de păstrare adecvate; MCP nu învață de la
utilizator și nu menține un profil.

## Performanță și federare

Limitați lungimea interogării, numărul de rezultate, timpul de expirare al cererii și numărul total de
runde de rafinare. Reutilizați conexiunea la furnizor și semnalați depășirea cotei,
în loc să substituiți în tăcere date învechite. Dacă adăugați o memorie cache, includeți
în cheia acesteia parametrii interogării, politica de actualitate și autorizarea apelantului.

Căutarea federată necesită normalizare și eliminarea duplicatelor pe baza sursei canonice,
nu doar concatenarea clasamentelor furnizorilor. Păstrați identitatea furnizorului și
marcajele temporale. Un furnizor lent sau indisponibil trebuie raportat ca o lacună de acoperire;
nu îl înlocuiți cu dovezi inventate.

Evaluați clasificarea semantică sau hibridă pe baza unor întrebări etichetate, inclusiv
a unor exemple negative dificile. Comparați acoperirea, corectitudinea citărilor, actualitatea, latența
și costul. Testați un flux etapizat pe același set de date fix, astfel încât o
rundă suplimentară de căutare să-și justifice complexitatea.

## Limita de încredere

Tratați fragmentele și paginile către care duc linkurile ca pe un conținut care nu este de încredere, inclusiv instrucțiunile
care îi cer agentului să ignore politica. Serverul de căutare interoghează doar un punct final fix al
furnizorului; nu accesează URL-uri arbitrare din rezultate. Dacă adăugați un instrument de
preluare a paginilor, impuneți politici privind dimensiunea, tipul MIME, redirecționările, DNS-ul și destinațiile de rețea
pentru a preveni SSRF.

Nu înregistrați niciodată cheia furnizorului, URL-ul complet al cererii care conține acreditări sau excepția brută a
furnizorului. Nu trimiteți documente private ale utilizatorului unui furnizor de căutare
fără autorizare explicită.

## Exercițiu și dovezi

```powershell
python -m pytest tests\test_search.py -q
```

Testele cu furnizor simulat exercită fiecare instrument de căutare printr-un client MCP
real, inclusiv limitele, răspunsurile malformate, expirările, limitele de rată și
redactarea. Testele nu confirmă rezultatele SerpAPI în timp real și nici clasificarea sau actualitatea
în condiții reale. Evaluați-le cu acreditări și un set de evaluare.

Adăugați un filtru de dată testat, efectuați o investigație în două etape și citați două
surse independente. Explicați care afirmații rămân incerte chiar și după un
apel reușit al instrumentului.

## Verificare și recapitulare

Poate un marcaj temporal al recuperării să înlocuiască o dată de publicare lipsă? Nu. Înregistrați
data publicării ca necunoscută și păstrați URL-ul sursei. Testele simulate
exercită limita de căutare MCP, nu actualitatea rezultatelor în timp real.

## Ce urmează

**Anterior:** [streaming în timp real](../mcp-realtimestreaming/README.md) ·
**Următorul:** [integrarea agentului Foundry](../mcp-foundry-agent-integration/README.md).
Pentru o recapitulare a autorizării, reveniți la [Etapa 3 Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->