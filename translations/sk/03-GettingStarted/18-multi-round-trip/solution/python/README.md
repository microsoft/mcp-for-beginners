# Vstup s viacerými kolami v Pythone

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte sa vrátiť `input_required`, chrániť stav, získať rozhodnutie používateľa a
zopakovať pokus s presnou odozvou stavu. Prečítajte si
[identitu lekcie a hranice opakovania](../../README.md#protect-continuation-state).

## Predpoklady a nastavenie

Použite Python 3.13.17. V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systéme macOS/Linux aktivujte pomocou `source .venv/bin/activate` namiesto toho.
Verzie sú pripnuté na MCP SDK 2.3.0, Uvicorn 0.54.0 a httpx2 2.17.0.
Minimálna podporovaná verzia SDK je 2.0.0; táto ukážka používa novší cieľ repozitára.

## Spustite

```powershell
python -W error client.py
```

Očakávajte `input_required: original request has ended`. Po zobrazení výzvy zadajte `brief` keď
a potom očakávajte `complete: brief note about MCP`Zopakujte s `decline`
alebo `cancel`; neočakávajte žiadnu poznámku. Klient nikdy automaticky neposkytuje súhlas.

Pri použití HTTP nechajte tento server spustený:

```powershell
python -W error server.py --http
```

V inom termináli s rovnakým prostredím:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Interakcia je rovnaká. Server zastavte stlačením Ctrl+C.

## Spustite laboratórium režimu URL

`url_server.py` sprístupňuje `demo_forecast`, ktoré zhromažďuje vymyslený kľúč API na
vlastnej stránke loopbacku. `url_client.py` zobrazí presnú adresu URL a predtým, než
otvorí prehliadač, nikdy samo nenačíta adresu URL a zopakuje pôvodné volanie
kvôli výsledku. Najprv si prečítajte
[prehľad lekcie](../../README.md#ask-in-the-browser-without-exposing-credentials)
najprv.

```powershell
python -W error url_client.py
```

Zadajte `open`, na stránke sa prihláste ako `local-process`, zadajte napríklad kľúč
`demo-key-12345`, potom v termináli stlačte Enter. Očakávajte
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Zadajte `decline` namiesto toho, aby sa zobrazilo
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Pridajte `--no-browser` , aby sa adresa URL vypísala namiesto otvorenia prehliadača.

Pri použití HTTP nechajte `python -W error url_server.py --http` spustený a potom spustite:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Prihláste sa na stránke ako `local-alice`, čo je identita, ktorú tento klient odosiela.

Obaja klienti odmietnu `resultType` ktorú nerozpoznajú, namiesto toho, aby ju považovali
za dokončenú; pozrite si
[Pred vykonaním akcie skontrolujte resultType](../../README.md#check-resulttype-before-you-act).

## Overte

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Očakávajte päť úspešných testov protokolu, `Ran 27 tests` s `OK` pre režim URL
a `resultType` testy a `preview_note` nástroj. Testy spúšťajú a zastavujú
vlastné servery a pred spustením čakajú, kým každý HTTP server odpovie.
Inspector overuje zisťovanie; testy klienta SDK preverujú celý kolobeh.
Pozrite si [zdroje API a dôkazy](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->