# Vytvoření hostovaného agenta pomocí Foundry Toolbox

**Volitelné – vyžaduje cloud.** Tato lekce nepatří do bezplatné úvodní série.

**Fáze 5 · Pokročilé · Volitelné.** **Odhadovaný čas:** 60–90 minut,
bez započítání zřizování cloudových prostředků. **Předpoklady:**
[Co je Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(lekce 3.16) a
[Integrace MCP s agenty Foundry](../mcp-foundry-agent-integration/README.md)
(lekce 5.13).

> [!WARNING]
> **Vyžaduje Azure (placené prostředky).** Potřebujete předplatné Azure,
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> projekt s toolboxem a nasazený model. Tyto prostředky mohou stát peníze
> po dobu, kdy existují. Pokud postupujete podle bezplatné úvodní série,
> tuto lekci přeskočte; na ní nic dalšího v kurzu nezávisí. Po dokončení postupujte podle
> [Po dokončení proveďte úklid](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Upozornění k hostovanému koncovému bodu:** Tento cíl se vztahuje na místní kód a
nástroje tohoto kurzu, nikoli na hostovanou službu Microsoftu. Tato lekce nepotvrzuje, jakou revizi MCP
používá koncový bod hostovaného Foundry Toolboxu, a kurz tento koncový bod
netestoval oproti `2026-07-28`. Ukázky zde volají toolbox
prostřednictvím knihoven agentů Microsoftu, takže nevypisují verzi protokolu.
Než se spolehnete na nějaké `2026-07-28` chování, ověřte si
[dokumentaci Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
a spusťte
[skript pro výpis lekce 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
který vypíše verzi, kterou váš toolbox vyjedná. Sledujte svůj pokrok v
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Co se naučíte

Na konci této lekce budete umět:

- Spustit hostovaného agenta v Pythonu nebo .NET, který získává nástroje z Foundry
  toolboxu.
- Ukázat, že `require_approval=always` samo o sobě nezastaví volání nástroje, a
  přidat kontrolu schválení na straně volajícího, která se nejprve zeptá uživatele.
- Připnout agenta ke konkrétní verzi toolboxu a vysvětlit, jak funguje povýšení.
- Vysvětlit, kdy zapnout vyhledávání nástrojů pro rozsáhlý toolbox.
- Popsat, jak se toolbox přihlašuje k navazujícímu nástroji jménem uživatele.

## Toolkit, Toolbox a bridge jsou různé věci

**Foundry Toolkit** je rozšíření pro VS Code, které může generovat výchozí kód pro
toolbox. **Foundry Toolbox** je spravovaný koncový bod MCP používaný v této lekci. Služba
**MCP bridge** z [lekce 5.13](../mcp-foundry-agent-integration/README.md) je
vzor kurzu, v němž váš vlastní kód předává nástroje MCP agentovi. Viz
[srovnávací tabulka](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
a položky glosáře pro
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) a
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## Jak do sebe ukázka zapadá

Každá ukázka obsahuje dva programy:

- Hostovaný **agent** který poskytuje protokol Responses na
  `http://localhost:8088`. Připojuje se k vašemu toolboxu přes MCP pomocí tokenu
  Microsoft Entra a umožňuje modelu vybírat nástroje.
- Malý **volající** který odešle agentovi otázku. Když agent chce
  spustit nástroj vyžadující schválení, volající zobrazí název nástroje a
  argumenty a zeptá se vás `y/N` než se cokoli spustí.

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*Textový popis:* položíte volajícímu otázku a volající ji odešle
hostovanému agentovi. Agent vypíše nástroje toolboxu. Když model vybere
nástroj vyžadující schválení, agent místo jeho
spuštění vrátí požadavek na schválení. Volající vám zobrazí název nástroje a argumenty a požádá o `y`.
Odešle vaši odpověď zpět ve stejné konverzaci. Agent nástroj zavolá
pouze pokud jste to schválili; jinak odpoví bez nástroje.

| Jazyk | Hostovaný agent | Volající | Kontrola schválení |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Pokyny k nastavení a spuštění najdete v souboru [Python README](python/README.md) a v souboru
[.NET README](dotnet/README.md).

## Za schválení odpovídá váš kód

V toolboxu můžete nástroj označit jako `require_approval=always`
([Konfigurovat require_approval u nástroje](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Toto nastavení jsou **metadata**. Koncový bod MCP toolboxu **neblokuje volání**
`tools/call` tohoto nástroje, takže jej agent stále může zavolat, aniž by se někoho zeptal. Věta v systémové výzvě typu „vždy se nejprve zeptej“ nic
nevynucuje. Kód spouštějící agenta musí pozastavit běh, zeptat se
uživatele a pokračovat pouze po kladné odpovědi. Viz
Vynucení schválení nástroje
[.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Frameworky agentů pomáhají, ale samy kontrolu nezajišťují:

- V Pythonu `FoundryToolbox` čte metadata nástroje `require_approval` metadata
  pokud nenastavíte `approval_mode`, a promění volání daného nástroje v
  `mcp_approval_request`.
- V .NET `AddFoundryToolboxes` obaluje `always` nástroje tak, aby vytvářely
  požadavek na schválení místo spuštění.

Obojí pouze **vytvoří** požadavek. Stále ho musí někdo zobrazit člověku
a odeslat odpověď. V těchto ukázkách to dělá volající a rozhodnutí
provádí jedna malá funkce, kterou můžete otestovat:

- Schválí pouze v případě, že zadáte `y` nebo `yes`.
- Zamítne **vše** ostatní, včetně prázdného řádku.
- Zamítne **požadavek** pokud není koho se zeptat (například když je vstup přesměrován nebo
  program běží v CI).
- Zamítne **také** požadavek, který neobdržel, nebo požadavek s chybějícím názvem nástroje či
  argumenty, které nejsou objektem JSON.
- Odesílá odpověď jako `mcp_approval_response` se shodujícím
  `approval_request_id`, ve stejné konverzaci (`previous_response_id`).

Python (`approval.py`, ve zkrácené podobě; plná verze také vypisuje důvod zamítnutí):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) dodržuje stejná pravidla v `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Nevypínejte ukládání odpovědí.** Hostovaný agent uchovává každý čekající
> požadavek na schválení, aby mohl přiřadit odpověď k němu. Pokud volající odešle
> `"store": false`, hostitel Pythonu tento stav neuloží a vaše
> `mcp_approval_response` nelze přiřadit. Ukázky nikdy nenastavují `store`.

Learn doporučuje používat `require_approval: never` pokud váš běhový modul neumí pozastavit,
získat odpověď a pokračovat. Tyto ukázky to umí, proto zachovávají
`always`. Porovnejte to s dalšími materiály kurzu o schvalování:

- Pokyny ke schvalování v [Přidání LLM do klienta](../../03-GettingStarted/03-llm-client/README.md).
- Typované`yes` schválení v [lekci 5.13](../mcp-foundry-agent-integration/README.md).
- [Schválení je úkolem vašeho agenta](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  v lekci 3.16.
- Viz také [modul zabezpečení](../../02-Security/README.md).

## Připnutí verze toolboxu

Každá změna toolboxu vytvoří novou neměnnou **verzi**
([Správa verzí toolboxu](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
výchozí verzí toolboxu `default_version`. Pozdější verze se k agentům
nedostanou, dokud
[jednu nepovýšíte na výchozí](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Toolbox má dva koncové body
([Získání koncového bodu MCP toolboxu](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Role | Koncový bod | Chování |
| --- | --- | --- |
| Spotřebitel | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Vždy poskytuje aktuální `default_version` |
| Vývojář | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Poskytuje přesně danou verzi |

Vyberte ten, který vyhovuje
([Vyberte koncový bod toolboxu](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Sledovat výchozí** (koncový bod pro spotřebitele). Povýšení nové verze změní
  nástroje vašeho agenta bez opětovného nasazení. Obě ukázky to dělají ve výchozím nastavení.
- **Připnout verzi** (koncový bod pro vývojáře). Agent si zachová stejné nástroje
  dokud nezměníte jeho konfiguraci. Použijte to k otestování verze, než ji
  povýšíte, nebo k postupnému zavádění změn pro jednotlivé agenty.

V ukázce Pythonu připněte verzi nastavením `TOOLBOX_ENDPOINT` na
koncový bod pro vývojáře; má přednost před `TOOLBOX_NAME`. Ukázka .NET
používá `AddFoundryToolboxes` s názvem toolboxu, čímž se připojí ke koncovému bodu pro spotřebitele
a sleduje výchozí verzi.

## Vyhledávání nástrojů ve velkém toolboxu

Pokud toolbox obsahuje mnoho nástrojů, odesílání všech jejich popisů modelu
plýtvá kontextem a zvyšuje pravděpodobnost chybných voleb.
[Vyhledávání nástrojů](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
to řeší. Přidejte `{"type": "toolbox_search"}` do toolboxu nebo vyberte **Vyhledávání
nástrojů** ve Foundry Toolkit. Poté `tools/list` skryje nástroje toolboxu a
místo nich vrátí dva pomocné nástroje
([Jak funguje vyhledávání nástrojů](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` přijímá dotaz v přirozeném jazyce `query` a volitelný počet `limit`
  (výchozí hodnota 5, maximum 10) a vrací definice nejlépe odpovídajících nástrojů,
  seřazené pomocí BM25.
- `call_tool` spouští nalezený nástroj podle názvu.

Learn doporučuje vyhledávání nástrojů, pokud má toolbox více než 10–15 nástrojů. Aby
bylo snadné najít důležité nástroje, nastavte `pin` nebo `additional_search_text` u nástroje
([Vyladění vyhledávání nástrojů](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Schválení se stále uplatňuje: kontrola volajícího uvidí **skutečný** název nástroje a
argumenty v požadavku na schválení, proto si je před schválením pozorně přečtěte. Požadavek
`call_tool` Ukázky nevyžadují žádné změny kódu, aby používaly vyhledávání nástrojů.

## Přihlášení jménem uživatele

Váš agent se k toolboxu vždy přihlašuje vlastní identitou Entra (pomocí vašich
přihlašovacích údajů vývojáře při místním spuštění). Některé navazující nástroje také potřebují
vědět, **který uživatel** žádá, například aby četly pouze poštu nebo
soubory daného uživatele. Toto nastavíte v **připojení projektu**, nástroje, nikoli v kódu
agenta ([Konfigurace delegování uživatele Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Zvolte typ ověřování pro připojení
([Výběr typu ověřování](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Typ ověřování | Kdo jedná | Poznámky |
| --- | --- | --- |
| `UserEntraToken` | Foundry nebo identita agenta jménem uživatele | Používá kontext uživatele z příchozího požadavku agenta |
| `AgentOnBehalfOfUser` (**Náhled**) | Identita agenta jménem uživatele | Vyžaduje schéma koncového bodu `AgentBlueprint` Uživatel se během konverzace přihlásí k nástroji |
| `OAuth2` | Uživatel udělí samostatný souhlas OAuth | Uživatel dokončí samostatné udělení souhlasu OAuth |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*Textový popis:* uživatel se přihlásí do klientské aplikace, která odešle
požadavek hostovanému agentovi. Agent zavolá toolbox vlastním tokenem a
ID volání požadavku. Toolbox vyhledá připojení nástroje, získá
delegovaný token daného uživatele a zavolá navazující nástroj. Nástroj vrátí
pouze data, která daný uživatel smí zobrazit.

Mějte na paměti tato pravidla:

- Integrace hostovaného agenta předávají toolboxu ID volání požadavku
  za vás (hlavičku `x-agent-foundry-call-id` požadavku). Nikdy ji natvrdo nezapisujte ani znovu nepoužívejte
  z jiného požadavku.
- [Nástroje OpenAPI nepodporují předávání identity OAuth](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  ani v toolboxu. Použijte anonymní ověřování, ověřování pomocí klíče nebo spravovanou identitu
  k ověřování.
- Otestujte dva různé uživatele a ověřte, že každý vidí pouze svá vlastní data.
  Nezapisujte tokeny ani odkazy souhlasu do protokolů.

Další informace o konceptech najdete v
[Možnosti delegování uživatele](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
a
[Připojení agenta k toolboxu](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Funkce ve verzi Preview

Tyto funkce toolboxu jsou ve verzi **Preview**. Mohou se změnit a nemusí být
dostupné ve všech oblastech:

- **Dovednosti** (**Náhled**):
  [Dovednosti](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Spravované konektory** (**Náhled**): spravované servery MCP využívající
  [jmenné prostory konektorů](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Dlouhotrvající úlohy** (**Náhled**):
  [Dlouhotrvající operace](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn toto propojuje se specifikací MCP `2025-11-25`. Tento kurz
  neověřil tuto funkci oproti `2026-07-28`; viz
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** ověřování (**Náhled**): viz
  [Přihlášení jménem uživatele](#sign-in-on-the-users-behalf).

Ukázky nezávisí na žádné funkci ve verzi Preview.

## Spuštění ukázek

1. Vytvořte nebo znovu použijte toolbox s alespoň jedním nástrojem. Chcete-li ověřit, že kontrola schválení
   funguje, označte jeden nástroj `require_approval=always`. Postupujte podle
   [pokynů k získání koncového bodu toolboxu](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   v lekci 3.16.
2. Postupujte podle [souboru README pro Python](python/README.md) nebo
   [souboru README pro .NET](dotnet/README.md) a nastavte `.env`, spusťte agenta a spusťte
   volající program.
3. Položte otázku, která vyžaduje nástroj pro schválení. Nejprve odpovězte `n` a ověřte, že se
   nástroj nespustí. Pak se zeptejte znovu a odpovězte `y`.
4. Spusťte offline testy. Ověřují pravidla schválení bez Azure.

## Jiné jazyky

Společnost Microsoft spravuje integrace toolboxu pouze pro **Python a .NET** , proto tato
lekce neobsahuje ukázky v TypeScriptu, Javě ani Rustu. Jiný jazyk
by potřeboval běžného klienta MCP Streamable HTTP, vlastní přihlášení Entra pro
`https://ai.azure.com/.default`a vlastní implementaci kontraktu runtime hostovaného agenta
runtime
([Použití toolboxu s hostovaným agentem](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Ukázky pro jiné jazyky jsou v plánu. Čekají na otestování podle
specifikace MCP `2026-07-28`; průběh sledujte v
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Úklid po dokončení

Odstraňte vytvořené prostředky, abyste za ně dál neplatili. Použijte
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` verze 1.25 nebo novější s `microsoft.foundry` rozšířením):

1. Zastavte místního agenta (Ctrl+C) a odstraňte svůj `.env`
   soubor. Pokud jste spustili hostitele pro Python, můžete také odstranit jeho místní složku se stavem
   (`~/.agentserver/state_stores`, případně složku v `AGENTSERVER_STATE_ROOT`).
2. Odstraňte toolbox. Jeho koncový bod pak přestane fungovat:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Pokud je toolbox deklarovaný ve vašem `azure.yaml`, `azd deploy --all`
   vytvoří se znovu; odeberte ho také z `azure.yaml` .
3. Odstraňte všechna připojení, která jste vytvořili pouze pro tuto lekci:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Pokud jste `azd` vytvořili projekt Foundry pro tuto lekci, spusťte `azd down` z
   této složky. Tím se trvale odstraní skupina prostředků projektu i
   vše, co obsahuje, proto tento příkaz nespouštějte pro sdílený projekt. Pokud jste vybrali
   již **existující** projekt, `azd down` ponechá projekt, jeho skupinu prostředků
   i všechny nasazené hostované agenty na místě; prostředky, které už nepotřebujete, odstraňte
   samostatně (například na portálu Foundry).
5. Pokud jste vytvořili skupinu prostředků jen pro tuto lekci, můžete ji místo toho odstranit na
   portálu Azure.

Viz [Úklid prostředků](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Řešení potíží

| Příznak | Co zkontrolovat |
| --- | --- |
| Agent skončí kvůli chybě chybějícího nastavení | Zkopírujte `.env.example` do `.env` a vyplňte všechny hodnoty. |
| Odpověď HTTP 401 nebo 403 z toolboxu | Znovu se přihlaste pomocí `az login`a zkontrolujte svou roli v projektu. Viz [Ověřování agenta vůči toolboxu](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Agent se spustí, ale nemá žádné nástroje | Zkontrolujte `TOOLBOX_NAME` a ověřte, že výchozí verze obsahuje nástroje. Viz [Řešení potíží s připojením](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Nezobrazí se výzva ke schválení | Nástroj není ve verzi používané agentem označen jako `require_approval=always` . Zkontrolujte verzi nebo ji připněte. |
| Odpověď na žádost o schválení je odmítnuta | Volající program odeslal odpověď v nové konverzaci nebo bylo vypnuté úložiště. Odešlete ji pomocí `previous_response_id` a nenastavujte `store` na `false`. |
| Volající program odmítne bez dotazu | Vstup není interaktivní (přesměrovaný nebo CI). Spusťte volající program v terminálu. |
| Něco jiného | Viz [řešení potíží v lekci 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) a [Řešení potíží](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Do žádostí o podporu nikdy nevkládejte tokeny. |

## Ověřte své znalosti

1. Nástroj je označen jako `require_approval=always`. Co zabrání neschválenému volání?
   *Váš kód: volající program se zeptá uživatele a schválí volání pouze při výslovném souhlasu.
   Koncový bod toolboxu volání neblokuje.*
2. Volající program běží v CI bez terminálu. Co má kontrola schválení udělat?
   *Odmítnout volání.*
3. Vytvořili jste verzi 3 toolboxu, ale agenti stále používají verzi 2. Proč?
   *Verze 3 není nastavena jako výchozí. Nastavte ji jako výchozí nebo agenty připněte k
   vývojovému koncovému bodu verze 3.*
4. Kdy byste měli zapnout vyhledávání nástrojů? *Když má toolbox mnoho nástrojů (Learn
   doporučuje více než 10–15).*

## Shrnutí a další krok

Spustili jste hostovaného agenta, který získává své nástroje z toolboxu Foundry, a
ve vlastním kódu jste přidali kontrolu schválení, protože toolbox schválení nevynucuje
`require_approval`. Také jste se dozvěděli, jak připínat verze, prohledávat rozsáhlé toolboxy,
a přihlašovat se jménem uživatele. Nezapomeňte [uklidit prostředky](#clean-up-when-you-finish),
a pak se vraťte na stránku [Přehled pokročilých témat](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->