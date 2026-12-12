# Prepojenie agentov Microsoft Foundry s aktuálnym MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, a `openai` **3.44.0**, pripnutú v súbore
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fáza 5 · Pokročilá · Odhadovaný čas 60–120 minút**, bez času na nastavenie, sťahovanie
a zriaďovanie cloudových prostriedkov. Dokončite [Modul 09](../../09-CaseStudy/README.md)
a [lekciu Entra vo fáze 3](../mcp-security-entra/README.md). Offline
testy nevyžadujú projekt Foundry; živý mostík áno.
Riadenie prístupu na základe rolí (RBAC) udeľuje povolenia prostredníctvom priradených rolí.

## Ciele vzdelávania

- Vyhľadať skutočný server MCP a sprístupniť jeho nástroje agentovi Foundry.
- Nakonfigurovať koncový bod projektu a existujúce nasadenie modelu.
- Smerovať volania funkcií agenta cez oficiálneho klienta MCP s pripnutou verziou.
- Vyžadovať schválenie, zachovať zdrojové údaje a zobrazovať zlyhania nástrojov.
- Vyčistiť konverzácie a verzie agentov vytvorené aplikáciou.

## Prečo používať mostík na strane hostiteľa

Tento príklad využíva **nástroje funkcií Foundry a oficiálneho klienta MCP**
na orchestráciu nástrojov, vyžiadanie schválenia a spracovanie odpovedí. Nepredpokladá
podporu cieľovej revízie v hostovanom natívnom konektore MCP.

Tento [mostík](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) vytvorí `PromptAgentDefinition` so schémami zistenými na serveri MCP. Lokálny hostiteľ vykonáva
`FunctionTool` schválené volania funkcií pomocou
a potom odosiela `Client(..., mode="2026-07-28")`položky späť cez rozhranie Foundry Responses API. Zoznam
`function_call_output` povolených nástrojov obsahuje iba nástroj
určený len na čítanie. `route_query` Microsoft Foundry je názov produktu; balík Pythonu sa naďalej volá

. Nainštalované SDK používa
`azure-ai-projects`a `agents.create_version` a
`get_openai_client()`, nie vlákna/a behy zo staršieho rozhrania Persistent Agents API.
Každá požiadavka Responses obsahuje `AgentReference` pripnutú k vytvorenej
verzii. Mostík nepoužíva koncový bod agenta dostupný iba v ukážkovej verzii ani potichu
neprepne na najnovšiu verziu vytvorenú iným procesom.

## Mostík, Toolkit a Toolbox

