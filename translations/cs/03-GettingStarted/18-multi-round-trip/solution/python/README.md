# Vícekolová výměna vstupů v Pythonu

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte se vracet `input_required`, chránit stav, získat rozhodnutí uživatele a
opakovat volání s přesným odrazem stavu. Přečtěte si
[hranice identity a opětovného přehrání této lekce](../../README.md#protect-continuation-state).

## Předpoklady a nastavení

Použijte Python 3.13.17. V tomto adresáři:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systému macOS/Linuxu aktivujte pomocí `source .venv/bin/activate` místo toho.
Pevně jsou nastaveny verze MCP SDK 2.3.0, Uvicorn 0.54.0 a httpx2 2.17.0.
Minimální podporovaná verze SDK je 2.0.0; tato ukázka používá novější cíl repozitáře.

## Spusťte

```powershell
python -W error client.py
```

Očekávejte `input_required: original request has ended`. Zadejte `brief` po zobrazení výzvy a potom očekávejte
. Opakujte pomocí `complete: brief note about MCP`nebo `decline`
nebo `cancel`; neočekávejte žádnou poznámku. Klient nikdy automaticky neuděluje souhlas.

Pro HTTP nechte tento server spuštěný:

```powershell
python -W error server.py --http
```

V jiném terminálu se stejným prostředím:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Interakce je stejná. Server zastavíte pomocí Ctrl+C.

## Spusťte cvičení v režimu URL

`url_server.py` zpřístupňuje `demo_forecast`, který sbírá smyšlený klíč API na
vlastní stránce loopback. `url_client.py` zobrazí přesnou adresu URL a zeptá se předtím, než
otevře prohlížeč, adresu URL nikdy nenačte sám a zopakuje původní volání
kvůli získání výsledku. Přečtěte si
[průvodce lekcí](../../README.md#ask-in-the-browser-without-exposing-credentials)
nejprve.

```powershell
python -W error url_client.py
```

Zadejte `open`, přihlaste se na stránce jako `local-process`, zadejte například klíč
`demo-key-12345`, potom stiskněte v terminálu Enter. Očekávejte
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Zadejte `decline` místo toho, abyste viděli
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Přidejte `--no-browser` pro vypsání adresy URL místo otevření prohlížeče.

Pro HTTP nechte `python -W error url_server.py --http` spuštěný a potom spusťte:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Přihlaste se na stránce jako `local-alice`, což je identita, kterou tento klient odesílá.

Oba klienti odmítnou `resultType` který neznají, místo aby jej považovali
za dokončený; viz
[Než začnete jednat, zkontrolujte resultType](../../README.md#check-resulttype-before-you-act).

## Ověřte

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Očekávejte pět úspěšných testů protokolu, `Ran 27 tests` pomocí `OK` pro testy režimu URL
a `resultType` testy a `preview_note` nástroj. Testy spouštějí a ukončují
vlastní servery a před spuštěním počkají, až každý HTTP server odpoví.
Inspector ověřuje zjišťování; testy klienta SDK prověřují celý cyklus výměny.
Viz [Zdroje API a podklady](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->