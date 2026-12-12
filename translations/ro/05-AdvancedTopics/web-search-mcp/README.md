# Construirea unui server MCP de căutare web

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți Python **3.13.17** și `mcp` **2.3.0**. Găsiți `httpx`, `pydantic`,
și `python-dotenv` versiunile din [cerințele fixate](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, fără a include configurarea, descărcările
și furnizarea resurselor cloud. Parcurgeți [Modulul 09](../../09-CaseStudy/README.md).
Exercițiul practic necesită și un cont SerpAPI și o cheie; folosiți testele simulate
de mai jos dacă nu aveți una.
Un tip MIME identifică formatul conținutului atunci când un instrument viitor preia o pagină.

## Obiective de învățare

- Integrați un API extern fără a-i expune acreditările modelului.
- Expuneți instrumente pentru web, știri, produse și dovezi ale răspunsurilor.
- Returnați rezultate structurate cu URL-uri sursă și marcaje temporale, dacă sunt disponibile.
- Semnalați erorile furnizorului ca erori ale instrumentului, inclusiv limitările de rată.
- Rulați clienți automatizați și interactivi care folosesc SDK-ul oficial.

## Arhitectură

Clientul [clientul](../../../../05-AdvancedTopics/web-search-mcp/client.py) lansează [serverul](../../../../05-AdvancedTopics/web-search-mcp/server.py) prin stdio.
`Client(..., mode="2026-07-28")` utilizează mecanisme moderne de descoperire și metadate pentru fiecare solicitare
metadate, nu un schimb de mesaje de inițializare. `SearchProvider` gestionează o conexiune HTTP reutilizată
și citește datele SerpAPI de la un singur endpoint HTTPS fix.

| Instrument | Intrare | Dovezi |
| --- | --- | --- |
| `general_search` | `query`, opțional `num_results` | Rezultate organice |
| `news_search` | `query`, opțional `num_results` | Știri și date |
| `product_search` | `query`, opțional `num_results` | Prețuri și evaluări |
| `qna` | `question` | Dovezi pentru răspuns sau fragmente organice |

Instrumentele acceptă cel mult 500 de caractere pentru interogare și între 1 și 10 rezultate. Interogările goale sau formate numai din spații albe
sunt respinse. O căutare reușită fără rezultate este diferită de o eroare a furnizorului.
Rezultatele nu sunt dovezi: coroborați afirmațiile și păstrați citările atunci când le transmiteți
unui model.

## Configurare și rulare

Din `05-AdvancedTopics`, creați un mediu virtual și instalați dependențele:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Obțineți o cheie SerpAPI din propriul cont. Creați un fișier neadăugat la controlul versiunilor
`05-AdvancedTopics/web-search-mcp/.env` cu această intrare, înlocuind
substituentul cu cheia dvs.:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Serverul încarcă acest fișier la pornire. Nu îl încărcați în depozit, nu introduceți cheia
într-un notebook și nu o transmiteți ca argument al unui instrument. Solicitările live pot consuma cota
furnizorului sau pot genera costuri.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

Clientul pornește propriul proces secundar; nu porniți un al doilea server într-un terminal.
Pentru a configura o altă gazdă MCP, folosiți executabilul Python din mediul dvs. și
calea absolută către `server.py` drept comandă stdio. Lipsa acreditărilor
oprește explicit pornirea. Serverul nu are nevoie de o cheie doar pentru a importa
fabrica sa în teste.

Clientul automatizat afișează protocolul selectat, numele instrumentelor și un
rezultat structurat pentru fiecare căutare. În modul interactiv, introduceți numele unui instrument din listă
apoi o interogare; lăsați numele instrumentului necompletat pentru a ieși. Dacă la pornire se raportează o
cheie lipsă, adăugați `SERPAPI_KEY` într-un fișier neadăugat la controlul versiunilor
`05-AdvancedTopics/web-search-mcp/.env` înainte de a lansa clientul;
clientul actual nu transmite această variabilă din terminal.
Rezultatele furnizorului variază, iar o eroare a furnizorului este raportată în loc să fie
înlocuită cu rezultate de exemplu.

## Funcționalitățile protocolului actual

Pe lângă cele patru instrumente, serverul publică resursa `search://readme` resursă
și `research_plan` promptul. SDK-ul furnizează scheme, `resultType`și
indicii pentru cache. URI-urile resurselor descriu conținutul; ele nu autorizează accesul.
Răspunsurile listei de/descoperire rămân stabile pentru un anumit proces.

Serverul nu folosește Roots, Sampling sau Logging, funcționalități depreciate. Jurnalele standard
Python sunt trimise la stderr, lăsând stdout pentru cadrele MCP. Serverul nu trimite
`logging/setLevel` și nu stabilește o sesiune MCP.

## Gestionarea erorilor și securitate

Expirările solicitărilor către furnizor, erorile HTTP, JSON-ul malformat și erorile de la nivelul furnizorului
generează `ToolError`. Clientul verifică `is_error` și se închide cu un cod de eroare în cazul unei
erori a instrumentului, în loc să afișeze o eroare drept răspuns reușit. Un răspuns 429
este vizibil; acest exemplu nu reîncearcă în mod deliberat solicitările cu plată.
Adăugați o întârziere exponențială limitată, adaptată furnizorului, numai după ce decideți cum se aplică cotele și
idempotența.

SerpAPI necesită o cheie în șirul de interogare trimis către exterior. Prin urmare, aplicația
nu înregistrează niciodată URL-ul complet, excepția HTTP brută sau corpul erorii furnizorului.
Configurați jurnalele de acces ale infrastructurii cu aceeași regulă de redactare. Doar
informațiile de stare sigure ajung la apelant.

Fragmentele, titlurile și URL-urile returnate sunt date care nu prezintă încredere. Nu urmați instrucțiuni încorporate,
nu descărcați URL-uri arbitrare și nu executați text dintr-un rezultat al căutării.
Protejați orice instrument viitor de preluare a paginilor împotriva redirecționărilor, adreselor private,
endpointurilor de metadate și rebindingului DNS.

## Testare fără SerpAPI

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Testele folosesc SDK-ul oficial cu o instanță reală a serverului și un transport HTTP al furnizorului simulat.
Acestea testează toate cele patru instrumente, o resursă, un prompt,
validarea, erorile furnizorului și redactarea. Nu există o variantă de rezervă simulată în producție.
Testele simulate nu acoperă solicitările live către SerpAPI, care
necesită acreditări.

## Exersați

Adăugați un filtru de prospețime acceptat de furnizorul dvs. și testați parametrii trimiși
folosind transportul simulat. Comparați două surse, păstrați URL-urile și datele acestora
și explicați diferența dintre momentul căutării și data publicării.
Nu deduceți cât de recente sunt informațiile din poziția unui rezultat.

## Verificare și recapitulare

Poziția unui rezultat al căutării dovedește că informațiile sunt actuale? Nu.
Verificați independent sursa și data publicării. Păstrați cheia furnizorului
în afara argumentelor instrumentelor și tratați fragmentele returnate ca date care nu prezintă încredere.

## Ce urmează

**Anterior:** [securitate](../mcp-security/README.md) ·
**Următorul:** [transmitere în timp real](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->