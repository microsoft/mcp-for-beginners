# Ce este Foundry Toolbox?

**Opțional – necesită cloud.** Această lecție nu face parte din parcursul gratuit pentru începători.

**Nivel:** Intermediar; opțional. **Estimare de planificare:** 15 minute pentru
pașii practici dacă aveți deja un toolbox, 30–45 de minute incluzând
lectura. **Condiție prealabilă:** [Crearea unui client](../02-client/README.md),
[Inspectarea și depanarea unui server](../13-mcp-inspector/README.md), și
[Toolkit vs Toolbox vs bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Parcurs opțional:** După [Inspectarea și depanarea unui server](../13-mcp-inspector/README.md);
apoi reveniți la [parcursul de învățare](../README.md#your-learning-path).

> [!WARNING]
> **Necesită Azure (resurse contra cost).** Aveți nevoie de un abonament Azure, de un proiect
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> cu un toolbox și un model implementat. Aceste resurse pot genera costuri
> cât timp există. Omiteți această lecție dacă parcurgeți cursul gratuit pentru începători;
> nimic din ce urmează în curs nu depinde de ea.

<!-- Separate callouts. -->

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Precizare privind endpointul găzduit:** Această țintă se aplică codului local și instrumentelor
din acest curs, nu serviciului găzduit de Microsoft. Această lecție nu confirmă ce revizie MCP
utilizează endpointul Foundry Toolbox găzduit, iar cursul nu a
testat endpointul respectiv față de `2026-07-28`. Înainte să vă bazați pe vreun `2026-07-28`
comportament, consultați
[documentația Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
și versiunea protocolului negociată efectiv de clientul dvs.; scriptul
[Pasul 3](#step-3-list-tools-with-python) o afișează. Urmăriți progresul în
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Curățarea resurselor la final

Această lecție doar citește dintr-un toolbox, deci nu creează resurse. Dacă ați
creat un toolbox sau un proiect doar pentru această lecție, ștergeți-l după aceea, ca să
nu mai plătiți pentru el:

1. Ștergeți tokenul de acces din shell (consultați [Pasul 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` în PowerShell sau `unset TOKEN` în bash.
2. Ștergeți toolbox-ul cu
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` versiunea 1.25 sau o versiune ulterioară, cu extensia `microsoft.foundry` instalată), sau ștergeți-l
   din fila Toolboxes din Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   După ștergerea unui toolbox, endpointul acestuia nu mai funcționează.
3. Dacă ați creat un grup de resurse doar pentru această lecție, ștergeți grupul de resurse
   din portalul Azure sau rulați `azd down` din dosarul proiectului care
   l-a creat. `azd down` șterge definitiv tot ce se află în acel grup de resurse,
   așadar nu rulați comanda pentru un proiect partajat sau existent. Consultați
   [Curățarea resurselor](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Ce veți învăța

La finalul acestei lecții, veți putea:

- Să explicați ce este un Foundry toolbox și ce tipuri de instrumente poate grupa.
- Să descrieți cum se conectează agenții la un toolbox.
- Să vă conectați cu Microsoft Entra ID și să listați instrumentele unui toolbox cu MCP Inspector
  și cu un client MCP pentru Python.
- Să explicați de ce `require_approval=always` nu oprește de la sine un apel de instrument.

## Toolkit, Toolbox și bridge sunt lucruri diferite

**Foundry Toolkit** este o extensie pentru VS Code. **Foundry Toolbox** este un endpoint
MCP gestionat într-un proiect Foundry; despre acesta este vorba în această lecție. Elementul
**MCP bridge** din [lecția 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
este un model de curs în care propriul cod transmite instrumentele MCP unui agent. Consultați
tabelul [comparativ](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) și
glosarul [glosarul](../../00-Introduction/glossary.md#foundry-toolbox).

## Ce este un toolbox?

Un [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
este un set selecționat de instrumente pe care Foundry îl expune printr-un **singur endpoint compatibil cu MCP
endpoint**. Îl creați o singură dată într-un proiect Foundry, iar orice agent sau client MCP
cu acces îl poate descoperi și îi poate utiliza instrumentele. Acreditările fiecărui instrument se află
în conexiunile proiectului, nu în codul agentului.

Fiecare modificare a unui toolbox creează o versiune **imutabilă**. Prima versiune
devine cea `default_version`activă; versiunile ulterioare trebuie promovate înainte ca agenții
să le poată vedea.

### Tipuri de instrumente care pot fi grupate într-un toolbox

Conform listei [de instrumente acceptate](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
un toolbox poate combina:

- [servere MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  inclusiv [servere MCP gestionate, bazate pe spații de nume ale conectorilor](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Previzualizare**)
- [instrumente OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Agent-to-agent (A2A) instrumente](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Căutare pe web](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), interpret de cod, căutare de fișiere, browser
  automatizare, Fabric IQ, Work IQ și instrumentul de mementouri
- [Căutarea instrumentelor](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  care adaugă `tool_search` și `call_tool` funcții auxiliare pentru toolbox-uri mari
- [Competențe](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Previzualizare**)

Unele instrumente pentru agenți nu pot fi incluse într-un toolbox, inclusiv
[apelarea funcțiilor](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Nu toate tipurile de instrumente sunt disponibile în fiecare regiune sau cu fiecare model.

## Cum se conectează un toolbox la agenți

Toolbox-ul este un server MCP accesat prin Streamable HTTP. Apelanții trimit un
token bearer Microsoft Entra pentru domeniul de aplicare `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Descriere text alternativă:* un agent sau un client MCP trimite solicitări MCP cu un token
Entra către un singur endpoint de toolbox. Toolbox-ul redirecționează fiecare apel către serverul
MCP, instrumentul OpenAPI, agentul A2A sau instrumentul încorporat corespunzător, folosind acreditările
stocate în conexiunile proiectului.

Modalități obișnuite de conectare:

- **Agenți găzduiți** cu integrările
  [Python și .NET întreținute de Microsoft](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (consultați [agenții găzduiți](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** cu [Utilizarea Foundry Toolbox cu LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Orice client MCP**, precum MCP Inspector sau clientul Python din această
  lecție, pentru a verifica ce instrumente expune un toolbox.

Un toolbox are două [modele de endpoint](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Rol | Endpoint | Utilizare |
| --- | --- | --- |
| Consumator | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Conectează agenți; oferă întotdeauna `default_version` |
| Dezvoltator | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Testează o anumită versiune înainte de a o promova |

`{project_endpoint}` arată astfel
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Aprobarea ține de agentul dvs.

Un toolbox poate marca un instrument ca necesitând `require_approval=always`. Endpointul **nu
blochează apelul** `tools/call` pentru acel instrument: un agent îl poate totuși apela fără să i se ceară acordul cuiva. Codul agentului
trebuie să afișeze utilizatorului numele instrumentului și argumentele,
să aștepte un răspuns afirmativ și abia apoi să efectueze apelul. Doar o solicitare de sistem
nu impune acest lucru. Consultați
[Aplicarea aprobării instrumentelor](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
recomandările privind aprobarea din [Adăugarea unui LLM la client](../03-llm-client/README.md),
și aprobarea tipizată din`yes` lecția
[5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Listarea instrumentelor nu le execută. Exemplele din această lecție doar listează instrumente.

## Înainte de a începe

Aveți nevoie de:

- Un proiect Foundry existent, care are deja un toolbox. Pentru a crea unul, urmați
  [Crearea și gestionarea unui toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  sau [ghidul de pornire rapidă pentru toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Rolul **Foundry User** în proiect
  ([condiții prealabile](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Azure CLI [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  cu o sesiune autentificată `az login` în tenantul care deține proiectul.
- Node.js 26.14.0 LTS pentru MCP Inspector și Python 3.13 pentru clientul Python.

### Obținerea endpointului toolbox-ului

Folosiți endpointul **pentru consumatori** . Alegeți una dintre variante:

- În VS Code, selectați **Foundry Toolkit** din bara de activități. În secțiunea
  **My Resources**, extindeți proiectul, apoi **Tools**. În fila **Toolboxes**
  , copiați valoarea din coloana **Endpoint URL** .
- Sau rulați `azd ai toolbox show <toolbox-name>` și construiți URL-ul folosind modelul
  pentru consumatori de mai sus.

Stocați-l într-o variabilă de mediu. În PowerShell:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

În bash:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Pasul 1: Conectați-vă și obțineți un token

Inspector are nevoie de un token bearer. Obțineți un token Entra cu durată scurtă pentru Foundry și
păstrați-l într-o variabilă de mediu. Nu includeți niciodată un token în URL.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Tratați tokenul ca pe o parolă. Nu îl afișați, nu îl partajați și nu îl salvați în sistemul de control al versiunilor.
> Tokenurile introduse în linia de comandă pot ajunge în istoricul shell-ului sau în lista
> de procese, așadar ștergeți variabila când ați terminat; (consultați
> [Curățarea resurselor](#clean-up-when-you-finish)).

## Pasul 2: Listați instrumentele cu MCP Inspector

Rulați CLI-ul Inspector cu versiunea fixată împotriva toolbox-ului. Acesta trimite `tools/list` și
afișează rezultatul.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

Fiecare instrument din rezultat are un `name`, un `description`, un `inputSchema`și,
pentru instrumentele toolbox-ului, o valoare `_meta.tool_configuration.require_approval` .
Inspector redactează antetele sensibile când le afișează. Pentru mai multe opțiuni Inspector,
consultați [Inspectarea și depanarea unui server](../13-mcp-inspector/README.md).

## Pasul 3: Listați instrumentele cu Python

Scriptul [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) se autentifică folosind
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
, care reutilizează sesiunea dvs. Se conectează la toolbox, listează fiecare `az login` instrument și afișează numele, setarea de aprobare și descrierea fiecăruia. Nu
apelează niciun instrument și nu afișează tokenul.
din

dosarul `16-foundry-toolbox/python` :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Scriptul citește `TOOLBOX_ENDPOINT` din mediul de execuție. În schimb, puteți copia
`.env.example` în `.env` și lipi endpointul acolo; `.env` este ignorat de
Git. Dacă lipsește variabila, scriptul se oprește înainte de autentificare.

Partea esențială a scriptului trimite tokenul în antet și solicită lista de instrumente:

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` permite clientului să revină la mecanismul de stabilire a conexiunii mai vechi atunci când
serverul are nevoie de acesta. Scriptul afișează versiunea protocolului negociată efectiv de client,
astfel încât să puteți vedea ce versiune a folosit toolbox-ul.

Exemplu de rezultat (doar cu titlu ilustrativ; numele, versiunea și descrierile instrumentelor dvs.
vor fi diferite):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Dacă `send_email` ar fi utilizat de un agent, codul agentului ar trebui să solicite
acordul utilizatorului înainte de a-l apela.

## Alte limbaje

Microsoft întreține integrări pentru toolbox doar pentru **Python și .NET** , așadar această
lecție nu include exemple pentru TypeScript, Java sau Rust. Pentru a apela un toolbox din
alt limbaj, ar trebui să folosiți un client MCP Streamable HTTP obișnuit, să obțineți propriul
token Entra pentru `https://ai.azure.com/.default`și să implementați singuri contractul de execuție
pentru agenții găzduiți
([Utilizarea unui toolbox cu un agent găzduit](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Sunt planificate exemple pentru alte limbaje, odată ce acest lucru va putea fi demonstrat fără
cod personalizat de autentificare.

## Depanare

| Simptom | Ce trebuie verificat |
| --- | --- |
| HTTP 401 | Tokenul a expirat sau are un domeniu de aplicare greșit. Obțineți un token nou pentru `https://ai.azure.com/.default`. |
| HTTP 403 | Există două verificări ale accesului: identitatea dvs. care apelează toolbox-ul și toolbox-ul care apelează fiecare instrument din aval. Verificați mai întâi proiectul, versiunea și rolul dvs.; consultați [Autentificarea Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Nu apar instrumente sau sunt mai puține decât vă așteptați | Verificați numele toolbox-ului și dacă versiunea implicită conține instrumentele respective. Pentru instrumentele MCP, A2A sau OpenAPI, verificați conexiunile și permisiunile. Este posibil ca instrumentele încorporate să fie încă în curs de furnizare; așteptați câteva secunde și încercați din nou. |
| Instrumentele unei versiuni noi nu apar | Endpointul pentru consumatori servește doar versiunea implicită. [Promovați versiunea](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), sau testați-o cu endpointul pentru dezvoltatori. |
| Altceva | Urmați [Depanați](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) și [Diagnosticați problemele de descoperire](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Nu includeți niciodată tokenuri în solicitările de asistență. |

## Verificați dacă ați înțeles

1. Care este endpointul MCP gestionat: Foundry Toolkit sau Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit este extensia pentru VS Code.*
2. Un instrument este marcat `require_approval=always`. Va refuza toolbox-ul un
   `tools/call` pe care nimeni nu l-a aprobat? *Nu. Codul agentului trebuie să-i ceară utilizatorului
   mai întâi.*
3. De ce să folosiți endpointul pentru consumatori în agenți? *Acesta servește întotdeauna versiunea implicită
   , astfel încât să puteți promova o versiune nouă fără să schimbați codul agentului.*

## Rezumat și pasul următor

Un Foundry toolbox reunește multe tipuri de instrumente în spatele unui singur endpoint MCP, conectat
cu Microsoft Entra ID. Ați enumerat instrumentele sale cu Inspector și Python
fără să rulați vreunul dintre ele. Nu uitați să [curățați](#clean-up-when-you-finish),
apoi reveniți la [traseul de învățare](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->