Mostík v tejto lekcii je vzor pre kurz, nie produkt spoločnosti Microsoft: váš kód hostiteľa
sprístupňuje nástroje MCP agentovi Foundry ako nástroje funkcií a schvaľuje každé
volanie. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
je odlišný: spravovaný koncový bod MCP v projekte Foundry. Nástroj Toolbox označený
ako `require_approval=always` neblokuje `tools/call`, takže kód agenta
musí aj naďalej najprv požiadať používateľa, ako to robí tento mostík. Kompatibilita Toolboxu s
MCP 2026-07-28 **nebola otestovaná**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) je
rozšírenie VS Code. Porovnanie všetkých troch nájdete v časti
[Toolkit vs Toolbox vs mostík](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Spustenie mostíka

Vytvorenie agenta a vyvolanie modelu môže byť spoplatnené; použite autorizovaný
projekt s rozpočtom.

V adresári `05-AdvancedTopics`nainštalujte pripnuté požiadavky, prihláste sa pomocou
`az login`a použite koncový bod zobrazený v **projekte** Foundry:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Udeľte svojej identite potrebné povolenia pre projekt a model. Dostupnosť modelov,
nástrojov a oblastí sa líši; overte si ju vo svojom projekte namiesto toho,
aby ste sa spoliehali na pevný zoznam oblastí alebo napevno zadaný názov modelu.

Mostík spúšťa [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) ako lokálny podproces stdio. Pri každom požadovanom nástroji skontrolujte jeho presné argumenty
a napíšte
na schválenie. Akýkoľvek iný vstup operáciu zamietne. Agent `yes` nemôže rozšíriť zoznam povolených nástrojov. Slučka sa zastaví najneskôr po šiestich odpovediach.
Výsledky nástrojov zachovávajú pole

na uvedenie pôvodu. Označenie zdroja nie je `source` externým citovaním; pri použití webového vyhľadávania namiesto toho zachovajte URL adresy a dátumy
a tvrdenia nezávisle overte. Výstup nástroja nie je dôveryhodný pokyn.
Poznámkové bloky

## Použite

poznámkový blok Pythonu [na spustenie rovnakého mostíka.](./mcp_support_python.ipynb) Offline
poznámkový blok [si precvičí vyhľadávanie, nástroje,](./mcp_support_local.ipynb) prostriedky, výzvy a MRTR bez prihlasovacích údajov Azure.
Lokálny poznámkový blok vás oboznámi s hranicou medzi pripojením a orchestráciou nástrojov

ešte pred vyvolaním Foundry.
Testovanie hraníc

## Testy vytvárajú inštancie aktuálnych typov modelov Foundry SDK, simulujú cloudového klienta

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

a pripájajú skutočného moderného klienta MCP k serveru lekcie. Pokrývajú
schválenie a zamietnutie, odoslanie výsledku, odmietnutie neznámych nástrojov a vyčistenie.
Program odstráni iba konverzáciu a verziu agenta, ktoré sám vytvoril.
Chyby zostávajú viditeľné vrátane zlyhaní pri čistení.
Offline testy neoverujú vytváranie živých agentov Foundry, vyvolávanie modelov,

účtovanie ani autorizáciu Entra; na to sú potrebné nakonfigurované prostriedky a
prihlasovacie údaje. Testy takisto nepotvrdzujú kompatibilitu natívneho hostovaného adaptéra MCP.
Nenahrádzajte mostík
hostovaným nástrojom MCP, kým neoveríte jeho vyhľadávanie, vyjednávanie verzií,
smerovanie HTTP,
požiadavky s viacerými výmenami [MRTR](../mcp-protocol-features/README.md#mrtr)
(a správanie pri autorizácii. MRTR umožňuje serveru požiadať o vstup)predtým, ako klient zopakuje operáciu s odpoveďou.
Zabezpečenie nasadenia

## Pri použití stdio získavajte prihlasovacie údaje poskytovateľa z prostredia alebo spravovanej

identity. Nikdy neposielajte token Foundry ako token MCP. Vzdialený prostriedok MCP
potrebuje vlastné poverenie viazané na cieľovú skupinu, metadáta chráneného prostriedku a
kontroly autorizácie; pozrite si
Entra ID [Nepoužívajte neobmedzené vlastné hlavičky Authorization ani automatické schvaľovanie ako](../mcp-security-entra/README.md).
skratku.
Cvičenie

## Nahraďte testovací nástroj v zozname povolených nástrojov jedným z otestovaných

vyhľadávacích nástrojov
[. Zachovajte jeho schému a zdrojové](../web-search-mcp/README.md)URL adresy, vyžadujte schválenie a pridajte testy zamietnutých volaní a zlyhaní
obmedzenia miery požiadaviek. Cloudové cvičenie spúšťajte iba s autorizovaným projektom a rozpočtom.
Kontrola a zhrnutie

## Spustí sa požadovaný nástroj automaticky? Nie. Mostík skontroluje

jeho zoznam povolených nástrojov a požiada používateľa o schválenie presných argumentov. Odošle
samostatný výsledok späť do Foundry a vyčistí vytvorené prostriedky.
Referencie

## Volanie funkcií Foundry

- [Agenti promptov Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Python SDK v2.3.0](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Čo ďalej](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Predchádzajúce

**vyhľadávanie webu v reálnom čase:** [Ďalej](../mcp-realtimesearch/README.md) ·
**kontextové inžinierstvo:** [kontextové inžinierstvo](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->