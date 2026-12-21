# Lab 2: Pripojenie agenta prehliadača k moderným nástrojom MCP

Vytvorte agenta na automatizáciu prehliadača, ktorý vyhľadáva nástroje a prechádza stránku pomocou
Playwright a voliteľne odosiela výsledky nástrojov modelu Microsoft Foundry.
Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Úroveň:** Stredne pokročilá. **Čas:** 45–90 minút bez započítania prípravy, sťahovania
a zriaďovania cloudových služieb.

## Ciele vzdelávania

- Rozlišovať medzi hostiteľom agenta, klientom MCP, serverom a rozhraním API poskytovateľa modelu.
- Zisťovať možnosti servera bez zastaraného inicializačného podania rúk.
- Prechádzať stránku a získavať viditeľný obsah pomocou skutočného bezhlavého prehliadača.
- Konvertovať typované schémy nástrojov MCP a výsledky na správy pre poskytovateľa modelu.
- Obmedziť povolenia, náklady a slučky volaní nástrojov.

## Predpoklady

Dokončite [Lab 1](../lab1/README.md), potom nainštalujte CPython **3.13.17**.
Vzorová aplikácia používa konkrétnu verziu súpravy SDK MCP **2.3.0**, Playwright **1.65.2**, súpravy SDK OpenAI **3.59.0**,
a voliteľne debugpy **1.8.22**. Príkazy na inštaláciu, oba prenosové protokoly a testy
nájdete v [spustiteľnej vzorovej aplikácii](code/README.md).

## Ako funguje nástroj prehliadača

Server [prehliadača](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) používa súpravu SDK pre Python a obaluje
rozhranie API Chromium v Playwright. Playwright ovláda prehliadač z Pythonu. Jediný nástroj servera,
s názvom `inspect_lesson_page`, načíta pribalenú stránku
prostredníctvom zachytávania požiadaviek Playwright; všetky ostatné požiadavky prehliadača sa
zrušia. Netreba účet, sťahovať obsah webových stránok, nahrávať súbory ani upravovať skutočné stránky.
Ide o zámerne obmedzený adaptér prehliadača, nie o náhradu
všetkých nástrojov v externom projekte Playwright MCP.

## Spustenie a kontrola agenta

1. Postupujte podľa pokynov na [nastavenie vzorovej aplikácie](code/README.md#install-and-run) a spustite `agent.py`
   bez `--model`.
2. Vyhľadajte `MCP 2026-07-28` a `"resultType": "complete"` vo výstupe.
   Štruktúrovaný výsledok obsahuje názov `MCP browser lesson` a tri
   nadpisy: `Browser automation with MCP`, `Discover`, a `Inspect`.
3. Porovnajte vrátený text so súborom [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Zmeňte
   text v miestnej kópii, znova spustite agenta a všimnite si zmenený výstup.
   Potom obnovte pôvodný text.

Otvorte súbor [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Pripojenie nastavuje
`mode="2026-07-28"` a odosiela `client.session.send_discover("2026-07-28")`
explicitne, potom overí a použije odpoveď. Výsledok zisťovania z vyrovnávacej pamäte alebo syntetický výsledok
nie je dostatočným dôkazom odpovede servera.
Súprava SDK označuje každú požiadavku verziou protokolu a možnosťami klienta;
nepoužíva sa inicializačné podanie rúk ani implicitná protokolová relácia.

Integrácia modelu vypíše nástroje a každý z nich odovzdá `input_schema` poskytovateľovi,
zaznamená ID volaní nástrojov asistenta, zavolá vybraný nástroj a potom vráti
úplný štruktúrovaný výsledok v zodpovedajúcej správe nástroja. Neznáme nástroje a
nesprávne formátované argumenty spôsobia explicitnú chybu. Slučku obmedzuje osem kôl modelu.

## Pripojenie modelu alebo vizuálneho hostiteľa

Voliteľná [cesta modelu](code/README.md#optional-microsoft-foundry-inference)
používa Azure OpenAI v rámci Microsoft Foundry Models cez rozhranie `/openai/v1/` API. Zadajte názov
vlastného nasadenia pomocou `AZURE_OPENAI_DEPLOYMENT`. Spustením s `--model`
súhlasíte s nákladmi za inferenciu; predvolené spustenie ich nevyvolá.

Ak chcete použiť vizuálneho hostiteľa na počítači, spustite `browser_server.py http` a pridajte vlastný server
Streamable HTTP na adrese `http://127.0.0.1:3001/mcp`. Použite
[Inspector 2.18.0](../inspector/README.md) alebo verziu Toolkit, ktorá podporuje
aktuálny protokol. Nevyberajte všetky nástroje z externého katalógu len
preto, aby pripojenie fungovalo. Overte vyhľadávanie nástrojov a povoľte iba ten, ktorý potrebujete
na toto cvičenie.

Ak hostiteľ stále odosiela `initialize`, nedokazuje tým, že používa aktuálnu cestu protokolu z tejto lekcie.
Použite pripnutého klienta Python namiesto tichého prechodu na staršiu verziu.
Agenti hostovaní vzdialene v Foundry nemajú prístup k tomuto koncovému bodu so spätnou slučkou.

## Testovanie a zamyslenie

V adresári modulu použite [úplný príkaz na testovanie](../README.md#install-and-test-the-complete-module).
Test prehliadača spúšťa skutočný Chromium s pribalenou testovacou stránkou; testy poskytovateľa
používajú skutočnú súpravu SDK OpenAI s typovanými odpoveďami HTTP a skutočným smerovaním nástrojov MCP.
Nepoužijú sa žiadne cloudové prihlasovacie údaje.

Vysvetlite, ktorá hranica bráni tomu, aby sa obsah stránky považoval za pokyny,
prečo tento nástroj nemá ľubovoľný parameter URL a ako sa
`resultType`/`structuredContent` polia líšia od správ chatu poskytovateľa.

**Kontrola:** Model prijíma text stránky ako nedôveryhodné údaje nástroja, zatiaľ čo
server obmedzuje navigáciu na svoju pribalenú stránku. Výsledok MCP opisuje
volanie nástroja; správy poskytovateľa obsahujú konverzáciu a odpoveď nástroja.
Samotné pokyny pre model nie sú hranicou vynucovania.

Ak chýba Chromium, znova spustite príkaz na inštaláciu prehliadača v prostredí
vzorovej aplikácie. Pri problémoch s pripojením alebo poskytovateľom si pozrite
[pokyny na riešenie problémov vo vzorovej aplikácii](code/README.md#troubleshooting).

Vyhľadali ste server a skontrolovali stránku s obmedzeným obsahom. Vráťte sa na
predchádzajúcu lekciu: [Lab 1](../lab1/README.md), alebo pokračujte na
[Lab 3: Vytvorenie a ladenie servera počasia](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->