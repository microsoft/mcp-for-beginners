# Brezstanjevsko jedro v Pythonu

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučite se odkrivanja, metapodatkov za vsak klic, izrecnih ročic in avtorizacije
med replikami. Pred zagonom načina HTTP preberite [lekcijo in opozorilo o identiteti, omejeni na lokalno okolje](../../README.md)
.

## Predpogoji in nastavitev

Uporabite Python 3.13.17. V tem imeniku ustvarite in aktivirajte navidezno okolje,
nato namestite natančno določene različice:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V sistemih macOS/Linux `source .venv/bin/activate` namesto tega.
Različice paketov so MCP SDK 2.3.0, Uvicorn 0.54.0 in httpx2 2.17.0.
Najnižja podprta različica SDK-ja je 2.0.0; cilj v tem repozitoriju je 2.3.0.

## Zaženite

```powershell
python -W error client.py
```

Pričakujte odkrivanje `2026-07-28`, zavrnitev namerno nepodprte
različice (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`, in
`Documents: guide`. Oba klica STDIO sporočita repliko `stdio`.

Za HTTP pustite ta strežnik delovati:

```powershell
python -W error server.py --http
```

V drugem terminalu z istim okoljem:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Pričakujte različni repliki pri ustvarjanju in nadaljevanju ter `Documents: guide`.
Strežnik ustavite s Ctrl+C.

Prehod takoj posreduje dele odgovora, vključno s potrditvami naročnine.
Samo `subscriptions/listen` nima časovne omejitve branja; običajni klici
ohranijo petsekundno časovno omejitev za nadaljnji strežnik. Odgovor nadaljnjega strežnika zapre
ko se tok do odjemalca konča. Glejte [lekcijo 3.19](../../../19-subscriptions/README.md)
za dogodke sprememb in ponovno poslušanje; katalog v tej zbirki se ne spreminja.
Izrecno določena različica strežnika zagotavlja priporočene metapodatke
o identiteti odgovora. Ta identiteta nikoli ne nadomesti učne poverilnice.

## Preverjanje

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Pričakujte pet uspešnih preizkusov in dve navedeni orodji. Preizkusi zaženejo in ustavijo svoja
strežnika. Izvor API-ja in omejitve dokazov so opisani v [lekciji](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->