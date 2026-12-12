# Streamujte priebeh MCP cez HTTP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite lokálny HTTP server a klienta, ktorí počas volania nástroja hlásia priebeh.

## Čo sa naučíte

Prijímať oznámenia o priebehu viazané na požiadavku cez Streamable HTTP.
Tieto oznámenia patria k požiadavke nástroja, ktorá ich vyvolala.

## Predpoklady

Použite CPython **3.13.17** a **mcp==2.3.0**.

## Nastavenie a spustenie

Z tohto adresára:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

V systéme macOS alebo Linux aktivujte prostredie pomocou `source .venv/bin/activate`.
V druhom termináli s použitím rovnakého prostredia spustite `python client.py`.
Endpoint je `http://127.0.0.1:8000/mcp`.
Očakávajte postupne sa zvyšujúce hlásenia o priebehu `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, po ktorých budú nasledovať
spracované názvy súborov a správa `hello`.

## Čo sa tu naučíte

`process_files` simuluje prácu; nečíta súbory z disku.
`ctx.report_progress` odosiela oznámenia ako Server-Sent Events (SSE) v
odpovedi HTTP POST. Bežná trasa FastAPI `/stream` nie je implementáciou MCP
a tu sa nepoužíva. Starý `welcome.html` nie je obsluhovaný
touto ukážkou.

Server je bezstavový: každá požiadavka nesie vlastný kontext protokolu. Je
naviazaný iba na loopback (miestny počítač) a overuje hlavičky Host a Origin
s cieľom obmedziť adresy a pôvody prehliadača, ktoré prijíma.
Klient používa moderné zisťovanie a metadáta pre každú požiadavku. Neodosiela
`initialize`, nepoužíva hlavičku relácie ani neotvára samostatný prúd GET.
Nepovoľujte `json_response=True` ak potrebujete priebežne prenášaný priebeh.
Táto lokálna lekcia bez overovania totožnosti nie je určená na nasadenie na internete; pred
sprístupnením endpointu ďalším používateľom pokračujte lekciou o autorizácii.

Spustite [spoločné testy Pythonu](../../../tests/python/README.md) z
koreňového adresára repozitára. Overujú skutočný priebeh cez HTTP, hlavičky smerovania, chyby verzie
a odmietnuté hodnoty Host/a Origin.

Vzory v zdrojovom kóde: [priebeh cez SDK](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
a [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Riešenie problémov

Ak sa klient nedokáže pripojiť, skontrolujte, či server stále beží v
prvom termináli a či sa port 8000 už nepoužíva. Ak importy zlyhajú,
aktivujte prostredie, v ktorom ste nainštalovali závislosti.

## Overte si svoje porozumenie

Číta `process_files` súbory z disku? Nie. Simuluje prácu a hlási
priebeh pre zadané názvy.

## Zhrnutie

Klient prijíma hlásenia o priebehu viazané na požiadavku, kým beží lokálny HTTP server.

## Čo ďalej

Pokračujte s [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->