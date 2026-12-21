# Streamovanie priebehu MCP cez HTTP

Táto lekcia je zameraná na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite lokálny HTTP server a klienta, ktoré počas volania nástroja hlásia priebeh.

## Čo sa naučíte

Prijímať oznámenia o priebehu viazané na požiadavku cez Streamable HTTP.
Tieto oznámenia patria k požiadavke nástroja, ktorá ich spustila.

## Požiadavky

Použite CPython **3.13.17** a **mcp==2.3.0**.

## Nastavenie a spustenie

Z tohto adresára:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

V systéme macOS alebo Linux aktivujte pomocou `source .venv/bin/activate`.
V druhom termináli s použitím toho istého prostredia spustite `python client.py`.
Koncový bod je `http://127.0.0.1:8000/mcp`.
Očakávajte postupne rastúce hlásenia o priebehu `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, po ktorých nasledujú
spracované názvy súborov a správa `hello`.

## Čo sa naučíte

`process_files` simuluje prácu; nečíta súbory z disku.
`ctx.report_progress` odosiela oznámenia ako Server-Sent Events (SSE) v
odpovedi HTTP POST. Bežná trasa FastAPI `/stream` nie je implementáciou MCP
sa neposkytuje cez `welcome.html` táto ukážka.
Táto ukážka.

Server je bezstavový: každá požiadavka nesie svoj vlastný kontext protokolu. Je
naviazaný iba na loopback (lokálny počítač) a overuje hlavičky Host a Origin
s cieľom obmedziť, ktoré adresy a pôvody prehliadača prijíma.
Klient používa moderné zisťovanie a metadáta pre jednotlivé požiadavky. Neposiela
`initialize`ani nepoužíva hlavičku relácie, ani neotvára samostatný prúd GET.
Nepovoľujte `json_response=True` keď potrebujete streamovaný priebeh.
Táto lokálna lekcia bez autentifikácie nie je určená na nasadenie na internete; pred sprístupnením koncového bodu ďalším používateľom pokračujte k
lekcii o autorizácii

Spustite [spoločné testy v Pythone](../../../tests/python/README.md) z
koreňového adresára repozitára. Overujú skutočný priebeh HTTP, hlavičky smerovania, chyby
verzie a odmietnuté hodnoty hlavičky Host/a Origin.

Vzory v zdrojovom kóde: [priebeh v SDK](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
a [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Riešenie problémov

Ak sa klient nemôže pripojiť, skontrolujte, či server stále beží v
prvom termináli a či sa port 8000 už nepoužíva. Ak zlyhajú importy,
aktivujte prostredie, v ktorom ste nainštalovali závislosti.

## Overte si, čo ste sa naučili

Číta `process_files` súbory z disku? Nie. Simuluje prácu a hlási
priebeh pre zadané názvy.

## Zhrnutie

Klient prijíma priebeh viazaný na požiadavku, keď je spustený lokálny HTTP server.

## Čo ďalej

Pokračujte pomocou [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->