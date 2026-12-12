# Conectarea agenților Microsoft Foundry la MCP-ul actual

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, și `openai` **3.44.0**, fixată în
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, fără a include configurarea, descărcările
și pregătirea resurselor cloud. Parcurgeți [Modulul 09](../../09-CaseStudy/README.md)
și lecția Entra din [Etapa 3](../mcp-security-entra/README.md). Testele offline
nu necesită un proiect Foundry; puntea live, da.
Controlul accesului bazat pe roluri (RBAC) acordă permisiuni prin intermediul rolurilor atribuite.

## Obiective de învățare

- Descoperiți un server MCP real și puneți instrumentele sale la dispoziția unui agent Foundry.
- Configurați un punct final de proiect și o implementare de model existentă.
- Direcționați apelurile de funcții ale agentului printr-un client MCP oficial, cu versiune fixată.
- Solicitați aprobarea, păstrați datele sursă și faceți vizibile erorile instrumentelor.
- Curățați conversațiile și versiunile de agent create de aplicație.

## De ce să folosiți o punte pe partea gazdei

Acest exemplu folosește **instrumente de funcții Foundry și clientul MCP oficial**
pentru a orchestra instrumente, a solicita aprobarea și a gestiona răspunsurile. Nu
presupune că un conector MCP nativ găzduit acceptă revizia țintă.

Puntea [punte](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) creează un `PromptAgentDefinition` cu
`FunctionTool` scheme descoperite pe serverul MCP. Gazda locală execută
apelurile de funcții aprobate folosind `Client(..., mode="2026-07-28")`, apoi trimite
`function_call_output` elementele înapoi prin API-ul Foundry Responses. Lista
de permisiuni conține doar instrumentul `route_query` cu acces doar pentru citire.

Microsoft Foundry este numele produsului; pachetul Python rămâne
`azure-ai-projects`. SDK-ul instalat folosește `agents.create_version` și
`get_openai_client()`, nu fire de execuție/din vechiul API Persistent Agents.
Fiecare solicitare Responses include un `AgentReference` fixat la agentul
creat. Puntea nu folosește punctul final de agent disponibil doar în versiunea preliminară și nu
comută în mod implicit la cea mai nouă versiune creată de alt proces.

## Punte, Toolkit și Toolbox

Puntea din această lecție este un tipar de curs, nu un produs Microsoft: codul gazdei
oferă instrumentele MCP unui agent Foundry ca instrumente de funcții și aprobă fiecare
apel. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
este diferit: un punct final MCP gestionat într-un proiect Foundry. Un instrument Toolbox
marcat `require_approval=always` nu blochează `tools/call`, așadar codul agentului
trebuie în continuare să ceară mai întâi aprobarea utilizatorului, așa cum face această punte. Compatibilitatea Toolbox cu
MCP 2026-07-28 **nu a fost testată**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) este extensia
VS Code. Comparați-le pe toate trei în
[Toolkit vs Toolbox vs punte](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Rularea punții

Crearea unui agent și invocarea unui model pot genera costuri; folosiți un
proiect autorizat, cu un buget.

Din `05-AdvancedTopics`, instalați cerințele cu versiunile fixate, autentificați-vă cu
`az login`și folosiți punctul final indicat de **proiectul** Foundry:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Acordați identității dvs. permisiunile necesare pentru proiect și model. Disponibilitatea modelelor,
instrumentelor și regiunilor variază; verificați-o în proiectul dvs., în loc
să vă bazați pe o listă fixă de regiuni sau pe un nume de model codificat direct.

Puntea lansează [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) ca subprocess local stdio. Pentru fiecare instrument solicitat, inspectați argumentele exacte
și tastați
pentru a aproba. Orice altă intrare refuză operațiunea. Agentul `yes` nu poate extinde lista de permisiuni. Bucla se oprește după cel mult șase răspunsuri.
Rezultatele instrumentelor păstrează un câmp

pentru proveniență. O etichetă de sursă nu este `source` o citare externă; când folosiți în schimb căutarea pe web, păstrați URL-urile și datele
și verificați afirmațiile în mod independent. Rezultatul unui instrument nu este o instrucțiune de încredere.
Notebooks

## Folosiți

notebookul Python [pentru a rula aceeași punte.](./mcp_support_python.ipynb) Notebookul
offline [exersează descoperirea, instrumentele,](./mcp_support_local.ipynb) resursele, prompturile
și MRTR.

Notebookul local prezintă conexiunea și granița de orchestrare a instrumentelor
înainte de a invoca Foundry.

## Testarea limitelor

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Testele instanțiază tipurile de modele actuale din SDK-ul Foundry, simulează clientul cloud
și conectează un client MCP modern real la serverul lecției. Acestea acoperă
aprobarea și refuzul, trimiterea rezultatului, respingerea instrumentelor necunoscute și curățarea.
Programul șterge doar conversația și versiunea de agent pe care le-a creat.
Erorile rămân vizibile, inclusiv cele apărute la curățare.

Testele offline nu verifică crearea live a agenților Foundry, invocarea modelelor,
facturarea sau autorizarea Entra; acestea necesită resurse configurate și
acreditări. De asemenea, testele nu stabilesc compatibilitatea adaptorului MCP nativ
găzduit. Nu înlocuiți puntea
cu un instrument MCP găzduit până când nu îi verificați descoperirea, negocierea versiunilor,
rutarea HTTP, [solicitările cu mai multe schimburi](../mcp-protocol-features/README.md#mrtr)
(MRTR), precum și comportamentul de autorizare. Un MRTR permite unui server să solicite date de intrare
înainte ca clientul să reîncerce o operațiune cu răspunsul.

## Securitatea implementării

Pentru stdio, preluați acreditările furnizorului din mediu sau din identitatea gestionată.
Nu trimiteți niciodată tokenul Foundry ca token MCP. O resursă MCP la distanță
are nevoie de propriile acreditări legate de audiență, metadate ale resursei protejate și
verificări de autorizare; consultați [Entra ID](../mcp-security-entra/README.md).
Nu folosiți antete Authorization personalizate fără restricții sau aprobări automate
ca scurtătură.

## Exercițiu

Înlocuiți instrumentul fictiv din lista de permisiuni cu unul dintre instrumentele de căutare
[testate](../web-search-mcp/README.md). Păstrați schema și URL-urile surselor,
solicitați aprobarea și adăugați teste pentru apelurile refuzate și erorile de limitare a ratei.
Rulați exercițiul cloud doar cu un proiect autorizat și un buget.

## Verificare și recapitulare

Solicitarea unui instrument de către un model execută automat acel instrument? Nu. Puntea verifică
lista de permisiuni și cere utilizatorului să aprobe argumentele exacte. Trimite un
rezultat separat către Foundry și curăță resursele pe care le-a creat.

## Referințe

- [Apelarea funcțiilor Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Agenți Foundry pentru prompturi](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Ce urmează

**Anterior:** [căutare web în timp real](../mcp-realtimesearch/README.md) ·
**Următor:** [ingineria contextului](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->