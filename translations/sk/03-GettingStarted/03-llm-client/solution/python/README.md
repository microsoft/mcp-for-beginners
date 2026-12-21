# Pripojenie modelu k nástrojom MCP

Táto lekcia sa zameriava na [Špecifikácia MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pripojte model k miestnej kalkulačke MCP prostredníctvom klienta Python.

## Čo sa naučíte

Nechajte model vybrať nástroj a vrátiť jeho výsledok, ktorý použije v záverečnej odpovedi.

## Požiadavky

Použite CPython **3.13.17**, **mcp==2.3.0**, a **openai==3.44.0**.
Potrebujete poskytovateľa kompatibilného s OpenAI a nakonfigurovaný model.
Pozrite si [príklad klienta Python](../../../02-client/solution/python/README.md)
na zisťovanie a komunikáciu cez stdio (štandardný vstup a výstup).

## Nastavenie a spustenie

Z tohto adresára:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

V systéme macOS alebo Linux použite `source .venv/bin/activate` a
`[ -e .env ] || cp .env.example .env`. Krok kopírovania zachová existujúci
`.env` súbor.
Vyplňte `OPENAI_BASE_URL`, `OPENAI_API_KEY`a `OPENAI_MODEL` do `.env`.
Použite koncový bod kompatibilný s OpenAI, napríklad koncový bod vášho prostriedku Azure OpenAI
`https://<resource>.openai.azure.com/openai/v1/`a názov nasadeného modelu.
Nikdy neukladajte do systému správy verzií `.env` ani neposielajte prihlasovací údaj poskytovateľa na server MCP.
Súbor uchovávajte v súkromí; požiadavky poskytovateľovi môžu byť spoplatnené.
Poskytovateľ dostane prompt, opisy nástrojov a výsledky nástrojov. Používajte
necitlivé príklady a oboznámte sa so zásadami poskytovateľa pri spracovaní údajov.

```powershell
python client.py
```

Skontrolujte navrhovaný názov nástroja a argumenty a potom zadajte `y` na schválenie
volanie. Zamietnutie alebo neinteraktívny vstup spôsobí bezpečné zlyhanie bez zavolania
nástroja. Klient vypíše konečnú odpoveď modelu do `Add 2 to 20`. Správny
aritmetický výsledok je `22`, no formulácia a správanie modelu sa môžu líšiť.

Klient spúšťa `server.py` cez stdio a explicitne zisťuje moderný
server, oznamuje modelu schémy svojich nástrojov a pred vykonaním vybraného nástroja MCP sa pýta na potvrdenie
nástroja a vracia jeho výsledok poskytovateľovi na vytvorenie konečnej odpovede.
Neznáme názvy nástrojov a nesprávne formátované argumenty JSON spôsobujú explicitnú chybu.

## Riešenie problémov

Ak požadovaná `OPENAI_` premenná chýba, skontrolujte, či sa `.env` nachádza v tomto
adresári a obsahuje koncový bod, kľúč API a názov nasadeného modelu. Ak
poskytovateľ odmietne požiadavku, skontrolujte tieto hodnoty a dostupnosť
nasadenia bez zdieľania kľúča.

## Čo sa naučíte a overíte

Model vyberie nástroj; klient MCP ho vykoná. Schéma nástroja opisuje
jeho vstupné parametre. Ponechanie pôvodného volania nástroja asistenta a jeho
`tool_call_id` (identifikátora spájajúceho výsledok s volaním) v konverzácii s
poskytovateľom umožňuje modelu použiť výsledok namiesto hádania.

Spustite [zdieľané testy Pythonu](../../../tests/python/README.md) z
koreňového adresára repozitára. Falošný offline poskytovateľ posiela požiadavky `add(2, 20)` prostredníctvom
skutočného klienta SDK a overuje, že sa `22` vracia poskytovateľovi.
Živé spustenie v cloude vyžaduje prihlasovacie údaje poskytovateľa a nasadený model.

Vzor zdrojového kódu: [oficiálny klient SDK](https://py.sdk.modelcontextprotocol.io/client/).

## Overte svoje porozumenie

Kto vykonáva nástroj vybraný modelom? Klient MCP zavolá server MCP,
a potom vráti výsledok modelu.

## Zhrnutie

Klient vykoná nástroj vybraný modelom a vráti jeho výsledok modelu.

## Čo ďalej

Pokračujte témou [používanie servera vo VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->