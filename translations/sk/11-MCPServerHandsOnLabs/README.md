# MCP databázové a vyhľadávacie laboratóriá

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Táto voliteľná pokročilá cesta nadväzuje na modul 10 a uplatňuje predchádzajúce koncepty MCP
na maloobchodný scenár. Vytvorte server maloobchodnej analytiky iba na čítanie pomocou PostgreSQL,
zabezpečením na úrovni riadkov (RLS)a vyhľadávaním produktov pomocou Azure OpenAI v Microsoft
Foundry. Použite **CPython 3.13.17**, **mcp 2.3.0**, a voliteľne
**MCP Inspector 2.18.0**.
Pripnuté [závislosti](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) a
[spustiteľné riešenie](./solution/README.md) patria do tohto kurikula.
Generovanie rozšírené o vyhľadávanie (RAG) využíva načítané údaje na ukotvenie odpovede modelu
Požiadavka s viacerými spiatočnými cestami (MRTR) umožňuje serveru požiadať klienta o
chýbajúci vstup pred dokončením operácie.

## Vyberte si ďalšie laboratórium

Týchto 13 laboratórií používa jednu zdieľanú aplikáciu; nejde o samostatné servery. Naplánujte si
45–90 minút na laboratórium, bez času na nastavenie, sťahovanie a zriaďovanie cloudových služieb.
Prvé laboratóriá vysvetľujú návrh; neskoršie nadväzujú na nastavenie a prácu
s databázou. Cvičenia s cloudom a hostiteľom sú voliteľné a vyžadujú ďalšie služby.
Táto výučbová ukážka nie je certifikáciou pre produkčné prostredie.

| Lekcia | Zameranie | Zdroj alebo cvičenie |
| --- | --- | --- |
| [00 Úvod](./00-Introduction/README.md) | Výhody MCP, maloobchodné požiadavky, architektúra, podnikové vzory, technológie | Obchodný prípad a hranice dôvery |
| [01 Architektúra](./01-Architecture/README.md) | Vrstvy, viacnájomnosť, združovanie, životnosť zdrojov, chyby a kompromisy | `server.py`, `retail.py`, `schema.sql` |
| [02 Bezpečnosť](./02-Security/README.md) | RLS, identita Azure, autorizácia, audit, testovanie a reakcia na hrozby | Kontroly principal, kontext obmedzený na transakciu, aktuálny návrh autorizácie HTTP |
| [03 Nastavenie](./03-Setup/README.md) | Nástroje, zriaďovanie Azure, kontajnery, konektivita, riešenie problémov, pracovný postup | Najprv offline nastavenie; voliteľné služby riadené operátorom |
| [04 Databáza](./04-Database/README.md) | Maloobchodná schéma, pgvector, RLS, syntetické údaje, výkon, zálohovanie a obnova | `schema.sql`, `seed.sql`, overenie skutočnej databázy |
| [05 Server](./05-MCP-Server/README.md) | Server SDK, združovanie pripojení, introspekcia, vykonávanie dotazov, kontext, stav, lokálne testovanie | Oficiálne `MCPServer`vyhľadávanie, skladanie stdio |
| [06 Nástroje](./06-Tools/README.md) | Validácia, bezpečné dotazy, introspekcia, analytika, chyby, optimalizácia | Päť smerovaných nástrojov a výber úložiska MRTR |
| [07 Vyhľadávanie](./07-Semantic-Search/README.md) | Vloženia, pgvector, sémantické/hybridné vyhľadávanie, optimalizácia, odporúčania | Adaptér poskytovateľa, príjem údajov, hodnotenie a nástroje na odporúčania |
| [08 Testovanie](./08-Testing/README.md) | Jednotkové/a integračné testy, ladenie, realistická záťaž, monitorovanie, CI | Offline testy protokolu SDK/a voliteľný živý test RLS |
| [09 VS Code](./09-VS-Code/README.md) | Nastavenia hostiteľa, chat, ladenie, prompty, pracovný priestor a viacero serverov | Aktuálna konfigurácia stdio a explicitné argumenty požiadavky |
| [10 Nasadenie](./10-Deployment/README.md) | Viacfázový kontajner, Container Apps, sieťovanie, vysoká dostupnosť PostgreSQL, CI/CD, škálovanie, monitorovanie | Kontajner stdio a podmienené cvičenie vzdialeného nasadenia; voliteľné [laboratórium s dvoma replikami](./10-Deployment/two-replicas/README.md) |
| [11 Monitorovanie](./11-Monitoring/README.md) | Application Insights, denníky, metriky, upozornenia, panely, prevádzkové príručky | Lokálna telemetria a voliteľné cvičenia s cloudovým pozorovateľnosťou |
| [12 Osvedčené postupy](./12-Best-Practices/README.md) | Výkon, zabezpečenie, škálovanie, prevádzka, náklady, komunita | Merateľný záverečný projekt a kritériá prijatia pre produkčné prostredie |

## Začnite tu

**Predchádzajúca cesta:** [modul 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Ak už máte porovnateľné skúsenosti s prevádzkou servera MCP a klienta,
pokračujte touto voliteľnou etapou. Užitočné sú znalosti Pythonu, terminálu, základného
SQL a premenných prostredia.
Prečítajte si [úvod](./00-Introduction/README.md), potom postupujte podľa laboratórií
v danom poradí. Začnite [offline testami](./solution/README.md#run-without-external-services)
skôr, než začnete čokoľvek zriaďovať. Vyžaduje sa Python a stiahnutie závislostí;
na offline testy nie sú potrebné Azure, PostgreSQL, Docker ani VS Code.

Aplikácia sprístupňuje pomenované parametrizované operácie iba na čítanie namiesto neobmedzeného SQL vytváraného modelom.
Lekcia o bezpečnom dopytovaní sa stále venuje introspekcii a
analytike bez naznačovania, že filter kľúčových slov SQL predstavuje bezpečnostnú hranicu.
Výber úložiska je explicitný pri každom volaní; ak výber chýba, použije sa
požiadavka s viacerými spiatočnými cestami (MRTR), nie stav pripojenia.

## Vyberte správne kontroly

Offline testy preverujú **skutočné oficiálne SDK**, vyhľadávanie, JSON-RPC stdio,
povinné `resultType`, odmietnutie verzie, všetkých päť nástrojov, MRTR, validáciu argumentov,
zaznamenávanie operátorských udalostí na stderr a vložené hranice/poskytovateľa databázy.
Nepreukazujú **však** RLS PostgreSQL, kvalitu hodnotenia pgvector, identitu Azure,
dostupnosť nasadenia Foundry, interoperabilitu s VS Code, zostavenie kontajnerov
ani infraštruktúru Azure.

Test živej databázy sa spustí iba vtedy, keď `TEST_DATABASE_URL` označuje už
zriadenú, naplnenú údajmi a určenú na zahodenie laboratórnu databázu. Ak toto nastavenie chýba, pytest
preskočí živý test; na kontrolu RLS použite skutočnú databázu. Predvolený testovací príkaz
nenasadzujú cloudové zdroje, nespúšťa Docker ani nespôsobuje cloudové poplatky.

## Oficiálne referencie

- [Záznam zmien revízií](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Autorizácia](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Osvedčené bezpečnostné postupy](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Komunita MCP](https://modelcontextprotocol.io/community/communication)

Po záverečnom projekte pokračujte na [modul 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->