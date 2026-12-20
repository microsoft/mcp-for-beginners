# Ce este Foundry Toolbox?

**Opțional – necesită cloud.** Această lecție nu face parte din parcursul gratuit pentru începători.

**Nivel:** Intermediar; opțional. **Durată estimată:** 15 minute pentru pașii practici dacă aveți deja un toolbox, 30–45 de minute incluzând
pașii practici dacă aveți deja un toolbox, 30–45 de minute incluzând
lectura. **Cerințe preliminare:** [Crearea unui client](../02-client/README.md),
[Inspectarea și depanarea unui server](../13-mcp-inspector/README.md), și
[Toolkit vs Toolbox vs bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Parcurs opțional:** După [Inspectarea și depanarea unui server](../13-mcp-inspector/README.md);
reveniți la [parcursul de învățare](../README.md#your-learning-path).

> [!WARNING]
> **Necesită Azure (resurse plătite).** Aveți nevoie de un abonament Azure, de un proiect
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> cu un toolbox și de un model implementat. Aceste resurse pot genera costuri cât timp există. Săriți peste această lecție dacă urmați parcursul gratuit pentru începători; nimic din restul cursului nu depinde de ea.
> pentru începători; nimic din restul cursului nu depinde de ea.
> din curs.

<!-- Separate callouts. -->

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Observație despre endpointul găzduit:** Această țintă se aplică codului local și instrumentelor
utilizate în acest curs, nu serviciului găzduit de Microsoft. Această lecție nu certifică ce versiune MCP folosește endpointul Foundry Toolbox găzduit, iar cursul nu a
testat acel endpoint în raport cu
testat acel endpoint în raport cu `2026-07-28`. Înainte să vă bazați pe vreun comportament, verificați `2026-07-28`
comportament, verificați
[documentația Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
și versiunea protocolului negociată efectiv de clientul dvs.; scriptul din
[Scriptul din pasul 3](#step-3-list-tools-with-python) o afișează. Urmăriți progresul în
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Curățarea la final

Această lecție doar citește dintr-un toolbox, deci nu creează resurse. Dacă ați
creat un toolbox sau un proiect doar pentru această lecție, ștergeți-l după aceea, ca să
nu mai plătiți pentru el:

1. Ștergeți tokenul de acces din shell (consultați [Pasul 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` în PowerShell sau `unset TOKEN` în bash.
2. Ștergeți toolboxul cu
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 sau o versiune ulterioară, cu extensia `microsoft.foundry` extensia), sau ștergeți-l
   din fila Toolboxes din Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   După ce ștergeți un toolbox, endpointul său nu va mai funcționa.
3. Dacă ați creat un grup de resurse doar pentru această lecție, ștergeți grupul de resurse
   în portalul Azure sau rulați `azd down` din dosarul proiectului care
   l-a creat. `azd down` șterge definitiv tot ce se află în acel grup de resurse
   grup de resurse, așadar nu rulați comanda pentru un proiect partajat sau existent. Consultați
   [Curățarea resurselor](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Ce veți învăța

La finalul acestei lecții, veți putea:

- Să explicați ce este un toolbox Foundry și ce tipuri de instrumente poate grupa.
- Să descrieți cum se conectează agenții la un toolbox.
- Să vă autentificați cu Microsoft Entra ID și să listați instrumentele unui toolbox cu MCP Inspector
  și cu un client MCP Python.
- Să explicați de ce `require_approval=always` nu oprește de unul singur apelarea unui instrument.

## Toolkit, Toolbox și bridge sunt lucruri diferite

**Foundry Toolkit** este o extensie pentru VS Code. **Foundry Toolbox** este un endpoint MCP gestionat
într-un proiect Foundry; despre acesta este vorba în această lecție. În schimb,
**MCP bridge** din [lecția 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
este un model de curs în care propriul cod transmite instrumente MCP unui agent. Consultați
Consultați [tabelul comparativ](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) și
glosarul [glosarul](../../00-Introduction/glossary.md#foundry-toolbox).

## Ce este un toolbox?

Un [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
este un set selectat de instrumente pe care Foundry îl expune printr-un **singur endpoint compatibil cu MCP
endpoint**. Îl creați o dată într-un proiect Foundry, iar orice agent sau client MCP
cu acces poate să-i descopere instrumentele și să le folosească. Datele de autentificare pentru fiecare instrument se află
în conexiunile proiectului, nu în codul agentului dvs.

Fiecare modificare a unui toolbox creează o **versiune imuabilă**. Prima versiune
devine `default_version`; versiunile ulterioare trebuie promovate înainte ca agenții
să le poată vedea.

### Tipuri de instrumente care pot fi grupate într-un toolbox

Conform [listei instrumentelor acceptate](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
un toolbox poate combina:

- [servere MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  inclusiv [servere MCP gestionate, bazate pe spații de nume pentru conectori](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Previzualizare**)
- [instrumente OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [instrumente agent-la-agent (A2A) instrumente](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Căutare web](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), interpret de cod, căutare de fișiere, browser
  automatizare, Fabric IQ, Work IQ și instrumentul de mementouri
- [Căutare de instrumente](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  care adaugă `tool_search` și `call_tool` ajutoare pentru toolboxuri mari
- [Competențe](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Previzualizare**)

Unele instrumente pentru agenți nu pot fi incluse într-un toolbox, inclusiv
[apelarea funcțiilor](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Nu toate tipurile de instrumente sunt disponibile în fiecare regiune sau cu fiecare model.

## Cum se conectează un toolbox la agenți

Toolboxul este un server MCP accesat prin Streamable HTTP. Apelanții trimit un
token bearer Microsoft Entra pentru domeniul de aplicare `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Descriere text:* un agent sau un client MCP trimite solicitări MCP cu un token Entra către un singur endpoint de toolbox. Toolboxul transmite fiecare apel către serverul MCP, instrumentul OpenAPI, agentul A2A sau instrumentul încorporat corespunzător, folosind datele de autentificare
stocate în conexiunile proiectului.
stocate în conexiunile proiectului.
stocate în conexiunile proiectului.

Modalități obișnuite de conectare:

- **Agenți găzduiți** cu integrările întreținute de Microsoft pentru
  [Python și .NET](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (consultați [agenții găzduiți](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** cu [Utilizarea Foundry Toolbox cu LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Orice client MCP**, precum MCP Inspector sau clientul Python din această lecție, pentru a verifica ce instrumente expune un toolbox.
  lecție, pentru a verifica ce instrumente expune un toolbox.

Un toolbox are două [modele de endpoint](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Rol | Endpoint | Utilizare |
| --- | --- | --- |
| Consumator | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Conectați agenți; furnizează întotdeauna `default_version` |
| Dezvoltator | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Testați o anumită versiune înainte de a o promova |

`{project_endpoint}` arată astfel
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Aprobarea este responsabilitatea agentului

Un toolbox poate marca un instrument ca `require_approval=always`. Endpointul **nu
blochează** `tools/call` apelarea acelui instrument: un agent îl poate apela în continuare fără să întrebe pe nimeni. Codul agentului dvs. trebuie să afișeze utilizatorului numele și argumentele instrumentului, să aștepte un răspuns afirmativ și abia apoi să efectueze apelul. Doar o solicitare de sistem
fie întrebat. Codul agentului dvs. trebuie să afișeze utilizatorului numele și argumentele instrumentului, să aștepte un răspuns afirmativ și abia apoi să efectueze apelul. Doar o solicitare de sistem
nu impune această regulă. Consultați
nu impune această regulă. Consultați
[Aplicarea aprobării pentru instrumente](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
îndrumările privind aprobarea din [Adăugarea unui LLM la client](../03-llm-client/README.md),
și aprobarea cu tipuri din`yes` și aprobarea cu tipuri din
[lecția 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Listarea instrumentelor nu le execută. Exemplele din această lecție doar listează instrumente.

## Înainte de a începe

Aveți nevoie de:

- Un proiect Foundry existent, care are deja un toolbox. Pentru a crea unul, urmați
  [Crearea și gestionarea unui toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  sau [ghidul de pornire rapidă pentru toolboxuri](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Rolul **Foundry User** pentru proiect
  ([cerințe preliminare](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- CLI-ul [Azure](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  cu autentificare efectuată `az login` în entitatea găzduită care deține proiectul.
- Node.js 26.14.0 LTS pentru MCP Inspector și Python 3.13 pentru clientul Python.

### Obțineți endpointul toolboxului

Utilizați endpointul **pentru consumatori** . Alegeți una dintre variante:

- În VS Code, selectați **Foundry Toolkit** din bara de activități. În secțiunea
  **Resursele mele**, extindeți proiectul, apoi **Instrumente**. În fila **Toolboxes**
  copiați valoarea din coloana **URL endpoint** .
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

## Pasul 1: Autentificați-vă și obțineți un token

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
> Tratați tokenul ca pe o parolă. Nu îl afișați, nu îl partajați și nu îl includeți într-un commit.
> Tokenurile introduse pe linia de comandă pot ajunge în istoricul shellului sau în listele de procese
> de procese, așadar ștergeți variabila când terminați (consultați
> [Curățarea](#clean-up-when-you-finish)).

## Pasul 2: Listați instrumentele cu MCP Inspector

Rulați versiunea fixată a CLI-ului Inspector pentru toolbox. Acesta trimite `tools/list` și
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
pentru instrumentele toolboxului, o valoare `_meta.tool_configuration.require_approval` valoare. Inspector
Inspector redactează antetele sensibile atunci când le afișează. Pentru mai multe opțiuni Inspector, consultați
opțiuni Inspector, consultați [Inspectarea și depanarea unui server](../13-mcp-inspector/README.md).

## Pasul 3: Listați instrumentele cu Python

Scriptul [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) se autentifică folosind
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
care reutilizează sesiunea dvs. `az login` Se conectează la toolbox, listează fiecare instrument
și afișează numele, setarea de aprobare și descrierea fiecărui instrument. Nu apelează niciodată un instrument și nu afișează niciodată tokenul.
și nu afișează niciodată tokenul.

Din dosarul `16-foundry-toolbox/python` :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Scriptul citește `TOOLBOX_ENDPOINT` din mediu. Alternativ, puteți copia
`.env.example` în `.env` și lipi endpointul acolo; `.env` este ignorat de
Git. Dacă lipsește variabila, scriptul se oprește înainte de autentificare.

Nucleul scriptului trimite tokenul într-un antet și solicită lista instrumentelor:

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

`mode="auto"` permite clientului să revină la vechiul protocol de negociere a conexiunii atunci când
un server are nevoie de acesta. Scriptul afișează versiunea de protocol negociată efectiv de client, astfel încât să puteți vedea ce a folosit toolboxul.
astfel încât să puteți vedea ce a folosit toolboxul.

Exemplu de rezultat (doar cu titlu ilustrativ; numele, versiunea și descrierile instrumentelor dvs.
vor fi diferite):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Dacă `send_email` ar fi folosit de un agent, codul agentului ar trebui să întrebe
utilizatorul înainte de a-l apela.

## Alte limbaje

Microsoft întreține integrări pentru toolboxuri doar pentru **Python și .NET** așadar această
lecție nu include exemple pentru TypeScript, Java sau Rust. Pentru a apela un toolbox din
alt limbaj, ați folosi un client MCP Streamable HTTP obișnuit, ați obține propriul
token Entra pentru `https://ai.azure.com/.default`și ați implementa singur contractul de execuție pentru agenți găzduiți
contractul de execuție pentru agenți găzduiți
([Utilizarea unui toolbox cu un agent găzduit](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Sunt planificate exemple pentru alte limbaje, de îndată ce acestea vor putea fi prezentate fără
cod personalizat pentru autentificare.

## Depanare

| Simptom | Ce trebuie verificat |
| --- | --- |
| HTTP 401 | Tokenul a expirat sau a folosit domeniul de aplicare greșit. Obțineți un token nou pentru `https://ai.azure.com/.default`. |
| HTTP 403 | Există două verificări de acces: identitatea dvs. care apelează toolboxul și toolboxul care apelează fiecare instrument din aval. Verificați mai întâi proiectul, versiunea și rolul dvs.; consultați [Autentificarea Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Niciun instrument sau mai puține decât vă așteptați | Verificați numele toolboxului și dacă versiunea implicită conține instrumentele. Pentru instrumentele MCP, A2A sau OpenAPI, verificați conexiunile și permisiunile acestora. Este posibil ca instrumentele încorporate să fie încă în curs de provisionare; așteptați câteva secunde și reîncercați. |
| Instrumentele unei versiuni noi nu apar | Endpointul pentru consumatori servește doar versiunea implicită. [Promovați versiunea](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), sau testați-o cu endpointul pentru dezvoltatori. |
| Altceva | Urmați [Depanați](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) și [diagnosticați problemele de descoperire](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Nu includeți niciodată tokenuri în solicitările de asistență. |

## Verificați-vă cunoștințele

1. Care este endpointul MCP administrat: Foundry Toolkit sau Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit este extensia pentru VS Code.*
2. Un instrument este marcat `require_approval=always`. Va refuza toolboxul un
   `tools/call` pe care nimeni nu l-a aprobat? *Nu. Codul agentului trebuie să îi ceară utilizatorului
   mai întâi.*
3. De ce să folosiți endpointul pentru consumatori în agenți? *Servește întotdeauna în mod implicit
   versiunea, astfel încât să puteți promova o versiune nouă fără a modifica codul agentului.*

## Rezumat și pasul următor

O casetă de instrumente Foundry reunește multe tipuri de instrumente în spatele unui singur endpoint MCP, autentificat
cu Microsoft Entra ID. Ați enumerat instrumentele sale folosind Inspector și Python
fără a rula niciunul dintre ele. Nu uitați să [curățați](#clean-up-when-you-finish),
apoi să reveniți la [parcursul de învățare](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->