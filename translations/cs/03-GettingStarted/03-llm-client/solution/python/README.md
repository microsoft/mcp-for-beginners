# Připojení modelu k nástrojům MCP

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Připojte model k místní kalkulačce MCP prostřednictvím klienta v Pythonu.

## Co se naučíte

Nechte model vybrat nástroj a vrátit jeho výsledek pro závěrečnou odpověď.

## Požadavky

Použijte CPython **3.13.17**, **mcp==2.3.0**, a **openai==3.44.0**.
Potřebujete poskytovatele kompatibilního s OpenAI a nakonfigurovaný model.
Projděte si [příklad klienta v Pythonu](../../../02-client/solution/python/README.md)
pro zjišťování a stdio (standardní vstup a výstup).

## Nastavení a spuštění

V tomto adresáři:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

V systému macOS nebo Linux použijte `source .venv/bin/activate` a
`[ -e .env ] || cp .env.example .env`Krok kopírování zachová existující
`.env` soubor.
Doplňte `OPENAI_BASE_URL`, `OPENAI_API_KEY`a `OPENAI_MODEL` do `.env`.
Použijte koncový bod kompatibilní s OpenAI, například hodnotu
`https://<resource>.openai.azure.com/openai/v1/`vašeho prostředku Azure OpenAI a název nasazeného modelu.
Nikdy necommitujte `.env` ani neposílejte přihlašovací údaj poskytovatele na server MCP.
Soubor uchovávejte v soukromí; požadavky poskytovateli mohou být zpoplatněny.
Poskytovatel obdrží prompt, popisy nástrojů a výsledky nástrojů. Používejte
necitlivé příklady a prostudujte zásady zpracování dat svého poskytovatele.

```powershell
python client.py
```

Zkontrolujte navržený název nástroje a argumenty a zadejte `y` ke schválení
volání. Zamítnutí nebo neinteraktivní vstup bezpečně ukončí zpracování, aniž by byl zavolán
nástroj. Klient vypíše konečnou odpověď modelu do `Add 2 to 20`. Správný
aritmetický výsledek je `22`, ale formulace a chování modelu se mohou lišit.

Klient spouští `server.py` přes stdio, explicitně vyhledá moderní
server, zpřístupní modelu schémata jeho nástrojů, před spuštěním vybraného MCP
nástroje se na něj zeptá a vrátí výsledek nástroje poskytovateli, aby vytvořil konečnou odpověď.
Neznámé názvy nástrojů a chybně formátované argumenty JSON způsobí explicitní chybu.

## Řešení problémů

Pokud chybí požadovaná `OPENAI_` proměnná, zkontrolujte, zda `.env` je v tomto
adresáři a obsahuje koncový bod, klíč API a název nasazeného modelu. Pokud
poskytovatel požadavek odmítne, ověřte tyto hodnoty a
dostupnost nasazení, aniž byste sdíleli svůj klíč.

## Co se naučíte a ověříte

Model vybere nástroj; klient MCP jej spustí. Schéma nástroje popisuje
jeho vstupní parametry. Zachování původního volání nástroje asistenta a jeho
`tool_call_id` (identifikátoru propojujícího výsledek s voláním) v konverzaci s poskytovatelem umožňuje modelu použít výsledek místo hádání.
Spusťte

sdílené testy v Pythonu [z](../../../tests/python/README.md) kořene repozitáře. Offline mock poskytovatele provádí požadavky
prostřednictvím skutečného klienta SDK a ověřuje, že `add(2, 20)` se vrátí poskytovateli.
Spuštění v živém cloudu vyžaduje přihlašovací údaje poskytovatele a nasazený model. `22` Zdrojový vzor:
oficiální klient SDK

Ověřte si porozumění [Kdo spouští nástroj vybraný modelem? Klient MCP zavolá server MCP](https://py.sdk.modelcontextprotocol.io/client/).

## a poté vrátí výsledek modelu.

Shrnutí
Klient spustí nástroj vybraný modelem a vrátí jeho výsledek modelu.

## Co dál

Pokračujte

## pomocí serveru ve VS Code

Zdrojový vzor: [oficiální klient SDK](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->