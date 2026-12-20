# Pretakanje napredka MCP prek HTTP

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zaženite lokalni strežnik in odjemalca HTTP, ki med klicem orodja poročata o napredku.

## Kaj se boste naučili

Prejemati obvestila o napredku, vezana na posamezno zahtevo, prek Streamable HTTP.
Ta obvestila pripadajo zahtevi za orodje, ki jih je sprožila.

## Predpogoji

Uporabite CPython **3.13.17** in **mcp==2.3.0**.

## Nastavitev in zagon

V tem imeniku:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

V sistemu macOS ali Linux aktivirajte z ukazom `source .venv/bin/activate`.
V drugem terminalu z istim okoljem zaženite `python client.py`.
Končna točka je `http://127.0.0.1:8000/mcp`.
Pričakujte naraščajoča poročila o napredku `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, ki jim sledijo
imena obdelanih datotek in sporočilo `hello`.

## Kaj se boste naučili

`process_files` simulira delo; datotek z diska ne bere.
`ctx.report_progress` pošilja obvestila kot dogodke Server-Sent Events (SSE) v
odgovoru HTTP POST. Običajna pot FastAPI `/stream` ni implementacija MCP-ja
in se tukaj ne uporablja. Stari `welcome.html` ne streže
ta primer.

Strežnik nima stanja: vsaka zahteva vsebuje svoj kontekst protokola. Veže se
samo na povratni vmesnik ((na lokalnem računalniku)) ter preverja glavi Host in Origin
da omeji, katere naslove in izvorne domene brskalnika sprejema.
Odjemalec uporablja sodobno odkrivanje in metapodatke za posamezno zahtevo. Ne pošilja
`initialize`ne uporablja glave seje niti ne odpre samostojnega toka GET.
Ne omogočite `json_response=True` če potrebujete pretakanje napredka.
Ta lokalna lekcija brez avtentikacije ni namenjena uvedbi v internet; nadaljujte z
lekcijo o avtorizaciji, preden končno točko izpostavite drugim uporabnikom.

Zaženite [skupne teste Python](../../../tests/python/README.md) iz
korenske mape repozitorija. Preverijo dejanski napredek prek HTTP, glave usmerjanja, napake različic ter zavrnjene vrednosti Host
in/vrednosti Origin.

Vzorci v izvorni kodi: [napredek SDK-ja](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
in [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Odpravljanje težav

Če se odjemalec ne more povezati, preverite, ali strežnik še vedno deluje v prvem terminalu in ali vrata 8000 niso že zasedena. Če uvozi ne uspejo,
aktivirajte okolje, v katerem ste namestili zahteve.
Preden nadaljujete, aktivirajte okolje, v katerem ste namestili zahteve.

## Preverite svoje razumevanje

Ali `process_files` bere datoteke z diska? Ne. Posnema delo in poroča o
napredku za podana imena.

## Povzetek

Odjemalec prejema napredek, vezan na posamezno zahtevo, medtem ko deluje lokalni strežnik HTTP.

## Kaj sledi

Nadaljujte z [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->