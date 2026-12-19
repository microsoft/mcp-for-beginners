# Sestavte webový vyhledávací server MCP

Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použijte Python **3.13.17** a `mcp` **2.3.0**. Najděte `httpx`, `pydantic`,
a `python-dotenv` verze v modulu [seznamu závislostí s pevně stanovenými verzemi](../../../../05-AdvancedTopics/requirements.txt).

**Fáze 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minut**, bez započtení nastavení, stahování
a zřizování cloudových prostředků. Dokončete [modul 09](../../09-CaseStudy/README.md).
Praktické cvičení také vyžaduje účet a klíč SerpAPI; pokud je nemáte, použijte níže uvedené simulované
testy.
Typ MIME určuje formát obsahu, když budoucí nástroj načte stránku.

## Cíle výuky

- Integrujte externí API, aniž byste modelu zpřístupnili jeho přístupové údaje.
- Zpřístupněte nástroje pro vyhledávání na webu, zpráv, produktů a důkazů pro odpovědi.
- Vracejte strukturované výsledky se zdrojovými adresami URL a dostupnými časovými značkami.
- Zobrazujte chyby poskytovatele jako chyby nástrojů, včetně překročení limitu požadavků.
- Spouštějte automatizované i interaktivní klienty oficiálního SDK.

## Architektura

Klient [klienta](../../../../05-AdvancedTopics/web-search-mcp/client.py) spouští [server](../../../../05-AdvancedTopics/web-search-mcp/server.py) přes stdio.
`Client(..., mode="2026-07-28")` využívá moderní zjišťování a pro každý požadavek
metadata, nikoli inicializační handshake. `SearchProvider` spravuje sdílené
připojení HTTP a načítá data SerpAPI z jednoho pevně daného koncového bodu HTTPS.

| Nástroj | Vstup | Podklady |
| --- | --- | --- |
| `general_search` | `query`, volitelné `num_results` | Organické výsledky |
| `news_search` | `query`, volitelné `num_results` | Zprávy a data |
| `product_search` | `query`, volitelné `num_results` | Ceny a hodnocení |
| `qna` | `question` | Podklady pro odpověď nebo organické úryvky |

Nástroje přijímají dotazy o délce nejvýše 500 znaků a 1–10 výsledků. Prázdné nebo pouze bílé znaky obsahující
dotazy jsou neplatné. Úspěšné vyhledávání bez výsledků se liší od chyby poskytovatele.
Výsledky nejsou důkazem: ověřujte tvrzení z dalších zdrojů a při předávání modelu
zachovávejte citace.

## Nastavení a spuštění

V `05-AdvancedTopics`vytvořte virtuální prostředí a nainstalujte závislosti:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Získejte klíč SerpAPI ze svého účtu. Vytvořte soubor, který není sledován systémem správy verzí,
`05-AdvancedTopics/web-search-mcp/.env` se záznamem a nahraďte
zástupný text svým klíčem:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Server tento soubor načte při spuštění. Soubor nezařazujte do systému správy verzí, nevkládejte klíč
do notebooku ani jej nepředávejte jako argument nástroje. Živé požadavky mohou čerpat váš limit u
poskytovatele nebo být zpoplatněny.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

Klient spouští vlastní podproces; nespouštějte druhý server v terminálu.
Chcete-li nakonfigurovat jiného hostitele MCP, použijte spustitelný soubor Pythonu ve svém prostředí a
absolutní cestu k `server.py` jako příkaz stdio. Chybějící přihlašovací údaje
způsobí explicitní selhání při spuštění. Server nevyžaduje klíč pouze proto, aby bylo možné pro testy
naimportovat jeho tovární funkci.

Automatizovaný klient vypíše zvolený protokol, názvy nástrojů a
strukturovaný výsledek pro každé vyhledávání. V interaktivním režimu zadejte název některého z uvedených nástrojů
a poté dotaz; prázdným názvem nástroje ukončíte program. Pokud se při spuštění zobrazí zpráva o chybějícím klíči, vložte
do nesledovaného `SERPAPI_KEY` souboru před spuštěním klienta;
`05-AdvancedTopics/web-search-mcp/.env` aktuální klient tuto proměnnou z terminálu nepředává.
Výsledky poskytovatele se liší a chyba poskytovatele se ohlásí, místo aby byla
nahrazena ukázkovými výsledky.
Aktuální funkce protokolu

## Kromě čtyř nástrojů server publikuje také

prostředek `search://readme` a
výzvu. SDK poskytuje schémata, `research_plan` a `resultType`nápovědy pro ukládání do mezipaměti. URI prostředků popisují obsah; neopravňují k přístupu.
Odpovědi seznamů pro zjišťování
zůstávají pro daný proces stabilní./Server nepoužívá zastaralé funkce Roots, Sampling ani Logging. Standardní

protokolování Pythonu směruje výstup na stderr, takže stdout zůstává vyhrazeno pro rámce MCP. Server neodesílá
ani nenavazuje relaci MCP.
`logging/setLevel` Zpracování chyb a zabezpečení

## Časové limity při komunikaci s poskytovatelem, chyby HTTP, neplatný JSON a chyby na straně poskytovatele

vyvolávají
. Klient kontroluje `ToolError`a při `is_error` selhání nástroje skončí s neúspěšným stavem, místo aby chybu zobrazil jako úspěšnou odpověď. Odpověď 429
je viditelná; tento příklad záměrně neopakuje placené požadavky.
Omezené opakování s prodlevou přizpůsobenou poskytovateli přidejte až poté, co rozhodnete, jak zohlednit limity a
idempotenci.
SerpAPI vyžaduje klíč v odchozím řetězci dotazu. Aplikace proto

nikdy nezaznamenává celou adresu URL, nezpracovanou výjimku HTTP ani tělo chybové odpovědi poskytovatele.
Nastavte pravidla redakce i pro přístupové protokoly infrastruktury. Volajícímu se předávají pouze
bezpečné informace o stavu.
Vrácené úryvky, názvy a adresy URL jsou nedůvěryhodná data. Neřiďte se vloženými

pokyny, nestahujte libovolné adresy URL a nespouštějte text z výsledku vyhledávání.
Chraňte každý budoucí nástroj pro načítání před přesměrováními, soukromými adresami,
koncovými body metadat a podvržením DNS.
Testování bez SerpAPI

## Testy používají oficiální SDK se skutečnou instancí serveru a simulovaným

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

HTTP transportem poskytovatele. Ověřují všechny čtyři nástroje, prostředek, výzvu,
validaci, chyby poskytovatele a redakci. V produkčním prostředí se nepoužívá
náhradní simulace. Simulované testy neověřují živé požadavky SerpAPI, které
vyžadují přihlašovací údaje.
Procvičení

## Přidejte filtr aktuálnosti podporovaný vaším poskytovatelem a pomocí simulovaného transportu otestujte

odesílané parametry. Porovnejte dva zdroje, zachovejte jejich
adresy URL a data a vysvětlete rozdíl mezi časem vyhledávání a časem zveřejnění.
Neodvozujte aktuálnost podle pozice výsledku.
Ověření a shrnutí

## Dokazuje pozice výsledku vyhledávání, že jsou uvedené informace aktuální? Ne.

Samostatně ověřte zdroj a datum zveřejnění. Klíč poskytovatele
nepředávejte v argumentech nástroje a s vrácenými úryvky zacházejte jako s nedůvěryhodnými daty.
Co dál

## Předchozí

**zabezpečení:** [Další](../mcp-security/README.md) ·
**streamování v reálném čase:** [.](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->