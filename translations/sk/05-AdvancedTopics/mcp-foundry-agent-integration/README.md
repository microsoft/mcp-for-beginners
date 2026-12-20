# Pripojenie agentov Microsoft Foundry k aktuálnemu MCP

Táto lekcia je určená pre [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, a `openai` **3.44.0**, uvedené v
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fáza 5 · Pokročilá · Odhadovaný čas 60–120 minút**, bez času na nastavenie, sťahovanie
a zriaďovanie cloudových prostriedkov. Dokončite [Modul 09](../../09-CaseStudy/README.md)
a [lekciu Entra, fázu 3](../mcp-security-entra/README.md). Offline
testy nevyžadujú projekt Foundry; živý mostík ho však potrebuje.
Riadenie prístupu na základe rolí (RBAC) udeľuje povolenia prostredníctvom priradených rolí.

## Ciele vzdelávania

- Nájdite skutočný server MCP a sprístupnite jeho nástroje agentovi Foundry.
- Nakonfigurujte koncový bod projektu a existujúce nasadenie modelu.
- Smerujte volania funkcií agenta cez oficiálneho klienta MCP s pripnutou verziou.
- Vyžadujte schválenie, zachovajte zdrojové údaje a zobrazujte zlyhania nástrojov.
- Vyčistite konverzácie a verzie agentov vytvorené aplikáciou.

## Prečo používať mostík na strane hostiteľa

Tento príklad používa **nástroje funkcií Foundry a oficiálneho klienta MCP**
na orchestráciu nástrojov, vyžiadanie schválenia a spracovanie odpovedí. Nepredpokladá
sa, že natívny konektor MCP hostovaný v službe podporuje cieľovú revíziu.

Tento [mostík](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) vytvára `PromptAgentDefinition` s
`FunctionTool` schémami zistenými na serveri MCP. Lokálny hostiteľ vykonáva
schválené volania funkcií pomocou `Client(..., mode="2026-07-28")`, potom odosiela
`function_call_output` položky späť cez rozhranie Foundry Responses API. Zoznam
povolených nástrojov obsahuje iba nástroj `route_query` určený len na čítanie.

Microsoft Foundry je názov produktu; názov balíka Python zostáva
`azure-ai-projects`. Nainštalovaná súprava SDK používa `agents.create_version` a
`get_openai_client()`, nie vlákna/runs zo staršieho rozhrania Persistent Agents API.
Každá požiadavka Responses obsahuje `AgentReference` pripnutú k vytvorenej
verzii. Mostík nepoužíva iba v ukážke dostupný koncový bod agenta ani potichu
neprepína na najnovšiu verziu vytvorenú iným procesom.

## Mostík, Toolkit alebo Toolbox

Mostík v tejto lekcii je vzor používaný v kurze, nie produkt Microsoftu: kód hostiteľa
ponúka agentovi Foundry nástroje MCP ako nástroje funkcií a schvaľuje každé
volanie. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
je niečo iné: spravovaný koncový bod MCP v projekte Foundry. Nástroj Toolbox
označený `require_approval=always` neblokuje `tools/call`, preto musí kód agenta
aj tak najprv požiadať používateľa, ako to robí tento mostík. Kompatibilita Toolboxu s
MCP 2026-07-28 **nebola testovaná**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) je rozšírenie
pre VS Code. Porovnajte všetky tri možnosti v časti
[Toolkit vs Toolbox vs mostík](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Spustenie mostíka

Vytvorenie agenta a vyvolanie modelu môže byť spoplatnené; použite oprávnený
projekt s rozpočtom.

V prostredí `05-AdvancedTopics`, nainštalujte pripnuté požiadavky, prihláste sa pomocou
`az login`a použite koncový bod zobrazený v **projekte** Foundry:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Udeľte svojej identite požadované povolenia pre projekt a model. Dostupnosť modelov,
nástrojov a oblastí sa líši; overte ju vo svojom projekte namiesto toho, aby ste sa
spoliehali na pevný zoznam oblastí alebo napevno zadaný názov modelu.

Mostík spúšťa [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) ako lokálny podproces
stdio. Pri každom požadovanom nástroji skontrolujte presné argumenty
a zadajte `yes` na schválenie. Každý iný vstup operáciu zamietne. Agent
nemôže rozšíriť zoznam povolených nástrojov. Slučka sa zastaví najneskôr po šiestich odpovediach.

Výsledky nástrojov zachovávajú pole `source` pre pôvod údajov. Označenie zdroja nie je
externou citáciou; pri použití webového vyhľadávania zachovajte URL a dátumy
a nezávisle overte tvrdenia. Výstup nástroja nie je dôveryhodným pokynom.

## Poznámkové bloky

Na spustenie rovnakého mostíka použite [poznámkový blok Python](./mcp_support_python.ipynb) .
Offline [poznámkový blok](./mcp_support_local.ipynb) obsahuje cvičenia na zisťovanie, používanie nástrojov,
zdrojov, výziev a MRTR bez poverení Azure.

Lokálny poznámkový blok vysvetľuje pripojenie a hranicu orchestrácie nástrojov
skôr, než zavoláte Foundry.

## Testovanie hraníc

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Testy vytvárajú inštancie aktuálnych typov modelov Foundry SDK, simulujú cloudového klienta
a pripájajú skutočného moderného klienta MCP k serveru z lekcie. Pokrývajú
schválenie a zamietnutie, odoslanie výsledkov, odmietnutie neznámych nástrojov a vyčistenie.
Program odstráni iba konverzáciu a verziu agenta, ktoré vytvoril.
Chyby zostávajú viditeľné vrátane zlyhaní pri čistení.

Offline testy nepokrývajú živé vytváranie agentov Foundry, vyvolávanie modelov,
fakturáciu ani autorizáciu Entra; na to sú potrebné nakonfigurované prostriedky a
poverenia. Testy tiež nepotvrdzujú kompatibilitu natívneho hostovaného adaptéra MCP.
Nenahrádzajte mostík
hostovaným nástrojom MCP, kým neoveríte jeho zisťovanie, vyjednávanie verzií,
smerovanie HTTP, [požiadavky s viacerými spiatočnými výmenami](../mcp-protocol-features/README.md#mrtr)
(MRTR), ani správanie pri autorizácii. MRTR umožňuje serveru požiadať o vstup
skôr, než klient zopakuje operáciu s odpoveďou.

## Zabezpečenie nasadenia

Pri stdio získavajte poverenia poskytovateľa z prostredia alebo spravovanej
identity. Nikdy neposielajte token Foundry ako token MCP. Vzdialený prostriedok MCP
potrebuje vlastné poverenie viazané na cieľovú skupinu, metadáta chráneného prostriedku a
kontroly autorizácie; pozrite si [Entra ID](../mcp-security-entra/README.md).
Nepoužívajte neobmedzené vlastné hlavičky Authorization ani automatické schvaľovanie ako
skratku.

## Cvičenie

Nahraďte testovací nástroj v zozname povolených nástrojov jedným z otestovaných
[nástrojov vyhľadávania](../web-search-mcp/README.md). Zachovajte jeho schému a zdrojové
URL, vyžadujte schválenie a pridajte testy zamietnutých volaní a zlyhaní pri obmedzení
rýchlosti. Cloudové cvičenie spustite iba v oprávnenom projekte s rozpočtom.

## Kontrola a zhrnutie

Spustí sa požiadavka modelu na použitie nástroja automaticky? Nie. Mostík skontroluje
zoznam povolených nástrojov a požiada používateľa o schválenie presných argumentov. Odošle
samostatný výsledok späť do Foundry a vyčistí vytvorené prostriedky.

## Referencie

- [Volanie funkcií Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Agenti Foundry pre výzvy](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Čo ďalej

**Predchádzajúce:** [vyhľadávanie na webe v reálnom čase](../mcp-realtimesearch/README.md) ·
**Nasledujúce:** [inžinierstvo kontextu](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->