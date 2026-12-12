# Laboratorul 2: Conectarea unui agent de browser la instrumente MCP moderne

Creați un agent de automatizare a browserului care descoperă instrumente, navighează pe o pagină cu
Playwright și, opțional, trimite rezultatele instrumentelor unui model Microsoft Foundry.
Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Nivel:** Intermediar. **Durată:** 45–90 de minute, fără a include configurarea, descărcările,
și pregătirea resurselor cloud.

## Obiective de învățare

- Distingeți gazda agentului, clientul MCP, serverul și API-ul furnizorului de modele.
- Descoperiți capabilitățile serverului fără vechiul schimb de mesaje de inițializare.
- Navigați pe o pagină și extrageți conținutul vizibil folosind un browser headless real.
- Convertiți schemele și rezultatele tipizate ale instrumentelor MCP în mesaje pentru furnizorul de modele.
- Limitați permisiunile, costurile și buclele de apelare a instrumentelor.

## Cerințe preliminare

Parcurgeți [Laboratorul 1](../lab1/README.md), apoi instalați CPython **3.13.17**.
Exemplul fixează versiunea SDK-ului MCP la **2.3.0**, Playwright **1.65.2**, SDK-ului OpenAI **3.59.0**,
și debugpy, opțional **1.8.22**. Comenzile de instalare, ambele transporturi și testele
se găsesc în [exemplul executabil](code/README.md).

## Cum funcționează instrumentul de browser

Serverul [de browser](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) folosește SDK-ul Python și învelește
API-ul Chromium din Playwright. Playwright controlează un browser din Python. Singurul instrument al serverului,
este `inspect_lesson_page`, încarcă o pagină inclusă
prin interceptarea cererilor Playwright; toate celelalte cereri ale browserului sunt
anulate. Nu este nevoie de cont, de extragerea datelor de pe site-uri, de încărcarea fișierelor sau de modificarea unui site real.
Acesta este un adaptor de browser cu limite deliberate, nu un înlocuitor
pentru toate instrumentele din proiectul extern Playwright MCP.

## Rulați și examinați agentul

1. Urmați [instrucțiunile de configurare ale exemplului](code/README.md#install-and-run) și rulați `agent.py`
   fără `--model`.
2. Găsiți `MCP 2026-07-28` și `"resultType": "complete"` în rezultat.
   Rezultatul structurat are titlul `MCP browser lesson` și trei
   titluri: `Browser automation with MCP`, `Discover`, și `Inspect`.
3. Comparați textul returnat cu [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Modificați
   textul din copia locală, rulați din nou agentul și observați rezultatul modificat.
   Restaurați apoi textul original.

Deschideți [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Conexiunea fixează versiunea protocolului
`mode="2026-07-28"` și trimite `client.session.send_discover("2026-07-28")`
explicit, apoi validează și adoptă răspunsul. Un rezultat de descoperire memorat în cache sau sintetic nu este o dovadă suficientă că serverul a răspuns.
SDK-ul atașează fiecărei cereri versiunea protocolului și capabilitățile clientului;
nu există niciun schimb de mesaje de inițializare sau o sesiune de protocol implicită.
Integrarea modelului enumeră instrumentele, trimite fiecare

furnizorului, `input_schema` înregistrează ID-urile apelurilor de instrumente ale asistentului, apelează instrumentul ales, apoi returnează
rezultatul structurat complet într-un mesaj de instrument corespunzător. Instrumentele necunoscute și
argumentele malformate produc erori explicite. Opt runde cu modelul limitează bucla.
Conectați un model sau o gazdă vizuală

## Calea

opțională a modelului [folosește Azure OpenAI în API-ul](code/README.md#optional-microsoft-foundry-inference)
Microsoft Foundry Models. Furnizați propriul `/openai/v1/` nume al implementării prin
. Rularea cu `AZURE_OPENAI_DEPLOYMENT`activează costurile de inferență; rularea implicită nu le generează. `--model`
Pentru o gazdă vizuală desktop, porniți

și adăugați un server `browser_server.py http` Streamable HTTP personalizat la
. Folosiți `http://127.0.0.1:3001/mcp`Inspector 2.18.0
[sau o versiune a Toolkit care acceptă](../inspector/README.md) protocolul actual. Nu selectați toate instrumentele dintr-un catalog extern doar
pentru a face conexiunea să funcționeze. Verificați descoperirea și activați numai instrumentul necesar
pentru acest exercițiu.
Dacă gazda trimite în continuare

, nu demonstrează că folosește calea de protocol actuală a acestui laborator. `initialize`Folosiți clientul Python cu versiunea fixată, în loc să reveniți în tăcere la o versiune anterioară.
Agenții găzduiți la distanță în Foundry nu pot accesa acest endpoint loopback.
Testați și reflectați

## Din directorul modulului, folosiți

comanda completă de testare [Testul browserului rulează Chromium real pe pagina de test inclusă; testele furnizorului](../README.md#install-and-test-the-complete-module).
folosesc SDK-ul OpenAI real, cu răspunsuri HTTP tipizate și rutare reală a instrumentelor MCP.
Nu sunt folosite acreditări cloud.
Explicați ce limită împiedică transformarea conținutului paginii în instrucțiuni,

de ce acest instrument nu are un parametru URL arbitrar și cum diferă câmpurile
de mesajele de chat ale furnizorului.
`resultType`/`structuredContent` Verificare

**Modelul primește textul paginii ca date de instrument nefiabile, în timp ce:** serverul limitează navigarea la pagina inclusă. Rezultatul MCP descrie
apelul instrumentului; mesajele furnizorului poartă conversația și răspunsul instrumentului.
Instrucțiunile modelului, singure, nu reprezintă o limită de aplicare.
Dacă Chromium lipsește, rulați din nou comanda de instalare a browserului în mediul

exemplului. Pentru erori de conexiune sau ale furnizorului, consultați
depanarea exemplului
[. Ați descoperit un server și ați examinat o pagină cu limite controlate. Reveniți la](code/README.md#troubleshooting).

lecția
anterioară: Laboratorul 1 [, sau continuați cu](../lab1/README.md)Laboratorul 3: Creați și depanați un server meteo
[Laboratorul 3: Creați și depanați un server meteo](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->