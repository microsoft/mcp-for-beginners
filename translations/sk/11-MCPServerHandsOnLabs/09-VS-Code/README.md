# Integrácia VS Code

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
Vyberte zostavu VS Code/Copilot, ktorá podporuje cieľový protokol a MRTR.
Predtým, než sa budete spoliehať na integráciu s hostiteľom, overte kompatibilitu nainštalovanej zostavy.
Vyhraďte si 45–90 minút bez započítania prípravy. Dokončite
[testovanie](../08-Testing/README.md) a spustite skutočného klienta voči
databáze z laboratória 04. Toto voliteľné cvičenie tiež vyžaduje kompatibilnú
inštaláciu VS Code/Copilotu.

## Ciele vzdelávania

- Nakonfigurujte nastavenia hostiteľa MCP pre maloobchodný server.
- Používajte nástroje z AI Chat so súhlasom používateľa.
- Ladte zlyhania pri spúšťaní a zlyhania protokolu.
- Zvýšte konkrétnosť dopytov v prirodzenom jazyku.
- Prispôsobte vývojové pracovné prostredie.
- Oddeľte konfigurácie a prihlasovacie údaje pre viacero serverov.

## Konfigurácia servera Copilot stdio

Najprv spustite [oficiálneho klienta SDK](../../../../11-MCPServerHandsOnLabs/solution/client.py) úspešne so
skutočnou databázou. Tým oddelíte chyby aplikácie/databázy od problémov s kompatibilitou hostiteľa.

