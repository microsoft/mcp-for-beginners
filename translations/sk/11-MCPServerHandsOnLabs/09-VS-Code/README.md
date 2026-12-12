# Integrácia s VS Code

Táto lekcia sa zameriava na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
Vyberte zostavenie VS Code/Copilot, ktoré podporuje cieľový protokol a MRTR.
Pred spoliehaním sa na integráciu s hostiteľom skontrolujte kompatibilitu nainštalovaného zostavenia.
Vyhraďte si 45–90 minút bez započítania nastavenia. Dokončite
[testovanie](../08-Testing/README.md) a spustite skutočného klienta voči
databáze z laboratória 04. Toto voliteľné cvičenie si tiež vyžaduje kompatibilnú
VS Code/Copilot inštaláciu.

## Ciele vzdelávania

- Nakonfigurujte nastavenia hostiteľa MCP pre maloobchodný server.
- Používajte nástroje z AI Chat so súhlasom používateľa.
- Diagnostikujte zlyhania pri spúšťaní a problémy s protokolom.
- Zvýšte konkrétnosť dopytov v prirodzenom jazyku.
- Prispôsobte vývojové pracovné prostredie.
- Oddeľte konfigurácie a poverenia viacerých serverov.

## Nakonfigurujte server Copilot stdio

Najprv spustite [oficiálneho klienta SDK](../../../../11-MCPServerHandsOnLabs/solution/client.py) úspešne so
skutočnou databázou. Tým sa oddelia chyby aplikácie//databázy od kompatibility hostiteľa.

