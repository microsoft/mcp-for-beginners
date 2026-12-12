# Pripojenie modelu k nástrojom MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pripojte model k lokálnej kalkulačke MCP prostredníctvom klienta v Pythone.

## Čo sa naučíte

Necháte model vybrať nástroj a vrátiť jeho výsledok, ktorý použije v záverečnej odpovedi.

## Predpoklady

Používajte CPython **3.13.17**, **mcp==2.3.0**, a **openai==3.44.0**.
Potrebujete poskytovateľa kompatibilného s OpenAI a nakonfigurovaný model.
Pozrite si [príklad klienta v Pythone](../../../02-client/solution/python/README.md)
na vyhľadávanie a prácu cez stdio (štandardný vstup a výstup).

## Nastavenie a spustenie

V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

V systéme macOS alebo Linux použite `source .venv/bin/activate` a
`[ -e .env ] || cp .env.example .env`. Krok kopírovania zachová existujúci
`.env` súbor.
Vyplňte `OPENAI_BASE_URL`, `OPENAI_API_KEY`a `OPENAI_MODEL` v `.env`.
Použite koncový bod kompatibilný s OpenAI, napríklad koncový bod vášho prostriedku Azure OpenAI
`https://<resource>.openai.azure.com/openai/v1/`, a názov nasadeného modelu.
Nikdy neukladajte do úložiska `.env` ani neposielajte prihlasovacie údaje poskytovateľa serveru MCP.
Súbor uchovávajte v súkromí; požiadavky poskytovateľovi môžu byť spoplatnené.
Poskytovateľ dostáva prompt, opisy nástrojov a výsledky nástrojov. Používajte
necitlivé príklady a prečítajte si pravidlá poskytovateľa týkajúce sa spracovania údajov.

```powershell
python client.py
```

Skontrolujte navrhnutý názov nástroja a argumenty a potom zadajte `y` na schválenie
volania. Zamietnutie alebo neinteraktívny vstup bezpečne ukončí operáciu bez zavolania
nástroja. Klient vypíše konečnú odpoveď modelu do `Add 2 to 20`. Správny
aritmetický výsledok je `22`, ale formulácia a správanie modelu sa môžu líšiť.

Klient spustí `server.py` cez stdio, explicitne vyhľadá moderný
server, sprístupní modelu schémy jeho nástrojov, pred vykonaním vybraného nástroja MCP si vyžiada potvrdenie
a vráti výsledok nástroja poskytovateľovi, aby vytvoril konečnú odpoveď.
Neznáme názvy nástrojov a nesprávne formátované argumenty JSON spôsobia explicitnú chybu.

## Riešenie problémov

Ak chýba požadovaná `OPENAI_` premenná, skontrolujte, či sa súbor `.env` nachádza v tomto
adresári a obsahuje koncový bod, kľúč API a názov nasadeného modelu. Ak
poskytovateľ odmieta požiadavku, skontrolujte tieto hodnoty a
dostupnosť nasadenia bez zdieľania kľúča.

## Čo ste sa naučili a overili

Model vyberie nástroj; klient MCP ho vykoná. Schéma nástroja opisuje
jeho vstupné parametre. Ak zachováte pôvodné volanie nástroja asistenta a jeho
`tool_call_id` (identifikátor, ktorý prepája výsledok s volaním) v konverzácii s poskytovateľom
model môže použiť výsledok namiesto toho, aby ho hádal.

Spustite [spoločné testy v Pythone](../../../tests/python/README.md) z
koreňového adresára úložiska. Offline simulátor poskytovateľa odosiela požiadavky `add(2, 20)` prostredníctvom
skutočného klienta SDK a overuje, že sa `22` vráti poskytovateľovi.
Živé spustenie v cloude vyžaduje prihlasovacie údaje poskytovateľa a nasadený model.

Vzor zdrojového kódu: [oficiálny klient SDK](https://py.sdk.modelcontextprotocol.io/client/).

## Overte si porozumenie

Kto vykonáva nástroj vybraný modelom? Klient MCP zavolá server MCP
a potom vráti výsledok modelu.

## Zhrnutie

Klient vykoná nástroj vybraný modelom a vráti jeho výsledok modelu.

## Čo ďalej

Pokračujte témou [používania servera vo VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->