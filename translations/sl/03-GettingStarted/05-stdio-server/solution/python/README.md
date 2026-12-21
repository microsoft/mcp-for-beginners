# Nizkonivojski strežnik Python za stdio

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Raziščite strežnik, ki obravnava zahteve za orodja MCP prek standardnega vhoda in izhoda.
Gostitelj zažene strežnik kot podproces in izmenjuje sporočila JSON-RPC
(strukturiranih zahtev in odgovorov) prek teh tokov.

## Kaj se boste naučili

Uporabite nizkonivojske obravnavalnike za izpis orodij in preverjanje klicev.

## Predpogoji

Uporabite CPython **3.13.17** in **mcp==2.3.0**.

## Nastavitev in zagon

Iz tega imenika:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

V macOS ali Linuxu aktivirajte okolje z `source .venv/bin/activate`.
Strežnik čaka na stdin. Povežite se s sodobnim gostiteljem MCP z uporabo
izvedljive datoteke Python iz tega okolja in absolutne poti do `server.py`.
Diagnostični izpis naj bo na stderr: stdout vsebuje samo JSON-RPC.
Strežnik beleži navedena imena in številke v stderr. Uporabite neobčutljive
vzorčne vrednosti in pred deljenjem preglejte dnevnike.

## Kaj se boste naučili

Nizkonivojski `Server` sprejema `on_list_tools` in `on_call_tool` obravnavalnike,
ne pa zastarelih dekoratorjev. Izpostavlja `add`, `multiply`, `get_greeting`, in
`get_server_info`. Za razliko od `MCPServer`, mora nizkonivojski obravnavalnik preveriti
argumente; ta primer preveri vsak klic glede na objavljeno shemo JSON Schema.
Shema opisuje pričakovana imena in vrste argumentov.
Neveljavni argumenti in neznana orodja vrnejo izrecne rezultate napake.
Na primer, klicanje `add` z `{"a": 5, "b": 3}` vrne besedilo `8`.

Zaženite [skupne teste Python](../../../tests/python/README.md) iz
korena repozitorija. Odkrijejo dejanski podproces, pokličejo vsako orodje in
preverijo metapodatke sodobnih rezultatov ter napake zaradi nepodprtih različic.

Vzorec izvorne kode: [uradni vodič za nizkonivojski strežnik](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Preizkusite strežnik

Ko namestite skupne zahteve za teste, zaženite to iz korena
repozitorija v istem okolju Python:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Izbrani testi bi morali uspeti. Zaženejo lasten strežniški podproces, zato
ko končate, ustavite strežnik v prvem terminalu.

## Odpravljanje težav

Če uvoz ne uspe, aktivirajte okolje z vzorčno kodo in skupnimi
zahtevami za teste. Če v sistemu Windows odkrivanje poteče, poskusite nastaviti
`PYTHONUNBUFFERED=1` v testnem terminalu, preden znova zaženete ukaz.
V PowerShellu ga nastavite z ukazom `$env:PYTHONUNBUFFERED = "1"`.

## Preverite svoje razumevanje

Kaj mora ta nizkonivojski obravnavalnik narediti z argumenti orodja? Pred zagonom jih mora preveriti glede na
navedeno shemo.

## Povzetek

Strežnik preverja vnose orodij in izmenjuje sporočila MCP prek stdio.

## Kaj sledi

Nadaljujte z [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->