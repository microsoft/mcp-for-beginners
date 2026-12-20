# Laboratorul 2: Conectarea unui agent de browser la instrumente MCP moderne

Construiți un agent de automatizare a browserului care descoperă instrumente, navighează pe o pagină cu
Playwright și, opțional, trimite rezultatele instrumentelor către un model Microsoft Foundry.
Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Nivel:** Intermediar. **Durată:** 45–90 de minute, fără a include configurarea, descărcările
și provizionarea în cloud.

## Obiective de învățare

- Deosebiți gazda agentului, clientul MCP, serverul și API-ul furnizorului de modele.
- Descoperiți capabilitățile serverului fără vechiul schimb de mesaje de inițializare.
- Navigați pe o pagină și extrageți conținutul vizibil cu un browser headless real.
- Convertiți schemele tipizate ale instrumentelor MCP și rezultatele în mesaje pentru furnizorul de modele.
- Limitați permisiunile, costurile și buclele de apelare a instrumentelor.

## Cerințe preliminare

Parcurgeți [Laboratorul 1](../lab1/README.md), apoi instalați CPython **3.13.17**.
Exemplul fixează versiunile MCP SDK **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
și debugpy opțional **1.8.22**. Comenzile de instalare, ambele transporturi și testele
se găsesc în [exemplul executabil](code/README.md).

## Cum funcționează instrumentul pentru browser

Serverul [pentru browser](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) folosește SDK-ul Python și învelește
API-ul Chromium din Playwright. Playwright controlează un browser din Python. Singurul instrument al
serverului, `inspect_lesson_page`, încarcă o pagină inclusă în pachet
prin interceptarea solicitărilor Playwright; toate celelalte solicitări ale browserului sunt
anulate. Nu sunt necesare conturi, extragerea datelor de pe site-uri, încărcarea de fișiere sau modificarea unor site-uri reale.
Acesta este un adaptor pentru browser cu limite intenționat stricte, nu un înlocuitor
pentru toate instrumentele din proiectul extern Playwright MCP.

## Rulați și inspectați agentul

1. Urmați [instrucțiunile de configurare a exemplului](code/README.md#install-and-run) și rulați `agent.py`
   fără `--model`.
2. Găsiți `MCP 2026-07-28` și `"resultType": "complete"` în rezultat.
   Rezultatul structurat are titlul `MCP browser lesson` și trei
   titluri: `Browser automation with MCP`, `Discover`, și `Inspect`.
3. Comparați textul returnat cu [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Modificați
   textul din copia locală, rulați din nou agentul și observați rezultatul modificat.
   Restabiliți textul original după aceea.

Deschideți [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Conexiunea fixează
`mode="2026-07-28"` și trimite `client.session.send_discover("2026-07-28")`
explicit, apoi validează și adoptă răspunsul. Un rezultat de descoperire stocat în cache sau sintetic
nu este o dovadă suficientă a unui răspuns de la server.
SDK-ul adaugă fiecărei solicitări versiunea protocolului și capabilitățile clientului;
nu există schimb de mesaje de inițializare sau sesiune de protocol implicită.

Integrarea modelului enumeră instrumentele, trimite fiecare `input_schema` furnizorului,
înregistrează ID-urile apelurilor de instrumente ale asistentului, apelează instrumentul ales, apoi returnează
rezultatul structurat complet într-un mesaj de instrument corespunzător. Instrumentele necunoscute și
argumentele malformate generează erori explicite. Opt runde ale modelului limitează bucla.

## Conectați un model sau o gazdă vizuală

Calea opțională pentru [model](code/README.md#optional-microsoft-foundry-inference)
folosește Azure OpenAI în Microsoft Foundry Models prin `/openai/v1/` API. Furnizați numele propriei
implementări prin `AZURE_OPENAI_DEPLOYMENT`. Rularea cu `--model`
optează pentru costurile de inferență; rularea implicită nu le generează.

Pentru o gazdă vizuală desktop, porniți `browser_server.py http` și adăugați un server personalizat
Streamable HTTP la `http://127.0.0.1:3001/mcp`. Folosiți
[Inspector 2.18.0](../inspector/README.md) sau o versiune Toolkit care acceptă
protocolul actual. Nu selectați toate instrumentele dintr-un catalog extern doar
pentru a face conexiunea să funcționeze. Verificați descoperirea și activați numai instrumentul necesar
pentru acest exercițiu.

Dacă gazda trimite în continuare `initialize`, nu demonstrează calea de protocol actuală a acestui laborator.
Folosiți clientul Python cu versiune fixată, în loc să reveniți în tăcere la o versiune mai veche.
Agenții găzduiți la distanță în Foundry nu pot accesa acest endpoint loopback.

## Testați și reflectați

Din directorul modulului, folosiți [comanda completă de testare](../README.md#install-and-test-the-complete-module).
Testul browserului rulează Chromium real pe fixture-ul inclus în pachet; testele furnizorului
folosesc OpenAI SDK real, cu răspunsuri HTTP tipizate și rutare reală a instrumentelor MCP.
Nu se folosesc acreditări cloud.

Explicați ce delimitare împiedică transformarea conținutului paginii în instrucțiuni,
de ce acest instrument nu are un parametru URL arbitrar și cum diferă
`resultType`/`structuredContent` câmpurile de mesajele de chat ale furnizorului.

**Verificare:** Modelul primește textul paginii ca date de instrument nefiabile, în timp ce
serverul limitează navigarea la pagina inclusă în pachet. Rezultatul MCP descrie
apelul instrumentului; mesajele furnizorului transmit conversația și răspunsul instrumentului.
Instrucțiunile modelului nu constituie, singure, o delimitare de aplicare a regulilor.

Dacă lipsește Chromium, rulați din nou comanda de instalare a browserului în mediul
exemplului. Pentru erori de conexiune sau ale furnizorului, consultați
[ghidul de depanare al exemplului](code/README.md#troubleshooting).

Ați descoperit un server și ați inspectat o pagină cu limite stricte. Reveniți la
lecția [anterioară: Laboratorul 1](../lab1/README.md), sau continuați cu
[Laboratorul 3: Construiți și depanați un server meteo](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->