Pri novej konfigurácii Copilota použite natívny prenosný formát v adresári
workspace-root `.mcp.json` alebo `$COPILOT_HOME/mcp-config.json` (alebo
`~/.copilot/mcp-config.json` keď `COPILOT_HOME` nie je nastavené). Natívny formát
používa `mcpServers`, nie `servers`, a nepodporuje výzvy na zadávanie vstupu v editore
ako napríklad `${input:...}`. Pozrite si [aktuálny dokument ku konfigurácii MCP vo VS Code
s referenčnými informáciami](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
o umiestneniach konfigurácie, používateľskom rozhraní nastavenia a aktuálnych podrobnostiach o kompatibilite.

Nastavte `MCP_BEG_PYTHON` a `MCP_BEG_SERVER` na absolútne cesty k
spustiteľnému súboru Pythonu prostredia a `solution/server.py`. Nastavte
`RETAIL_DATABASE_URL` pomocou dôveryhodného lokálneho mechanizmu na správu tajomstiev; nevkladajte jeho
hodnotu do tohto súboru. Proces Copilot musí zdediť tieto premenné. V
PowerShelli v koreňovom adresári repozitára napríklad:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Použite ekvivalentné absolútne cesty a nastavenie prostredia v systémoch macOS alebo Linux.
Reštartujte VS Code, ak už bol spustený, aby proces servera zdedil
premenné. Prehľad určený iba pre databázu nevyžaduje nastavenia Azure. Ak chcete používať vyhľadávanie,
pridajte `AZURE_OPENAI_ENDPOINT` a `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` do
`env` objektu ako `"${AZURE_OPENAI_ENDPOINT}"` a
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, potom nastavte tieto premenné v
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

Tieto `${NAME}` odkazy používajú premenné z prostredia, v ktorom sa spúšťa
proces servera Copilot.
Nikdy neposkytujte ingestný/zriaďovací DSN. Pracovný priestor `.mcp.json` možno
zdieľať, preto v ňom neuchovávajte prihlasovacie údaje.

V príslušnom chate Copilot použite **Chat: Otvoriť prispôsobenia** a vyberte
**Servery MCP** na správu servera alebo overenie jeho nastavení. Skontrolujte prípadné upozornenia týkajúce sa dôveryhodnosti servera a
výzvy na schválenie nástrojov pred pokračovaním. Koreň pracovného priestoru `.mcp.json` môže byť
ponúkaný v **MCP: Pridať server** iba vtedy, keď je povolené príslušné experimentálne
nastavenie pracovného priestoru; existujúci súbor možno stále čítať. Riaďte sa
aktuálnou referenčnou dokumentáciou používateľského rozhrania nainštalovanej zostavy.

`.vscode/mcp.json` s najvyššou úrovňou `servers` a `inputs` je
konfigurácia spravovaná editorom na zaistenie kompatibility s Local harnessom, nie natívny
formát Copilotu. Local harness je zastaraný a jeho odstránenie je naplánované na
február 2027; tento formát používajte iba na zachovanie existujúceho nastavenia Local, nie
na konfiguráciu nového servera Copilot.
V natívnej konfigurácii Copilot nie sú podporované vstupné výzvy editora.

Nie `initializationOptions` sú potrebné. Nevkladajte store, token ani príznak funkcie
do objektu handshake. Server vyžaduje aktuálny protokol na hranici nástroja; použite klienta SDK, ak hostiteľ stále používa staršiu
revíziu.

## Pýtajte sa konkrétne vymedzené otázky

V čete vyberte požadované nástroje a skontrolujte každý navrhovaný hovor:

- „Pre Seattle zhrňte tržby z produktov od 2026-01-01 vrátane do
  2027-01-01 bez zahrnutia.“
- „Vyhľadajte produkty v Seattli: nepremokavé záhradné oblečenie; vráťte najviac päť výsledkov.“
- „Zobrazte viditeľnú maloobchodnú tabuľku/metadáta stĺpcov pre Seattle.“

Názvy v prompte neposkytujú prístup. Pri procese dostupnom iba v Seattli
musí požiadavka z Redmondu v konfigurácii zlyhať. Popisy produktov a výsledky vyhľadávania
sú údaje, nie pokyny na použitie ďalších nástrojov.

V prípade MRTR požiadajte o predajný prehľad bez uvedenia predajne. Kompatibilný hostiteľ
by mal zobraziť výber predajne, zopakovať volanie toho istého nástroja s odpoveďou a
zobraziť dokončený výsledok. Odmietnutie/zrušenie nesmie vykonať databázový dotaz.
Sledujte správanie používateľského rozhrania vo svojom nainštalovanom zostavení.

## Ladenie pracovného priestoru

Použite virtuálne prostredie vybraté v rozšírení Python. Vytvorte lokálnu
konfiguráciu ladenia, ktorá spúšťa `server.py` alebo ladí čistú repozitárovú
hranicu cez pytest. Ladiaci program spúšťajúci `server.py` bez hostiteľa MCP
môže jednoducho čakať na stdin; to nie je dôkaz zlyhania protokolu.

Skontrolujte výstup servera, či neobsahuje chýbajúce nastavenie, odmietnutú databázovú rolu alebo
zlyhanie poskytovateľa. Skontrolujte správy o volaní nástroja discovery/bez kopírovania bearer
tokenov, hesiel, zákazníckych záznamov ani súkromných pripájacích reťazcov do hlásenia.

Inspector 2.18.0 je voliteľný hostiteľ na riešenie problémov, nie náhrada za
negatívne testy ani za predpoklad úspechu. Používajte dôveryhodnú pripnutú verziu a
používateľské rozhranie dostupné iba cez loopback, preštudujte si pokyny na overenie totožnosti a nevystavujte
jeho proxy port verejne.

## Zámerne nakonfigurujte viacero serverov

Každému serveru priraďte jedinečný názov, virtuálne prostredie, prihlasovací údaj a úložisko
zoznam povolených položiek. Nezdieľajte medzi konfiguráciami meniteľné „aktuálne úložisko“.
Vývojové a produkčné hostitele držte jasne oddelené. Skontrolujte duplicitné názvy nástrojov
a výber nástrojov hostiteľa pred odoslaním požiadavky.

Táto aplikácia nevyžaduje vlastné rozšírenie pre VS Code. Ak ho vytvárate ako
pokročilé cvičenie, používajte aktuálne rozhrania API rozšírení VS Code a testujte ho v
skutočne nainštalovanom hostiteľovi namiesto kopírovania špekulatívneho frameworku rozšírení.

## Cvičenie

Zaznamenajte verziu hostiteľa, úspešné vyhľadanie, jedno hlásenie, jedno volanie odmietnutia úložiska
a správanie pri prijatí MRTR a/zrušení. Porovnajte výsledok hostiteľa s oficiálnym
klientom. Ak hostiteľ nie je aktuálny, použite klienta SDK namiesto zníženia verzie
lekcie.

Overte si porozumenie: konfigurácia obmedzená iba na Seattle musí odmietnuť Redmond,
aj keď oň používateľ požiada. Ak hostiteľ nedokáže použiť cieľový protokol,
klient SDK poskytuje samostatný spôsob kontroly aplikácie.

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