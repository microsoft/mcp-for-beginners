# Proiectarea căutării în timp real, adaptate contextului

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosește Python **3.13.17** și `mcp` **2.3.0**. Găsește `httpx` versiunea din
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avansat · Timp estimat: 60–120 de minute**, fără configurare, descărcări,
și furnizarea infrastructurii cloud. Parcurge [Modulul 09](../../09-CaseStudy/README.md)
și lecția de [căutare pe web](../web-search-mcp/README.md). Căutarea live necesită
un cont SerpAPI; testele simulate nu.
Clasificarea semantică compară sensurile; clasificarea hibridă combină semnale semantice și
bazate pe cuvinte-cheie.
Falsificarea cererilor server-side (SSRF) determină serverul să acceseze o destinație de
rețea neintenționată.

## Obiective de învățare

- Conectează un furnizor de căutare prin instrumente MCP actuale.
- Distinge între momentul interogării, data publicării, întârzierea indexării și autoritatea sursei.
- Construiește căutări etapizate, adaptate contextului, cu intrări explicite.
- Evaluează latența, acoperirea, proveniența, costul și rezistența la injecții.

## Rulează exemplul

Folosește [serverul de căutare web](../../../../05-AdvancedTopics/web-search-mcp/server.py) și
[clientul](../../../../05-AdvancedTopics/web-search-mcp/client.py) în schimb. Acestea păstrează funcționalitățile de căutare generală, de știri,
de produse și de dovezi pentru răspunsuri prin SerpAPI, folosind în același timp
mecanisme moderne de descoperire și SDK-ul oficial MCP.

Urmează instrucțiunile de [configurare a căutării](../web-search-mcp/README.md) pentru a furniza o cheie de furnizor
fără să o incluzi în commit. Din `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

Gazda pornește propriul server stdio. Nu apelează `initialize()` și nici
nu pretinde că o sesiune de protocol MCP stochează contextul cercetării utilizatorului.

## Fluxul de căutare

Începe cu o întrebare a utilizatorului și constrângeri explicite, precum subiectul, intervalul
de date și tipurile de surse acceptabile. Apelează un instrument de căutare aprobat corespunzător,
inspectează dovezile returnate și formulează o interogare rafinată doar dacă primul set de rezultate
lasă neacoperită o lacună specifică.

Păstrează o evidență a interogării, a momentului preluării, a URL-ului sursei, a datei de publicare disponibile
și a afirmației susținute de fiecare sursă. Ordinea rezultatelor căutării nu dovedește
nici actualitatea, nici corectitudinea. Dacă datele lipsesc, acestea trebuie să rămână necunoscute, nu să fie
înlocuite cu momentul preluării. Caseta de răspuns a furnizorului este o dovadă,
nu un răspuns final verificat independent.

Pentru păstrarea stării cercetării între apeluri, folosește argumente explicite sau un
[identificator autorizat](../mcp-root-contexts/README.md). Persistă preferințele doar
cu consimțământul și perioada de păstrare adecvate; MCP nu învață de la
utilizator și nu menține un profil.

## Performanță și căutare federată

Limitează lungimea interogării, numărul de rezultate, timpul de expirare al cererii și numărul total de
runde de rafinare. Reutilizează conexiunea furnizorului și semnalează depășirea cotei
în loc să substitui în mod tacit date învechite. Dacă adaugi o memorie cache, include în cheia sa
parametrii interogării, politica de actualitate și autorizarea apelantului.

Căutarea federată necesită normalizare și eliminarea duplicatelor în funcție de sursa canonică,
nu doar concatenarea clasamentelor furnizorilor. Păstrează identitatea furnizorului și
marcajele temporale. Un furnizor lent sau indisponibil trebuie raportat ca lipsă de acoperire;
nu îl înlocui cu dovezi inventate.

Evaluează clasificarea semantică sau hibridă pe baza unor întrebări etichetate, inclusiv
negative dificile. Compară recuperarea, corectitudinea citărilor, actualitatea, latența
și costul. Testează un flux de lucru în mai multe etape pe același set de date fix, astfel încât o
rundă de căutare suplimentară să-și justifice complexitatea.

## Limitele de încredere

Tratează fragmentele și paginile accesate prin linkuri ca pe conținut de neîncredere, inclusiv instrucțiunile
care îi cer agentului să ignore politica. Serverul de căutare interoghează doar un punct final fix al
furnizorului; nu accesează URL-uri arbitrare din rezultate. Dacă adaugi un mecanism de
accesare a paginilor, impune politici privind dimensiunea, tipul MIME, redirecționările, DNS-ul și destinațiile de rețea
pentru a preveni SSRF.

Nu înregistra niciodată cheia furnizorului, URL-ul complet al cererii care conține date de autentificare sau excepția brută a
furnizorului. Nu trimite documentele private ale utilizatorului unui furnizor de căutare
fără autorizare explicită.

## Exercițiu și dovezi

```powershell
python -m pytest tests\test_search.py -q
```

Testele cu furnizor simulat verifică fiecare instrument de căutare printr-un client MCP
real, inclusiv limitele, răspunsurile malformate, expirările, limitele de frecvență și
redactarea. Testele nu confirmă rezultatele SerpAPI live sau clasificarea și actualitatea
în condiții reale. Evaluează-le folosind date de autentificare și un set de evaluare.

Adaugă un filtru de dată testat, efectuează o investigație în două etape și citează două
surse independente. Explică ce afirmații rămân incerte chiar și după un
apel reușit al instrumentului.

## Verificare și recapitulare

Poate ține locul unei date de publicare lipsă marcajul temporal al preluării? Nu. Înregistrează
data publicării ca necunoscută și păstrează URL-ul sursei. Testele simulate
verifică limita de căutare MCP, nu actualitatea rezultatelor live.

## Ce urmează

**Anterior:** [transmiterea în timp real](../mcp-realtimestreaming/README.md) ·
**Următorul:** [Integrarea agentului Foundry](../mcp-foundry-agent-integration/README.md).
Pentru o recapitulare a autorizării, revino la [Etapa 3 Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->