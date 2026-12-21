# První MCP server v Pythonu

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Vytvořte místní server, který nabízí aritmetické nástroje a prostředek s pozdravem.
Server používá standardní vstup a výstup (stdio) k výměně strukturovaných
zpráv JSON-RPC s klientem.

## Co se naučíte

Spustit server stdio a připojit klienta k jeho nástrojům a prostředku.

## Předpoklady

Použijte CPython **3.13.17** a oficiální Python SDK **mcp==2.3.0**.

## Nastavení a spuštění

V tomto adresáři vytvořte a aktivujte virtuální prostředí:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

V systému macOS nebo Linux aktivujte prostředí pomocí `source .venv/bin/activate` místo toho.
Server čeká na zprávy JSON-RPC na stdin; nečinný terminál je očekávaný stav.
Stisknutím Ctrl+C server zastavíte. Chcete-li vyzkoušet ukázkového klienta, otevřete druhý terminál,
aktivujte stejné virtuální prostředí a spusťte z tohoto adresáře:

```sh
python ../../../02-client/client_example_python.py
```

Klient spustí vlastní server, vyhledá ho a zavolá `add` a `subtract`,
a přečte `greeting://World`. Jeho výstup obsahuje výsledky `8` a `6` a
pozdrav `Hello, World!`. Cestu k serveru určuje nezávisle na vašem
aktuálním adresáři. Až skončíte, zastavte první server samostatně.

## Co jste se naučili

`MCPServer` odvozuje schémata nástrojů z typových nápověd a registruje dynamickou
šablonu prostředku. Schéma popisuje očekávané vstupy nástroje; šablona prostředku
obsahuje proměnnou, například `{name}` v `greeting://{name}`. Typová
nápověda, například `a: int`, deklaruje očekávaný typ hodnoty v Pythonu. SDK se postará o
vyhledávání, metadata požadavku (informace doprovázející požadavek)a chyby.
Není potřeba žádný vlastní adaptér pro proud protokolu ani inicializační handshake.

V kořenovém adresáři repozitáře postupujte podle
[společných pokynů k testování v Pythonu](../../../tests/python/README.md).
Testy ověřují skutečný server stdio, oba nástroje, šablonu prostředku,
neplatné argumenty, deterministické seznamy, nápovědy mezipaměti a nepodporované verze.

Vzor zdrojového kódu: [první kroky s oficiálním SDK](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Řešení problémů

Pokud klient nemůže importovat `mcp`, aktivujte prostředí, do kterého jste nainstalovali
požadavky. Pokud server vypadá nečinně, je to očekávané, dokud klient
neodešle požadavek přes stdio.

## Ověřte své porozumění

Potřebuje ukázkový klient server, který jste spustili v prvním terminálu?
Ne. Spustí vlastní proces serveru.

## Shrnutí

Server poskytuje přes stdio aritmetické nástroje a prostředek s pozdravem.

## Co dál

Pokračujte lekcí [svého prvního klienta](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->