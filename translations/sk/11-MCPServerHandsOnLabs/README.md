# Laboratóriá MCP pre databázy a vyhľadávanie

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Táto voliteľná, pokročilá cesta nadväzuje na modul 10 a uplatňuje predchádzajúce koncepty MCP
v maloobchodnom scenári. Vytvorte server na analýzu maloobchodných dát iba na čítanie s PostgreSQL,
zabezpečením na úrovni riadkov (RLS), a vyhľadávaním produktov pomocou Azure OpenAI v Microsoft
Foundry. Použite **CPython 3.13.17**, **mcp 2.3.0**, a prípadne
**MCP Inspector 2.18.0**.
Závislosti s pevne určenými verziami [závislosti s pevne určenými verziami](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) a
[spustiteľné riešenie](./solution/README.md) sú súčasťou týchto učebných materiálov.
Generovanie s rozšíreným vyhľadávaním (RAG) využíva získané údaje na ukotvenie
odpovede modelu. Požiadavka s viacerými obojsmernými výmenami (MRTR) umožňuje serveru požiadať klienta o
chýbajúce vstupy pred dokončením operácie.

## Vyberte si ďalšie laboratórium

Týchto 13 laboratórií používa jednu spoločnú aplikáciu; nejde o samostatné servery. Vyhraďte si
45–90 minút na každé laboratórium, bez času na nastavenie, sťahovanie a zriaďovanie cloudových zdrojov.
Úvodné laboratóriá vysvetľujú návrh; neskoršie nadväzujú na nastavenie a prácu
s databázou. Cloudové cvičenia a cvičenia s hostiteľom sú voliteľné a vyžadujú ďalšie služby.
Táto ukážka na výučbu nie je certifikáciou pre produkčné nasadenie.

| Lekcia | Zameranie | Zdroj alebo cvičenie |
| --- | --- | --- |
| [00 Úvod](./00-Introduction/README.md) | Výhody MCP, požiadavky maloobchodu, architektúra, podnikové vzory, technológie | Obchodný prípad a hranice dôvery |
| [01 Architektúra](./01-Architecture/README.md) | Vrstvy, práca s viacerými nájomníkmi, združovanie, životnosť zdrojov, chyby a kompromisy | `server.py`, `retail.py`, `schema.sql` |
| [02 Zabezpečenie](./02-Security/README.md) | RLS, identita Azure, autorizácia, audit, testovanie a reakcia na hrozby | Kontroly princípov, kontext platný len pre transakciu, aktuálny návrh autorizácie HTTP |
| [03 Nastavenie](./03-Setup/README.md) | Nástroje, zriaďovanie Azure, kontajnery, konektivita, riešenie problémov, pracovný postup | Najprv offline nastavenie; voliteľné služby pod kontrolou operátora |
| [04 Databáza](./04-Database/README.md) | Maloobchodná schéma, pgvector, RLS, syntetické údaje, výkon, zálohovanie a obnova | `schema.sql`, `seed.sql`, overenie skutočnej databázy |
| [05 Server](./05-MCP-Server/README.md) | Server SDK, združovanie, introspekcia, vykonávanie dotazov, kontext, stav, lokálne testovanie | Oficiálny `MCPServer`, zisťovanie, skladanie cez stdio |
| [06 Nástroje](./06-Tools/README.md) | Overovanie, bezpečné dotazy, introspekcia, analytika, chyby, optimalizácia | Päť smerovaných nástrojov a výber obchodu pomocou MRTR |
| [07 Vyhľadávanie](./07-Semantic-Search/README.md) | Vloženia, pgvector, sémantické/hybridné vyhľadávanie, optimalizácia, odporúčania | Adaptér poskytovateľa, ingestovanie, hodnotenie a nástroje na odporúčanie |
| [08 Testovanie](./08-Testing/README.md) | Jednotkové/a integračné testy, ladenie, realistické zaťaženie, monitorovanie, CI | Offline SDK/testy protokolu a voliteľný živý test RLS |
| [09 VS Code](./09-VS-Code/README.md) | Nastavenia hostiteľa, chat, ladenie, výzvy, pracovný priestor a viacero serverov | Aktuálna konfigurácia stdio a explicitné argumenty požiadaviek |
| [10 Nasadenie](./10-Deployment/README.md) | Viacfázový kontajner, Container Apps, sieťovanie, vysoká dostupnosť PostgreSQL, CI/CD, škálovanie, monitorovanie | Kontajner stdio a cvičenie s riadeným vzdialeným nasadením; voliteľné [laboratórium s dvoma replikami](./10-Deployment/two-replicas/README.md) |
| [11 Monitorovanie](./11-Monitoring/README.md) | Application Insights, denníky, metriky, upozornenia, panely, prevádzkové príručky | Lokálna telemetria a voliteľné cvičenia s cloudovým monitorovaním |
| [12 Osvedčené postupy](./12-Best-Practices/README.md) | Výkon, zabezpečenie, škálovanie, prevádzka, náklady, komunita | Záverečný projekt s merateľnými kritériami a podmienkami prijatia do produkcie |

## Začnite tu

**Predchádzajúca cesta:** [modul 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Ak už máte porovnateľné skúsenosti s prevádzkou servera a klienta MCP,
pokračujte touto voliteľnou časťou. Užitočná je znalosť Pythonu, terminálu, základov
SQL a premenných prostredia.
Prečítajte si [úvod](./00-Introduction/README.md), potom postupujte podľa laboratórií
v uvedenom poradí. Začnite [offline testami](./solution/README.md#run-without-external-services)
a až potom čokoľvek zriaďujte. Vyžaduje sa Python a stiahnutie závislostí;
na offline testy nie sú potrebné Azure, PostgreSQL, Docker ani VS Code.

Aplikácia sprístupňuje pomenované parametrizované operácie na čítanie namiesto neobmedzených
dotazov SQL vytvorených modelom. Lekcia o bezpečných dotazoch sa stále venuje introspekcii a
analytike bez tvrdenia, že filter kľúčových slov SQL predstavuje bezpečnostnú hranicu.
Výber obchodu sa uvádza explicitne pri každom volaní; ak výber chýba, použije sa
požiadavka s viacerými obojsmernými výmenami (MRTR), nie stav pripojenia.

## Vyberte vhodné kontroly

Offline testy preverujú **skutočné oficiálne SDK**, zisťovanie, JSON-RPC cez stdio,
požadované funkcie `resultType`, odmietnutie verzie, všetkých päť nástrojov, MRTR, overovanie argumentov,
záznamy operátora na stderr a hranice vloženého/poskytovateľa databázy.
Nepreukazujú **však** fungovanie RLS v PostgreSQL, kvalitu hodnotenia pgvector, identitu Azure,
dostupnosť nasadenia Foundry, interoperabilitu s VS Code, zostavenie kontajnerov
ani infraštruktúru Azure.

Živý test databázy sa spustí iba vtedy, keď `TEST_DATABASE_URL` označuje už
zriadenú a naplnenú testovaciu databázu, ktorú možno bezpečne zahodiť. Bez tohto nastavenia pytest
živý test preskočí; na kontrolu RLS použite skutočnú databázu. Predvolený príkaz na testovanie
nenasádza cloudové zdroje, nespúšťa Docker ani nespôsobuje cloudové poplatky.

## Oficiálne referencie

- [Záznam zmien revízie](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Autorizácia](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Osvedčené postupy zabezpečenia](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Komunita MCP](https://modelcontextprotocol.io/community/communication)

Po záverečnom projekte pokračujte na [modul 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->