# Conectarea agenților Microsoft Foundry la MCP actual

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, și `openai` **3.44.0**, fixate în
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, fără configurare, descărcări,
și pregătirea resurselor cloud. Parcurgeți [Modulul 09](../../09-CaseStudy/README.md)
și [lecția Entra din etapa 3](../mcp-security-entra/README.md). Testele offline
nu necesită un proiect Foundry; puntea live, da.
Controlul accesului bazat pe roluri (RBAC) acordă permisiuni prin roluri atribuite.

## Obiective de învățare

- Descoperiți un server MCP real și puneți instrumentele sale la dispoziția unui agent Foundry.
- Configurați un endpoint de proiect și o implementare de model existentă.
- Direcționați apelurile de funcții ale agentului printr-un client MCP oficial, cu versiune fixată.
- Solicitați aprobarea, păstrați datele sursă și semnalați eșecurile instrumentelor.
- Curățați conversațiile și versiunile de agent create de aplicație.

## De ce să folosiți o punte pe partea gazdă

Acest exemplu folosește **instrumente de funcții Foundry plus clientul MCP oficial**
pentru a orchestra instrumentele, a solicita aprobarea și a gestiona răspunsurile. Nu
presupune că un conector MCP nativ găzduit acceptă revizia țintă.

Această [punte](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) creează un `PromptAgentDefinition` cu
`FunctionTool` scheme descoperite de pe serverul MCP. Gazda locală execută
apeluri de funcții aprobate folosind `Client(..., mode="2026-07-28")`, apoi trimite
`function_call_output` elementele înapoi prin API-ul Foundry Responses. Lista de
permisiuni conține doar instrumentul `route_query` cu acces doar pentru citire.

Microsoft Foundry este numele produsului; pachetul Python rămâne
`azure-ai-projects`. SDK-ul instalat folosește `agents.create_version` și
`get_openai_client()`, nu threads/și runs din vechiul API Persistent Agents.
Fiecare solicitare Responses include o `AgentReference` fixată la versiunea
creată. Puntea nu folosește endpointul de agent disponibil doar în versiunea preliminară și nu
comută în tăcere la cea mai nouă versiune creată de alt proces.

## Punte, Toolkit sau Toolbox

Puntea din această lecție este un tipar de curs, nu un produs Microsoft: codul gazdei
pune la dispoziția unui agent Foundry instrumente MCP sub formă de instrumente de funcții și aprobă fiecare
apel. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
este diferit: un endpoint MCP gestionat într-un proiect Foundry. Un instrument Toolbox
marcat cu `require_approval=always` nu blochează `tools/call`, așadar codul agentului
trebuie totuși să ceară mai întâi aprobarea utilizatorului, așa cum face această punte. Compatibilitatea Toolbox cu
MCP 2026-07-28 **nu a fost testată**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) este extensia
VS Code. Comparați-le pe toate trei în
[Toolkit vs Toolbox vs punte](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Rularea punții

Crearea unui agent și invocarea unui model pot genera costuri; folosiți un
proiect autorizat, cu buget.

Din `05-AdvancedTopics`, instalați cerințele cu versiunile fixate, autentificați-vă cu
`az login`și folosiți endpointul indicat de **proiectul** Foundry:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Acordați identității dvs. permisiunile necesare pentru proiect și model. Disponibilitatea modelelor,
instrumentelor și regiunilor variază; verificați-o în proiectul dvs., în loc
să vă bazați pe o listă fixă de regiuni sau pe un nume de model hardcodat.

Puntea lansează [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) ca
subproces local stdio. Pentru fiecare instrument solicitat, inspectați argumentele exacte
și tastați `yes` pentru a aproba. Orice altă intrare respinge operațiunea. Agentul
nu poate extinde lista de permisiuni. Bucla se oprește după cel mult șase răspunsuri.

Rezultatele instrumentelor păstrează un câmp `source` pentru proveniență. O etichetă de sursă nu este
o citare externă; când folosiți în schimb căutarea web, păstrați URL-urile și datele
și verificați independent afirmațiile. Rezultatul unui instrument nu este o instrucțiune de încredere.

## Notebooks

Folosiți [notebookul Python](./mcp_support_python.ipynb) pentru a rula aceeași punte.
Notebookul [offline](./mcp_support_local.ipynb) exersează descoperirea, instrumentele,
resursele, prompturile și MRTR fără acreditări Azure.

Notebookul local prezintă conexiunea și limita de orchestrare a instrumentelor
înainte să invocați Foundry.

## Testarea limitelor

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Testele instanțiază tipuri de modele din SDK-ul Foundry actual, simulează clientul cloud
și conectează un client MCP modern real la serverul lecției. Acestea acoperă
aprobarea și respingerea, trimiterea rezultatelor, respingerea instrumentelor necunoscute și curățarea.
Programul șterge doar conversația și versiunea de agent pe care le-a creat.
Erorile rămân vizibile, inclusiv cele apărute în timpul curățării.

Testele offline nu verifică crearea live a agenților Foundry, invocarea modelelor,
facturarea sau autorizarea Entra; acestea necesită resurse și
acreditări configurate. De asemenea, testele nu stabilesc compatibilitatea adaptoarelor MCP native
găzduite. Nu înlocuiți puntea
cu un instrument MCP găzduit până când nu îi verificați descoperirea, negocierea versiunii,
rutarea HTTP, [solicitările cu mai multe runde](../mcp-protocol-features/README.md#mrtr)
(MRTR), precum și comportamentul de autorizare. Un MRTR permite unui server să solicite date de intrare
înainte ca clientul să reîncerce o operațiune cu răspunsul primit.

## Securitatea implementării

Pentru stdio, preluați acreditările furnizorului din mediu sau din identitatea gestionată.
Nu trimiteți tokenul Foundry ca token MCP. O resursă MCP la distanță
are nevoie de propriile acreditări legate de audiență, metadate privind resursele protejate și
verificări de autorizare; consultați [Entra ID](../mcp-security-entra/README.md).
Nu folosiți antete Authorization personalizate nerestricționate sau aprobări automate
ca soluție rapidă.

## Exercițiu

Înlocuiți instrumentul fictiv din lista de permisiuni cu unul dintre instrumentele de căutare
[testate](../web-search-mcp/README.md). Păstrați schema și URL-urile sursei,
solicitați aprobarea și adăugați teste pentru apelurile respinse și erorile de limitare a ratei.
Rulați exercițiul cloud doar cu un proiect autorizat și cu buget.

## Verificare și recapitulare

Solicitarea unui instrument de către un model îl execută automat? Nu. Puntea verifică
lista de permisiuni și îi cere utilizatorului să aprobe argumentele exacte. Trimite un
rezultat separat înapoi către Foundry și curăță resursele pe care le-a creat.

## Referințe

- [Apelarea funcțiilor Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Agenți Foundry bazați pe prompturi](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [SDK Python v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Ce urmează

**Anterior:** [căutare web în timp real](../mcp-realtimesearch/README.md) ·
**Următor:** [ingineria contextului](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->