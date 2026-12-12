# Vstup s viacerými spiatočnými cestami v Pythone

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte sa vracať `input_required`, chrániť stav, získať rozhodnutie používateľa a
opakovať volanie s presnou kópiou stavu. Prečítajte si
[identitu lekcie a hranice prehrávania](../../README.md#protect-continuation-state).

## Predpoklady a nastavenie

Použite Python 3.13.17. V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systéme macOS//Linux aktivujte pomocou `source .venv/bin/activate` namiesto toho.
Uzamknuté verzie sú MCP SDK 2.3.0, Uvicorn 0.54.0 a httpx2 2.17.0.
Minimálna podporovaná verzia SDK je 2.0.0; táto ukážka používa novší cieľový stav repozitára.

## Spustite

```powershell
python -W error client.py
```

Očakávajte `input_required: original request has ended`. Zadajte `brief` keď
sa zobrazí výzva, a potom očakávajte `complete: brief note about MCP`. Zopakujte s `decline`
alebo `cancel`; nemala by sa zobraziť žiadna poznámka. Klient nikdy automaticky neudeľuje súhlas.

Pri použití HTTP nechajte tento server spustený:

```powershell
python -W error server.py --http
```

V ďalšom termináli s rovnakým prostredím:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Interakcia je rovnaká. Zastavte server pomocou Ctrl+C.

## Spustite cvičenie s režimom URL

`url_server.py` sprístupňuje `demo_forecast`, ktorá na
vlastnej stránke dostupnej iba cez loopback zhromažďuje vymyslený kľúč API. `url_client.py` zobrazuje presnú URL a pred jej
otvorením v prehliadači si vyžiada potvrdenie; samotnú URL nikdy nenačítava a pôvodné volanie opakuje
pre získanie výsledku. Najprv si prečítajte
[sprievodcu lekciou](../../README.md#ask-in-the-browser-without-exposing-credentials)
.

```powershell
python -W error url_client.py
```

Zadajte `open`, prihláste sa na stránke ako `local-process`, zadajte napríklad kľúč
`demo-key-12345`, potom stlačte Enter v termináli. Očakávajte
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Zadajte `decline` namiesto toho, aby sa zobrazilo
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Pridajte `--no-browser` na vypísanie URL namiesto otvorenia prehliadača.

Pri použití HTTP nechajte `python -W error url_server.py --http` spustený a potom spustite:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Prihláste sa na stránke ako `local-alice`, identita, ktorú tento klient odosiela.

Obaja klienti odmietnu `resultType` , ktorú nepoznajú, namiesto toho, aby ju považovali
za dokončenú; pozrite si
[Pred vykonaním akcie skontrolujte resultType](../../README.md#check-resulttype-before-you-act).

## Overenie

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Očakávajte päť úspešných testov protokolu, `Ran 27 tests` s `OK` pre režim URL
a `resultType` testy a `preview_note` nástroj. Testy spúšťajú a zastavujú
vlastné servery a pred spustením čakajú na odpoveď každého HTTP servera.
Inspector overuje zisťovanie; testy klienta SDK preverujú celý spiatočný cyklus.
Pozrite si [zdrojové kódy API a dôkazy](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->