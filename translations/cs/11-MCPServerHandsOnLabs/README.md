# Laboratoře s databází MCP a načítáním dat

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tato volitelná pokročilá cesta navazuje na modul 10 a uplatňuje dříve probrané koncepty MCP
v maloobchodním scénáři. Sestavte server pro maloobchodní analýzu pouze pro čtení s PostgreSQL,
zabezpečení na úrovni řádků (RLS), a vyhledáváním produktů pomocí Azure OpenAI ve službě Microsoft
Foundry. Použijte **CPython 3.13.17**, **mcp 2.3.0**, a volitelně
**MCP Inspector 2.18.0**.
Připnuté [závislosti](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) a
[spustitelné řešení](./solution/README.md) jsou součástí tohoto kurikula.
Generování rozšířené o vyhledávání (RAG) využívá vyhledaná data jako podklad pro modelovu
odpověď. Požadavek s více koly komunikace (MRTR) umožňuje serveru požádat klienta o
chybějící vstupní údaje před dokončením operace.

## Vyberte si další laboratorní cvičení

Těchto 13 cvičení používá jednu sdílenou aplikaci; nejde o samostatné servery. Počítejte s
45–90 minutami na každé cvičení, bez času na nastavení, stahování a zřizování cloudových služeb.
První cvičení vysvětlují návrh; pozdější navazují na nastavení a práci s databází
z předchozích cvičení. Cvičení s cloudem a hostitelem jsou volitelná a vyžadují další služby.
Tento výukový příklad není certifikací pro produkční prostředí.

| Lekce | Zaměření | Zdroj nebo cvičení |
| --- | --- | --- |
| [00 Úvod](./00-Introduction/README.md) | Přínosy MCP, maloobchodní požadavky, architektura, podnikové vzory, technologie | Obchodní zdůvodnění a hranice důvěry |
| [01 Architektura](./01-Architecture/README.md) | Vrstvy, víceklientská architektura, sdružování připojení, životnost prostředků, chyby a kompromisy | `server.py`, `retail.py`, `schema.sql` |
| [02 Zabezpečení](./02-Security/README.md) | RLS, identita Azure, autorizace, audit, testování a reakce na hrozby | Ověřování hlavní identity, kontext vázaný na transakci, aktuální návrh autorizace HTTP |
| [03 Nastavení](./03-Setup/README.md) | Nástroje, zřizování Azure, kontejnery, konektivita, řešení problémů, pracovní postup | Nejprve nastavení offline; volitelné služby pod kontrolou operátora |
| [04 Databáze](./04-Database/README.md) | Maloobchodní schéma, pgvector, RLS, syntetická data, výkon, zálohování a obnova | `schema.sql`, `seed.sql`, ověření skutečné databáze |
| [05 Server](./05-MCP-Server/README.md) | Server SDK, sdružování připojení, introspekce, spouštění dotazů, kontext, stav, místní testování | Oficiální `MCPServer`objevování, skládání přes stdio |
| [06 Nástroje](./06-Tools/README.md) | Ověřování vstupů, bezpečné dotazy, introspekce, analytika, chyby, optimalizace | Pět směrovaných nástrojů a výběr obchodu MRTR |
| [07 Vyhledávání](./07-Semantic-Search/README.md) | Vložení, pgvector, sémantické/hybridní vyhledávání, optimalizace, doporučení | Adaptér poskytovatele, načítání dat, řazení a nástroje pro doporučení |
| [08 Testování](./08-Testing/README.md) | Jednotkové/integrační testy, ladění, realistická zátěž, monitorování, CI | Offline testy protokolu SDK/a volitelný živý test RLS |
| [09 VS Code](./09-VS-Code/README.md) | Nastavení hostitele, chat, ladění, výzvy, pracovní prostor a více serverů | Aktuální konfigurace stdio a explicitní argumenty požadavků |
| [10 Nasazení](./10-Deployment/README.md) | Kontejner s více fázemi, Container Apps, síťování, vysoká dostupnost PostgreSQL, CI/CD, škálování, monitorování | Kontejner stdio a podmíněné cvičení vzdáleného nasazení; volitelné [cvičení se dvěma replikami](./10-Deployment/two-replicas/README.md) |
| [11 Monitorování](./11-Monitoring/README.md) | Application Insights, protokoly, metriky, upozornění, řídicí panely, provozní příručky | Místní telemetrie a volitelná cvičení s cloudovým monitorováním |
| [12 Osvědčené postupy](./12-Best-Practices/README.md) | Výkon, zabezpečení, škálování, provoz, náklady, komunita | Měřitelný závěrečný projekt a kritéria pro přijetí do produkce |

## Začněte zde

**Předchozí cesta:** [modul 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Pokud už máte odpovídající zkušenosti se spuštěním serveru a klienta MCP,
pokračujte touto volitelnou etapou. Hodí se znalost Pythonu, terminálu, základů
SQL a proměnných prostředí.
Přečtěte si [úvod](./00-Introduction/README.md), poté postupujte podle cvičení
v daném pořadí. Začněte s [offline testy](./solution/README.md#run-without-external-services)
ještě před zřizováním čehokoli. Budete potřebovat Python a stažení závislostí;
pro offline testy nejsou vyžadovány Azure, PostgreSQL, Docker ani VS Code.

Aplikace zpřístupňuje pojmenované parametrizované operace pouze pro čtení, nikoli neomezené
SQL vytvořené modelem. Lekce o bezpečném dotazování se přesto věnuje introspekci a
analytice, aniž by naznačovala, že filtr klíčových slov SQL představuje bezpečnostní hranici.
Výběr obchodu se provádí explicitně při každém volání; pokud výběr chybí, použije se
požadavek s více koly komunikace (MRTR), nikoli stav připojení.

## Vyberte správné kontroly

Offline testy ověřují **skutečné oficiální SDK**, objevování, JSON-RPC přes stdio,
požadované `resultType`, odmítnutí neplatné verze, všech pět nástrojů, MRTR, ověřování argumentů
a hranice poskytovatele databáze pro ověřování vstupů, protokolování operátora na stderr/a vloženého poskytovatele databáze.
Neověřují **však** RLS v PostgreSQL, kvalitu řazení pgvector, identitu Azure,
dostupnost nasazení Foundry, interoperabilitu s VS Code, sestavení kontejnerů
ani infrastrukturu Azure.

Živý databázový test se spustí pouze tehdy, když proměnná `TEST_DATABASE_URL` určuje již
zřízenou a naplněnou testovací databázi, kterou lze zahodit. Bez tohoto nastavení pytest
živý test přeskočí; k ověření RLS použijte skutečnou databázi. Výchozí příkaz pro testování
nenasazuje cloudové prostředky, nespouští Docker ani nezpůsobuje cloudové poplatky.

## Oficiální odkazy

- [Záznam změn revizí](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Autorizace](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Osvědčené bezpečnostní postupy](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Komunita MCP](https://modelcontextprotocol.io/community/communication)

Po závěrečném projektu pokračujte na [modul 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->