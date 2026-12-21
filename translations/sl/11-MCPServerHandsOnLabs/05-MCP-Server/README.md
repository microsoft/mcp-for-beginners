# Implementacija strežnika MCP

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uporabite CPython **3.13.17**, **mcp 2.3.0**, in izbirni Inspector **2.18.0**.
Skupna [izvorna koda](../../../../11-MCPServerHandsOnLabs/solution/server.py) uporablja uradni SDK-jev
visokonivojski `MCPServer` razred.
Predvidite 45–90 minut, brez časa za namestitev. Dokončajte [laboratorijsko vajo 04](../04-Database/README.md)
in nastavite omejeno prijavo v zbirko podatkov, da boste lahko zagnali pravega odjemalca. Za
nepovezane protokolarne teste potrebujete le [lokalno nastavitev](../solution/README.md#run-without-external-services).

## Cilji učenja

- Ustvarite urejen strežnik MCP z najnovejšim uradnim SDK-jem.
- Vključite združevanje povezav in izrecno obravnavo napak.
- Ustvarite orodja za pregled sheme in izvajanje poizvedb.
- Omejite kontekst RLS na posamezno operacijo.
- Dodajte preverjanja stanja in opazljivost.
- Testirajte lokalno in vzpostavite povezavo z združljivim gostiteljem VS Code.

## Oglejte si korenske točke sestavljanja

Tovarna [strežnika](../../../../11-MCPServerHandsOnLabs/solution/server.py) sprejme `Repository`,
`Embedder`, pa tudi zaupanja vrednega `Principal`. Registrira pet orodij v stalnem vrstnem redu.
Produkcijska `main` ustvari te odvisnosti v življenjskem ciklu SDK-ja;
testi vbrizgajo zunanje meje, vendar še vedno uporabljajo pravi usmerjevalnik SDK-ja.

Dva ključna uvoza, prepisana iz preizkušenega vira, sta:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` je omejen na posamezno zahtevo. Zagotavlja trenutne metapodatke protokola in MRTR
odzive za vnos. Ni namenjen shranjevanju uporabnikove izbire/shrambe za prihodnje
klice, njegovi pripomočki za pošiljanje obvestil o dnevnikih protokola pa so zastareli od
2026-07-28; beležite prek Pythonovega modula `logging` namesto tega v stderr.

`dependencies` v datoteki [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) odpre in zapre zbirko povezav asyncpg, poverilnico Entra ter odjemalca HTTP. Ob zagonu zavrne vloge superuporabnika in
izvajalne
`BYPASSRLS` vloge. Upoštevajte navodila v [laboratorijski vaji 04](../04-Database/README.md) in zagotovite, da
vloga tudi ni lastnik ter ima samo predvidena dovoljenja.

## Pred klicem orodij izvedite odkrivanje

Zaženite [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), ne zastarelega zaporedja inicializacije.
Uporablja `Client(..., mode="2026-07-28")` in izrecno pošlje
`client.session.send_discover("2026-07-28")` pred `client.call_tool`.
Odgovor preveri z `types.DiscoverResult.model_validate`, sprejme
ta rezultat in preveri, ali je `client.session.protocol_version` enak `2026-07-28`.
V SDK-ju 2.3.0 način fixed vnaprej naloži sintetične podatke za odkrivanje: samostojen klic
`client.session.discover()` lahko vrne ta predpomnilnik, ne da bi vzpostavil stik s
strežnikom. Izrecno pošiljanje zahteve potrdi dejansko podporo strežnika.

SDK ustvari rezervirane metapodatke za posamezno zahtevo in serializira Pythonova
snake_case polja v imena protokola. Uspešni odzivi prek žične povezave vsebujejo
`resultType: "complete"`; odzivi MRTR vsebujejo `resultType: "input_required"`.
Nepodprte različice povzročijo napako `-32022`, kot je pokazal test žične povezave.

Ne dodajajte možnosti za inicializacijo povezave/seje. Argumenti za shrambo in datum
sodijo k vsaki zahtevi. Aplikacija za lokalno vajo namenoma uporablja stdio;
oddaljeni Streamable HTTP zahteva ločeno
[mejo za avtorizacijo](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Zaženite aplikacijo

Najprej dokončajte [nastavitev](../solution/README.md) in pripravite zbirko podatkov.
Zaženite iz `solution`, pri čemer zagotovite zaupanja vredne vrednosti okolja:

```powershell
.\.venv\Scripts\python.exe client.py
```

To zažene strežnik kot podrejeni proces, izvede odkrivanje in zahteva
poročilo za Seattle za `[2026-01-01, 2027-01-01)`. Sintetični začetni podatki ustvarijo poročilo, v katerem je
dežni plašč, dva kosa, prihodek v višini `"160.00"`. Napake povzročijo, da
odjemalec odpove, namesto da bi izpisal prazen »uspešen« rezultat.

Če želite drugemu gostitelju omogočiti zagon procesa, ga nastavite tako, da zažene `server.py`
z istim virtualnim okoljem. Ne izpisujte ročno pasic ali diagnostičnih
podatkov v stdout; transport stdio upravlja stdout. Dnevniki se zapisujejo v stderr.

## Preglejte stanje in napake

`health(store_id)` avtorizira trgovino in preveri zbirko podatkov po isti poti, omejeni na transakcijo, kot jo uporabljajo podatkovna orodja. To ni javna, neavtenticirana
skrbniška
končna točka. `schema(store_id)` vrne metapodatke tabel/in stolpcev
ki so vidni omejeni vlogi, ne pa vsebine zapisov strank.

Pred povezovanjem z zunanjimi storitvami zaženite nepovezane protokolarne teste:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Testi izvedejo vsako orodje prek uradnega usmerjanja SDK-ja in neodvisno preverijo surovi
protokol stdio. Ne potrjujejo pripravljenosti delujoče zbirke podatkov.

## Preizkusite

Sledite `sales_summary` dekoratorju, shemi, preverjanju argumentov, preverjanju
principala, klicu repozitorija in serializiranemu rezultatu. V datoteki `solution`zaženite
obstoječi test neveljavne zahteve:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Preglejte primer z datumskim razponom in potrdite, da test preveri, da ni bilo klicev odvisnosti.
Primerjajte napako orodja s protokolarno napako za nepodprto različico.

Preverite svoje razumevanje: neveljaven datumski razpon je napaka orodja; nepodprta
različica protokola je zavrnjena na meji protokola z napako `-32022`.

## Kaj ste se naučili

SDK zagotavlja mehanizme protokola; aplikacijska koda zagotavlja omejene
operacije in avtorizacijo. [Prejšnje: zasnova zbirke podatkov](../04-Database/README.md) |
[Naslednje: razvoj orodij](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->