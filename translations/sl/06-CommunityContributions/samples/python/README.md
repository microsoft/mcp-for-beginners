# Primer lokalnega prispevka CSV

Ta lekcija je namenjena [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Stopnja:** Srednja. **Ocenjeni čas:** 45–90 minut, brez namestitve in
prenosa odvisnosti.

Ta strežnik, pripravljen za učni načrt, uporablja uradni Python SDK za prikaz
uporabnega prispevka brez podatkovne zbirke, modela, ključa API ali omrežne storitve.
Uporablja `mcp==2.3.0` in CPython `3.13.17`. Najnižja različica Pythona za SDK
je 3.10; drugi izvajalni časi za ta primer niso bili v celoti preverjeni.

## Kaj boste počeli

Zaženite odjemalca, ki zažene lokalni strežnik, odkrije njegovo orodje in ga prosi, naj
povzame, filtrira in pretvori CSV (vrednosti, ločenih z vejico) besedilo. Nato spremenite
filter odjemalca in predvidite rezultat. Potrebujete osnovno znanje Pythona, JSON-a,
terminala in klicev orodij MCP iz
[lekcije skupnosti](../../README.md).

Potrebovali boste lokalno kopijo tega repozitorija, CPython `3.13.17`, terminal
in dostop do omrežja za namestitev določenih različic paketov. Račun ali ključ API ni
potreben. Uporabite sintetične podatke: osebnih ali zaupnih podatkov CSV ne vključujte v
vzorčno kodo, javne prijave težav ali dnevnike.

## Nastavitev in zagon

V korenskem imeniku repozitorija odprite imenik vzorca in ustvarite izolirano
okolje Python. Namestitev paketov zahteva dostop do omrežja; zagon
vzorca pa ne.

V Windows PowerShellu, ko je izbrani CPython nameščen v `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

V sistemu macOS ali Linux:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Pred nadaljevanjem preverite izpis različice. Testi in odjemalec so bili zagnani v
Linuxu s CPython `3.13.17`. Natančni koraki za ustvarjanje novega virtualnega okolja in
CPython `3.13.17` v sistemih macOS in Windows niso bili **PREVERJENI** z zagonom. V sistemu Windows s CPython
so bili zagnani. Pojavile so se občasne časovne omejitve pri odkrivanju in `3.13.14`zaustavljanju; to ne pomeni nujno napake pri nastavitvi.
Za uporabo samo med izvajanjem namestite
namesto tega; ukaz za testiranje `requirements.txt` zahteva
Odjemalec zažene `requirements-test.txt`.

z istim tolmačem, pošlje dejanski `csv_server.py` , preveri in uporabi njegov rezultat, navede orodje in pokliče vse
`server/discover`tri operacije. Določi sodobno revizijo; ne preklopi na
zastarelo rokovanje za inicializacijo. Napake se posredujejo naprej, namesto da bi bile izpisane
kot uspešni rezultati. Strežnik zapisuje sporočila protokola samo v stdout;
diagnostika SDK gre v stderr.
Izhod JSON vključuje

, orodje z imenom `protocol: "2026-07-28"`, povzetek z
`csv_processor`, filter, ki vrne Grace v `rowCount: 2`New Yorku, in dva pretvorjena zapisa.
je dejanski `supported_versions` seznam, ki ga oglašuje strežnik, in ne vnaprej določeno pričakovanje, da podpira
samo eno revizijo.
Preizkusite drug filter

## Odprite

1. v urejevalniku besedila. Poiščite `client.py` in spremenite `filter_value="York"` v
   `York` . Shranite datoteko. `London`Iz imenika vzorca znova zaženite odjemalca z istim tolmačem:
2. v PowerShellu ali
   `.\.venv\Scripts\python.exe client.py` v sistemu macOS
   `.venv/bin/python client.py` ali Linux./V
3. pričakujte `results.filter`da bo `filteredRowCount` in `1` da bo `data` vseboval Ada v Londonu namesto Grace v New Yorku. Povzetek in
   pretvorba bosta še vedno vsebovala oba zapisa.
   Spremenite
4. nazaj na `London` in shranite. Znova zaženite odjemalca in teste, da `York` obnovite in preverite izvirni primer.
   Zakaj se je filter ujemal z Londonom? Preverja, ali se vrednost filtra pojavi

kot dobesedni podniz, pri katerem se razlikujejo velike in male črke, v polju
. `city` Odpravljanje težav

## Različica Pythona se razlikuje ali ukaz ni najden

- **namestite CPython:** in zagotovite, da je tolmač z različico vključen v pot terminala.
  `3.13.17` Znova ustvarite virtualno okolje s tem tolmačem.
  Namestitev paketa ne uspe
- **preverite dostop do omrežja in znova zaženite ukaz za namestitev:** iz tega imenika. Zahteve za teste namestijo tudi SDK.
  ali
- **`No module named mcp` uporabite Python virtualnega okolja `pytest`:** prikazan zgoraj in namestite
  v to okolje. `requirements-test.txt` poteče časovna omejitev
- **`server/discover` potrdite, da virtualno okolje uporablja:** dokumentirano različico Pythona in odvisnosti, nato poskusite znova. Odjemalec čaka
  deset sekund na odgovor; počasen zagon strežnika lahko preseže to omejitev.
  Napaka glede glav CSV ali širine vrstic
- **navedite enolične, neprazne glave:** in enako število polj v vsaki vrstici. Glejte omejitve spodaj.
  Odjemalec ali testi po poskusu s filtrom ne delujejo
- **obnovite:** v `York` ; test dokumentiranega odjemalca pričakuje izvirni primer.
  `client.py`Pogodba orodja

## Vsi klici zahtevajo

besedilo CSV `csv_data` (in) Operacija `operation`.

| Dodatni argumenti | Strukturiran rezultat | Brez |
| --- | --- | --- |
| `summary` | Stolpci, števila, prvih pet vzorčnih vrstic | Števila in ujemajoči se zapisi |
| `filter` | `filter_column`, `filter_value` | Brez |
| `convert` | , vse vrstice v | `columns`, `rowCount`Polja povzetka so `data` |

, in `columns`, `columnCount`, `rowCount`Polja filtra so `sampleRows`.
, in `originalRowCount`, `filteredRowCount`Filtriranje uporablja `data`.

dobesedno ujemanje podniza **, ne regularnega** izraza. Prazna vrednost filtra se ujema z vsako vrstico. Argumenti filtra pri
drugi operaciji povzročijo napako. Pretvorba ohrani vrednosti kot nize,
vključno z identifikatorji, kot je
. CSV, ki vsebuje samo glavo, je veljaven in vrne `"001"`nič podatkovnih vrstic.
Strežnik sprejme največ 16.384 bajtov UTF-8, 100 podatkovnih vrstic in 32 stolpcev.

Glave morajo biti neprazne in enolične, vsak zapis pa mora imeti enako število polj kot glava.
Podprte so vejice in nove vrstice v narekovajih. Prazni zapisi brez polj
so zavrnjeni kot neujemanje širine. Manjkajoči vnosi, nepodprte operacije,
nepravilno oblikovan CSV in prekoračene omejitve ustvarijo vidne rezultate napake orodja.
Strežnik ne sprejema URL-jev, ne odpira datotek, ne vrednoti formul in ne sklepa o

številskih podatkovnih tipih. Pretvorba vrne zapise, združljive z JSON; ne
izvozi preglednice. To so omejitve na ravni aplikacije, ne omejitve velikosti sporočil
ali hitrosti na ravni prenosa. Gostitelj bi moral še vedno omejiti vhodna sporočila,
sočasnost in skupne vire procesa. Ta lokalna vaja ne
prikazuje oddaljene uvedbe HTTP, preverjanja pristnosti, objave v registru
ali integracije z uporabniškim vmesnikom gostitelja.
Testi

## preverja nameščeni uradni SDK z dejanskimi podprocesi

`python -m pytest -q` stdio, ne z navideznim prenosom. Pokriva odkrivanje, ustvarjeno vhodno
shemo, vse tri operacije, dobesedno filtriranje, polja v narekovajih, ohranjene
vrednosti nizov, prazne rezultate, nepravilne vnose, natančne omejitve in njihove
prekoračitve ter dokumentiranega odjemalca. Test surovega protokola preveri sodobne
metapodatke, popolne ovojnice rezultatov in zavrnitev nepodprte različice
brez pošiljanja
Za te izvorne datoteke Python ni koraka prevajanja `initialize`.

ali gradnje. Namestitev,/uvozi, testi in zagon odjemalca od začetka do konca so ustrezni izvedljivi
preizkusi; to ni gradnja pakirane distribucije.
Reference

## Obnašanje CSV je koda učnega načrta, ne vgrajena standardna knjižnica MCP.

Za raziskovanje tukaj uporabljenih API-jev SDK glejte:
, sheme, izpeljane iz tipov, in uradno ime paketa.

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`registracijo orodij in streženje prek stdio.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  za vidne napake aplikacije.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` zaklenjeni način odjemalca in tipizirano odkrivanje
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  seznam/rezultatov klicev./in
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` Referenca protokola: `adopt`.

Različice MCP in združljivost
[Ključne ugotovitve](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Odjemalec odkrije lokalno orodje in ga pokliče z besedilom CSV. Strežnik

vrne strukturirane rezultate, ohrani nize in zavrne neveljaven vnos.
Kaj sledi

## Vrnite se na

lekcijo skupnosti [, ali nadaljujte na](../../README.md)Lekcije iz zgodnjega sprejemanja
[Lekcije iz zgodnjega sprejemanja](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->