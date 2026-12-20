# Vnos z več izmenjavami v Pythonu

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučite se vrniti `input_required`, zaščititi stanje, pridobiti odločitev uporabnika in
ponoviti poskus z natančnim odmevom stanja. Preberite
[identiteto lekcije in meje ponovnega predvajanja](../../README.md#protect-continuation-state).

## Predpogoji in nastavitev

Uporabite Python 3.13.17. V tem imeniku:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V sistemih macOS//Linux aktivirajte z `source .venv/bin/activate` namesto tega.
Določene različice so MCP SDK 2.3.0, Uvicorn 0.54.0 in httpx2 2.17.0.
Najnižja podprta različica SDK-ja je 2.0.0; ta primer uporablja novejšo ciljno različico repozitorija.

## Zaženite

```powershell
python -W error client.py
```

Pričakujte `input_required: original request has ended`. Vnesite `brief` ko
vas sistem pozove, nato pričakujte `complete: brief note about MCP`. Ponovite z `decline`
ali `cancel`; pričakujte, da opombe ne bo. Odjemalec nikoli ne poda soglasja samodejno.

Za HTTP pustite ta strežnik zagnan:

```powershell
python -W error server.py --http
```

V drugem terminalu z istim okoljem:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Interakcija je enaka. Strežnik zaustavite s Ctrl+C.

## Zaženite vajo z načinom URL

`url_server.py` izpostavi `demo_forecast`, ki zbira izmišljeni ključ API na
svoji lokalni strani. `url_client.py` prikaže natančen URL in vpraša, preden ga
odpre v brskalniku, URL-ja nikoli ne pridobi sam in ponovi prvotni klic
za pridobitev izida. Najprej preberite
[vodič po lekciji](../../README.md#ask-in-the-browser-without-exposing-credentials)
.

```powershell
python -W error url_client.py
```

Vnesite `open`, nato se na strani prijavite kot `local-process`, vnesite ključ, na primer
`demo-key-12345`, nato v terminalu pritisnite Enter. Pričakujte
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Vnesite `decline` namesto tega, da prikažete
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Dodajte `--no-browser` za izpis URL-ja namesto odpiranja brskalnika.

Za HTTP pustite `python -W error url_server.py --http` zagnan, nato zaženite:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Na strani se prijavite kot `local-alice`, identiteta, ki jo pošlje ta odjemalec.

Oba odjemalca zavrneta `resultType` , ki ga ne prepoznata, namesto da bi ga obravnavala
kot zaključeno; glejte
[Pred ukrepanjem preverite resultType](../../README.md#check-resulttype-before-you-act).

## Preverite

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Pričakujte pet uspešnih preizkusov protokola, `Ran 27 tests` z `OK` za preizkuse načina URL
in `resultType` preizkuse ter `preview_note` orodje. Preizkusi zaženejo in zaustavijo
svoje strežnike ter pred začetkom počakajo, da se vsak strežnik HTTP odzove.
Inspector preveri odkrivanje; preizkusi odjemalca SDK preverijo celotno izmenjavo.
Oglejte si [izvorno kodo API-ja in dokaze](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->