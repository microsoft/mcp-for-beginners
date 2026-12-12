# Laboratórium 2: Pripojenie prehliadačového agenta k moderným nástrojom MCP

Vytvorte agenta na automatizáciu prehliadača, ktorý vyhľadáva nástroje, prechádza stránku pomocou
Playwrightu a voliteľne odosiela výsledky nástrojov modelu Microsoft Foundry.
Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Úroveň:** Stredne pokročilá. **Čas:** 45–90 minút bez nastavenia, sťahovania
a zriaďovania cloudových prostriedkov.

## Vzdelávacie ciele

- Rozlíšiť hostiteľa agenta, klienta MCP, server a API poskytovateľa modelu.
- Zistiť možnosti servera bez staršieho inicializačného handshakeu.
- Prejsť stránku a extrahovať viditeľný obsah pomocou skutočného bezhlavého prehliadača.
- Previesť typované schémy a výsledky nástrojov MCP na správy pre poskytovateľa modelu.
- Obmedziť oprávnenia, náklady a slučky volaní nástrojov.

## Predpoklady

Dokončite [Laboratórium 1](../lab1/README.md), potom nainštalujte CPython **3.13.17**.
V ukážke sú pevne určené verzie MCP SDK **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
a voliteľného debugpy **1.8.22**. Príkazy na inštaláciu, oba transporty a testy
nájdete v [spustiteľnej ukážke](code/README.md).

## Ako funguje nástroj prehliadača

Tento [server prehliadača](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) používa Python SDK a obaľuje
rozhranie Chromium API z Playwrightu. Playwright ovláda prehliadač z Pythonu.
Jediný nástroj servera, `inspect_lesson_page`, načíta pribalenú stránku
pomocou zachytávania požiadaviek v Playwrighte; všetky ostatné požiadavky prehliadača sa
zrušia. Nie je potrebný žiadny účet, scraping webu, nahrávanie súborov ani úprava skutočných stránok.
Ide o zámerne obmedzený adaptér prehliadača, nie o náhradu
všetkých nástrojov z externého projektu Playwright MCP.

## Spustenie a preskúmanie agenta

1. Postupujte podľa [pokynov na nastavenie ukážky](code/README.md#install-and-run) a spustite `agent.py`
   bez `--model`.
2. Nájdite `MCP 2026-07-28` a `"resultType": "complete"` vo výstupe.
   Štruktúrovaný výsledok má názov `MCP browser lesson` a tri
   nadpisy: `Browser automation with MCP`, `Discover`, a `Inspect`.
3. Porovnajte vrátený text so súborom [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Zmeňte
   text v lokálnej kópii, znova spustite agenta a pozorujte zmenený výstup.
   Potom obnovte pôvodný text.

Otvorte [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Pripojenie používa pevne určenú hodnotu
`mode="2026-07-28"` a explicitne odosiela `client.session.send_discover("2026-07-28")`
, potom overí a prijme odpoveď. Výsledok zisťovania z vyrovnávacej pamäte alebo syntetický
výsledok nie je dostatočným dôkazom odpovede servera.
SDK označí každú požiadavku verziou protokolu a možnosťami klienta;
neexistuje žiadny inicializačný handshake ani implicitná relácia protokolu.

Integrácia modelu vypíše nástroje, odovzdá každé `input_schema` poskytovateľovi,
zaznamená ID volaní nástrojov asistenta, zavolá vybraný nástroj a potom vráti
úplný štruktúrovaný výsledok v zodpovedajúcej správe nástroja. Neznáme nástroje a
nesprávne argumenty spôsobia explicitné zlyhanie. Slučka je obmedzená na osem kôl modelu.

## Pripojenie modelu alebo vizuálneho hostiteľa

Táto [voliteľná cesta s modelom](code/README.md#optional-microsoft-foundry-inference)
používa Azure OpenAI v Microsoft Foundry Models prostredníctvom `/openai/v1/` API. Vlastný
názov nasadenia zadajte cez `AZURE_OPENAI_DEPLOYMENT`. Spustením s `--model`
súhlasíte s nákladmi na inferenciu; predvolené spustenie ich nespôsobuje.

Pre vizuálneho desktopového hostiteľa spustite `browser_server.py http` a pridajte vlastný
server Streamable HTTP na adrese `http://127.0.0.1:3001/mcp`. Použite
[Inspector 2.18.0](../inspector/README.md) alebo verziu Toolkit, ktorá podporuje
aktuálny protokol. Nevyberajte všetky nástroje z externého katalógu len
preto, aby pripojenie fungovalo. Overte zisťovanie a povoľte iba nástroj potrebný
na toto cvičenie.

Ak hostiteľ stále odosiela `initialize`, nepreukazuje tým použitie aktuálnej
protokolovej cesty tohto laboratória. Namiesto tichého prechodu na staršiu verziu použite klienta Python s pevne určenou verziou.
Vzdialení agenti hostovaní vo Foundry nemajú prístup k tomuto lokálnemu koncovému bodu.

## Testovanie a zamyslenie

Z adresára modulu použite [úplný testovací príkaz](../README.md#install-and-test-the-complete-module).
Test prehliadača spúšťa skutočné Chromium nad pribalenou testovacou stránkou; testy poskytovateľa
používajú skutočné OpenAI SDK s typovanými odpoveďami HTTP a skutočným smerovaním nástrojov MCP.
Nepoužívajú sa žiadne cloudové prihlasovacie údaje.

Vysvetlite, ktorá hranica bráni tomu, aby sa obsah stránky stal pokynmi,
prečo tento nástroj nemá parameter pre ľubovoľnú URL a ako sa
`resultType`/`structuredContent` polia líšia od chatových správ poskytovateľa.

**Kontrola:** Model prijíma text stránky ako nedôveryhodné údaje nástroja, zatiaľ čo
server obmedzuje navigáciu na pribalenú stránku. Výsledok MCP opisuje
volanie nástroja; správy poskytovateľa prenášajú konverzáciu a odpoveď nástroja.
Samotné pokyny modelu nepredstavujú hranicu vynucovania.

Ak Chromium chýba, znova spustite príkaz na inštaláciu prehliadača v prostredí
ukážky. Pri chybách pripojenia alebo poskytovateľa si pozrite
[riešenie problémov s ukážkou](code/README.md#troubleshooting).

Objavili ste server a preskúmali stránku s obmedzeným prístupom. Vráťte sa na
predchádzajúcu lekciu: [Laboratórium 1](../lab1/README.md), alebo pokračujte na
[Laboratórium 3: Vytvorenie a ladenie servera počasia](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->