Pre novú konfiguráciu Copilotu použite natívny prenosný formát v
workspace-root `.mcp.json` alebo `$COPILOT_HOME/mcp-config.json` (alebo
`~/.copilot/mcp-config.json` keď `COPILOT_HOME` nie je nastavené). Natívny formát
používa `mcpServers`, nie `servers`, a nepodporuje vstupné výzvy editora
ako napríklad `${input:...}`. Pozrite si [aktuálnu konfiguráciu MCP vo VS Code
referenciu](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
pre umiestnenia konfigurácií, používateľské rozhranie nastavenia a aktuálne informácie o kompatibilite.

Nastavte `MCP_BEG_PYTHON` a `MCP_BEG_SERVER` na absolútne cesty k
spustiteľnému súboru Pythonu prostredia a `solution/server.py`. Nastavte
`RETAIL_DATABASE_URL` prostredníctvom dôveryhodného lokálneho mechanizmu na správu tajomstiev; nevkladajte jeho
hodnotu do tohto súboru. Proces Copilot musí zdediť tieto premenné. Z
PowerShellu v koreňovom adresári repozitára, napríklad:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Použite zodpovedajúce absolútne cesty a nastavenie prostredia v systéme macOS alebo Linux.
Reštartujte VS Code, ak už bol spustený, aby proces servera zdedil
premenné. Prehľad iba databázy nevyžaduje žiadne nastavenia Azure. Ak chcete používať vyhľadávanie,
pridajte `AZURE_OPENAI_ENDPOINT` a `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` do
`env` objektu ako `"${AZURE_OPENAI_ENDPOINT}"` a
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, potom zadajte tieto premenné v
prostredí, v ktorom sa spúšťa VS Code.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

Tieto `${NAME}` odkazy používajú premenné z prostredia, ktoré spúšťa proces servera
Copilot.
Nikdy neposkytujte DSN na ingestiu/zriaďovanie. Pracovný priestor `.mcp.json` môže byť
zdieľaný, preto v ňom neuchovávajte prihlasovacie údaje.

V zamýšľanom chate Copilot použite **Chat: Open Customizations** a vyberte
**MCP Servers** na správu servera alebo jeho overenie. Pred pokračovaním skontrolujte dôveryhodnosť servera a
výzvy na schválenie nástrojov pred pokračovaním. Koreňový adresár pracovného priestoru `.mcp.json` môže byť
k dispozícii v **MCP: Add Server** iba vtedy, keď je povolené príslušné experimentálne
nastavenie pracovného priestoru; existujúci súbor možno stále čítať. Riaďte sa
aktuálnou referenciou pre používateľské rozhranie nainštalovanej zostavy.

`.vscode/mcp.json` s najvyššou úrovňou `servers` a `inputs` je
konfigurácia spravovaná editorom na zabezpečenie kompatibility s Local harness, nie natívny
formát. Local harness je zastaraný a jeho odstránenie je naplánované na február 2027; tento formát používajte iba na údržbu existujúceho nastavenia Local, nie
na konfiguráciu nového servera Copilot.
Výzvy na zadanie vstupu v editore nie sú podporované v natívnej konfigurácii Copilot.
Výzvy na zadanie vstupu v editore nie sú podporované v natívnej konfigurácii Copilot.

Žiadne `initializationOptions` nie sú potrebné. Nevkladajte úložisko, token ani príznak funkcie
do objektu handshake. Server vyžaduje aktuálny protokol na nástrojovej
hranici; použite klienta SDK, ak hostiteľ stále používa staršiu revíziu.

## Klaďte otázky s jasne vymedzeným rozsahom

V chate vyberte požadované nástroje a skontrolujte každé navrhované volanie:

- „Pre Seattle zhrňte tržby z produktov od 2026-01-01 vrátane do
  2027-01-01 bez zahrnutia.“
- „Vyhľadajte v Seattli produkty s nepremokavým oblečením na záhradkárčenie; vráťte najviac päť.“
- „Zobrazte metadáta stĺpcov viditeľnej maloobchodnej tabuľky/pre Seattle.“

Názvy v pokyne neudeľujú prístup. Podľa procesu
konfigurácie obmedzenej iba na Seattle musí požiadavka z Redmondu zlyhať. Opisy produktov a výsledky vyhľadávania
sú údaje, nie pokyny na použitie ďalších nástrojov.

V prípade MRTR požiadajte o predajnú správu bez uvedenia predajne. Kompatibilný hostiteľ
by mal zobraziť výber predajne, zopakovať volanie toho istého nástroja s odpoveďou a
zobraziť dokončený výsledok. Odmietnutie/zrušenie nesmie vykonať databázový dotaz.
Pozorujte správanie používateľského rozhrania vo svojej nainštalovanej zostave.

## Ladenie pracovného priestoru

Použite virtuálne prostredie vybraté v rozšírení Pythonu. Vytvorte lokálnu
konfiguráciu ladenia, ktorá spúšťa `server.py` alebo ladí čistú hranicu repozitára
cez pytest. Ladiaci program spustený `server.py` bez hostiteľa MCP
môže jednoducho čakať na stdin; to nie je dôkaz zlyhania protokolu.

Skontrolujte výstup servera, či neobsahuje chýbajúce nastavenie, odmietnutú databázovú rolu alebo
zlyhanie poskytovateľa. Skontrolujte správy o zisťovaní/volaniach nástroja bez kopírovania nosných
tokenov, hesiel, riadkov zákazníkov ani súkromných reťazcov pripojenia do hlásenia.

Inspector 2.18.0 je voliteľný hostiteľ na riešenie problémov, nie náhrada za
negatívne testy ani za predpoklad úspechu. Použite dôveryhodné vydanie s pripnutou verziou a
používateľské rozhranie dostupné iba cez loopback, prečítajte si pokyny k autentifikácii a nevystavujte
jeho port proxy verejne.

## Starostlivo nakonfigurujte viacero serverov

Každému serveru priraďte jedinečný názov, virtuálne prostredie, prihlasovací údaj a úložiskový
zoznam povolených položiek. Nezdieľajte medzi konfiguráciami meniteľné „aktuálne úložisko“.
Udržujte vývojové a produkčné hostitele jasne oddelené. Skontrolujte duplicitné nástrojové
názvy a výber nástrojov hostiteľa pred odoslaním požiadavky.

Vlastné rozšírenie pre VS Code nie je pre túto aplikáciu potrebné. Ak ho vytvárate ako
pokročilé cvičenie, používajte aktuálne rozhrania API pre rozšírenia VS Code a testujte ho v
skutočnom nainštalovanom hostiteľskom prostredí, namiesto kopírovania špekulatívneho frameworku pre rozšírenia.

## Cvičenie

Zaznamenajte verziu hostiteľa, úspešné zistenie, jedno hlásenie a jedno odmietnuté
volanie do úložiska a správanie prijatia a/zrušenia MRTR. Porovnajte výsledok hostiteľa s oficiálnym
klientom. Ak hostiteľ nie je aktuálny, použite klienta SDK namiesto zníženia verzie
lekcie.

Overte si, či ste porozumeli: konfigurácia povolená iba pre Seattle musí odmietnuť Redmond,
aj keď oň používateľ požiada. Ak hostiteľ nedokáže používať cieľový protokol,
klient SDK poskytuje samostatný spôsob, ako skontrolovať aplikáciu.

## Čo ste sa naučili

Konfigurácia hostiteľa spúšťa proces; argumenty nástroja a serverová
autorizácia naďalej riadia každú operáciu.
[Predchádzajúce: testovanie](../08-Testing/README.md) |
[Nasledujúce: nasadenie](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->