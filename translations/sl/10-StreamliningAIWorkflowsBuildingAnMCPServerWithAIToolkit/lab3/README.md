# Vaja 3: Izdelava in razhroščevanje vremenskega strežnika

Objavite tipizirano vremensko orodje, vir in poziv z MCP SDK **2.3.0**,
nato pa preverite njihovo delovanje prek stdio in Streamable HTTP.
Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Raven:** Srednja. **Trajanje:** 45–90 minut, brez časa za nastavitev, prenose,
in zagotavljanje virov v oblaku.

## Cilji učenja

- Določite omejitve vhodnih podatkov in strukturirane izhode orodja.
- Razlikujte med napakami pri izvajanju orodja in napakami protokola JSON-RPC.
- Poleg orodja izpostavite še vir in poziv.
- Razhroščite strežnik s trenutnim protokolom brez zastarelega rokovanja.
- Povežite združljiv namizni gostitelj, ne da bi predpostavljali, da so na voljo ustvarjene datoteke Toolkit.

## Predpogoji

Dokončajte [Vajo 2](../lab2/README.md). Uporabite CPython **3.13.17**, po želji
debugpy **1.8.22**, in po želji Inspector **2.18.0** z Node.js **26.14.0 LTS**.
Vsi ukazi za namestitev/in zagon so v [README-ju vremenskega vzorca](code/weather_mcp/README.md).

## Oglejte si strežnik

Orodje MCP **orodje** izvede operacijo, **vir** pa zagotavlja podatke, označene z URI-jem;
poziv **je** predloga sporočila, ki jo je mogoče znova uporabiti. Shema opisuje
polja in omejitve, ki jih odjemalec lahko pregleda, preden pokliče orodje.

Odprite [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` je visokoravenski strežniški razred v SDK 2.x; nadomešča ime
`FastMCP` iz različice 1.x. Funkcija `get_weather` sprejme omejeno, neprazno
lokacijo in vrne model Pydantic `Weather` model. SDK ustvari vhodne
in izhodne sheme ter ustvari `structuredContent`.

Orodje vrača deterministične učne podatke, ne pa naključne vremenske napovedi.
Njegovo `source` polje pove, da podatki ne prikazujejo dejanskega vremena. Prazne lokacije ali lokacije, sestavljene samo iz presledkov, povzročijo napako; napaka se ne vrne kot uspešen niz.
lokacije povzročijo napake; napaka se ne vrne kot uspešen niz.

Vir `weather://guide` dokumentira to omejitev. Poziv `weather_report`
model prosi, naj jo razkrije. V Inspectorju prikažite in pokličite vse tri vrste zmožnosti; predloge poziva ne zamenjujte z navodilom za samodejni zagon
orodja.
orodja samodejno.

## Zaženite in vzpostavite povezavo

Upoštevajte [navodila za nastavitev vzorca](code/weather_mcp/README.md#install-and-run).
Vstopna točka podpira `stdio`, `http`, pa tudi vzdevek `streamable-http` .
HTTP posluša na `http://127.0.0.1:3001/mcp`, z izrecnim preverjanjem glave Host/Origin
, odgovori JSON in zahtevami brez stanja.

V orodju Toolkit Agent Builder, ki uporablja trenutni protokol, dodajte to končno točko kot strežnik MCP s Streamable HTTP po meri in izberite razpoložljivo uvedbo modela. Vprašajte:
V orodju Toolkit Agent Builder, ki uporablja trenutni protokol, dodajte to končno točko kot strežnik MCP s Streamable HTTP po meri in izberite razpoložljivo uvedbo modela. Vprašajte:
`What does the Seattle weather fixture say, and is it a live forecast?`
Preverite, ali odgovor razkrije, da gre za sintetične podatke.

Če nimate odobrene uvedbe, preskočite Agent Builder in uporabite
Inspector ali spodaj navedene samodejne preizkuse. Vzorec ne vključuje
samodejnega zagonskega profila za Agent Builder.

## Razhroščite in preverite

Uporabite [nastavitev vira Inspector in ukaze CLI](../inspector/README.md).
Poiščite strežnik, prikažite orodja/vire/in pozive, pokličite `get_weather`, preberite
`weather://guide`in pridobite `weather_report` z argumentom lokacije.
Preglejte strukturirano vsebino orodja in razpoložljive namige za predpomnilnik. CLI orodja Inspector lahko izpusti ovoj sporočila na žici, v katerem je
vrednost `resultType: "complete"`.
Za Seattle pričakujte `temperature_c` 21, `condition` `Sunny`ter polje `source`
ki označuje, da je rezultat učni primer. Te iste vrednosti niso
vremenska napoved za nobeno mesto.

Navodila za razhroščevanje [vzorca](code/weather_mcp/README.md#debug-and-test)
zaženejo debugpy samo na vmesniku loopback. Nastavite prekinitveno točko v `get_weather`in se povežite z
VS Code ter ga pokličite iz odjemalca. Sam zagon procesa razhroščevalnika še ne dokazuje, da se je povezal vizualni gostitelj.
VS Code ter ga pokličite iz odjemalca. Sam zagon procesa razhroščevalnika še ne dokazuje, da se je povezal vizualni gostitelj.

V okolju za preverjanje v korenu modula zaženite:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

To so dejanske poti SDK-ja, ne zgolj klici funkcije Python. Preizkusi pokrivajo
metapodatke in glave za usmerjanje po trenutnem protokolu, vire/pozive, neveljavne vhode,
napako zaradi manjkajočega vira `-32602`ter neodvisne zahteve HTTP brez
inicializacije ali ID-ja seje.

## Preverite in odpravite težave

Zakaj izpostaviti tako orodje kot vir? Orodje vrne strukturirano
opažanje za določeno lokacijo; vir pojasnjuje, kako ga razumeti. Poziv
je predloga in sam ne pokliče orodja. Prazna lokacija je
napaka, ne vremenska napoved.

Če je vrata HTTP zasedena ali se Inspector ne more povezati, ustavite drugi poslušalnik
ter preverite URL in prenos v
[navodilih za odpravljanje težav v vzorcu](code/weather_mcp/README.md#troubleshooting).

Spoznali ste vse tri vrste zmožnosti in njihove omejitve. Vrnite se na
[prejšnjo lekcijo: Vaja 2](../lab2/README.md), ali pa nadaljujte na
[Vaja 4: Avtomatizirajte razvojni potek dela](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->