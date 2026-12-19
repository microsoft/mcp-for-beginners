# Připojte agenty Microsoft Foundry k aktuálnímu MCP

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použijte Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, a `openai` **3.44.0**, uzamčené v
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fáze 5 · Pokročilá úroveň · Odhadovaná doba 60–120 minut**, bez času na nastavení, stahování
a zřizování cloudových prostředků. Dokončete [Modul 09](../../09-CaseStudy/README.md)
a [lekci Entra ve fázi 3](../mcp-security-entra/README.md). Offline
testy nevyžadují projekt Foundry; živé propojení ano.
Řízení přístupu na základě rolí (RBAC) uděluje oprávnění prostřednictvím přiřazených rolí.

## Cíle výuky

- Vyhledejte skutečný server MCP a zpřístupněte jeho nástroje agentovi Foundry.
- Nakonfigurujte koncový bod projektu a existující nasazení modelu.
- Směrujte volání funkcí agenta přes oficiálního klienta MCP s připnutou verzí.
- Vyžadujte schválení, zachovejte zdrojová data a zobrazujte chyby nástrojů.
- Vyčistěte konverzace a verze agentů vytvořené aplikací.

## Proč používat most na straně hostitele

Tento příklad používá **nástroje funkcí Foundry a oficiálního klienta MCP**
k orchestraci nástrojů, vyžádání schválení a zpracování odpovědí. Nepředpokládá
že hostovaný nativní konektor MCP podporuje cílovou revizi.

Tento [most](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) vytváří `PromptAgentDefinition` s
`FunctionTool` schématy zjištěnými ze serveru MCP. Místní hostitel spouští
schválená volání funkcí pomocí `Client(..., mode="2026-07-28")`, a pak odesílá
`function_call_output` položky zpět přes rozhraní Foundry Responses API. Seznam
povolených obsahuje pouze nástroj `route_query` jen pro čtení.

Microsoft Foundry je název produktu; balíček Pythonu se nadále jmenuje
`azure-ai-projects`. Nainstalovaná sada SDK používá `agents.create_version` a
`get_openai_client()`, nikoli vlákna/a běhy ze staršího rozhraní Persistent Agents API.
Každý požadavek Responses obsahuje `AgentReference` připnutý k vytvořené
verzi. Most nepoužívá koncový bod agenta dostupný pouze ve verzi preview ani tiše
nepřepíná na nejnovější verzi vytvořenou jiným procesem.

## Most vs. Toolkit vs. Toolbox

Most v této lekci je vzor pro výuku, nikoli produkt Microsoftu: váš hostitelský
kód nabízí agentovi Foundry nástroje MCP jako funkční nástroje a schvaluje každé
volání. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
je něco jiného: spravovaný koncový bod MCP v projektu Foundry. Nástroj Toolbox
označený `require_approval=always` neblokuje `tools/call`, takže kód agenta
musí přesto nejprve požádat uživatele, stejně jako to dělá tento most. Kompatibilita Toolboxu s
MCP 2026-07-28 **nebyla testována**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) je
rozšíření pro VS Code. Porovnejte všechny tři možnosti v článku
[Toolkit vs. Toolbox vs. most](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Spuštění mostu

Vytvoření agenta a vyvolání modelu mohou být zpoplatněny; použijte autorizovaný
projekt s rozpočtem.

V prostředí `05-AdvancedTopics`nainstalujte požadavky s připnutými verzemi, přihlaste se pomocí
`az login`a použijte koncový bod zobrazený ve vašem **projektu** Foundry:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Udělejte své identitě potřebná oprávnění k projektu a modelu. Dostupnost modelů,
nástrojů a oblastí se liší; ověřte ji ve svém projektu, místo abyste se
spoléhali na pevný seznam oblastí nebo pevně zadaný název modelu.

Most spouští [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) jako místní podproces
stdio. U každého požadovaného nástroje zkontrolujte přesné argumenty
a zadejte `yes` pro schválení. Jakýkoli jiný vstup operaci zamítne. Agent
nemůže rozšířit seznam povolených nástrojů. Smyčka se zastaví nejpozději po šesti odpovědích.

Výsledky nástrojů zachovávají pole `source` pro určení původu. Označení zdroje není
externí citace; při použití vyhledávání na webu zachovejte adresy URL a data
a tvrzení nezávisle ověřte. Výstup nástroje není důvěryhodná instrukce.

## Notebooky

Použijte [notebook Python](./mcp_support_python.ipynb) ke spuštění stejného mostu.
Notebook [pro offline použití](./mcp_support_local.ipynb) procvičuje vyhledávání, nástroje,
prostředky, prompty a MRTR.

Místní notebook vysvětluje propojení a hranici orchestraci nástrojů
ještě před vyvoláním Foundry.

## Testování hranic

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Testy vytvářejí instance aktuálních typů modelů Foundry SDK, napodobují cloudového klienta
a připojují skutečného moderního klienta MCP k serveru lekce. Pokrývají
schválení a zamítnutí, odeslání výsledků, odmítnutí neznámých nástrojů a úklid.
Program odstraní pouze konverzaci a verzi agenta, které vytvořil.
Chyby zůstávají viditelné, včetně chyb při úklidu.

Offline testy neověřují vytvoření živého agenta Foundry, vyvolání modelu,
účtování ani autorizaci Entra; to vyžaduje nakonfigurované prostředky a
přihlašovací údaje. Testy také nepotvrzují kompatibilitu nativního hostovaného adaptéru MCP.
Nenahrazujte most
hostovaným nástrojem MCP, dokud neověříte jeho zjišťování, vyjednávání verzí,
směrování HTTP, [požadavky s více koly komunikace](../mcp-protocol-features/README.md#mrtr)
(MRTR), a chování autorizace. MRTR umožňuje serveru požádat o vstup
ještě předtím, než klient operaci zopakuje s odpovědí.

## Zabezpečení nasazení

U rozhraní stdio načítejte přihlašovací údaje poskytovatele z prostředí nebo spravované
identity. Nikdy neposílejte token Foundry jako token MCP. Vzdálený prostředek MCP
potřebuje vlastní přihlašovací údaj svázaný s cílovou skupinou, metadata chráněného prostředku a
ověřování autorizace; viz [Entra ID](../mcp-security-entra/README.md).
Nepoužívejte neomezené vlastní hlavičky Authorization ani automatická schválení jako
zkratku.

## Procvičení

Nahraďte testovací nástroj na seznamu povolených jedním z otestovaných
[vyhledávacích nástrojů](../web-search-mcp/README.md). Zachovejte jeho schéma a zdrojové
adresy URL, vyžadujte schválení a přidejte testy zamítnutých volání a chyb při omezení počtu požadavků.
Cloudové cvičení spusťte pouze s autorizovaným projektem a rozpočtem.

## Kontrola a shrnutí

Spustí se požadovaný nástroj automaticky, když o něj model požádá? Ne. Most ověřuje
jej v seznamu povolených a žádá uživatele o schválení přesných argumentů. Odešle
samostatný výsledek zpět do Foundry a vyčistí prostředky, které vytvořil.

## Odkazy

- [Volání funkcí Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Agenti Foundry pro prompty](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Co dál

**Předchozí:** [vyhledávání na webu v reálném čase](../mcp-realtimesearch/README.md) ·
**Další:** [inženýrství kontextu](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->