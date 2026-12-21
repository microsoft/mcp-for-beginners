# Co je Foundry Toolbox?

**Volitelné – vyžaduje cloud.** Tato lekce nepatří do bezplatné úvodní části.

**Úroveň:** Středně pokročilá; volitelné. **Odhadovaný čas:** 15 minut na
praktické kroky, pokud už máte toolbox, 30–45 minut včetně
četby. **Předpoklady:** [Vytvořit klienta](../02-client/README.md),
[Zkontrolovat a ladit server](../13-mcp-inspector/README.md)a
[Toolkit vs. Toolbox vs. bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Volitelná cesta:** Po lekci [Zkontrolovat a ladit server](../13-mcp-inspector/README.md);
se vraťte do [výukové cesty](../README.md#your-learning-path).

> [!WARNING]
> **Vyžaduje Azure (placené prostředky).** Potřebujete předplatné Azure,
> [projekt Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> s toolboxem a nasazeným modelem. Tyto prostředky mohou být zpoplatněné po dobu, kdy existují. Pokud postupujete bezplatnou úvodní
> částí, tuto lekci přeskočte; nic dalšího v kurzu na ní nezávisí.
> Nic dalšího v kurzu na ní nezávisí.

<!-- Separate callouts. -->

> Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poznámka k hostovanému koncovému bodu:** Tento cíl platí pro místní kód a
nástroje tohoto kurzu, nikoli pro hostovanou službu Microsoftu. Tato lekce nepotvrzuje, kterou revizi MCP používá hostovaný koncový bod Foundry Toolbox, a kurz tento koncový bod
netestoval vůči
. Než se spolehnete na jakékoli `2026-07-28`chování, ověřte si `2026-07-28`
dokumentaci Foundry Toolbox
[a verzi protokolu, kterou váš klient skutečně vyjedná; skript](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
pro krok 3
[ji vypíše. Průběh sledujte v](#step-3-list-tools-with-python) .
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Po dokončení proveďte úklid

Tato lekce pouze čte z toolboxu, takže nevytváří žádné prostředky. Pokud jste si
kvůli této lekci vytvořili toolbox nebo projekt, poté je odstraňte, abyste za ně
přestali platit:

1. Vymažte přístupový token ze svého prostředí shellu (viz [krok 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` v PowerShellu nebo `unset TOKEN` v bashe.
2. Odstraňte toolbox pomocí
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` verze 1.25 nebo novější s rozšířením `microsoft.foundry` rozšíření), nebo jej odstraňte
   na kartě Toolboxes v Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Po odstranění toolboxu přestane jeho koncový bod fungovat.
3. Pokud jste vytvořili skupinu prostředků pouze pro tuto lekci, odstraňte ji na
   portálu Azure nebo spusťte `azd down` ze složky projektu, která ji
   vytvořila. `azd down` Tím se trvale odstraní vše v dané skupině
   prostředků, proto tento příkaz nespouštějte pro sdílený ani existující projekt. Viz
   [Úklid prostředků](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Co se naučíte

Na konci této lekce budete umět:

- Vysvětlit, co je Foundry toolbox a které typy nástrojů může sdružovat.
- Popsat, jak se agenti připojují k toolboxu.
- Přihlásit se pomocí Microsoft Entra ID a vypsat nástroje toolboxu pomocí MCP Inspectoru
  a klienta MCP v Pythonu.
- Vysvětlit, proč `require_approval=always` samo o sobě nezastaví volání nástroje.

## Toolkit, Toolbox a bridge jsou různé věci

**Foundry Toolkit** je rozšíření pro VS Code. **Foundry Toolbox** je spravovaný
koncový bod MCP v projektu Foundry; právě tomu se věnuje tato lekce. Naproti tomu
**MCP bridge** v [lekci 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
je vzor používaný v kurzu, kdy váš vlastní kód předává nástroje MCP agentovi. Viz
srovnávací [tabulka](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) a
glosář [pojmů](../../00-Introduction/glossary.md#foundry-toolbox).

## Co je toolbox?

Toolbox [Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
je pečlivě vybraná sada nástrojů, kterou Foundry zpřístupňuje prostřednictvím **jednoho koncového bodu kompatibilního s
MCP**. Vytvoříte ho jednou v projektu Foundry a každý agent nebo klient MCP s přístupem může jeho nástroje vyhledávat a používat. Přihlašovací údaje pro jednotlivé nástroje jsou uložené
v připojeních projektu, nikoli v kódu vašeho agenta.
Přihlašovací údaje pro jednotlivé nástroje jsou uložené v připojeních projektu, nikoli v kódu vašeho agenta.

Každá změna toolboxu vytvoří neměnnou **verzi**. První verze
se stane `default_version`; pozdější verze je nutné povýšit, než je agenti
uvidí.

### Typy nástrojů, které může toolbox sdružovat

Podle [seznamu podporovaných nástrojů](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
může jeden toolbox kombinovat:

- [servery MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  včetně [spravovaných serverů MCP využívajících obory názvů konektorů](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Preview**)
- [nástrojů OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [nástrojů (Agent-to-agent) A2A](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Vyhledávání na webu](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), interpret kódu, vyhledávání v souborech, prohlížeč
  a automatizaci, Fabric IQ, Work IQ a nástroj pro připomenutí
- [Vyhledávání nástrojů](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  které přidává `tool_search` a `call_tool` pomocné nástroje pro rozsáhlé toolboxy
- [Dovednosti](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Preview**)

Některé nástroje agenta nelze do toolboxu zařadit, například
[volání funkcí](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Ne každý typ nástroje je dostupný v každé oblasti nebo s každým modelem.

## Jak se toolbox připojuje k agentům

Toolbox je server MCP, ke kterému se přistupuje přes Streamable HTTP. Volající odesílají
nosný token Microsoft Entra pro obor `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Textová alternativa:* agent nebo klient MCP odesílá požadavky MCP s tokenem Entra na jediný koncový bod toolboxu. Toolbox předává jednotlivá volání odpovídajícímu
serveru MCP, nástroji OpenAPI, agentovi A2A nebo vestavěnému nástroji a používá přitom přihlašovací údaje
uložené v připojeních projektu.
uložené v připojeních projektu.

Běžné způsoby připojení:

- **Hostovaní agenti** s integracemi pro Python a .NET, které spravuje Microsoft
  [integrace pro Python a .NET](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (viz [hostovaní agenti](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** s [Použití Foundry Toolbox s LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Libovolný klient MCP**, například MCP Inspector nebo klient Python z této
  lekce, který ověřuje, jaké nástroje toolbox zpřístupňuje.

Toolbox má dva typy [koncových bodů](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Role | Koncový bod | Použití |
| --- | --- | --- |
| Uživatel | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Připojování agentů; vždy poskytuje `default_version` |
| Vývojář | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Testování konkrétní verze před jejím povýšením |

`{project_endpoint}` vypadá takto
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Za schválení odpovídá váš agent

Toolbox může nástroj označit jako `require_approval=always`. Koncový bod **ne
blokuje** `tools/call` volání daného nástroje: agent jej stále může zavolat, aniž by se kohokoli
zeptal. Vlastní kód agenta musí uživateli zobrazit název nástroje a
argumenty, počkat na souhlas a teprve poté volání provést. Samotná systémová výzva
to nezajišťuje. Viz
[Vynucení schválení nástrojů](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
pokyny ke schvalování v části [Přidání LLM do klienta](../03-llm-client/README.md),
a typově kontrolované`yes` schvalování v
[lekci 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Výpis nástrojů je nespouští. Příklady v této lekci pouze vypisují nástroje.

## Než začnete

Budete potřebovat:

- Existující projekt Foundry, který už obsahuje toolbox. Chcete-li ho vytvořit, postupujte podle pokynů v části
  [Vytvoření a správa toolboxu](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  nebo v [rychlém průvodci toolboxem](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Roli **Foundry User** v projektu
  ([předpoklady](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Nástroj [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  přihlášený `az login` k tenantovi, který projekt vlastní.
- Node.js 26.14.0 LTS pro MCP Inspector a Python 3.13 pro klienta Python.

### Získání koncového bodu toolboxu

Použijte **uživatelský** koncový bod. Jednou z možností je:

- Ve VS Code vyberte na panelu aktivit **Foundry Toolkit** . V části
  **My Resources**, rozbalte svůj projekt a potom položku **Tools**. Na kartě **Toolboxes**
  zkopírujte hodnotu ve sloupci **Endpoint URL** .
- Nebo spusťte `azd ai toolbox show <toolbox-name>` a sestavte adresu URL podle výše uvedeného vzoru
  uživatelského koncového bodu.

Uložte ji do proměnné prostředí. V PowerShellu:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

V bashe:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Krok 1: Přihlášení a získání tokenu

Inspector potřebuje nosný token. Získejte krátkodobý token Entra pro Foundry a
uložte ho do proměnné prostředí. Nikdy nevkládejte token do adresy URL.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> S tokenem zacházejte jako s heslem. Nevypisujte ho, nesdílejte ani nepotvrzujte do úložiště.
> Tokeny zadané na příkazovém řádku mohou skončit v historii shellu nebo v seznamu
> procesů, proto proměnnou po dokončení vymažte (viz
> [Úklid](#clean-up-when-you-finish)).

## Krok 2: Výpis nástrojů pomocí MCP Inspectoru

Spusťte připnuté rozhraní příkazového řádku Inspectoru vůči toolboxu. Odesílá `tools/list` požadavky
a vypíše výsledek.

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

Každý nástroj ve výsledku má `name`název `description`popis `inputSchema`a
u nástrojů toolboxu také hodnotu `_meta.tool_configuration.require_approval` . Při výpisu Inspector citlivé hlavičky rediguje. Další možnosti Inspectoru
najdete v části
Kontrola a ladění serveru [Kontrola a ladění serveru](../13-mcp-inspector/README.md).

## Krok 3: Výpis nástrojů pomocí Pythonu

Skript [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) se přihlašuje pomocí
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
, který znovu použije vaši `az login` relaci. Připojí se k toolboxu, vypíše všechny
nástroje a u každého vypíše název, nastavení schvalování a popis. Nikdy
nástroj nezavolá a nikdy nevypíše token.

Ze složky `16-foundry-toolbox/python` spusťte:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Skript načítá `TOOLBOX_ENDPOINT` z prostředí. Místo toho můžete zkopírovat
`.env.example` do `.env` a vložit tam koncový bod; `.env` Git tuto položku ignoruje. Pokud proměnná chybí, skript se zastaví ještě před přihlášením.
Pokud proměnná chybí, skript se zastaví ještě před přihlášením.

Jádro skriptu odesílá token v hlavičce a vyžádá si nástroje:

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

`mode="auto"` umožňuje klientovi použít starší navazovací handshake, pokud jej
server potřebuje. Skript vypíše verzi protokolu, kterou klient skutečně vyjednal,
abyste viděli, jakou verzi použil váš toolbox.

Ukázkový výstup (pouze pro ilustraci; názvy, verze a popisy vašich nástrojů
se budou lišit):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Pokud by nástroj `send_email` používal agent, kód agenta by se před jeho zavoláním musel zeptat
uživatele.

## Jiné jazyky

Microsoft udržuje integrace toolboxu pouze pro **Python a .NET** , takže tato
lekce neobsahuje ukázky pro TypeScript, Javu ani Rust. Chcete-li volat toolbox z
jiného jazyka, použijte běžného klienta MCP Streamable HTTP, získejte vlastní
token Entra pro `https://ai.azure.com/.default`a sami implementujte kontrakt běhového prostředí
hostovaného agenta
([Použití toolboxu s hostovaným agentem](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Ukázky pro jiné jazyky jsou plánovány, jakmile je bude možné předvést bez
vlastního přihlašovacího kódu.

## Řešení potíží

| Příznak | Co zkontrolovat |
| --- | --- |
| HTTP 401 | Platnost tokenu vypršela nebo má nesprávný obor. Získejte nový token pro `https://ai.azure.com/.default`. |
| HTTP 403 | Probíhají dvě kontroly přístupu: vaší identity při volání toolboxu a toolboxu při volání jednotlivých navazujících nástrojů. Nejprve zkontrolujte projekt, verzi a svou roli; viz [Ověření toolboxu](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Žádné nástroje nebo méně nástrojů, než jste čekali | Zkontrolujte název toolboxu a ověřte, že jeho výchozí verze obsahuje požadované nástroje. U nástrojů MCP, A2A nebo OpenAPI zkontrolujte jejich připojení a oprávnění. Vestavěné nástroje se mohou stále připravovat; počkejte několik sekund a zkuste to znovu. |
| Nástroje nové verze se nezobrazují | Koncový bod pro konzumenty poskytuje pouze výchozí verzi. [Povýšit verzi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), nebo ji otestovat pomocí vývojářského koncového bodu. |
| Ještě něco | Postupujte podle [řešení problémů](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) a [diagnostiky selhání zjišťování](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). V požadavcích na podporu nikdy neuvádějte tokeny. |

## Ověřte si, co jste pochopili

1. Který je spravovaný koncový bod MCP: Foundry Toolkit, nebo Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit je rozšíření pro VS Code.*
2. Nástroj je označen jako `require_approval=always`. Odmítne toolbox
   `tools/call` který nikdo neschválil? *Ne. Kód vašeho agenta musí nejprve požádat uživatele
   nejprve.*
3. Proč v agentech používat koncový bod pro konzumenty? *Vždy poskytuje výchozí
   verzi, takže můžete povýšit novou verzi, aniž byste měnili kód agenta.*

## Shrnutí a další krok

Foundry toolbox zpřístupňuje mnoho druhů nástrojů prostřednictvím jediného koncového bodu MCP po přihlášení
pomocí Microsoft Entra ID. Jeho nástroje jste vypsali pomocí Inspector a Python
aniž byste některý z nich spustili. Nezapomeňte [uklidit](#clean-up-when-you-finish),
a pak se vraťte na [vzdělávací cestu](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->