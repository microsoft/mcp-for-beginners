# Bezstavové jádro v Pythonu

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte se objevování, metadata pro jednotlivá volání, explicitní handly a mezi-replikovou
autorizaci. Přečtěte si [lekci a upozornění týkající se identity používané pouze lokálně](../../README.md)
ještě před spuštěním režimu HTTP.

## Předpoklady a nastavení

Použijte Python 3.13.17. V tomto adresáři vytvořte a aktivujte virtuální prostředí,
poté nainstalujte přesně určené verze:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systému macOS//Linuxu aktivujte prostředí pomocí `source .venv/bin/activate` místo toho.
Přesně určené verze jsou MCP SDK 2.3.0, Uvicorn 0.54.0 a httpx2 2.17.0.
Minimální podporovaná verze SDK je 2.0.0; cílová verze tohoto repozitáře je 2.3.0.

## Spusťte

```powershell
python -W error client.py
```

Očekávejte objevení `2026-07-28`, odmítnutí záměrně nepodporované
verze (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`a
`Documents: guide`. Obě volání STDIO uvádějí repliku `stdio`.

Pro HTTP nechte tento server běžet:

```powershell
python -W error server.py --http
```

V jiném terminálu se stejným prostředím spusťte:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Očekávejte různé repliky při vytvoření a pokračování a také `Documents: guide`.
Zastavte server pomocí Ctrl+C.

Brána předává části odpovědi okamžitě, včetně potvrzení
předplatného. Pouze `subscriptions/listen` nemá časový limit pro čtení; běžná
volání mají nadále pětisekundový časový limit pro upstream. Po skončení streamu downstreamu zavře odpověď upstreamu. Podrobnosti najdete v
lekci 3.19 [změnových událostech a opětovném naslouchání; katalog tohoto košíku se nemění.](../../../19-subscriptions/README.md)
Výslovná verze serveru poskytuje doporučená metadata identity odpovědi.
Tato identita nikdy nenahrazuje přihlašovací údaj používaný při výuce.
Ověřte

## Očekávejte pět úspěšných testů a dva uvedené nástroje. Testy spouštějí a zastavují své

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

vlastní servery. Informace o původu API a omezeních důkazů najdete v
lekci [.](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->