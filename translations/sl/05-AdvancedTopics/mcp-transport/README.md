# Prilagodite prenos brez spreminjanja MCP

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Uporabite Python **3.13.17** in uradni `mcp` SDK **2.3.0**, zaklenjen v datoteki
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stopnja 5 · Napredno · Predviden čas: 60–120 minut**, brez časa za namestitev, prenose,
in pripravo virov v oblaku. Dokončajte [modul 09](../../09-CaseStudy/README.md)
in pripravite [lokalno testno okolje](../README.md#run-and-validate).
Prenos prenaša sporočila MCP med odjemalcem in strežnikom.
Strupeno sporočilo večkrat povzroči napako pri obdelavi, zato zahteva premišljeno
politiko obravnave, ne pa neskončnega ponavljanja poskusov.
Idempotentno operacijo je mogoče ponoviti, ne da bi pri tem povzročili dodaten učinek.
Dogodki, poslani s strežnika (SSE) so način, kako strežnik pošilja dogodke prek HTTP.
JSON-RPC je oblika sporočil, ki se uporablja za zahteve in odgovore.
Zahteva z več krožnimi izmenjavami (MRTR) strežniku omogoča, da zaprosi za vnos, preden odjemalec
ponovno izvede operacijo z odgovorom.

## Učni cilji

- Ločite semantiko JSON-RPC/in MCP od mehanizma dostave prenosa.
- Implementirajte omejene čakalne vrste, povezovanje odgovorov z zahtevami in čiščenje ob preklicu.
- Ohranite metapodatke za posamezno zahtevo in trenutno vedenje odkrivanja.
- Ocenite zasnove za Event Grid/in Event Hubs, ne da bi si izmišljali vmesnike SDK.
- Če se mora interoperabilen odjemalec povezati, dajte prednost standardnim prenosom.

## Zagon primera

Prenos s [čakalno vrsto](../../../../05-AdvancedTopics/samples/queue_transport.py) prikazuje
mejo adapterja. Uporablja javne nizkonivojske `Server` povratne klice,
pomnilniške tokove uradnega SDK-ja in `ClientSession`.

Iz `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

primera s čakalno vrsto je razvidno orodje `echo` in izpiše `Bounded queue transport`.
Testi prikažejo povzetek uspešnih/in neuspešnih testov. Če `mcp` ni mogoče uvoziti, aktivirajte okolje iz
nastavitve [modula](../README.md#run-and-validate).

Dve omejeni čakalni vrsti z enim sporočilom prenašata `SessionMessage` objekte med
odjemalcem in strežnikom. SDK obravnava ID-je zahtev, odkrivanje, metapodatke različice,
sheme in ovojnice odgovorov. Adapter zažene strežnik v skupini opravil
in ga ob zaprtju povezave prekliče ter počaka/na njegov zaključek. Preverjanje veljavnosti tovora omeji vhod za odmev na 1.000 znakov.
To je

učni prenos znotraj enega procesa, **ne pa format sporočil posrednika,**, trajna čakalna vrsta ali porazdeljen mehanizem za avtorizacijo.
Ne trdi, da omogoča povezljivost z Event Grid, Event Hubs, Kafka ali Pulsar. Pravi omrežni adapter
mora neodvisno serializirati in preverjati veljavnost okvirjev ter avtenticirati svoje vrstnike.
Ohranite obstoječo pogodbo

## Vsaka zahteva je samostojna; odkrivanje ne ustvari seje.

Uporabite
različico za posamezno zahtevo in zmožnosti odjemalca ter `server/discover`pri rezultatih. Stabilni seznami vključujejo trenutne namige o predpomnilniku. Identiteto sporočila
`resultType` prenosa ločite od ID-ja zahteve JSON-RPC.
Obvestila o napredku in diagnostiki, vezana na zahtevo, dostavite skupaj z

izvorno operacijo. Vrnite rezultate MRTR
in obdelajte `input_required` ponovni poskus odjemalca, namesto da bi samoiniciativno izvajali povratne klice RPC. Preverite veljavnost morebitnega
nadaljevalnega stanja in avtorizacije ne sklepajte na podlagi particije čakalne vrste.
Dostava trajnega posrednika z vsaj enkratno dostavo ne zagotavlja, da bo orodje s stranskimi učinki izvedeno natanko enkrat. Določite idempotentnost na ravni aplikacije, preprečevanje podvojenih izvedb, omejeno

obdobje hranjenja, roke, preklic in obravnavo strupenih sporočil. Ponovna dostava
po negotovem izidu ne sme povzročiti, da bi se plačljiva operacija tiho izvedla dvakrat.
Standardna alternativa HTTP
Vzorec za

## HTTP

uporablja uradni Streamable HTTP [prenos in preverjanja glave Host za povratno zanko](../../../../05-AdvancedTopics/samples/http_server.py) ter glave Origin. Zaženite ga iz imenika modula:
Trenutne zahteve POST vsebujejo/in

```powershell
python samples\http_server.py
```

kjer je to potrebno. `Mcp-Method` Metapodatki glave in telesa se morajo ujemati. Tokovi GET, ID-ji dogodkov SSE, `Mcp-Name` ponovna dostava in glave protokolarnih sej niso del
`MCP-Protocol-Version` trenutnega prenosa. Dolgotrajna obvestila o spremembah uporabljajo tok POST, ki ga je treba izrecno omogočiti.
Lokalni aritmetični strežnik namenoma ne uporablja avtentikacije in ne vsebuje `Last-Event-ID` zaščitenih podatkov. Pred
načrtovanjem zaščitene oddaljene uvedbe uporabite
`subscriptions/listen` primer OAuth.

Vaja za zasnovo Event Grid in Event Hubs
Standardno končno točko MCP ohranite na robu, posrednika pa uporabite za orodjem, [razen če tako odjemalec kot strežnik namerno implementirata isti po meri izdelani](../mcp-oauth2-demo/README.md) prenos. Tako ohranite interoperabilnost odjemalca in ločite semantiko dostave posrednika
od vedenja protokola.

## Pri Event Grid določite, kako spletni kavelj ločeno potrdi prejem in dokončanje orodja,

kako zaznava podvojene dogodke in kje je mogoče pridobiti odgovor. Za Event Hubs določite
ključe particij, kontrolne točke porabnikov,
vrstni red in obdobje hranjenja. Pri obeh zasnovah uporabite upravljane poverilnice, najmanjše
potrebne pravice, šifriranje, varno telemetrijo in avtorizacijo za posamezno operacijo.

Preizkusite dostavo v napačnem vrstnem redu, podvojeno dostavo, prevelika sporočila,
preklic, potekle zahteve in izgubljene odgovore. Izmerite zakasnitev in dolžino čakalne vrste
pri omejeni obremenitvi. Testi primera s čakalno vrsto ne potrjujejo delovanja posrednika Azure v živo,
uvedbe ali zmogljivosti; za to so potrebni pripravljeni viri in ločeni testi.
Preverjanje in povzetek

Ali primer čakalne vrste znotraj enega procesa zagotavlja trajno dostavo? Ne. Njegove omejene
čakalne vrste prikazujejo izmenjavo sporočil in čiščenje v enem procesu. Porazdeljeni
adapter potrebuje neodvisno preverjene mehanizme za avtentikacijo, dostavo in ponovitev
ter mora hkrati ohraniti pogodbo MCP za zahteve in odgovore.
Reference

## Zahteve za prenos

Streamable HTTP
Python SDK v2.3.0
Kaj sledi
Prejšnje

## inženiring konteksta

- [Naslednje](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [funkcije protokola](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Prejšnje](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Naslednje

**Prejšnje:** [inženiring konteksta](../mcp-contextengineering/README.md) ·
**Naslednje:** [funkcije protokola](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->