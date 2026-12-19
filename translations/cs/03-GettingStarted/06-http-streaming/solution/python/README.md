# Streamování průběhu MCP přes HTTP

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spusťte místní server HTTP a klienta, kteří během volání nástroje hlásí průběh.

## Co se naučíte

Přijímat oznámení o průběhu vázaná na požadavek přes Streamable HTTP.
Tato oznámení patří k požadavku nástroje, který je vyvolal.

## Požadavky

Použijte CPython **3.13.17** a **mcp==2.3.0**.

## Nastavení a spuštění

V tomto adresáři:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

V systému macOS nebo Linux aktivujte prostředí příkazem `source .venv/bin/activate`.
V druhém terminálu se stejným prostředím spusťte `python client.py`.
Koncový bod je `http://127.0.0.1:8000/mcp`.
Očekávejte postupně se zvyšující hlášení o průběhu `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, po nichž budou následovat
zpracované názvy souborů a zpráva `hello`.

## Co se naučíte

`process_files` simuluje práci; nečte soubory z disku.
`ctx.report_progress` odesílá oznámení jako Server-Sent Events (SSE) v
odpovědi HTTP POST. Běžná trasa FastAPI `/stream` není implementací MCP
a zde se nepoužívá. Starý `welcome.html` není obsluhován tímto
ukázkovým příkladem.

Server je bezstavový: každý požadavek nese vlastní kontext protokolu. Jeho
vazba je pouze na rozhraní loopback (místního počítače) a ověřuje hlavičky Host a Origin
a omezuje tak adresy a původy prohlížeče, které přijímá.
Klient používá moderní zjišťování a metadata pro každý požadavek. Neodesílá
`initialize`, nepoužívá hlavičku relace ani neotevírá samostatný stream GET.
Nepovolujte `json_response=True` pokud potřebujete streamovaný průběh.
Tato neověřovaná místní lekce není určena k nasazení na internet; než zpřístupníte koncový bod dalším uživatelům, projděte si
lekci o autorizaci.

Spusťte [sdílené testy Pythonu](../../../tests/python/README.md) z
kořenového adresáře repozitáře. Ověřují skutečný průběh přes HTTP, hlavičky směrování, chyby verze
a odmítnuté hodnoty Host/Origin.

Vzory zdrojového kódu: [průběh v SDK](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
a [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Řešení problémů

Pokud se klient nemůže připojit, zkontrolujte, zda server stále běží v
prvním terminálu a zda port 8000 už nepoužívá jiný proces. Pokud se importy nezdaří,
aktivujte prostředí, do kterého jste nainstalovali požadované balíčky.

## Ověřte si, co jste se naučili

Čte `process_files` soubory z disku? Ne. Simuluje práci a hlásí
průběh zpracování zadaných názvů.

## Shrnutí

Klient přijímá průběh vázaný na požadavek, zatímco běží místní server HTTP.

## Co dál

Pokračujte nástrojem [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->